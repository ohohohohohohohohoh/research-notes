from pathlib import Path
p=Path(__file__).resolve().parents[1]
path=p/"main.tex"
s=path.read_text(encoding="utf8")
s=s.replace("any fixed nonzero loss to a vacuum environment suppresses this ratio to zero.",r"any fixed nonzero vacuum loss drives the ratio of output negativity to input defect to zero.")
s=s.replace(r"Local and remote interference in $z=X+iY=2\bar\alpha$.",r"Local and remote interference. The axes labeled $x,y$ here are $X,Y$ in $z=X+iY=2\bar\alpha$. The Wigner density in this figure is relative to $\dd X\,\dd Y$.")
s=s.replace(r"Asymptotic centered-cutoff efficiency versus",r"Asymptotic centered-cutoff efficiency $\N/\D$ versus")
s=s.replace("A local mean-value bound places it",r"The submean inequality on a disk of radius $(1+|w|)^{-1}$ bounds $\D$ below by a constant times $(1+|w|)^{-2}e^{-|w|^2/2}$. It places a negative interference point")
path.write_text(s,encoding="utf8")
path=p/"supplement_parts"/"loss.tex"
s=path.read_text(encoding="utf8")
s=s.replace(r"Center the output at a point attaining \(T=\max q_\sigma\),",r"The maximum of the continuous Husimi density is attained because the coherent-state matrix elements vanish at infinity (by finite-rank approximation in trace norm). Center the output at a point attaining \(T=\max q_\sigma\),")
path.write_text(s,encoding="utf8")
