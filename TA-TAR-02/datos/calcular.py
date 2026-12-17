#!/usr/bin/env python3
"""Calcula votacion ponderada, % de esfuerzo Must, Kano y Spearman desde los CSV.
Uso (desde TA-TAR-02/):  python3 datos/calcular.py
Solo biblioteca estandar."""
import csv, math, sys
from collections import Counter
from pathlib import Path

D = Path(__file__).parent
T = D.parent / "tablas"
T.mkdir(exist_ok=True)
NIVEL = {"M": 4, "S": 3, "C": 2, "W": 1}
# filas: respuesta funcional 1..5; columnas: disfuncional 1..5
# 1 me gusta, 2 lo espero, 3 me da igual, 4 lo tolero, 5 me disgusta
KANO = ["QAAAO", "RIIIM", "RIIIM", "RIIIM", "RRRRQ"]

def leer(nombre):
    with open(D / nombre, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def rangos(valores):
    """Rango 1 = valor mas alto; los empates reciben el rango promedio."""
    orden = sorted(valores, reverse=True)
    return [orden.index(v) + (orden.count(v) + 1) / 2 for v in valores]

def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return num / den if den else float("nan")

def tabla(nombre, cab, filas):
    col = "l" * len(cab)
    cuerpo = "\n".join(" & ".join(map(str, f)) + r" \\" for f in filas)
    (T / nombre).write_text(
        f"\\begin{{tabular}}{{{col}}}\n\\hline\n{' & '.join(cab)} \\\\\n\\hline\n"
        f"{cuerpo}\n\\hline\n\\end{{tabular}}\n", encoding="utf-8")

req, votos, kano = leer("requisitos.csv"), leer("votos.csv"), leer("kano.csv")
ids = [r["id"] for r in req]

por_car = {}
for f in kano:
    a, b = int(f["funcional"]), int(f["disfuncional"])
    if not (1 <= a <= 5 and 1 <= b <= 5):
        sys.exit("kano.csv: las respuestas van de 1 a 5.")
    por_car.setdefault(f["caracteristica"], {})[f["participante"]] = KANO[a - 1][b - 1]
if len(por_car) != 8 or any(len(p) < 5 for p in por_car.values()):
    sys.exit("kano.csv: se necesitan 8 caracteristicas con al menos 5 personas cada una.")
filas = []
for car, p in por_car.items():
    c = Counter(p.values())
    # empate en la moda: precedencia M > O > A > I > R > Q
    clase = max("MOAIRQ", key=lambda x: (c[x], -"MOAIRQ".index(x)))
    filas.append((car, *[c[x] for x in "MOAIRQ"], clase))
tabla("kano.tex", [r"Caracter\'istica", "M", "O", "A", "I", "R", "Q", "Clase"], filas)

if len(req) != 20 or any(r["moscow"].strip().upper() not in NIVEL or not r["esfuerzo"] for r in req):
    sys.exit("requisitos.csv: faltan 20 filas con moscow (M/S/C/W) y esfuerzo.")
if len(votos) < 3:
    sys.exit("votos.csv: se necesitan al menos 3 personas.")
for v in votos:
    total = sum(float(v[i] or 0) for i in ids)
    if total <= 0:
        sys.exit(f"votos.csv: {v['participante']} no tiene puntos.")
    if abs(total - 100) > 1e-9:
        # votos.csv conserva la respuesta original; el ajuste se hace solo al calcular
        print(f"AVISO: {v['participante']} suma {total:g}; se ajusta proporcionalmente a 100.")
        for i in ids:
            v[i] = float(v[i] or 0) * 100 / total

moscow = [r["moscow"].strip().upper() for r in req]
esf = [float(r["esfuerzo"]) for r in req]
must = 100 * sum(e for e, m in zip(esf, moscow) if m == "M") / sum(esf)
puntos = [sum(float(v[i] or 0) for v in votos) for i in ids]
rv, rm = rangos(puntos), rangos([NIVEL[m] for m in moscow])
rho = pearson(rm, rv)

tabla("votacion.tex", ["ID", "Puntos", "Rango voto", "MoSCoW", "Rango MoSCoW"],
      [(ids[k], f"{puntos[k]:.2f}", f"{rv[k]:g}", moscow[k], f"{rm[k]:g}")
       for k in sorted(range(20), key=lambda k: rv[k])])

resumen = (f"Esfuerzo Must: {must:.1f}\\,\\% (máximo 60\\,\\%). "
           f"Spearman MoSCoW--votación: $\\rho = {rho:.3f}$.")
(T / "resumen.tex").write_text(resumen + "\n", encoding="utf-8")
print(resumen)
if must > 60:
    print("AVISO: Must supera el 60 % del esfuerzo.")
