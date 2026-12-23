---
name: orquestador-asesor
description: >-
  Emula en Cowork o Claude Code las 2 estrategias multiagente de Anthropic: ORQUESTADOR (un líder
  planifica y sintetiza mientras subagentes más baratos hacen la lectura/proceso pesado y
  devuelven lo destilado) y ASESOR (un modelo más fuerte revisa y da QA/guía). Úsala en tareas
  SUSTANCIALES que ganen con repartir en subagentes o un QA fuerte: lotes de entregables similares
  (transcripciones, CVs, contratos, facturas, flujos), lectura/procesamiento pesado y
  paralelizable, barridos de código o datos, o una pieza larga y de alto riesgo. También si piden
  "orquestador", "asesor/advisor", "subagentes", "workers", "delegar en subagentes", "plan big
  execute small" o "QA con otro modelo". Decide la estrategia (solo-asesor, solo-orquestador,
  combinada o ninguna) y SIEMPRE presenta el plan de organización antes de ejecutar. Requiere
  subagentes: Cowork y Code, NO Chat. No la uses para preguntas informativas, orquestación de
  contenedores, delegar a personas/apps, gestión de archivos, ni tareas triviales de un paso.
---

# Orquestador–Asesor

## Qué es y por qué existe

Anthropic documenta dos patrones multiagente para su plataforma:

- **Orquestador** (cookbook *plan big, execute small*): un modelo líder planifica y sintetiza sin tocar el material crudo; subagentes más baratos leen/procesan en su propio contexto y devuelven solo hallazgos **destilados**. En las corridas del cookbook esto resultó ~2.5× más barato y ~3× más rápido con calidad equivalente.
- **Asesor** (*advisor tool*): un modelo más fuerte lee el contexto completo y devuelve un plan o una corrección de rumbo; el ejecutor continúa informado por ese consejo. Encaja en tareas largas donde la mayoría de pasos son mecánicos pero **acertar el plan es crítico**.

Ambos son features de la **plataforma** (API / Managed Agents), no del runtime de Cowork/Code. Esta skill los **emula** con la herramienta de subagentes (Agent/Task) que sí existe aquí. Qué se traslada y qué no, con honestidad:

- **Sí se traslada:** el aislamiento de contexto (la lectura pesada de los workers no contamina el contexto del líder), el paralelismo y una capa de QA con un modelo más fuerte.
- **No se traslada igual:** el ahorro en dólares del cookbook proviene de la facturación *por thread* de la API. En una sesión con suscripción el costo se contabiliza distinto; no prometas "2.5× más barato" como si fuera dinero. Para cifras propias, mira "Evidencia propia" al final (precio de lista de la API usado como medida de consumo, no como factura).

## Requisito de entorno (verifícalo primero)

Esta skill necesita poder lanzar subagentes. **Antes de proponer cualquier estrategia**, confirma que la herramienta de subagentes (Agent/Task) está disponible en la sesión.

- Si **no** lo está (caso típico: Chat), detente y avísale al usuario en una línea: *"Esta estrategia usa subagentes, que solo están disponibles en Cowork y en Claude Code. Aquí en Chat no puedo ejecutarla."* No intentes emularla en serie tú solo: perderías el aislamiento de contexto, que es el punto.

## Composición con plan-first (no dupliques)

- **plan-first** es dueño del *gate*: diseñar el plan, preguntar lo que falte y esperar la aprobación explícita del usuario. Tú **no** vuelves a implementar el "espera aprobación"; lo que aportas es una **sección de Organización** dentro de ese mismo plan (ver Paso 2).
- **Cierre de estilo.** Antes de entregar al usuario un documento o texto redactado a partir de lo que devolvieron los subagentes, pásalo por **humanizer** (contextualizado), con el máximo énfasis si es para terceros (posts, WhatsApp, correos, informes que se comparten). Si la skill no está instalada, omite el paso y dilo en una línea. El QA de esta skill es QA *de dominio* sobre el trabajo de los subagentes; no sustituye esa pasada de estilo.

En una línea: plan-first pone el gate, esta skill pone la **estrategia multiagente + la organización dentro del plan + la mecánica de ejecución + el esquema de revisiones**, y humanizer cierra el texto.

