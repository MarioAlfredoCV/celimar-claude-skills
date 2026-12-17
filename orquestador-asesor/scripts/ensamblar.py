#!/usr/bin/env python3
"""Une archivos en orden, sin reescribirlos. Uso: ensamblar.py salida.md parte1.md parte2.md ..."""
import glob
import sys

partes = [f for p in sys.argv[2:] for f in (sorted(glob.glob(p)) or [p])]
txt = "\n\n---\n\n".join(open(f, encoding="utf-8-sig").read().strip() for f in partes)
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(txt + "\n")
print(f"{sys.argv[1]}: {len(partes)} partes")
