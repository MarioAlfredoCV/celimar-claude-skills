# Matriz de decisión de estrategia

Ayuda para el **Paso 1** de la skill: elegir entre **ninguna**, **solo-asesor**, **solo-orquestador** o **combinada**. La regla de oro es del cookbook de Anthropic: *la metodología se adecúa a la tarea, no al revés*. Si delegar no aporta, no delegues.

## Las cuatro salidas y sus señales

| Salida | Señales que la disparan | Señales en contra |
|---|---|---|
| **Ninguna** | Tarea corta o de una sola pieza; poca lectura/procesamiento que repartir; o exige juicio de modelo frontera sobre el material crudo | Hay volumen paralelizable real; o es larga y una buena decisión inicial cambia el resultado |
| **Solo-asesor** | Una sola pieza (un documento, un análisis, una arquitectura), larga o de alto riesgo; el valor está en el plan inicial o en una revisión fuerte | Hay N piezas independientes que podrían correr en paralelo |
| **Solo-orquestador** | N piezas similares e **independientes**; lectura/procesamiento pesado; barridos de código o datos; cobertura (verificar muchos hechos) | Cada pieza necesita juicio sutil que un worker barato perdería |
| **Combinada** | Volumen paralelizable **y** cada pieza se beneficia de un QA fuerte antes de consolidar; incluye la solicitud mixta (una síntesis de muchas fuentes más piezas independientes) | El volumen es trivial, o el QA no cambia la calidad final |

## Flujo de decisión (cinco preguntas)

1. **¿Hay volumen paralelizable?** ¿Puedo partir la tarea en piezas independientes que no dependen unas de otras (varias transcripciones, archivos, fuentes, módulos)?
   - **No** → sigue en 2 (asesor o ninguna).
   - **Sí** → sigue en 3 (orquestador u orquestador+asesor).
2. **(Sin volumen) ¿Es larga o de alto riesgo, donde acertar el plan o una revisión fuerte mueve la aguja?**
   - **Sí** → **solo-asesor**.
   - **No** → **ninguna** (resuélvela directo).
3. **(Con volumen) ¿Cada pieza se beneficia de un QA fuerte antes de consolidar?**
   - **Sí** → **combinada**.
   - **No** → **solo-orquestador**.
4. **Chequeo de "juicio frontera":** ¿la tarea exige análisis sutil del *contenido mismo* (no transformar ni buscar, sino interpretar con finura)? Ese juicio no se resuelve con un worker más caro: se resuelve con un **revisor fuerte** sobre lo que producen (Opus o Fable, según el destino). Si el análisis del material crudo es lo esencial y un revisor llegaría tarde, la salida es **ninguna** o **solo-asesor**.
5. **(Con volumen) ¿Hay clasificación o extracción masiva de datos?** Sepárala en **extractores** (Sonnet en combinada, Haiku en solo-orquestador). Si el líder redacta la síntesis, lee sus archivos; si son tablas voluminosas, van a un script o a un worker. Primero los **scripts** (esquema, fechas, sumas, citas literales); después el revisor.

## Qué lleva cada rol: libertad con barandillas

Lo fijo se aplica siempre. Lo libre lo eliges por tarea y lo declaras en el plan con una razón de una línea. Las barandillas completas están en SKILL.md.

| Rol | Modelo | Esfuerzo |
|---|---|---|
| Líder (hilo principal) | Opus; Fable solo por excepción: lo difícil es el plan mismo | high (Fable: medium) |
| Extractor y worker (combinada) | Sonnet | medium (`high` en reintento o riesgo alto) |
| Extractor y worker (solo-orquestador) | Haiku | max (`high` si es estructurada, de poco riesgo y con pocas decisiones) |
| Validador mecánico | Script de Python | — |
| Revisor interno (piloto, muestra, síntesis) | Opus | medium |
| Revisor externo (lo que sale a terceros) | Fable (sin cuota: Opus · high) | medium |
| Asesor del solo-asesor | Opus o Fable, según el riesgo | medium |

Ejemplos en la combinada: sacar montos y fechas de 600 facturas → extractores Sonnet, scripts y revisor interno sobre una muestra. Ocho reuniones → ocho fichas y un informe → extractores y workers Sonnet, piloto, muestra, revisor interno y, si algo sale a terceros, revisor externo.

## Ejemplos (solicitud → estrategia)

- *"Toma estas 8 transcripciones de reuniones y arma, por cada una, un documento Word y una presentación."* → **Combinada**. Ocho piezas independientes (orquestador) y cada entregable se beneficia de un QA por pieza (revisor de juicio). Es el caso del ejemplo de referencia.
- *"Verifica el precio de entrada y la política de reservas de los 10 parques nacionales más grandes contra sus sitios oficiales."* → **Solo-orquestador**. Cobertura: mucha lectura mandatoria, paralelizable; un worker por parque devuelve el dato destilado con su fuente, y un script comprueba que cada dato trae su enlace.
- *"Rediseña la arquitectura de este flujo n8n y explícame los trade-offs."* → **Solo-asesor**. Una sola pieza, alto riesgo; el valor está en el plan/consejo de un modelo fuerte, no en repartir.
- *"Redacta un post de LinkedIn a partir de esta idea."* → **Ninguna**. Una pieza corta; delegar solo suma costo fijo de arrancar subagentes.
- *"Barre todo el repositorio y lista dónde se usa la función `foo`."* → **Solo-orquestador** si el repo es grande (varios workers por subárbol devuelven coincidencias destiladas); **ninguna** si es pequeño.
- *"Analiza la ambigüedad ética de este caso y dame tu lectura matizada."* → **Ninguna** o **solo-asesor**: es juicio fino sobre el contenido; no lo repartas entre workers baratos que lo aplanarían.

## Notas que evitan errores comunes

- **Costo fijo por subagente (medido):** cada subagente arranca cargando ~65 mil tokens de prefijo (sistema, herramientas, memoria). A precio de lista son ≈ US$0.01 en Haiku, US$0.16 en Sonnet, US$0.33 en Opus y US$0.65 en Fable, antes de hacer nada. Por eso un modelo caro no debe recibir piezas pequeñas ni repartirse en micro-tareas: agrupa piezas en los workers y concentra el modelo caro en pocos pases de revisión.
- **Granularidad de los briefs:** dividir de más subió el costo en las pruebas del cookbook. Busca el punto donde cada brief es sustancial, no atómico. Diez piezas naturales ≠ cincuenta micro-tareas.
- **El estándar solo cubre lo que especificas:** los workers verifican/procesan exactamente lo que dice su brief. Si un criterio de calidad no está escrito, no ocurre.
- **La descomposición también se puede equivocar:** verificar bien cada pieza no sirve si la lista de piezas estaba mal. Si la premisa (qué piezas hay) es dudosa, gasta una delegación en validarla antes de repartir.
- **Cuando dudes entre "ninguna" y una estrategia:** si no puedes nombrar el volumen paralelizable ni el riesgo que justifica un revisor, es "ninguna".
