---
type: audit-artifact
phase: v9-ethics
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T15:12:39-04:00
audited_document: .playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

## Resumen

- La declaración de IA de §69 incluye herramientas, fases y protocolo de contraste, y los 10 bloques del corpus la reiteran o remiten a ella; cubre el umbral `diploma` (recomendada).
- La privacidad de anunciantes está declarada y operada: teléfonos excluidos de publicación, copia Parquet limitada a análisis interno y consentimiento informado declarado para las encuestas preexistentes.
- COI y licencia no se exigen en diploma; ambos están declarados sin divergencia, y E3 confirma el repositorio público y `LICENSE` (MIT + CC BY 4.0).

### F-V9-001 — Declaración de uso de IA con herramientas, fases y protocolo de contraste en §69

El bloque 1 (`INFORME_TECNICO.md`) dedica §69 (L1503–1507) a la declaración bilingüe: «Las herramientas de IA (OpenCode/Claude Code con las skills `review`, `deep-research` y `technical-writing`) se usaron en investigación, redacción, código y traducción. Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas; la huella queda en `reviews/`, `manifiesto_ejecucion.jsonl` y `VERSIONES.json» (L1505). La versión en inglés (L1507) replica herramientas y fases y añade el caso verificable de un R² citado como 0,277 corregido a 0,274. El criterio `V9.ai_use_declaration.diploma` se lee: «Declaration of generative-AI use in research and writing recommended if any AI tools were used»; la declaración cubre también los campos que el nivel master exige (herramientas, fases, supervisión). Otras secciones nombran skills adicionales de redacción y presentación —`readme-writing`, `diataxis-docs`, `marketing-copy`, `pptx` (L1377)— y de marketing y SEO (L1417), sin que el texto presente esa enumeración más amplia como contradicción con §69.

— polarity: positive · confidence: high · related: [[#F-V9-002]], [[#F-V9-003]] · criteria: V9.ai_use_declaration.diploma

### F-V9-002 — Los diez bloques del corpus contienen la declaración o una remisión explícita a §69

El encabezado `# ARCHIVO:` aparece exactamente 10 veces (L8, L1631, L1789, L2067, L2167, L2247, L2307, L2415, L2475, L2522). El bloque 1 contiene la declaración completa (L1503–1507) y el bloque 2 la remite dos veces: «El uso de IA en redacción, código y auditoría se describe en §69 del informe técnico» (L1780) y «se declara en §69 del informe técnico» (L1782). Los bloques 3–10 remiten igualmente: L1869 (`PRESENTACION_STORYTELLING.md`, «en la redacción y el análisis»), L2069 (`MODELOS_Y_FUNCIONES.md`), L2169 (`ARQUITECTURA_DATOS.md`), L2267 (`ALCANCE_Y_RETENCION.md`), L2309 (`AUTOMATIZACION.md`), L2417 (`ESTRUCTURA_ESPACIO.md`), L2477 (`mapas/README.md`) y L2524 (`referencias.md`). La búsqueda de `Declaración`, `uso de IA`, `inteligencia artificial`, `IA generativa` y `AI use` da cobertura 10/10, con una sola declaración sustantiva centralizada y nueve remisiones.

