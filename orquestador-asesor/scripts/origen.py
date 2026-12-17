#!/usr/bin/env python3
"""Propone la causa de cada hallazgo comparando su cita y cifras con las extracciones.
Uso: origen.py hallazgos.json trabajo/ext_*.md"""
import glob
import json
import re
import sys


def norm(t):
    return re.sub(r"\s+", " ", t).strip().lower()


h = json.load(open(sys.argv[1], encoding="utf-8-sig"))
ext = {f: norm(open(f, encoding="utf-8-sig").read()) for p in sys.argv[2:] for f in glob.glob(p)}
for i, x in enumerate(h, 1):
    cita = norm(x.get("cita", ""))
    datos = re.findall(r"\d{4}-\d\d-\d\d|\d[\d,.]{2,}", x.get("correccion", "") + " " + x.get("cita", ""))
    donde = [f for f, t in ext.items() if (cita and cita[:60] in t)]
    if not donde and datos:
        donde = [f for f, t in ext.items() if all(d.lower() in t for d in datos)]
    causa = ("extracción correcta -> redacción/interpretación (o pieza del worker)" if donde
             else "no está en las extracciones -> extracción (o pieza o encargo si no es síntesis)")
    print(f"{i}. [{x.get('nivel')}] {x.get('archivo')}: {causa}" + (f" [{', '.join(donde)}]" if donde else ""))
