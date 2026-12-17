# Plantilla de la sección "Organización" del plan

Esto es lo que la skill **inyecta** en el plan que plan-first presenta al usuario, cuando la estrategia es distinta de "ninguna". No repitas aquí el resto del plan (objetivo, supuestos, pasos): eso ya lo maneja plan-first. Rellena los siete elementos; el séptimo es obligatorio y va **por adelantado**. Lo que sigue el roster por defecto se declara sin más; cada desviación lleva su razón en una línea.

## Molde

```
### Organización del trabajo (multiagente)

1. Estrategia: <solo-asesor | solo-orquestador | combinada>
   Por qué: <1-2 frases ancladas a las señales de la tarea>

2. Agente líder: yo (hilo principal).
   Haré: planificar, redactar los briefs, delegar, correr los scripts, redactar la
   síntesis y repartir correcciones. No procesaré el material crudo.

3. Roster de modelos y esfuerzos (versión más reciente de cada familia):
   - Hilo principal — modelo y esfuerzo de la SESIÓN: recomendado <Opus alto /
     Sonnet máximo en solo-asesor>. No lo cambio por mi cuenta: si no coincide, te
     propongo el cambio y tú lo apruebas [o te pido que lo cambies tú].
   - Subagentes (los fijo yo):
     [Combinada]
     · Extractores (×N): Sonnet · medium
     · Workers de piezas (×M): Sonnet · medium
     · Revisor interno: Opus · medium
     · Revisor externo: Fable · medium (solo si algo sale a terceros; sin cuota de
       Fable, Opus · high, y lo cambio yo)
     [Solo-orquestador]
     · Workers y extractores: Haiku · max (high si la pieza es estructurada, de poco
       riesgo y con pocas decisiones)
     [Solo-asesor]
     · Asesor: <Opus·medium | Fable·medium> — <razón>
     [Deja solo el bloque de la estrategia elegida.]

4. Subagentes y descomposición: <N extractores, M workers>.
   - Extractor j → <fuentes>
   - Worker k → <2 o 3 piezas>; piloto: <las 2 piezas más difíciles>

5. Briefs (una línea cada uno): qué recibe, qué entrega y bajo qué estándar.

6. QA: <scripts sobre todo; muestra interna (semilla n); revisor interno: piloto,
   muestra y síntesis; revisor externo: todo lo que sale a terceros>. Una ronda de
   corrección por etapa, según la causa.

7. Ronda de revisiones (por adelantado): cuando entregue la v1 y me pidas cambios,
   los repartiré según la causa (extractor, worker o yo) y decidiré si el cambio
   amerita reactivar a un revisor.
```

## Ejemplo rellenado (solicitud mixta: 8 reuniones → 8 fichas y un informe)

```
### Organización del trabajo (multiagente)

1. Estrategia: combinada (mixta).
   Por qué: 8 fichas independientes más un informe que consolida 8 hilos de correo,
   un contrato y una tabla; una ficha y una carta salen a terceros.

2. Agente líder: yo. Escribiré el informe desde las extracciones; no leeré los
   correos ni las reuniones.

3. Roster: líder Opus alto (sesión). 2 extractores Sonnet · medium, 4 workers
   Sonnet · medium, revisor interno Opus · medium, revisor externo Fable · medium.

4. Extractores: correos 1-4 y contrato; correos 5-8 y tabla.
   Workers: 2 fichas cada uno; el piloto son las reuniones 3 y 7 (las de más
   cambios de fecha).

5. Briefs: cada worker recibe solo sus reuniones y entrega una ficha por archivo;
   cada extractor entrega un archivo con cita y línea.

6. QA: scripts al 100 %; muestra de 2 entre las 5 fichas internas restantes
   (semilla 7); el revisor interno ve piloto, muestra, informe y tabla; el externo,
   la carta y la ficha del proveedor. Correcciones según la causa.

7. Ronda de revisiones: según la causa; reactivo al revisor solo en cambios de fondo.
```

## Ejemplo rellenado (combinada con extractores: 600 facturas)

```
3. Roster: líder Opus alto. Extractores Sonnet · medium; 1 worker Sonnet · medium
   (informe de gasto); revisor interno Opus · medium.
4. Extractores: lotes de facturas con repartir.py; cada uno guarda un CSV y me
   devuelve solo ruta, conteo y dudosas.
5. El worker arma el informe desde los CSV (no paso yo por los datos).
6. QA: script (esquema, fechas, montos presentes en cada factura, totales por rubro);
   el revisor interno ve una muestra de registros contra sus facturas y el informe.
```

Cada desviación del roster va declarada en el punto 3 con su razón. Si crees que hace falta salirte de las barandillas de SKILL.md, propónlo como excepción en el punto 3 y espera el visto bueno del usuario.