— polarity: positive · confidence: high · related: [[#F-V9-001]] · criteria: V9.ai_use_declaration.diploma

### F-V9-003 — Sin hallazgo cruzado de densidad de IA por ausencia de artefacto V7

El `v7_ai_density_hint` llega vacío: `reviews/` contiene para este slug los artefactos del plan, E1, E2 y E3, pero no `corpus-diploma-2026-11-28-v2.v7-*`. Según el protocolo del evaluador, V9 continúa sin contraste de densidad y no emite hallazgo con `[[#F-V7-NNN]]`. El alcance declarado en §69 (investigación, redacción, código y traducción, L1505) comprende las fases en las que el propio corpus registra uso asistido (L1377, L1417); no hay medición de densidad que permita señalar una sección alta fuera de ese alcance.

— polarity: neutral · confidence: high · related: [[#F-V9-001]] · criteria: V9.ai_use_declaration.diploma

### F-V9-004 — Privacidad de anunciantes declarada en el marco legal y aplicada en la captura

El bloque 1 formula la regla en §10: «Protección de datos personales, ciberseguridad y derechos de autor: antes de publicar resultados deben verificarse las normas cubanas vigentes y aplicar solo datos agregados, sin nombres, teléfonos ni información personal de anunciantes» (L144). La auditoría de procedencia (§18, L863) califica a WhatsApp/Telegram/Facebook como «No verificables como fuente estadística; requieren consentimiento y sin datos personales», y §28 describe que el scraper público de Telegram «redacta teléfonos» (L986). El bloque 2 describe la regla ya ejecutada: «no publica datos personales de anunciantes —los teléfonos se almacenan en la base de trabajo pero se excluyen de la publicación— y conserva la procedencia de cada dato» (L1782), y §71.8 añade que «los anuncios contienen datos de contacto que se excluyen de la publicación» (L1618; EN L1620). El criterio `V9.data_ethics.diploma` exige declaración de consentimiento cuando hay sujetos humanos; aquí la privacidad de terceros anunciantes aparece declarada y operada en cuatro pasajes de dos bloques.

— polarity: positive · confidence: high · related: [[#F-V9-005]] · criteria: V9.data_ethics.diploma

### F-V9-005 — Copia Parquet caracterizada como análisis interno, con exclusión de contacto previa a la publicación

`ARQUITECTURA_DATOS.md` (bloque 5, §0, L2175–2184) cuantifica la copia compacta: «849 MB → 27,5 MB (10.384 anuncios, 979 autos, 23.703 imágenes, 14.646 revisiones, 12.546 teléfonos y 716 precios), con las mismas filas, columnas y valores» (L2178–2180). El propio pasaje precisó su destino: «La SQLite sigue siendo la base de trabajo del capturador; el Parquet es la copia compacta para análisis interno; los campos de contacto se excluyen antes de cualquier publicación» (L2181–2182). La presencia de 12.546 teléfonos en la copia interna queda así separada del conjunto publicado, en coherencia con la declaración de `README.md` (L1782) y de §71.8 (L1618). No aparece en el corpus una descripción de esa copia como base de publicación.

— polarity: positive · confidence: high · related: [[#F-V9-004]] · criteria: V9.data_ethics.diploma

### F-V9-006 — Encuestas y entrevistas con consentimiento informado declarado y sin sujetos reclutados

§71.8 (bloque 1, L1618–1620) declara: «Las encuestas y entrevistas proceden de instrumentos documentados en `Data/repos-autos-referencias/ENCUESTAS_Y_ENTREVISTAS.md`, que registra consentimiento informado explícito y anonimización del grupo nominal; no se reclutaron sujetos nuevos para este informe: la encuesta de 33 respuestas y las entrevistas se tratan como documentación de contexto, no como datos experimentales; no se requirió un procedimiento de anonimización ejecutado». El bloque 3 coincide en §5: «Las respuestas son agregadas y anónimas; el grupo documentado en `Data/repos-autos-referencias/ENCUESTAS_Y_ENTREVISTAS.md` que incluye nombres se usa solo como contexto interno y no se publica» (L1923). No se nombra comité de ética ni IRB, extremos que el criterio diploma no exige al declarar ausencia de reclutamiento nuevo.

— polarity: positive · confidence: high · related: [] · criteria: V9.data_ethics.diploma

### F-V9-007 — Declaración de ausencia de conflicto de intereses, no exigida en diploma

§71.8 registra «Se declara ausencia de conflicto de intereses» (L1618; «No conflict of interest is declared», L1620) y `README.md` (bloque 2) «No se declara conflicto de intereses» (L1780). No aparece patrocinador ni tutor declarado en los 10 bloques. El criterio `V9.coi_statement.diploma` se lee: «Not required»; la declaración existe como información adicional sin que el nivel la demande.

— polarity: neutral · confidence: high · related: [] · criteria: V9.coi_statement.diploma

### F-V9-008 — Doble uso tratado como no sensible, con salvedad de datos de contacto

§71.8 declara: «El tema no se considera de doble uso sensible, con la salvedad de que los anuncios contienen datos de contacto que se excluyen de la publicación» (L1618; EN L1620). El objeto del corpus —precios del mercado automotor cubano, conversión con TRMI fechada y captura de catálogos públicos— no corresponde a las categorías sensibles que enumera el criterio (LLMs, vigilancia, bioseguridad, armas autónomas), y la salvedad que el propio texto identifica queda cubierta por la declaración de privacidad. El criterio `V9.dual_use.diploma` se lee: «Not required unless topic is clearly dual-use sensitive».

— polarity: neutral · confidence: high · related: [[#F-V9-004]] · criteria: V9.dual_use.diploma

### F-V9-009 — Repositorio, bases crudas y fuentes localizados en el cuerpo del documento

§71.5 sitúa el código y las bases: «Las bases crudas están en `Data/Revolico/` gestionadas con Git LFS y reconstruibles desde `chunks/MANIFEST.json`; el repositorio público es https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba» (L1560), y `README.md` (L1780) imprime la misma URL y añade el comando de reconstrucción. La tabla «Fuentes de datos» (L1686–1697) nombra los marketplaces, concesionarios y fuentes oficiales. El artefacto E3 (`reviews/corpus-diploma-2026-11-28-v2.e3-artifacts.md`, L6–7) registra ese `repo_url` con estado `repo_clone_status: success`. Los criterios diploma piden solo «Repo URL printed somewhere in the document if code exists» y «data sources mentioned in methodology»; no se declaran commit fijado ni DOI permanente, extremos no exigibles al nivel.

— polarity: positive · confidence: high · related: [] · criteria: V9.data_availability_statement.diploma, V9.code_availability_statement.diploma

### F-V9-010 — Licencia MIT/CC BY 4.0 declarada sin divergencia entre documento y `LICENSE`

La licencia aparece declarada en tres pasajes del corpus: §71.5 «Licencia declarada: código MIT y datos derivados CC BY 4.0 (archivo `LICENSE`)» (L1560), §71.8 «la licencia está declarada en §71.5 y en el archivo `LICENSE` (MIT para código, CC BY 4.0 para datos derivados)» (L1618; EN L1620) y `README.md` «Licencia: código MIT y datos derivados CC BY 4.0; las fuentes de terceros se rigen por sus propias condiciones» (L1780). No queda en el texto el estado pendiente que aparecía en la pasada anterior. E3 confirma la coherencia: «`LICENSE` existe y declara MIT para código y CC BY 4.0 para datos derivados y documentación, con exclusión expresa de fuentes de terceros; coincide con §71.5 (L1560), §71.8 (L1618–1620) y README (L1780)» (`corpus-diploma-2026-11-28-v2.e3-artifacts.md`, L88; 14 líneas, L82 y L96). La licencia no forma parte de los criterios V9 exigibles en diploma; la declaración es uniforme en los 10 bloques que la mencionan o remiten a ella.

— polarity: positive · confidence: high · related: [[#F-V9-009]] · criteria: V9.data_availability_statement.diploma
