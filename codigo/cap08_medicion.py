"""Capítulo 8. Validez y confiabilidad de una medición."""
import numpy as np
from comun import *

items = np.array([[4,5,4,4],[2,2,3,2],[5,4,5,5],[3,3,3,4],[1,2,1,2],[4,4,5,4]])
k = items.shape[1]
vi = items.var(axis=0, ddof=1); vt = items.sum(axis=1).var(ddof=1)
print("Varianzas de los ítems:", vi.round(3), " suma:", vi.sum().round(3), " varianza del total:", vt.round(3))
print("Alfa de Cronbach:", round(k/(k-1)*(1 - vi.sum()/vt), 3))

a, b, c, d = 40, 10, 5, 45      # dos lectores: ambos +, solo A +, solo B +, ambos -
n = a+b+c+d
po = (a+d)/n; pe = ((a+b)*(a+c) + (c+d)*(b+d))/n**2
print("Kappa: Po=%.2f Pe=%.3f k=%.3f" % (po, pe, (po-pe)/(1-pe)))

VP, FN, FP, VN = 80, 20, 45, 855
print("Sens=%.3f Esp=%.3f VPP=%.3f VPN=%.3f" % (VP/(VP+FN), VN/(VN+FP), VP/(VP+FP), VN/(VN+FN)))
S, E = .80, .95
vpp = lambda p: S*p/(S*p + (1-E)*(1-p))
for p in (.01, .02, .10, .30, .50): print("  prevalencia %.2f -> VPP %.3f" % (p, vpp(p)))
p = np.linspace(.001, .6, 300)
fig, ax = plt.subplots(figsize=(5.8, 2.8))
ax.plot(p, vpp(p), color=GUINDA, lw=2.2)
for q, dx, dy in ((.01, .03, -.03), (.10, .025, -.05), (.30, .02, -.09)):
    ax.plot(q, vpp(q), "o", color=DORADO); ax.text(q+dx, vpp(q)+dy, f"{q:.0%} → {vpp(q):.0%}")
ax.set_xlabel("Prevalencia de la enfermedad"); ax.set_ylabel("Valor predictivo positivo")
f = matplotlib.ticker.PercentFormatter(1, 0); ax.xaxis.set_major_formatter(f); ax.yaxis.set_major_formatter(f)
ax.set_ylim(0, 1.02)
guardar(fig, "cap08_vpp")
