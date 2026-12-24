"""Capítulo 7. Tamaño de muestra y sesgo del muestreo por conveniencia."""
from math import ceil, sqrt
import numpy as np
from scipy.stats import norm
from comun import *

z = norm.ppf(0.975)
def n_proporcion(p, d, N=None):
    n = z**2 * p * (1 - p) / d**2
    return n if N is None else n / (1 + (n - 1) / N)

n0 = n_proporcion(0.30, 0.05); nf = n_proporcion(0.30, 0.05, 800)
print("Proporción p=0.30, d=0.05:", round(n0, 1), "->", ceil(n0))
print("Con población finita N=800:", round(nf, 1), "->", ceil(nf))
print("Con 10% de pérdidas:", ceil(ceil(nf) / 0.90))
print("p=0.50, d=0.05:", ceil(n_proporcion(0.5, 0.05)))
for d in (0.10, 0.05, 0.03, 0.02):
    print("  precisión", d, "->", ceil(n_proporcion(0.30, d)))

def n_dos_prop(p1, p2, potencia=0.80):
    zb = norm.ppf(potencia); pm = (p1 + p2) / 2
    return (z*sqrt(2*pm*(1-pm)) + zb*sqrt(p1*(1-p1) + p2*(1-p2)))**2 / (p1 - p2)**2
print("Dos proporciones 0.35 vs 0.20, potencia 80%:", ceil(n_dos_prop(0.35, 0.20)), "por grupo")
print("Dos proporciones 0.35 vs 0.20, potencia 90%:", ceil(n_dos_prop(0.35, 0.20, .9)), "por grupo")
def n_medias(sd, dif, potencia=0.80):
    return 2 * (z + norm.ppf(potencia))**2 * sd**2 / dif**2
print("Dos medias, sd=500 g, dif=150 g:", ceil(n_medias(500, 150)), "por grupo")

# Población simulada: 10 000 embarazadas; las que acuden a consulta tienen menos anemia
rng = np.random.default_rng(2026)
N = 10_000
acude = rng.random(N) < 0.6
anemia = rng.random(N) < np.where(acude, 0.20, 0.45)
print("Prevalencia real:", round(anemia.mean(), 3), " entre las que acuden:", round(anemia[acude].mean(), 3))
azar = [anemia[rng.choice(N, 300, replace=False)].mean() for _ in range(2000)]
ids = np.flatnonzero(acude)
conv = [anemia[rng.choice(ids, 300, replace=False)].mean() for _ in range(2000)]
print("Media de 2000 muestras al azar:", round(np.mean(azar), 3), " por conveniencia:", round(np.mean(conv), 3))
fig, ax = plt.subplots(figsize=(6.2, 2.9))
b = np.arange(0.10, 0.42, 0.01)
ax.hist(np.array(conv), b, color=AMBAR, alpha=.8); ax.hist(np.array(azar), b, color=VERDE, alpha=.8)
top = ax.get_ylim()[1]
ax.axvline(anemia.mean(), color=GUINDA, lw=2)
ax.text(anemia.mean() + .045, top*.97, "Prevalencia real", color=GUINDA, va="top")
ax.annotate("", (anemia.mean(), top*.93), (anemia.mean() + .043, top*.93), arrowprops=dict(arrowstyle="->", color=GUINDA))
ax.text(.10, top*.75, "Por conveniencia\n(solo consulta)", color=AMBAR)
ax.text(.355, top*.55, "Al azar", color=VERDE)
ax.set_xlabel("Prevalencia de anemia estimada en cada muestra (n = 300)"); ax.set_ylabel("Número de muestras")
ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, 0))
guardar(fig, "cap07_muestreo")
