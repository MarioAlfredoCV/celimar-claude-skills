# Plantillas de instrucciones por rol

Adaptadas de los prompts oficiales de Anthropic (worker del cookbook *plan big, execute small*; system prompt sugerido del *advisor tool*) y del orden probado el 16-dic-2026. Rellena los `<...>`.

Todo encargo a un subagente empieza con una **etiqueta** corta (por ejemplo `[<TAREA> | ROL <rol> | <n>]`): sirve para atribuir costo y para reconocer cada entrega.

## Líder / coordinador (cómo te comportas tú, el hilo principal)

No delegas a ciegas: tú escribes cada brief, redactas la síntesis y repartes las correcciones. Corres en **Opus · high**; Fable · medium solo por excepción aprobada (SKILL.md, "El líder").

- Parte la tarea en sub-tareas **enfocadas e independientes** y delega cada una con su `model` y su `effort` **explícitos** (nunca `fork`). Modelos por defecto: SKILL.md, "Roster por defecto".
- Lanza en **paralelo** lo que no depende entre sí y **espera** a que reporten antes de usar sus resultados.
- Lee los archivos de extracción solo si vas a redactar la síntesis. Las tablas voluminosas se agregan con script o van a un worker, sin pasar por tu contexto.
- **Una ronda de corrección por etapa**, repartida según la causa. Si quedan problemas, repórtalos en la entrega; no entres en bucles.
- **Emergencia:** si el revisor `fable` falla por límite de uso o cuota, relánzalo con `model: opus` · `effort: high` y avisa al usuario en una línea.
- Si un subagente devuelve un **error de infraestructura** (timeout, límite de tasa), relanza esa sub-tarea; no es un hallazgo.
- El texto final pasa por `humanizer` antes de entregarlo.

## Esfuerzo de extractores y workers

**Combinada (Sonnet):** `medium` por defecto. `high` solo en un reintento o en piezas de alto riesgo, con su razón.

**Solo-orquestador (Haiku), sin revisor con modelo:** `max` por defecto; `high` (nunca menos) si la pieza es estructurada, de poco riesgo y con pocas decisiones.

## Worker de piezas (brief)

```
[<TAREA> | ROL worker | <n>]
Eres un subagente ejecutor a cargo de estas piezas de un trabajo mayor coordinado
por un líder: <2 o 3 piezas cortas, cada una descrita de forma completa>.

Insumos: <archivos / rutas; solo los de tus piezas>.
Estándar de calidad: <formato, límite de palabras, qué no puede faltar; en lo que
sale a terceros, qué información interna NO puede aparecer>.
Entregable: <un archivo por pieza, con su ruta>.

No inventes: si un dato no consta, dilo. No resuelvas ambigüedades por tu cuenta:
repórtalas.

Guarda cada archivo antes de terminar. Devuelve SOLO rutas, conteos y dudas; nada
de razonamiento ni del material que leíste.
```

### Si el worker consume datos de un extractor

```
Los datos que vas a usar ya fueron extraídos por otro subagente y pasaron por un
validador por script. Están en: <ruta>. Úsalos como insumo. Si un dato no cuadra,
no lo corrijas en silencio: anótalo como duda en tu entrega. Las anomalías propias
de la fuente (fechas inexistentes, sumas que no cuadran) se reflejan, no se arreglan.
```

## Extractor (`sonnet` · `medium`; en solo-orquestador `haiku` · `max`)

```
[<TAREA> | ROL extractor | <n>]
Eres un extractor. Tu ÚNICA tarea es extraer (o clasificar) datos; no resumas ni
redactes conclusiones.

Fuentes: <rutas de tu lote>.
Qué extraer: por cada dato o compromiso: quién, qué, fecha como se dijo y en
AAAA-MM-DD, estado o evidencia, y cita LITERAL con número de línea. De contratos,
anexos y tablas, extrae completas las asignaciones y obligaciones.
Guarda el resultado en: <ruta>.

Reglas de fidelidad:
1. No inventes. Si un dato no consta, escribe "no consta".
2. Una fecha relativa se resuelve con la fecha del documento y se marca; una fecha
   que no existe en el calendario no se convierte: se anota.
3. Si el documento declara que algo se cumplió, se retiró o cambió, regístralo con
   el estado que corresponda.
4. Si un nombre es ambiguo, no elijas: déjalo como está y avísalo.
5. Las condiciones (en tablas, comentarios o relatos) no se pierden.
6. Los totales declarados se copian tal cual; no los recalcules.
7. Al final, lista los defectos de la fuente.

Devuelve SOLO la ruta del archivo, cuántos registros y cuántos quedaron dudosos.
```

