"""Optional. Supply the fixed 440133-byte parquet to regenerate every adjacency.
No downloads. Requires pandas and pyarrow. The optimization itself uses seams.json.
"""
import hashlib,sys,json
from pathlib import Path
import numpy as np
import pandas as pd
from tempfile import gettempdir
D=Path(__file__).resolve().parents[1]/'data'
def main():
    if not __debug__:raise RuntimeError("Do not disable assertions.")
    spec=json.loads((D/'seams.json').read_text(encoding='utf8'))
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(gettempdir())/'d3il_avoiding_13a63473.parquet'
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    assert sha==spec['sha256']
    df=pd.read_parquet(path)
    X=[]
    for idx,rows in df.groupby('episode_index',sort=True):
        z=rows.sort_values('frame_index')
        assert idx==len(X) and np.all(z.frame_index==np.arange(len(z)))
        val=np.stack(z.action.values).astype('f8')
        assert np.array_equal(val[:-1],np.stack(z['observation.state'].values)[1:,:2])
        X.append(val[:40])
    X=np.stack(X)
    assert X.shape==(96,40,2)
    for price,ref in spec['seams'].items():
        for i,(u,v) in enumerate(spec['overlap_windows_start_stop']):
            left=X[i::3,u:v]; right=X[i+1::3,u:v]
            ds=np.sqrt(np.sum((left[:,None]-right[None,:])**2,axis=-1))
            ok=(ds<=int(price)/100).all(axis=2)
            rows=[np.flatnonzero(row).tolist() for row in ok]
            assert rows==ref[i]
    print('Verified',sha,'96 trajectories, 6144 ordered compatibility entries, no differences')
if __name__=='__main__':main()
