---
type: audit-artifact
phase: v9-ethics
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T12:28:33-04:00
audited_document: .playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
level: diploma
---

## Resumen

- Declaración de IA presente y completa en §69 (bloque 1), con herramientas, fases y protocolo de contraste; los bloques 3–10 no la reiteran ni la contradicen.
- Privacidad de anunciantes declarada en tres bloques y operada en el scraper de Telegram; una tensión con la copia Parquet «para analizar y publicar» que conserva teléfonos.
- COI, doble uso y licencia no se exigen a nivel diploma; están declarados, y el estado de la licencia diverge entre §71 y README.

### F-V9-001 — Declaración de uso de IA con herramientas, fases y protocolo de supervisión

El bloque 1 (`INFORME_TECNICO.md`) dedica la sección §69 (L1496–1500) a la declaración bilingüe: «Las herramientas de IA (OpenCode/Claude Code con las skills `review`, `deep-research` y `technical-writing`) se usaron en investigación, redacción, código y traducción. Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas; la huella queda en `reviews/» (L1498). La versión en inglés (L1500) replica herramientas, fases y contraste, y añade el caso concreto de un R² citado como 0,277 corregido a 0,274. El bloque 2 (`README.md`) remite dos veces a esa sección: «El uso de IA en redacción, código y auditoría se describe en §69 del informe técnico» (L1768) y «se declara en §69 del informe técnico» (L1770). El criterio `V9.ai_use_declaration.diploma` se lee: «Declaration of generative-AI use in research and writing recommended if any AI tools were used»; la declaración cubre además los campos que el nivel master exige (herramientas, fases, supervisión). §55 (L1370) y §56 (L1410) mencionan otras skills de redacción y marketing sin enumerarlas en §69; el documento no presenta esa diferencia como contradicción.

— polarity: positive · confidence: high · related: [] · criteria: V9.ai_use_declaration.diploma

### F-V9-002 — Cobertura de la declaración de IA en los diez bloques del corpus

La búsqueda de `Declaración`, `declaración de IA`, `uso de IA`, `inteligencia artificial`, `IA generativa`, `generative AI` y `AI use` sobre los 10 bloques `# ARCHIVO:` da declaración textual solo en el bloque 1 (§69, L1496–1500) y dos remisiones en el bloque 2 (L1768, L1770). Los bloques 3–10 —`PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `AUTOMATIZACION.md`, `ESTRUCTURA_ESPACIO.md`, `mapas/README.md` y `referencias.md`— no contienen declaración de IA ni referencia a §69. No hay artefacto `corpus-diploma-2026-11-28.v7-*` en `reviews/` al momento de esta revisión, por lo que el contraste con densidad de patrones de IA no se pudo ejecutar y no se emite hallazgo cruzado con `[[#F-V7-…]]`.

— polarity: neutral · confidence: high · related: [] · criteria: V9.ai_use_declaration.diploma

### F-V9-003 — Privacidad de anunciantes declarada y aplicada en tres bloques

El bloque 1 formula la regla en §10: «Protección de datos personales, ciberseguridad y derechos de autor: antes de publicar resultados deben verificarse las normas cubanas vigentes y aplicar solo datos agregados, sin nombres, teléfonos ni información personal de anunciantes» (L137; versión EN en L279). El bloque 2 la describe ya ejecutada: «no publica datos personales de anunciantes —los teléfonos se almacenan en la base de trabajo pero se excluyen de la publicación— y conserva la procedencia de cada dato» (L1770). El bloque 1 la reitera en §71.15: «los anuncios contienen datos de contacto que se excluyen de la publicación» (L1562). El propio §27 documenta que el scraper público de Telegram «redacta teléfonos» (L979). El criterio `V9.data_ethics.diploma` se limita al consentimiento cuando hay sujetos humanos; aquí la privacidad de terceros anunciantes aparece declarada de forma explícita y reiterada en tres bloques.

— polarity: positive · confidence: high · related: [] · criteria: V9.data_ethics.diploma

### F-V9-004 — Copia Parquet descrita «para analizar y publicar» conserva 12.538 teléfonos

`ARQUITECTURA_DATOS.md` (bloque 5, §0, L2157–2166) presenta el Parquet compacto como «la copia compacta para analizar y publicar» y cuantifica su contenido: «849 MB → 27,5 MB (10.379 anuncios, 974 autos, 23.697 imágenes, 14.512 revisiones, 12.538 teléfonos y 716 precios), con las mismas filas, columnas y valores». Frente a la declaración de `README.md` (L1770) y §71.15 (L1562) de que los teléfonos se excluyen de la publicación, el corpus no describe ningún paso de retirada de columnas de contacto entre esa copia y su publicación. La tensión se sitúa entre la declaración de privacidad y el artefacto que el propio documento designa como base para publicar; el inventario E3 confirma el directorio `Data/analisis_rentabilidad/data/compacto/` (~27,5 MB declarados) en el repositorio.

— polarity: negative · confidence: medium · related: [] · criteria: V9.data_ethics.diploma

### F-V9-005 — Encuesta y entrevistas como contexto, sin anonimización ejecutada declarada

