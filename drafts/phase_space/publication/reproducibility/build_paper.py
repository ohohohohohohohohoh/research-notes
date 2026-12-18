"""Compile both review PDFs in fresh directories; final PDFs replace earlier builds only on success."""
from pathlib import Path
import argparse
import shutil
import subprocess
import tempfile
PUB=Path(__file__).resolve().parents[1]
def build(stem, allow_locked_root=False):
    logdir=PUB/"reproducibility"/"build"
    logdir.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for name in [stem+".tex","references.bib"]:
            shutil.copy2(PUB/name,tmp/name)
        for name in ["supplement_parts","figures"]:
            shutil.copytree(PUB/name,tmp/name)
        latex=["pdflatex","-interaction=nonstopmode","-halt-on-error",stem+".tex"]
        report=[]
        for cmd in [latex,["bibtex",stem],latex,latex]:
            c=subprocess.run(cmd,cwd=tmp,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            report.append("$ "+" ".join(cmd)+"\n"+c.stdout.decode("utf-8",errors="replace"))
            (logdir/(stem+".transcript.txt")).write_text("\n".join(report),encoding="utf8")
            if c.returncode:
                raise RuntimeError(f"{stem}: {cmd[0]} exited {c.returncode}; see transcript.")
        for ext in [".log",".bbl",".blg",".pdf"]:
            shutil.copy2(tmp/(stem+ext),logdir/(stem+ext))
        try:
            shutil.copy2(tmp/(stem+".pdf"),PUB/(stem+".pdf"))
            print(f"Built {stem}.pdf")
        except PermissionError as exc:
            if allow_locked_root:
                print(f"WARNING: Root {stem}.pdf is locked by another process ([WinError 32]); latest PDF saved to reproducibility/build/{stem}.pdf ({exc})")
            else:
                raise
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--only",choices=["main","supplement"])
    p.add_argument("--allow-locked-root",action="store_true")
    arg=p.parse_args()
    for s in ([arg.only] if arg.only else ["main","supplement"]): build(s, allow_locked_root=arg.allow_locked_root)
