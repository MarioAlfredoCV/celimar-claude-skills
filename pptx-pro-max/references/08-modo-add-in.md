# Modo add-in (Claude para PowerPoint)

Úsalo cuando trabajes **sobre la presentación abierta** con las herramientas del add-in de Claude para PowerPoint: el add-in no crea ni abre archivos, así que un motor que genera un `.pptx` aparte no sirve. **No** corras `ensure_engine.mjs`, `pptxgenjs`, ni el render, aunque puedas ejecutar código. En Claude Code, Cowork o Chat no aplica: usa el modo completo.

## Qué se mantiene

Los pasos 1 a 6 del flujo (diagnóstico, narrativa, contenido, sistema visual, datos y gráficos, plantilla), las reglas duras y la honestidad sobre mitos. Lee sus referencias igual que en modo completo.

## Qué cambia

- **Plantilla del archivo abierto manda.** Usa sus layouts, fuentes y colores del patrón de diapositivas. Propón una dirección visual propia solo si la presentación está en blanco.
- **Objetos nativos** (texto, formas, gráficos, diagramas) creados con las herramientas del add-in. Nunca láminas como imagen.
- **El catálogo (`05`) es solo referencia de layout:** reproduce la disposición con objetos nativos; ignora el código `pptxgenjs`.
- **Ediciones puntuales:** toca solo las láminas pedidas; no regeneres el deck.
- **Deck nuevo o reestructuración:** primero entrega en el chat los títulos en secuencia (deck fantasma) y espera el visto bueno; después construye lámina por lámina.

## QA sin motor (reemplaza el validador y el render)

Al terminar, vuelve a leer cada lámina tocada y comprueba:

- Título-afirmación de 2 líneas como máximo; una idea por lámina.
- Nada se sale de la lámina ni se solapa; respeta la zona segura (compara posiciones y tamaños).
- Tamaños de letra y jerarquía según `03`; fuentes del tema.
- Contraste WCAG AA: 4.5:1 en texto normal, 3:1 en texto grande; el color no es el único portador de significado.
- Barras desde cero, etiquetas directas y la conclusión anotada en cada gráfico.
- Sin marcadores de posición vacíos ni antipatrones (líneas de acento bajo títulos, franjas decorativas, fondos crema).

Opcional: si el usuario adjunta una copia del `.pptx` y hay ejecución de código, corre `scripts/validate_deck.py` sobre la copia (solo lectura) y aplica las correcciones en la presentación abierta.

## Al entregar

Di qué láminas cambiaste, qué corregiste y qué **no** pudiste verificar (no hay render): pide revisar en vista de presentación.
