"""Draw the normalized two- and three-channel forbidden bodies."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon


INK = "#182b3e"
EDGE = "#355c75"
GRID = "#a6b8c4"
BLUE = "#dcecf4"
ACCENT = "#a24624"
ACCENT_FILL = "#f6cfb7"


def draw_hexagon(ax):
    vertices = [(-1, -0.5), (0, -1), (1, -0.5), (1, 0.5), (0, 1), (-1, 0.5)]
    ax.add_patch(Polygon(vertices, facecolor=BLUE, edgecolor=EDGE, lw=1.7, zorder=2))
    ax.axhline(0, color=GRID, lw=0.85, zorder=3)
    ax.axvline(0, color=GRID, lw=0.85, zorder=3)
    ax.set(
        xlim=(-1.29, 1.29),
        ylim=(-1.21, 1.21),
        aspect="equal",
        xlabel=r"$u$",
        ylabel=r"$y$",
        xticks=[-1, 0, 1],
        yticks=[-1, -0.5, 0, 0.5, 1],
        yticklabels=[r"$-1$", r"$-1/2$", r"$0$", r"$1/2$", r"$1$"],
    )
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color(GRID)
    ax.tick_params(color=GRID, labelcolor=INK, length=3)
    ax.set_title("(a)  Two channels", loc="left", pad=10)


def draw_double_frustum(ax):
    # Coordinates are (u, z1, z2). The projection points towards positive
    # z1, z2 and u, exposing the u + z1 = 2 facet on the upper half.
    screen = np.array([[0, 0.82, -0.64], [1.65, -0.33, -0.33]])
    toward_viewer = -np.cross(screen[0], screen[1])
    section = np.array([[-2, -2], [0, -2], [2, 0], [2, 2], [0, 2], [-2, 0]])

    def slice_vertices(u):
        width = 1 - abs(u) / 2
        return np.column_stack((np.full(len(section), u), width * section))

    def project(points):
        return np.asarray(points) @ screen.T

    def add_face(face, facecolor, edgecolor=EDGE, linewidth=1.25):
        ax.add_patch(Polygon(project(face), facecolor=facecolor,
                             edgecolor=edgecolor, lw=linewidth, joinstyle="round"))

    slices = {u: slice_vertices(u) for u in (-1, 0, 1)}
    axis_x = -2.10
    for u in slices:
        height = project([u, 0, 0])[1]
        ax.plot([axis_x, 0], [height, height], color=GRID, lw=0.75, ls=(0, (3, 3)), zorder=0)
        ax.plot([axis_x - 0.045, axis_x + 0.045], [height, height], color=EDGE, lw=0.9)
        ax.text(axis_x - 0.11, height, "$" + str(u) + "$", ha="right", va="center")
    ax.annotate("", xy=(axis_x, 1.91), xytext=(axis_x, -1.80),
                arrowprops=dict(arrowstyle="->", color=EDGE, lw=0.9))
    ax.text(axis_x, 2.02, r"$u$", ha="center", va="bottom")

    featured = None
    for lower, upper in [(-1, 0), (0, 1)]:
        for index, first in enumerate(section):
            next_index = (index + 1) % len(section)
            edge = section[next_index] - first
            normal = np.array([lower + upper, edge[1] / 2, -edge[0] / 2])
            if normal @ toward_viewer <= 0:
                continue
            face = np.concatenate((slices[lower][[index, next_index]],
                                   slices[upper][[next_index, index]]))
            if upper == 1 and index == 2:
                featured = face
            else:
                shade = "#d9eaf2" if normal[2] > 0 else "#bad7e6"
                add_face(face, shade)
    add_face(slices[1], "#e7f1f6")
    add_face(featured, ACCENT_FILL, ACCENT, 1.45)

    # The lower base lies in u = 0; the upper base is the half-sized copy in u = 1.
    for vertices, length, label_position in [
        (featured[:2], 2, (1.48, -1.27)),
        (featured[2:], 1, (1.21, 1.47)),
    ]:
        base = project(vertices)
        ax.plot(*base.T, color=ACCENT, lw=2.25, solid_capstyle="round")
        ax.annotate(
            "Length $" + str(length) + "$", xy=base.mean(axis=0), xytext=label_position,
            color=ACCENT, fontsize=10, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8, shrinkB=3),
        )
    ax.annotate(
        r"Facet $u+z_1=2$", xy=project(featured.mean(axis=0)), xytext=(1.57, 0.41),
        color=ACCENT, fontsize=10, ha="left", va="center",
        arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8, shrinkB=5),
    )
    ax.set(xlim=(-2.51, 2.71), ylim=(-2.50, 2.55), aspect="equal")
    ax.set_axis_off()
    ax.set_title("(b)  Three channels", loc="left", pad=10)


def main():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.labelcolor": INK,
        "axes.titlecolor": INK,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "text.color": INK,
    })
    fig, axes = plt.subplots(1, 2, figsize=(9.1, 4.4), width_ratios=(0.82, 1.23))
    fig.subplots_adjust(left=0.08, right=0.985, top=0.87, bottom=0.20, wspace=0.20)
    draw_hexagon(axes[0])
    draw_double_frustum(axes[1])
    for ax, formula in zip(axes, [
        r"$|u|\leq 1,\quad |y|\leq 1-|u|/2$",
        r"$z\in(1-|u|/2)P_{(1,1)},\quad |u|\leq 1$",
    ]):
        position = ax.get_position()
        fig.text((position.x0 + position.x1) / 2, 0.052, formula, ha="center", va="bottom")
    fig.savefig(Path(__file__).with_name("forbidden_bodies.png"), dpi=300, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
