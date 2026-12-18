from pathlib import Path
p=Path(__file__).resolve().parents[1]/"supplement_parts"
co=p/"coherent.tex"
s=co.read_text(encoding="utf8")
if r"\le\eta:=" in s:
    s=s.replace(r"\eta_\nu",r"\varepsilon_\nu").replace(r"\eta",r"\varepsilon_d")
    s=s.replace(r"parts against \(\Delta k\) and dominated convergence, with",r"parts against \(\Delta k\) and dominated convergence. For \(r>2S\), \(\Delta k=q_M\), so its tail is integrable against a polynomial. We have")
    s=s.replace(r"Fix an integer \(M\ge 1\).",r"Fix an integer \(M\ge 1\), denoting the number of modes (\(s\) in the Letter). The symbol \(M\) in the later one-mode cutoff proof denotes the maximum allowed photon number.")
    co.write_text(s,encoding="utf8")
lo=p/"loss.tex"
s=lo.read_text(encoding="utf8")
if r"\cite{FrankNicolaTilli2023}" not in s:
    s=s.replace("in the proof of their Theorem~3)",r"in the arXiv v3 proof of Theorem~3 in Ref.~\cite{FrankNicolaTilli2023})")
    s=s.replace("their Theorem 3 proof, Eq.~(36),",r"Eq.~(36) of the arXiv v3 proof of Theorem~3 in Ref.~\cite{FrankNicolaTilli2023}")
    lo.write_text(s,encoding="utf8")
