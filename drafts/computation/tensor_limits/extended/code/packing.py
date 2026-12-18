"""Exact integer checks for the discrete one-variable-token test."""
import hashlib,json
import numpy as np
from numba import njit
from read_models import DATA,json_save

@njit
def greedy(a,dist):
    order=np.argsort(a[:,0])
    # Keep rows whose l_infty grid distance from every retained row is >= dist.
    use=np.zeros(len(order),np.bool_)
    pairs=0
    for j in range(len(order)):
        row=order[j]
        ok=True
        for p in range(j-1,-1,-1):
            prev=order[p]
            if a[row,0]-a[prev,0]>=dist:break
            if not use[prev]:continue
            pairs+=1
            for k in range(1,a.shape[1]):
                if abs(a[row,k]-a[prev,k])>=dist:break
            else:
                ok=False;break
        use[row]=ok
    return use,pairs

def run():
    grid=np.load(DATA/'marian_grid.npz')['grid']
    meta=json.loads((DATA/'marian_probe.json').read_text())
    assert grid.shape==(64999,32) and np.max(np.abs(grid))<2**28
    assert hashlib.sha256(grid.astype('<i4').tobytes()).hexdigest()==meta['probe']['grid_hash']
    grid=grid.astype(np.int64)
    # Integer d implies a strict lower bound (d-1)/4096 in a raw coordinate.
    data=[]
    for num,den in [(1,1000),(1,100),(1,20),(1,10),(1,4),(1,2),(1,1)]:
        dist=(8192*num+den-1)//den+1
        subset,pairs=greedy(grid,dist)
        count=int(subset.sum())
        rec=dict(error=num/den,min_grid=dist,packed=count,
          lower_bits=(count-1).bit_length(),upper_bits=16,neighbor_comparisons=int(pairs))
        data.append(rec);print(rec,flush=True)
        if num==1 and den==1000:
            assert count>32768
            np.savez_compressed(DATA/'probe_subset.npz',rows=np.where(subset)[0].astype('i4'))
    json_save('packing.json',data)
if __name__=='__main__':run()
