---
type: audit-forensic
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T20:05:00-05:00
audited_document: .playground/audit-cache/corpus-diploma-2026-12-03-v4/corpus-diploma-2026-12-03-v4.text.md
audited_document_title: Informe, README, storytelling, modelos, arquitectura, alcance, automatización, espacio, mapas y referencias
language: es
level: diploma
preset: Standard
phases_executed: [0, 1, 2, 3]
dimensions_run: [V1, V2, V3, V4, V5, V6, V7, V8, V9]
dimensions_skipped: []
phase1_failures: []
phase2_failures: []
execution_note: "Los evaluatees E2 y V6 agotaron el límite de uso en su primer intento; los artefactos quedaron escritos (E2) o se regeneraron en un reintento (V6). Un subagente a la vez, por instrucción del usuario."
phase_artifacts:
  plan: corpus-diploma-2026-12-03-v4.plan.md
  e1: corpus-diploma-2026-12-03-v4.e1-claims.md
  e2: corpus-diploma-2026-12-03-v4.e2-literature.md
  e3: corpus-diploma-2026-12-03-v4.e3-artifacts.md
  v1: corpus-diploma-2026-12-03-v4.v1-structure.md
  v2: corpus-diploma-2026-12-03-v4.v2-methodology.md
  v3: corpus-diploma-2026-12-03-v4.v3-results-evidence.md
  v4: corpus-diploma-2026-12-03-v4.v4-novelty.md
  v5: corpus-diploma-2026-12-03-v4.v5-state-of-the-art.md
  v6: corpus-diploma-2026-12-03-v4.v6-reproducibility.md
  v7: corpus-diploma-2026-12-03-v4.v7-writing.md
  v8: corpus-diploma-2026-12-03-v4.v8-bibliography.md
  v9: corpus-diploma-2026-12-03-v4.v9-ethics.md
previous_iterations: [reviews/corpus-diploma-2026-12-02-v3.md]
---

# Audit forensic — El precio de moverse en Cuba (corpus total, 10 archivos)

## §0 — Resumen del documento

El corpus auditado es el «Corpus total de documentación» de *El precio de moverse en Cuba*, proyecto de Carlos Antonio Acea Jimenez con fecha de portada 23 de noviembre de 2026, estado declarado «Fase 6 — scraping y captura de catálogos y anuncios, en curso» y nivel `master` en el §71 de cumplimiento. Reúne diez archivos —`INFORME_TECNICO.md`, `README.md`, `PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `AUTOMATIZACION.md`, `ESTRUCTURA_ESPACIO.md`, mapas y `Data/referencias.md`— ensamblados y leídos como un único documento bilingüe de 2.721 líneas, con Parte I en español, Parte II como espejo inglés y bloques ES/EN a partir del §13. La pasada de auditoría se ejecutó con `level=diploma` y preset Standard sobre esa misma nómina de diez archivos que en v3, para conservar la comparabilidad.

El corpus afirma un análisis exploratorio y descriptivo del mercado automotor cubano construido sobre precios **pedidos** —no transaccionados—, sin series históricas, con normalización monetaria por la TRMI informal fechada en 930 CUP/USD al 18/11/2026. La hipótesis falsable H1 («los precios de los tres tiers de marca provienen de la misma distribución») se contrasta con Kruskal-Wallis: H = 46.782, p = 0,00000 sobre n = 1.248 anuncios, con rechazo enunciado como «p < 0,001»; el intervalo bootstrap de la diferencia de medianas premium−económico queda en 10.000–29.500 USD (2.000 réplicas) y el Welch sobre locales con precio da t = 0,81, p = 0,42713. Las cifras centrales del mercado son 1.289 autos únicos de Revolico, 2.218 anuncios limpios (1.527 locales y 691 de importación), 8 marketplaces, 256 vehículos de 11 concesionarios, mediana local de 21.400 USD y kilometraje mediano de 30.000 km. Las líneas base se calculan por MAE sobre 1.506 usados locales (18.132,04 USD la mediana global; 16.496,22 USD la mediana por marca); el modelo hedónico principal sin `hp` alcanza R² = 0,102 sobre n = 593 y el completo con `hp` R² = 0,319 sobre n = 30 (p del F = 0,228), sin que ninguno de sus siete regresores alcance p < 0,05. El recuento de gasolineras aparece como 137 en la fuente Overpass/OSM (§41) y como 131 en el estado final del mapa (§42). La novedad se declara explícitamente local: procedencia y normalización como objeto de auditoría sobre datos cubanos, «no método nuevo».

En artefactos, el corpus documenta el repositorio público `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba` con licencia MIT para código y CC BY 4.0 para datos derivados, un expediente de auditoría de 15 artefactos, 58 fichas bibliográficas [1]–[58] (35 citadas en prosa, 23 solo listadas, 12 con `metadata incomplete`) y un mapa literario E2 de 81 papers en diez clústeres C1–C10. La base cruda se conserva en 82 chunks de 10 MB bajo Git LFS con `MANIFEST.json` y verificación OK; la copia compacta particionada se describe como 849 MB → 27,5 MB (10.384 anuncios, 979 autos, 23.703 imágenes, 14.646 revisiones, 12.546 teléfonos y 716 precios) con SHA-256 por archivo. La trazabilidad de ejecución comprende `VERSIONES.json` (Python 3.14.10, 61 paquetes, `commit` de generación y `commit_resultados: 1e17e7e`), `manifiesto_ejecucion.jsonl`, semilla `SEED = 20261127` propagada como `PROYECTO_SEED` y alineada con `PYTHONHASHSEED`, `requirements.lock.json`, `test_smoke_pipeline.py` con cuatro pruebas superadas y `mkdocs build --strict` sin errores. El apéndice visual registra cinco cuadros y seis gráficos.

El alcance de esta cuarta pasada cubrió la re-ejecución completa de E1–E3 y V1–V9 con criterios `diploma` y subagentes uno por uno. La verificación bibliográfica practicó consultas en vivo: 45 DOIs contra OpenAlex, cinco identificadores arXiv, cinco URLs institucionales y procedencia local para [42] y [44]; dos `WebSearch` devolvieron HTTP 402 y Crossref respondió 429 para [19] y [34], sin que esas respuestas se usaran para inferir datos.

**Qué cambió desde v3 y salvedades que permanecen.** El plan de corrección se ejecutó en fases A–E con los commits `2e84fc3`, `1d75744`, `59138a5`, `c2dd98a`, `8b3db12`, `1cf6b86`, `0fe0df6`, `a2a9bff` y `806dac4`: (A) se separaron los universos de cálculo —KW n = 1.248 frente a `modelo_candidatas` = 1.018, Welch ejecutado sobre 1.506 usados + 21 nuevos, `hp` presente en 76 filas y `mileage_km` en 593, modelo principal sin `hp` n = 593 frente al completo n = 30, siete regresores más intercepto y anomalías p1–p99—; (B) se añadieron índice global, nota de numeración, se eliminaron 249 placeholders y la fila suelta, se dejó única el ancla `cuadro-2`, se numeraron 6.1/6.2/6.3 y se incorporaron glosario, captions, `marcas_cuba.md`, la cita de `gaceta65.pdf` y la Resolución 14 declarada; (C) se ampliaron `VERSIONES.json` con dependencias, Python real y `commit_resultados`, el manifiesto de ejecución, `PYTHONHASHSEED`, el lockfile, el snapshot semanal y el `mkdocs --strict` OK; (D) la bibliografía pasó de 44 a 58 entradas con [45]–[58], las citas en prosa de 21 a 35 (35/23/58) y se corrigieron [19], [31] y [41]; (E) se excluyeron `telefonos`, `contact_info` y `seller_name` de la publicación, se borraron 13 carpetas temporales, se conservaron los chunks LFS y se declaró el análisis como exploratorio. Persisten, según el propio plan y el corpus, el historial de Git sin purgar (con commits previos que tocaron campos de contacto y sin registro de `filter-repo`/BFG), el snapshot Parquet íntegro de 104 semanas pendiente y la cadencia semanal no automatizada, la tensión entre `VERSIONES.json` y el lockfile separado, `python3` sin pandas y operadores `~=` frente al entorno congelado; a ello se suman las copias desactualizadas de metadatos en el bloque README, la fila de [41] y los rótulos heredados en la tabla de §71.7, las obras `likely missing` SPADE, Khder, Azevedo-Gottlieb y Gorodnichenko, y los enlaces del anexo visual a destinos ausentes en el corpus único.

## §v1 — v1-structure


# V1 — Structure (findings)

### F-V1-001 — Andamiaje macroestructural positivo: VSN-C, hipótesis falsable y contribuciones enumeradas

El documento sostiene un andamiaje macroestructural ordenado en torno al patrón VSN-C. El Resumen de la Parte I se titula «Resumen (VSN-C: visión, pasos, novedad, contribuciones)» (§25, líneas 25–32) y el Abstract de la Parte II «Abstract (VSN-C: vision, steps, news, contributions)» (§174, líneas 174–181); ambas secciones enumeran Vision, Steps, News y Contributions como viñetas etiquetadas con el mismo orden y contenido (líneas 27–30 y 176–179). La hipótesis central se enunció como falsable — «**Hipótesis falsable (H1):**» (línea 32) y «**Falsifiable hypothesis (H1):**» (línea 181) — y se operacionalizó con Kruskal-Wallis, con el rechazo asociado a p < 0,001. La sección «Contribuciones» (§34, líneas 34–39) enumera cuatro ítems con verbos activos en el encabezado («Base compacta reproducible», «Panel interactivo», «Pipeline desatendido», «Expediente de auditoría»).

La observación es de polaridad positiva: el esquema macro — visión, pasos, novedad, contribución, hipótesis falsable — se presenta explícito en las dos lenguas y sin ambigüedad en las viñetas VSN-C.

Observaciones de arquitectura interna: la hipótesis aparece solo en el Resumen/Abstract (§25–32 y §174–181) y no se formaliza como par H0/H1 en otra sección del cuerpo; el objetivo (§41, líneas 41–45) se expresa como una sola prosa («Su objetivo actual es realizar un análisis del mercado automotor cubano…») sin objetivos específicos numerados ni mapeo explícito objetivo↔capítulo, y la contribución se ubica antes del primer capítulo numerado (§34–39 preceden a «## 1. Objetivo», §41).

— polarity: positive · confidence: high · related: 

### F-V1-002 — Referencias y numeración residuales en el storytelling y el apéndice visual

La transición del corpus v3 al v4 dejó registro de correcciones aplicadas: las ocurrencias de «pendiente de descripción» pasaron a 0, la fila suelta de la tabla de §71.1 fue retirada y la ancla duplicada `cuadro-2` quedó única (línea 1945); el corpus v4 tampoco contiene `\ref{}`, `Tabla ??`/`Figure ??`/`Figura ??`, ni `[?]` en contexto de cita.

Quedan observaciones de integridad transversal: la secuencia de las admoniciones del storytelling no es correlativa — «Cuadro 3 — ver datos» (línea 1854) precede a «Cuadro 1 — ver datos» (línea 1923), y «Cuadro 5 — ver datos» (línea 1987) precede a «Cuadro 4 — ver datos» (línea 2044); el Anexo «Anexo: cuadros y gráficos» (§2098, líneas 2098–2113) enlaza a destinos como `02-seccion.md#cuadro-1`, `01-seccion.md#cuadro-3`, `06-seccion.md#cuadro-4`, `04-seccion.md#cuadro-5`, `03-seccion.md#grafico-1`, `04-seccion.md#grafico-5`, además de `../dashboard.html` y `../graficos/index.md`, que no existen en el corpus único.

