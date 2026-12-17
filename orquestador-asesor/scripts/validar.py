#!/usr/bin/env python3
"""Comprobaciones mecánicas. Uso:
validar.py --fuentes <carpeta> [archivos...] [--csv f.csv --columnas a,b --estados x,y]
           [--palabras archivo=max ...] [--confidenciales lista.txt archivo_externo ...]
lista.txt: una expresión regular por línea. La carpeta de --fuentes debe tener solo fuentes en texto."""
import argparse
import csv
import datetime as dt
import glob
import os
import re
import sys

ap = argparse.ArgumentParser()
ap.add_argument("archivos", nargs="*")
ap.add_argument("--fuentes", required=True)
ap.add_argument("--csv")
ap.add_argument("--columnas")
ap.add_argument("--estados")
ap.add_argument("--palabras", nargs="*", default=[])
ap.add_argument("--confidenciales", nargs="*", default=[])
a = ap.parse_args()


def leer(p):
    return open(p, encoding="utf-8-sig").read()


def norm(t):
    return re.sub(r"\s+", " ", t).strip().lower()


def cifras(t):
    return {re.sub(r"[,\s]", "", m) for m in re.findall(r"\d{1,3}(?:[,\s]\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?", t)}


textos = []
for p in glob.glob(os.path.join(a.fuentes, "*")):
    if not os.path.isfile(p):
        continue
    try:
        textos.append(leer(p))
    except UnicodeDecodeError:
        print(f"AVISO: {p} no es texto UTF-8; pásala a texto o sus citas y cifras saldrán como fallas")
src = " ".join(textos)
src_n, src_c = norm(src), cifras(src)
def celdas(f):
    with open(f, encoding="utf-8-sig", newline="") as fh:
        return "\n".join(v for fila in csv.reader(fh) for v in fila)


fallas = []
for f in a.archivos + ([a.csv] if a.csv else []):
    t = celdas(f) if f.lower().endswith(".csv") else leer(f)
    for q in re.findall(r"[«“\"]([^»”\"\n]{12,})[»”\"]", t):
        if norm(q) not in src_n:
            fallas.append(f"{f}: cita no literal: «{q[:80]}»")
    for d in re.findall(r"\b\d{4}-\d\d-\d\d\b", t):
        try:
            dt.date.fromisoformat(d)
        except ValueError:
            fallas.append(f"{f}: fecha inválida {d}")
    sin_fechas = re.sub(r"\b\d{4}-\d\d-\d\d\b|\b[A-Z]{1,3}-?\d{1,3}\b", " ", t)
    faltan = sorted(c for c in cifras(sin_fechas) if c not in src_c and len(c) > 1)
    if faltan:
        fallas.append(f"{f}: cifras que no están en las fuentes (revisar): {', '.join(faltan[:15])}")
if a.csv:
    rows = list(csv.DictReader(open(a.csv, encoding="utf-8-sig")))
    cols = [c.strip() for c in (a.columnas or "").split(",") if c.strip()]
    if cols and rows and list(rows[0].keys()) != cols:
        fallas.append(f"{a.csv}: columnas {list(rows[0].keys())} != {cols}")
    ok = {e.strip() for e in (a.estados or "").split(",") if e.strip()}
    for i, r in enumerate(rows, 2):
        if ok and r.get("estado", "").strip() not in ok:
            fallas.append(f"{a.csv}:{i}: estado «{r.get('estado')}»")
        fl = (r.get("fecha_limite") or "").strip()
        if fl and not re.fullmatch(r"\d{4}-\d\d-\d\d|no consta.*", fl):
            fallas.append(f"{a.csv}:{i}: fecha_limite «{fl}»")
for p in a.palabras:
    f, mx = p.rsplit("=", 1)
    n = len(re.findall(r"\b[\w%]+\b", re.sub(r"[|#*`>-]", " ", leer(f))))
    if n > int(mx):
        fallas.append(f"{f}: {n} palabras (máximo {mx})")
if a.confidenciales:
    pats = [x.strip() for x in leer(a.confidenciales[0]).splitlines() if x.strip()]
    for f in a.confidenciales[1:]:
        t = leer(f)
        for p in pats:
            m = re.search(p, t, re.I)
            if m:
                fallas.append(f"{f}: término confidencial «{m.group(0)}» ({p})")
print("\n".join(fallas) if fallas else "OK: sin fallas")
sys.exit(1 if fallas else 0)
