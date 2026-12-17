#!/usr/bin/env python3
"""Sorteo reproducible de la muestra. Uso: muestreo.py pieza1 pieza2 ... --semilla 7"""
import argparse
import random

TABLA = [(8, 2), (15, 3), (25, 5), (50, 8), (90, 13), (150, 20), (280, 32), (500, 50), (1200, 80), (3200, 125)]

ap = argparse.ArgumentParser()
ap.add_argument("piezas", nargs="+")
ap.add_argument("--semilla", type=int, required=True)
a = ap.parse_args()

lote = sorted(a.piezas)
if len(lote) < 2:
    n = len(lote)
else:
    n = next((m for tope, m in TABLA if len(lote) <= tope), 200)
    n = min(n, len(lote))
print(f"lote {len(lote)} piezas; muestra {n}; semilla {a.semilla}")
for p in sorted(random.Random(a.semilla).sample(lote, n)):
    print(p)
