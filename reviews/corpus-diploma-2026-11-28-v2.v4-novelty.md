---
type: audit-artifact
phase: v4-novelty
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T15:08:17-04:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

# V4 — Novedad (calibrada por nivel)

## Resumen

- Se verifican los dos claims etiquetados `novelty` de E1 (C002, C003) contra el inventario auditado de 41 entradas de E2 (93 consultas; `degraded: true`: verificación, no descubrimiento).
- El diferenciador de C002 está nombrado en tres puntos y contrastado brevemente en §71.6 con [14], [26], [9] y [29]; el alcance es local, no se reclama método nuevo y no aparece solapamiento en el mapa.
- C003 enumera entregables sin reclamo de precedencia; [23]–[25] se nombran como marco sin discusión de resultados y sus flags `Citada: no` son falsos (E2-05), lo que acota la visibilidad del contraste.

### F-V4-001 — Diferenciador de procedencia y normalización nombrado explícitamente

El claim C002 reza «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (§Resumen ES, línea 27; §Abstract EN, línea 176: «News: provenance and normalisation are treated as an audit object; sample loss from missing variables is reported as a finding»). El diferenciador vuelve a nombrarse en README línea 1770 —«el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método»— y en el párrafo de posicionamiento §71.6, línea 1566: «aquí las variables se extraen de anuncios en lenguaje libre, así que el aporte es de procedencia y normalización, no de algoritmo». El criterio `V4.differentiation_from_prior_art.diploma` se lee: «Differentiator named at least once in the document, even informally»; aquí se nombra en tres ocasiones, con formulación informal y explícita.

La declaración se autolimita a datos cubanos, anuncios en lenguaje libre, conversión con TRMI fechada y reporte de pérdida de muestra; no emplea «primero», «novedoso» ni reclamo de método predictivo nuevo («no de algoritmo», «no de método»). En el inventario de E2 no aparece entrada que reivindique ese mismo alcance: [P014] Gegić y otros (2019) trabajan sobre catálogos estructurados, [P026] Muça y otros (2026) sobre datos públicos albaneses sin la convención de divisa fechada, y [P029] Vidal Alejandro y otros (2024) estudian el mercado informal de divisas como objeto, no como convención de conversión. La cabecera de E2 marca `degraded: true` y E2-11 consigna que no se ejecutaron búsquedas de descubrimiento, de modo que la ausencia de solapamiento queda acotada a la bibliografía del propio documento y no equivale a un estado del arte fresco.

— polarity: positive · confidence: high · related: [[#C002]], [[#P014]], [[#P026]], [[#P029]] · criteria: V4.differentiation_from_prior_art.diploma

### F-V4-002 — Cuatro obras próximas citadas y contrastadas brevemente en §71.6

El párrafo §71.6 (línea 1566) contiene un contraste de una frase por obra contra los vecinos más cercanos del mapa, y E2 confirma `Citada: sí` para los cuatro: [P014] Gegić, E.; Isaković, B.; Keco, D.; Mašetić, Z.; Kevrić, J. (2019), *Car Price Prediction using Machine Learning Techniques*, TEM Journal (DOI 10.18421/tem81-16), «predicen precios con aprendizaje automático sobre catálogos estructurados; aquí las variables se extraen de anuncios en lenguaje libre»; [P026] Muça, M.; Bani, K.; Alla, A. (2026), *A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning*, International Journal of Advanced Computer Science and Applications (DOI 10.14569/ijacsa.2026.0170845), «integran datos públicos albaneses por scraping; en este trabajo el énfasis está en la conversión con TRMI fechada y en auditar la procedencia»; [P009] Du, Z.; Yang, Z.; Zhang, Y.; Li, S.; Liu, Y. (2026), *Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices*, Advances in Economics, Management and Political Sciences (DOI 10.54254/2754-1169/2026.38524), «modelan depreciación no lineal y heterogeneidad de marca con evaluación fuera de muestra; este informe no estima una tasa anual y reporta la pérdida de muestra como hallazgo»; y [P029] Vidal Alejandro, P.; Muñiz-Cuza, C. E.; Calas Torres, A. (2024), *Using AI in the informal currency market: evidence from Cuba*, Applied Economics (DOI 10.1080/00036846.2024.2416091), «estudian el mercado informal de divisas en Cuba; aquí esa tasa es una convención de conversión fechada, no el objeto de estudio». El criterio `V4.prior_art_engagement.diploma` pide «Closest prior works cited and briefly contrasted»: las cuatro obras están citadas y contrastadas por el rasgo que separa al trabajo de cada una, no solo listadas.

El contraste es más delgado en el subgrupo de procedencia: [P023] Priestley, O'Donnell y Simperl (2023), *A Survey of Data Quality Requirements That Matter in ML Development Pipelines*, Journal of Data and Information Quality (DOI 10.1145/3592616); [P024] Hohensinner y otros (2026), *Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs*, arXiv:2601.14311; y [P025] Wenger, Li, Zhao y Shmatikov (2024), *Data Isotopes for Data Provenance in DNNs*, Proceedings on Privacy Enhancing Technologies (DOI 10.56553/popets-2024-0024) aparecen en la misma línea como «los antecedentes directos del diferenciador de procedencia y calidad, citados aquí como marco sin discusión de resultados». E2-05 registra que sus flags `Citada: no` son falsos —§71.6 los nombra—, de modo que el catálogo (líneas 1751–1753 y 2577–2581) subestima el compromiso real del cuerpo; README línea 1770 añade que «la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo», atribución a §71.7 que E2 consigna como no verificable. Para el nivel diploma el umbral de obras citadas y brevemente contrastadas queda cubierto por los cuatro pares de §71.6; la declaración «sin discusión de resultados» y la ausencia de consultas de descubrimiento delimitan el alcance de esa cobertura.

— polarity: positive · confidence: high · related: [[#C002]], [[#C046]], [[#P009]], [[#P014]], [[#P023]], [[#P024]], [[#P025]], [[#P026]], [[#P029]] · criteria: V4.prior_art_engagement.diploma

### F-V4-003 — Contribuciones (C003): entregables sin reclamo de precedencia

El claim C003, «**Contribuciones:** base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 13 artefactos» (§Resumen ES, línea 28; §Abstract EN, línea 177; §61, líneas 1433–1437), lleva etiqueta `novelty` por el calificativo «panel interactivo autocontenido». El enunciado describe cuatro verificaciones internas y no formula precedencia frente a obra alguna: no hay «primero», «novedoso» ni «método nuevo». En el mapa de E2 ninguna entrada reivindica como aporte propio el Parquet particionado con manifiesto SHA-256, el panel sin CDN, los timers con estado atómico ni los 13 artefactos; el vecino temático [P026] Muça y otros (2026) se contrasta en §71.6 por la conversión con TRMI fechada y la auditoría de procedencia, no por esos entregables. Bajo `V4.prior_art_engagement.diploma`, no hay obra próxima citada que se solape con este alcance ni contraste que lo contradiga; el diferenciador del trabajo se declara en C002 y se articula en §71.6, mientras C003 solo inventaría entregables.

La divergencia interna ya registrada en C003 —§61 (línea 1435) describe `Data/dashboard.html` junto a seis gráficos Plotly enlazados desde el apéndice, frente a `AUTOMATIZACION.md` (línea 2339), «un solo archivo de 107 KB sin peticiones externas»— concierne a la descripción del artefacto, no a un reclamo de originalidad, y no introduce solapamiento con el inventario de E2.

— polarity: neutral · confidence: high · related: [[#C003]], [[#C002]], [[#F-V4-001]], [[#P026]] · criteria: V4.prior_art_engagement.diploma
