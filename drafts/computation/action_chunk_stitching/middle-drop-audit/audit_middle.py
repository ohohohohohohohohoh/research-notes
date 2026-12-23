"""Recompute all fixed-graph middle-chunk dropout scenarios; see README.md."""
import argparse
import csv
import hashlib
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow

def build(left,right,remove=()):
    cut=set(remove); G=nx.DiGraph(); edges=[]
    # s -> left -> middle_in -> middle_out -> right -> t. Each capacity is one,
    # including source/sink caps for vertex-disjoint paths.
    n=len(left); s,t=4*n,4*n+1
    for i in range(n):
        edges.extend([(s,i),(3*n+i,t)])
        if i not in cut: edges.append((n+i,2*n+i))
        edges.extend((i,n+j) for j in left[i])
        edges.extend((2*n+i,3*n+j) for j in right[i])
    G.add_nodes_from(range(t+1)); G.add_edges_from(edges, capacity=1)
    ends=np.array(edges).T
    A=csr_matrix((np.ones(len(edges),dtype=np.int32),ends),shape=(t+1,t+1))
    return G,A,s,t

def solutions(left,right,remove=()):
    G,A,s,t=build(left,right,remove)
    flow,mapping=nx.maximum_flow(G,s,t,flow_func=nx.algorithms.flow.edmonds_karp)
    cut,partition=nx.minimum_cut(G,s,t,flow_func=nx.algorithms.flow.preflow_push)
    other=int(maximum_flow(A,s,t,method="dinic").flow_value)
    assert flow==cut==other
    n=len(left); paths=[]
    for a,f in mapping[s].items():
        if f:
            mid=next(mid for mid,f in mapping[a].items() if f)-n
            c=next(c for c,f in mapping[2*n+mid].items() if f)-3*n
            paths.append((a,mid,c))
    assert len(paths)==flow==len(set(paths))
    assert all(len({p[k] for p in paths})==flow for k in range(3))
    assert all(b not in remove and b in left[a] and c in right[b] for a,b,c in paths)
    S,T=partition
    crossing=sorted((a,b) for a in S for b in G.neighbors(a) if b in T)
    assert len(crossing)==flow
    return flow,paths,crossing

def verify_source(parquet,cert):
    import pandas as pd
    path=Path(parquet)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==cert["sha256"]
    frame=pd.read_parquet(path); traces=[]
    for k,r in frame.groupby('episode_index',sort=True):
        r=r.sort_values('frame_index'); assert int(k)==len(traces)
        assert np.array_equal(r.frame_index,np.arange(len(r)))
        actions=np.stack(r.action.to_list()); assert len(actions)>=40
        assert np.array_equal(actions[:-1],np.stack(r['observation.state'].to_list())[1:,:2])
        traces.append(actions[:40].astype(float))
    assert len(traces)==96
    traces=np.stack(traces); dd=cert["results_by_tolerance_cm"]["2"]
    for i,(a,b) in enumerate(cert["overlap_windows_start_stop"]):
        l=traces[cert['pools'][i],a:b]; r=traces[cert['pools'][i+1],a:b]
        good=np.linalg.norm(l[:,None]-r[None,:],axis=-1).max(axis=-1)<=.02
        assert [list(np.flatnonzero(row)) for row in good]==dd["successors_by_pool_index_0based"][i]
    return {'episodes':len(traces),'frames':len(frame),'seams_verified':2,'sha256':cert['sha256']}


def main():
    if not __debug__:
        raise SystemExit("Do not disable assertions: they implement the certificate checks.")
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--certificate",type=Path,default=Path(__file__).resolve().parent.parent/"certificate.json")
    ap.add_argument("--parquet",type=Path,help="Optional user-provided pinned source; no download.")
    args=ap.parse_args()
    cert=json.loads(args.certificate.read_text(encoding="utf-8-sig"))
    canonical=json.dumps(cert,sort_keys=True,separators=(",",":")).encode()
    assert hashlib.sha256(canonical).hexdigest()=="e85ef413fcdb49b94bc29a468b5fa7404a4e24dadc2e48c1a189120a2f0d4372"
    if args.parquet:
        verified=verify_source(args.parquet,cert)
        print(f"Raw check: {verified['episodes']} episodes, {verified['frames']} frames, both seams match.",file=sys.stderr)
    ref=cert["results_by_tolerance_cm"]["2"];pools=cert["pools"]
    left,right=ref["successors_by_pool_index_0based"]
    count,_,_=solutions(left,right)
    frozen=[tuple(pools[j].index(item) for j,item in enumerate(path)) for path in ref["complete_pairing_episode_ids"]]
    frozen=[(a,b,c) for a,b,c in frozen if b in left[a] and c in right[b]]
    assert count==len(frozen)==11
    assert all(len({p[j] for p in frozen})==count for j in range(3))
    usable={b for b in range(len(right)) if right[b] and any(b in row for row in left)}
    assert usable=={p[1] for p in frozen}
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["n_removed","frozen_surviving","global_optimum","n_scenarios"])
    for m in (1,2):
        hist=Counter()
        for lost in itertools.combinations(range(len(right)),m):
            retained=sum(b not in lost for a,b,c in frozen)
            optimum,_,_=solutions(left,right,lost)
            assert optimum==retained==len(usable.difference(lost))
            hist[retained,optimum]+=1
        assert sum(hist.values())==[32,496][m-1]
        for (retained,optimum),frequency in sorted(hist.items()):
            writer.writerow([m,retained,optimum,frequency])

if __name__=="__main__":
    main()
