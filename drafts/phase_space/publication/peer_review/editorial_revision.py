"""Second set of changes to round-one Letter; compatible with the earlier revision script."""
from pathlib import Path
import subprocess,sys
p=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(p/"peer_review"/"revise_main.py")],check=True)
path=p/"main.tex"
s=path.read_text(encoding="utf8")
pairs=[
("the sharp limiting ratio of twice the negative volume to the half-order Husimi defect is",r"the supremum of twice the negative volume divided by the half-order Husimi defect tends to"),
("No energy or support bound enters the unrestricted supremum.",r"No energy or support bound enters the unrestricted supremum. If the excess entropy is $\Delta h_{1/2}$, then $\D=\exp(\Delta h_{1/2})-1$."),
("His separated-packet example exhibits",r"The logarithmic form of the conjecture compares $\log(1+\N)$ with $\log(1+\D)$. His separated-packet example exhibits"),
("A Green-function estimate compares the negative projection with this angular average,",r"Represent the negative projection by the center value of a circle in the complex value plane. Its boundary average gives the Husimi increment. A Green-function estimate controls the difference,"),
("All fixed positive integer moments of photon number can vanish along this construction. Small mean photon number alone therefore cannot select the relevant basis size.",r"All fixed positive integer moments of photon number can vanish along this construction. The vacuum can thus approximate the state well in trace distance while missing its leading negativity. Choosing a centered basis to retain the relative negativity requires information beyond the mean photon number. The finite cats in Fig.~\ref{fig:loss} provide another family approaching the same crossover."),
("At $\\eta\\le1/2$ all output Wigner functions are nonnegative.",r"At $\eta=1/2$ the Wigner density is $2q_\rho(\sqrt{2}\alpha)$, and further loss preserves positivity \cite{MogilevtsevTycKorolkova2009,CahillGlauber1969Distribution}."),
("Centered cutoff versus the logarithm of the input defect bound. The middle curve gives the limiting efficiency of one family. The gap to the unrestricted upper bound represents an unresolved optimization.",r"Asymptotic centered-cutoff efficiency versus $c=\lim M/L_\delta$. Solid segments show proven vanishing for $c<1$ and recovery for $c\ge2$. The increasing curve for $1<c<2$ is a construction lower bound. The shaded gap to the dashed upper bound and the value at $c=1$ are unresolved."),
("The question connects a directly measurable distribution", "The question connects a distribution sampled by heterodyne detection"),
]
for a,b in pairs:
    assert a in s,a
    s=s.replace(a,b)
path.write_text(s,encoding="utf8")