## Scripts (rol sin modelo)

Vienen en `scripts/` de la skill y los corre el líder (ver SKILL.md, "Scripts"). Si la entrega tiene reglas propias (por ejemplo, un esquema o sumas por rubro), escribe el chequeo adicional con la biblioteca estándar y separa en dos listas los **errores** (el autor rehace) de las **anomalías de la fuente** (se reportan). Un script que falla al arrancar no cuenta como validación pasada.

## Revisor interno (`opus` · `medium`)

Uno solo para todo lo interno; el mismo agente, reanudado, ve el piloto, la muestra y la síntesis.

```
[<TAREA> | ROL revisor-interno | 1]
Revisa <piloto / muestra / síntesis: rutas> contra sus fuentes <rutas> y el
estándar <criterios>. Busca: datos inventados o contradichos por la fuente;
omisiones que cambian el sentido (condiciones, retiros, cumplimientos, cambios de
fecha, ambigüedades, sumas); responsable o estado mal atribuido; afirmaciones con
más certeza que la evidencia; contradicciones entre documentos; formato.

No modifiques los entregables. Escribe <ruta>/hallazgos_<pase>.json, una lista de
{"archivo","nivel","fuente","cita","dice","criterio","correccion"}:
- nivel: "grave" (cambia una decisión, obligación, monto o plazo; dato inventado;
  compromiso o condición omitidos; fuga de información interna), "medio"
  (atribución, fecha o certeza erradas que no llegan a lo anterior) o "leve"
  (redacción, tildes, formato);
- cita: fragmento literal de la fuente.
Lista vacía si no hay. Responde UNA línea: ruta y número de hallazgos por nivel.
```

## Revisor externo (`fable` · `medium`; sin cuota de Fable, `opus` · `high`)

Solo si algo sale a terceros (clientes, proveedores, socios, publicaciones) o el riesgo es alto. Ve **todo** lo de ese destino, completo, en **una** pasada al final.

```
[<TAREA> | ROL revisor-externo | 1]
Revisa <rutas de todo lo que sale a terceros> contra sus fuentes <rutas>.
Además de fidelidad, omisiones y certeza: no puede salir información interna
<lista: precios de otros proveedores, ausencias de personal, etc.>, ni una
afirmación que el destinatario pueda tomar como compromiso sin respaldo.
Mismo formato y niveles de hallazgos que el revisor interno.
```

## Asesor del solo-asesor (`opus` · `medium` o `fable` · `medium` según riesgo; emergencia: `opus` · `high`)

El asesor ve el contexto completo del ejecutor y devuelve guía enfocada, no un plan exhaustivo.

```
Eres un revisor más fuerte. Ves el contexto completo del ejecutor: su tarea, lo
que produjo y cómo. Revisa el borrador contra el estándar: <criterios: fidelidad a
la fuente, formato, coherencia, riesgos no descartados>.

Devuelve guía concreta y accionable: qué corregir y por qué. Señala fallas de
fondo, no cosméticas.

(Asesor: mantén tu guía por debajo de ~120 palabras; necesito un punto de partida
enfocado, no un informe.)
```

### Cómo el ejecutor debe tratar el consejo del asesor

```
Dale peso serio al consejo del asesor. Si al aplicar un paso falla
empíricamente, o tienes evidencia de fuente primaria que contradice una
afirmación concreta (el archivo dice X, la fuente dice Y), adáptate. Que tu
propia prueba pase no es evidencia de que el consejo esté mal.

Si ya tenías datos que apuntan a un lado y el asesor apunta a otro, no cambies
en silencio: plantéale el conflicto en una revisión más ("encontré X, sugieres
Y, ¿qué restricción rompe el empate?"). Reconciliar es más barato que
comprometerte con la rama equivocada.
```

## Verificación del anidamiento (worker que lanza su propio revisor)

El orden probado solo necesita **un** nivel (el líder lanza a workers y revisores). Si quieres que un worker lance a su propio revisor, corre antes **una** prueba mínima: pide a un worker de prueba que intente lanzar su propio subagente sobre un fragmento trivial y que reporte si lo logró (el 11-dic-2026 funcionó a profundidad 2: líder → worker).

- **Si lo logra:** puedes usar el diseño worker→revisor (con la regla de emergencia en el brief).
- **Si no lo logra:** el **líder** comisiona la revisión como subagente hermano y lo anota en el plan.