## Paso 1 — Clasificar la tarea y elegir estrategia

Decide entre cuatro salidas: **ninguna**, **solo-asesor**, **solo-orquestador** o **combinada**. Señales rápidas (el detalle y los ejemplos están en `references/matriz-decision.md`, léelo si la tarea no calza de inmediato):

- **Ninguna**: la tarea es corta o de una sola pieza, o exige juicio de modelo frontera sobre el material crudo (donde un worker barato "resumiría de más" lo importante). Aquí delegar cuesta más de lo que aporta: resuélvela directo. *No fuerces la skill.*
- **Solo-asesor**: trabajo esencialmente de una pieza (un documento, un análisis, una decisión de arquitectura), largo o de alto riesgo, donde un buen plan inicial o una revisión fuerte al final es lo que mueve la aguja. No hay volumen paralelizable que justifique varios workers.
- **Solo-orquestador**: hay **volumen paralelizable** (varias transcripciones, archivos, fuentes, módulos, o lectura pesada). El valor está en repartir y aislar contexto.
- **Combinada**: volumen paralelizable **y** lo producido necesita un QA fuerte antes de entregarse.

**Solicitud mixta** (una síntesis de muchas fuentes y, además, piezas independientes, con o sin algo para terceros; por ejemplo, 8 reuniones → 8 fichas y un informe consolidado): es **combinada** y sigue el orden del Paso 3.

Si tras leer la matriz sigues sin poder elegir con confianza, **pregunta al usuario** lo mínimo que te falte (volumen, si las piezas son independientes, nivel de rigor esperado) antes de proponer el plan.

## Paso 2 — Construir el Plan de Ejecución (tu aporte al plan de plan-first)

Cuando la estrategia sea distinta de "ninguna", el plan que plan-first presenta **debe** incluir una sección de **Organización** con estos elementos. Usa `references/plantilla-plan.md` como molde:

1. **Estrategia elegida y por qué**: una o dos frases ancladas a las señales del Paso 1.
2. **Agente líder**: normalmente tú (el hilo principal). Qué hará: planificar, redactar los briefs, delegar, correr los scripts, redactar la síntesis y repartir correcciones. No procesa el material crudo.
3. **Roster de modelos y esfuerzos**: modelo y esfuerzo de cada rol, según "Modelos y esfuerzos". Lo que sigue el valor por defecto se declara sin más; cada desviación lleva su razón en una línea. Distingue el **hilo principal** (corre al modelo y esfuerzo de la sesión; tú propones el cambio y el usuario lo aprueba) de los **subagentes** (esos los fijas tú). Incluye el **recordatorio del hilo principal** y, si hay revisor Fable, la **regla de emergencia**.
4. **Subagentes y descomposición**: cuántos extractores y qué fuentes lee cada uno; qué piezas toma cada worker y cuáles 2 son el piloto.
5. **Brief destilado por subagente**: en una línea cada uno: qué recibe, qué entrega y bajo qué estándar.
6. **Esquema de QA**: qué comprueban los scripts, qué entra en la muestra, qué revisa el revisor interno y qué el externo. En solo-orquestador no hay revisor con modelo. Una ronda de corrección por etapa.
7. **Ronda de revisiones** *(obligatorio, va por adelantado)*: cómo abordarás los cambios que el usuario pida tras ver la v1 (mismo equipo, corrección según la causa, y cuándo reactivas a un revisor).

Luego, plan-first hace lo suyo: espera la aprobación del usuario. No ejecutes antes.

## Paso 3 — Ejecutar

Las plantillas de cada rol están en `references/prompts-roles.md`; los scripts, en `scripts/` de esta skill (solo biblioteca estándar; córrelos con `python -X utf8`).

### Principios

