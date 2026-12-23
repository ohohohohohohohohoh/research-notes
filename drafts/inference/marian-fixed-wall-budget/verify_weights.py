"""Optional CPU-only checkpoint provenance check. No checkpoint or tokens are distributed."""
import argparse,hashlib
from pathlib import Path
import torch
from safetensors.torch import load_file
from transformers import MarianConfig,MarianMTModel,GenerationConfig
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--public-dir',type=Path,required=True)
 p.add_argument('--safe-file',type=Path,required=True)
 a=p.parse_args(); bpath=a.public_dir/'pytorch_model.bin'
 assert sha(bpath)=='69a1d6ec829cee349360b3b677ac0aa99a7d88822d1a6578370029efffdca3f5'
 assert sha(a.safe_file)=='2faa8895e5a0427c2ff8b9b692b1198975964d8143bb84f55193587ab62314f2'
 assert sha(a.public_dir/'config.json')=='bcae8ed74fed77fb51c58462b62397fee6b1a1a34aece79183a0dd02ad329e71'
 torch.set_num_threads(1)
 b=torch.load(bpath,map_location='cpu',weights_only=True)
 s=load_file(str(a.safe_file),device='cpu')
 expected={'model.encoder.embed_tokens.weight','model.decoder.embed_tokens.weight'}
 assert set(b)-set(s)==expected and set(s).issubset(b) and len(s)==256 and len(b)==258
 for k,v in s.items():
  assert b[k].shape==v.shape and b[k].dtype==v.dtype and torch.equal(b[k],v)
 for k in expected: assert torch.equal(b[k],s['model.shared.weight'])
 cfg=MarianConfig.from_pretrained(str(a.public_dir),local_files_only=True)
 g=GenerationConfig.from_pretrained(str(a.public_dir),local_files_only=True)
 model,diag=MarianMTModel.from_pretrained(str(a.public_dir),config=cfg,generation_config=g,use_safetensors=False,local_files_only=True,dtype=torch.float16,output_loading_info=True)
 for emb in (model.model.encoder.embed_tokens,model.model.decoder.embed_tokens):
  assert torch.equal(emb.weight,model.model.shared.weight)
  emb.weight=model.model.shared.weight
 ref=MarianMTModel.from_pretrained(str(a.safe_file.parent),config=cfg,generation_config=g,use_safetensors=True,local_files_only=True,dtype=torch.float16)
 model.eval();ref.eval()
 ids=torch.tensor([[12,34,56,78,0]]); mask=torch.ones_like(ids);dc=torch.full((1,1),cfg.decoder_start_token_id)
 with torch.inference_mode():
  probe=lambda mod:mod(input_ids=ids,attention_mask=mask,decoder_input_ids=dc,use_cache=True).logits
  assert torch.equal(probe(model),probe(ref)),'CPU fixed probe logits differ'
 assert sum(t.numel() for t in model.parameters())==77943296
 assert all(not diag.get(k) for k in ('missing_keys','unexpected_keys','mismatched_keys','error_msgs')),str(diag)
 print('Verified source/config hashes; 256/256 named tensors identical including dtype/shape; 2 shared embedding aliases identical; public .bin initializes all 77,943,296 parameters with restored weight sharing; fixed CPU probe logits match bit for bit; no missing or unexpected keys.')
if __name__=='__main__': main()

