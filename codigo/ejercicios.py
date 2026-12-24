"""Comprobación de las respuestas numéricas del solucionario."""
from math import ceil, sqrt, log, exp
import statistics as st
from scipy import stats
z = 1.959964
n = z**2*.25*.75/.04**2; nf = n/(1+(n-1)/1500)
print("7.4", n, ceil(n)); print("7.5", nf, ceil(nf), ceil(ceil(nf)/.85)); print("7.6 k =", 1200/150)
print("8.4", 45/50, 120/150, 45/75, 120/125)
po = 160/200; pe = (85*75+115*125)/200**2; print("8.5", po, pe, (po-pe)/(1-pe))
g = [88, 92, 95, 101, 180]; print("11.4", st.mean(g), st.median(g), round(st.stdev(g), 1))
print("11.5", 3100-2*450, 3100+2*450, "z(4100) =", round((4100-3100)/450, 2))
p = 45/180; e = sqrt(p*(1-p)/180); print("12.4", p, p-z*e, p+z*e)
r = stats.chi2_contingency([[15, 85], [30, 70]], correction=False); print("12.5", r[0], r[1])
a, b, c, d = 24, 96, 15, 165; rr = (a/(a+b))/(c/(c+d)); s = sqrt(1/a-1/(a+b)+1/c-1/(c+d))
print("13.4", a/(a+b), c/(c+d), rr, exp(log(rr)-z*s), exp(log(rr)+z*s))
a, b, c, d = 50, 50, 25, 75; o = a*d/(b*c); s = sqrt(1/a+1/b+1/c+1/d); print("13.5", o, exp(log(o)-z*s), exp(log(o)+z*s))
print("13.6 RRA", .10-.06, "RRR", (.10-.06)/.10, "NNT", 1/(.10-.06))
print("14.5 tos: fumadores", 28/80, "no fumadores", 12/120); print("14.6 tasas", 24/80000*1e5, 18/30000*1e5)
print("14 contingencia:", 18/100, 36/120, 36/54, 36/220, 54/220)