- **Delega en paralelo** lo que no depende entre sí. Pasa siempre `model` y `effort`. No uses `fork`: hereda el modelo del hilo principal. Encabeza cada encargo con una etiqueta (`[TAREA | ROL x | n]`).
- **Briefs autocontenidos.** Todo lo que el subagente sabe viene del brief: tarea, estándar y formato de entrega. Si el entorno carga instrucciones de arranque en cada subagente (por ejemplo, un CLAUDE.md), di en el brief que el plan ya está aprobado y que las ignore.
- **Entrega destilada.** Cada subagente guarda su resultado en un archivo y devuelve solo rutas, conteos y dudas; nada de razonamiento ni material crudo.
- **Primero el script, luego el modelo.** Lo comprobable con código no se le paga a un revisor. Las anomalías *de la fuente* (fecha inexistente, suma que no cuadra) no se corrigen: se reportan en el entregable.
- **Una ronda de corrección por etapa.** Si algo persiste, lo corriges tú y lo anotas; no entres en bucles.
- **Errores de infraestructura** (timeout, límite de tasa): relanza la sub-tarea; no es un hallazgo.

### Orden de una combinada

1. **Extractores y piloto, en paralelo.** Los extractores leen las fuentes de la síntesis; el piloto son las 2 piezas más difíciles.
2. **Revisión del piloto**, completo. Si un error nace del encargo, corrige el brief antes de lanzar el resto.
3. **Resto de las piezas**, en paralelo: 2 o 3 piezas cortas por worker, cada una en su archivo.
4. **Scripts al 100 %** sobre extracciones y piezas.
5. **Revisión de piezas.** El revisor interno ve la muestra; el externo, completo y en una pasada, todo lo que sale a terceros.
6. **Síntesis.** La redactas desde las extracciones y las piezas ya revisadas, no desde las fuentes. Antes de declarar algo «sin definir» o «sin responsable», cotéjalo con contratos, anexos y tablas. El documento que junta piezas se arma con `ensamblar.py`, sin reescribirlas. El revisor interno comprueba la síntesis y que no contradiga a las piezas.
7. **Cierre.** Correcciones según la causa, bitácora, `humanizer` y entrega.

Lo que alimenta otra cosa se revisa antes de usarse. Si no hay síntesis, se omite el paso 6; si no hay piezas, se omiten el piloto y la muestra.

### Extractores: cuántos y qué lee cada uno

- Tokens por fuente ≈ bytes / 3.6 (texto plano). Sonnet·medium lee ≈4 s por cada mil tokens (estimado de una medición).
- Agrega un extractor solo si ahorra al menos 1 minuto. Las fuentes relacionadas (mismo hilo, serie o tema) van juntas; una fuente no se parte.
- `repartir.py <fuentes...> [--grupos "a.txt,b.txt;c.txt,d.txt"]` arma los lotes.
- Cada extractor anota, por dato o compromiso: quién, qué, fecha como se dijo y en AAAA-MM-DD, estado o evidencia y cita literal con línea; aparte, los defectos de la fuente.
- Lees esos archivos solo para redactar la síntesis. Si son tablas voluminosas (cientos de registros), se agregan con un script o las consume un worker, sin pasar por ti.

### Piezas: piloto y muestra

- **Muestra:** el lote son las piezas internas sin el piloto. `muestreo.py <rutas...> --semilla <n>` fija el tamaño y sortea; anota semilla y sorteo. Ni tú ni el revisor eligen.
- Las piezas para terceros no entran al sorteo: van completas al revisor externo.
- El tamaño de muestra sale de una tabla equivalente a MIL-STD-105E / ANSI Z1.4, nivel general II (correspondiente a ISO 2859-1:1999 con enmienda 2011 según la fuente consultada; no se consultó el texto ISO). La ISO 2859-1 es para series de lotes, así que aquí la tabla solo orienta el tamaño; la regla de aceptación es propia.

### Scripts

| Script | Para qué |
|---|---|
| `repartir.py` | Arma los lotes de extracción. |
| `validar.py` | Citas literales, cifras que existen en las fuentes, fechas válidas, esquema del CSV, límite de palabras y términos confidenciales. `validar.py --fuentes <carpeta> <archivos...> [--csv f.csv --columnas a,b --estados x,y] [--palabras archivo=max] [--confidenciales lista.txt archivo_externo...]` |
| `muestreo.py` | Sorteo reproducible de la muestra. |
| `hallazgos.py` | Cuenta los hallazgos confirmados y aplica la regla de escalamiento. |
| `origen.py` | Propone la causa de cada hallazgo comparándolo con las extracciones. |
| `ensamblar.py` | Une archivos sin reescribirlos. |

