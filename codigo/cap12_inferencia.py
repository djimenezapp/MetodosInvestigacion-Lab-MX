"""Capítulo 12. Intervalos de confianza y pruebas de hipótesis."""
import numpy as np
from scipy import stats
from sklearn.datasets import load_breast_cancer
from comun import *

z = stats.norm.ppf(.975)
p, n = 72/240, 240; ee = (p*(1-p)/n)**.5
print("IC95 de 72/240: %.3f (%.3f a %.3f) EE=%.4f" % (p, p-z*ee, p+z*ee, ee))
ee = 450/100**.5
print("IC95 media 3100, DE 450, n=100: EE=%.1f, %.0f a %.0f (z)" % (ee, 3100-z*ee, 3100+z*ee))

T = np.array([[18, 82], [36, 84]])        # filas: con hierro / sin hierro; columnas: anemia / sin anemia
chi, pv, gl, esp = stats.chi2_contingency(T, correction=False)
print("Ji cuadrada: %.3f gl=%d p=%.4f" % (chi, gl, pv)); print(esp.round(2))
print("  proporciones", (T[:, 0]/T.sum(1)).round(3))
F = [[1, 9], [6, 4]]
print("Fisher:", round(stats.fisher_exact(F)[1], 4), "esperados", stats.contingency.expected_freq(F))

df = load_breast_cancer(as_frame=True).frame
mal, ben = df.loc[df.target == 0, "mean radius"], df.loc[df.target == 1, "mean radius"]
t = stats.ttest_ind(mal, ben, equal_var=False); ic = t.confidence_interval()
print("Welch: dif=%.2f t=%.2f gl=%.1f p=%.2e IC %.2f a %.2f" % (mal.mean()-ben.mean(), t.statistic, t.df, t.pvalue, ic.low, ic.high))
print("Mann-Whitney p=%.2e" % stats.mannwhitneyu(mal, ben).pvalue)

# Significancia estadística y clínica: 1 mmHg de diferencia
for m in (50, 500, 5000):
    d = 1; e = 12*(2/m)**.5
    print("dif 1 mmHg, DE 12, n=%d por grupo: p=%.4f, IC %.2f a %.2f" % (m, 2*stats.norm.sf(d/e), d-z*e, d+z*e))
print("Al menos un falso positivo en 20 pruebas: %.3f" % (1-.95**20))

rng = np.random.default_rng(7)
fig, ax = plt.subplots(figsize=(6, 3.1)); fuera = 0
for i in range(50):
    q = rng.binomial(240, .30)/240; e = (q*(1-q)/240)**.5
    ok = q-z*e <= .30 <= q+z*e; fuera += not ok
    ax.plot([i, i], [q-z*e, q+z*e], color=VERDE if ok else GUINDA, lw=1.6 if ok else 2.6); ax.plot(i, q, "o", ms=3, color=VERDE if ok else GUINDA)
print("Intervalos que no contienen 30%:", fuera, "de 50")
ax.axhline(.30, color=DORADO, lw=1.8); ax.set_xlabel("Muestra (50 estudios repetidos de n = 240)"); ax.set_ylabel("Prevalencia estimada")
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, 0))
guardar(fig, "cap12_intervalos")
