# orquestador-asesor

Cuando una solicitud trae mucho que leer y varias cosas que escribir, esta skill (un juego de instrucciones para Claude) arma un equipo pequeño de subagentes (copias de Claude que trabajan en paralelo) y le da a cada puesto el modelo justo. Requiere Claude Code o Cowork.

## La prueba en un minuto (16 de diciembre de 2026)

Pedimos exactamente lo mismo a cuatro equipos de subagentes: leer 8 reuniones, 8 hilos de correo, un contrato y una tabla, y entregar 8 fichas, un informe y una carta a un cliente. Solo cambió cómo se organizó cada equipo.

| Equipo | Cómo se organizó | Costo | Tiempo | Errores graves / medios / leves |
|---|---|---|---|---|
| **2 (el que quedó en la skill)** | **Lectores y redactores más baratos (Sonnet); jefe y revisores potentes** | **US$7.95** | **11.4 min** | **0 / 1 / 1** |
| 4 | Las reglas de la skill, pero todo con Opus | US$9.56 | 13.6 min | 0 / 2 / 3 |
| 1 | Lectores potentes (Opus), redactores baratos | US$10.52 | 17.0 min | 0 / 0 / 0 |
| 3 | Sin las reglas: un equipo todo Opus que se organiza como quiera | US$13.19 | 14.3 min | 0 / 0 / 0 |

```
Equipo 2  ████████████          US$7.95
Equipo 4  ██████████████▌       US$9.56
Equipo 1  ████████████████      US$10.52
Equipo 3  ████████████████████  US$13.19
```

**Cuánto ahorra el equipo 2:** 40 % frente a un equipo todo Opus sin las reglas de la skill, 24 % frente a poner a Opus a leer y 17 % frente a las mismas reglas todo con Opus (esta última diferencia es pequeña y puede ser azar). Además fue el más rápido; frente al equipo 1, en parte porque puso a lectores y redactores a trabajar a la vez.

Son dólares a precio de lista de la API: con una suscripción no se pagan aparte, pero sirven para comparar cuánto consume cada equipo.

### Por qué gana

La regla se fijó antes de correr: primero la calidad (ningún error grave en lo que sale a terceros, a lo sumo un error grave en lo interno y al menos 95 % de los compromisos encontrados) y, entre los que aprueban, gana el más barato si no tarda mucho más que el más rápido.

- **Calidad:** los cuatro aprobaron. Todos encontraron los 26 compromisos (quién prometió qué y para cuándo) y las 7 trampas (fechas que no existen, sumas que no cuadran, tareas repetidas o retiradas), y ninguno filtró información interna. Un juez que no sabía quién era quién no halló errores graves en ninguno. Los equipos 1 y 3 salieron sin errores: el 2 ganó por costo y tiempo, no por calidad.
- **De dónde sale el ahorro:** de ordenar el trabajo con las reglas de la skill (equipo 4 contra 3: 28 % menos, ambos con Opus) y de usar Sonnet para leer y redactar (equipo 2 contra 4: 17 % menos encima). Son cifras orientativas, porque entre esos equipos cambiaron además otros detalles.
- **Revisión:** en una copia del trabajo del equipo 2 se sembraron 10 errores a propósito, y dos revisores configurados igual que los suyos (Opus y Fable) encontraron los 10.

### Repetida el 23 de diciembre con los modelos nuevos

Cuando salieron Opus 5.6 y Sonnet 5.6, con el mismo precio por token, repetimos los dos equipos más baratos: el 2 y el 4.

| Equipo | Costo | Tiempo | Errores graves / medios / leves |
|---|---|---|---|
| **2 (el de la skill)** | **US$7.04** | **10.5 min** | 0 / 1 / 5 |
| 4 (las mismas reglas, todo Opus) | US$9.30 | 15.7 min | 0 / 1 / 3 |

El equipo 2 volvió a ser más barato que el 4 (24 % menos; el 16 había sido 17 %) y más rápido, con calidad a la par. Sigue siendo un solo caso con una corrida cada vez: el paso de 17 a 24 % puede ser azar y no prueba que la ventaja haya crecido.

### Cómo trabaja, explicado como una oficina

| Quién | Modelo | Qué hace |
|---|---|---|
| Jefe | Opus | Planifica, escribe el informe con las notas de los lectores y las piezas ya revisadas, y reparte las correcciones |
| Lectores | Sonnet | Leen los documentos y anotan cada dato con la frase exacta de donde salió |
| Redactores | Sonnet | Escriben las piezas sueltas, 2 o 3 cada uno |
| Revisor interno | Opus | Revisa las 2 primeras piezas (piloto), luego algunas elegidas por sorteo, y el informe |
| Revisor externo | Fable (el más potente y caro) | Revisa completo todo lo que sale a terceros |

Tres reglas sencillas:

1. Lo mecánico (citas, cifras, fechas) lo revisan programas, no una IA.
2. Corrige quien causó el error: si se leyó mal, el lector; si se redactó mal, quien redactó.
3. Si la muestra trae un error grave, o dos medios, se revisa todo el lote.

### Lo que esta prueba no demuestra

- Fue una sola corrida por equipo, con un caso corto y ficticio. Diferencias de 15 a 20 % pueden ser azar.
- Con un calificador más estricto, los equipos 2 y 4 no habrían aprobado y habría ganado el 1 (US$10.52).
- El juez probablemente cuenta de menos los errores medios: una segunda revisión, hecha solo al equipo 2, halló más.
- El juez no es estable: al recalificar el 23 las salidas del 16, halló un error grave en la carta del equipo 4 que no se había visto. Con esa nota, el 4 no habría aprobado.
- No se comparó contra un solo Opus trabajando sin equipo.
- La skill publicada calcula cuántos lectores usar según la velocidad de Sonnet: en un caso como este pondría 1 en vez de 2, y eso no se ha medido.
- El diseño anterior de esta skill, con el modelo Haiku, salió 58 % más caro que un Opus con equipo ligero en otra prueba. Por eso la estrategia combinada pasó de Haiku a Sonnet; Haiku se usa solo cuando se reparte lectura sin revisor.

Detalle completo, con la repetición: [la prueba del 16 de diciembre](https://github.com/MarioAlfredoCV/celimar-claude-skills/blob/main/orquestador-asesor/references/prueba-2026-12-16.md).

Más contexto en la [Wiki](https://github.com/MarioAlfredoCV/celimar-claude-skills/wiki/orquestador-asesor).
