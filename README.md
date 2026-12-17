# CEliMaR Claude Skills

Colección de [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) para Claude, de uso personal de Mario Alfredo Campos (CEliMaR Consulting Team).

## Skills incluidas

- **[`prompt-six-sigma/`](./prompt-six-sigma)** — control de calidad Six Sigma (DMAIC) aplicado a todo prompt y respuesta: evalúa claridad de objetivo, suficiencia de contexto y riesgo de ambigüedad antes de ejecutar, y hace una autorrevisión silenciosa antes de entregar.
- **[`plan-first/`](./plan-first)** — protocolo que obliga a diseñar un plan, identificar supuestos y esperar confirmación explícita del usuario antes de ejecutar cualquier tarea de varios pasos.
- **[`orquestador-asesor/`](./orquestador-asesor)** — arma un equipo de subagentes (líder, lectores, redactores y revisores) para tareas grandes, con el modelo justo para cada puesto. En la prueba del 16 de diciembre de 2026 consumió 40 % menos (a precio de lista de la API) y tardó menos que un equipo todo Opus sin estas reglas, en una sola corrida; un juez ciego no le halló errores graves ([la prueba explicada en un minuto](./orquestador-asesor#readme)).
- **[`contexto-pro-max-proyecto/`](./contexto-pro-max-proyecto)** — ingeniería de contexto para una carpeta de trabajo en **Claude Code local**: una **memoria** autosuficiente y un **MAPA** (índice + sub-índice + grafo dirigido) que trabajan en sinergia para que Claude consulte solo lo necesario y ahorre del orden de **80–93% de tokens por consulta**. Se parametriza con un archivo de config, deja la instrucción de arranque en el `CLAUDE.md` de la carpeta y puede respaldar en un repo privado de GitHub; la Wiki explica además cómo llevar el mismo contexto a un proyecto gemelo en Chat.
- **[`humanizer/`](./humanizer)** — detecta y corrige patrones de escritura característicos de IA, en inglés y español (vocabulario delator, muletillas, aperturas genéricas, falso contraste "no es X sino Y", regla de tres, voz pasiva, entre otros), con base en Wikipedia: *Signs of AI writing* e investigación 2025-2026.
- **[`pptx-pro-max/`](./pptx-pro-max)** — sistema de decisión para presentaciones PowerPoint **editables** de alto impacto: convierte cada pedido en decisiones de narrativa, contenido, diseño visual, datos y plantilla (Minto, assertion-evidence, Mayer, Duarte, Knaflic, Tufte, WCAG), con un catálogo de plantillas de negocio y un **validador propio reforzado**. Incluye un modo add-in para Claude para PowerPoint, que aplica las mismas reglas sobre la presentación abierta (sin validador automático). Autónoma.
- **[`deck-studio/`](./deck-studio)** — presentaciones de **máximo impacto visual**: renderiza cada lámina como HTML por navegador (Chromium) y la empaqueta como imagen a pantalla completa en un `.pptx` (no editable), con **8 estilos propios**, decisión código-vs-imagen y motor de render autónomo. Exporta a PDF.
- **[`infographic-studio/`](./infographic-studio)** — infografías de **una sola pieza**: lienzo HTML de ancho fijo y alto variable, renderizado y capturado completo (Chromium, sin recortar) como PNG de alta resolución, con PDF de una página al aceptarse. Reutiliza los 8 estilos propios de `deck-studio`; añade la regla de que todo dato numérico lleva su fuente citada. Autónoma.
- **[`prezi-ai-bridge/`](./prezi-ai-bridge)** — puente hacia Prezi AI cuando no existe conector real (sin MCP, sin API pública de creación de contenido, sin integración en Zapier/Make/n8n): entrega un único documento con el contenido en limpio y un prompt optimizado — validado con pruebas reales, no solo con la guía oficial de Prezi — listo para pegar en Word y subir.
- **[`web-to-print/`](./web-to-print)** — convierte cualquier página web en un artículo editorial limpio, en **PDF tamaño carta con resumen editorial al inicio**: extrae solo el contenido (sin menús, anuncios ni biografías de autor), evita imágenes huérfanas y cajas partidas, y genera el PDF con WeasyPrint (Chat) o con Chromium (Claude Code local; también funciona con la extensión de Chrome). Tipografía Bespoke Sans si está disponible; si no, Inter.

## Instalación

Cada carpeta es un skill independiente y autocontenido. Para instalarlo, copia la carpeta completa (con su `SKILL.md` y, si aplica, sus subcarpetas `references/`, `scripts/` y `assets/`) dentro de tu directorio de skills de Claude (`.claude/skills/` en Claude Code, o el directorio equivalente en el Agent SDK).

`pptx-pro-max`, `deck-studio` e `infographic-studio` requieren dependencias (Node + `pptxgenjs` para las dos primeras, Python + `python-pptx`; `deck-studio` e `infographic-studio` además Playwright/Chromium para el render). Cada carpeta lo detalla en su propio `README.md`, incluida la reparación automática de dependencias (`scripts/ensure_engine.mjs` en cada una).

`web-to-print` no trae motor propio: en Claude Code local reutiliza el Chromium de Playwright que instala `deck-studio` (o `infographic-studio`); en Chat usa WeasyPrint. Las fuentes Bespoke Sans son opcionales y cae a Inter si no las tiene.

## Licencia

MIT — ver [`LICENSE`](./LICENSE).
