---
type: audit-artifact
phase: v4-novelty
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T12:26:29-04:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
level: diploma
---

# V4 — Novedad (calibrada por nivel)

## Resumen

- Se verifican los dos claims etiquetados `novelty` de E1 (C002, C003) contra el inventario de 41 entradas de E2 y los bloques del documento cacheado.
- El diferenciador de C002 está nombrado en tres puntos y contrastado brevemente con cuatro obras próximas en §71.6; el alcance es local y no hay reclamo de método nuevo.
- C003 enuncia entregables sin reclamo de precedencia; E2 no registra obra que los reivindique como aporte propio y el mapa está degradado (0 consultas).

### F-V4-001 — Novedad de procedencia y normalización sostenida y contrastada con cuatro obras próximas

El claim C002 reza «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (§Resumen ES, línea 27; §Abstract EN, línea 169: «News: provenance and normalisation are treated as an audit object; sample loss from missing variables is reported as a finding»). El diferenciador se nombra además en README línea 1758: «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método». El párrafo comparativo está en §71.6 (línea 1558), con cuatro contrastes de una frase cada uno contra los trabajos más cercanos del mapa: [P014] Gegić, E.; Isaković, B.; Keco, D.; Mašetić, Z.; Kevrić, J. (2019), *Car Price Prediction using Machine Learning Techniques*, TEM Journal (DOI 10.18421/tem81-16), « predicen precios con aprendizaje automático sobre catálogos estructurados; aquí las variables se extraen de anuncios en lenguaje libre, así que el aporte es de procedencia y normalización, no de algoritmo»; [P026] Muça, M.; Bani, K.; Alla, A. (2026), *A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning*, IJACSA (DOI 10.14569/ijacsa.2026.0170845), « integran datos públicos albaneses por scraping; en este trabajo el énfasis está en la conversión con TRMI fechada y en auditar la procedencia»; [P009] Du, Z.; Yang, Z.; Zhang, Y.; Li, S.; Liu, Y. (2026), *Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices*, Advances in Economics, Management and Political Sciences (DOI 10.54254/2754-1169/2026.38524), « modelan depreciación no lineal y heterogeneidad de marca con evaluación fuera de muestra; este informe no estima una tasa anual y reporta la pérdida de muestra como hallazgo»; y [P029] Vidal Alejandro, P.; Muñiz-Cuza, C. E.; Calas Torres, A. (2024), *Using AI in the informal currency market: evidence from Cuba*, Applied Economics (DOI 10.1080/00036846.2024.2416091), « estudian el mercado informal de divisas en Cuba; aquí esa tasa es una convención de conversión fechada, no el objeto de estudio».

Los cuatro están citados y contrastados, no solo listados: E2 registra `Cited in document: yes` para los cuatro (P009/P014/P026/P029) y el cotejo local los localiza en §71.14 (líneas 1578, 1583, 1595, 1598), en la lista del README (1725, 1730, 1742, 1745) y en §71.6 (1558). El criterio `V4.differentiation_from_prior_art.diploma` se lee: «Differentiator named at least once in the document, even informally»; aquí aparece tres veces. El criterio `V4.prior_art_engagement.diploma` pide «Closest prior works cited and briefly contrasted»: los cuatro vecinos más próximos reciben un contraste explícito en un solo párrafo. El criterio `V4.scope_of_novelty_claim.diploma` admite «Local novelty acceptable ("first integration of X+Y in this context", "first application to Z")»; la declaración se autolimita a datos cubanos, anuncios en lenguaje libre y TRMI fechada, y descarta novedad algorítmica («no de algoritmo», «no de método»), de modo que no aparece solapamiento ni sobreclamación frente al inventario de E2. La cabecera de E2 marca `degraded: true` con 0 consultas, por lo que la confirmación queda acotada a las 41 referencias del documento y no equivale a una búsqueda externa fresca.

— polarity: positive · confidence: high · related: [[#C002]], [[#P009]], [[#P014]], [[#P026]], [[#P029]] · criteria: V4.differentiation_from_prior_art.diploma, V4.scope_of_novelty_claim.diploma, V4.prior_art_engagement.diploma

### F-V4-002 — Contribuciones (C003): inventario de entregables sin reclamo de precedencia

El claim C003 «**Contribuciones:** base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 13 artefactos» aparece en §Resumen (línea 28), §Abstract (línea 170: «Contributions: a reproducible compact database, a self-contained interactive dashboard, a timer-driven pipeline and an audit trail with 13 artifacts»), §69 (1498) y README (1768). El inventario de E2 no contiene ninguna entrada que reivindique esos cuatro artefactos como aporte propio; el vecino temático más cercano, [P026] Muça, Bani y Alla (2026), se contrasta en §71.6 por la conversión con TRMI fechada y la auditoría de procedencia, no por el panel, los timers ni los 13 artefactos. El enunciado no emplea «primero», «novedoso» ni «método nuevo»: bajo `V4.scope_of_novelty_claim.diploma` se trata de un alcance local y descriptivo, sin originalidad contradicha por el mapa.

La descripción del panel diverge entre §61 (línea 1428, `Data/dashboard.html` más seis gráficos Plotly) y `AUTOMATIZACION.md` (2317, un único archivo de 107 KB), tensión ya registrada en las notas de C003 y sin incidencia en el juicio de novedad: el diferenciador del documento se declara en C002 y se contrasta en §71.6, mientras C003 enumera verificaciones internas de los entregables. Bajo `V4.differentiation_from_prior_art.diploma`, el diferenciador queda nombrado en el documento mediante C002; bajo `V4.prior_art_engagement.diploma`, los cuatro trabajos próximos están citados y brevemente contrastados en el mismo párrafo, sin que el nivel diploma exija contraste adicional para cada artefacto.

— polarity: neutral · confidence: high · related: [[#C003]], [[#C002]], [[#F-V4-001]], [[#P026]] · criteria: V4.scope_of_novelty_claim.diploma, V4.differentiation_from_prior_art.diploma
