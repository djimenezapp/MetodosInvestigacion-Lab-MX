"""Práctica 3. Genera la base simulada (sucia y limpia) y calcula las respuestas.
Los datos son SIMULADOS con fines didácticos; no provienen de pacientes."""
import os
import numpy as np, pandas as pd
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos"); os.makedirs(D, exist_ok=True)
r = np.random.default_rng(2027); n = 120
edad = np.clip(np.round(r.normal(27, 6, n)), 18, 45).astype(int)
esc = r.choice([1, 2, 3, 4], n, p=[.2, .35, .3, .15])
con = np.clip(r.poisson(3 + .7*esc), 0, 12)
hie = (r.random(n) < np.clip(.25 + .09*con, 0, .95)).astype(int)
hb = np.round(r.normal(11.2 + .8*hie, 1.1, n), 1)
L = pd.DataFrame(dict(folio=[f"E{i:03d}" for i in range(1, n+1)], edad=edad, escolaridad=esc, controles=con, hierro=hie, hb=hb))
L.to_csv(os.path.join(D, "practica3_limpia.csv"), index=False)
S = L.astype(object).copy()
S.loc[7, "edad"] = f"{L.edad[7]}{L.edad[7] % 10}"            # dedo pegado
S.loc[22, "hierro"] = "si" if L.hierro[22] else "no"
S.loc[41, "escolaridad"] = {1: "Primaria", 2: "Secundaria", 3: "Preparatoria", 4: "Licenciatura"}[L.escolaridad[41]]
S.loc[58, "hb"] = int(round(L.hb[58]*10))                    # g/L en lugar de g/dL
S.loc[73, "hb"] = str(L.hb[73]).replace(".", ",")
S.loc[96, "controles"] = 99
S = pd.concat([S.iloc[:34], S.iloc[[33]], S.iloc[34:110], S.iloc[[109]], S.iloc[110:]])   # dos duplicados
S.to_csv(os.path.join(D, "practica3_sucia.csv"), index=False)
print("Filas en la base sucia:", len(S), " limpia:", len(L))
for i, v in ((7, "edad"), (22, "hierro"), (41, "escolaridad"), (58, "hb"), (73, "hb"), (96, "controles")):
    print(" ", L.folio[i], v, S[S.folio == L.folio[i]][v].iloc[0], "->", L[v][i])
print("  duplicados:", L.folio[33], L.folio[109])
L["anemia"] = (L.hb < 11).astype(int)
print("Anemia:", L.anemia.sum(), "de", n, round(100*L.anemia.mean(), 1), "%")
print("Edad: media %.1f DE %.1f mediana %.1f" % (L.edad.mean(), L.edad.std(), L.edad.median()))
print("Hb: media %.2f DE %.2f mediana %.1f" % (L.hb.mean(), L.hb.std(), L.hb.median()))
print(L.escolaridad.value_counts().sort_index().to_dict())
t = pd.crosstab(L.hierro, L.anemia, margins=True); print(t)
print(pd.crosstab(L.hierro, L.anemia, normalize="index").mul(100).round(1))
