import matplotlib.pyplot as plt
import os


def render_formula(formula, output_path):

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    # Smaller figure for cleaner rendering
    fig = plt.figure(
        figsize=(6, 1.2),
        dpi=180
    )

    fig.patch.set_facecolor("#141823")

    ax = plt.gca()
    ax.set_facecolor("#141823")
    plt.axis("off")

    plt.text(
        0.5,
        0.5,
        rf"${formula}$",
        fontsize=30,
        color="white",
        ha="center",
        va="center"
    )

    plt.savefig(
        output_path,
        bbox_inches="tight",
        pad_inches=0.08,
        facecolor="#141823",
        transparent=False
    )

    plt.close(fig)