Corrige lo que señalen antes de mandar nada a un revisor.

### Gravedad y escalamiento

| Nivel | Criterio |
|---|---|
| Grave | Cambia una decisión, obligación, monto o plazo; dato inventado; compromiso o condición omitidos; fuga de información interna; afirmación sin respaldo ante un tercero. |
| Medio | Atribución, fecha o certeza erradas que no llegan a lo anterior. |
| Leve | Redacción, tildes, formato. |

- El revisor no edita: entrega `hallazgos_<pase>.json`, lista de `{"archivo","nivel","fuente","cita","dice","criterio","correccion"}`, donde `cita` es literal de la fuente.
- Confirmas o reclasificas cada hallazgo con su razón (`nivel_propuesto`, `nivel`, `razon`); las rebajas quedan listadas para el usuario.
- Según lo confirmado en la muestra (`hallazgos.py` lo cuenta): solo leves, se acepta y se corrigen; 1 medio, se acepta el lote y se corrige esa pieza; 1 grave o 2 medios, el **mismo** revisor, reanudado, revisa el resto del lote y después repartes todas las correcciones de una vez.
- El revisor nunca habla con los workers.

### Correcciones: según la causa

Manda quién hizo la acción donde nació el problema, no la gravedad. `origen.py <hallazgos.json> <extracciones...>` propone la causa; tú decides.

| Causa | Corrige |
|---|---|
| Extracción: el dato falta o está mal en el archivo del extractor | El mismo extractor, reanudado. |
| Encargo: pediste mal | Corriges el brief y el agente rehace solo esa parte. |
| Redacción o interpretación tuya, o una fuente que leíste tú | Tú. |
| Pieza mal hecha | El mismo worker. Si el error se repite en piezas de varios workers, es el encargo. |
| Defecto de la fuente | Nadie: se reporta en el entregable. |

Para reanudar usa SendMessage; si el entorno no lo permite, lanza uno nuevo con la lista de errores.

### Bitácora

Guarda `bitacora.md` junto a los entregables: agentes (rol, modelo, esfuerzo, insumos), sorteo, hallazgos con nivel y decisión, y correcciones con su causa.

Sobre el **anidamiento** (un worker que lanza a su propio revisor): el orden de arriba solo necesita un nivel. Si quieres usarlo, verifícalo antes con una prueba mínima (ver `references/prompts-roles.md`).

## Paso 4 — Ronda de revisiones

Cuando el usuario, tras ver la v1, pida cambios o mejoras, trátalos con la **misma organización** que anunciaste en el plan:

- Reparte cada ajuste según la causa (ver "Correcciones").
- Usa tu **criterio de líder** para decidir si el cambio amerita reactivar a un revisor (cambios de fondo) o si bastan los workers y los scripts. Dilo cuando lo decidas.
- Si un revisor **falla**, haz **tú** una revisión crítica mayor antes de consolidar.
- Vuelve a entregar al usuario para su aprobación. Repite hasta el visto bueno.

## Modelos y esfuerzos: libertad con barandillas

**Siempre la versión más reciente de cada familia.** El parámetro `model` del Agent tool acepta alias de familia (`fable`, `opus`, `sonnet`, `haiku`) y cada alias apunta a la versión más reciente disponible. Por eso esta skill nombra familias, no números de versión.

**El esfuerzo se fija por subagente** (parámetro `effort`). Si el entorno rechaza el `effort` para un modelo, lanza el subagente sin él y dilo en una línea.

**Límite técnico:** la skill fija modelo y esfuerzo de los **subagentes**. El hilo principal (tú) corre con el modelo y el esfuerzo de la sesión; el cambio lo propones y lo aprueba el usuario.

### Roster por defecto