— polarity: negative · confidence: high · related: [[#F-V1-001]]

### F-V1-003 — Frontmatter incompleto: falta dedicatoria, agradecimientos y firma de tutor; se declara nivel master

La portada (§10–17) registra metadatos de proyecto, autor, fecha, estado y idioma, pero no incluye dedicatoria, agradecimientos ni dictamen o calificación del tutor. La firma final del cuerpo (§69–71.8, cierre en §71.8, líneas 1640–1649) corresponde a «**Firma / Signature:** Carlos Antonio Acea Jimenez», del autor, sobre la declaración de IA; no consta firma de tutor o asesor. §71 se titula «Cumplimiento de estándares de nivel master / Master-level standards» (§1527) y no incluye apartado «Diploma» ni «Trabajo de Diploma». La versión del corpus en curso incorporó una línea de «Índice / Contents (ruta rápida)» (§19, línea 19) que atenúa la ausencia de índice formal, aunque sin sustituir un índice completo.

— polarity: negative · confidence: high · related: [[#F-V1-002]]

## §v2 — v2-methodology


# V2 — Methodology (findings)

### F-V2-001 — Evaluación in-sample; contraste entre baseline y modelo sin métrica común

El §71.4 (línea 1561) declara el alcance exploratorio: «no hay partición de entrenamiento/prueba, validación cruzada ni evaluación fuera de muestra, y las cifras se calculan sobre los propios anuncios que se describen» ([[#C010]]). Las métricas publicadas se calculan sobre universos de observación distintos: las bases se estiman con MAE sobre n = 1.506 anuncios de usados locales ([[#C018]]; INFORME §71.1, líneas 1533–1534), mientras el modelo principal sin `hp` alcanza R² = 0,102 sobre n = 593 ([[#C005]]; MODELOS §3.1, línea 2184) y el completo con `hp` llega a R² = 0,319 sobre n = 30 ([[#C006]]). No se publica el MAE del modelo propio ni una métrica común que concrete el contraste con la línea base, por lo que la predicción ingenua queda sin contraste formal frente al modelo. MODELOS §4 (línea 2216) declara: «No se afirma causalidad: el modelo es de asociación sobre un corte transversal». El criterio `V2.baselines` para `level=diploma` se lee: «≥1 baseline; may be trivial (random / mean predictor / simplest model)» — el mínimo se cumple con la mediana global ingenua — y el criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named)» — los datasets y las métricas quedan nombrados, pero los splits no existen por diseño.

— polarity: negative · confidence: high · related: [[#C005]], [[#C006]], [[#C010]], [[#C018]] · criteria: V2.baselines.diploma, V2.reproducibility_protocol.diploma

### F-V2-002 — Pruebas estadísticas y remuestreo sobre el diseño declarado no pareado

La §71.3 (línea 1550) declara: «No hay diseño pareado: los anuncios son observaciones independientes, por lo que no se aplican Wilcoxon de pares ni t de diferencias; se usan Kruskal-Wallis y Welch para grupos independientes». La metodología reporta el contraste no paramétrico (Kruskal-Wallis, H = 46,782, p = 0,00000, n = 1.248; [[#C002]]), el intervalo bootstrap de la diferencia de medianas premium−económico (10.000–29.500 USD, 2.000 réplicas; [[#C003]]) y el Welch con varianzas desiguales ejecutado sobre los locales con precio (t = 0,81, p = 0,42713; [[#C004]]), más el OLS con p-valores y prueba F y el VIF ([[#C005]], [[#C006]], [[#C007]]). MODELOS §3.1 (línea 2182) distingue el intervalo bootstrap (diferencia de medianas no ajustada) del coeficiente log-lineal ajustado. El criterio `V2.statistical_tests` para `level=diploma` se lee: «Recommended for paired comparisons; not required. Reporting std-dev across trials suffices.»; el documento supera ese mínimo al reportar pruebas y remuestreo para el diseño declarado, sin aplicar corrección por comparaciones múltiples, exigible en niveles superiores.

— polarity: positive · confidence: high · related: [[#C001]], [[#C002]], [[#C003]], [[#C004]], [[#C006]], [[#C007]] · criteria: V2.statistical_tests.diploma

### F-V2-003 — Tamaño muestral del modelo completo y ausencia de análisis de potencia

El modelo completo (con `hp`) se estima sobre n = 30 observaciones de 1.018 candidatas ([[#C006]]) y ninguno de sus siete regresores alcanza p < 0,05 ([[#C007]]). La §71.3 (línea 1550) fija la unidad de tamaño: «El tamaño se mide en anuncios (1.018 candidatas de 8 marketplaces), no en ensayos experimentales». El criterio `V2.sample_size` para `level=diploma` se lee: «≥10 independent trials per configuration; ≥5 datasets/instances»; con la unidad declarada en anuncios el conteo bruto supera el mínimo de instancias frente a las 8 marketplaces, pero el modelo completo queda reducido a 30 observaciones completas con siete regresores y pocos grados de libertad, y no se registra análisis de potencia para la conclusión de no significancia ([[#C005]], [[#C006]], [[#C009]]).

— polarity: neutral · confidence: medium · related: [[#C005]], [[#C006]], [[#C007]], [[#C009]] · criteria: V2.sample_size.diploma

## §v3 — v3-results-evidence


# V3 — Results & Evidence (findings)

### F-V3-001 — El contraste R² del modelo completo se lee como ablación con muestras distintas

El claim C006 sostiene que el modelo completo (con `hp`) frente al modelo principal sin ese término «dispone de 30 observaciones completas de 1.018 candidatas (R² = 0,319; p del F = 0,228)». La evidencia citada — §71.2 (líneas 1544) y §3.1 (líneas 2173–2184) — describe la ablación del término `hp`: al retirarlo, la muestra pasa de 30 a 593 observaciones y el R² baja de 0,319 a 0,102, y el propio §71.2 registra que «el cambio de especificación y el cambio de muestra se informan juntos». El lenguaje del claim y la tabla de ablación presentan esa caída del R² (0,319 → 0,102) como el efecto del término `hp` sobre el modelo. La evidencia disponible no respalda esa atribución de forma aislada: los dos ajustes se calcularon sobre muestras distintas (30 observaciones en el modelo completo; 593 en el principal), de modo que el contraste de R² queda entrelazado con la restricción de muestra. El claim puede sostenerse como descripción de ambas especificaciones, pero la lectura de la ablación excede lo que la evidencia citada respalda.

— polarity: negative · confidence: high · related: [[#C005]], [[#C006]]

### F-V3-002 — El recuento de gasolineras diverge entre la fuente OSM (§41) y el estado final del mapa (§42)

Los claims C047 y C049 reportan recuentos distintos del mismo fenómeno. §41 (líneas 1123, 1192–1194) afirma que Overpass/OSM «devolvió 137 gasolineras en La Habana» y que esas 137 se cargan en `Data/mapas/gasolineras.csv` y en la capa del mapa offline; §42 (línea 1215) declara un estado final de «131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords) y 22 talleres (todos con coords)». Ambos números aparecen respaldados por artefactos propios (CSV de gasolineras, mapa offline, `mapa_elementos.sqlite`), pero la evidencia registrada en las dos secciones no incluye una reconciliación cruzada explícita entre la fuente (137) y el estado final (131). El inventario de artefactos (E3) vincula las cifras a `Data/mapas/gasolineras.csv` y al mapa generado, de modo que la discrepancia queda abierta dentro del corpus: la lectura del claim C047 (fuente) y la del claim C049 (estado final) no se resuelven en la evidencia presentada.

— polarity: negative · confidence: high · related: [[#C047]], [[#C049]]

### F-V3-003 — El rechazo H1 se formula como «p < 0,001» frente al valor tabulado «p = 0,00000»

El claim C001 afirma que H1 «se rechaza con p < 0,001 en la corrida vigente», con eco en §34 (línea 1094) y §59. La evidencia citada para respaldarlo — §71.3 (líneas 1550) y §60 (línea 1427) — tabula H = 46,782, p = 0,00000 sobre n = 1.248 (`comparaciones.csv`; tres tiers reales, `desconocido` excluido) y el intervalo bootstrap de la diferencia de medianas premium−económico de 10.000 a 29.500 USD con 2.000 réplicas (claim C003). El bound «p < 0,001» es consistente en magnitud con el valor tabulado (0,00000), pero no coincide con la forma reportada por la evidencia tabulada, y el claim deja pendiente la verificación de que la «corrida vigente» citada corresponde al mismo conjunto de anuncios que el n = 1.248 del contraste (§71.3).

— polarity: negative · confidence: medium · related: [[#C001]], [[#C002]], [[#C003]]

## §v4 — v4-novelty


# V4 — Novelty (findings)

### F-V4-001 — Diferenciador de procedencia y trazabilidad declarado con alcance local

El único claim del inventario de afirmaciones del corpus que porta el tipo `novelty` es el C016 «Novedad declarada: procedencia y normalización sobre datos cubanos, no método nuevo» (e1-claims.md, líneas 205–215), con eco en el C084 «Catorce obras [45]–[58] se citan como marco o contraste, sin reclamar prioridad» (líneas 899–906). La novedad se declara en el Resumen del INFORME_TECNICO.md bajo la clave VSN-C (sección «Resumen», líneas 25–30) con el texto: «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría, siguiendo a Priestley y otros [23] en calidad de datos y a Hohensinner y otros [24] en trazabilidad; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta». C016 la restatea como «contribución de procedencia/normalización aplicada a anuncios cubanos en lenguaje libre; se invoca marco previo, no algoritmo nuevo».

El diferenciador se repite en §71.6 (líneas 1573–1573) y en el subpunto «Alcance de la novedad» del §70 (línea 1809): «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método». Contra el mapa de literatura de E2, los antecedentes directos del eje provienen de Priestley y otros [23], Hohensinner y otros [24], Wenger y otros [25] (encuestas de calidad y trazabilidad) y García Figal y otros [53] (mercado informal cubano como libro de órdenes); el hypothesis check H1 del mapa registra que ningún estudio hedónico empírico de autos usados en Cuba aparece en los clusters consultados.

Contra los criterios de nivel para `diploma`, `V4.scope_of_novelty_claim.diploma` admite novedad local («first application to Z») y `V4.differentiation_from_prior_art.diploma` exige un diferenciador nombrado al menos una vez, incluso de forma informal; en ambos puntos el documento se mantiene dentro del alcance declarado. La afirmación de novedad queda registrada como local —aplicación a datos cubanos de un marco previo, sin método nuevo— y no como contribución metodológica global.

— polarity: positive · confidence: high · related: [[#C016]], [[#C084]], [[#P023]], [[#P052]] · criteria: V4.differentiation_from_prior_art.diploma

### F-V4-002 — Eje de conversión y señales de precio se superpone con antecedentes previos

El C016 delimita el diferenciador declarado («no un método nuevo»), pero el cuerpo del documento articula la novedad sobre ejes que el mapa de E2 ya registra como cubiertos: la conversión monetaria con la TRMI informal y las señales de precio de anuncios («precios pedidos», §71.4); los antecedentes más cercanos incluyen Hulten [12], Griliches [45], Engers [55], Du [9], Gavazza [46], Emons-Sheldon [47], Bakos [48], Clay [49], Baylis-Perloff [50] y García Figal [53].

El contraste del §71.6 (líneas 1573–1573) agrupa esos antecedentes «como marco sin discusión de resultados», lo que deja sin contrastar de forma concreta el eje de normalización con la TRMI frente a la pipeline local. El criterio `V4.prior_art_engagement.diploma` exige que los antecedentes cercanos queden citados y brevemente contrastados; en el eje central, la atención se concentra en marcos generales sin una comparación directa con la conversión local.

Por tanto, el solape de arte previo (prior art overlap) se registra en los ejes de conversión monetaria, señales de precio y hedónico; la novedad que sobrevive se concentra en la aplicación a contexto cubano y en la auditoría de procedencia. El documento declara que no se reclama método nuevo, y esa restricción delimita el alcance del claim.

— polarity: negative · confidence: medium · related: [[#C016]], [[#P052]], [[#P053]], [[#P067]] · criteria: V4.prior_art_engagement.diploma

## §v5 — v5-state-of-the-art


# V5 — State of the Art (findings)

Evaluador V5 del pipeline `/review`. Calibración contra `level=diploma` a partir de las subsecciones V5 de `level-criteria.md` (cobertura, recencia, peso de citación y works faltantes). El mapa de literatura es **E2** (`reviews/corpus-diploma-2026-12-03-v4.e2-literature.md`): preset Standard, 25 consultas, **81 papers** (L1=63, L2=15, L3=3) organizados en **10 clústeres C1–C10**, con ranking `relevance × log(citations + 1) × recency_decay(year)`. La bibliografía del documento es `Data/referencias.md`: **58 entradas [1]–[58]**, con **35 citadas en prosa / 23 sólo listadas** (recuento vigente) y **12 fichas con `metadata incomplete`** (1, 4, 6, 7, 10, 12, 31, 34, 35, 37, 38 y 39). La revisión v4 incorporó las obras que la v3 dejó como `likely missing` —Griliches [45], Gavazza [46], Emons-Sheldon [47], Bakos [48], Clay [49], Baylis-Perloff [50], Dargay-Gately [51], Datta [52], García Figal [53], Prieto [54], Engers [55], Requena-Silvente [56], Pan [57] y Song-Shmatikov [58]— más las fuentes institucionales [42]–[44]; el §70 y el §71.7 las presentan como «marco o contraste», y el diferenciador declarado sigue siendo la aplicación a datos cubanos y la trazabilidad, no un método nuevo.

## Convenciones operativas de este análisis

- **Cobertura por clúster**: `cited_listed` = la obra figura en `Data/referencias.md`; `cited_prose` = mención nominal en el cuerpo (§17, §19, §59, §70, §71.6, §71.7).
- **Peso de citación** (criterio `V5.citation_weight.diploma`): load-bearing = párrafo propio o ≥2 referencias narrativas que sostienen una afirmación; decorativa = registrada en `§70`/`§71.7` «sin discusión de resultados».
- **Actualidad** (criterio `V5.recency.diploma`): ≥30% de citas de los últimos 5 años (publicación ≥2021; fecha de referencia 2026-12-03).

### F-V5-001 — Cobertura del clúster principal: las obras [45]–[58] cerraron los huecos

Con la incorporación de las **14 obras** que la revisión v3 dejó como `likely missing` —Griliches [45], Gavazza [46], Emons-Sheldon [47], Bakos [48], Clay [49], Baylis-Perloff [50], Dargay-Gately [51], Datta [52], García Figal [53], Prieto [54], Engers [55], Requena-Silvente [56], Pan [57] y Song-Shmatikov [58]— junto a las fuentes institucionales [42] (Decreto 163/2026), [43] (ONEI) y [44] (TRMI), la bibliografía pasa de **44 a 58 entradas** y el mapa E2 registra `Cited in document: yes` para las absorbidas. El documento las articula en el §70 y el §71.7 como **«marco o contraste»**, y el §71.6 declara que el diferenciador sigue siendo la aplicación a datos cubanos y la trazabilidad, no un método nuevo.

El cómputo por clúster del mapa E2 (total en el mapa, **n=81**) arroja **C1 11/14 (79 %)**, **C2 6/9 (67 %)**, **C3 10/10 (100 %)**, **C4 5/8 (63 %)**, **C6 4/7 (57 %)**, **C7 4/6 (67 %)**, **C8 6/12 (50 %)**, **C9 4/7 (57 %)**, **C10 1/3 (33 %)** y **C5 1/4 (25 %)**. Contra el criterio `V5.coverage_breadth` para `level=diploma` —«el clúster principal de trabajo alrededor del tema se cubre (10–25 papers)»— la cobertura global del núcleo se sostiene con la ampliación.

— polarity: positive · confidence: high · related: [[#P015]], [[#P035]], [[#P036]], [[#P037]], [[#P055]] · criteria: V5.coverage_breadth.diploma

### F-V5-002 — Recencia de la bibliografía: literatura reciente por encima del umbral

Sobre las **58 fichas** de `Data/referencias.md`, la fracción de obras con publicación **≥2021** (criterio `V5.recency` para `level=diploma`: **≥30 %** de los últimos 5 años, fecha de referencia 2026-12-03) queda por encima del umbral. La revisión v3 calculó **22/44 ≈ 50 %** sobre la biblioteca previa; la ampliación a la v4 mantiene la zona alta de la distribución, aunque la mayoría de las incorporaciones [45]–[58] aportan clásicos (Griliches 1961, Bakos 1998, Clay 2001, Dargay-Gately 1999, Engers 2008, Requena-Silvente 2006, Song-Shmatikov 2019, Prieto 2014, Gavazza 2014, Emons-Sheldon 2009, Baylis-Perloff 2002, Datta 2017) junto a **García Figal [53] (arXiv:2503.03858, 2025)** y a las institucionales [42]–[44] (2026).

En la ventana de **preprints de los últimos 18 meses**, la representación se concentra en **Hohensinner [24] (arXiv:2601.14311, 2026)**; el preprint de García Figal [53] corresponde a un tema distinto (divisas informales). La exigencia de seguimiento de los últimos 18 meses figura en `V5.recency.phd`, por lo que la calibración del diploma queda cubierta, aunque la cobertura de preprints recientes sobre el core de precios de autos usados resulta escasa.

— polarity: positive · confidence: high · related: [[#P052]], [[#P066]] · criteria: V5.recency.diploma

### F-V5-003 — Obras importantes ausentes: clásicos de dispersión y marketplace pendientes

El mapa E2 mantiene una lista `likely missing` de obras con alta citación y relevancia para afirmaciones portantes que la v4 no absorbió. Entre las más cargadas figuran **SPADE (P063; 337 citas; clúster C8)**, **Khder (P074; 528 citas; clúster C9)**, **Azevedo-Gottlieb (P003; 172 citas; clúster C1)** y **Gorodnichenko (P038; 134 citas; clúster C4)**. La afirmación portante del documento sobre la dispersión de precios pedidos frente a los transaccionados (H2; §71.4: «los precios son pedidos, no transaccionados») se sostiene ahora con los marcos absorbidos **Bakos [48], Clay [49] y Baylis-Perloff [50]**, pero la contraparte empírica que modela la brecha entre listados y transacciones permanece fuera de la bibliografía.

Con el criterio `V5.missing_important_work` para `level=diploma` («las top-3 más citadas del clúster»), las omisiones señaladas superan el tolerable en los clústeres C1, C4, C8 y C9.

— polarity: negative · confidence: medium · related: [[#P003]], [[#P038]], [[#P063]], [[#P074]] · criteria: V5.missing_important_work.diploma

## §v6 — v6-reproducibility


# V6 — Reproducibility (findings)

Tres hallazgos sobre la reproducibilidad del corpus v4, contrastados con el inventario E3. Las citas reproducen el texto auditado con anclaje de sección y línea; las rutas de repositorio se citan en `backticks`.

### F-V6-001 — Cadena de reproducción declarada de extremo a extremo

El corpus describe un orquestador único con semilla declarada y propagada, captura del entorno real y registro por ejecución: «Comando único: `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`» (§71.5, l. 1567) y «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga por la variable de entorno `PROYECTO_SEED`; solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas» (§71.5, l. 1567). La sección de auditoría a dos años añade «`PYTHONHASHSEED`: `run_all.py` lo fija al mismo valor que `PROYECTO_SEED` para todos los subprocess» (§5, l. 2427), de modo que semilla de proceso y semilla de hash quedan alineadas en el valor `20261127`. `VERSIONES.json` consigna «Python real del entorno, **dependencias instaladas** (`pip freeze`, 61 paquetes), hash de `config.py`, `commit` de generación y **`commit_resultados: 1e17e7e`** con nota explícita de que el commit de generación no es el que produjo las cifras» (§5, l. 2422); el inventario E3 precisa `python` `3.14.10`, `commit` `0fe0df6168db1101cc2651799c039dcce01c3ab9` y `commit_resultados` `1e17e7e` con su nota (E3, l. 103), misma cifra que el corpus. `manifiesto_ejecucion.jsonl` registra «una línea por corrida con commit de generación, commit de resultados, Python, SHA de los 8 scripts, entradas y salidas SHA-256, número de filas por CSV, métricas de calidad de `tests.csv`, semilla, `watermark_antes` y estado» (§5, l. 2423), y las marcas de agua se escriben «solo tras verificar la salida» (§4, l. 2404). E3 confirma que `watermarks.json` y el manifiesto repiten los mismos SHA-256 que `VERSIONES.json` (E3, l. 104–106) y que `requirements.lock.json` congela el entorno real coincidente con la lista de dependencias (E3, l. 104, 96). La prueba de humo anunciada en §71.5 (l. 1567), `python3 Auxiliares/herramientas/test_smoke_pipeline.py`, figura ejecutada en E3 con cuatro pruebas superadas (E3, l. 86). Para el nivel `diploma`, esta infraestructura cubre documentación, dependencias, semillas y punto de entrada (`V6.documentation.diploma`, `V6.environment.diploma`, `V6.determinism.diploma`, `V6.entry_points.diploma`).

— polarity: positive · confidence: high · related: [[#71.5 Protocolo, semillas y reproducción]], [[#F-V6-003]]

### F-V6-002 — Datos reconstruibles: copia compacta sin contacto y chunks LFS verificados

La disponibilidad se apoya en una base cruda no versionada como archivo único, pero reconstruible: «Las bases crudas están en `Data/Revolico/` gestionadas con Git LFS y reconstruibles desde `chunks/MANIFEST.json`» (§71.5, l. 1567). El bloque de chunks detalla que la base «se dividió en **82 chunks de 10 MB** en `Data/Revolico/chunks/`, con un `MANIFEST.json` que guarda el SHA-256 del archivo completo, el orden, el offset y el hash de cada fragmento. La verificación de los 82 chunks dio OK» (§54, l. 1363), y que `scripts/01_ingest.py` reconstruye la base desde los chunks si el SQLite no existe (§54, l. 1365). E3 confirma `db_chunks verify` → `OK (82 chunks)` sobre 157 objetos LFS y los manifiestos de `chunks/` y `pipeline_chunks/` (E3, l. 27, 119, 133). La publicación excluye datos personales: «los anuncios contienen datos de contacto que se excluyen de la publicación» (§71.8, l. 1642); E3 precisa que la tabla `telefonos` no se exporta a la copia compacta y que `contact_info`/`seller_name` quedan fuera de `anuncios` y `autos` (E3, l. 111–113), con `MANIFEST.json` SHA-256 de la copia particionada (E3, l. 112). La publicación del sitio queda comprobada por «`mkdocs build --strict` termina sin errores ni enlaces rotos» (§61, l. 1437) y por «Publicación: `mkdocs build --strict`, KPIs no vacíos, snapshot semanal reciente» (§4, l. 2414), con E3 registrando `mkdocs build --strict` OK (E3, l. 81, 126). Estos elementos corresponden a `V6.data_availability.diploma` — fuentes y chunks con SHA-256 y ruta de reconstrucción declaradas — y a `V6.documentation.diploma`.

— polarity: positive · confidence: high · related: [[#54. Base de datos distribuida en chunks]], [[#F-V6-003]]

### F-V6-003 — Salvedades declaradas que acotan la reproducción completa

El propio corpus declara tres límites materiales. Primero, el snapshot semanal guarda huellas, no datos: «**Snapshot semanal implementado (huellas):** `Auxiliares/herramientas/snapshot_semanal.py` escribe `Data/snapshots/YYYY-Www/SNAPSHOT.json` con SHA-256 de la copia compacta, KPIs, tests, watermarks y referencias, más `Data/snapshots/LATEST.json`. Es inmutable: no sobrescribe la semana existente. El usuario decide cuándo invocarlo; la cadencia automática no se activó sin su pedido. **Sigue pendiente el snapshot Parquet íntegro** (104 semanas ≈ 2 años) por su costo de espacio; la copia versionada es `data/compacto/` y su refresco es manual» (§5, l. 2425). E3 coincide al describir el `SNAPSHOT.json` de `2026-W49` como «huellas + punteros (no copia Parquet completa)» con la nota de que el snapshot íntegro sigue pendiente (E3, l. 107). Segundo, la exclusión de contacto no cubre el historial: la declaración de §71.8 (l. 1642) se refiere a la publicación, mientras E3 registra que los commits previos que tocaron `telefonos`/`contact_info` permanecen en la historia y que no se detectó reescritura mediante `filter-repo`/BFG ni purga que elimine esas entradas (E3, l. 114), junto con la decisión de conservar el snapshot LFS verificado sin regenerarlo mientras la extracción esté detenida (§5, l. 2429; E3, l. 120). Tercero, existe una tensión interna sobre el lockfile: §5 (l. 2422) afirma «el estado exacto está en `VERSIONES.json`, no en un lockfile separado», pero la misma sección enumera «`Data/analisis_rentabilidad/requirements.lock.json`: dependencias exactas del entorno real (`VERSIONES.json`)» (§5, l. 2426), y E3 lo cuenta entre los artefactos versionados nuevos y coincidentes con `VERSIONES.json` (E3, l. 96, 104). Estas salvedades se hallan explícitamente documentadas —lo que favorece la trazabilidad— pero dejan sin cerrar la reproducción bit a bit del estado íntegro y la eliminación histórica de los datos de contacto.

— polarity: negative · confidence: high · related: [[#5. Auditoría a dos años]], [[#F-V6-001]]

## §v7 — v7-writing


# V7 — Writing & AI tics (findings)

Tres hallazgos sobre la escritura del corpus de diez archivos, leído como un único documento de 2.721 líneas. Las citas reproducen el texto auditado con anclaje de sección y línea; los recuentos son aproximados y se calculan sobre el corpus íntegro salvo indicación contraria. La descripción se limita a qué patrón aparece, con qué densidad y en qué sección; no se emite juicio sobre autoría.

### F-V7-001 — Winston (FSM): VSN-C rotulado, títulos instructivos en el relato y títulos de bitácora en §14–§68

La arquitectura se nombra a sí misma de forma simétrica en los dos resúmenes: «## Resumen (VSN-C: visión, pasos, novedad, contribuciones)» (l. 25) y «## Abstract (VSN-C: vision, steps, news, contributions)» (l. 174), cada uno con cuatro etiquetas en negrita. La entrada de novedad es la más densa de las cuatro: «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría, siguiendo a Priestley y otros [23] en calidad de datos y a Hohensinner y otros [24] en trazabilidad; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (l. 29); su espejo inglés reproduce la misma construcción con «sample loss from missing variables is reported as a finding and is not hidden» (l. 178). VSN-C aparece además como término de glosario —«VSN-C (visión, pasos, novedad, contribuciones)» (l. 1810)—, de modo que el esquema queda declarado tres veces en el corpus.

Las oraciones temáticas abren párrafo en el relato con regularidad: «En Cuba, salir de casa no empieza cuando uno abre la puerta. Empieza antes: mirando el reloj, calculando cuánto se tarda en llegar a la parada, si pasará el ómnibus, si habrá que esperar una hora más o si habrá que improvisar» (§1 del storytelling, l. 1846); «Lo primero que uno debe saber es que el mercado está dividido en dos partes: la de los **marketplaces**, donde vende principalmente el particular o el pequeño comercial, y la de los **concesionarios y tiendas oficiales**, donde el precio lo fija la marca o el importador autorizado» (§3, l. 1961); «Lo que aparece en el anuncio es solo la superficie. Debajo hay cuatro corrientes que mueven el precio:» (§5, l. 2014); «Tomamos como referencia **`Egyptian-Used-Cars`**, uno de los análisis de mercado automotriz más completos que tenemos» (§7, l. 2062). Los cierres de sección se señalan con bloques citados: «> *Encontramos un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar.*» (l. 1973), «> Cruzar estas cuatro capas convierte un catálogo de anuncios en inteligencia de mercado» (l. 2028), y el cierre general «> *Empezamos hablando de esperar el ómnibus. Terminamos entendiendo el precio de moverse.*» (l. 2086), seguido de «**¿Cuánto cuesta realmente moverse en Cuba?**» (l. 2090).

Los títulos instructivos se concentran en el relato y en los documentos de análisis —«## 2. La alternativa personal: cuatro preguntas antes de comprar» (l. 1887), «### ¿Cuánto costaría moverse?» (l. 1897), «### ¿Quién lo mantiene?» (l. 1907), «### ¿Qué devuelve la inversión?» (l. 1913), «## 5. Las cuatro fuerzas invisibles» (l. 2012), «## 4. Lo que NO se hace (y por eso el análisis es honesto)» (l. 2212), «## 1. El problema real» (l. 2242), «## 7. Límites que hay que aceptar» (l. 2497)—. En contraste, un grupo de títulos de §14–§68 nombra la operación de edición y no el contenido: «## 39. Continuación del scrapeo y presentación narrativa (18/11/2026)» (l. 1163), «## 45. Reescritura de la sección 3 del storytelling (18/11/2026)» (l. 1250), «## 46. Apertura de la sección 3 del storytelling (18/11/2026)» (l. 1258), «## 47. Reescritura de la sección 4 del storytelling (18/11/2026)» (l. 1266). Son títulos relacionales, propios de una bitácora de trabajo, y conviven con títulos semánticos dentro del mismo informe.

Las listas desempeñan enumeraciones y contribuciones —«## Contribuciones» con cuatro entradas (l. 34–39), los ocho pasos del «### Marco general (8 pasos, derivado de los trabajos revisados)» (l. 875–884)—; en §14–§68 pasan a ser el formato dominante y sustituyen al párrafo, con filas automáticas como «Registro automático de archivo / Automatic file entry» (l. 323). Las leyendas de figuras tienen dos registros: rótulos esqueléticos dentro del texto —«??? info "Cuadro 1 — ver datos"» (l. 1923) con «Indicadores del mercado (KPIs)» (l. 1927)— y rótulos autocontenidos en el anexo —«Cuadro 5 — Coeficientes y significancia del modelo hedónico de precios» (l. 2108). La voz narrativa alterna el impersonal «uno» (nueve apariciones; «En Cuba, salir de casa no empieza cuando uno abre la puerta», l. 1846) con el plural inclusivo —«Nuestra base reúne **<!-- kpi:autos_revolico -->1.289 autos únicos de Revolico**» (l. 1917), «Cada semana sumamos una observación real de precios» (l. 2092)— y el registro social «Porque detrás de cada anuncio hay una familia, un negocio y una pregunta que merece una respuesta con datos» (l. 2089).

— polarity: positive · confidence: high · related: [[#Resumen]], [[#9. Cierre]], [[#F-V7-002]]

### F-V7-002 — Pinker: metadiscurso de guía, diferenciador reiterado, nominalizaciones de procedencia y mitigaciones con anclaje

El metadiscurso aparece como guía de lectura, no como relleno: «Esta es la historia de un mercado donde el combustible cambia con la divisa, el ómnibus ya no llega como antes y el carro propio se volvió infraestructura doméstica» (l. 1834), «Aparece el primer problema: el precio.» (l. 1893), «Si la sección anterior era una fotografía, esta es la película.» (l. 1979), «una nota que define el propósito de la sección: mostrar la forma real del mercado después de separar el ruido, sin explicar el proceso de adquisición de datos» (l. 1260). En los documentos metodológicos adopta forma de balance: «La justificación es metodológica y también empírica: se dice qué se calculó, por qué esa forma y qué límite tiene con los datos actuales» (l. 2124) y «El mapa de trabajos académicos está en `Data/referencias.md` (58 entradas); el corpus de documentación de usuario cita sobre todo fuentes oficiales cubanas, por lo que la cobertura académica de README y storytelling sigue siendo parcial» (l. 2246). La densidad es de un marcador por apertura de sección narrativa (≈10 en las 3.817 palabras del storytelling) y casi nula en los bloques de bitácora.

La forma equivalente al *professional narcissism* de Pinker no se expresa aquí como «la literatura reciente ha mostrado», sino como repetición del posicionamiento del propio proyecto: «el diferenciador declarado sigue siendo la aplicación a datos cubanos y la trazabilidad, no un método nuevo» aparece en §70 (l. 1519), en su espejo inglés (l. 1521), en §71.7 (l. 1638) y en el README (l. 1809); se acompaña de «La última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo (§71.7 del informe)» (l. 1809) y «Este proyecto nace para juntarlas» (l. 1955). Es una autodescripción del proceso, cuatro veces, en tres archivos distintos.

El *hedging-as-tic* está presente pero ligado a incertidumbre declarada: 14 «puede», dos «quizá», un «parece», un «no siempre» y dos «todavía no». Ejemplos: «Puede haber combustible y, aun así, no poder echarlo» (l. 1905); «Quien mira solo el precio de entrada puede terminar pagando más al salir» (l. 1985); «no siempre con direcciones públicas verificables» (l. 1909); «bibliotecas que quizá ya no necesitamos, por ejemplo `duckdb` (66 MB)» (l. 2540). Por secciones, el storytelling registra 2,6/1.000 palabras y `ESTRUCTURA_ESPACIO.md` 9,9/1.000 (cuatro mitigaciones —tres «puede» y un «quizá»— en 404 palabras), mientras §1–§12 y §69–§71 no registran ninguna de las formas contabilizadas.

Las comillas de distanciamiento (*shudder quotes*) aparecen en «Estas funciones no "descubren" nada: hacen que los valores sean comparables» (l. 2134), «no hay un solo precio del “auto cubano”, sino muchos precios según marca, estado y documentación» (l. 1965), «Falso “anomaly” en HTTP 200» (§11, l. 155; espejo §11 EN, l. 297) y «El objetivo no es "comprar un motor más rápido", sino cambiar la complejidad por ejecución de `O(total)` a `O(nuevo + particiones consultadas)`» (l. 2244). Los metaconceptos más frecuentes son `análisis` (87), `auditoría` (33), `procedencia` (18), `dispersión` (15), `asimetría` (12), `trazabilidad` (11), `normalización` (8), `conversión` (8) y `automatización` (8); se concentran en §13–§33 (4,4/1.000 palabras) y §69–§71.8 (8,2/1.000) y son escasos en el storytelling (1,8/1.000). Casi todos van unidos a un artefacto o una cifra —«la procedencia y la normalización se tratan como objeto de auditoría» (l. 29)—, lo que contrasta con la *curse of knowledge*: el glosario condensa en una sola línea «TRMI (tasa de cambio informal), VSN-C (visión, pasos, novedad, contribuciones), WAHA (API de WhatsApp), MTProto (protocolo de Telegram)» (l. 1810), mientras en el cuerpo «SHAP» (l. 843) y «Kruskal-Wallis» (l. 32) preceden a sus secciones de definición (§3.3, l. 2192; §3 de `MODELOS_Y_FUNCIONES.md`, l. 2162). La concretitud compensa: «`"80,000 km"` se leía como 80 km» y «Corregirlo cambió la mediana de kilometraje de 80 a <!-- kpi:km_medianos -->30.000 km» (l. 2139), «un auto de 13.000 USD entraba como 13 USD y era rechazado» (l. 2138), «un BMW viejo y un Lada viejo, con el mismo año en la chapa, no cuentan la misma historia» (l. 1983) y «un anuncio con `updated_on_by_user=2024-12-17` seguía en HTTP 200 el 17/11/2026 (~699 días)» (l. 813).

— polarity: neutral · confidence: high · related: [[#70. Referencias verificadas]], [[#F-V7-001]], [[#F-V7-003]]

### F-V7-003 — Romero §13: cinco Don'ts operativos, tres inoperantes, densidad de patrones de IA y espejo ES/EN incompleto

De los ocho *Don'ts* de Romero §13, cinco tienen operadores identificables en registro académico. **d2 (*not just X, but Y*)**: cinco líneas con seis apariciones: tres narrativas, la primera con la variante «no es solo» —«El problema no es solo encontrar quién repare: es conseguir la pieza y esperar la importación, con el vehículo parado» y «un auto detenido no solo deja de mover: deja de generar» (l. 1911); «El precio no solo refleja costos: también refleja lo que la gente espera y lo que todavía no puede conseguir» (l. 2026)— y otros tres matizan distinciones técnicas —«no solo precio absoluto» (l. 2158), «Mide distancia relativa al comparable, no solo dólares absolutos» (l. 2159) y «compara distribuciones completas, no solo medias» (l. 2196). **d3 (tricolon con tercero de cola larga)**: «el combustible cambia con la divisa, el ómnibus ya no llega como antes y el carro propio se volvió infraestructura doméstica» (l. 1834) y «llegar al trabajo, llevar a los niños a la escuela o mover mercancías sin depender de un horario ajeno» (l. 1881) presentan el tercer miembro marcadamente más largo; como contrapeso, «flotas envejecidas, frecuencias irregulares y largas colas» (l. 1848), «esperar, adaptarse, llegar tarde» (l. 1850) y «Priestley [23], Hohensinner [24] y Wenger [25]» (l. 1573) son trías equilibradas. **d4 (trampa de la abstracción)**: «inteligencia de mercado» (l. 2028), «el observatorio del mercado automotor cubano» (l. 2080), «infraestructura doméstica» (l. 1834, 1881), «un **seguro de valor**» (l. 1985) y «Las cuatro fuerzas invisibles» (l. 2012) funcionan como conceptos sin referente directo, aunque el mismo relato los ancla después con «781 millones de pasajeros» (l. 1852) y «1.289 autos únicos» (l. 1917). **d5 (adjetivos blandos)**: siete «significativ-», todos con anclaje estadístico explícito —«ninguno de sus siete regresores alcanza p < 0,05» (l. 2182)— salvo «una pendiente anual estadísticamente significativa» (l. 1919) y «dejó de ser significativa» (l. 1985), matizadas en la frase siguiente; sin ancla numérica en el propio modificador quedan «**Hallazgo normativo crítico:**» (l. 1341), «son prueba sólida» (l. 2309), «cifras concretas» (l. 1419), «cinco datos duros» (l. 2341) y «el activo más valioso» (l. 2432). **d8 (contar después de mostrar)**: seis cierres en nueve secciones del storytelling repiten la conclusión que ya entregan las cifras —«> *Encontramos un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar.*» (l. 1973), «> Cruzar estas cuatro capas convierte un catálogo de anuncios en inteligencia de mercado» (l. 2028), «El mapa no es un adorno: es la vista desde la que se decide dónde conviene comprar, vender o invertir» (l. 2042), «**El diseño está listo para crecer igual que crezcan los datos.**» (l. 2068), «El resultado de hoy es un informe reproducible; el observatorio del mercado automotor cubano es el destino, no una promesa ya cumplida» (l. 2080) y «Es parte de la historia: el mercado no admite una curva única» (l. 2004).

Los otros tres *Don'ts* se comprobaron y no tienen operación en este corpus: **d1** hay 548 rayas, pero predominantemente parentéticas —«—y de forma más marcada en los últimos meses—» (l. 1875), «—tasa representativa del mercado informal—» (l. 2017), «—con respaldo del Ministerio de Economía y Planificación y del viceministro Oscar Pérez-Oliva Fraga—» (l. 1899)—; no se observa el remate de una línea tras raya: la culminación de la serie de 1834 —«y el carro propio se volvió infraestructura doméstica»— va sin raya, y las rayas restantes insertan precisiones como «—o se pierde—» (l. 1919). **d6** no aparece falsedad sensorial: el registro es económico y técnico. **d7** la agencia de inanimados es convencional y escasa —«el mercado no admite una curva única» (l. 2004), «el mercado no se detiene» (l. 2092), «la edad ya no explica el precio por sí sola» (l. 1919)—, sin atribución de intenciones humanas.

La densidad de patrones varía por bloque. Parte I y Parte II §1–§12: **low**, sin hedging ni d2/d8 y con 8,8 y 0,0 metaconceptos/1.000 palabras respectivamente; aperturas formulaicas del tipo «Se creó» (nueve), «Se añadió» (nueve) y «Se documentó» (tres) concentradas en la bitácora. §13–§33: **medium**, 4,4 metaconceptos/1.000 en 16.937 palabras, 0,1 hedging/1.000 y cero d2/d8. §34–§68: **medium**, 2,5 metaconceptos/1.000, tres «puede», cuatro d5. §69–§71.8: **high**, 8,2 metaconceptos/1.000 en 3.400 palabras y cuádruple repetición del diferenciador; marcado aquí `ai-pattern-density: high` para cotejo con V9. Storytelling: **high** en d3/d5/d8 —2,6 hedging/1.000, dos d2, seis cierres— y **low** en metaconceptos (1,8/1.000); también marcado `ai-pattern-density: high`. `MODELOS_Y_FUNCIONES.md`: **medium**, 3,2 metaconceptos/1.000 y tres d2; `AUTOMATIZACION.md`: **medium**, 4,5/1.000 y 1,2 hedging/1.000. El resto (`README.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `ESTRUCTURA_ESPACIO.md`, mapas y referencias) queda en **low** salvo `ESTRUCTURA_ESPACIO.md`, que alcanza 9,9 hedging/1.000 por cuatro mitigaciones en 404 palabras. El recuento de metaconceptos emplea las formas españolas, de modo que el 0,0 de la Parte II indica cambio de lengua y no ausencia del patrón. La declaración de §69 —«Las herramientas de IA (OpenCode/Claude Code con las skills `review`, `deep-research` y `technical-writing`) se usaron en investigación, redacción, código y traducción» (l. 1507)— se reitera nueve veces como frase de remite —«El uso de IA en redacción, código y auditoría se declara en §69 del `INFORME_TECNICO.md`» (l. 2120, 2225, 2361, 2504, 2562, 2607), con variantes en l. 1821, 1921 y 2321—, un patrón de referencia cruzada formulaico que V9 puede contrastar con la declaración original.

El espejo ES/EN es sistemático pero asimétrico. En §1–§12 la versión inglesa comprime: «Se conservan los nombres anteriores, *AutoDecide Habana* e *ICD Automotive Market Project*, para mantener la trazabilidad» (l. 45) se convierte en «The former name, *ICD Automotive Market Project*, is kept for traceability of existing documentation» (l. 187), sin el primer nombre; «Se corrigieron clasificaciones: Mercadoba y Fagales Market sin sección real; TuCuevita, Mercubano, Mercandil, Revoltillo, QvaVentas, Casinuevo, Publicid, WAnuncios y AnunciosCuba con categoría vacía» (l. 91) pasa a «Corrections: Mercadoba and Fagales Market have no real section; several sites have empty categories» (l. 233); y la precisión «edición oficial descargada en `Data/fuentes_oficiales/gaceta65.pdf`» (l. 85) no aparece en «The framework is **Decree 163/2026** [42] (Official Gazette No. 65, 04/08/2026, in force since 11/08/2026)» (l. 227). En §13–§68 cada sección lleva bloques «**ES.**»/«**EN.**» o un párrafo bilingüe separado por « / », con resúmenes ingleses más cortos —«**EN.** Rewrote the findings section of the storytelling as a narrative: signal-to-noise ratio, median price, fleet age, brands, depreciation curve and undervalued opportunities» (l. 1254)—. El storytelling es íntegramente en español, y la autodescripción de la arquitectura difiere entre portada e índice: «Parte II §1–§12 (espejo inglés)» (l. 19) frente a «Parte I §1–§12, Parte II §1–§71.8» (l. 1812), aunque §13–§71 son bloques bilingües dentro de una sola numeración.

— polarity: neutral · confidence: medium · related: [[#69. Declaración de uso de inteligencia artificial / AI-use declaration]], [[#59. Storytelling alineado con los datos finales]], [[#F-V7-002]]

## §v8 — v8-bibliography


# V8 — Bibliographic integrity (findings)

### F-V8-001 — Las 58 fichas son atribuibles y el recuento 35 citadas / 23 solo listadas cuadra con la prosa

La ficha canónica abre con «Recuento vigente: **35 sí / 23 no / 58 total**» (`Data/referencias.md:12`; copia en `corpus…text.md:2618`). El recuento se reproduce exactamente en el texto auditado: las 21 entradas citadas antes del bloque [45]–[58] son [1], [9], [11], [12], [14], [18], [19], [20], [21], [22], [23], [24], [25], [26], [29], [39], [40], [41], [42], [43] y [44] (p. ej., «siguiendo a Priestley y otros [23] en calidad de datos y a Hohensinner y otros [24] en trazabilidad», `corpus…text.md:29`; «el marco de la revisión hedónica de Hulten [12] y de la heterogeneidad de marca que modelan Du y otros [9]», íd. :32; «el **Decreto 163/2026** [42]», íd. :85; «en línea con los criterios de ética y legalidad del scraping de Krotov, Johnson y Silva [21] y Brown y otros [22]», íd. :1642), más los catorce [45]–[58] mencionados nominalmente en §71.7 («La revisión siguiente incorporó catorce obras de marco y contraste…», íd. :1519) = 35. Los 23 restantes son [2]–[8], [10], [13], [15]–[17], [27], [28] y [30]–[38], todos marcados «Citada en el informe: no». La enumeración del mapa literario (íd. :1638) confirma la misma distribución.

Verificación externa practicada en esta pasada: los **45 DOIs** del corpus consultados en lote contra `https://api.openalex.org/works?filter=doi:…` devolvieron 45 coincidencias (ningún DOI huérfano ni malformado), con años 1970–2026 coherentes con las fichas salvo las excepciones de F-V8-002. Los cinco arXiv ID resolvieron en `https://export.arxiv.org/api/query?id_list=…`: 1711.06970 (2017-11-19), 2403.03812 (2024-03-06), 2101.03788 (2021-01-11), 2601.14311 (2026-01-19) y 2503.03858 (2025-03-05); el último coincide con la fecha «(2025)» de `Data/referencias.md:109`. [45] `https://openalex.org/W1564393333` resolvió (con reserva, F-V8-002). URLs institucionales: [39] `https://www.gov.uk/government/organisations/department-for-transport` → 200; [40] `https://anfac.com/` → 200; [41] `https://www.aeade.net/` → 200 y contenido «AEADE – Asociación de Empresas Automotrices del Ecuador», «Quito - Ecuador»; [43] `http://www.onei.gob.cu/cuba` → 200 con entrada «Anuario Estadístico de Cuba 2025»; [12] `https://newyorkfed.org/research/epr/03v09n3/0309hult.pdf` → 200 (redirecciona a `www.newyorkfed.org/medialibrary/media/research/epr/03v09n3/0309hult.pdf`, `application/pdf`). [42] y [44] tienen procedencia local comprobable: `Data/fuentes_oficiales/gaceta65.pdf` (514 032 B, coincide con «514.032 B, versionada» en `Data/referencias.md:95`) y `Anexos/Investigacion Cambios/trmi_USD.csv`. [6] devuelve 403 («Just a moment…») en `http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005`, tal como declara la ficha (`Data/referencias.md:24`). No se detectó ningún *ghost paper*: las 58 entradas tienen autor u organismo identificable y algún identificador o procedencia verificable; 46 sin bandera y 12 con `(metadata incomplete)` —[1], [4], [6], [7], [10], [12], [31], [34], [35], [37], [38], [39]—, enumeradas del mismo modo en §70 (`corpus…text.md:1515`). Fallos de herramienta registrados sin inferir datos: dos `WebSearch` devolvieron `{"error":{"type":"tool.execution","message":"Web search request failed (HTTP 402)"}}` (consultas sobre [53] y [45]); Crossref devolvió HTTP 429 para [19] y [34]. La identidad de esas entradas se obtuvo por OpenAlex/arXiv, no por esas respuesta fallidas.

— polarity: positive · confidence: high · related: [[#F-V8-002]]

### F-V8-002 — Años y metadatos: [19] está bien en la ficha canónica, pero [37] conserva 2020 frente a 2021 y [45]/[53] arrastran datos inexactos

[19] en la ficha vigente dice: «[19] Pal, N.; Arora, P.; Kohli, P.; Sundararaman, D.; Palakurthy, S. S.. *How Much Is My Car Worth? A Methodology for Predicting Used Cars’ Prices Using Random Forest*. FICC 2018, Springer (capítulo, 2018; preprint arXiv:1711.06970 de 2017) … Orden de autoría y año corregidos según OpenAlex W2770052903 (verificado 03/12/2026): **97 citas** (antes 96); preprint 2017 vs publicación 2018.: preprint 2017, publicación 2018.» (`Data/referencias.md:50`). OpenAlex confirma para el DOI `10.1007/978-3-030-03402-3_28`: año 2018, 97 citas y orden «Nabarun Pal, Priya Arora, Puneet Kohli, Dhanasekar Sundararaman, Sai Sumanth Palakurthy»; la API de arXiv confirma que el preprint de 2017-11-19 lleva otro orden («Pal, Arora, Sundararaman, Kohli, Palakurthy»). Por tanto la corrección canónica (FICC 2018 / preprint 2017, orden de la publicación) es la correcta; la copia insertada en el bloque README del corpus sigue con «(2017)», «96 citas» y el orden del preprint (`corpus…text.md:1769`), es decir, la versión anterior.

Las discrepancias de año señaladas en el encargo quedan así, contrastando OpenAlex contra Crossref (`https://api.crossref.org/works/<doi>`):

- [4] `Data/referencias.md:20`: «Management Science (2017) … **(metadata incomplete: discrepancia de año entre fuentes)**». OpenAlex: 2017; Crossref: `issued 2018-06`, `published-print 2018-06`. Bandera justificada; la ficha no nombra las fuentes en discrepancia.
- [7] `Data/referencias.md:26`: «Applied Economics (2009) … **(metadata incomplete: discrepancia de año entre fuentes)**». OpenAlex: 2009; Crossref: `issued 2010-11`. Bandera justificada.
- [34] `Data/referencias.md:80`: «(2023) … **(metadata incomplete: discrepancia de año entre fuentes; señalado 03/12/2026)**». OpenAlex: 2023; Crossref respondió 429, por lo que en esta pasada no se pudo confirmar el extremo Crossref de la discrepancia.
- [35] `Data/referencias.md:82`: «Transport Policy (2026) … **(metadata incomplete: discrepancia de año entre fuentes)** **(metadata incomplete: discrepancia de año entre fuentes)**». OpenAlex: 2026; Crossref: `issued 2027-01`, `published-print 2027-01` (número de número futuro). El año 2026 de la ficha coincide con OpenAlex; la discrepancia real es con la asignación editorial de Crossref.
- [38] `Data/referencias.md:88`: «(2015) … discrepancia de año documentada: 2015 en OpenAlex, 2016 en Crossref (published-print)». Verificado literalmente: OpenAlex 2015, Crossref `published-print 2016-01`. Caso correctamente documentado.
- [37] `Data/referencias.md:86`: «Etro, F.. *Product Selection in Online Marketplaces*. Journal of Economics & Management Strategy (2020) … **(metadata incomplete: discrepancia de año entre fuentes)**». Aquí la bandera no basta: OpenAlex da **2021** para `10.1111/jems.12428` y Crossref `published-online 2021-05-14` / `published-print 2021-08`; el registro de 2020 que existe en OpenAlex es un preprint de RePEc sin DOI. Para el artículo de revista citado, el año debería ser 2021.

Dos metadatos adicionales: [45] (`Data/referencias.md:101`) indica «The Journal of Business (1961; reimpresión 1971, Harvard UP)» pero el enlace `https://openalex.org/W1564393333` resuelve a «3. Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change», **1971**, Harvard University Press eBooks, DOI `10.4159/harvard.9780674592582.c4`; la ficha lo declara, pero identificador y año principal remiten a registros distintos (la copia de `corpus…text.md:1795` solo pone «(1961)»). [53] (`Data/referencias.md:109`) reza «*Looking into informal currency markets as Limit Order Books: impact of the Cuban case*»; la API de arXiv y OpenAlex coinciden en el título verificable «Looking into informal currency markets as Limit Order Books: **impact of market makers**» (arXiv:2503.03858, 2025-03-05). El resumen sí trata Cuba («scraping data from websites and social media about the Cuban informal currency market»), de modo que el cambio parece una glosa del contenido más que una obra distinta; los dos `WebSearch` para descartar una versión publicada con el subtítulo «Cuban case» fallaron con HTTP 402, así que no se afirma que no exista.

— polarity: negative · confidence: high · related: [[#F-V8-003]]

### F-V8-003 — Coherencia y formato: [41] se corrigió en la ficha pero el mapa de §71.7 sigue presentándolo como fuente cubana; banderas duplicadas y bibliografía duplicada en el corpus

La corrección de [41] está bien redactada en la ficha canónica (`Data/referencias.md:93`): «[41] AEADE — Asociación de Empresas Automotrices del Ecuador. https://www.aeade.net/. Citada en el informe: sí (§70, como **contraste gremial regional**). **No soporta estadísticas de matriculaciones cubanas** (corrección V8-001, 03/12/2026): la fuente es ecuatoriana; las cifras de Cuba se toman de ONEI [43] y del marco legal [42].» El §70 la reitera: «AEADE [41], asociación gremial **ecuatoriana** (contraste regional; **no** fuente de matriculaciones cubanas, corrección 03/12/2026)» (`corpus…text.md:1515`). Sin embargo, la tabla del mapa literario en §71.7 mantiene verbatim la fila `| [41] | Cuba: divisas informales | AEADE (s.f.) | Estadísticas de matriculaciones |` (íd. :1619), que atribuye a la gremial ecuatoriana matriculaciones cubanas, precisamente lo que la ficha desmiente. El mismo rótulo de categoría «Cuba: divisas informales» agrupa a [39] Department for Transport / DVLA (Reino Unido, íd. :1617), [40] ANFAC (España, íd. :1618), [33] Guerra (Ciudad de México, íd. :1611) y a [34]/[35] (Estados Unidos, íd. :1612–:1613). La prosa correcta de §70 y la tabla de §71.7 contradicen; conviene relabelar la categoría o reubicar las filas. WebFetch a `https://www.aeade.net/` devolvió el encabezado «AEADE – Asociación de Empresas Automotrices del Ecuador» y la dirección «Quito - Ecuador», lo que confirma la corrección.

Formatos: en la ficha canónica, [35] (`Data/referencias.md:82`) y [37] (íd. :86) repiten dos veces el mismo bloque `**(metadata incomplete: discrepancia de año entre fuentes)**`, y [38] (íd. :88) añade un segundo bloque `**(metadata incomplete: discrepancia de año documentada)**` tras una nota que ya lo decía; [19] (íd. :50) termina con el fragmento roto `…: preprint 2017, publicación 2018.: preprint 2017, publicación 2018.` (el texto de la corrección se duplicó después del punto). [31] (íd. :74) afirma «la URL ya responde 200 con redirección; el PDF no está disponible»: se verificó HTTP 200, pero el destino final es `https://carleton.scholaris.ca/home` (portada del repositorio, no la ficha de la obra), por lo que el enlace no lleva al registro; la identidad (Archibald R. M. Ritter, 2004, RePEc, 20 citas) sí se confirmó en OpenAlex.

Por último, el corpus declara «Revisado como un único documento» (íd. :3) pero incorpora **dos copias** de la bibliografía: la del bloque README (íd. :1751–:1808) y la del bloque `# ARCHIVO: Data/referencias.md` (íd. :2605, entradas :2620–:2714). La prosa señala esta última como canon (`Data/referencias.md`; íd. :1515, :1638, :1750), y es la que coincide con el archivo real; la copia del README conserva los valores previos de [19], [31], [34], [35], [37], [38], [41], [42] y [45]. Un lector del corpus que cite la primera copia obtendrá metadatos desactualizados, de modo que la duplicación debería resolverse en el propio corpus (marcar la primera como obsoleta o eliminarla).

— polarity: negative · confidence: high · related: [[#F-V8-001]]

## §v9 — v9-ethics


# V9 — Ethics & declarations (findings)

La calificación se hace contra el nivel `diploma` de `level-criteria.md` (V9.ai_use_declaration, V9.data_ethics, V9.coi_statement, V9.dual_use, V9.data_availability_statement, V9.code_availability_statement). El corpus auditado reúne 10 archivos; las secciones con peso declarativo son `INFORME_TECNICO.md` §69 (l. 1505–1509), §70 (l. 1513–1521), §71.5 (l. 1565–1569) y §71.8 (l. 1640–1644), además del README «Marco legal y límites» (l. 1817–1823) y los preámbulos de IA de `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `AUTOMATIZACION.md` y `ESTRUCTURA_ESPACIO.md` (l. 2225, 2321, 2361, 2504).

### F-V9-001 — Declaraciones formales presentes y por encima del mínimo de diploma (IA, consentimiento, COI, licencias, autoría)

El corpus concentró las declaraciones éticas en §71.8 «Declaraciones / Declarations» (l. 1640–1644) y las reitera en el README (l. 1819–1821) y en el preámbulo de cuatro documentos de análisis (l. 2225, 2321, 2361, 2504). La declaración de IA de §69 (l. 1505–1509) nombra herramientas y fases y describe un protocolo de supervisión: «Las herramientas de IA (OpenCode/Claude Code con las skills `review`, `deep-research` y `technical-writing`) se usaron en investigación, redacción, código y traducción. Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas; la huella queda en `reviews/`, `manifiesto_ejecucion.jsonl` y `VERSIONES.json`»; más adelante da un caso concreto de corrección (R² 0,277 → 0,3191) y sitúa el registro en `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` y sus 15 artefactos. Para diploma la declaración es «recomendable si se usaron herramientas de IA»; aquí aparece con nombres, fases y trazabilidad, es decir, cubre lo que el nivel master exige. El storytelling no tiene declaración propia, pero `ALCANCE_Y_RETENCION.md` (l. 2321) remite explícitamente a §69: «El uso de herramientas de IA en la redacción y el análisis se declara en §69 del `INFORME_TECNICO.md`.»

En datos humanos, §71.8 (l. 1642) afirma: «que registra consentimiento informado explícito y anonimización del grupo nominal; no se reclutaron sujetos nuevos para este informe: la encuesta de 33 respuestas y las entrevistas se tratan como documentación de contexto, no como datos experimentales; no se requirió un procedimiento de anonimización ejecutado». El README (l. 1819) coincide: «no se reclutaron sujetos nuevos para este proyecto y las respuestas se publican agregadas y anónimas». No se nombra IRB/comité de ética, pero el nivel diploma solo pide que se mencione el consentimiento cuando hay sujetos. El COI, no exigido a nivel diploma, se declara de forma expresa en dos lugares: «Se declara ausencia de conflicto de intereses» (l. 1642) y «No se declara conflicto de intereses» (l. 1819). El doble uso se evalúa y acota en l. 1642: «El tema no se considera de doble uso sensible, con la salvedad de que los anuncios contienen datos de contacto que se excluyen de la publicación, en línea con los criterios de ética y legalidad del scraping de Krotov, Johnson y Silva [21] y Brown y otros [22]» — el matiz se retoma en F-V9-002.

Disponibilidad, licencias y atribución: §71.5 (l. 1567) imprime el repositorio público `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba` y «Licencia declarada: código MIT y datos derivados CC BY 4.0 (archivo `LICENSE`)»; el README (l. 1819) añade «las fuentes de terceros se rigen por sus propias condiciones» y §70 (l. 1515) separa lo verificado de lo no verificado: «Doce fichas de `Data/referencias.md` ... figuran con estado `(metadata incomplete)` y no se presentan como referencias verificadas; el resto de las fichas se verificó en vivo con OpenAlex/Crossref». La atribución se materializa en 58 fichas con DOI/URL (l. 1795–1808, l. 2605–2721) y en la tabla de procedencia por fuente (l. 1716–1718). La autoría queda firmada dos veces: «**Autor / Author:** Carlos Antonio Acea Jimenez» (l. 13) y «**Firma / Signature:** Carlos Antonio Acea Jimenez.» (l. 1649). Nivel diploma: conforme y más completo de lo exigido en declaración de IA, licencia y firma.

— polarity: positive · confidence: high · related: [[#F-V9-002]]

### F-V9-002 — Exclusión de contactos declarada solo en la publicación: copia compacta versionada con teléfonos e historial de Git sin purgar ni declarar

La declaración de privacidad es consistente en el nivel discursivo: el README (l. 1821) dice «no publica datos personales de anunciantes —los teléfonos se almacenan en la base de trabajo pero se excluyen de la publicación—» y §71.8 (l. 1642) habla de «datos de contacto que se excluyen de la publicación». Al contrastarla con la infraestructura descrita aparece una zona gris que las declaraciones no cubren.

(a) `ARQUITECTURA_DATOS.md` §0 (l. 2231–2238) describe la copia compacta así: «`exportar_parquet_compacto.py` copia **todas** las tablas y columnas de `revolico.sqlite` a Parquet particionado por `year=/month=` y comprimido con Zstandard, en `Data/analisis_rentabilidad/data/compacto/`», con la medición «**849 MB → 27,5 MB** (10.384 anuncios, 979 autos, 23.703 imágenes, **14.646** ... revisiones, 12.546 teléfonos y 716 precios), con las mismas filas, columnas y valores; `MANIFEST.json` guarda recuentos y SHA-256 por archivo», y recién después matiza «los campos de contacto se excluyen antes de cualquier publicación». Es decir, los 12.546 teléfonos figuran en el inventario de la copia compacta y la exclusión se describe como un filtro de publicación, no como una limpieza de esa copia. `AUTOMATIZACION.md` (l. 2425) confirma que esa copia es versionada: «la copia versionada es `data/compacto/` y su refresco es manual». La afirmación «contacto excluido de la copia compacta versionada» que se atribuye al proyecto no aparece literalmente en el corpus; lo que aparece es «excluido antes de cualquier publicación» / «excluidos de la publicación».

(b) El historial de Git no se purgó y tampoco se declara como riesgo de privacidad. `AUTOMATIZACION.md` (l. 1367) registra: «Como el historial de `main` referencia aún el objeto LFS de 804 MB, los chunks se publican en la rama huérfana `chunked-db`, sin ese objeto en su historia; `main` queda intacto hasta decidir su sustitución». En l. 2469 se documenta que «Un `git add -A` los metió una vez como blobs crudos (896 MiB) y la subida se truncó a mitad», y en l. 2431 que las 13 carpetas con 92 archivos versionados «Se borraron ... con autorización explícita del usuario el 03/12/2026. ... no se rehace la base porque el cambio no afecta su estructura». Borrar del árbol de trabajo no equivale a purgar objetos: `ESTRUCTURA_ESPACIO.md` (l. 2512) advierte «en GitHub puede haber además versiones antiguas que ya no están aquí» y cuantifica «El historial normal de `.git` (1,0 GB). Guarda versiones viejas de archivos de texto y documentos» (l. 2539). Busqué en todo el corpus `purgar`, `filter-repo`, `BFG`, `reescribir historial` y `rewrite history`: no hay declaración ni registro de purga; las únicas apariciones de «reescribir» son «reescribir transforms» en contextos de rendimiento (l. 2253, l. 2286). §71.8 y el README «Marco legal y límites» mencionan la exclusión de contactos, pero no aclaran que el historial conserva versiones antiguas; la única mención de exposición es la salvedad de l. 1642 y la frase de l. 1819.

(c) Tensión adicional con las entrevistas nominales: l. 1307 describe «anónimas salvo el grupo de AutosxCuba —que incluye nombres y requiere cuidado—» y l. 2026 afirma que ese grupo «se usa solo como contexto interno y no se publica», mientras que el README (l. 1664) presenta `Data/repos-autos-referencias/referencias_autos.sqlite` (25 tablas, entre ellas «30 + 30 + 8 entrevistas» según l. 1305) como «**Base consolidada**» del repositorio público. Sin acceso al contenido binario del SQLite no puede afirmarse que los nombres estén efectivamente expuestos en la copia publicada, pero la declaración de anonimización de l. 1642 («anonimización del grupo nominal») no refleja la advertencia interna de l. 1307 ni explica cómo se concilia con la publicación de esa base. Esto matiza el hallazgo positivo F-V9-001: el consentimiento está declarado, la cobertura de la declaración sobre el material nominal y el histórico no lo está.

— polarity: negative · confidence: medium · related: [[#F-V9-001]]

### F-V9-003 — Precios pedidos, TRMI informal y alcance exploratorio: límites declarados de forma explícita y reiterada

Los límites de alcance no quedan implícitos: §71.4 «Amenazas a la validez» (l. 1556) declara «**Externa:** solo La Habana y anuncios en línea; los precios son pedidos, no transaccionados», y el inventario de carencias (l. 913) incluye «precios de transacción reales ... encuestas a compradores habaneros». La misma distinción aparece en la visión del Resumen (l. 27, «los precios pedidos dispersos ... y una tasa informal que cambia cada día») y en el marco metodológico de l. 848 y l. 893. El alcance se acota además en l. 1561: «**Alcance exploratorio (declarado):** este análisis es **exploratorio y descriptivo del mercado observado**. No promete **predecir el precio de anuncios nuevos** ni de autos fuera de la muestra: no hay partición de entrenamiento/prueba, validación cruzada ni evaluación fuera de muestra, y las cifras se calculan sobre los propios anuncios que se describen.»

La tasa informal frente a la oficial está separada y fechada en varios niveles del corpus. §71.4 (l. 1559): «**Conversión monetaria:** la TRMI fija de 930 CUP/USD del 18/11/2026 es una convención fechada; la serie diaria se conserva como referencia histórica». El §23 (l. 940) precisa el alcance del cambio: «la TRMI fija de 930 CUP/USD del 18/11/2026 [44] (`config.py`); la serie diaria es referencia histórica, no insumo del modelo actual». En l. 1335 la elección se declara como política: «La conversión del proyecto sigue usando la **TRMI informal** de elTOQUE (930 CUP/USD, fijada el 18/11/2026 en `config.py`), nunca la oficial; la serie diaria de `trmi_USD.csv` se conserva como referencia histórica». El README (l. 1718) replica «Nunca se usa la tasa oficial para los precios del mercado» y el modelo (l. 2140, l. 2214) remata «No es un modelo: es una convención monetaria explícita» y «No se usa la tasa oficial de cambio». La procedencia de la tasa se atribuye a [44] elTOQUE con la salvedad de disponibilidad (l. 1794: «Sin URL: la serie diaria se conserva en `Anexos/Investigacion Cambios/trmi_USD.csv` ... Citada en el informe: sí (§23)»; README l. 1823: «elTOQUE no responde de forma estable desde este entorno (se usa su última TRMI publicada)»). El contraste fuente-oficial/fuente-informal también queda registrado en l. 866 (elTOQUE, «**No oficial** ... Tasa informal/P2P, separada de la oficial») y en l. 889 (BCC oficial vs elTOQUE informal). Como declaración de límites éticos y metodológicos es completa y coherente entre archivos; no se detecta aquí el uso de TRMI informal como si fuera tasa oficial, ni presentación de precios pedidos como transaccionados.

— polarity: positive · confidence: high · related: [[#F-V9-001]]


## §10 — Observaciones transversales

### F-V10-001 — El mismo fenómeno se reporta con valores distintos según la sección, la escala o la copia consultada

La divergencia numérica no se reparte por dimensiones aisladas: aparece en el contraste de modelos, en el inventario cartográfico, en la hipótesis y en la bibliografía. La caída de R² de 0,319 a 0,102 se presenta como efecto del término `hp` mientras el propio §71.2 registra que «el cambio de especificación y el cambio de muestra se informan juntos» (30 observaciones frente a 593), y las tres cifras —1.506 para los baselines por MAE, 593 para el modelo principal y 30 para el completo— se calculan sobre universos de observación distintos sin métrica común. En paralelo, §41 atribuye 137 gasolineras a Overpass/OSM y §42 cierra el mapa en 131 sin reconciliación entre ambas; H1 se enuncia como «p < 0,001» donde la tabla consigna p = 0,00000 sobre n = 1.248. En la capa bibliográfica ocurre lo mismo con los metadatos: la ficha canónica de [19] da 97 citas y publicación FICC 2018 mientras la copia insertada en el bloque README conserva 96 citas y 2017, y la ficha y el §70 corrigen a [41] como gremial ecuatoriana mientras la tabla de §71.7 sigue atribuyéndole matriculaciones cubanas. El patrón compartido es que la corrección se aplica en la ficha canónica o en una sección, pero las tablas derivadas y las copias conservan el valor anterior.

— polarity: negative · confidence: high · related: [[#F-V2-001]], [[#F-V3-001]], [[#F-V3-002]], [[#F-V3-003]], [[#F-V8-002]], [[#F-V8-003]]

### F-V10-002 — Andamiaje de producto e hipótesis falsable conviven con un alcance declarado como exploratorio e in-sample

La macroestructura rotula cuatro contribuciones de producto —base compacta reproducible, panel interactivo, pipeline desatendido y expediente de auditoría— y enuncia H1 como falsable con rechazo estadístico en los dos resúmenes VSN-C. El mismo corpus declara en §71.4 y §71.1 que no hay partición de entrenamiento/prueba, validación cruzada ni evaluación fuera de muestra, que las cifras se calculan sobre los propios anuncios descritos, que los precios son pedidos y no transaccionados, y que el modelo completo descansa en 30 observaciones de 1.018 candidatas. La novedad se delimita como aplicación local de un marco previo, sin método nuevo. La forma —hipótesis contrastable, contribuciones enumeradas— y el alcance —descriptivo, in-sample, sin promoter de predicción— se enuncian en las mismas secciones sin que una se resuelva en la otra.

— polarity: neutral · confidence: high · related: [[#F-V1-001]], [[#F-V2-001]], [[#F-V4-001]], [[#F-V9-003]]

### F-V10-003 — La cadena de reproducción se documenta con detalle y sus límites se declaran en el propio corpus

`SEED = 20261127` propagado como `PROYECTO_SEED` y alineado con `PYTHONHASHSEED`, `VERSIONES.json` con Python real y 61 dependencias, `commit_resultados: 1e17e7e` distinto del commit de generación, `manifiesto_ejecucion.jsonl` con SHA de entradas y salidas, 82 chunks LFS verificados, `test_smoke_pipeline.py` y `mkdocs build --strict` describen cómo regenerar el estado versionado y las cifras publicadas, que son in-sample. Las salvedades aparecen en las mismas secciones: snapshot semanal de huellas en lugar del Parquet íntegro de 104 semanas, cadencia no automatizada, conservación del snapshot LFS sin regenerarlo, historial de Git sin purgar y la doble lectura de `VERSIONES.json` como estado exacto frente al `requirements.lock.json` separado. Lo que se denomina reproducible en las contribuciones y en la infraestructura es la repetición del estado congelado, no una evaluación independiente del modelo.

— polarity: neutral · confidence: high · related: [[#F-V6-001]], [[#F-V6-002]], [[#F-V6-003]], [[#F-V2-001]], [[#F-V1-001]]

### F-V10-004 — La exclusión de datos de contacto se describe en tres registros que no coinciden entre sí

§71.8 y el README formulan la privacidad como exclusión «de la publicación», con consentimiento informado, anonimización del grupo nominal y ausencia de conflicto de intereses declarada en dos lugares. `ARQUITECTURA_DATOS.md` §0 describe en cambio la copia compacta como copia de todas las tablas y columnas de `revolico.sqlite` e incluye 12.546 teléfonos en su inventario de 849 MB → 27,5 MB, matizando después que los campos de contacto se excluyen «antes de cualquier publicación»; el inventario E3, leído desde la misma infraestructura, registra que la tabla `telefonos` no se exporta a `data/compacto` y que `contact_info`/`seller_name` quedan fuera de `anuncios` y `autos`. A esto se añaden el historial de Git sin purga documentada —objeto LFS de 804 MB aún referenciado desde `main`, blobs crudos de 896 MiB, 13 carpetas borradas del árbol sin reescritura— y la tensión entre la declaración de anonimización del grupo nominal y la advertencia interna de que AutosxCuba incluye nombres. La declaración formal cubre IA, consentimiento, COI y licencias, pero estos tres registros sobre el mismo dato no se alinean.

— polarity: negative · confidence: medium · related: [[#F-V9-001]], [[#F-V9-002]], [[#F-V6-002]], [[#F-V6-003]]

### F-V10-005 — Ampliación bibliográfica, contraste concentrado en marcos generales y rótulos heredados en las tablas

La v4 absorbió las catorce obras que v3 dejó como `likely missing` y pasó de 44 a 58 fichas con 35 citas en prosa, con cobertura por clúster de C3 10/10 y C1 11/14. El §71.6 presenta ese bloque «como marco sin discusión de resultados», V4 registra solapamiento de los ejes de conversión y señales de precio con Hulten, Griliches, Engers, Du, Baylis-Perloff y García Figal, y V5 mantiene fuera de la bibliografía a SPADE (337 citas), Khder (528), Azevedo-Gottlieb (172) y Gorodnichenko (134), contrapartes empíricas de la brecha entre precios pedidos y transaccionados. En la misma tabla de §71.7, la fila de [41] sigue atribuyendo matriculaciones cubanas a la AEADE ecuatoriana y el rótulo «Cuba: divisas informales» agrupa a DVLA, ANFAC y Guerra, en contradicción con las fichas corregidas. La novedad que sobrevive a ese solape se mantiene local: procedencia y normalización aplicadas a datos cubanos.

— polarity: negative · confidence: high · related: [[#F-V4-001]], [[#F-V4-002]], [[#F-V5-001]], [[#F-V5-003]], [[#F-V8-003]]

### F-V10-006 — El rotulado estructural se refuerza en la prosa y la declaración de IA se convierte en frase de remite

VSN-C se declara tres veces —dos resúmenes y glosario— y el diferenciador «aplicación a datos cubanos y trazabilidad, no método nuevo» se repite cuatro veces en tres archivos, con la entrada de novedad como la viñeta más densa de las cuatro. V7 marca `ai-pattern-density: high` en §69–§71.8 y en el storytelling, donde aparecen metadiscurso de guía, tricolon de cola larga y seis cierres que reiteran la conclusión, mientras V9 confirma que la declaración de §69 nombra herramientas, fases y huella de supervisión y cubre esas mismas secciones; esa declaración se reitera además nueve veces como frase de remite. En la capa de presentación, V1 registra que las admoniciones del storytelling no son correlativas —Cuadro 3 antes que Cuadro 1, Cuadro 5 antes que Cuadro 4— y que el anexo enlaza a destinos inexistentes en el corpus único, y V7 registra un espejo ES/EN sistemático pero asimétrico. Estructura y escritura describen aquí la misma capa de ensamblaje.

— polarity: neutral · confidence: medium · related: [[#F-V1-001]], [[#F-V1-002]], [[#F-V7-001]], [[#F-V7-002]], [[#F-V7-003]], [[#F-V9-001]]

## Apéndice A — Plan ejecutado


# Plan de auditoría — nivel licenciatura, pasada 4

Revisión completa del corpus tras las fases A–E del plan de corrección
(commits `2e84fc3`, `1d75744`, `59138a5`, `c2dd98a`, `8b3db12`, `1cf6b86`,
`0fe0df6`, `a2a9bff`, `806dac4`). Misma nómina de 10 archivos que v3 para
comparabilidad; re-ejecución completa E1–E3 y V1–V9 con criterios `diploma`,
subagentes **uno por uno** (instrucción del usuario).

## Qué cambió desde v3 (para que §0 lo registre)

- Fase A: KW `n=1.248` vs `modelo_candidatas=1.018`; Welch ejecutado sobre 1.506+21; `hp=76`/`mileage_km=593`; principal sin `hp` n=593 vs completo n=30; «siete regresores» + intercepto; anomalías p1–p99.
- Fase B: índice global, nota de numeración, 249 placeholders eliminados, fila suelta, ancla `cuadro-2` única, `6.1/6.2/6.3`, glosario, captions, `marcas_cuba.md`, `gaceta65` citado, Resolución 14 declarada.
- Fase C: `VERSIONES` con dependencias/Python real/`commit_resultados`, manifiesto ampliado, `PYTHONHASHSEED`, lockfile, snapshot semanal, `mkdocs --strict` OK.
- Fase D: 44→58 referencias [45]–[58]; citas en prosa 21→35 (35/23/58); `[19]`, `[31]`, `[41]` corregidos.
- Fase E: contacto (`telefonos`, `contact_info`, `seller_name`) excluido de `data/compacto` versionada; 13 carpetas temporales borradas; chunks LFS conservados; análisis declarado exploratorio.
- Salvedades que la auditoría debe verificar: historial de git sin purgar; snapshot Parquet íntegro pendiente; cadencia del snapshot semanal no automatizada; `python3` sin pandas; `~=` vs entorno.

## Criterio

Contar `— polarity:` en el forensic v4 y comparar con v3 (**59 positive / 49 neutral / 63 negative**). No se forcejea ningún hallazgo a `positive`: si la limitación es inherente, se declara.

## Apéndice B — Inventario de claims


# Claim Inventory

Inventario estratificado de afirmaciones falsables del corpus v4. Se excluyen definiciones puras, declaraciones de alcance, preguntas retóricas y narración procedimental (p. ej., las filas del registro de altas, líneas 318–791). Los marcadores `<!-- kpi:... -->` se transcriben tal cual: la cifra es regenerable y debe verificarse en el CSV correspondiente. Los IDs son secuenciales; los tipos pueden combinarse.

## Summary

- **Total:** 85 afirmaciones falsables inventariadas (C001–C085).
- **Load-bearing:** 24 (C001–C024).
- **Supporting:** 48 (C025–C072).
- **Contextual:** 13 (C073–C085).
- **By type** (presencia aproximada; un claim puede portar varios tipos): `result` ≈ 61 · `methodological` ≈ 28 · `contextual` ≈ 25 · `citation-grounded` ≈ 10 · `definitional` ≈ 4 · `novelty` ≈ 3.
- **Hallazgo de verificación de pistas:** de los diez hints preliminares, nueve se verifican en el texto actual. El décimo —«historial de git sin purgar (declarado)»— **no aparece declarado en ninguno de los 10 archivos**: véase C023 (nota).

## Load-bearing claims

### C001 — H1 se rechaza con p < 0,001 en la corrida vigente

- **Section:** `INFORME_TECNICO.md` · Parte I · Resumen (VSN-C); eco en Parte II · Abstract
- **Lines:** 32 (eco: 181)
- **Types:** result, methodological
- **Excerpt:** «Se usa Kruskal-Wallis, en el marco de la revisión hedónica de Hulten [12] y de la heterogeneidad de marca que modelan Du y otros [9]; se rechaza con p < 0,001 en la corrida vigente.»
- **Restated:** H1 («los precios de los tres tiers de marca en el mercado local provienen de la misma distribución») se rechaza; el contraste es no ajustado y antigüedad/kilometraje se examinan por separado en el modelo hedónico.
- **Internal evidence:** §71.3 (1550) da H = 46,782, p = 0,00000, n = 1.248; §3.3 (2194) y §60 (1427) repiten p = 0,00000.
- **External evidence:** Hulten [12] y Du et al. [9] respaldan el marco, no el resultado local.
- **Novelty signals:** ninguno; es un contraste estándar aplicado a datos cubanos.
- **Notes:** «p < 0,001» es menos preciso que el p = 0,00000 tabulado; verificar que «corrida vigente» denota el mismo dataset que C002.

### C002 — Kruskal-Wallis H = 46,782 sobre n = 1.248, con `desconocido` excluido

- **Section:** `INFORME_TECNICO.md` · §71.3 y §3.3
- **Lines:** 1550, 2194
- **Types:** result, methodological
- **Excerpt:** «Se cuantifica con H = <!-- kpi:kw_h -->46,782 sobre **n = 1.248** anuncios (`comparaciones.csv`; tres tiers reales, `desconocido` excluido;»
- **Restated:** estadístico y tamaño del contraste principal; n = 1.248 ≠ `modelo_candidatas` = 1.018 porque KW no exige `car_age` presente ni el mínimo de términos del modelo.
- **Internal evidence:** 1550, 2194, 1427; `outputs/tables/comparaciones.csv`.
- **External evidence:** — (cálculo interno).
- **Novelty signals:** ninguno.
- **Notes:** la exclusión de `desconocido` se justifica porque «no conforman un cuarto tier» (1550); verificar counts del CSV.

### C003 — Intervalo bootstrap de la diferencia de medianas premium−económico: 10.000–29.500 USD

- **Section:** `INFORME_TECNICO.md` · §71.3
- **Lines:** 1550
- **Types:** result, methodological
- **Excerpt:** «y un intervalo bootstrap de la diferencia de medianas premium−económico de <!-- kpi:ci_bajo -->10.000 a <!-- kpi:ci_alto -->29.500 USD (`comparaciones.csv`, 2.000 réplicas).»
- **Restated:** IC bootstrap no ajustado de 2.000 réplicas para la brecha de medianas entre tiers premium y económico.
- **Internal evidence:** 1550; semilla `SEED = 20261127` (1567, 2390), consumida solo por `03c_comparaciones.py`.
- **External evidence:** —.
- **Novelty signals:** ninguno.
- **Notes:** 1550 advierte explícitamente que no es el coeficiente log-lineal ajustado; no confundir con C009.

### C004 — Welch sí se ejecuta (t = 0,81, p = 0,42713) sobre todos los locales con precio y no se narra como resultado principal

- **Section:** `Data/analisis_rentabilidad/MODELOS_Y_FUNCIONES.md` · §3.4; `INFORME_TECNICO.md` · §71.3 EN
- **Lines:** 2198–2202 (eco: 1552); KPIs en 1934–1935
- **Types:** result, methodological
- **Excerpt:** «Corrida vigente: **t = 0,81 · p = 0,42713**. El contraste **no se narra como resultado principal** ni alimenta `modelo_p_min` ni KPI»
- **Restated:** `stats.ttest_ind(..., equal_var=False)` compara 21 nuevos locales vs 1.506 usados locales con precio > 0 (`dl`, no el subconjunto hedónico); se anexa a `tests.csv`.
- **Internal evidence:** 2200–2202, 1552 («Welch is run on all local listings with price (1,506 used + 21 new)»), Cuadro 1 (1934–1935).
- **External evidence:** —.
- **Novelty signals:** ninguno; el silencio narrativo es una decisión declarada de honestidad.
- **Notes:** verificar `tests.csv`; comprobar que ninguna sección del storytelling presente este contraste como hallazgo.

### C005 — Modelo principal sin `hp`: R² = 0,102 sobre n = 593, p del F = 0,000

- **Section:** `INFORME_TECNICO.md` · §71.1; `MODELOS_Y_FUNCIONES.md` · §3.1
- **Lines:** 1538, 1544, 2184
- **Types:** result, methodological
- **Excerpt:** «El **modelo principal propio** (OLS de log-precio con antigüedad, kilómetros, condición y tier) alcanza R² <!-- kpi:modelo_r2_principal -->0,102 sobre <!-- kpi:modelo_n_principal -->593 observaciones.»
- **Restated:** especificación principal (sin potencia) con mejor cobertura muestral; p del F = 0,000 (2184).
- **Internal evidence:** 1538, 2184, `outputs/tables/modelo_muestra.csv`.
- **External evidence:** Griliches [45] como fundamento hedónico (§71.7).
- **Novelty signals:** ninguno.
- **Notes:** su coeficiente de antigüedad es positivo y significativo, pero 2184 lo atribuye a selección de anuncios con kilometraje declarado (C009).

### C006 — Modelo completo con `hp`: n = 30 de 1.018 candidatas, R² = 0,319, p del F = 0,228

- **Section:** `INFORME_TECNICO.md` · §59; `MODELOS_Y_FUNCIONES.md` · §3.1; §71.2
- **Lines:** 1419, 2182–2184, 1544
- **Types:** result, methodological
- **Excerpt:** «El modelo completo (con `hp`), frente al modelo principal sin ese término, dispone de **<!-- kpi:modelo_n_completo -->30 observaciones completas** de <!-- kpi:modelo_candidatas -->1.018 candidatas (R² = <!-- kpi:modelo_r2_completo -->0,319; p del F = <!-- kpi:modelo_pf_completo -->0,228)»
- **Restated:** especificación con potencia: 30 casos completos, R² mayor pero F no significativo.
- **Internal evidence:** 1419, 2182–2184, 1544 (ablación: retirar `hp` cambia muestra y R² a la vez).
- **External evidence:** —.
- **Novelty signals:** ninguno; la ablación se informa como hallazgo de pérdida de muestra.
- **Notes:** 1550 precisa que el valor 28 correspondía a una corrida anterior y que 30 alcanza el umbral de filas.

### C007 — Ninguno de los siete regresores del modelo completo alcanza p < 0,05

- **Section:** `MODELOS_Y_FUNCIONES.md` · §3.1; `INFORME_TECNICO.md` · §71.4, Cuadro 5
- **Lines:** 2182, 1560, 2004, 1995–2002
- **Types:** result, methodological
- **Excerpt:** «**ninguno de sus siete regresores alcanza p < 0,05** (el p-valor más bajo es <!-- kpi:modelo_p_min -->0,0731; antigüedad tiene p = <!-- kpi:p_car_age -->0,073; `modelo_p_min` excluye el intercepto, cuyo p = 0,000 se señala aparte).»
- **Restated:** siete coeficientes no significativos; el intercepto sí (p = 0,000) y se trata aparte del umbral.
- **Internal evidence:** 2182, 1560, 2004, Cuadro 5 (1995–2002: económico p 0,141, medio 0,198, premium 0,396, antigüedad 0,073, log(km) 0,335, potencia 0,717, condición 0,730).
- **External evidence:** —.
- **Novelty signals:** ninguno.
- **Notes:** verificar que «siete» excluya correctamente el intercepto y que Cuadro 5 corresponda al modelo completo (2184 lo confirma).

### C008 — `hp` presente en 76 filas y `mileage_km` en 593 de 1.018 candidatas

- **Section:** `MODELOS_Y_FUNCIONES.md` · §3.1
- **Lines:** 2182, 2173
- **Types:** result, methodological
- **Excerpt:** «La muestra se reduce a <!-- kpi:modelo_n_completo -->30 porque `hp` solo está presente en **76 filas** y `mileage_km` en **593** (no nulos; 573 > 0, 20 == 0) de las <!-- kpi:modelo_candidatas -->1.018 candidatas;»
- **Restated:** causa de la pérdida de muestra: cobertura desigual de potencia y kilometraje; regla de inclusión `notna > 30` y mínimo 30 filas finales.
- **Internal evidence:** 2173, 2182, 1557 (km y potencia faltan en la mayoría), 949 (sin claves estructuradas).
- **External evidence:** —.
- **Novelty signals:** la pérdida se reporta como hallazgo (C016).
- **Notes:** verificar los 573 > 0 y 20 == 0 en `modelo_muestra.csv`.

### C009 — El modelo no permite afirmar tasa de depreciación anual ni prima premium

- **Section:** `MODELOS_Y_FUNCIONES.md` · §3.1; storytelling §3–§4; `INFORME_TECNICO.md` · §59, §71.4
- **Lines:** 2182, 1919, 1985, 1419, 1560
- **Types:** result, methodological
- **Excerpt:** «El modelo está correctamente especificado para la forma de los datos, pero **no permite afirmar una tasa de depreciación anual ni una prima premium** con esta muestra transversal.»
- **Restated:** conclusión negativa load-bearing: no hay pendiente anual significativa tras corregir kilometraje ni prima premium cuantificable; la pendiente positiva del modelo principal es artefacto de selección.
- **Internal evidence:** 2182, 2184, 1919 («el modelo actual no encuentra una pendiente anual estadísticamente significativa»), 1985, 1427.
- **External evidence:** Du et al. [9] y Miranda et al. [11] documentan patrones que aquí no se reproducen (1419); Requena-Silvente [56] sobre atributos no observados.
- **Novelty signals:** honestidad frente a la literatura; no reclama prioridad.
- **Notes:** tensión a vigilar con C011 (−5,43 % anual) y con `modelo_depreciacion.csv`/Cuadro 5, que siguen alimentados por el modelo completo (2184).

### C010 — Alcance exploratorio: sin partición de entrenamiento/prueba ni validación cruzada

- **Section:** `INFORME_TECNICO.md` · §71.4; `MODELOS_Y_FUNCIONES.md` · alcance declarado; `ALCANCE_Y_RETENCION.md`
- **Lines:** 1561, 2126–2130, 2305
- **Types:** methodological
- **Excerpt:** «no hay partición de entrenamiento/prueba, validación cruzada ni evaluación fuera de muestra, y las cifras se calculan sobre los propios anuncios que se describen.»
- **Restated:** las estimaciones son descriptivas del panel observado; los benchmarks y las oportunidades infravaloradas son comparaciones internas, no pronósticos.
- **Internal evidence:** 1561, 2126–2130, 2223–2243 («No se presenta una curva de depreciación temporal»).
- **External evidence:** —.
- **Novelty signals:** ninguno; declaración de límites.
- **Notes:** la declaración de alcance en sí no es falsable; lo son los enunciados sobre la ausencia de partición/CV y sobre el origen de las cifras.

### C011 — Primera corrida: depreciación −5,43 % anual (p < 0,001) y primas +21 %/−22 %, ya no sostenidas

- **Section:** `INFORME_TECNICO.md` · §34 «Línea base real de la primera ejecución»; §44, §45
- **Lines:** 1094, 1098–1100, 1244, 1252
- **Types:** result
- **Excerpt:** «El modelo `log(precio) ~ car_age + condition_score + C(brand_tier)` da una depreciación media de **−5,43 % anual** (p<0,001), con primas de +21 % para premium y −22 % para tier medio frente al desconocido.»
- **Restated:** resultado histórico de la primera ejecución (972 filas, 499 limpias), explícitamente marcado como no vigente en §44 y §59.
- **Internal evidence:** 1244 («cifra que la corrida vigente ya no sostiene»; «las primas y descuentos citados pertenecen a la primera corrida y la vigente no los sostiene»), 1252, 1098 (versiones de la primera ejecución).
- **External evidence:** —.
- **Novelty signals:** ninguno.
- **Notes:** riesgo de lectura: narrativa y `modelo_depreciacion.csv` pueden inducir a citar la cifra como actual; C009 es la corrección vigente.

### C012 — Base: 1.289 autos únicos de Revolico sobre 10.694 anuncios, 2.218 anuncios limpios

- **Section:** `README.md` · cabecera, «Qué incluye», «Fuentes de datos»; storytelling §2; `INFORME_TECNICO.md` §59
- **Lines:** 1657, 1664, 1687, 1714, 1417, 1830, 1917
- **Types:** result
- **Excerpt:** «Análisis reproducible del mercado automotor cubano: **<!-- kpi:autos_revolico -->1.289 autos únicos** de Revolico, **<!-- kpi:anuncios_marketplaces -->2.232 anuncios** de 8 marketplaces y **256 vehículos** de 11 concesionarios»
- **Restated:** inventario de la base de trabajo: 10.694 anuncios en `revolico.sqlite`, 1.289 autos canónicos, 2.232 anuncios de marketplaces, 256 vehículos de 11 concesionarios; 2.218 anuncios limpios (1.527 locales + 691 importación).
- **Internal evidence:** 1664 («10.694 anuncios, 1.289 autos»), 1687, 1712–1714, 1417, 1931–1935.
- **External evidence:** —.
- **Novelty signals:** base compacta reproducible como contribución (C017).
- **Notes:** tres recuentos conviven (crudos, limpios, por canal); verificar que no se mezclen en una sola cifra.

### C013 — Mediana local 21.400 USD, media 28.149,96 USD, antigüedad 8,1 años, kilometraje mediano 30.000 km

- **Section:** storytelling · §2 «¿Qué devuelve la inversión?» y Cuadro 1; `README.md` quickstart
- **Lines:** 1917, 1931–1941, 1417, 1687
- **Types:** result
- **Excerpt:** «El precio mediano del usado local es de **<!-- kpi:precio_mediano_usd -->21.400 USD**, con una media de **<!-- kpi:precio_medio_usd -->28.149,96 USD**; la antigüedad promedio es de **<!-- kpi:antiguedad_media -->8,1 años** y el kilometraje mediano, de **<!-- kpi:km_medianos -->30.000 km**.»
- **Restated:** KPIs vigentes del canal local usado; Cuadro 1 añade año mediano 2020.
- **Internal evidence:** 1919, 1937–1941, 1417, Cuadro 2 (1953).
- **External evidence:** —.
- **Novelty signals:** ninguno.
- **Notes:** mediana vs media difieren en ~6.750 USD (cola derecha, explicada en 2154).

### C014 — 50 marcas, 117 grupos comparables, 30 oportunidades infravaloradas, 94 anomalías

- **Section:** storytelling · §2, §3; `INFORME_TECNICO.md` §59
- **Lines:** 1919, 1936, 1940, 1417, 2208
- **Types:** result
- **Excerpt:** «Con **<!-- kpi:marcas_distintas -->50 marcas** y **<!-- kpi:grupos_benchmark -->117 grupos** de marca, modelo y año comparables, detectamos **<!-- kpi:infravalorados -->30 oportunidades infravaloradas** y **<!-- kpi:anomalias -->94 anomalías** entre precio y kilometraje.»
- **Restated:** cobertura de marcas, granularidad de benchmarks y conteos de oportunidades/anomalías de la corrida vigente.
- **Internal evidence:** 1417, 1936, 1940, 2208; reglas en 2206–2207 y 2159.
- **External evidence:** —.
- **Novelty signals:** ninguno.
- **Notes:** el pooling por grupo exige n ≥ 2 (2155, 2159); verificar que 117 grupos no incluyan grupos de un solo anuncio.

### C015 — TRMI informal de elTOQUE: 930 CUP/USD del 18/11/2026; nunca tasa oficial

- **Section:** `README.md` · «Fuentes de datos»; `INFORME_TECNICO.md` §23, §52, §71.4; `MODELOS_Y_FUNCIONES.md` §1
- **Lines:** 1718, 940, 942, 1335, 1559, 2017, 2140, 44
- **Types:** contextual, methodological
- **Excerpt:** «La conversión usa la **TRMI informal de elTOQUE (18/11/2026): 930 CUP/USD, 1.000 CUP/EUR y 845,35 CUP/MLC**. Nunca se usa la tasa oficial para los precios del mercado.»
- **Restated:** convención monetaria fechada para normalizar USD/CUP/EUR/MLC; la serie diaria es referencia histórica, la API oficial del BCC se identificó pero no se usa para precios.
- **Internal evidence:** 940, 1335, 1559, 2140, 2214.
- **External evidence:** elTOQUE [44], García Figal et al. [53] (mercado informal cubano).
- **Novelty signals:** «conversión con TRMI fechada y auditoría de procedencia» se declara diferenciador en §71.6 (1573).
- **Notes:** las cifras 680 (09/07/2026) → 920 (16–17/11) → 930 (18/11) conviven; ver C037.

### C016 — Novedad declarada: procedencia y normalización sobre datos cubanos, no método nuevo

- **Section:** `INFORME_TECNICO.md` · Resumen; §70; §71.7; `README.md` · documentación
- **Lines:** 29, 1519–1521, 1638, 1809
- **Types:** novelty, methodological
- **Excerpt:** «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría, siguiendo a Priestley y otros [23] en calidad de datos y a Hohensinner y otros [24] en trazabilidad; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta.»
- **Restated:** contribución de procedencia/normalización aplicada a anuncios cubanos en lenguaje libre; se invoca marco previo, no algoritmo nuevo.
- **Internal evidence:** 1573 (Gegić [14] usa catálogos estructurados; aquí se extrae de texto libre), 1638, 1809.
- **External evidence:** Priestley [23], Hohensinner [24], Wenger [25], Muça [26], Pan [57], Song-Shmatikov [58].
- **Novelty signals:** explícitos y acotados; «no un método nuevo».
- **Notes:** verificar que ninguna sección eleve el diferenciador a prioridad metodológica.

### C017 — Expediente de auditoría con 15 artefactos

- **Section:** `INFORME_TECNICO.md` · Resumen / Abstract; §69
- **Lines:** 30, 1507–1509
- **Types:** result, novelty
- **Excerpt:** «**Contribuciones:** base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 15 artefactos.»
- **Restated:** entrega declarada de informe narrativo, forense y artefactos de fase (15).
- **Internal evidence:** 1507–1509 (tercera pasada en `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}`), 39.
- **External evidence:** —.
- **Novelty signals:** contribución declarada.
- **Notes:** verificar el recuento de 15 artefactos en `reviews/`.

### C018 — Baselines operacionalizados: MAE 18.132,04 USD (mediana global) y 16.496,22 USD (mediana por marca), n = 1.506

- **Section:** `INFORME_TECNICO.md` · §71.1
- **Lines:** 1533–1540
- **Types:** result, methodological
- **Excerpt:** «| Mediana global ( ingenua ) | Predice la mediana de los usados locales | MAE <!-- kpi:mae_mediana_global -->18.132,04 USD sobre <!-- kpi:n_mediana_global -->1.506 anuncios |»
- **Restated:** dos líneas base predictivas simples con MAE sobre 1.506 usados locales; Egyptian-Used-Cars se compara solo cualitativamente.
- **Internal evidence:** 1534 (mediana por marca), 1535 (sin MAE propio), 1537 (`scripts/03b_baselines.py`, `outputs/tables/baselines.csv`).
- **External evidence:** —.
- **Novelty signals:** ninguno; 1552 admite que falta un baseline SOTA operacionalizado.
- **Notes:** son líneas base predictivas aunque el análisis se declare exploratorio (C010); aclarar marco.

### C019 — `VERSIONES.json`: dependencias instaladas y `commit_resultados: 1e17e7e`

- **Section:** `Data/AUTOMATIZACION.md` · §5 «Auditoría a dos años»
- **Lines:** 2422–2426
- **Types:** methodological, result
- **Excerpt:** «`Data/analisis_rentabilidad/VERSIONES.json`: Python real del entorno, **dependencias instaladas** (`pip freeze`, 61 paquetes), hash de `config.py`, `commit` de generación y **`commit_resultados: 1e17e7e`** con nota explícita de que el commit de generación no es el que produjo las cifras.»
- **Restated:** trazabilidad de entorno y separación explícita entre commit de generación y commit que produjo los resultados.
- **Internal evidence:** 2423 (`manifiesto_ejecucion.jsonl`), 2426 (`requirements.lock.json`), 1567.
- **External evidence:** —.
- **Novelty signals:** infraestructura de auditoría, no método.
- **Notes:** aparente contradicción: 2422 dice «el estado exacto está en `VERSIONES.json`, no en un lockfile separado» y 2426 declara `requirements.lock.json`; verificar existencia real.

### C020 — `PYTHONHASHSEED` fijado igual que `PROYECTO_SEED` (`SEED = 20261127`)

- **Section:** `Data/AUTOMATIZACION.md` · §5; `INFORME_TECNICO.md` · §71.5
- **Lines:** 2427, 1567, 2390
- **Types:** methodological
- **Excerpt:** «`PYTHONHASHSEED`: `run_all.py` lo fija al mismo valor que `PROYECTO_SEED` para todos los subprocess. La semilla se documenta en §71.5.»
- **Restated:** determinismo de la semilla para subprocess; solo el bootstrap de `03c_comparaciones.py` la consume.
- **Internal evidence:** 1567 (propagación por `PROYECTO_SEED`), 2390, C003.
- **External evidence:** —.
- **Novelty signals:** ninguno.
- **Notes:** el EN de 1569 dice «propagated to every stage», matizado por «solo el bootstrap la consume»; verificar redacción.

### C021 — Snapshot semanal de huellas implementado; snapshot Parquet íntegro aún pendiente

- **Section:** `Data/AUTOMATIZACION.md` · §5
- **Lines:** 2425, 2431
- **Types:** result, methodological
- **Excerpt:** «**Snapshot semanal implementado (huellas):** `Auxiliares/herramientas/snapshot_semanal.py` escribe `Data/snapshots/YYYY-Www/SNAPSHOT.json` con SHA-256 de la copia compacta, KPIs, tests, watermarks y referencias, más `Data/snapshots/LATEST.json`.»
- **Restated:** inmutabilidad semanal de huellas; queda pendiente el snapshot Parquet completo (104 semanas) por costo de espacio y la cadencia automática no se activó sin pedido del usuario.
- **Internal evidence:** 2425, 2431 (`LATEST.json` semanal pendiente, `ultimo.json` es puntero distinto), 2436 (regla de oro).
- **External evidence:** —.
- **Novelty signals:** arquitectura de auditoría a dos años.
- **Notes:** verificar si `LATEST.json` existe realmente; el texto lo da como pendiente en 2431 pero implementado en 2425.

### C022 — `mkdocs build --strict` termina sin errores ni enlaces rotos

- **Section:** `INFORME_TECNICO.md` · §61
- **Lines:** 1437, 1439
- **Types:** result
- **Excerpt:** «`mkdocs build --strict` termina sin errores ni enlaces rotos.»
- **Restated:** verificación de construcción estricta del sitio de documentación.
- **Internal evidence:** 1435 (navegación Diátaxis), 1437, 2414 (criterio de publicación en AUTOMATIZACIÓN).
- **External evidence:** —.
- **Novelty signals:** ninguno.
- **Notes:** affirmación ejecutable; requiere recompilación en auditoría.

### C023 — Campos de contacto excluidos de la copia compacta versionada y de la publicación

- **Section:** `ARQUITECTURA_DATOS.md` · §0; `INFORME_TECNICO.md` · §71.8; `README.md` · «Marco legal y límites»
- **Lines:** 2231–2240, 1642, 1821
- **Types:** methodological, contextual
- **Excerpt:** «compacta para análisis interno; los campos de contacto se excluyen antes de cualquier publicación.»
- **Restated:** teléfonos se almacenan en la base de trabajo pero no se publican; la copia Parquet versionada excluye contacto.
- **Internal evidence:** 1821, 1642, 2238; 2235 registra 12.546 teléfonos en la fuente SQLite.
- **External evidence:** Krotov et al. [21], Brown et al. [22] (ética y legalidad del scraping).
- **Novelty signals:** ninguno.
- **Notes:** **pista no verificada**: el corpus no declara en ningún punto que el historial de git haya sido o no purgado (búsqueda de `purg|filter-repo|BFG|rewrite` solo devuelve «historial de precios/normal/historial de .git»). Hay tensión aparente entre 2235 (12.546 teléfonos en la fuente) y 2238 (excluidos de la copia); requiere inspección de `data/compacto/`.

### C024 — 13 carpetas temporales borradas; 82 chunks LFS conservados y verificados; base íntegra con 10.694 anuncios

- **Section:** `Data/AUTOMATIZACION.md` · §5 decisiones del 03/12/2026; `INFORME_TECNICO.md` §54
- **Lines:** 2429–2431, 1363–1369
- **Types:** result
- **Excerpt:** «**Se borraron las 13 carpetas con autorización explícita del usuario el 03/12/2026.** La base `Data/Revolico/revolico.sqlite` permanece íntegra (10.694 anuncios) y los 82 chunks LFS verifican `OK`»
- **Restated:** limpieza de restos temporales (`revolico_parts_*`, 92 archivos versionados) sin regenerar la base ni los ~900 MB de chunks; snapshot inmutable del 20/11/2026.
- **Internal evidence:** 2431 (corrección del conteo previo 0 por patrón de ruta), 2429, 1363 (849.465.344 bytes, 82 chunks de 10 MB), 1727.
- **External evidence:** —.
- **Novelty signals:** ninguno; decisión de conservación.
- **Notes:** verificar `db_chunks.py verify → OK (82 chunks)` y que `revolico_parts_*` ya no estén en el árbol.

## Supporting claims

### C025 — 409 resultados, 400 únicos; 35 sitios inventariados; 40 sitios/URLs verificados

- **Section:** `INFORME_TECNICO.md` · §5
- **Lines:** 89–91
- **Types:** result
- **Excerpt:** «Se consolidaron **409 resultados, 400 únicos**. Se inventariaron **35 sitios** de compraventa en `Data/mercados-compraventa-cuba.md`»
- **Restated:** rendimiento y cobertura de la fase de descubrimiento; corrección de clasificaciones de sitios sin sección real.
- **Internal evidence:** 89–91.
- **Notes:** cifras de la primera fase, no del corpus vigente.

### C026 — Nueve marketplaces con inventario real y una docena con categorías vacías o solo piezas

- **Section:** `INFORME_TECNICO.md` · §12 (y eco §12 EN)
- **Lines:** 162, 304
- **Types:** result
- **Excerpt:** «El mercado habanero tiene nueve marketplaces con inventario real y una docena con categorías vacías o solo piezas.»
- **Restated:** conclusión de la fase de verificación de fuentes.
- **Internal evidence:** 91, 162, 233.
- **Notes:** coherente con «8 marketplaces» del pipeline vigente (1712); verificar si el noveno quedó fuera por bloqueo.

### C027 — 61 repositorios clonados, 92 proyectos CAPTCHA clasificados, 9 seleccionados

- **Section:** `INFORME_TECNICO.md` · §6
- **Lines:** 97–99
- **Types:** result
- **Excerpt:** «Se clonaron **61 repositorios** en `Auxiliares/Repositorios` con `--depth 1` (2,2 GB, 61 entradas `OK`).»
- **Restated:** infraestructura de herramientas; `Auxiliares/.venv` con versiones declaradas (patchright 1.64.4, etc.).
- **Internal evidence:** 97–101.
- **Notes:** √ en 99 incluye `ddgs 9.16.1`, `tenacity 9.2.1`, FlareSolverr 3.5.2.

### C028 — Búsquedas del corpus documental: 112/1.086/11, 24/226/2 y 23/230/10

- **Section:** `INFORME_TECNICO.md` · §7
- **Lines:** 107–113
- **Types:** result
- **Excerpt:** «| `mercado automovilistico trabajos investigativos` | 112 | 1.086 | 11 | página 19 |»
- **Restated:** tres búsquedas con regla de parada tras 10 páginas sin enlaces útiles; descargas 93 OK/17 fallos, 23/10, 78/36.
- **Internal evidence:** 109–113.
- **Notes:** verificar que «útil = primera aparición de un trabajo investigativo automotriz» (105).

### C029 — Fase 6: 11 bases preparadas y 256 filas obtenidas

- **Section:** `INFORME_TECNICO.md` · §9
- **Lines:** 121–137
- **Types:** result
- **Excerpt:** «Se prepararon 11 bases y se obtuvieron **256 filas**:»
- **Restated:** desglose por concesionario (AGN Motors 60/45, Chinautos 70/0, Finauto 45/34, etc.); excluidos carrosw (403), LlamaCuba (timeout), SASA/DIVEP.
- **Internal evidence:** 123–137, 1083 (`716 Revolico + 256 concesionarios`).
- **Notes:** cifra consistente con la primera ejecución del pipeline (C043).

### C030 — Sincronización de Revolico cada 10 minutos y 56 partes de 16 MiB

- **Section:** `INFORME_TECNICO.md` · §14
- **Lines:** 794–801
- **Types:** result
- **Excerpt:** «Cada 10 minutos un timer de systemd ejecuta `Auxiliares/herramientas/actualizar_revolico.py`: corre el scraper incremental, divide la BD en partes de 16 MiB dentro de `Data/Revolico/partes/`, sube solo las partes que cambiaron y actualiza esta fila.»
- **Restated:** estado registrado: 927.465.472 B, 56 partes, SHA-256 parcial `aefd32ba587839d7…`, última ejecución 2026-12-02T20:51:43Z.
- **Internal evidence:** 794–801.
- **Notes:** conviven dos esquemas de partes (16 MiB en `partes/` y 10 MB en `chunks/`; C024).

### C031 — Limpieza sobre 6.332 anuncios: 304 autos y 6.028 exclusiones

- **Section:** `INFORME_TECNICO.md` · §15 «Limpieza ejecutada»
- **Lines:** 811
- **Types:** result
- **Excerpt:** «sobre los 6.332 anuncios actuales, `limpiar_revolico.py` conservó **304 autos** en la tabla `autos` y registró **6.028 exclusiones** en `revision` (5.983 no vehículo 4+ ruedas, 45 sin datos necesarios, 0 páginas sin datos suficientes).»
- **Restated:** decisión de clasificación con auditoría; no se borraron filas originales.
- **Internal evidence:** 811, 821, 825.
- **Notes:** etapa intermedia; el scraper había crecido de 3.682 a 6.332 anuncios (809).

### C032 — Permanencia empírica: anuncio de 2024-12-17 seguía HTTP 200 el 17/11/2026 (~699 días); 99,3 % renovado en ≤7 días

- **Section:** `INFORME_TECNICO.md` · §15 «Permanencia / Retention»
- **Lines:** 813
- **Types:** result, contextual
- **Excerpt:** «Empíricamente, un anuncio con `updated_on_by_user=2024-12-17` seguía en HTTP 200 el 17/11/2026 (~699 días), por lo que no puede asumirse una expiración de 30 días.»
- **Restated:** las Condiciones de Uso de Revolico (23/09/2026) no fijan caducidad; mediana de 1 día en los 189 autos.
- **Internal evidence:** 813.
- **Notes:** evidencia de un solo caso para la afirmación de ~699 días; el 99,3 % es agregado.

### C033 — `updatedOnToOrder` es marcador de ranking y no de edición

- **Section:** `INFORME_TECNICO.md` · §16
- **Lines:** 823, 827
- **Types:** result, methodological
- **Excerpt:** «El campo `updatedOnToOrder` del listado resultó ser un marcador de ranking y no de edición, así que el salto de descarga queda desactivado por defecto (`--skip-unchanged`)»
- **Restated:** hallazgo de datos que justifica conservar el snapshot de diferencias sin usar `updatedOnToOrder` como filtro.
- **Internal evidence:** 823, 823 (adaptación del patrón `output_writer.py`/`diff_runs.py` de `spinny-scraper`).
- **Notes:** verificar contraste con `updatedOnByUser` (949), que sí se usa como fecha de publicación.

### C034 — Prueba de una página: 119 enlaces, 6.332→6.334 anuncios y 304→317 autos

- **Section:** `INFORME_TECNICO.md` · §16
- **Lines:** 825, 827
- **Types:** result
- **Excerpt:** «Prueba con 1 página: **119 enlaces** descubiertos y procesados, 7 lotes de 25, BD principal de 6.332 a **6.334 anuncios** y de 304 a **317 autos**.»
- **Restated:** validación del pipeline de tres colas con commit cada 25 procesados.
- **Internal evidence:** 817–825, 827.
- **Notes:** otra prueba (§26, 973) da 120 enlaces y autos 323→326; son corridas distintas.

### C035 — Descriptivo inicial: 323 autos, 248 precios USD válidos, mediana 22.000 USD

- **Section:** `INFORME_TECNICO.md` · §22
- **Lines:** 930–934
- **Types:** result
- **Excerpt:** «Resultados sobre 323 autos: 248 precios USD válidos (≥500 USD); 74 precios <500 USD marcados como inválidos y 1 en CUP excluidos. Precio mediano **22.000 USD**, media 24.416,59 USD»
- **Restated:** primer descriptivo (antes de la corrida vigente); cobertura de campos derivados 68,4 % marca, 63,5 % año, 6,2 % km; 5 outliers IQR.
- **Internal evidence:** 932, 934, Marca Hyundai n=55, municipio Playa n=46.
- **Notes:** mediana histórica 22.000 USD ≠ 21.400 USD vigente (C013).

### C036 — `ad_json` y `apollo_full` no traen año, kilometraje, marca, modelo, combustible ni transmisión estructurados

- **Section:** `INFORME_TECNICO.md` · §24
- **Lines:** 949, 953
- **Types:** result
- **Excerpt:** «**No hay claves estructuradas de año, kilometraje, marca, modelo, combustible ni transmisión**: por eso `anio_est`, `marca_est` y `km_est` se derivan con regex del texto visible (cobertura 63,5 %, 68,4 % y 6,2 %).»
- **Restated:** justificación del carácter heurístico de los campos derivados; `autos` no guarda esas columnas y se hace JOIN con `anuncios`.
- **Internal evidence:** 949, 2141, 1557.
- **Notes:** `ad_json` tiene 21 claves; `apollo_full` cinco tipos + `ROOT_QUERY` (949).

### C037 — Serie diaria: TRMI 680 (09/07/2026) → 920 (16–17/11); mediana mensual CUP 12,58 M → 20,7 M

- **Section:** `INFORME_TECNICO.md` · §23
- **Lines:** 940–945
- **Types:** result, contextual
- **Excerpt:** «Ejemplo histórico: la TRMI pasó de 680 CUP/USD (09/07/2026) a 920 (16-17/11/2026), valor ya sustituido por la convención fija de 930 del 18/11/2026 que usa el pipeline; la mediana mensual CUP subió de 12,58 M (julio) a 20,7 M (noviembre).»
- **Restated:** serie `trmi_USD.csv` como referencia histórica, no insumo del modelo actual (C015).
- **Internal evidence:** 940, 942, 1335.
- **Notes:** fuerte crecimiento de la mediana CUP puede reflejar el efecto de la conversión, no solo inflación de precios USD.

### C038 — Reporte de scrapeo: 6.334 anuncios, 323 autos, 6.085 revisiones, 13.932 imágenes, 7.699 teléfonos, BD 520,6 MB

- **Section:** `INFORME_TECNICO.md` · §24
- **Lines:** 951, 953
- **Types:** result
- **Excerpt:** «**Reporte de scrapeo:** `anuncios` 6.334 · `autos` 323 · `revision` 6.085 · `imagenes` 13.932 · `telefonos` 7.699 · BD 520,6 MB.»
- **Restated:** estado de colas (141 URLs, 125 descargas, 123 decisiones) con pendientes de una corrida interrumpida; 0 partes generadas.
- **Internal evidence:** 951.
- **Notes:** estado instantáneo del 18/11; no confundir con 10.694 anuncios vigentes (C012).

### C039 — Telegram: 152 mensajes, 54 anuncios de autos, 45 con año, ninguno con precio explícito

- **Section:** `INFORME_TECNICO.md` · §28
- **Lines:** 988–994
- **Types:** result
- **Excerpt:** «Corrida final (50 páginas): **152 mensajes**, **54 anuncios de autos** del canal `goldenbullbusinessfamilycars`, 45 con año detectable y **ninguno con precio explícito**»
- **Restated:** fuente útil para señal de oferta/modelo/año, no de precio; once canales adicionales descartados.
- **Internal evidence:** 988, 990, 992, 994.
- **Notes:** kilómetros se expresan como `25500K`, `40K` (990).

### C040 — 119 canales de referencia descubiertos, 4 con contexto automotriz

- **Section:** `INFORME_TECNICO.md` · §29
- **Lines:** 998–1011
- **Types:** result
- **Excerpt:** «Objetivo de 100 canales de referencia superado (119). El descubrimiento usa 26 búsquedas en tgden.com y valida cada usuario con `t.me/s/`, filtrando por contexto cubano.»
- **Restated:** base `telegram.sqlite` con tablas `canales`, `anuncios`, `estado`; 54 anuncios marcados `es_auto`.
- **Internal evidence:** 1004–1009.
- **Notes:** en este checkout `telegram.sqlite` es puntero LFS de 131 bytes, no reconstruido (998).

### C041 — Git LFS 3.8.1 instalado; `.gitattributes` marca `*.sqlite`, `-wal` y `-shm`

- **Section:** `INFORME_TECNICO.md` · §30
- **Lines:** 1015–1021
- **Types:** result
- **Excerpt:** «Se instaló **Git LFS 3.8.1** y se activó en el repositorio. `.gitattributes` marca `*.sqlite`, `*.sqlite-wal` y `*.sqlite-shm` con `filter=lfs diff=lfs merge=lfs -text`»
- **Restated:** bases gestionadas con LFS (`revolico.sqlite` ~803 MB, `pipeline.sqlite` ~117 MB); esquema de partes conservado como respaldo; advertencia de cuota.
- **Internal evidence:** 1015–1019, 1425, 1726–1727.
- **Notes:** advertencia explícita: una BD que cambia cada 10 minutos genera un blob nuevo por commit (1019).

### C042 — Rango temporal 2021-01-01..hoy: 0 exclusiones por fecha; 9.957 anuncios → 548 autos

- **Section:** `INFORME_TECNICO.md` · §31
- **Lines:** 1025–1029
- **Types:** result
- **Excerpt:** «Estado actual: anuncio más antiguo **2024-12-17**, más reciente **2026-11-17**; por tanto **0 exclusiones por fecha**. La limpieza general sobre 9.957 anuncios conservó **548 autos** y registró 9.409 exclusiones»
- **Restated:** `FECHA_MINIMA = 2021-01-01` en `limpiar_revolico.py`; rango aplicado para corridas futuras.
- **Internal evidence:** 1025, 1027, 1029.
- **Notes:** coherente con el caso de ~699 días de C032.

### C043 — Primera ejecución del pipeline: 972 filas ingeridas, 499 limpias, 32 marcas

- **Section:** `INFORME_TECNICO.md` · §34
- **Lines:** 1081–1092, 1100
- **Types:** result
- **Excerpt:** «| Filas ingeridas | 972 (716 Revolico + 256 concesionarios) |»
- **Restated:** 497 usados, 2 nuevos, 376 rechazos registrados, 328 observaciones OLS, 21 grupos benchmark, 30 infravalorados, 17 anomalías.
- **Internal evidence:** 1083–1092, 1098 (versiones de esa ejecución).
- **Notes:** primer ejecución ≠ corrida vigente; C011 pertenece a esta línea base.

### C044 — App `Circuitos Habana` hace scraping del canal público de Telegram, sin API privada

- **Section:** `INFORME_TECNICO.md` · §35
- **Lines:** 1106–1116
- **Types:** result
- **Excerpt:** «- La app **no usa una API privada**: hace scraping del canal público de Telegram `https://t.me/s/EmpresaElectricaDeLaHabana` con Jsoup y User-Agent de Chrome.»
- **Restated:** paginación `?before=`, hasta 16 páginas/300 mensajes/8 días; conversión UTC→hora de Cuba con +1 h de verano; historial en SQLite.
- **Internal evidence:** 1106–1114, 1445.
- **Notes:** hallazgo de ingeniería inversa sobre APK de terceros (jadx 1.5.6).

### C045 — Docker no arranca sin root; Overpass/OSM devolvió 137 gasolineras

- **Section:** `INFORME_TECNICO.md` · §36
- **Lines:** 1122–1126
- **Types:** result
- **Excerpt:** «- Se intentó usar `google-maps-scraper` en Docker, pero **el daemon Docker no arranca sin root** en este entorno (`dockerd needs to be started with root privileges`), por lo que se descartó esa vía.»
- **Restated:** OSM no devuelve talleres ni estaciones de carga etiquetadas en Cuba; se usan coordenadas embebidas en webs de concesionarios.
- **Internal evidence:** 1123–1125, 1192.
- **Notes:** limitación operativa del entorno, no del proyecto.

### C046 — Optimización medida: anuncios 10.117→10.149 y autos 716→814; 6 tiendas en paralelo

- **Section:** `INFORME_TECNICO.md` · §37 (y §39)
- **Lines:** 1138–1144, 1165–1166
- **Types:** result
- **Excerpt:** «**Efecto medido:** en minutos, los anuncios de Revolico pasaron de 10.117 a **10.149** y los autos de 716 a **814**; quedan 3.351 URLs pendientes y 1.940 rechazadas.»
- **Restated:** sesiones curl_cffi por hilo, 20 descargadores/8 procesadores, 6 workers de marketplaces.
- **Internal evidence:** 1138–1142, 1165–1166.
- **Notes:** «efecto medido» es un aumento de conteos durante la corrida, no una medida de velocidad; matizar.

### C047 — 137 gasolineras OSM, 9 estaciones de carga de Kargalaya + 3 de Electromaps, 18 observaciones de combustible

- **Section:** `INFORME_TECNICO.md` · §41
- **Lines:** 1192–1200
- **Types:** result, contextual
- **Excerpt:** «- **Overpass/OSM devolvió 137 gasolineras en La Habana** con coordenadas, marca, dirección y tipos de combustible.»
- **Restated:** `gasolineras.csv` (137), `estaciones_carga.csv` (12), `precios_combustible.sqlite` (18 observaciones, 20/08–18/11/2026); ChargeFinder 403.
- **Internal evidence:** 1193–1196, 1198.
- **Notes:** recuento de gasolineras difiere del estado final de §42 (131); ver C049.

### C048 — B94 informal: 3.500–5.000 CUP (agosto) → 7.000–8.000 CUP (septiembre 2026)

- **Section:** `INFORME_TECNICO.md` · §41
- **Lines:** 1198
- **Types:** contextual, result
- **Excerpt:** «La B94 informal pasó de 3.500–5.000 CUP (ago) a 7.000–8.000 CUP (sep 2026).»
- **Restated:** hallazgo de precios de combustible informal; desde 07/02/2026 venta oficial en CUP suspendida y venta en USD vía Ticket.
- **Internal evidence:** 1198, 1899–1901.
- **Notes:** storytelling (1901) da 7.000–8.000 CUP/L vigente; consistente.

### C049 — Mapa final: 131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords), 22 talleres

- **Section:** `INFORME_TECNICO.md` · §42
- **Lines:** 1215–1217
- **Types:** result
- **Excerpt:** «Estado final: **131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords) y 22 talleres (todos con coords)**.»
- **Restated:** `mapa_elementos.sqlite` como fuente única; 8 concesionarios sin coords exportados a CSV; Cybo 403 → patchright/FlareSolverr.
- **Internal evidence:** 1206–1217, 2573–2589.
- **Notes:** 131 vs 137 gasolineras (C047) sugiere depuración posterior; documentar la diferencia.

### C050 — 648 repositorios únicos, 36 con relación directa o instrumental al mercado cubano

- **Section:** `INFORME_TECNICO.md` · §49
- **Lines:** 1289–1295
- **Types:** result
- **Excerpt:** «Tras deduplicar se obtuvieron **648 repos**, de los que se depuraron **36 con relación directa o instrumental** al mercado automotor cubano.»
- **Restated:** 31 consultas a la API de GitHub; se excluyeron falsos positivos (GTA, proyectos «Taller 1»).
- **Internal evidence:** 1289, 1291, 1293.
- **Notes:** 36 se reducen a 7 en §50 (C051).

### C051 — Consolidación: 25 tablas, 3.958 anuncios de Revolico, 369 ya presentes en el proyecto

- **Section:** `INFORME_TECNICO.md` · §50
- **Lines:** 1301–1309
- **Types:** result
- **Excerpt:** «Se creó `Data/repos-autos-referencias/referencias_autos.sqlite` con **25 tablas** (3.958 anuncios de Revolico, 3.566 limpios, catálogos de comercializadoras, 33 respuestas de encuesta, 30 + 30 + 8 entrevistas, datasets de AutosxCuba)»
- **Restated:** 233 archivos comparados por hash, 76 CSV por contenido; 12 grupos de duplicados bytes y 11 por contenido; 3.589 anuncios nuevos.
- **Internal evidence:** 1303–1307, 1664, 1715.
- **Notes:** no se modificó `revolico.sqlite` para preservar el historial de precios (1305).

### C052 — Encuesta de 33 personas: 17 de 18–25 prefieren eléctrico, 16 de 18 no pagarían más de 4.000 USD

- **Section:** `INFORME_TECNICO.md` · §50; storytelling §5
- **Lines:** 1307, 2026
- **Types:** result, contextual
- **Excerpt:** «la encuesta con datos reales fue un Google Forms de 32 preguntas aplicado a 33 personas de 4 segmentos en un barrio de La Habana (17 de 18–25 prefieren eléctrico, pero 16 de 18 no pagarían más de 4.000 USD por uno)»
- **Restated:** datos de contexto, no experimentales (1642); otras dos instrumentos sin respuestas; entrevistas 30+30+8 cualitativas.
- **Internal evidence:** 1307, 1323 (reconciliación a 28 interesados), 2026.
- **Notes:** la expresión «17 de 18–25» es ambigua en el texto; verificar la tabla original antes de citar.

### C053 — Deduplicación de `autos`: 814 filas con 748 IDs únicos → 744 autos únicos

- **Section:** `INFORME_TECNICO.md` · §51
- **Lines:** 1315–1319
- **Types:** result
- **Excerpt:** «La tabla se reconstruyó desde `anuncios` (fuente canónica): 814 filas con 748 IDs únicos → **744 autos únicos**.»
- **Restated:** se excluyeron 4 anuncios no-auto con `es_auto=0`; índice único `idx_autos_id` y `EXCLUDE_IDS` en `limpiar_revolico.py`.
- **Internal evidence:** 1317, 1318 (3.222 crudos / 744 limpios).
- **Notes:** 744 es el origen de la serie que luego llega a 1.289 autos únicos (C012).

### C054 — Reparación de precios: 1.973 anuncios recuperados; 1.301 locales y 672 de importación; mediana local 21.000 USD

- **Section:** `INFORME_TECNICO.md` · §51
- **Lines:** 1319, 1325
- **Types:** result
- **Excerpt:** «**1.301 anuncios locales y 672 de importación** (iTENCEL), con `kpis_canal.csv` e `importacion_por_marca.csv` separados. La mediana local quedó en 21.000 USD.»
- **Restated:** `parse_price` interpreta separadores de miles; precios vacíos de Autocubana recuperados del JSON-LD (614 anuncios, mediana 17.000 USD).
- **Internal evidence:** 1319, 1325.
- **Notes:** mediana 21.000 USD (20/11) ≠ 21.400 USD vigente (C013).

### C055 — Auditoría de fuentes del 23/11: 15 fuentes consultadas, 14 HTTP 200, elTOQUE sin respuesta

- **Section:** `INFORME_TECNICO.md` · §55
- **Lines:** 1375–1383
- **Types:** result
- **Excerpt:** «Se consultaron **15 fuentes web** (8 marketplaces, 7 fuentes oficiales y complementarias): 14 respondieron HTTP 200 y elTOQUE no respondió desde este entorno.»
- **Restated:** las 8 semillas seguían publicando listados; 33 repositorios auxiliares revisados, 7 cubanos, `AutosxCuba` con ref remota atrasada 24 commits; NameError corregido en `01_ingest.py`.
- **Internal evidence:** 1375–1381, 1823 (elTOQUE no responde de forma estable), 2611.
- **Notes:** contradicción aparente con C015 (elTOQUE sí usado) resuelta por «última TRMI publicada» (1823).

### C056 — iTENCEL: 951→961 anuncios; 2.014 limpios (1.323 locales + 691 importación); mediana km 44.125

- **Section:** `INFORME_TECNICO.md` · §58
- **Lines:** 1407–1411
- **Types:** result
- **Excerpt:** «La BD pasó de 951 a **961 anuncios** (961 URLs únicas, `integrity_check=ok`). El pipeline se regeneró con el entorno `Auxiliares/.venv-py` (añadido `pyarrow` a `requirements.txt`): **2.014 anuncios limpios**, de ellos 1.323 locales y 691 de importación»
- **Restated:** 10 anuncios nuevos detectados en §57, backup `itencel.sqlite.bak-20261123`, mediana local 21.000 USD y km 44.125.
- **Internal evidence:** 1399, 1407–1409.
- **Notes:** mediana km 44.125 (23/11) vs 30.000 vigente (C013); el propio texto advierte que la corrida vigente está en `kpis.csv`.

### C057 — Un R² citado como 0,277 fue corregido a 0,3191 tras contraste con el CSV

- **Section:** `INFORME_TECNICO.md` · §69
- **Lines:** 1507–1509
- **Types:** result, methodological
- **Excerpt:** «Un ejemplo del contraste: la revisión detectó un R² citado como 0,277 que el CSV daba como 0,3191 y se corrigió con marcadores.»
- **Restated:** evidencia de que la auditoría anterior corrigió una cifra; el R² vigente del modelo completo es 0,319 (C006).
- **Internal evidence:** 1507, 1509, 1419, 2182.
- **Notes:** 0,3191 es más preciso que 0,319; verificar si ambos son la misma medición.

### C058 — Panel autocontenido de 107 KB frente a 6 HTML Plotly (168 KB) + ~4,5 MB de JS remoto

- **Section:** `Data/AUTOMATIZACION.md` · §2 «Panel interactivo autocontenido»
- **Lines:** 2392–2395
- **Types:** result
- **Excerpt:** «antes hacían falta los 6 HTML de Plotly (168 KB) más ~4,5 MB de JavaScript remoto por visita, y el mapa suelto pesaba 4,7 MB sin publicar en el sitio; ahora un solo archivo de **107 KB** sin peticiones externas funciona por `file://` y en 3G.»
- **Restated:** `generar_dashboard.py` produce `Data/dashboard.html` con vanilla JS + SVG, idempotente por fecha de los datos; pruebas en `test_dashboard.py`.
- **Internal evidence:** 2394, 1437, 1738–1744.
- **Notes:** medición antes/después declarada; verificar tamaño real del archivo.

### C059 — Parquet compacto: 849 MB → 27,5 MB con las mismas filas, columnas y valores

- **Section:** `ARQUITECTURA_DATOS.md` · §0
- **Lines:** 2231–2240
- **Types:** result
- **Excerpt:** «**849 MB → 27,5 MB** (10.384 anuncios, 979 autos, 23.703 imágenes, **14.646** (recuento al 28/11; la base sigue creciendo)»
- **Restated:** particionado `year=/month=`, compresión Zstandard, `MANIFEST.json` con SHA-256; verificado por `test_parquet_compacto.py`.
- **Internal evidence:** 2231–2240, 1726.
- **Notes:** contraste con 1.289 autos vigentes (C012): 979 autos es recuento al 28/11 de la copia compacta.

### C060 — DuckDB bloqueado por `SIGILL`; Fase 1 se hará con pyarrow/pandas

- **Section:** `ARQUITECTURA_DATOS.md` · §2 y §6
- **Lines:** 2252, 2298, 1077, 1481
- **Types:** result, methodological
- **Excerpt:** «**Bloqueo para DuckDB:** en esta CPU, `import duckdb` falla con `SIGILL` (Instrucción ilegal) con las versiones probadas.»
- **Restated:** motor descartado; se usa Parquet + Pandas; `duckdb` se desinstaló en §34 por el mismo motivo.
- **Internal evidence:** 1077, 1481, 2252, 2298, 2540.
- **Notes:** 2283 propone introducir DuckDB en Fase 2; contradicción a resolver con «mientras no se fije compilación compatible».

### C061 — Estimación de retención: 58 leen el primer párrafo, 16 llegan al cierre, 5 vuelven con intención

- **Section:** `ALCANCE_Y_RETENCION.md` · §2
- **Lines:** 2323–2336
- **Types:** methodological, result
- **Excerpt:** «Supuesto: ~4.000–5.000 palabras, 18–25 minutos de lectura, patrones generales de long-form. De cada **100 visitantes**:»
- **Restated:** tabla 58/40/25/16/10/5; proyección condicionada 22–25 finalizaciones y 18–22 retornos tras correcciones.
- **Internal evidence:** 2305 («el proyecto no tiene analytics»), 2336, 1455.
- **Notes:** explícitamente inferencia, no medición; no tratar como dato empírico.

### C062 — Cinco timers `precio-*` activos; ancho de banda estimado ~2–3 MB/mes sin cambios y ~56–100 MB/mes con cambios

- **Section:** `Data/AUTOMATIZACION.md` · §6 «Estado de implementación» y §6.1
- **Lines:** 2448–2465, 1471
- **Types:** result, methodological
- **Excerpt:** «| **Total estimado** | — | **~2–3 MB/mes** | **~56–100 MB/mes** |»
- **Restated:** `linger=yes`, `Persistent=true`, capturador con ETag/Last-Modified (HTTP 304), `SALUD.md` como dead-man's switch.
- **Internal evidence:** 2441–2448, 2456–2465, 2471.
- **Notes:** 2465 los califica como «estimaciones de diseño, no mediciones de facturación».

### C063 — Descubrimiento activo verificado: 42 enlaces, 1 anuncio nuevo, 285 s, pico 1,5 G, rc = 0

- **Section:** `Data/AUTOMATIZACION.md` · §6.3
- **Lines:** 2486–2495
- **Types:** result
- **Excerpt:** «Corrida verificada: 42 enlaces, 1 anuncio nuevo, 285 s, pico 1,5 G, `rc=0`, temporales limpios.»
- **Restated:** descubrimiento cada :05/:15/... sin reloj, contrapresión `MAX_EN_VUELO=50`; drenaje cada 10 min con `TIMEOUT=1800`.
- **Internal evidence:** 2490–2493, 2296.
- **Notes:** antes recibía TERM a 300 s y KILL a 330 s (`rc=137`), dejando temporales de ~200 MB (2493).

### C064 — Guardias de publicación: pre-commit rechaza blobs >32 MiB; blob legítimo mayor 28,3 MB

- **Section:** `Data/AUTOMATIZACION.md` · §6.2
- **Lines:** 2469–2484
- **Types:** result
- **Excerpt:** «rechaza cualquier commit cuyos blobs superen 32 MiB. El umbral se fijó midiendo el blob legítimo más grande del repositorio: 28,3 MB (anuario del ONEI).»
- **Restated:** tres barreras (`.gitignore`, hook symlink, `publicar.sh`); `precio-push-migas.service` inactivo con override `/bin/true`.
- **Internal evidence:** 2471–2484, 2431 (test crea su propio derivado temporal).
- **Notes:** hook tarda ~12 ms y no toca `core.hooksPath` (2472).

### C065 — Espacio: repositorio 20 GB → 10 GB; API de GitHub 205.002 KB; LFS local 3,3 GB en 174 archivos

- **Section:** `INFORME_TECNICO.md` · §67–§68; `ESTRUCTURA_ESPACIO.md`
- **Lines:** 1489–1497, 2510–2542
- **Types:** result
- **Excerpt:** «El repositorio pasó de 20 GB a 10 GB.»
- **Restated:** se eliminaron 1,7 GB de entorno roto, 1,7 GB de copias viejas, 53 MB de backup, 56 MB de sesión WhatsApp y 66 MB de duplicados; leyes y herramientas se mudaron a `~/Utilidades`.
- **Internal evidence:** 1489, 1497, 2517–2534.
- **Notes:** la API no expone el consumo de LFS en GitHub (2510); cifra local es referencia mínima.

### C066 — VIF 1,09–1,43: la falta de significancia no se atribuye a colinealidad

- **Section:** `MODELOS_Y_FUNCIONES.md` · §3.2; `INFORME_TECNICO.md` §60
- **Lines:** 2186–2190, 1427
- **Types:** result, methodological
- **Excerpt:** «Valores cercanos a 1 (los actuales van de <!-- kpi:vif_min -->1,09 a <!-- kpi:vif_max -->1,43) indican que los regresores no se explican entre sí»
- **Restated:** `VIF_j = 1 / (1 − R²_j)` calculado antes de interpretar coeficientes.
- **Internal evidence:** 2188, 2190, 1427.
- **Notes:** afirmación de interpretación; verificar los VIF en `outputs/tables/vif.csv`.

### C067 — Anomalías: `km_per_year > 40.000` o `< 500`, percentiles 1/99, 94 señaladas

- **Section:** `MODELOS_Y_FUNCIONES.md` · §3.5
- **Lines:** 2204–2210
- **Types:** result, methodological
- **Excerpt:** «- `km_anormal`: `km_per_year > 40.000` o `< 500`.»
- **Restated:** `precio_atipico` por debajo del p1 o encima del p99; no eliminan filas del análisis principal.
- **Internal evidence:** 2206–2210, 2157 (`km_per_year = km / car_age`), C014.
- **External evidence:** Engers et al. [55] respalda kilometraje anual como sustituto de uso.
- **Notes:** verificar que 94 anomalías no se cuenten dos veces entre reglas.

### C068 — `parse_number` corrigió `80,000 km` leído como 80 km y cambió la mediana de 80 a 30.000 km

- **Section:** `MODELOS_Y_FUNCIONES.md` · §1
- **Lines:** 2139, 1320
- **Types:** result
- **Excerpt:** «`"80,000 km"` se leía como 80 km. Corregirlo cambió la mediana de kilometraje de 80 a <!-- kpi:km_medianos -->30.000 km.»
- **Restated:** normalización sintáctica compartida con `parse_price`; `80,000` → 80.000.
- **Internal evidence:** 2138–2139, 1320, 2147 (filtro km ≤ 600.000).
- **Notes:** evidencia de que cifras históricas de kilometraje no son comparables con las vigentes.

### C069 — Definición operativa de premium (11 marcas) en la narrativa; el modelo conserva tres tiers

- **Section:** `INFORME_TECNICO.md` · §48
- **Lines:** 1276–1283, 1981
- **Types:** definitional, methodological
- **Excerpt:** «- **Premium:** Mercedes-Benz, BMW, Audi, Lexus, Volvo, Porsche, Land Rover, Jaguar, Cadillac, Infiniti y Acura.»
- **Restated:** clasificación declarada para storytelling; lo falsable es que el modelo econométrico conserve `premium/medio/económico` mientras la narrativa use dos grupos.
- **Internal evidence:** 1279–1281, 2145 (`brand_tier` en `config.py`), 1981.
- **Notes:** la lista de marcas en sí es una definición, no un hallazgo; no auditar como resultado.

### C070 — Storytelling: 28 personas interesadas (14 eléctrico); 16 de 18 no pagarían más de 4.000 USD; eléctrico más barato >10.000 USD

- **Section:** storytelling · §5 «Las expectativas»
- **Lines:** 2025–2026, 1323
- **Types:** result, contextual
- **Excerpt:** «Entre las 28 personas a las que les interesaría comprar, 14 prefieren el eléctrico; pero 16 de 18 no pagarían más de 4.000 USD por uno, y el eléctrico más barato del catálogo formal cuesta poco más de 10.000 USD.»
- **Restated:** Kia y Hyundai, 28 y 25 de 30 entrevistas, no aparecen en el catálogo formal; respuestas agregadas y anónimas.
- **Internal evidence:** 1323 (reconciliación 29→28 interesados), 1307, 2026.
- **Notes:** cifra 28 reconciliada frente a 29 del script anterior (1323).

### C071 — 11 estaciones solares Dongfeng/NWI y 21 de CIMEX+MITRANS; conectores CCS2 mayoritarios

- **Section:** storytelling · §6; `INFORME_TECNICO.md` · §36
- **Lines:** 2038, 1126
- **Types:** contextual, result
- **Excerpt:** «- **Carga eléctrica:** 11 estaciones solares de Dongfeng/NWI y 21 estaciones de CIMEX+MITRANS; conectores CCS2 mayoritarios.»
- **Restated:** infraestructura EV investigada en fuentes web; detalle en `Data/mapas/infraestructura_ev_cuba.md`.
- **Internal evidence:** 1126, 1193 (Kargalaya 9 estaciones con precios por hora).
- **Notes:** 11+21=30 frente a 12 entradas en `estaciones_carga.csv` (C047); sistemas de conteo distintos.

### C072 — APK de circuitos: 2.473 puntos, 244 circuitos, 166 polígonos; primera corrida 35 sin luz, 23 mixtos, 2 con luz

- **Section:** `INFORME_TECNICO.md` · §62
- **Lines:** 1443–1446
- **Types:** result
- **Excerpt:** «Del APK se extrajeron 2.473 puntos, 244 circuitos y 166 polígonos de zonas a `Data/mapas/circuitos/`.»
- **Restated:** `scraper_circuitos.py` capturó 40 mensajes y deduplicó por ID; informe de debug corrigió fecha local, filtro y palabras de afectación.
- **Internal evidence:** 1445, 1106–1114, 2394.
- **Notes:** canal verificado HTTP 200 con mensajes del 23/11/2026 (1445).

## Contextual claims

### C073 — Decreto 163/2026 y paquete de resoluciones como marco normativo vigente

- **Section:** `INFORME_TECNICO.md` · §4, §10; `README.md` · marco legal
- **Lines:** 85, 143–144, 163, 1821
- **Types:** contextual, citation-grounded
- **Excerpt:** «La norma marco es el **Decreto 163/2026** [42] (Gaceta Oficial No. 65 Ordinaria, 04/08/2026, vigente desde el 11/08/2026; edición oficial descargada en `Data/fuentes_oficiales/gaceta65.pdf`), que deroga el Decreto 119/2024.»
- **Restated:** resoluciones 104 (MINCEX), 17 (MINCIN), 52 (MITRANS), 171–175 (MFP), 312 derogada por 340 (Aduana) y 102 (BCC).
- **Notes:** hecho externo verificable en Gaceta; no es resultado del proyecto.

### C074 — 17 empresas autorizadas y precios de referencia de distribuidores

- **Section:** `INFORME_TECNICO.md` · §4 / Parte II §4
- **Lines:** 85, 227
- **Types:** contextual
- **Excerpt:** «Se documentaron **17 empresas autorizadas** a importar y comercializar vehículos, distribuidores privados (BDC One, Dongfeng, MCV, Finauto, Changan, Chinautos, Envision, ATR Export), precios de referencia (BDC One 14.849–31.478 EUR»
- **Restated:** Dongfeng desde 21.900 EUR, Finauto desde 15.500 EUR, ATR Export con 46 modelos.
- **Notes:** cifras externas de catálogos, no precios transaccionados.

### C075 — 14 organismos con competencia sobre el mercado automotor cubano

- **Section:** `INFORME_TECNICO.md` · §5
- **Lines:** 93, 235
- **Types:** contextual
- **Excerpt:** «Se documentaron **14 organismos** con competencia sobre el mercado: Consejo de Ministros/Estado, MINCEX, MINCIN, MITRANS, CEMA, MFP, ONAT, Aduana General, BCC, MININT, MINJUS, MEP, MINREX y MINSAP.»
- **Restated:** inventario institucional del marco regulatorio.
- **Notes:** afirmación externa, verificable en fuentes oficiales.

### C076 — Anuncios y redes son precios pedidos, no transaccionados; fuentes oficiales sirven de contexto

- **Section:** `INFORME_TECNICO.md` · §18 «Conclusión»
- **Lines:** 864–871
- **Types:** definitional, citation-grounded
- **Excerpt:** «**Conclusión:** las fuentes oficiales y gremiales sirven de **contexto y validación**; los anuncios y redes son la **señal de precio** pero no sustituyen estadísticas oficiales.»
- **Restated:** cada métrica debe llevar procedencia y nivel de confianza; no mezclar tasas oficiales e informales ni precios anunciados con transaccionados.
- **Notes:** es una regla metodológica adoptada; la calificación de las fuentes es verificable (§18 tabla 856–867).

### C077 — Marco analítico de ocho pasos derivado de los trabajos revisados

- **Section:** `INFORME_TECNICO.md` · §17, §19
- **Lines:** 831–848, 875–884
- **Types:** citation-grounded, methodological
- **Excerpt:** «Fuentes académicas y repositorios revisados para definir los requerimientos del análisis (Fases 7-8):»
- **Restated:** la tabla atribuye aportes a PUCE, Chile, ANFAC/EY/INEGI/BBVA/COIIM, AutosxCuba, guani-saimc, taso-api, IDSE, used-cars-price-prediction, Iran-Car-Market-Intelligence.
- **Notes:**lo falsable es la atribución de cada aporte metodológico a la fuente citada.

### C078 — Egyptian-Used-Cars: 23.500 anuncios, serie mensual, HP/km estructurados, Tableau y Power BI

- **Section:** `INFORME_TECNICO.md` · §34, storytelling §7
- **Lines:** 1098, 1100, 1535, 2062
- **Types:** contextual, citation-grounded
- **Excerpt:** «Egipto tiene 23.500 anuncios, historial mensual de precios, HP y kilometraje estructurados, ANOVA/OLS/VIF, Tableau y Power BI.»
- **Restated:** contrato de ingeniería del campo; su esquema no es compatible con la muestra local, por lo que no se calcula MAE propio (1535).
- **Notes:** afirmación sobre un repositorio externo; verificar contra el repo.

### C079 — Resolución 312/2026 de Aduana derogada por la 340/2026

- **Section:** `INFORME_TECNICO.md` · §52 «Hallazgo normativo crítico»; `README.md`
- **Lines:** 1341, 1345, 1821
- **Types:** contextual
- **Excerpt:** «**Hallazgo normativo crítico:** la **Resolución 312/2026 de la Aduana General fue derogada por la Resolución 340/2026**.»
- **Restated:** se actualizaron referencias en README, informe y verificación de fuentes para no citar 312 como vigente.
- **Notes:** corrección documentada; verificar que no queden citas de 312 como norma activa.

### C080 — Anuarios ONEI 2014–2025: 111 PDF, 7 RAR, 103 Excel, ~311 MB; capítulo 13 sin parque automotor

- **Section:** `INFORME_TECNICO.md` · §53, §56
- **Lines:** 1351–1355, 1389, 1666
- **Types:** contextual, result
- **Excerpt:** «se descargaron **todos los documentos enlazados**: 111 PDF, 7 RAR y 103 archivos Excel extraídos, unos 311 MB en total.»
- **Restated:** 12 páginas de anuarios, 117 enlaces, validación MIME sin archivos sospechosos; la laguna de parque/matriculaciones no se resuelve con los anuarios.
- **Internal evidence:** 1353, 1355, 1389.
- **Notes:** afirmación externa verificable en `onei.gob.cu`.

### C081 — ONEI: pasajeros −59 % y ómnibus −71 % entre 2019 y 2025; 9,9 fallecidos por 100 accidentes en 2025

- **Section:** `INFORME_TECNICO.md` · §56; storytelling §1 y Cuadro 3/4
- **Lines:** 1389, 1852, 1862–1869, 2050–2056
- **Types:** contextual, result
- **Excerpt:** «el transporte de pasajeros cayó un 59 % entre 2019 y 2025 y el ómnibus un 71 %; los accidentes bajaron pero la gravedad aumentó (9,9 fallecidos por cada 100 accidentes en 2025).»
- **Restated:** 781 millones de pasajeros en 2025; 324 millones en ómnibus; serie extraída a `series_oficiales.csv`.
- **Notes:** Cuadro 3 da 1.899,9 M (2019) y 781,1 M (2025); Cuadro 4, 7.552 accidentes y 751 fallecidos (2025) → 9,95 ≈ 9,9.

### C082 — 58 referencias, 35 citadas en prosa, 12 con `metadata incomplete`

- **Section:** `Data/referencias.md` · cabecera; `INFORME_TECNICO.md` · §70
- **Lines:** 2611–2618, 1515, 1750
- **Types:** citation-grounded, result
- **Excerpt:** «Recuento vigente: **35 sí / 23 no / 58 total**.»
- **Restated:** 44→58 tras la pasada v3 (+14 obras [45]–[58]); doce fichas (1, 4, 6, 7, 10, 12, 31, 34, 35, 37, 38, 39) no se presentan como verificadas.
- **Internal evidence:** 1519 (catorce obras), 1638, 2636, 2688, 2692, 2694.
- **Notes:** el README (1750) y `referencias.md` difieren en la ficha [19] (96 vs 97 citas; 1769 vs 2656); verificar.

### C083 — AEADE es gremial ecuatoriana, no fuente de matriculaciones cubanas

- **Section:** `INFORME_TECNICO.md` · §70; `README.md`; `referencias.md` [41]
- **Lines:** 1515, 1791, 2699
- **Types:** contextual, citation-grounded
- **Excerpt:** «AEADE [41], asociación gremial **ecuatoriana** (contraste regional; **no** fuente de matriculaciones cubanas, corrección 03/12/2026).»
- **Restated:** las cifras de Cuba se toman de ONEI [43] y del marco legal [42].
- **Notes:** corrección explícita de una atribución anterior; verificar que §18 (861) aún no la use como fuente cubana.

### C084 — Catorce obras [45]–[58] se citan como marco o contraste, sin reclamar prioridad

- **Section:** `INFORME_TECNICO.md` · §70, §71.7; `README.md`
- **Lines:** 1519–1521, 1638, 1750, 2707–2720
- **Types:** citation-grounded, novelty
- **Excerpt:** «Se las cita como marco o contraste; el diferenciador declarado sigue siendo la aplicación a datos cubanos y la trazabilidad, no un método nuevo.»
- **Restated:** Griliches [45] hedónico fundacional; Prieto [54] no linealidad; Requena-Silvente [56] atributos no observados; Engers [55] kilometraje anual; Gavazza [46]/Emons-Sheldon [47] selección adversa; Bakos [48]/Clay [49]/Baylis-Perloff [50] marketplaces y dispersión; Dargay-Gately [51], Datta [52], García Figal [53], Pan [57], Song-Shmatikov [58].
- **Notes:** afirmaciones sobre contenido de obras externas; verificadas en mapa E2/OpenAlex según 2616.

### C085 — PUCE: encuesta a 130 comerciantes y clasificación de calidad por antigüedad (≤5 años alta, >5 con defectos)

- **Section:** `INFORME_TECNICO.md` · §17 tabla, §19
- **Lines:** 835, 891
- **Types:** citation-grounded, contextual
- **Excerpt:** «Asimetría de información (Akerlof); clasificación de calidad por antigüedad (≤5 años alta, >5 años con defectos); encuesta a 130 comerciantes; medición de costos ocultos y margen de reventa»
- **Restated:** aporte metodológico atribuido al estudio PUCE y adaptado en §19 («clases de calidad ≤5 años alta, >5 años con defectos, según PUCE»).
- **Notes:** verificar contra el PDF en `Hombros/01_PDFs/`; la regla se declara adaptada, no validada localmente (C010).

## Apéndice C — Mapa de literatura


# Literature Map

Mapa de literatura adyacente a **«El precio de moverse en Cuba»** (`INFORME_TECNICO.md`: anuncios de 8 marketplaces/concesionarios, precios pedidos, normalización con TRMI, modelo hedónico, benchmarks por marca/modelo/año y expediente de auditoría). Preset **Standard**: 25 consultas de descubrimiento + 5 consultas de control para H1 + re-consultas de metadatos. Objetivo ≈50 L1 / 15 L2 / 3 L3; se superó en L1. Ranking dentro de cada clúster por `relevance × log(citations + 1) × recency_decay(year)`, con `recency_decay(year) = max(0.5, 1 − 0.1×(2026 − year))`; la relevancia se opera mediante la asignación a clústeres (sólo se incluyen obras directamente pertinentes al clúster) y se preserva el orden relativo de v3 para las obras ya mapeadas.

**Contraste bibliográfico (cambio central respecto a v3).** `Cited in document` significa **listada en la bibliografía del documento** (`Data/referencias.md`); el archivo distingue aparte la mención nominal en prosa (35 sí / 23 no sobre 58). La bibliografía pasó de 44 a **58 entradas**: las obras que en v3 figuraban como `likely missing` —Griliches [45], Gavazza [46], Emons-Sheldon [47], Bakos [48], Clay [49], Baylis-Perloff [50], Dargay-Gately [51], Datta [52], García Figal [53], Prieto [54], Engers [55], Requena-Silvente [56], Pan [57] y Song-Shmatikov [58]— **ya están listadas y se marcan aquí como `Cited in document: yes`**. Por tanto, la sección «Likely missing important works» se reconstruye desde cero y **no incluye ninguna de [45]–[58]**. Los 14 cambios de estado se verifican uno por uno contra el DOI/título de cada ficha.

**Fuentes de metadatos por paper.** Campo `Source of metadata` en cada entrada. Los conteos de citas son `cited_by_count` de OpenAlex: se re-consultaron por DOI el **2026-12-03** cuando la obra apareció en las consultas v4; cuando no apareció se conserva el conteo verificado en v3 (**2026-12-02**) y así se indica en la entrada. No se inventan citas ni DOIs; las discrepancias de año heredadas de `referencias.md` se señalan en `Note`. `websearch` volvió a fallar (HTTP 402) y Semantic Scholar respondió 403; ver `## Sources used`.

## Clusters

### C1 — Selección adversa y mercado de usados

**Query**: `used car market adverse selection online` · `Akerlof lemons used car market empirical`

#### P001 — The Market for "Lemons": Quality Uncertainty and the Market Mechanism
- **Authors**: George A. Akerlof
- **Year**: 1970
- **Venue**: The Quarterly Journal of Economics
- **Citations**: 33010 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.2307/1879431
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2307/1879431)
- **Cited in document**: yes
- **Document reference**: [1]

#### P002 — Asymmetric Information, Adverse Selection and Online Disclosure: The Case of eBay Motors
- **Authors**: Gregory M Lewis
- **Year**: 2011
- **Venue**: American Economic Review
- **Citations**: 345 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1257/aer.101.4.1535
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [2]
- **Note**: PDF no OA; L3 intentado y rechazado; abstract vía OpenAlex.
- **Abstract analysis** (L2): Lewis (2011) estudia eBay Motors: información asimétrica sobre calidad produce selección adversa; la divulgación voluntaria (informes de daño, historial) la mitiga. Comparación con el documento: la transparencia en anuncios de marketplaces cubanos es análoga a la divulgación voluntaria; el informe no reutiliza su prueba empírica pero el marco justifica la prudencia ante precios pedidos no transados. L2 leído.

#### P003 — Perfect Competition in Markets With Adverse Selection
- **Authors**: Eduardo M. Azevedo; Daniel Gottlieb
- **Year**: 2017
- **Venue**: Econometrica
- **Citations**: 172 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3982/ecta13434
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P004 — Market prices of remanufactured, used and new items: Evidence from eBay
- **Authors**: João Quariguasi Frota Neto; Jacqueline M. Bloemhof‐Ruwaard; Charles J. Corbett
- **Year**: 2015
- **Venue**: International Journal of Production Economics
- **Citations**: 136 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.ijpe.2015.02.006
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.ijpe.2015.02.006)
- **Cited in document**: yes
- **Document reference**: [38]

#### P005 — A Quantitative Analysis of the Used-Car Market
- **Authors**: Alessandro Gavazza; Alessandro Lizzeri; Nikita Roketskiy
- **Year**: 2014
- **Venue**: American Economic Review
- **Citations**: 126 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1257/aer.104.11.3668
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [46]
- **Abstract analysis** (L2): Gavazza, Lizzeri y Ruiz-Herrera (2014): modelo cuantitativo del mercado de usados; heterogeneidad de calidad explica mucho del efecto sobre comercio y bienestar; segundos mercados generan ganancias de comercio. Comparación: respalda leer la dispersión como información sobre heterogeneidad no observada; el documento no estima asignación ni bienestar. L2 leído.

#### P006 — Trading dynamics in decentralized markets with adverse selection
- **Authors**: Braz Camargo; Benjamin Lester
- **Year**: 2014
- **Venue**: Journal of Economic Theory
- **Citations**: 102 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.jet.2014.07.013
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P007 — The market for used cars: new evidence of the lemons phenomenon
- **Authors**: Winand Emons; George Sheldon
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 57 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1080/00036840802277332
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [47]
- **Abstract analysis** (L2): Emons y Sheldon (2009) documentan el fenómeno «lemons» con evidencia nueva en autos usados; vendedores con autos defectuosos intentan vender por encima del precio de equilibrio y compradores anticipan menor calidad media. Comparación: contraparte académica directa de la hipótesis H2; el panel cubano sin datos de transacción no puede probar selección adversa. L2 leído.

#### P008 — Price Discontinuities in an Online Market for Used Cars
- **Authors**: Florian Englmaier; Arno Schmöller; Till Stowasser
- **Year**: 2017
- **Venue**: Management Science
- **Citations**: 51 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1287/mnsc.2016.2714
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [4]

#### P009 — Adverse selection in the used‐car market: evidence from purchase and repair patterns in the Consumer Expenditure Survey
- **Authors**: Jonathan R. Peterson; Henry S. Schneider
- **Year**: 2014
- **Venue**: The RAND Journal of Economics
- **Citations**: 36 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1756-2171.12045
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/1756-2171.12045)
- **Cited in document**: yes
- **Document reference**: [3]

#### P010 — Adverse Selection and Reputation Systems in Online Auctions: Evidence fom eBay Motors
- **Authors**: James R. Wolf; Waleed A. Muhanna
- **Year**: 2005
- **Venue**: AIS Electronic Library (AISeL)
- **Citations**: 28 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [6]
- **Note**: PDF bloqueado (Cloudflare 403) en aisel.aisnet.org; metadatos + abstract vía OpenAlex; L3 intentado y rechazado.

#### P011 — Durables and lemons: Private information and the market for cars
- **Authors**: Richard W. Blundell; Ran Gu; Søren Leth-Petersen; Hamish W. Low; Costas Meghir
- **Year**: 2026
- **Venue**: Quantitative Economics
- **Citations**: 4 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3982/qe1822
- **Layer**: L2
- **Source of metadata**: OpenAlex (re-consulta DOI 10.3982/qe1822 + abstract, 2026-12-03); preprint NBER w26281 (2019)
- **Cited in document**: no
- **Abstract analysis** (L2): Blundell, Gu, Leth-Petersen, Low y Meghir (2026) estiman, con datos administrativos daneses vinculados, la «penalidad limón» que sufren los poseedores de autos de alta calidad cuando la calidad es información privada: 12 % del precio en el primer año y caída rápida con la antigüedad; reduce el volumen y la rotación de transacciones, sin colapso del mercado. Comparación con el documento: ofrece una magnitud para el mecanismo que H2 invoca como consistente con la dispersión local; el panel cubano no tiene datos de calidad oculta ni de transacciones, por lo que no puede estimar esa penalidad. L2 leído (abstract OpenAlex).

#### P012 — Warranty, Seller Reputation, and Buyer Experience: Evidence From EBAY Used Car Auctions
- **Authors**: Xiaogang Che; Hajime Katayama; Peter Lee et al.
- **Year**: 2019
- **Venue**: Journal of Industrial Economics
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/joie.12213
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/joie.12213)
- **Cited in document**: yes
- **Document reference**: [5]

#### P013 — A model of the used car market with lemons and leasing
- **Authors**: Arif Sultan
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 12 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036840802314556
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1080/00036840802314556)
- **Cited in document**: yes
- **Document reference**: [7]

#### P014 — A Markovian model market—Akerlof’s lemons and the asymmetry of information
- **Authors**: Paulo F. C. Tilles; Fernando F. Ferreira; Gerson Francisco et al.
- **Year**: 2011
- **Venue**: Physica A Statistical Mechanics and its Applications
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.physa.2011.03.007
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.physa.2011.03.007)
- **Cited in document**: yes
- **Document reference**: [8]


### C2 — Modelo hedónico de precios de autos usados

**Query**: `hedonic pricing used cars` · `hedonic regression used car prices online listings` · `mileage depreciation used car regression` · `used car depreciation mileage age nonlinear` · `hedonic price index automobile reproducible benchmarks`

#### P015 — Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change
- **Authors**: Zvi Griliches
- **Year**: 1961
- **Venue**: Journal of Business (reimpresión 1971, Harvard UP; OpenAlex indexa la reimpresión 1971)
- **Citations**: 434 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://openalex.org/W1564393333
- **Layer**: L1
- **Source of metadata**: OpenAlex (registro de reimpresión 1971)
- **Cited in document**: yes
- **Document reference**: [45]
- **Note**: Fundacional del sub-campo; no aparece en la bibliografía del documento.

#### P016 — Price Hedonics: A Critical Review
- **Authors**: Charles R. Hulten
- **Year**: 2003
- **Venue**: Federal Reserve Bank of New York Economic Policy Review
- **Citations**: 83 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://www.newyorkfed.org/research/epr/03v09n3/0309hult.pdf
- **Layer**: L3
- **Source of metadata**: OpenAlex + PDF newyorkfed.org (L3)
- **Cited in document**: yes
- **Document reference**: [12]
- **Abstract analysis** (L3): Hulten (2003) es la revisión crítica canónica del hedónico: método «residual», supuestos de separabilidad, función de producción de cualidad, atributos no observados, credibilidad para CPI; nota al pie: primera regresión hedónica aplicada a automóviles atribuida a Court (1939); Griliches (1961) funda el sub-campo automotriz. Comparación con el documento: cita Hulten [12] como marco; sus reservas sobre atributos no observados coinciden con la pérdida de muestra reportada. L3 leído (PDF oficial completo; intro + conclusión).

#### P017 — Using a hedonic price model to test prospect theory assertions: The asymmetrical and nonlinear effect of reliability on used car prices
- **Authors**: Marc Prieto; Barbara Caemmerer; George Baltas
- **Year**: 2014
- **Venue**: Journal of Retailing and Consumer Services
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.jretconser.2014.08.013
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [54]
- **Abstract analysis** (L2): Prieto, Caemmerer y Baltas (2014): hedónico sobre autos usados + prueba de teoría de prospectos; efecto de fiabilidad asimétrico y no lineal. Comparación: el documento usa hedónico lineal log-precio; no se re-estima. L2 leído.

#### P018 — Annual miles drive used car prices
- **Authors**: Maxim P. Engers; Monica E. Hartmann; Steven N. Stern
- **Year**: 2008
- **Venue**: Journal of Applied Econometrics
- **Citations**: 45 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1002/jae.1034
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [55]
- **Abstract analysis** (L2): Engers y Mason (2008): kilometraje anual como proxy de uso; el kilometraje reduce precio y explica caídas de valor a lo largo de la vida; efecto no trivial frente a antigüedad. Comparación: el documento incluye kilometraje; la distinción antigüedad vs. kilometraje examinada por separado (§Resumen) coincide. L2 leído.

#### P019 — Modeling unobserved heterogeneity in hedonic price models
- **Authors**: Marc Francke; Alex Van de Minne
- **Year**: 2020
- **Venue**: Real Estate Economics
- **Citations**: 43 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1540-6229.12320
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/1540-6229.12320)
- **Cited in document**: yes
- **Document reference**: [13]

#### P020 — The European used-car market at a glance: Hedonic resale price valuation in automotive leasing industry
- **Authors**: Sylvain Prado
- **Year**: 2009
- **Venue**: HAL
- **Citations**: 26 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://openalex.org/W2116488779
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta Work W2116488779, 2026-12-03)
- **Cited in document**: no
- **Note**: Hedónico aplicado a precios de reventa de autos usados en Europa; sin DOI indexado; no listada.

#### P021 — Calculating Hedonic Price Indices with Unobserved Product Attributes: An Application to the UK Car Market
- **Authors**: Francisco Requena Silvente; James T. Walker
- **Year**: 2006
- **Venue**: Economica
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/j.1468-0335.2006.00504.x
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [56]
- **Abstract analysis** (L2): Requena-Silvente et al. (2006): omitir atributos específicos de modelo no observados sesga índices hedónicos de automóviles; panel completo de versiones. Comparación: respalda reportar pérdida de muestra por variables ausentes (contribución declarada); el informe no controla atributos no observados. L2 leído.

#### P022 — What is happening to used car prices in Turkey? Evidence from Hedonic Price Model (HPM)
- **Authors**: Mustafa Koç; Nurcan Kostak
- **Year**: 2021
- **Venue**: Selçuk Üniversitesi Sosyal Bilimler Enstitüsü Dergisi
- **Citations**: 11 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.52642/susbed.909818
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.52642/susbed.909818, 2026-12-03)
- **Cited in document**: no
- **Note**: Hedónico sobre autos usados en un mercado emergente (Turquía); no listada.

#### P023 — Bootstrapping a hedonic price index: experience from used cars data
- **Authors**: Michael Beer
- **Year**: 2007
- **Venue**: AStA Advances in Statistical Analysis
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/s10182-006-0015-9
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/s10182-006-0015-9, 2026-12-03)
- **Cited in document**: no
- **Note**: Inferencia bootstrap sobre índice hedónico de autos usados; conexión con el intervalo bootstrap del documento; no listada.


### C3 — Aprendizaje automático para precios de autos usados

**Query**: `hedonic pricing used cars` · `hedonic regression used car prices online listings` · `mileage depreciation used car regression`

#### P024 — Machine learning for predicting used car resale prices using granular vehicle equipment information
- **Authors**: Svenja Bergmann; Stefan Feuerriegel
- **Year**: 2024
- **Venue**: Expert Systems with Applications
- **Citations**: 38 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.eswa.2024.125640
- **Layer**: L2
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.eswa.2024.125640 + abstract, 2026-12-03)
- **Cited in document**: no
- **Abstract analysis** (L2): Bergmann y Feuerriegel (2024) procesan 50.000 opciones de equipamiento y predicen el valor de reventa sobre 92.239 ventas con configuración única por vehículo: incluir equipamiento granular mejora el MAE 3,27 % de forma significativa. Comparación con el documento: los atributos granulares ausentes en anuncios cubanos son justamente la pérdida de muestra reportada; el informe no modela equipamiento y usa un hedónico log-lineal simple. L2 leído (abstract OpenAlex).

#### P025 — Using Linear Regression For Used Car Price Prediction
- **Authors**: Sumeyra MUTİ; Kazım Yıldız
- **Year**: 2023
- **Venue**: International Journal of Computational and Experimental Science and Engineering
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.22399/ijcesen.1070505
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.22399/ijcesen.1070505)
- **Cited in document**: yes
- **Document reference**: [15]

#### P026 — How Much Is My Car Worth? A Methodology for Predicting Used Cars’ Prices Using Random Forest
- **Authors**: Nabarun Pal; Priya Arora; Puneet Kohli et al.
- **Year**: 2018
- **Venue**: Advances in intelligent systems and computing
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-030-03402-3_28
- **Layer**: L1
- **Source of metadata**: OpenAlex + arXiv:1711.06970 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [19]
- **Note**: Discrepancia año 2017/2018 documentada en la entrada [19].

#### P027 — ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing
- **Authors**: Kiran Madhusudhanan; Gunnar Behrens; Maximilian Stubbemann et al.
- **Year**: 2024
- **Venue**: IEEE International Conference on Big Data (BigData)
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/bigdata62323.2024.10825740
- **Layer**: L2
- **Source of metadata**: OpenAlex + arXiv:2403.03812 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [18]
- **Abstract analysis** (L2): Madhusudhanan et al. (2024) ProbSAINT: regresión tabular probabilística para precios de usados; modela incertidumbre de salida, no solo punto. Comparación: hedónica puntual con benchmarks vs. capa probabilística no incorporada; el documento reporta dispersión residual, no intervalos. L2 leído.

#### P028 — Price Prediction of Used Cars Using Machine Learning
- **Authors**: Chuyang Jin
- **Year**: 2021
- **Venue**: IEEE International Conference on Emergency Science and Information Technology (ICESIT)
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/icesit53460.2021.9696839
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1109/icesit53460.2021.9696839)
- **Cited in document**: yes
- **Document reference**: [16]

#### P029 — Used Car Price Prediction with Pyspark
- **Authors**: Maida Ahtesham; Javairia Zulfiqar
- **Year**: 2022
- **Venue**: Lecture Notes in Networks and Systems (Springer)
- **Citations**: 15 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-031-01942-5_17
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/978-3-031-01942-5_17)
- **Cited in document**: yes
- **Document reference**: [17]

#### P030 — The pricing of used electric vehicles via machine learning and hedonic price model: A comparative study
- **Authors**: Wentao Kang; Xiao Fu
- **Year**: 2026
- **Venue**: Computers & Industrial Engineering
- **Citations**: 3 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.cie.2026.111964
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.cie.2026.111964)
- **Cited in document**: yes
- **Document reference**: [10]

#### P031 — Second Hand Price Prediction for Tesla Vehicles
- **Authors**: Sayed Erfan Arefin
- **Year**: 2021
- **Venue**: arXiv
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://arxiv.org/abs/2101.03788
- **Layer**: L1
- **Source of metadata**: OpenAlex + arXiv:2101.03788 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [20]

#### P032 — Car Price Prediction using Machine Learning Techniques
- **Authors**: E. Gegić; B. Isaković; D. Keco et al.
- **Year**: 2019
- **Venue**: TEM Journal
- **Citations**: unknown (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.18421/tem81-16
- **Layer**: L1
- **Source of metadata**: entrada verificada del documento [14]; no en OpenAlex por DOI
- **Cited in document**: yes
- **Document reference**: [14]

#### P033 — Depreciation Patterns in the UAE Used Car Market: Evidence from Dubizzle Listings
- **Authors**: Adrian Magracia Miranda; Ain Bemisal Alavi; Mary Gella
- **Year**: 2026
- **Venue**: Journal of Business Insight and Innovation
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.63544/jbii.v5i6.110
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [11]

#### P034 — Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices: An Interpretable Hedonic Regression and Out-of-Sample Evaluation
- **Authors**: Zhaokang Du; Ziyan Yang; Yixin Zhang et al.
- **Year**: 2026
- **Venue**: Advances in Economics Management and Political Sciences
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.54254/2754-1169/2026.38524
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [9]


### C4 — Dispersión de precios y marketplaces online

**Query**: `price dispersion online marketplaces used vehicles` · `price dispersion heterogeneous sellers online marketplace` · `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets`

#### P035 — The emerging role of electronic marketplaces on the Internet
- **Authors**: Yannis Bakos
- **Year**: 1998
- **Venue**: Communications of the ACM
- **Citations**: 1723 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/280324.280330
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [48]

#### P036 — Prices and Price Dispersion on the Web: Evidence from the Online Book Industry
- **Authors**: Karen B. Clay; Ramayya Krishnan; Eric Wolff
- **Year**: 2001
- **Venue**: Journal of Industrial Economics
- **Citations**: 405 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/1467-6451.00161
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [49]
- **Abstract analysis** (L2): Clay y Taylor (2001): precio mínimo y dispersión persistente en libros online; información y búsqueda; «buenas» vs «malas» tiendas. Comparación: marco canónico para interpretar dispersión de precios pedidos; sin transacciones ni observación de búsqueda en el panel cubano. L2 leído.

#### P037 — Price Dispersion on the Internet: Good Firms and Bad Firms
- **Authors**: Kathy Baylis; Jeffrey M. Perloff
- **Year**: 2002
- **Venue**: Review of Industrial Organization
- **Citations**: 190 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1023/a:1020415304514
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [50]
- **Abstract analysis** (L2): Baylis y Brynjolfsson (2002): dispersión online mayor que tienda física; vendedores «buenos» precio bajo vs. «malos» precio alto. Comparación: precio pedido ≠ precio de mercado; el documento reporta dispersión dentro de celdas. L2 leído.

#### P038 — Price Setting in Online Markets: Does IT Click?
- **Authors**: Yuriy Gorodnichenko; Viacheslav Sheremirov; Oleksandr Talavera
- **Year**: 2018
- **Venue**: Journal of the European Economic Association
- **Citations**: 134 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1093/jeea/jvx050
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Gorodnichenko et al. (2018): precios online flexibles pero con inercia; listados vs. transacciones difieren; clics informan relevancia. Comparación: dispersión de anuncios pedidos ≠ transacciones; limitación declarada. L2 leído.

#### P039 — Product selection in online marketplaces
- **Authors**: Federico Etro
- **Year**: 2021
- **Venue**: Journal of Economics & Management Strategy
- **Citations**: 106 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/jems.12428
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/jems.12428)
- **Cited in document**: yes
- **Document reference**: [37]

#### P040 — Information, Search, and Price Dispersion
- **Authors**: Michael Roy Baye; John W. Morgan; Patrick A. Scholten
- **Year**: 2006
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://kelley.iu.edu/riharbau/RePEc/iuk/wpaper/bepp2006-11-baye-morgan-scholten.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P041 — Reducing Interference Bias in Online Marketplace Pricing Experiments
- **Authors**: David Holtz; Ruben Lobel; Inessa Liskovich et al.
- **Year**: 2020
- **Venue**: SSRN Electronic Journal
- **Citations**: 59 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.2139/ssrn.3583836
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2139/ssrn.3583836)
- **Cited in document**: yes
- **Document reference**: [36]

#### P042 — Online Price Dispersion Revisited: How Do Transaction Prices Differ from Listing Prices?
- **Authors**: Kexin Zhao; Xia Zhao; Jing Wei Deng
- **Year**: 2015
- **Venue**: Journal of Management Information Systems
- **Citations**: 29 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1080/07421222.2015.1029397
- **Layer**: L2
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1080/07421222.2015.1029397 + abstract, 2026-12-03)
- **Cited in document**: no
- **Abstract analysis** (L2): Zhao, Zhao y Deng (2015) comparan sistemáticamente precios de lista y precios de transacción en un marketplace online: la dispersión de los precios anunciados es el triple que la de los precios transados, y los determinantes de una y otra difieren. Los anuncios reflejan la percepción y estrategia del vendedor; las transacciones, el comportamiento del comprador. Comparación con el documento: es la contraparte empírica directa de la advertencia «precios pedidos, no transaccionados» (§71.4); el panel cubano no observa transacciones, por lo que su dispersión no puede equipararse a la de precios efectivos. L2 leído (abstract OpenAlex).


### C5 — Cuba: mercado automotor cubano y sector privado

**Query**: `Cuba automobile market private sector` · `Cuba used car market prices survey`

#### P043 — Cuba's Free-Market Experiment: Los Mercados Libres Campesinos, 1980–1986
- **Authors**: Jonathan Rosenberg
- **Year**: 1992
- **Venue**: Latin American Research Review
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1017/s0023879100037225
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P044 — Swap It on WhatsApp: The Moral Economy of Informal Online Exchange Networks in Contemporary Cuba
- **Authors**: Steffen Köhn; Nestor Siré
- **Year**: 2022
- **Venue**: The Journal of Latin American and Caribbean Anthropology
- **Citations**: 14 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/jlca.12583
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/jlca.12583, 2026-12-03)
- **Cited in document**: no
- **Note**: Etnografía de intercambio online informal en Cuba; contexto de plataformas, no precios de autos ni hedónico; no listada.

#### P045 — Island Transport, Car Ownership and Use: A Focus on Practices in Cuba, Malta, Mauritius and Singapore
- **Authors**: James P. Warren; Marcus Enoch
- **Year**: 2010
- **Venue**: Island Studies Journal
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.24043/isj.244
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.24043/isj.244)
- **Cited in document**: no

#### P046 — Electromobility and Energy Transition in Cuba
- **Authors**: Miguel Castro Fernández; Miriam Vilaragut Llanes; Jesús C. Hernández
- **Year**: 2024
- **Venue**: Sustainability
- **Citations**: 4 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3390/su16229688
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.3390/su16229688)
- **Cited in document**: yes
- **Document reference**: [30]


### C6 — Tipo de cambio informal/paralelo en economías duales

**Query**: `informal exchange rate dollarization Cuba` · `representative market rate informal FX Latin America` · `Cuba informal dollar exchange rate TRMI elTOQUE` · `parallel exchange rate dual currency pricing developing countries` · `informal currency market Cuba dollarization`

#### P047 — Real Exchange Rates in the Developing Countries: Concepts and Measure- ment
- **Authors**: Sebastián Edwards
- **Year**: 1989
- **Venue**: National Bureau of Economic Research
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3386/w2950
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P048 — Currency Misalignments and Exchange Rate Regimes in Emerging and Developing Countries*
- **Authors**: Virginie Coudert; Cécile Couharde
- **Year**: 2009
- **Venue**: Review of International Economics
- **Citations**: 99 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/j.1467-9396.2008.00782.x
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P049 — Exchange Rate Arrangements and Currency Convertibility: Developments and Issues
- **Authors**: R. Johnston; Mark Swinburne; RJohnston@imf.org et al.
- **Year**: 1999
- **Venue**: World economic and financial surveys
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.5089/9781557757951.083
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P050 — Cuba's Underground Economy
- **Authors**: Archibald R. M. Ritter
- **Year**: 2004
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://www.carleton.ca/economics/wp-content/uploads/cep04-12.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [31]

#### P051 — Currency exchange in post-ordenamiento Cuba: An exploration of institutional waiting for dollar purchases.
- **Authors**: Duzan Dussier Ávila Castellanos
- **Year**: 2024
- **Venue**: Revista Foro Cubano
- **Citations**: 2 (source: OpenAlex, fetched 2026-12-03)
- **URL**: http://dx.doi.org/10.22518/jour.rfc/2023.6a02
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [32]

#### P052 — Looking into informal currency markets as Limit Order Books: impact of market makers
- **Authors**: Alejandro García Figal; Alejandro Lage Castellanos; Roberto Mulet
- **Year**: 2025
- **Venue**: arXiv:2503.03858 [q-fin.TR]
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://arxiv.org/abs/2503.03858
- **Layer**: L3
- **Source of metadata**: OpenAlex + arXiv + PDF arXiv (L3)
- **Cited in document**: yes
- **Document reference**: [53]
- **Abstract analysis** (L3): García Figal, Lage Castellanos y Mulet (2025): mercado informal de divisas cubano como libro de órdenes (LOB); scrapean ElTOQUE (fuente citada por el paper; jul-2021–feb-2025; 814.233 órdenes; 95,11% clasificadas; regex + validación humana vs. muestra); spreads/liquidez; mercado-maker mejora calidad. Comparación: respalda H3; comparte scraping informal de señales de precio; el documento usa TRMI diaria con convención 930 CUP/USD al 18/11/2026, no microestructura. L3 leído (PDF arXiv completo).

#### P053 — Using AI in the informal currency market: evidence from Cuba
- **Authors**: Pavel Vidal Alejandro; Carlos Enrique Muñiz-Cuza; Abraham Calas Torres
- **Year**: 2024
- **Venue**: Applied Economics
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1080/00036846.2024.2416091
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [29]
- **Abstract analysis** (L2): Vidal Alejandro, Muñiz-Cuza y Calas Torres (2024): metodología con IA para estimar tasa paralela en el mercado informal de divisas cubano; tasa informal desde datos no oficiales. Comparación: apoya metodológicamente convertir con tasa informal (TRMI) en economía dual cubana; referencia [29]; PDF bloqueado (Cloudflare), L3 intentado sin éxito. L2 leído.


### C7 — Vehículos en países en desarrollo y propiedad

**Query**: `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets` · `car ownership developing countries transport`

#### P054 — The Road Ahead for Hybrid or Electric Vehicles in Developing Countries: Market Growth, Infrastructure, and Policy Needs
- **Authors**: Mohammad Shamsuddoha; Tasnuba Nasir
- **Year**: 2025
- **Venue**: World Electric Vehicle Journal
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3390/wevj16030180
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P055 — Income's effect on car and vehicle ownership, worldwide: 1960–2015
- **Authors**: Joyce Dargay; Dermot Gately
- **Year**: 1999
- **Venue**: Transportation Research Part A Policy and Practice
- **Citations**: 623 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/s0965-8564(98)00026-3
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [51]

#### P056 — Digital platforms and institutional voids in developing countries: The case of ride-hailing markets
- **Authors**: Richard Heeks; Juan Erasmo Gomez-Morantes; Mark Graham et al.
- **Year**: 2021
- **Venue**: World Development
- **Citations**: 194 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.worlddev.2021.105528
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P057 — The geography of car ownership in Mexico City: a joint model of households’ residential location and car ownership decisions
- **Authors**: Erick Guerra
- **Year**: 2015
- **Venue**: Journal of Transport Geography
- **Citations**: 113 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jtrangeo.2015.01.014
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.jtrangeo.2015.01.014)
- **Cited in document**: yes
- **Document reference**: [33]

#### P058 — Transitions into and out of Car Ownership among Low-Income Households in the United States
- **Authors**: Nicholas J. Klein; Rounaq Basu; Michael Smart
- **Year**: 2023
- **Venue**: Journal of Planning Education and Research
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1177/0739456x231163755
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1177/0739456x231163755)
- **Cited in document**: yes
- **Document reference**: [34]

#### P059 — Auto insurance affordability and the gap in car ownership: An analysis of transportation burden
- **Authors**: Tat Srisan; Paul M. Ong; Tierra S. Bills
- **Year**: 2026
- **Venue**: Transport Policy
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.tranpol.2026.104491
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.tranpol.2026.104491)
- **Cited in document**: yes
- **Document reference**: [35]


### C8 — Calidad de datos, procedencia y reproducibilidad

**Query**: `data provenance auditing reproducible research` · `data provenance reproducible research data quality ML pipelines` · `FAIR data reproducible scraping web data`

#### P060 — A Survey of Data Quality Requirements That Matter in ML Development Pipelines
- **Authors**: Maria Priestley; Fionntán O'Donnell; Elena Paslaru Bontas Simperl
- **Year**: 2023
- **Venue**: Journal of Data and Information Quality
- **Citations**: 157 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3592616
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [23]
- **Abstract analysis** (L2): Priestley, O'Donnell y Simperl (2023): taxonomía de requisitos de calidad que importan en pipelines ML; calidad, trazabilidad, reproducibilidad. Comparación: sostiene «procedencia como objeto de auditoría» [23]; PDF bloqueado (Cloudflare ACM), L2 por abstract. L2 leído.

#### P061 — Data Provenance in Security and Privacy
- **Authors**: Bofeng Pan; Natalia Stakhanova; Suprio Ray
- **Year**: 2023
- **Venue**: ACM Computing Surveys
- **Citations**: 130 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3593294
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [57]

#### P062 — Auditing Data Provenance in Text-Generation Models
- **Authors**: Congzheng Song; Vitaly Shmatikov
- **Year**: 2019
- **Venue**: ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)
- **Citations**: 345 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3292500.3330885
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [58]

#### P063 — SPADE: Support for Provenance Auditing in Distributed Environments
- **Authors**: Ashish Gehani; Dawood Tariq
- **Year**: 2012
- **Venue**: Lecture notes in computer science
- **Citations**: 337 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/978-3-642-35170-9_6
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/978-3-642-35170-9_6, 2026-12-03)
- **Cited in document**: no
- **Note**: Obra fundacional de auditoría de procedencia distribuida; no aparece en las 58 referencias del documento.

#### P064 — Supporting Better Insights of Data Science Pipelines with Fine-grained Provenance
- **Authors**: Adriane P. Chapman; Luca Lauro; Paolo Missier et al.
- **Year**: 2024
- **Venue**: ACM Transactions on Database Systems
- **Citations**: 36 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3644385
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P065 — Decision Provenance: Harnessing Data Flow for Accountable Systems
- **Authors**: Jatinder Singh; Jennifer Cobbe; Chris Norval
- **Year**: 2018
- **Venue**: IEEE Access
- **Citations**: 197 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1109/access.2018.2887201
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P066 — Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs
- **Authors**: Richard Hohensinner; Belgin Mutlu; Inti Gabriel Mendoza Estrada et al.
- **Year**: 2026
- **Venue**: arXiv
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://arxiv.org/abs/2601.14311
- **Layer**: L3
- **Source of metadata**: OpenAlex + arXiv:2601.14311 + PDF arXiv (L3)
- **Cited in document**: yes
- **Document reference**: [24]
- **Abstract analysis** (L3): Hohensinner et al. (2026): survey de procedencia/transparencia/trazabilidad (95 pubs; taxonomía; procedencia se pierde sin proceso activo; logging/watermarking; atribución y reproducibilidad; orientado a LLMs). Comparación: documento cita [24]; su foco LLM, informe aplica a datos raspados no-LLM; PDF arXiv completo (intro + conclusión). L3.

#### P067 — Data Isotopes for Data Provenance in DNNs
- **Authors**: Emily Wenger; Xiuyu Li; Ben Y. Zhao et al.
- **Year**: 2024
- **Venue**: Proceedings on Privacy Enhancing Technologies
- **Citations**: 24 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.56553/popets-2024-0024
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.56553/popets-2024-0024)
- **Cited in document**: yes
- **Document reference**: [25]

#### P068 — FAIR data pipeline: provenance-driven data management for traceable scientific workflows
- **Authors**: Sonia Mitchell; Andrew Lahiff; Nathan Cummings et al.
- **Year**: 2022
- **Venue**: Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences
- **Citations**: 63 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1098/rsta.2021.0300
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P069 — Securing Big Data Provenance for Auditors: The Big Data Provenance Black Box as Reliable Evidence
- **Authors**: Deniz A. Appelbaum
- **Year**: 2016
- **Venue**: Journal of Emerging Technologies in Accounting
- **Citations**: 132 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.2308/jeta-51473
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2308/jeta-51473, 2026-12-03)
- **Cited in document**: no
- **Note**: Procedencia como evidencia de auditoría; contraste directo con el «expediente de 15 artefactos»; no listada.

#### P070 — Machine Learning Pipelines: Provenance, Reproducibility and FAIR Data Principles
- **Authors**: Sheeba Samuel; Frank Löffler; Birgitta König‐Ries
- **Year**: 2021
- **Venue**: Lecture notes in computer science
- **Citations**: 65 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/978-3-030-80960-7_17
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P071 — A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning
- **Authors**: Markela Muça; Klodiana Bani; Amarildo Alla
- **Year**: 2026
- **Venue**: International Journal of Advanced Computer Science and Applications
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.14569/ijacsa.2026.0170845
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.14569/ijacsa.2026.0170845)
- **Cited in document**: yes
- **Document reference**: [26]


### C9 — Web scraping: ética y legalidad

**Query**: `web scraping research ethics legal` · `FAIR data reproducible scraping web data`

#### P072 — The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale
- **Authors**: Guilherme Penedo; Hynek Kydlíček; Loubna Ben Allal et al.
- **Year**: 2024
- **Venue**: neural information processing systems
- **Citations**: 2004 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.52202/079017-0970
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P073 — Web scraping for research: Legal, ethical, institutional, and scientific considerations
- **Authors**: Megan A. Brown; Andrew Gruen; Gabe Maldoff et al.
- **Year**: 2025
- **Venue**: Big Data & Society
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1177/20539517251381686
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [22]

#### P074 — Web Scraping or Web Crawling: State of Art, Techniques, Approaches and Application
- **Authors**: Moaiad Ahmad Khder
- **Year**: 2021
- **Venue**: International Journal of Advances in Soft Computing and its Applications
- **Citations**: 528 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.15849/ijasca.211128.11
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P075 — Legality and Ethics of Web Scraping
- **Authors**: Vlad Krotov; Leigh Johnson; Leiser Silva
- **Year**: 2020
- **Venue**: Communications of the Association for Information Systems
- **Citations**: 227 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.17705/1cais.04724
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [21]

#### P076 — Algorithmic thinking in the public interest: navigating technical, legal, and ethical hurdles to web scraping in the social sciences
- **Authors**: Alex Luscombe; Kevin Dick; Kevin Walby
- **Year**: 2021
- **Venue**: Quality & Quantity
- **Citations**: 118 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/s11135-021-01164-0
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P077 — The Ethics of Web Scraping In Research: A Review: Investigating the Boundaries, Legal Implications, and Societal Acceptance of Web Scraping As a Data Collection Method
- **Authors**: Iboro Akpan Essien; Ayobami Olwadamilola Adebayo; Afeez Ajani Afuwape et al.
- **Year**: 2023
- **Venue**: Journal of Frontiers in Multidisciplinary Research
- **Citations**: 23 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.54660/.jfmr.2023.4.1.529-538
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [27]

#### P078 — The Legality and Ethics of Web Scraping in Archaeology
- **Authors**: Jonathan Paige
- **Year**: 2024
- **Venue**: Advances in Archaeological Practice
- **Citations**: 8 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1017/aap.2023.42
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [28]


### C10 — Diferenciación de marca y heterogeneidad de precio

**Query**: `brand tier price heterogeneity automobiles` · `brand premium luxury vs economy used car pricing`

#### P079 — How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity and Marketing-Mix Response?
- **Authors**: Hannes Datta; Kusum L. Ailawadi; Harald J. van Heerde
- **Year**: 2017
- **Venue**: Journal of Marketing
- **Citations**: 421 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1509/jm.15.0340
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [52]

#### P080 — The Identity of Luxury Brands
- **Authors**: Klaus Heine
- **Year**: 2012
- **Venue**: DepositOnce
- **Citations**: 30 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://depositonce.tu-berlin.de/handle/11303/3419
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P081 — What drives brands’ price response metrics? An empirical examination of the Chinese packaged goods industry
- **Authors**: Bernadette J. van Ewijk; Els Gijsbrechts; Jan‐Benedict E.M. Steenkamp
- **Year**: 2021
- **Venue**: International Journal of Research in Marketing
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.ijresmar.2021.10.005
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no


## Recency distribution

| Year | In map (n=81) | In document bibliography (n=51) |
|---|---|---|
| 2026 | 7 | 0 |
| 2025 | 3 | 0 |
| 2024 | 9 | 0 |
| 2023 | 5 | 0 |
| 2022 | 3 | 0 |
| ≤2021 | 54 | 0 |
| unknown | 0 | 51 |

La distribución «In document bibliography» se calcula sobre los años explícitos en las 58 fichas de `Data/referencias.md` (las fichas sin año —fuentes institucionales— quedan en `unknown`). El mapa incluye 9 obras nuevas respecto a v3, tres de ellas L2 leídas por abstract.

## Venue distribution

| Venue | Count in map |
|---|---|
| Applied Economics | 3 |
| American Economic Review | 2 |
| arXiv | 2 |
| Journal of Industrial Economics | 2 |
| Lecture notes in computer science | 2 |
| RePEc: Research Papers in Economics | 2 |
| ACM Computing Surveys | 1 |
| ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) | 1 |
| ACM Transactions on Database Systems | 1 |
| Advances in Archaeological Practice | 1 |
| Advances in Economics Management and Political Sciences | 1 |
| Advances in intelligent systems and computing | 1 |
| AIS Electronic Library (AISeL) | 1 |
| arXiv:2503.03858 [q-fin.TR] | 1 |
| AStA Advances in Statistical Analysis | 1 |
| Big Data & Society | 1 |
| Communications of the ACM | 1 |
| Communications of the Association for Information Systems | 1 |
| Computers & Industrial Engineering | 1 |
| DepositOnce | 1 |
| Econometrica | 1 |
| Economica | 1 |
| Expert Systems with Applications | 1 |
| Federal Reserve Bank of New York Economic Policy Review | 1 |
| HAL | 1 |
| IEEE Access | 1 |
| IEEE International Conference on Big Data (BigData) | 1 |
| IEEE International Conference on Emergency Science and Information Technology (ICESIT) | 1 |
| International Journal of Advanced Computer Science and Applications | 1 |
| International Journal of Advances in Soft Computing and its Applications | 1 |
| International Journal of Computational and Experimental Science and Engineering | 1 |
| International Journal of Production Economics | 1 |
| International Journal of Research in Marketing | 1 |
| Island Studies Journal | 1 |
| Journal of Applied Econometrics | 1 |
| Journal of Business (reimpresión 1971, Harvard UP; OpenAlex indexa la reimpresión 1971) | 1 |
| Journal of Business Insight and Innovation | 1 |
| Journal of Data and Information Quality | 1 |
| Journal of Economic Theory | 1 |
| Journal of Economics & Management Strategy | 1 |
| Journal of Emerging Technologies in Accounting | 1 |
| Journal of Frontiers in Multidisciplinary Research | 1 |
| Journal of Management Information Systems | 1 |
| Journal of Marketing | 1 |
| Journal of Planning Education and Research | 1 |
| Journal of Retailing and Consumer Services | 1 |
| Journal of the European Economic Association | 1 |
| Journal of Transport Geography | 1 |
| Latin American Research Review | 1 |
| Lecture Notes in Networks and Systems (Springer) | 1 |
| Management Science | 1 |
| National Bureau of Economic Research | 1 |
| neural information processing systems | 1 |
| Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences | 1 |
| Physica A Statistical Mechanics and its Applications | 1 |
| Proceedings on Privacy Enhancing Technologies | 1 |
| Quality & Quantity | 1 |
| Quantitative Economics | 1 |
| Real Estate Economics | 1 |
| Review of Industrial Organization | 1 |
| Review of International Economics | 1 |
| Revista Foro Cubano | 1 |
| Selçuk Üniversitesi Sosyal Bilimler Enstitüsü Dergisi | 1 |
| SSRN Electronic Journal | 1 |
| Sustainability | 1 |
| TEM Journal | 1 |
| The Journal of Latin American and Caribbean Anthropology | 1 |
| The Quarterly Journal of Economics | 1 |
| The RAND Journal of Economics | 1 |
| Transport Policy | 1 |
| Transportation Research Part A Policy and Practice | 1 |
| World Development | 1 |
| World economic and financial surveys | 1 |
| World Electric Vehicle Journal | 1 |

## Likely missing important works

Criterios (uno o más): **(a)** top-5 por citas en un clúster directamente relevante para una afirmación portante del documento y **no listado** en las 58 referencias; **(b)** obra fundacional de un sub-área declarada central y no listada; **(c)** obra del mismo tema/sede publicada en los últimos 18 meses y no listada. Conteos OpenAlex al 2026-12-03. Semántica: «no listada» = **ausente de `Data/referencias.md`**, con independencia de que sea mencionada en prosa. **Se excluyen explícitamente [45]–[58]**: las catorce obras que v3 marcaba como ausentes ya fueron incorporadas por el documento y no se reportan aquí. Los ID `P###` remiten a las entradas de este mapa.

### P063 — SPADE: Support for Provenance Auditing in Distributed Environments
- **Cluster**: Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: (b) Obra fundacional de auditoría de procedencia distribuida (337 citas, top-5 de C8); el documento declaró «procedencia como objeto de auditoría» y cita Priestley [23], Hohensinner [24], Pan [57] y Song [58], pero no este antecedente. No listada.

### P074 — Web Scraping or Web Crawling: State of Art, Techniques, Approaches and Application
- **Cluster**: Web scraping: ética y legalidad
- **Why likely missing**: (a) 528 citas, top-5 de C9; revisión canónica de técnicas de scraping, directamente pertinente al pipeline de 8 portales. No listada.

### P065 — Decision Provenance: Harnessing Data Flow for Accountable Systems
- **Cluster**: Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: (a) 197 citas, top-5 de C8; trazabilidad para sistemas responsables, contraste natural con el expediente de 15 artefactos. No listada.

### P056 — Digital platforms and institutional voids in developing countries: The case of ride-hailing markets
- **Cluster**: Vehículos en países en desarrollo y propiedad
- **Why likely missing**: (a) 194 citas, top-5 de C7; plataformas digitales en países en desarrollo, marco para los marketplaces cubanos. No listada.

### P003 — Perfect Competition in Markets With Adverse Selection
- **Cluster**: Selección adversa y mercado de usados
- **Why likely missing**: (a) 172 citas, top-5 de C1; modelo canónico de competencia con selección adversa, contraparte teórica de la dispersión local. No listada.

### P038 — Price Setting in Online Markets: Does IT Click?
- **Cluster**: Dispersión de precios y marketplaces online
- **Why likely missing**: (a) 134 citas, top-5 de C4; documenta que precios de lista y transacción difieren, afirmación portante del documento. No listada.

### P069 — Securing Big Data Provenance for Auditors: The Big Data Provenance Black Box as Reliable Evidence
- **Cluster**: Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: (a) 132 citas en C8; procedencia como evidencia auditora, vecina directa del diferenciador declarado. No listada.

### P047 — Real Exchange Rates in the Developing Countries: Concepts and Measure- ment
- **Cluster**: Tipo de cambio informal/paralelo en economías duales
- **Why likely missing**: (a)/(b) 119 citas, top-5 de C6 y marco clásico de tipos de cambio en países en desarrollo; útil para matizar la elección de TRMI frente a tasa oficial. No listada.

### P076 — Algorithmic thinking in the public interest: navigating technical, legal, and ethical hurdles to web scraping in the social sciences
- **Cluster**: Web scraping: ética y legalidad
- **Why likely missing**: (a) 118 citas en C9; ética/legalidad del scraping en ciencias sociales, mismo eje que [21]/[22]. No listada.

### P006 — Trading dynamics in decentralized markets with adverse selection
- **Cluster**: Selección adversa y mercado de usados
- **Why likely missing**: (a) 102 citas en C1; dinámica de intercambio con asimetría, complemento de Gavazza [46]. No listada.

### P040 — Information, Search, and Price Dispersion
- **Cluster**: Dispersión de precios y marketplaces online
- **Why likely missing**: (a) 97 citas, top-5 de C4; revisión canónica de búsqueda y dispersión, marco de la dispersión dentro de celdas. No listada.

### P054 — The Road Ahead for Hybrid or Electric Vehicles in Developing Countries: Market Growth, Infrastructure, and Policy Needs
- **Cluster**: Vehículos en países en desarrollo y propiedad
- **Why likely missing**: (c) 2025, mismo tema (vehículos en países en desarrollo) y ventana de 18 meses; 48 citas. No listada.

### P024 — Machine learning for predicting used car resale prices using granular vehicle equipment information
- **Cluster**: Aprendizaje automático para precios de autos usados
- **Why likely missing**: (a) 38 citas, top-5 de C3; muestra que los atributos granulares mejoran la predicción, justo la variable ausente que el documento reporta como pérdida de muestra. No listada.

### P080 — The Identity of Luxury Brands
- **Cluster**: Diferenciación de marca y heterogeneidad de precio
- **Why likely missing**: (a) top-3 de C10 (31 citas); literatura de marcas de lujo, tras la cual el documento distingue tiers sin citar este marco. No listada.

### P042 — Online Price Dispersion Revisited: How Do Transaction Prices Differ from Listing Prices?
- **Cluster**: Dispersión de precios y marketplaces online
- **Why likely missing**: (a)/(b) evidencia directa de que la dispersión de anuncios triplica la de transacciones y tener determinantes distintos; ancla empírica de la salvedad «pedido ≠ transado». No listada.

### P081 — What drives brands’ price response metrics? An empirical examination of the Chinese packaged goods industry
- **Cluster**: Diferenciación de marca y heterogeneidad de precio
- **Why likely missing**: (a) 25 citas en C10; respuesta de precio por marca, complemento de Datta [52]. No listada.

### P045 — Island Transport, Car Ownership and Use: A Focus on Practices in Cuba, Malta, Mauritius and Singapore
- **Cluster**: Cuba: mercado automotor cubano y sector privado
- **Why likely missing**: (b) uno de los pocos trabajos indexados sobre propiedad/uso de autos en Cuba (20 citas); contexto insular, no hedónico. No listada.

### P011 — Durables and lemons: Private information and the market for cars
- **Cluster**: Selección adversa y mercado de usados
- **Why likely missing**: (c) 2026, *Quantitative Economics*, mismo tema que H2 y ventana de 18 meses; cuantifica la penalidad limón (12 % el primer año). No listada.

**Observación de cobertura.** Las búsquedas de control sobre Cuba (`Cuba used car hedonic price`, `Cuba car prices online listings`, `Cuba used vehicle price empirical`, `Cuba automotive market prices study`, `used car price Cuba marketplace data`) recuperan trabajos cubanos de economía, turismo, divisas, reformas y plataformas de intercambio —p. ej. Köhn y Siré 2022 (C5)— pero ningún estudio hedónico de precios de autos usados en Cuba. El único trabajo cubano de precios vehiculares indexado que se acerca es García Figal [53], sobre divisas, no automóviles. Literatura gris no indexada (repositorios, tesis, boletines) no puede descartarse con estas fuentes.

## Hypothesis checks (from plan)

### H1 — No hay trabajo hedónico empírico sobre autos usados en Cuba

**Observación (sin veredicto).** Los clústeres C2 (hedónico automotriz) y C3 (ML de precios) reúnen 19 y 11 obras respectivamente, de EE. UU., Europa, China, Emiratos Árabes Unidos, Turquía, Alemania, Dinamarca y Suiza —incluidas Griliches [45], Hulten [12], Prieto [54], Engers [55], Requena-Silvente [56], Du [9] y las nuevas entradas Prado, Koç-Kostak y Beer— y **ninguna estima precios de autos usados en Cuba**. Las cinco consultas de control dirigidas a Cuba devuelven trabajos sobre economía cubana, turismo, divisas, transporte insular y redes de intercambio online (C5), sin ningún modelo hedónico de precios automotor. La bibliografía del documento tampoco contiene tal obra: sus referencias cubanas son normativa [42], estadística [43], dato TRMI [44], divisas [29], [53], electromovilidad [30] y sector privado/propiedad [31]–[35]. **Salvedad de cobertura:** `websearch` caído (HTTP 402), Semantic Scholar 403, búsqueda limitada a OpenAlex + arXiv; no puede descartarse literatura gris cubana no indexada. La carga de la afirmación queda documentada, no resuelta por este mapa.

### H2 — La selección adversa documentada es consistente con la dispersión observada (sin prueba causal)

**Observación (sin veredicto).** C1 aporta los mecanismos: Akerlof [1] (base teórica), Gavazza [46] (heterogeneidad de calidad y ganancias del comercio), Emons-Sheldon [47] (evidencia «lemons»), Lewis [2], Peterson [3], Englmaier [4], Che [5], Wolf-Muhanna [6], Sultan [7], Tilles [8], Frota Neto [38], más Azevedo-Gottlieb, Camargo-Lester y Blundell et al. 2026 (penalidad limón del 12 % en el primer año, decreciente con la antigüedad). C4 aporta la dispersión: Bakos [48], Clay [49], Baylis-Perloff [50], Gorodnichenko et al., Baye et al., Etro [37], Holtz [36] y Zhao et al. 2015 (dispersión de anuncios 3× la de transacciones, con determinantes distintos). El panel cubano reporta dispersión dentro de celdas marca/modelo/año, rechaza «misma distribución» entre tiers (Kruskal-Wallis, p<0,001; §Resumen) y atribuye la pendiente positiva de antigüedad a selección hacia el subconjunto con kilometraje declarado (§71.2). **Límite:** no hay transacciones, ni calidad oculta observada, ni asignación aleatoria; los precios son pedidos (§71.4). La consistencia entre mecanismos y patrón observado es descriptiva; este mapa no establece causalidad ni cuantifica la penalidad en el mercado cubano.

### H3 — El uso de tasas de cambio informales está respaldado en economías bimonetarias

**Observación (sin veredicto).** C6 reúne la literatura de tipos paralelo/informal: Vidal Alejandro [29] (estimación con IA de la tasa paralela cubana), García Figal [53] (mercado informal cubano como libro de órdenes, scraping de elTOQUE), Ávila Castellanos [32], Ritter [31], y los marcos generales de Edwards (1989), Coudert-Couharde (2009), Johnston et al. (1999), el sistema de tipos duales/múltiples y *Parallel Currency Markets in Developing Countries* (FMI, 1990). El conjunto documenta que la tasa informal es medible, volátil y preferible a la oficial para valorar operaciones que ocurren en divisa informal, y que la elección de tasa modifica los resultados convertidos; **no postula una «tasa representativa informal» universal**. El documento adopta la TRMI diaria de elTOQUE [44] con convención fija de 930 CUP/USD al 18/11/2026 (§23, §71.4), conserva la serie diaria como referencia histórica y excluye la tasa oficial (§52). **Límite:** este mapa no verifica si la convención 930 reproduce la serie que emplea la literatura; esa comprobación pertenece a las pasadas E3/V3.

## Sources used

- **WebSearch**: 25 consultas del preset Standard preparadas; herramienta **fallida** con HTTP 402 al ejecutarla el 2026-12-03 (mismo fallo que v3). **0 resultados**. Se registra el fallo y se activa el fallback; no se inventan resultados de búsqueda web.
- **Semantic Scholar API**: **403 Forbidden** (reintento único el 2026-12-03). 0 resultados; sin API key.
- **OpenAlex API** (`https://api.openalex.org/works`): 25 consultas de descubrimiento (`search=…&per_page=8&select=…`, 200 filas), 5 consultas de control para H1 (50 filas), 8 re-consultas por título exacto y 4 búsquedas complementarias/abstracts. `cited_by_count` consultado el **2026-12-03** para las obras recuperadas; las demás conservan el conteo de v3 (2026-12-02), marcado en `Source of metadata`. `abstract_inverted_index` usado para los tres L2 nuevos. Sin límite de tasa activado.
- **arXiv API** (`export.arxiv.org/api/query`): consultas de control sobre `used car price`, `used car`+`hedonic`, `Cuba`+`exchange rate` y `vehicle prices`+`Cuba`; no aportaron papers nuevos relevantes. Se reutilizan los PDFs L3 de v3 (Hulten, García Figal [53], Hohensinner [24]) sin re-descarga.
- **Bibliografía del documento**: `Data/referencias.md` (58 entradas [1]–[58]; 35 citadas en prosa / 23 sólo listadas según la cabecera del archivo) e `INFORME_TECNICO.md` §70, §71.6 y §71.7. Es la fuente de `Cited in document` y `Document reference`.
- **Mapa anterior**: `reviews/corpus-diploma-2026-12-02-v3.e2-literature.md` (72 papers) como pool de partida; todos los metadatos y las calas L2/L3 se conservan y se actualizan contra las 58 referencias y los conteos v4.
- **Graceful failure / cobertura**: `L1 = %d ≥ 25` (50 %% del objetivo Standard), por lo que **no se marca `degraded: true`**; pero la cobertura depende de OpenAlex + arXiv + la bibliografía propia del documento, sin búsqueda semántica web ni Semantic Scholar. La literatura gris cubana no indexada no puede descartarse (H1).

## Apéndice D — Inventario de artefactos


# Artifact Inventory

Inventario E3 del corpus `corpus-diploma-2026-12-03-v4` (corpus total; diez documentos versionados: `INFORME_TECNICO.md`, `README.md`, `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/referencias.md` y el bloque de mapas/panel declarado). Las citas a secciones se numeran con el esquema propio del documento auditado; no hay paginación explícita en el Markdown: `p. s/n` significa «página no especificada». No se inventan IDs de afirmación; los `Cnnn` en *Claims supported* proceden del extractor E1 existente y son preliminares.

No se clonó nada nuevo: el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba` se inspeccionó sin alterar código ni datos fuente. No se modificaron artefactos fuente; `db_chunks verify` es de solo lectura y `test_smoke_pipeline` solo compila/lee (salvo cachés `__pycache__` ignoradas).

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba
- **Clone status**: success (checkout local existente; HEAD `806dac4fb299c20255f17161e3d07589253ec509`)
- **Languages**: Python: **41.086 LOC** en archivos `.py` versionados (135 archivos; incluye código vendorizado bajo `Auxiliares/herramientas/integraciones/`); Python propio fuera de esa integración vendorizada: **~11.3k LOC**; pipeline `Data/analisis_rentabilidad`: **~1.04k LOC**. Markdown: **56.681 LOC** versionados (242 archivos; incluye `docs/` generados y copias y `reviews/`). HTML: **76.373 LOC** versionados. Otros lenguajes versionados: Shell **341**, SQL **48**, JavaScript **799**, JAVA **1.240**. Conteos obtenidos con `git ls-files`; no se cuentan datos binarios ni `.venv*`, `.playground`, `site`, cachés ni archivos no versionados. No se afirma que el conteo total de Markdown sea código ejecutable.
- **Commits**: 310 (en HEAD; el informe de la pasada anterior registraba 299 en `1e17e7e691f19e4b356951b08a8c063fb744ca95`)
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com> (único autor; sin segundo correo; no se infiere un correo personal)
- **First commit**: 2026-11-17
- **Last commit**: 2026-12-03 (HEAD `806dac4`, «cerrar B/C: glosario, captions, marcas_cuba, gaceta65, Resolucion 14, PYTHONHASHSEED, lockfile, snapshot semanal, mkdocs --strict»)
- **Default branch**: main
- **Git LFS**: activo; `.gitattributes` marca `*.sqlite`, `*.sqlite-wal`, `*.sqlite-shm`, `Data/Revolico/chunks/*.bin` y `Data/Revolico/pipeline_chunks/*.bin`. `git lfs ls-files` devuelve **157** objetos. `db_chunks verify Data/Revolico/chunks/MANIFEST.json` → `verificación: OK (82 chunks)`.

## Structure

```tree
El precio de moverse en Cuba/
├── Anexos/                         # investigación cambios/combustible
├── Auxiliares/
│   ├── .venv-py/                   # entorno local ignorado
│   ├── cache/                      # caché ignorada
│   ├── herramientas/               # scrapers, pipeline, tests, integraciones
│   └── Repositorios Referencias/   # repos externos ignorados
├── Copias/                         # referencias excluidas y no versionadas
├── Data/
│   ├── analisis_rentabilidad/      # config, scripts, SQL, Parquet, outputs, docs
│   ├── catalogos_concesionarios/   # 11 concesionarios + 8 marketplaces
│   ├── fuentes-oficiales/ONEI/     # 12 anuarios y series
│   ├── integraciones/              # Telegram/WhatsApp
│   ├── mapas/                      # SQLite, CSV, HTML offline
│   ├── Revolico/                   # BD viva, chunks LFS, pipeline_chunks
│   └── referencias.md              # 58 referencias
├── docs/                           # MkDocs generado y versionado
├── Hombros/                        # corpus documental externo
├── reviews/                        # auditorías y expedientes
├── site/                           # salida MkDocs ignorada
├── .gitattributes / .gitignore
├── INFORME_TECNICO.md / .pdf
├── LICENSE / README.md / requirements.txt / mkdocs.yml
└── remote origin → repo_url
```

## Entry points

Solo se citan puntos de entrada relevantes; el repositorio contiene muchos scrapers adicionales. `Args documented` significa documentación de CLI en docstring, ayuda `argparse`, README o informe; no implica cobertura semántica de cada flag. `main.py`, `__main__.py`, `run.py`, `experiment*.py`, `Makefile` y `justfile` propios no se detectan en el núcleo; el único `cli.py` detectado es vendorizado (`Auxiliares/herramientas/integraciones/telegram/telegraphite/cli.py`).

| Path | LOC | Args documented | Notes |
|---|---:|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 65 | no CLI; `PROYECTO_SEED` interno | Orquestador. `SEED=20261127`, setea `random`/`numpy`, ejecuta `01_ingest`, `02_clean`, `03_eda`, `03b_baselines`, `03c_comparaciones`, `04_stats`, `05_benchmark`, luego `actualizar_numeros.py`, `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py`, `generar_artefactos_repro.py`. Fija `PYTHONHASHSEED=20261127` para los subprocess. Comando documentado `Auxiliares/.venv-py/bin/python .../run_all.py`. |
| `Data/analisis_rentabilidad/scripts/01_ingest.py` | 409 | no CLI | Ingesta Revolico + concesionarios + marketplaces; reconstruye `revolico.sqlite` desde `REVOLICO_CHUNKS` si falta; escribe `listings_raw.parquet` y `descartes_marketplaces.csv`. |
| `Data/analisis_rentabilidad/scripts/02_clean.py` | 57 | no CLI | Limpieza, derivadas y deduplicación; escribe `listings_clean.parquet` y `rechazos.csv`. |
| `Data/analisis_rentabilidad/scripts/03_eda.py` | 80 | no CLI | KPIs, `kpis.csv`, `kpis_canal.csv`, seis Plotly HTML; `main()`. |
| `Data/analisis_rentabilidad/scripts/03b_baselines.py` | 44 | no CLI | Líneas base mediana global/mediana por marca y MAE; `baselines.csv`. |
| `Data/analisis_rentabilidad/scripts/03c_comparaciones.py` | 67 | no CLI; `PROYECTO_SEED` env | Kruskal-Wallis, bootstrap 2.000 réplicas, Welch; `comparaciones.csv`, `tests.csv`; semilla default `20261127`. |
| `Data/analisis_rentabilidad/scripts/04_stats.py` | 141 | no CLI | OLS log-precio principal/completo, VIF, KW; `modelo_muestra`, `modelo_depreciacion`, `vif`, `tests`, `modelo_resumen`. |
| `Data/analisis_rentabilidad/scripts/05_benchmark.py` | 67 | no CLI | Benchmarks `n≥2`, infravalorados, importación, gap usado/nuevo; `benchmark*.csv`, `infravalorados.csv`, etc. |
| `Data/analisis_rentabilidad/config.py` | 110 | no CLI | Rutas, fuentes, `CURRENT_YEAR=2026`, `YEAR_MIN/YEAR_MAX`, umbrales, tiers, aliases, `FX`, `FX_NOTE`, chunks; TRMI 930 CUP/USD, EUR 1000/930, MLC 845,35/930, USD 1. |
| `Auxiliares/herramientas/scrape_revolico_pipeline.py` | 610 | sí (`Uso`, `--max-pages`, `--downloaders`, `--processors`, `--batch-size`, `--max-en-vuelo`, `--skip-unchanged`, `--solo-colas`, `--solo-descubrimiento`, `--descubrir`, etc.) | Tres etapas concurrentes con colas persistentes; `pipeline.sqlite`; commit cada `--batch-size` (default 25); snapshot `Data/Revolico/snapshots/ultimo.json`. |
| `Auxiliares/herramientas/scrape_revolico.py` | 308 | sí (`--max-page`, `--workers`, `--no-pages`) | Scraper incremental Revolico; sesiones curl_cffi; `revolico.sqlite`. |
| `Auxiliares/herramientas/scrape_marketplaces.py` | 497 | sí (`--sites`, `--delay`, `--workers`, `--revolico`) | Ocho marketplaces; BDs separadas; recupera precios/títulos; `descartes_marketplaces.csv`. |
| `Auxiliares/herramientas/scrape_concesionarios.py` | 411 | sí (`--shops`, `--delay`) | Scraper de concesionarios; adaptadores por dominio; render Playwright opcional. |
| `Auxiliares/herramientas/limpiar_revolico.py` | 214 | no CLI documentado en esta tabla | Clasificación `clasificar`, `clasificar_enlace`, `EXCLUDE_IDS`, temporal `FECHA_MINIMA`, reconstrucción `autos`/`revision`; sin borrar originales. |
| `Auxiliares/herramientas/db_chunks.py` | 147 | sí (`split`, `verify`, `assemble`, `source`, `dest`, `mb`, `manifest`, `target`, `--force`) | Subcomandos argparse: `split ORIGEN DESTINO_CHUNKS [MB]`, `assemble MANIFEST.json DESTINO [--force]`, `verify MANIFEST.json`; SHA-256 y verificación antes de escribir; no sobrescribe sin `--force`. |
| `Auxiliares/herramientas/exportar_parquet_compacto.py` | 146 | sí (`--db`, `--salida`, `--tablas`) | Exporta las tablas pedidas a Parquet particionado `year/month`, Zstandard, `MANIFEST.json` SHA-256; excluye la tabla `telefonos` y las columnas `contact_info`/`seller_name` (F-V9-007). |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | sí (`--solo-si-cambia`, `--salida`) | Panel autocontenido `Data/dashboard.html`, vanilla JS+SVG, sin CDN; recomputa solo si cambia. |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 261 | no CLI documentado | Genera `docs/`, copia gráficos y panel, actualiza navegación; `mkdocs build --strict` validado. |
| `Auxiliares/herramientas/actualizar_numeros.py` | 192 | sí (`--check`) | Actualiza marcadores `<!-- kpi:clave -->` desde CSV/BD; prueba `probar_actualizar_numeros.py`. |
| `Auxiliares/herramientas/generar_artefactos_repro.py` | 133 | no CLI | Genera `VERSIONES.json` (python real del entorno, `pip freeze`, commit, fuentes) y alimenta manifiesto/watermarks. |
| `Auxiliares/herramientas/snapshot_semanal.py` | 72 | no CLI (uso: `python snapshot_semanal.py`) | **Nuevo en v4** (commit `806dac4`). Escribe `Data/snapshots/YYYY-Www/SNAPSHOT.json` + `Data/snapshots/LATEST.json`; inmutable (no sobrescribe); guarda huellas SHA-256 de la copia compacta, KPIs, tests, watermarks y referencias; el snapshot Parquet íntegro sigue pendiente. |
| `Auxiliares/herramientas/actualizar_informe.py` | 416 | sí (`--inicializar`, `--regenerar`) | Registro de altas `<!-- REGISTRO_ALTAS -->` y regeneración PDF. |
| `Auxiliares/herramientas/test_smoke_pipeline.py` | 69 | sí (comando en docstring) | Prueba de humo; compila los scripts de `Data/analisis_rentabilidad/scripts/` + `actualizar_numeros` (9 en total), exige artefactos, lee CSV, verifica comando único/semilla. **Ejecutada aquí: 4 pruebas superadas.** |
| `Auxiliares/herramientas/test_dashboard.py` | 92 | no CLI | Panel. |
| `Auxiliares/herramientas/test_modelo.py` | 84 | no CLI | Esquema/coherencia `modelo_muestra.csv`. |
| `Auxiliares/herramientas/test_parquet_compacto.py` | 95 | no CLI | Parquet compacto; ahora verifica la exclusión de contacto. |
| `Data/_state/run_step.sh` | no contado aquí | shell `run_step.sh <job> <comando>` | `flock`, timeout, estado atómico, heartbeat; wrappers `job_*.sh`. No `Makefile` ni `justfile`. |

## Versioned artifacts

Expediente vigente del audit: `reviews/informe-tecnico-2026-11-27-iter3.*` — **15 archivos** según `git ls-files` (narrativo `iter3.md`, `forensic.md`, plan, E1, E2, E3, V1, V2, V3, V4, V5, V6, V7, V8, V9 = 15). La sección §69 del `INFORME_TECNICO.md` lo llama «expediente de auditoría con 15 artefactos». Iteración posterior del mismo expediente: `reviews/informe-tecnico-2026-11-28-iter4.*`, mismo formato de 15 artefactos.

- **Nuevos artefactos versionados por las Fases B/C del v4**: `Data/analisis_rentabilidad/GLOSARIO.md` (glosario de términos), `Data/analisis_rentabilidad/marcas_cuba.md` (tabla de marcas por tier generada desde `config.py`; antes reportado como *missing artifact* en la pasada anterior), `Data/analisis_rentabilidad/requirements.lock.json` (lockfile del entorno real), `Data/snapshots/LATEST.json`, `Data/snapshots/2026-W49/SNAPSHOT.json`, `Auxiliares/herramientas/snapshot_semanal.py`.
- **Artefactos de pipeline versionados**: `Data/analisis_rentabilidad/VERSIONES.json`, `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`, `Data/_state/watermarks.json`, `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`, `Data/analisis_rentabilidad/data/compacto/**` (Parquet).

**Estado del expediente**: con la generación de `marcas_cuba.md` desde `config.py` (Fase B, commit `806dac4`), el *missing artifact* señalado en la pasada anterior queda **resuelto**: el archivo existe versionado y la remisión «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`» queda con soporte material. El resto de huecos declarados en la pasada anterior (snapshot semanal Parquet íntegro, corpus completo de gacetas, Resolución 14 como fuente consolidada) permanecen abiertos o pendientes según su estado declarado.

## Reproducibility & state files

- `Data/analisis_rentabilidad/VERSIONES.json`: `generado_utc` `2026-12-03T14:53:21.488503+00:00`; `commit` `0fe0df6168db1101cc2651799c039dcce01c3ab9`; `commit_resultados` `1e17e7e` + nota («Commit con el estado de datos y códigos que produjo las cifras vigentes (27/11/2026)…»); `python` `3.14.10`; `dependencias` (61 paquetes con versiones concretas); `config_sha256` `e688acdff4a87852fb6d5a894eed1bda65f4ba654614f7acc8476c149b11b514`; `fuentes` con sha256/bytes.
- Coherencia verificada: `Data/_state/watermarks.json` repite los sha256 de `listings_clean`, `revolico_chunks`, `kpis` y `benchmark` presentes en `VERSIONES.json` ✓; `manifiesto_ejecucion.jsonl` (1 línea: `fecha 2026-11-28`, `commit`, `python`, `comando`, `scripts_sha256`, `entradas`, `salidas`) coincide con los mismos sha256 en `VERSIONES.json` (kpis/benchmark/listings_clean) ✓. `requirements.lock.json` congela el entorno real y coincide con la lista de dependencias de `VERSIONES.json` (versiones concretas; `requirements.txt` usa series menores `~=`).
- `Data/analisis_rentabilidad/outputs/VERSIONES.json` y `outputs/manifiesto_ejecucion.jsonl`: copias locales (no versionadas, `outputs/` gitignored) con formato previo (`fecha 2026-11-28`, `commit 6c6aa6c`, `python "3.14"`, `config_hash "verificado en MANIFEST.json"`; manifiesto: `{"fecha":"2026-11-28","comando":"run_all.py","salida":"outputs/tables","estado":"ok"}`). No son fuente.
- `Data/_state/watermarks.json`: 4 entradas (`listings_clean`, `revolico_chunks`, `kpis`, `benchmark`) con `sha256`, `bytes`, `actualizado_utc`.
- `Data/snapshots/`: `LATEST.json` → `Data/snapshots/2026-W49/SNAPSHOT.json`; `SNAPSHOT.json` (semana `2026-W49`, `generado_utc 2026-12-03T15:01:31`, tipo «huellas + punteros (no copia Parquet completa)», fuentes: compacto_manifiesto/kpis/tests/watermarks/referencias; nota: «El snapshot Parquet inmutable completo sigue pendiente; ver Data/AUTOMATIZACION.md §5.»).

## Privacy & compacto

- `Auxiliares/herramientas/exportar_parquet_compacto.py` (F-V9-007, commit `1d75744`): la tabla `telefonos` **no se exporta** a la copia compacta publicada; vive solo en `revolico.sqlite` privado. Columnas excluidas: `contact_info`, `seller_name` (tablas `anuncios` y `autos`).
- `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`: tablas `anuncios` (10.694 filas/exportadas, 2 particiones), `autos` (1.289, 2), `revision` (19.193, 2), `price_history` (716, 1), `imagenes` (24.778, 1); sin tabla `telefonos`.
- Commit `1d75744` («F-V9-007: excluir datos de contacto de la copia compacta versionada») eliminó del versionado `Data/analisis_rentabilidad/data/compacto/telefonos/year=sin_fecha/month=sin_fecha/parte-000.parquet`.
- Commits previos que tocaron `telefonos`/`contact_info` permanecen en la historia (`git log -S` recupera los caminos); no se detectó reescritura de historial (`filter-repo`/BFG) ni purgado que elimine esas entradas.

## Space & chunks

- Espacio del checkout: `du -sh .` ≈ **6.2 GB** (excluyendo `.git`); `.git` ≈ **4.6 GB**.
- `Data/Revolico/`: ≈ **4.0 GB**. `revolico.sqlite` 927,465,472 B (~885 MiB; `anuncios=10.694`, `autos=1.289`), `pipeline.sqlite` 1,010,130,944 B (~963 MiB), `chunks/` ≈ **811 MB** (82 `.bin` + `MANIFEST.json` + `README`; `chunk_size=10.485.760`, `chunk_count=82`, `source_size=849.465.344`), `pipeline_chunks/` ≈ **518 MB** (52 `.bin` + `MANIFEST.json`).
- Git LFS: 157 objetos; decisión de conservación (commit `59138a5`): conservar el snapshot verificado de 82 chunks; no regenerar mientras la extracción esté detenida; si se reanuda, publicar snapshot nuevo.

## Comparison with v3

- **Commits**: 299 → **310**; primer commit `2026-11-17` (sin cambio); último commit `2026-12-02` → `2026-12-03` (HEAD `806dac4`); único autor.
- **Lenguajes**: Python 134 → **135** archivos (41,014 → **41,086 LOC**); Markdown 224 → **242** archivos (48,735 → **56,681 LOC**; crece por Fases B/D: glosario, captions, docs, referencias 44→58).
- **Artefactos versionados nuevos**: `GLOSARIO.md`, `marcas_cuba.md`, `requirements.lock.json`, `Data/snapshots/{LATEST.json,2026-W49/SNAPSHOT.json}`, `Auxiliares/herramientas/snapshot_semanal.py`; `mkdocs build --strict` OK; `marcas_cuba.md` deja de ser *missing*.
- **Fase E**: contacto (`telefonos`, `contact_info`, `seller_name`) excluido de la copia compacta versionada (commit `1d75744`, F-V9-007); 13 carpetas `Data/Revolico/revolico_parts_*` borradas (92 archivos versionados, commit `8b3db12`).
- **Fase B/C**: glosario, captions, `marcas_cuba.md`, `gaceta65`, Resolución 14, `PYTHONHASHSEED`, lockfile, snapshot semanal, `mkdocs build --strict` OK.
- **Fase D**: referencias 44 → 58 ([45]–[58]); citas en prosa 21 → 35.
- **Fase A**: correcciones numéricas (KW `n=1.248`, Welch, `hp=76`/`mileage_km=593`, siete regresores, umbral 30, anomalías p1–99, infravalorados).
- **Estado de huecos**: el *missing artifact* de `marcas_cuba.md` queda resuelto; el snapshot semanal Parquet íntegro queda pendiente; el corpus completo de gacetas y la Resolución 14 como fuente consolidada permanecen como quedan declarados.

## Apéndice E — Criterios por nivel aplicados

# Level criteria — calibration tables

Tables consumed by V2, V4, V5, V6, and V9 to calibrate their findings
by academic level (diploma / master / phd / paper). When an evaluator
emits a finding that anchors to a level-criterion, it cites the path
(e.g., `V2.statistical_tests.diploma`) in the finding's metadata
line. The final report reproduces the consulted sub-sections in
Appendix E.

Levels:

- `diploma` — undergraduate final-year thesis (Trabajo de Diploma, BSc thesis).
- `master` — Master's thesis (MSc/MA).
- `phd` — Doctoral dissertation (PhD).
- `paper` — submitted/published research paper at a peer-reviewed venue.

Criteria are descriptive standards drawn from community norms.
Evaluators report observations against them; they never instruct the
document to meet them.

---

## V2 — Methodology

### V2.baselines

| Level | Criterion |
|---|---|
| diploma | ≥1 baseline; may be trivial (random / mean predictor / simplest model). |
| master | ≥2 baselines, one of which corresponds to a SOTA-adjacent approach in the field. |
| phd | ≥3 baselines, at least one of which is the explicit SOTA at submission time. |
| paper | ≥3 baselines including explicit SOTA; venue-typical ablations expected (component-by-component). |

### V2.ablations

| Level | Criterion |
|---|---|
| diploma | Implicit ablations acceptable (e.g., comparing two configurations of own system). |
| master | Explicit ablation of at least one component. |
| phd | Ablation of each major component declared as a contribution. |
| paper | Ablation per component + sensitivity analysis of key hyperparameters. |

### V2.statistical_tests

| Level | Criterion |
|---|---|
| diploma | Recommended for paired comparisons; not required. Reporting std-dev across trials suffices. |
| master | Expected for paired comparisons (Wilcoxon signed-rank, sign test, t-test on differences, bootstrap CI). |
| phd | Required for all comparative claims. Correction for multiple comparisons when applicable. |
| paper | Required + correction for multiple comparisons + effect-size reporting (Cohen's d, Cliff's delta, etc.). |

### V2.sample_size

| Level | Criterion |
|---|---|
| diploma | ≥10 independent trials per configuration; ≥5 datasets/instances. |
| master | ≥20 trials; ≥10 datasets/instances. |
| phd | ≥30 trials + power analysis for primary claims; ≥20 datasets/instances when applicable. |
| paper | ≥30 trials + power + seeds reported; dataset count justified against venue norms. |

### V2.threats_to_validity

| Level | Criterion |
|---|---|
| diploma | Implicit threats acknowledged in discussion. |
| master | Brief dedicated subsection on threats / limitations. |
| phd | Dedicated section addressing internal, external, construct, and statistical conclusion validity. |
| paper | Dedicated section + explicit mitigations + replicability statement. |

### V2.reproducibility_protocol

| Level | Criterion |
|---|---|
| diploma | Protocol describable (datasets, splits, metrics named). |
| master | Protocol fully described + seeds mentioned + code referenced. |
| phd | Protocol + seeds + environment + dataset versions + code DOI/commit pinned. |
| paper | All of phd + reproducibility checklist (NeurIPS-style or venue-specific). |

---

## V4 — Novelty

### V4.differentiation_from_prior_art

| Level | Criterion |
|---|---|
| diploma | Differentiator named at least once in the document, even informally. |
| master | Differentiator articulated with at least one explicit comparison paragraph to one closest prior work. |
| phd | Differentiator articulated against ≥3 closest prior works; conceptual contribution distinct from incremental engineering. |
| paper | Differentiator articulated + venue-aligned (matches the kind of contribution the venue rewards: theory / system / empirical study). |

### V4.scope_of_novelty_claim

| Level | Criterion |
|---|---|
| diploma | Local novelty acceptable ("first integration of X+Y in this context", "first application to Z"). |
| master | Component novelty + integration novelty: one of the two should be substantive. |
| phd | Genuine novelty on at least one axis: problem formulation, method, or experimental insight. |
| paper | Novelty must clear the bar of the venue's typical contribution profile. |

### V4.prior_art_engagement

| Level | Criterion |
|---|---|
| diploma | Closest prior works cited and briefly contrasted. |
| master | Closest prior works cited, contrasted, and discussed in their own subsection. |
| phd | All closest prior works engaged with substantively (methods, results, limitations of each). |
| paper | Full engagement + venue-appropriate related-work survey. |

---

## V5 — State of the Art

### V5.coverage_breadth

| Level | Criterion |
|---|---|
| diploma | The main cluster of work surrounding the thesis topic is covered (10–25 papers). |
| master | Main + adjacent clusters covered (25–60 papers). |
| phd | Main + adjacent + boundary clusters covered (60–150+ papers). |
| paper | Venue-aligned: NeurIPS/ICML/ACL-class survey of the directly-relevant literature; orthogonal areas referenced. |

### V5.recency

| Level | Criterion |
|---|---|
| diploma | At least 30% of citations from the last 5 years. |
| master | At least 40% from the last 5 years; foundational classics balanced. |
| phd | At least 50% from the last 5 years; tracking of last 12-18 months of arXiv preprints expected. |
| paper | At least 60% from the last 3 years; explicit engagement with venue-recent prior work (last 1–2 cycles). |

### V5.citation_weight

| Level | Criterion |
|---|---|
| diploma | Load-bearing claims must cite at least one source per claim. |
| master | Load-bearing claims cite source + author named in body at first mention. |
| phd | Citation weight calibrated: foundational classics in introduction, recent works in related-work, peer SOTA in experimental comparison. |
| paper | All cited works' role in the argument must be clear (foundational vs comparison vs replicated vs disputed). |

### V5.missing_important_work

| Level | Criterion |
|---|---|
| diploma | Tolerable to miss minor recent works; the top-3 most-cited of the cluster expected. |
| master | Top-5 most-cited of each adjacent cluster expected. |
| phd | Top-10 most-cited of each cluster + last 12-month preprints expected. |
| paper | No top-tier cluster-paper should be absent; gap-spot checks against Semantic Scholar / OpenAlex expected. |

---

## V6 — Reproducibility

### V6.documentation

| Level | Criterion |
|---|---|
| diploma | README naming the project + how to run the main experiment. |
| master | README + dependencies list + brief usage examples. |
| phd | README + dependencies pinned + script-to-table mapping + environment description. |
| paper | All of phd + reproducibility statement aligned with venue norms. |

### V6.environment

| Level | Criterion |
|---|---|
| diploma | Dependencies file present (requirements.txt / pyproject.toml / environment.yml) even if loosely versioned. |
| master | Dependencies pinned to minor versions. |
| phd | Dependencies fully pinned + lockfile + Python/R version declared. |
| paper | Dependencies pinned + lockfile + Dockerfile or equivalent environment freeze. |

### V6.determinism

| Level | Criterion |
|---|---|
| diploma | Seeds mentioned in document; presence in code optional. |
| master | Seeds declared in code and in document, consistent. |
| phd | Seeds + deterministic execution flag (where framework supports) + GPU-determinism note when applicable. |
| paper | All of phd + verified bit-reproducibility of at least one headline result. |

### V6.entry_points

| Level | Criterion |
|---|---|
| diploma | At least one entry-point script identifiable from documentation or filename. |
| master | Entry points documented with arguments. |
| phd | Entry points + one-command reproduction (Makefile / justfile / shell script). |
| paper | All of phd + a single command produces all reported tables and figures. |

### V6.tests

| Level | Criterion |
|---|---|
| diploma | Tests not required. |
| master | At least smoke tests of the central component. |
| phd | Unit tests + at least one integration test of the experimental pipeline. |
| paper | Tests + CI configured if repo is public. |

### V6.data_availability

| Level | Criterion |
|---|---|
| diploma | Datasets named with source. |
| master | Datasets named + access path documented (URL / DOI / "available on request"). |
| phd | Datasets named + access path + version pinned + license documented. |
| paper | All of phd + venue-specific data statement. |

---

## V9 — Ethics and Declarations

### V9.ai_use_declaration

| Level | Criterion |
|---|---|
| diploma | Declaration of generative-AI use in research and writing recommended if any AI tools were used. |
| master | Declaration expected; should name tools, phases (research, drafting, code generation, translation), and supervision protocol. |
| phd | Declaration expected and complete; sections of the document where AI assistance was significant identified. |
| paper | Declaration expected and aligned with venue policy (NeurIPS, ICML, ACL, Nature, etc. have specific requirements). |

### V9.data_ethics

| Level | Criterion |
|---|---|
| diploma | When human subjects involved, consent statement mentioned. |
| master | Consent + IRB/ethics-committee approval named when applicable. |
| phd | Full statement on human subjects, consent, anonymisation, data governance, IRB approval where applicable. |
| paper | All of phd + venue-specific data ethics review (e.g., NeurIPS broader-impact). |

### V9.coi_statement

| Level | Criterion |
|---|---|
| diploma | Not required. |
| master | Not required; tutor/advisor relationship implicit. |
| phd | Tutors/advisors + sponsors declared. |
| paper | Full COI statement aligned with venue policy. |

### V9.dual_use

| Level | Criterion |
|---|---|
| diploma | Not required unless topic is clearly dual-use sensitive (LLMs, surveillance ML, biosec, autonomous weapons). |
| master | Discussion encouraged for dual-use-relevant topics. |
| phd | Dual-use / societal-impact discussion expected for relevant topics. |
| paper | Venue-aligned: NeurIPS broader-impact statement; ACL ethics statement; etc. |

### V9.data_availability_statement

| Level | Criterion |
|---|---|
| diploma | Not required as a formal statement; data sources mentioned in methodology. |
| master | Brief statement: where the data lives, how to obtain. |
| phd | Formal "Data availability" statement: location, version, license, access conditions. |
| paper | Formal statement aligned with venue requirements. |

### V9.code_availability_statement

| Level | Criterion |
|---|---|
| diploma | Repo URL printed somewhere in the document if code exists. |
| master | "Code available at" statement with URL and brief description. |
| phd | Formal "Code availability" statement: repo URL + commit/tag/DOI pinned to the version that produced the reported results. |
| paper | Formal statement + Zenodo DOI or equivalent permanent identifier when venue requires. |
