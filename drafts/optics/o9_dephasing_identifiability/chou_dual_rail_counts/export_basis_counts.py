"""Export the exact decoded counts for all 64 preparation/delay cells.
Source: Kevin Chou, Zenodo (2024), DOI:10.5281/zenodo.11099521, CC BY 4.0.
Reshape only; distinguish preparation rejection, wrong rail, and final erasure.
"""
import csv,io
from pathlib import Path
from check_dualrail_counts import EXPECTED,get
def main():
    out=io.StringIO(newline="")
    w=csv.writer(out,lineterminator="\n")
    w.writerow("sweep,logical_input,delay_us,attempts,failed_prep,prep_accepted,out00,out01,out10,out11,ambiguous,correct,flipped,erased".split(","))
    for key in EXPECTED:
        (scale,j),_,_,rows=get(key)
        for t,c in sorted(rows.items()):
            nums=[c[x+"_counts"] for x in ("00","01","10","11","A")]
            w.writerow([scale,j,str(t),c["all_shots"],c["FSP_counts"],c["total_counts"],*nums,nums[1+j],nums[2-j],nums[0]+nums[3]+nums[4]])
    dest=Path(__file__).resolve().parent/"basis_counts_64.csv"
    buf=out.getvalue().encode("ascii")
    if dest.exists():
        assert dest.read_bytes()==buf, "prior output differs; not overwriting"
    else:
        dest.write_bytes(buf)
    print("64 basis-preparation rows plus header:", dest.name, len(buf), "bytes")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Checks require Python without -O.")
    main()
