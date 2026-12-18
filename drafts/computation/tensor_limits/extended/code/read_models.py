"""Read-only weight access. No inference service, network, or executable checkpoint loading."""
from pathlib import Path
import hashlib, json, struct, os, sys
import numpy as np

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)
sys.path.insert(0, str(BASE / "tmp/pkg"))
HF = Path.home()/".cache/huggingface/hub/models--Helsinki-NLP--opus-mt-en-zh/snapshots"
MM = {'qwen3': 'a3de86cd1c132c822487ededd47a324c50491393e6565cd14bafa40d0b8e686f',
      'gemma4':'7121486771cbfe218851513210c40b35dbdee93ab1ef43fe36283c883980f0df',
      'marian':'2faa8895e5a0427c2ff8b9b692b1198975964d8143bb84f55193587ab62314f2'}

def locate(name):
    if name=='marian':
        d=HF/'68e1208cb5c05563fa24b83785b660c65ba7b047'/'model.safetensors'
    else:
        d=Path.home()/'.ollama/models/blobs'/('sha256-'+MM[name])
    path=Path(os.environ.get(name.upper()+'_WEIGHTS',d))
    if not path.is_file():
        raise FileNotFoundError(f'Set {name.upper()}_WEIGHTS to local checkpoint, expected SHA256 {MM[name]}.')
    return path

def digest(p):
    with open(p,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def json_save(name,x):
    (DATA/name).write_text(json.dumps(x, ensure_ascii=False, indent=2,allow_nan=False)+'\n',encoding='utf-8')

class GG:
    """GGUF v3 little-endian directory parser. gguf-py handles quantized blocks."""
    def __init__(self,name,tokens=False):
        import gguf
        self.path=locate(name)
        self.gguf=gguf
        self.arr=np.memmap(self.path, mode="r",dtype=np.uint8)
        self.meta={}
        self.tbl={}
        def read(fmt):
            st=struct.Struct('<'+fmt)
            return st.unpack(f.read(st.size))
        def string():
            return f.read(read('Q')[0])
        def item(k,keep=True):
            if k==8:
                size=read('Q')[0]
                if keep:
                    return f.read(size)
                f.seek(size,1)
                return None
            if k==9:
                typ,n=read('IQ')
                if not keep and typ not in (8,9):
                    f.seek(struct.calcsize('<'+types[typ])*n,1)
                    return None
                if typ==8:
                    if keep: return [string() for _ in range(n)]
                    for _ in range(n): f.seek(read('Q')[0],1)
                    return None
                return [item(typ,keep) for _ in range(n)]
            return read(types[k])[0]
        types=['B','b','H','h','I','i','f','?',None,None,'Q','q','d']
        with self.path.open('rb') as f:
            magic,ver,nt,nk=read('4sIQQ')
            assert magic==b'GGUF' and ver==3
            for _ in range(nk):
                key=string().decode()
                k=read('I')[0]
                keep=not (key.startswith('tokenizer.') and k==9) or (tokens and key=='tokenizer.ggml.tokens')
                v=item(k,keep)
                if keep:self.meta[key]=v
            for _ in range(nt):
                key=string().decode()
                dim=read('I')[0]
                shape=read('Q'*dim)[::-1]
                typ,off=read('IQ')
                self.tbl[key]=(shape,gguf.GGMLQuantizationType(typ),off)
            alignment=self.meta.get('general.alignment',32)
            self.pos=(f.tell()+alignment-1)//alignment*alignment
        assert self.meta['general.architecture'].decode()==name

    def raw(self,key):
        shape,kind,off=self.tbl[key]
        nbytes,den=self.gguf.GGML_QUANT_SIZES[kind]
        assert shape[-1]%nbytes==0
        rawshape=(*shape[:-1],shape[-1]//nbytes*den)
        return np.ndarray(rawshape,dtype=np.uint8,buffer=self.arr,offset=self.pos+off)

    def get(self,key,rows=None):
        _,kind,_=self.tbl[key]
        a=self.raw(key)
        if rows is not None:a=a[rows]
        return np.ascontiguousarray(self.gguf.dequantize(a,kind),dtype=np.float32)
        
def marian():
    from safetensors import safe_open
    return safe_open(locate('marian'),framework='np')

if __name__=='__main__':
    for name in ['marian','qwen3','gemma4']:
        p=locate(name)
        if name!='marian':
            gg=GG(name,tokens=name=='gemma4')
            print({k:v for k,v in gg.meta.items() if k.startswith(name+'.') and len(str(v))<220})
            print({k:(x[0],x[1].name) for k,x in gg.tbl.items() if k.startswith(('blk.0.attn','blk.0.ffn_gate_inp'))})
            print({k:str(v)[:60] for k,v in gg.meta.items() if k.startswith('tokenizer.') and k!='tokenizer.ggml.tokens'})
            if name=='gemma4':
                tokens=gg.meta['tokenizer.ggml.tokens']
                print([s for s in tokens[2040:2050]])
                print([s for s in tokens[15000:15008]])
        print(name,p.stat().st_size,flush=True)
        if '--verify' in sys.argv:assert digest(p)==MM[name]
