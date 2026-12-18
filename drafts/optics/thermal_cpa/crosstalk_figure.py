from pathlib import Path
from math import ceil, log1p, log
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import betainc

def first_output_error(eta, shots=5):
    h = 2 * np.sqrt(eta*(1-eta))/3 + 8 * eta/9
    hi, lo = (1+h)/20, max(0., (1-h)/20)
    if hi == lo:
        return 0.5
    if lo < 1e-15:
        return 0.5/(1+hi)**shots
    k = max(1, ceil(shots * (log1p(hi)-log1p(lo)) /
                    (log(hi/lo) + log1p(lo)-log1p(hi))))
    return (betainc(shots,k,1/(1+hi))+betainc(k,shots,lo/(1+lo)))/2

def plot():
    # Dots use midpoints of certified full-record likelihood intervals.
    # Each interval is narrower than 0.00002 in Bayes error.
    points = np.array([[.2214532872,.411225729278,.411243529324],
                       [.36,.379777414013,.379794341518],
                       [.4756242568,.357713126914,.357729857691],
                       [.6245090501,.334191720308,.334208362374],
                       [.6322869888,.333120738871,.333137382459],
                       [.64,.332075385547,.332092026472],
                       [.7785467128,.316538537297,.316555171783]])
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,
                         "pdf.fonttype":42,"axes.spines.top":False,
                         "axes.spines.right":False})
    fig, ax=plt.subplots(figsize=(6.55,2.55))
    grid=np.linspace(0,.9,401)
    ax.plot(grid*100,[first_output_error(x) for x in grid],lw=1.6,
            color="#197570",label="First output only")
    ax.scatter(points[:,0]*100, points[:,1:].mean(axis=1), color="#9a4327",
               edgecolors="white",linewidth=.45,zorder=3,s=25,
               label="All ten outputs (certified points)")
    ax.axhline(1/3, color="#5d6370",lw=.8,ls="--")
    ax.text(1,1/3+.003,"target 1/3",color="#5d6370",fontsize=8)
    ax.set(xlim=(0,90),ylim=(.295,.512),xlabel="Internal power transfer  (%)",
           ylabel="Five-shot Bayes error")
    ax.set_yticks([.30,.35,.40,.45,.50])
    ax.legend(loc="upper right",frameon=False,fontsize=8)
    ax.grid(axis="y",lw=.3,alpha=.4)
    fig.tight_layout(pad=.5)
    fig.savefig(Path(__file__).with_name("crosstalk_figure.pdf"),bbox_inches="tight")
if __name__ == "__main__":
    plot()
