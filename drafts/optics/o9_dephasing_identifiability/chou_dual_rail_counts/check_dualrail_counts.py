"""Aggregate Fig3 dual-rail measurement reanalysis; Python 3 + curl, no external packages.
See frozen protocol. Official public source (CC BY 4.0): 10.5281/zenodo.11099521.
Run this script from any directory: emits aggregate_result.json next to the script.
"""
import csv, hashlib, io, json, math, subprocess, sys
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

DATA = "https://zenodo.org/records/11099521/files/"
EXPECTED = {
 ("20us",0):(3266,"05b585aa475a019277d352da244fed3d"),
 ("20us",1):(3185,"0e32346422994729c3a70936e19221d1"),
 ("1ms",0):(6290,"7d1091750852fbc1ebd40cacbdcb626c"),
 ("1ms",1):(6140,"7da7038444a4687a03957256d826c621")}
K=["00_counts","01_counts","10_counts","11_counts","A_counts","FSP_counts","all_shots","total_counts"]
def get(key):
    scale,j=key
    name=f"Fig3_bit_flip_{j}L_{scale}.csv"
    b=subprocess.check_output(["curl","-fsSL","--retry","2","--max-time","35",DATA+name+"?download=1"])
    exp_n,md5=EXPECTED[key]; assert len(b)==exp_n and hashlib.md5(b).hexdigest()==md5
    d={}
    for row in csv.DictReader(io.StringIO(b.decode("utf-8-sig"))):
        wait=D(row["xs"]); assert wait not in d
        counts=Counter({k:int(row[k]) for k in K})
        assert min(counts.values())>=0
        n=counts["total_counts"]; surv=counts["01_counts"]+counts["10_counts"]
        flags=counts["00_counts"]+counts["11_counts"]+counts["A_counts"]
        assert n+counts["FSP_counts"]==counts["all_shots"] and surv+flags==n and surv*n>0
        # Cross-check Chou et al.'s explicit '01'->0L, '10'->1L convention.
        # Compare to HALF A UNIT in the last published decimal place for every row.
        for col,num,denom in [("0L",counts["01_counts"],surv),("1L",counts["10_counts"],surv),("erasures",flags,n)]:
            published=D(row[col]); unit=D(10)**published.as_tuple().exponent
            assert abs(published-D(num)/denom) <= unit/2+D("1e-15"), (name,wait,col,published,D(num)/denom)
        d[wait]=counts
    return key,name,hashlib.sha256(b).hexdigest(),d

def main():
    results={"dataset_doi":"10.5281/zenodo.11099521","license":"CC-BY-4.0","sources":{}, "sweeps":{},
        "inference":{"familywise_alpha":0.05,"binomial_marginals":16,"confidence_assumptions":"independent stationary trials given retained preps; timestamps unavailable"}}
    files={}
    with ThreadPoolExecutor(max_workers=2) as pool:
        for key,name,sha,rows in pool.map(get,EXPECTED):
            files[key]=rows;results["sources"][name]={"md5":EXPECTED[key][1],"bytes":EXPECTED[key][0],"sha256":sha}
    for scale in ("20us","1ms"):
        fs=[files[scale,j] for j in (0,1)]
        assert fs[0].keys()==fs[1].keys(); waits=sorted(fs[0]); assert len(waits)>1
        obj={"delays_us":[str(t) for t in waits],"totals_by_prep":{},"endpoints":{}};results["sweeps"][scale]=obj
        for j,rows in enumerate(fs):
            c=sum(rows.values(),Counter())
            obj["totals_by_prep"][j]=dict(c)
        for t in [waits[0],waits[-1]]:
            ps=[];ss=[]; intervals=[]; sintervals=[]
            q={"counts_by_prep":{}}
            for j,rows in enumerate(fs):
                c=rows[t];n=c["total_counts"]
                a=c[["01_counts","10_counts"][j]]/n; survival=(c["01_counts"]+c["10_counts"])/n
                eps=math.sqrt(math.log(2*16/.05)/(2*n))
                ps.append(a);ss.append(survival);intervals.append([max(0,a-eps),min(1,a+eps)])
                sintervals.append([max(0,survival-eps),min(1,survival+eps)])
                q["counts_by_prep"][j]=dict(c)
            U=math.sqrt(math.prod(ps)); s=math.sqrt(math.prod(ss))
            q.update(correct_p=ps,logical_survival_s=ss,survival_intervals=sintervals,U=U,U_survivor_only=U/s,
                     geometric_survival=s,U_confidence_interval=[math.sqrt(math.prod(z[i] for z in intervals)) for i in (0,1)])
            obj["endpoints"][str(t)]=q
    # 8 settings, estimates Re/Im of a specified coherence-transfer element.
    n=math.ceil(math.log(4/.05)/.05**2)
    results["prospective_phase_read_not_run"]={"accepted_per_setting":n,"settings":8,"accepted_total":8*n}
    payload=json.dumps(results,indent=2,ensure_ascii=True,sort_keys=True)+"\n"
    dest=Path(__file__).resolve().parent/"aggregate_result.json"
    if dest.exists(): assert dest.read_text(encoding="utf-8")==payload, "prior output differs; not overwriting"
    else: dest.write_bytes(payload.encode("utf-8"))
    for scale,sw in results["sweeps"].items():
        print(scale,len(sw["delays_us"]),sw["totals_by_prep"])
        for t,x in sw["endpoints"].items():
            print(" ",t, "K ceiling",x["U"],"95%",x["U_confidence_interval"],"counterfactual",x["U_survivor_only"],"survival",x["geometric_survival"])
    print("N_PROSPECTIVE",8*n);print("RESULT_SHA256",hashlib.sha256(payload.encode("utf-8")).hexdigest())
if __name__=="__main__":
    if not __debug__: raise RuntimeError("Run without -O (checks required).")
    main()
