"""Capítulo 11. Estadística descriptiva. Datos: Breast Cancer Wisconsin (scikit-learn)."""
import numpy as np, statistics as st
from scipy.stats import norm
from sklearn.datasets import load_breast_cancer
from comun import *

edad = [18, 20, 22, 22, 25]
print("Edad: media", st.mean(edad), "mediana", st.median(edad), "moda", st.mode(edad), "DE", round(st.stdev(edad), 2))
print("  desviaciones al cuadrado:", [round((x-21.4)**2, 2) for x in edad], round(sum((x-21.4)**2 for x in edad), 2))
edad2 = edad[:-1] + [44]
print("Con 44 en vez de 25: media", st.mean(edad2), "mediana", st.median(edad2), "DE", round(st.stdev(edad2), 2))
A = [2900, 3000, 3100, 3100, 3200, 3300]; B = [2100, 2600, 3000, 3200, 3700, 4000]
for n, x in (("A", A), ("B", B)): print("Peso", n, st.mean(x), round(st.stdev(x), 1), "CV%.1f" % (100*st.stdev(x)/st.mean(x)))

df = load_breast_cancer(as_frame=True).frame
df["dx"] = df.target.map({0: "maligno", 1: "benigno"})
print(df.shape); print(df.dx.value_counts(), df.dx.value_counts(normalize=True).round(3))
v = ["mean radius", "mean texture", "mean area"]
print(df[v].agg(["mean", "median", "std"]).round(2))
print(df.groupby("dx")[v].agg(["mean", "median", "std"]).round(2).T)
print(df.groupby("dx")["mean radius"].quantile([.25, .5, .75]).round(2))
print("corr radio-perímetro", round(df["mean radius"].corr(df["mean perimeter"]), 3))
ben, mal = [df.loc[df.dx == k, "mean radius"] for k in ("benigno", "maligno")]
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.9))
bins = np.arange(6, 30, 1)
axs[0].hist(ben, bins, color=VERDE, alpha=.75); axs[0].hist(mal, bins, color=GUINDA, alpha=.7)
axs[0].text(14.5, 70, "Benigno", color=VERDE); axs[0].text(18.8, 34, "Maligno", color=GUINDA)
axs[0].set_xlabel("Radio medio del núcleo"); axs[0].set_ylabel("Número de tumores")
bp = axs[1].boxplot([ben, mal], widths=.55, patch_artist=True, medianprops=dict(color="white", lw=2), flierprops=dict(marker="o", ms=3, mec=GRIS))
for p, c in zip(bp["boxes"], (VERDE, GUINDA)): p.set_facecolor(c); p.set_edgecolor(c)
axs[1].set_xticks([1, 2], ["Benigno", "Maligno"]); axs[1].set_ylabel("Radio medio del núcleo")
guardar(fig, "cap11_radio")

mu, s = 3100, 450
print("P(peso<2500) si N(3100,450): %.3f" % norm.cdf(2500, mu, s))
x = np.linspace(mu-3.6*s, mu+3.6*s, 500); y = norm.pdf(x, mu, s)
fig, ax = plt.subplots(figsize=(6, 2.7))
for k, a in ((3, .18), (2, .35), (1, .65)):
    m = abs(x-mu) <= k*s; ax.fill_between(x[m], y[m], color=DORADO, alpha=a, lw=0)
ax.plot(x, y, color=GUINDA, lw=2)
for k, t in ((1, "68%"), (2, "95%"), (3, "99.7%")):
    h = norm.pdf(mu+k*s, mu, s)
    ax.annotate("", (mu-k*s, h), (mu+k*s, h), arrowprops=dict(arrowstyle="<->", color=GRIS))
    ax.text(mu, h + y.max()*.02, t, ha="center")
ax.set_xticks([mu+k*s for k in range(-3, 4)]); ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.set_xlabel("Peso al nacer (g)")
guardar(fig, "cap11_normal")
