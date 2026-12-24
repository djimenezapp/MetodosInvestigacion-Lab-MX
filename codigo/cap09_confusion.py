"""Capítulo 9. Confusión: café, tabaco y cáncer de pulmón (datos ficticios)."""
from comun import *
# estrato: (casos con café, total con café, casos sin café, total sin café)
E = {"Fumadores": (80, 800, 20, 200), "No fumadores": (2, 200, 8, 800)}
tot = [sum(v[i] for v in E.values()) for i in range(4)]
rr = lambda a, n1, c, n0: (a/n1)/(c/n0)
print("Crudo:", tot, "riesgos %.3f vs %.3f  RR=%.2f" % (tot[0]/tot[1], tot[2]/tot[3], rr(*tot)))
for k, v in E.items(): print(k, "RR=%.2f" % rr(*v))
num = sum(a*n0/(n1+n0) for a, n1, c, n0 in E.values()); den = sum(c*n1/(n1+n0) for a, n1, c, n0 in E.values())
print("RR de Mantel-Haenszel: %.2f" % (num/den))
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.7), sharey=True, gridspec_kw={"width_ratios": [1, 1.9]})
axs[0].bar([0, 1], [100*tot[0]/tot[1], 100*tot[2]/tot[3]], color=[GUINDA, DORADO], width=.7)
axs[0].set_xticks([0, 1], ["Café", "Sin café"]); axs[0].set_title("Todos juntos", fontsize=10)
x = [0, 1, 2.6, 3.6]; y = [100*E[k][i]/E[k][i+1] for k in E for i in (0, 2)]
axs[1].bar(x, y, color=[GUINDA, DORADO]*2, width=.7)
axs[1].set_xticks(x, ["Café", "Sin café"]*2); axs[1].set_title("Fumadores                      No fumadores", fontsize=10)
for ax, xs, ys in ((axs[0], [0, 1], [100*tot[0]/tot[1], 100*tot[2]/tot[3]]), (axs[1], x, y)):
    for a, b in zip(xs, ys): ax.text(a, b+.2, f"{b:.1f}%", ha="center")
axs[0].set_ylabel("Riesgo de cáncer (%)")
axs[0].set_ylim(0, 11.5)
guardar(fig, "cap09_confusion")
