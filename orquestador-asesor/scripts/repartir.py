#!/usr/bin/env python3
"""Arma lotes de extracción por tiempo.
Uso: repartir.py f1 f2 ... [--grupos "a,b;c,d"] [--seg-por-mil 4] [--min-ahorro 60]
4 s por mil tokens es la lectura estimada de Sonnet medium (una medición); ajusta si mides otra."""
import argparse
import os

ap = argparse.ArgumentParser()
ap.add_argument("fuentes", nargs="+")
ap.add_argument("--grupos", default="")
ap.add_argument("--seg-por-mil", type=float, default=4.0)
ap.add_argument("--min-ahorro", type=float, default=60.0)
a = ap.parse_args()

tok = {f: os.path.getsize(f) / 3.6 for f in a.fuentes}
por_nombre = {os.path.basename(f): f for f in a.fuentes}
unidades, usados = [], set()
for g in filter(None, a.grupos.split(";")):
    m = [por_nombre[x.strip()] for x in g.split(",") if x.strip() in por_nombre]
    if m:
        unidades.append(m)
        usados.update(m)
unidades += [[f] for f in a.fuentes if f not in usados]
peso = lambda u: sum(tok[f] for f in u)
total_s = sum(tok.values()) / 1000 * a.seg_por_mil
n = 1
while n < len(unidades) and total_s / n - total_s / (n + 1) >= a.min_ahorro:
    n += 1
lotes = [[] for _ in range(n)]
for u in sorted(unidades, key=peso, reverse=True):
    min(lotes, key=lambda l: sum(tok[f] for f in l)).extend(u)
print(f"total ~{sum(tok.values()):,.0f} tokens; lotes: {n}")
for i, l in enumerate(lotes, 1):
    t = sum(tok[f] for f in l)
    print(f"lote {i}: ~{t:,.0f} tokens (~{t / 1000 * a.seg_por_mil:,.0f} s): " + ", ".join(os.path.basename(f) for f in l))
