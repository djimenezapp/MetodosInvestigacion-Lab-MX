"""Colores, tipografía y utilidades compartidas por los scripts del libro."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

GUINDA, DORADO, VERDE, GRIS, AMBAR = "#6C1D45", "#B38E5D", "#1F6F6B", "#6B6B6B", "#B5651D"
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "libro", "figuras")
for f in fm.findSystemFonts():
    if "FiraSans-Regular" in f or "FiraSans-SemiBold.ttf" in f:
        fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": ["Fira Sans", "DejaVu Sans"], "font.size": 10, "axes.spines.top": False,
    "axes.spines.right": False, "axes.edgecolor": GRIS, "axes.labelcolor": "#2B2B2B",
    "xtick.color": GRIS, "ytick.color": GRIS, "pdf.fonttype": 42})

def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, nombre + ".pdf"))
    plt.close(fig)
