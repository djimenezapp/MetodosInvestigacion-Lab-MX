"""Capítulo 13. Medidas de frecuencia, asociación e impacto."""
from math import exp, log, sqrt
from scipy.stats import norm
from comun import *
z = norm.ppf(.975)
def tabla(a, b, c, d):
    r1, r0 = a/(a+b), c/(c+d); rr = r1/r0; or_ = a*d/(b*c)
    s1 = sqrt(1/a-1/(a+b)+1/c-1/(c+d)); s2 = sqrt(1/a+1/b+1/c+1/d)
    dr = r1-r0; s3 = sqrt(r1*(1-r1)/(a+b)+r0*(1-r0)/(c+d))
    ic = lambda m, s: "%.2f a %.2f" % (exp(log(m)-z*s), exp(log(m)+z*s))
    print("riesgos %.3f / %.3f | RR %.2f (%s) | OR %.2f (%s) | DR %.3f (%.3f a %.3f) | FAE %.3f" %
          (r1, r0, rr, ic(rr, s1), or_, ic(or_, s2), dr, dr-z*s3, dr+z*s3, (rr-1)/rr))
    return rr, or_, dr
print("Cohorte (anemia y bajo peso al nacer):"); tabla(30, 170, 20, 380)
print("Casos y controles (humo de leña y EPOC):"); tabla(60, 40, 30, 70)
print("Ensayo (tratamiento/control):"); r = tabla(40, 460, 60, 440); print("  RRR %.3f  NNT %.1f" % (1-r[0], -1/r[2]))
print("OR frente a RR según la frecuencia del evento:")
for r0 in (.01, .05, .10, .30, .40):
    r1 = 2*r0; print("  riesgo basal %.2f, RR 2.0 -> OR %.2f" % (r0, (r1/(1-r1))/(r0/(1-r0))))
print("Tasa de incidencia: 12 casos en 4800 personas-mes =", 12/4800*12*100, "por 100 personas-año")
