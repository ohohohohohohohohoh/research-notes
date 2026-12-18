"""Derive a 16-site replay input from the earlier synthetic first-layer routing trace.
Order among selected experts is discarded. No model files needed after projection.
"""
from pathlib import Path
import hashlib, json, sys
import numpy as np

D=Path(__file__).resolve().parents[1]/'data'
D.mkdir(exist_ok=True)
def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else D/"routes.npz"
    old=np.load(path,allow_pickle=False)
    take=("cn_fit","cn_test","code","single")
    hashes={k:hashlib.sha256(old[k].astype("u1").tobytes()).hexdigest() for k in take}
    assert hashes["cn_fit"]=="d5257ce8bfb0454e7e11283e75f2cc0d22a564b530741bc44ea5ebdb14b95284"
    assert hashes["cn_test"]=="2405b49275c69a002d47e377d91ed775e7133cc5705ba0e8a0074416fadb4ec4"
    freq=np.bincount(old['cn_fit'].reshape(-1),minlength=128)
    hot=np.argsort(-freq,kind='stable')[:16]
    w=np.zeros(128,dtype='i8')
    w[hot]=1<<np.arange(len(hot))
    profiles={}
    for tag in take:
        raw=old[tag].astype('i8')
        assert raw.shape==(4096,8) and np.all(np.diff(np.sort(raw,axis=1),axis=1)>0)
        y=w[raw].sum(axis=1)
        assert all(t.bit_count()==m for t,m in zip(map(int,y),np.isin(raw,hot).sum(1)))
        sp=np.bincount(y,minlength=65536)
        profiles[tag]=[[int(j),int(sp[j])] for j in np.flatnonzero(sp)]
    out=dict(description="Top 16 by fit counts. Expert mask and multiplicity only. Empty masks retained.",
             experts=hot.tolist(),hashes=hashes,profiles=profiles)
    (D/"trace.json").write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
    print('Projected synthetic traces',hot.tolist(),{k:len(v) for k,v in profiles.items()})
    # Unordered synthetic request sets, no token positions, user data or model parameters.
    from collections import Counter
    allmask=Counter(sum(1<<int(i) for i in row) for row in old['cn_test'])
    full={'sites':128,'input_hash':hashes['cn_test'],'sets':[[hex(x),n] for x,n in sorted(allmask.items())]}
    (D/'whole.json').write_text(json.dumps(full,separators=(',',':'))+'\n',encoding='utf-8')
    print('Full replay: distinct eight-way sets',len(allmask))
if __name__=='__main__':main()