§71.15 (bloque 1, L1562–1564) declara: «No se reclutaron sujetos humanos: la encuesta de 33 respuestas y las entrevistas se tratan como documentación de contexto, no como datos experimentales; no se requirió un procedimiento de anonimización ejecutado». El bloque 3 precisa en §5: «Las respuestas son agregadas y anónimas; el grupo documentado en `Data/repos-autos-referencias/ENCUESTAS_Y_ENTREVISTAS.md` que incluye nombres se usa solo como contexto interno y no se publica» (L1909). El bloque 1 había señalado en §48 que las entrevistas son «anónimas salvo el grupo de AutosxCuba —que incluye nombres y requiere cuidado—» (L1298). El documento describe el material publicado como agregado y anónimo, y declara simultáneamente que no ejecutó un procedimiento de anonimización; no nombra comité de ética ni consentimiento informado, ausencias que el criterio diploma no exige al no haberse reclutado sujetos.

— polarity: neutral · confidence: high · related: [] · criteria: V9.data_ethics.diploma

### F-V9-006 — Declaración de ausencia de conflicto de intereses, no exigida en diploma

§71.15 (bloque 1, L1563) registra «Se declara ausencia de conflicto de intereses» y `README.md` (bloque 2, L1768) «No se declara conflicto de intereses». No aparece patrocinador ni tutor declarado en ninguno de los 10 bloques. El criterio `V9.coi_statement.diploma` se lee: «Not required»; la declaración existe como información adicional, sin que el nivel la demande.

— polarity: neutral · confidence: high · related: [] · criteria: V9.coi_statement.diploma

### F-V9-007 — Doble uso declarado como no sensible, con salvedad de datos de contacto

§71.15 (bloque 1, L1562; EN L1564) declara: «El tema no se considera de doble uso sensible, con la salvedad de que los anuncios contienen datos de contacto que se excluyen de la publicación». El objeto del corpus —análisis de precios del mercado automotor cubano, conversión con TRMI y scraping de catálogos públicos— no corresponde a las categorías sensibles que el criterio enumera (LLMs, vigilancia, bioseguridad, armas autónomas). El criterio `V9.dual_use.diploma` se lee: «Not required unless topic is clearly dual-use sensitive»; la declaración cubre la única salvedad que el propio texto identifica.

— polarity: neutral · confidence: high · related: [] · criteria: V9.dual_use.diploma

### F-V9-008 — Repositorio, bases y fuentes localizadas en el cuerpo del documento

`README.md` (bloque 2) imprime la URL «https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba» en L1625 y en L1768, y la tabla «Fuentes de datos» (L1674–1684) nombra los 8 marketplaces, 11 concesionarios, Revolico, repos externos y fuentes oficiales (ONEI, Gaceta Oficial 65/2026, BCC, elTOQUE). El bloque 1 añade en §71.5: «Las bases crudas están en `Data/Revolico/` gestionadas con Git LFS y reconstruibles desde `chunks/MANIFEST.json`; el repositorio público es https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba» (L1552), y §10 (L132–138) sitúa el marco normativo de la recolección. Los criterios diploma piden solo «Repo URL printed somewhere in the document if code exists» y «data sources mentioned in methodology»; no se declaran versión fijada, DOI permanente ni licencia formal en esta sección, extremos no requeridos al nivel.

— polarity: positive · confidence: high · related: [] · criteria: V9.data_availability_statement.diploma, V9.code_availability_statement.diploma

### F-V9-009 — Estado de la licencia divergente entre §71 y README

Tres pasajes del corpus describen la licencia en estados incompatibles. `README.md` (L1768) afirma: «Licencia: código MIT y datos derivados CC BY 4.0; las fuentes de terceros se rigen por sus propias condiciones». `INFORME_TECNICO.md` §71.5 (L1552) dice «No se ha declarado todavía una licencia de datos o código» y §71.15 (L1562, L1564) «la licencia queda pendiente de declaración» / «a license is still pending». El artefacto E3 registra un archivo `LICENSE` en la raíz del repositorio cuyo texto coincide con lo declarado en README. La divergencia se localiza en el bloque 1, que conserva un estado superado frente al bloque 2 y al checkout; la licencia no forma parte de los criterios V9 exigibles en diploma.

— polarity: neutral · confidence: medium · related: [] · criteria: V9.data_availability_statement.diploma

### F-V9-010 — Sin hallazgo cruzado con densidad de IA por ausencia de V7

El directorio `reviews/` contiene para este slug los artefactos E1, E2, E3, el plan y V2, pero no `corpus-diploma-2026-11-28.v7-*`. El `v7_ai_density_hint` llega vacío y, según el protocolo del evaluador, V9 continúa sin contraste de densidad. La declaración de §69 (L1496–1500) cubre investigación, redacción, código y traducción, es decir, las fases donde el corpus registra uso de IA (§55 L1370, §56 L1410); no se emite hallazgo de sección de alta densidad fuera del alcance declarado por falta de medición de V7.

— polarity: neutral · confidence: high · related: [] · criteria: V9.ai_use_declaration.diploma
