"""Plot G6's proved formulas. Samples are for rendering only."""
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

mpl.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "phase-G6", "font.size": 10,
                     "axes.spines.top": False, "axes.spines.right": False})
lam = np.linspace(0, .5, 501)
r = 2*lam
d = 2*(2-r)/(12-5*r+np.sqrt(144-96*r+13*r*r))
critical = (6-2*r+r*d)*(2-r*d+2*r*d*d)/4
volume = 3-3*lam+lam*lam
fig, (left,right) = plt.subplots(1, 2, figsize=(9.3, 3.6), constrained_layout=True)
for ax in (left,right):
    ax.set_xlim(-.008,.509)
    ax.set_xticks([0, .125, .25, .375, .5], ["0", "1/8", "1/4", "3/8", "1/2"])
    ax.set_xlabel(r"Calibration fraction $\lambda$")
    ax.axvline(.25, color="#a6a9ae", ls=":", lw=1, zorder=0)
    ax.grid(axis="y", color="#e8e9eb", lw=.7)
blue, orange = "#125071", "#984b18"
left.plot(lam, critical, color=blue, lw=2.5, label=r"Optimum $G(\lambda)$")
left.plot(lam, volume, color="#57666d", ls="--", lw=1.4, label="Volume lower bound")
left.plot([0,.25],[3,3], color=orange, lw=2, label="Seven-contact minimum")
left.scatter([.25,.5], [3,2], color=orange, s=21, zorder=4)
left.scatter([.25,.5], [critical[250],critical[-1]], color=blue, s=19, zorder=4)
left.set_ylabel("Critical determinant")
left.set_ylim(1.67,3.12)
left.legend(frameon=False, fontsize=8.4,loc="lower left")
right.plot(lam, volume/critical, color=blue, lw=2.5)
right.scatter([0,.5],[1,volume[-1]/critical[-1]],color=blue,s=22,zorder=3)
right.annotate(f"{volume[-1]/critical[-1]:.5f}",(.5,volume[-1]/critical[-1]),
               xytext=(-5,21),textcoords="offset points",ha="right",color=blue)
right.set_ylabel(r"Lattice packing fraction $\mathrm{vol}(K_\lambda)/(8G)$")
right.set_ylim(.881,1.011)
fig.savefig(Path(__file__).with_name("mix_crossover.svg"),metadata={"Date":None})
