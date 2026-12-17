#!/usr/bin/env python3
"""Cuenta hallazgos confirmados y aplica la regla de escalamiento. Uso: hallazgos.py h1.json [h2.json ...]
Si el líder reclasificó, pon el nivel confirmado en "nivel" y el propuesto en "nivel_propuesto"."""
import json
import sys
from collections import Counter

h = [x for f in sys.argv[1:] for x in json.load(open(f, encoding="utf-8-sig"))]
c = Counter(x.get("nivel", "?").lower() for x in h)
print(dict(c))
rebajas = [x for x in h if x.get("nivel_propuesto") and x["nivel_propuesto"] != x.get("nivel")]
for x in rebajas:
    print(f"rebaja: {x.get('archivo')}: {x['nivel_propuesto']} -> {x['nivel']}: {x.get('razon', 'SIN RAZÓN')}")
if c["grave"] >= 1 or c["medio"] >= 2:
    print("DECISIÓN: el mismo revisor revisa el resto del lote; luego se reparten todas las correcciones")
elif c["medio"] == 1:
    print("DECISIÓN: se acepta el lote y se corrige esa pieza")
else:
    print("DECISIÓN: se acepta el lote" + (" y se corrigen los leves" if c["leve"] else ""))