| Rol | Por defecto | Cuándo desviarte (con razón de una línea) |
|---|---|---|
| Líder (hilo principal) | **Opus · high** | Fable · medium solo por excepción aprobada (ver "El líder") |
| Extractores (combinada) | **Sonnet · medium** | `high` en reintento o riesgo alto |
| Workers de piezas (combinada) | **Sonnet · medium** | `high` en reintento o riesgo alto |
| Workers y extractores (solo-orquestador) | **Haiku · max** | `high` si la pieza es estructurada, de poco riesgo y con pocas decisiones |
| Revisor interno (uno) | **Opus · medium** | — |
| Revisor externo (uno, solo si algo sale a terceros o es de alto riesgo) | **Fable · medium** | Sin cuota de Fable: Opus · high |
| Revisión mecánica sin regla escribible en código | Sonnet · high | — |
| Asesor del solo-asesor | Opus · medium o Fable · medium, por riesgo | — |

**Un revisor por destino: nunca dos sobre el mismo entregable.**

### El líder: Opus en alto por defecto; Fable solo por excepción

El líder es **Opus · `high`**. **Fable · `medium`** como líder solo cuando lo difícil sea **el plan mismo**:

- trabajo de **estrategia**, donde decidir qué hacer y cómo partirlo es el problema; o
- algo **muy ambiguo y, a la vez, de alto riesgo**.

La excepción se propone en el plan con su razón en una línea y **la aprueba el usuario**; sin esa aprobación, el líder es Opus. Que un entregable salga a terceros no basta para cambiar de líder: para eso está el revisor externo.

### Barandillas

1. **El revisor nunca es menos capaz que quien produjo.**
2. **Nunca `xhigh` ni `max` en un revisor, y Opus nunca por encima de `high`.**
3. **Piso `medium` para los workers** (en solo-orquestador, `high`). No uses `low`.
4. **Primero el script, luego el modelo.**
5. **Máximo dos revisores por entrega** (uno interno y uno externo). Fable, a lo sumo un pase y al final.
6. **Una ronda de corrección por etapa.**
7. **Toda desviación va declarada en el plan con su razón.** Si necesitas salirte de estas barandillas, propónlo como excepción y espera el visto bueno del usuario.
8. **Un error de infraestructura no es un hallazgo ni cuenta como ronda de corrección.**

### Por qué estos niveles

- **Opus · high en el líder.** Planifica, redacta la síntesis desde las extracciones y reparte correcciones sin leer el material crudo. Por token cuesta la mitad que Fable; en la prueba del 11-dic un líder Fable fue el 59 % del costo, sin mejor calidad.
- **Sonnet · medium en la combinada.** Por token cuesta la mitad que Opus y no tiene el salto de precio de Haiku (5× sobre 100 mil tokens), así que el ahorro se puede prever. En la calibración, `medium` cubrió lo mismo que `high` en menos tiempo.
- **Haiku en solo-orquestador.** Ahí no hay revisor que atrape los errores, por eso va en `max` por defecto. Haiku · max emite ≈6 veces más tokens que medium o high.
- **Un revisor por destino.** Lo mecánico lo hace un script. Opus · medium rindió igual que Fable en la calibración de revisores, a la mitad del costo; Fable se reserva para lo que sale a terceros.

### Emergencia: cuota de Fable agotada (solo combinada)

Si durante una combinada se alcanza el límite de uso de Fable, entra **Opus (alias `opus`), con esfuerzo `high`**, nunca `xhigh` ni `max`:

- **Revisor Fable (subagente, lo cambias tú).** Si el entorno devuelve un error de límite de uso o de cuota, relanza ese pase con `model: opus` · `effort: high` y avisa al usuario en una línea. Un error transitorio (timeout, límite de tasa momentáneo) **no** es emergencia: reintenta con Fable.
- **Líder.** Solo si corría en Fable por excepción: propón pasarlo a **Opus · high** y sigue con la misma organización.
- **Vuelta a la normalidad.** Cuando Fable vuelva, los pases siguientes regresan a `fable` · `medium`. No rehagas los que ya hizo Opus.
- **Dilo en la entrega.** Indica qué piezas revisó Opus en lugar de Fable.

En solo-asesor, si Fable se agota, detente y consulta al usuario.

### Recordatorio del hilo principal (obligatorio en el plan)

Siempre que la estrategia recomiende un modelo para el hilo principal (combinada, solo-orquestador y solo-asesor), incluye en el plan una nota como esta:

> Nota de modelo: la estrategia sugiere que el hilo líder/ejecutor (yo) corra en **\<Opus / Sonnet\>, versión más reciente, con esfuerzo \<alto / máximo\>** (Fable en medio solo por excepción, y digo cuál). Esta sesión corre ahora en \<modelo y esfuerzo, si lo conoces\>. Si no coincide, **te propongo el cambio y tú lo apruebas**: en la app de escritorio de Claude Code existen las herramientas `set_session_model` y `set_session_effort` (sesión «self») y la app te pide aprobación; en otros entornos (Cowork, CLI) te pido que lo cambies tú. Conviene hacerlo antes de arrancar: cambiar de modelo a mitad de una sesión larga pierde la caché del contexto. Los modelos y esfuerzos de los subagentes los fijo yo. \[Solo si hay revisor Fable\] Si se agota la cuota de Fable, ese revisor pasa a Opus en alto; el cambio lo hago yo.

En solo-asesor el ejecutor recomendado es **Sonnet · max**. Si la sesión ya coincide con lo recomendado, dilo y ahórrate el aviso. En "ninguna" no aplica. No cambies el modelo ni el esfuerzo de la sesión sin que el usuario lo apruebe.

## Cuándo NO delegar

- **Preguntas estrechas:** si hay poca lectura que repartir, un solo agente es mejor; delegar solo suma el costo fijo de arrancar subagentes (≈65 mil tokens de prefijo cada uno: ≈US$0.01 en Haiku, US$0.16 en Sonnet, US$0.33 en Opus y US$0.65 en Fable).
- **Pocas piezas:** con una o dos piezas pequeñas, resuélvelo directo.
- **Piezas pequeñas en un modelo caro:** repartir documentos de unos cientos de palabras entre subagentes Opus o Fable gasta casi todo en el prefijo fijo.
- **Juicio frontera sobre el material crudo:** si la tarea exige análisis sutil del contenido mismo, un worker más barato puede "resumir de más" justo lo que importaba.
- **El estándar solo cubre lo que especificas:** si un criterio no está en el brief, no ocurre.

Si detectas cualquiera de estos casos, la salida correcta del Paso 1 es **ninguna**: resuélvelo directo y dilo.

## Evidencia propia

Prueba del 16-dic-2026: una misma solicitud mixta corta (≈35 mil tokens: 8 reuniones, 8 hilos de correo, un contrato y una tabla) en cuatro organizaciones, todas con líder Opus · high. Precios de lista de la API como medida de consumo; una corrida por organización.

| Organización | US$ | Minutos | Defectos según juez ciego (graves / medios / leves) |
|---|---|---|---|
| 1. Extractores Opus, piezas Sonnet | 10.52 | 17.0 | 0 / 0 / 0 |
| **2. Extractores y piezas Sonnet (la de esta skill)** | **7.95** | **11.4** | 0 / 1 / 1 |
| 3. Libre, todo Opus | 13.19 | 14.3 | 0 / 0 / 0 |
| 4. Las reglas de la skill, todo Opus | 9.56 | 13.6 | 0 / 2 / 3 |

- Las cuatro acertaron 26 de 26 compromisos, 19 de 19 datos de las fichas y 7 de 7 trampas, sin fugas de información interna.
- En una copia con 10 errores sembrados, los dos revisores atraparon los 10.
- Límites: una corrida por organización, caso corto y ficticio; con un criterio de gravedad más estricto habría ganado la organización 1; no hubo comparación con un solo Opus sin subagentes.
- Diseño anterior (workers Haiku): 27 % más barato que todo Opus el 11-dic y 58 % más caro que un Opus con equipo ligero el 15-dic. Por eso se rediseñó.

**Repetición del 23-dic-2026** (organizaciones 2 y 4, mismo pedido, ya con Opus 5.6 y Sonnet 5.6, una corrida): la 2 costó US$7.04 y tardó 10.5 min; la 4, US$9.30 y 15.7 min. Las dos pasaron toda la clave y un mismo juez ciego no les halló graves (medios / leves: 1 / 5 y 1 / 3). En la 2, los roles en Sonnet costaron 3 % más que el 16-dic.

Detalle en `references/prueba-2026-12-16.md` y `references/prueba-2026-12-11.md`.
