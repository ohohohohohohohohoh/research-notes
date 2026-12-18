"""Post-round-two clarifications and REVTeX float placement."""
from pathlib import Path
p=Path(__file__).resolve().parents[1]
path=p/"main.tex"
s=path.read_text(encoding="utf8")
s=s.replace("Hence the negative volume comes to leading order from interference below the vacuum background.",r"Vacuum--perturbation interference thus gives $\N$ up to a uniform additive error $o(\D)$.")
s=s.replace("The conjecture away from this neighborhood remains open.","This answers the local question for pure states in the defect topology. The global single-mode conjecture remains open.")
s=s.replace("The resulting relative error in the negative volume can remain substantial after both observables have become small.",r"The maximal normalized negativity depends on how the cutoff grows even as both the entropy excess and the negative volume vanish.")
s=s.replace(r"\begin{figure}[tb]",r"\begin{figure}[!htbp]")
path.write_text(s,encoding="utf8")
path=p/"supplement.tex"
s=path.read_text(encoding="utf8").replace("prl,preprint,amsmath","prl,preprint,notitlepage,amsmath")
path.write_text(s,encoding="utf8")
