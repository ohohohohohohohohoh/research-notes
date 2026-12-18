"""Initial freeze, project-wide topical screen, and subsequent hash verification."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import difflib
import json
import shutil
import sys
import tempfile
import itertools
import subprocess

PUB = Path(__file__).resolve().parents[1]
ROOT = PUB.parent
SRC = ROOT / "wigner_husimi"
FROZEN = PUB / "frozen_sources"
RECORD = PUB / "source_manifest.json"
def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def verify():
    records = json.loads(RECORD.read_text(encoding="utf-8"))["files"]
    if not records:
        raise ValueError("Empty snapshot manifest")
    for row in records:
        frozen = PUB / row["frozen"]
        if digest(frozen) != row["sha256"]:
            raise ValueError(f"Integrity failure: {frozen}")
    print(f"SHA-256 verified for {len(records)} frozen research files.")
    # The companion notes have evolved since the freeze. Compare them on request.
    if "--compare-current" in sys.argv:
        changed = [r["path"] for r in records if not (ROOT / r["path"]).exists()
                   or digest(ROOT / r["path"]) != r["sha256"]]
        print("Current companions differing from snapshot:", changed)

def main():
    if RECORD.exists():
        verify()
        return
    records = []
    FROZEN.mkdir(exist_ok=True)
    topics = {"coherent_uniform":"Single-mode coherent boundary; laboratory-frame cutoff", "coherent_multimode":"Fixed finite-mode sharp constant and tangent obstruction", "coherent_cutoff":"Fixed-origin polynomial cutoff checks", "loss_output":"Output-defect, mixed input, fixed loss", "loss_cutoff":"Input-defect crossover and centered cutoff Q06", "escape":"Escape directions and near-Fock extremization", "photon":"One-photon variations", "midpoint":"Reflection midpoint and interval certificate", "global_half":"Global half-order reformulations", "proof":"Other orders, examples, failure of stronger comparisons", "squeeze":"Exploratory squeezing optimization", "half_order":"Exploratory finite family searches", "structured_far":"Separated packet numerical exploration", "verify":"Identities accompanying early phase-space notes"}
    for path in sorted(SRC.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        dst = FROZEN / path.relative_to(SRC)
        dst.parent.mkdir(parents=True,exist_ok=True)
        if dst.exists() and digest(dst) != digest(path):
            raise ValueError(f"Different frozen object already exists: {dst}")
        if not dst.exists(): shutil.copy2(path,dst)
        value = digest(path)
        records.append(dict(path=path.relative_to(ROOT).as_posix(), frozen=dst.relative_to(PUB).as_posix(),sha256=value, version="sha256:"+value[:16],size=path.stat().st_size,mtime_utc=datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(),result=next((v for k,v in topics.items() if path.name.startswith(k)),"Bytecode cache (not primary evidence)")))
    RECORD.write_text(json.dumps(dict(snapshot="Content-addressed local snapshot; no Git repository or historical commit identifiers were available.",files=records),ensure_ascii=False,indent=2),encoding="utf8")
    verify()

def screen():
    import fitz
    text_ext={".tex",".md",".wl",".py",".txt",".bib",".json",".nb",".csv",".yaml",".yml"}
    hits=("husimi","wigner negativity","wigner–husimi","wigner-husimi","gagatsos","wehrl","wigner 负","wigner负")
    rows=[]
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.is_relative_to(PUB) or ".git" in path.parts: continue
        if path.suffix.lower()==".pdf":
            with fitz.open(path) as doc: body="\n".join(page.get_text() for page in doc)
        elif path.suffix.lower() in text_ext: body=path.read_text("utf8",errors="replace")
        else: body=""
        matches=[s for s in hits if s in body.lower()]
        rows.append(dict(path=path.relative_to(ROOT).as_posix(),type=path.suffix.lower(),topic_hits=matches,in_freeze=path.is_relative_to(SRC)))
    (PUB/"reproducibility"/"workspace_screen.json").write_text(json.dumps(rows,ensure_ascii=False,indent=1),encoding="utf8")
    print("Files screened:",len(rows),"outside topical matches:",[r["path"] for r in rows if r["topic_hits"] and not r["in_freeze"]])

def compare():
    """Typeset frozen TeX twice, compare all pages of extracted text, retaining small difference reports."""
    import fitz
    def pages(path):
        with fitz.open(path) as doc:
            return [" ".join(page.get_text().split()) for page in doc]
    rows=[]
    for source in sorted(FROZEN.glob("*.tex")):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            shutil.copy2(source,p/source.name)
            runs=[]
            for _ in range(2):
                c=subprocess.run(["xelatex","-interaction=nonstopmode","-halt-on-error",source.name],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=150)
                runs.append(c.returncode)
                if c.returncode: break
            row={"source":source.name,"compilation_exit":runs}
            if all(i==0 for i in runs):
                original=pages(source.with_suffix(".pdf")); rebuilt=pages(p/(source.stem+".pdf"))
                unmatched=[i for i,(a,b) in enumerate(itertools.zip_longest(original,rebuilt),1) if a!=b]
                row.update(original_pages=len(original),rebuilt_pages=len(rebuilt),changed_text_pages=unmatched)
                if unmatched:
                    differences=list(difflib.unified_diff(" ".join(original).split()," ".join(rebuilt).split(),n=4))
                    (PUB/"reproducibility"/(source.stem+"_pdf_text.diff")).write_text("\n".join(differences),encoding="utf8")
            else: row["tail"]=c.stdout.decode(errors="replace")[-1600:]
            rows.append(row)
    (PUB/"reproducibility"/"pdf_version_comparison.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf8")
    print("PDF comparison",rows)
if __name__=="__main__":
    main()
    if "--screen" in sys.argv: screen()
    if "--compare" in sys.argv: compare()
