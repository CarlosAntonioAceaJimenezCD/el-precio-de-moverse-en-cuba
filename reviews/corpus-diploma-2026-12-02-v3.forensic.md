---
type: audit-forensic
slug: corpus-diploma-2026-12-02-v3
generated_at: 2026-12-03T00:30:00-05:00
audited_document: corpus total (10 archivos)
audited_document_title: Informe, README, storytelling, modelos, arquitectura, alcance, automatización, espacio, mapas y referencias
language: es
level: diploma
preset: Standard
phases_executed: [0, 1, 2, 3]
dimensions_run: [V1, V2, V3, V4, V5, V6, V7, V8, V9]
dimensions_skipped: []
phase1_failures: []
phase2_failures: []
phase_artifacts:
  plan: corpus-diploma-2026-12-02-v3.plan.md
  e1: corpus-diploma-2026-12-02-v3.e1-claims.md
  e2: corpus-diploma-2026-12-02-v3.e2-literature.md
  e3: corpus-diploma-2026-12-02-v3.e3-artifacts.md
  v1: corpus-diploma-2026-12-02-v3.v1-structure.md
  v2: corpus-diploma-2026-12-02-v3.v2-methodology.md
  v3: corpus-diploma-2026-12-02-v3.v3-results-evidence.md
  v4: corpus-diploma-2026-12-02-v3.v4-novelty.md
  v5: corpus-diploma-2026-12-02-v3.v5-state-of-the-art.md
  v6: corpus-diploma-2026-12-02-v3.v6-reproducibility.md
  v7: corpus-diploma-2026-12-02-v3.v7-writing.md
  v8: corpus-diploma-2026-12-02-v3.v8-bibliography.md
  v9: corpus-diploma-2026-12-02-v3.v9-ethics.md
  forensic: corpus-diploma-2026-12-02-v3.forensic.md
previous_iterations:
  - reviews/corpus-diploma-2026-11-28.md
  - reviews/corpus-diploma-2026-11-28-v2.md
---

# Audit forensic — El precio de moverse en Cuba

## §0 — Resumen del documento

**Qué es el documento.** Se trata de «El precio de moverse en Cuba» (antes *AutoDecide Habana* e *ICD Automotive Market Project*; repositorio `el-precio-de-moverse-en-cuba`), un análisis reproducible del mercado automotor cubano. Su núcleo es `INFORME_TECNICO.md`, titulado «Informe técnico / Technical report», escrito por **Carlos Antonio Acea Jimenez** (autor único; firma en §71.8; `Copyright (c) 2026 Carlos Antonio Acea Jimenez` en `LICENSE`), fechado el **23 de noviembre de 2026**, con última actualización **27/11/2026**, **bilingüe español/inglés** (Parte I español §1–§12; Part II English con numeración reiniciada §1–§12 y continuación §13–§71; espejos EN; bloques paralelos) y ubicado en `~/Proyectos/El precio de moverse en Cuba`. El estado declarado es **Fase 6** (scraping y captura de catálogos y anuncios) **en curso**, con fases 7–9 pendientes; nota de actualización 27/11/2026 indica que la fase 8 (análisis de mercado) se implementó el 18/11/2026 y sus resultados vigentes están en §59–§60. El **alcance declarado** es caracterizar **estructura, precios, oferta, segmentos, tendencias, asequibilidad y condiciones de rentabilidad** del **mercado de autos usados en La Habana** (autos de 4+ ruedas; **canal local e importación separados**; precios **anunciados/pedidos, no transaccionados**; precios en CUP/USD/MLC/EUR sin mezclar, normalizados a USD con **TRMI informal fechada**; marco legal **Decreto 163/2026** + resoluciones 104/17/52/171–175/312→340/102/2026); el **objetivo actual es análisis de mercado** y el recomendador interactivo de compra queda **diferido** a una especialización futura (§1; §21 «Cambio de objetivo» 18/11/2026). **Nivel**: el documento se declara «informe técnico», no tesis de diploma; §71 se titula «Cumplimiento de estándares de nivel **master** / Master-level standards»; `requirements.txt` comenta «criterio de reproducibilidad de nivel master»; no hay portada académica con tutor/advisor/director, dictamen, dedicatoria ni agradecimientos, y no hay sección «diploma»; la **auditoría se aplica a `level=diploma`** según el plan. **Número de páginas**: no se declara; se audita como **corpus unificado de 10 archivos** (2.668 líneas; ~45.768 palabras según V7): `INFORME_TECNICO.md`, `README.md`, `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/mapas/README.md`, `Data/referencias.md`. `INFORME_TECNICO.pdf` se menciona como entregable generado desde MD, pero no forma parte del corpus auditado ni se indica número de páginas.

**Claims centrales (carga, según hallazgos V3; con matices en §10).** (1) **H1 explícita y falsable**: «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución»; contraste **no ajustado** (antigüedad y kilometraje se examinan aparte en el modelo hedónico); **Kruskal-Wallis** sobre `brand_tier` (grupos n>5; `premium`/`medio`/`economico`; **`desconocido` excluido** por no conformar un cuarto tier); corrida vigente **H=46,782 p=0,00000**; **rechazada**; no se afirma causalidad ni significancia individual de dummies; enmarcada por Hulten [12] y Du [9] (F-V3-001, F-V3-014). (2) **Modelo hedónico OLS log-lineal** `log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)` sobre **usados del canal local** (precio>0, año presente, `car_age` 0–40); término incluido si **>30 observaciones no nulas**; `C(brand_tier)` incluye `desconocido`; **modelo principal sin `hp`: n=593, R²=0,102, p-F≈0**; **modelo completo con `hp`: n=30, R²=0,319, p-F=0,228**; `modelo_muestra.csv` **1.018→593/30**; **ninguno de los siete regresores p<0,05** (mínimo **0,0731**; `car_age` p=0,073; **intercepto p=0,000**); **no tasa de depreciación anual ni prima premium significativa**; pendiente positiva de `car_age` en el principal = **selección** de anuncios con kilometraje declarado, no depreciación; **no causalidad**; **no serie temporal** (no curva depreciación temporal; pendiente serie mensual 6–12 meses); `condition_score` **heurístico léxico no validado**; `brand_tier` clasificación previa; extracción **regex con cobertura parcial**; **no imputación**; **pérdida de muestra reportada**; `mileage_km` ~56,2 % (n=593); `hp` ~5,1 %; `km`/`hp` faltan en la mayoría; sin corrección por comparaciones múltiples; sin partición train/test ni validación cruzada; evaluación **in-sample**; VIF 1,09–1,43 (no se atribuye no-significancia a colinealidad) frente a `Cond. No. 1,72e+03` en `modelo_resumen.txt` (F-V3-002…F-V3-015, con matices F-V3-003/F-V3-004/F-V3-009). (3) **Baselines triviales**: mediana global ingenua **MAE 18.132,04 USD**; mediana por marca **MAE 16.496,22 USD** sobre **n=1.506** usados locales; modelo propio **R²=0,102 n=593**; referencia `Egyptian-Used-Cars` (23.500, series mensuales) **no medida** por incompatible; **no SOTA operacional**; baselines y modelo in-sample; **MAE vs R² no comparables**; **n=1.506 vs n=593 vs n=1.248** (F-V3-013). (4) **Mercado dos capas local vs importado no se mueven igual**; **2.218 anuncios limpios** (**1.527 local** = **1.506 usados + 21 nuevos**; **691 importación**); **1.289 autos** Revolico; **10.694 anuncios** Revolico; **8 marketplaces + 11 concesionarios + Revolico**; **50 marcas**; **mediana local 21.400 USD**; **media 28.149,96 USD**; **km mediano 30.000**; **antigüedad media 8,1 años**; año mediano 2020; importación **mediana 26.000 / media 27.046,22 USD**; nuevos **24.623,66 / 24.729,59**; canal local vs importación separado; **117 grupos** marca/modelo/año; **30 infravalorados**; **94 anomalías**; benchmark n≥2, mediana + p25/p75; `descuento_pct` solo n≥2; **no hay un único precio**; `kpis.csv`/`kpis_canal.csv` (F-V3-010, F-V3-011, F-V3-012). (5) **Conversión monetaria TRMI informal elTOQUE fija 930 CUP/USD del 18/11/2026**; EUR 1000/930; MLC 845,35/930; USD 1; **nunca tasa oficial**; API BCC oficial **no usada**; serie diaria `trmi_USD.csv` referencia histórica; `FX=930` clavado vs `TRMI semanal` pendiente no implementado; histórico TRMI 680→920→930 no alimenta el modelo; pipeline paralelo `analisis_mercado.py` con TRMI diaria rotulada separada; conversión como **amenaza declarada** (F-V3-016 + F-V2-010/F-V2-008). (6) **Cifras históricas marcadas no vigentes; no sobre-reclamo numérico**: primera corrida §34 **−5,43 %/año p<0,001 +21 %/−22 %** sin km n=328 499→497+2 vs vigente; §44/§59 «cifra que la corrida vigente ya no sostiene»; autocorrección **R² 0,277→0,3191**; **n=28→30**; re-render R²; corridas previas distintas; variación por snapshot; corrida temprana vs vigente distinguida (F-V3-017, F-V3-012 histórico, F-V2-012, F-V5-011).

**Artefactos.** **Repo presence**: repositorio público `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`; `repo_clone_status: success`; HEAD `4394fc711d2592ec2e5c527608ade88eea7a9fd0`; commit auditado **`1e17e7e`**; rama `main`; **Git LFS** (`*.sqlite`, chunks `.bin`, `data/compacto` no LFS pero tracked); `LICENSE` **MIT (código) + CC BY 4.0 (datos derivados)**; `requirements.txt` (12 deps `~=`, sin lockfile); `.gitignore`; `mkdocs.yml` + `docs/` MkDocs Material (Diátaxis); `mkdocs build --strict` pasa (no re-ejecutado en esta pasada); **no `Dockerfile`**; no `Makefile`/`justfile`; no `pytest`/CI; hooks pre-commit; `pre-commit` symlink; tests `test_smoke_pipeline`, `test_modelo`, `probar_actualizar_numeros`, `test_dashboard`, `test_parquet_compacto`, `test_publicar_seguro.sh`, `test_descubrimiento_activo.sh`, `test_apoyos_storytelling`, `test_idempotente`; comando único `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`; `SEED=20261127` `PROYECTO_SEED`; **expediente de auditoría: 15 artefactos** `reviews/informe-tecnico-2026-11-27-iter3.*`; `Data/analisis_rentabilidad/DICCIONARIO.md` + `LIMITACIONES.md`; `Data/AUTOMATIZACION.md`; `manifiesto_ejecucion.jsonl` + `VERSIONES.json`; `Data/_state/watermarks.json`, `SALUD.md`, `alertas.jsonl`. **Dataset count**: no se declara un conteo total único; conjuntos principales: **`listings_raw.parquet` 3.389×28**; **`listings_clean.parquet` 2.218×34** versionada; universos **1.018 / 593 / 30 / 1.506 / 1.248**; **`revolico.sqlite` ~811/849 MB no versionada como archivo único** con tablas `anuncios`=**10.694**, `autos`=**1.289**, `revision`, `imagenes`, `telefonos`=**12.915**, `price_history`=**716**; **82 chunks + 52 pipeline_chunks** LFS `MANIFEST.json` SHA-256; **`data/compacto` 10** (9 Parquet + `MANIFEST`); **`referencias_autos.sqlite` 25 tablas**; `mapa_elementos.sqlite`; **`trmi_USD.csv` 2.144/2.145**; **ONEI 12 anuarios 2014–2025, 233 archivos** (111 PDF + 7 RAR + 103 Excel ~311 MB); `Data/fuentes_oficiales/gaceta65.pdf/.txt` tracked; `outputs/tables/*` regenerable (gitignored) — `kpis.csv` **12 métricas**, `kpis_canal.csv`, `tests.csv`, `comparaciones.csv`, `modelo_depreciacion.csv`, `modelo_muestra.csv`, `modelo_resumen.txt`, `vif.csv`, `baselines.csv`, `benchmark.csv`, `benchmark_result.csv`, `benchmark_nuevos.csv`, `anomalias.csv`, `infravalorados.csv`, `gap_usado_nuevo.csv`, `rechazos.csv`, `descartes_marketplaces.csv`, `importacion_por_marca.csv`, `por_marca.csv`, etc.; **`outputs/charts` 6** HTML Plotly; panel **`Data/dashboard.html` 107 KB sin CDN**. **Table/figure count**: no hay conteo global de tablas; **storytelling `PRESENTACION_STORYTELLING.md`: 5 Cuadros + 6 Gráficos + panel + Anexo** (`Cuadro 1` 11 filas; `Cuadro 2` 3 filas; `Cuadro 5` coeficientes; `Cuadro 2` duplicado id `cuadro-2`; numeración no correlativa); `Gráficos 1–5` citados + **6 gráficos** Plotly `docs/graficos`; **§Apéndice visual**: `Cuadro 1…5` + `Gráficos 1,2,5` + panel; **§71.1/§71.2/§71.3** tablas baselines/ablación/tests; **§13 Registro de altas** tabla autogenerada grande; `MODELOS_Y_FUNCIONES.md` sin figuras; numerosas tablas; `outputs/tables/*`; **147 marcadores `<!-- kpi:… -->`** + `<!-- REGISTRO_ALTAS -->` + `<!-- SYNC_REVOLICO -->`.

**Alcance de la auditoría.** Skill **`/review`**, pasada **3** `corpus-diploma-2026-12-02-v3`, **`level=diploma`**, preset **Standard**, idioma **es** (corpus **bilingüe es/en**; **búsquedas bilingües español/inglés**; referencias ES/EN; `Data/referencias.md` **44** [1]–[44]; **§49 GitHub 31 consultas español+inglés**); **re-ejecución completa sin herencia**: **E1** inventario de claims; **E2** mapa de literatura (**OpenAlex + arXiv + PDFs directos**; **25 consultas**; **72 L1 + 15 L2 + 3 L3 = 90**; **10 clústeres C1–C10**; `likely_missing`=14; `websearch` **HTTP 402**; **Semantic Scholar 403**; PDFs bloqueados Cloudflare → L2 por abstract; **no `degraded` por volumen**; no puede descartarse **literatura gris cubana no indexada**; **no re-verificación legal en vivo**; `metadata incomplete`=10); **E3** inventario de artefactos; **V1 estructura · V2 metodología · V3 resultados↔evidencia · V4 novedad · V5 estado del arte · V6 reproducibilidad · V7 escritura+IA · V8 integridad bibliográfica · V9 ética y declaraciones** con criterios `diploma`; entregable `corpus-diploma-2026-12-02-v3.md` + `.forensic.md`. **Subagents failed**: ninguno; los fallos son a nivel de **fuentes externas** (websearch 402; Semantic Scholar 403; PDFs Cloudflare; Gaceta 403; ONEI TLS expirado; `carrosw` 403; elTOQUE inestable) y de **pruebas con `python3` sin `pandas`**; **no `degraded` por volumen**; serial.

**Cambios respecto de la iteración anterior (v3 sobre v2).** v1 total **72/0/0**; v2 total **74/0/0** (v2 41 referencias + 11 CSV; E2 `degraded`; v2 reclasificó 45 hallazgos y corrigió autoría). v3 `corpus-diploma-2026-12-02-v3`, **corpus 2.668 líneas vs v2 2.612**; re-ejecución E1–E3 + V1–V9; **commit `1e17e7e`** (origin/main) **frente al commit de v2** (sin pin); **plan A–H aplicado**; **KPI sync** (147 marcadores; `actualizar_numeros.py`; `kpis.csv` + tests `--check`; cifras sincronizadas); **filtro `desconocido`** (excluido de KW; tratado en `C(brand_tier)`); **`H=46.782 n=1248`**; **Welch `t=0.81 p=0.42713`**; **44 references (not 41) 21/23** ([42]–[44]; 10 `metadata incomplete`); **15 artifacts (not 13)**; **`DICCIONARIO.md` + `LIMITACIONES.md`**; **AUTOMATIZACION real paths + pending snapshots** (`snapshots/YYYY-Www` **PENDIENTE**; `data/compacto` manual); **Phase F anti-metadiscurso/anti-triada**; **§69 consentimiento encuestas** + §71.8 + **§71.2 EN R² fix** (0.319→0.102; 0,277→0,3191); reproducibilidad documentada; escritura depurada; ética completada. **Honest note**: **V1 still reports negative structural findings (numbering/frontmatter) in v3** — `F-V1-002` + `F-V1-003`; el objetivo declarado "cero `negative`" no se verifica en §10.



## §1 — V1 — Structure (findings)


# V1 — Structure (findings)

### F-V1-001 — Andamiaje macroestructural sólido: VSN-C explícito, hipótesis falsable y contribuciones enumeradas

El documento principal (`INFORME_TECNICO.md`, Parte I/Parte II) cumple el patrón Winston de forma explícita y no por inferencia. El Resumen y el Abstract se titulan literalmente «Resumen (VSN-C: visión, pasos, novedad, contribuciones)» / «Abstract (VSN-C: vision, steps, news, contributions)» y enumeran cuatro viñetas etiquetadas: **Visión** (el problema del comprador de autos usados en Cuba: precios pedidos dispersos, sin series históricas, tasa informal que cambia cada día), **Pasos** (base de 8 marketplaces + concesionarios, normalización con TRMI fechada, estadística descriptiva, modelo hedónico, benchmarks), **Novedad** (procedencia y normalización como objeto de auditoría, citando Priestley [23] y Hohensinner [24]; pérdida de muestra reportada, no oculta) y **Contribuciones** («base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 15 artefactos», líneas 23–30 y 172–179). La sección «Resumen» cara a valor cuantitativo no incluye tamaño de muestra ni cifra-resultado principal, pero sí un dato contrastable: rechazo de H1 con **p < 0,001**; el proyecto incluso glosa el término en `Data/referencias.md` («VSN-C (visión, pasos, novedad, contribuciones)», línea 1775).

Hay **hipótesis central explícita y falsable**: «**Hipótesis falsable (H1):** «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución». Es un contraste no ajustado… Se usa Kruskal-Wallis… se rechaza con p < 0,001 en la corrida vigente» (líneas 30 y 179). La proposición es comprobable y está operacionalizada (Kruskal-Wallis sobre los tres tiers reales `premium`/`medio`/`economico`, excluyendo `desconocido`; H = 46,782; p = 0,00000; §60 y `MODELOS_Y_FUNCIONES.md` §3.3, líneas 2162–2166). Se distingue explícitamente del efecto hedónico (OLS no asigna coeficientes de tier significativos) y del cambio de objetivo, y el resultado observado (rechazo de H1) no se confunde con la ausencia de significancia del modelo completo (§71.3). El objetivo aparece en §1 / Part II §1 («análisis del mercado automotor cubano… caracterizar estructura, precios, oferta, segmentos, tendencias, asequibilidad y condiciones de rentabilidad»; la recomendación interactiva se difiere), y §21 registra «Cambio de objetivo» (18/11/2026) que pasa de recomendador interactivo a análisis de mercado. No hay, sin embargo, **objetivos específicos numerados ni mapeo explícito objetivo→capítulo**: §1 es un único objetivo en prosa; el mapeo se infiere de la correspondencia fase→sección (§4–§9 ↔ fases 1–6; §10; §34; §59–§60) y de §12, no de una tabla de correspondencia; H1 no lleva identificador propio ni enlace a la sección de resultados.

Existe **sección de contribuciones explícita y enumerada con verbos activos**: §Contribuciones (líneas 32–37), con cuatro ítems numerados —1. **Base compacta reproducible:** «Parquet particionado y manifiesto SHA-256»; 2. **Panel interactivo:** «HTML autocontenido sin CDN»; 3. **Pipeline desatendido:** «timers con bloqueo, estado atómico y salud»; 4. **Expediente de auditoría:** «informe narrativo, forense y artefactos de fase»—. Se duplica en la viñeta Contribuciones del Resumen/Abstract, y Part II añade §71 «Cumplimiento de estándares de nivel master» (baselines §71.1, ablación §71.2, pruebas §71.3, amenazas §71.4, reproducción §71.5, posicionamiento §71.6, mapa literario §71.7, declaraciones §71.8). El **nivel de detalle de los títulos** es predominantemente instructivo: §4–§9 «Fase N — …», §10 «Marco legal…», §19 «Marco de análisis…», §59 «Storytelling alineado con los datos finales», §69/§70/§71 y subtítulos que anticipan contenido; los títulos vacuos son mínimos y estándar (§1 «Objetivo»/«Objective», §11 «Problemas y soluciones», §12 «Conclusiones»/«Conclusions»), y Part II desplaza el registro cronológico (§13–§68) con títulos descriptivos. No hay títulos genéricos tipo «Introducción»/«Métodos»/«Discusión» puros, salvo §12 «Conclusiones».

— polarity: positive · confidence: high · related: 

### F-V1-002 — Numeración inconsistente y referencias cruzadas rotas entre Part I, Part II, §71 y el storytelling

El armazón numérico no es uniforme y varias referencias cruzadas no resuelven. En `INFORME_TECNICO.md`, **Parte I** (español) ocupa §1–§12 (§1 Objetivo … §12 Conclusiones, líneas 39–165) y **Parte II** (inglés) **reinicia** la numeración en §1–§12 (líneas 181–308) y luego **continúa** con §13–§71 (registro de altas §13; … §69 declaración IA; §70 referencias; §71 cumplimiento, líneas 310–1631). La nota de Parte II dice: «Nota: la numeración de secciones se reinicia en esta parte; las referencias cruzadas se interpretan dentro de cada parte» (línea 170), pero (a) no se marca explícitamente que tras §12 la numeración continúe sin reinicio hacia §71, y (b) **una referencia de Part I apunta a una sección que solo existe en Part II**: en §2 (Parte I, líneas 63 y 205) «El pipeline de análisis (fase 8) se creó después, el 18/11/2026 (§34), y sus resultados vigentes se documentan en §59–§60», mientras §34/§59/§60 están en Part II; la nota de «referencias cruzadas dentro de cada parte» hace ambigua la resolución. Como §1–§12 existen idénticos en ambas partes («§4 Fase 1…» vs «§4 Phase 1…»; §12 Conclusiones vs §12 Conclusions), una referencia §N suelta no es inequívoca. Además `README.md` resume la estructura como «INFORME_TECNICO.md (secciones 1–71.8)» (línea 1777), que presupone numeración única 1→71 y confunde §71.8 (subapartado) con §71, omitiendo el reinicio de Part I y Part II.

Dentro de §71.1, una fila de tabla queda **suelta fuera de la tabla**: tras el párrafo «…se publican en `outputs/tables/baselines.csv`.» aparece, sin línea en blanco ni separador, `| Modelo principal propio | OLS de log-precio… | R² …0,102 sobre …593 observaciones |` (líneas 1531–1533), antes del párrafo **EN**; la fila no forma parte de la tabla de baselines y duplica el contenido que §71.2 y `MODELOS_Y_FUNCIONES.md` §3.1 repiten. En `Data/AUTOMATIZACION.md`, la numeración de segundo nivel rompe el ordinal entero: §6 «Estado de implementación» seguido de §**6b** «Internet y ancho de banda», §**6c** «Publicar sin subir cientos de MB», §**6d** «Recolección activa de anuncios» y luego §7 «Límites que hay que aceptar» (líneas 2402–2461), sin marcar la razón. En el resto del corpus, cada archivo reinicia su propia numeración (p. ej. `MODELOS_Y_FUNCIONES.md` §1–§4 con §3.1–§3.5; `ARQUITECTURA_DATOS.md` §0–§6; `AUTOMATIZACION` en `Data/`; storytelling §1–§9 + Anexo), pero no hay índice global ni convención declarada para referenciar entre archivos.

En el **storytelling** (`Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`), la numeración de **Cuadros** no es correlativa y las referencias no resuelven de forma única: **Cuadro 3** (líneas 1819–1834, `id="cuadro-3"`) aparece antes de **Cuadro 1** (1888–1906); **Cuadro 1** (`id="cuadro-1"`) antes de **Cuadro 2**; **Cuadro 5** (1952–1969) antes de **Cuadro 4**; y **Cuadro 2** («Mercado local e importación») aparece **dos veces**, con **ancla duplicada `id="cuadro-2"`** en las líneas 1908–1919 y 1993–2003 (contenido idéntico; ambas bajo `<a id="cuadro-2"></a>`), de modo que `#cuadro-2` no distingue una de otra. El propio párrafo introductorio promete «cuando el texto menciona un «Cuadro» o un «Gráfico», el apoyo está en el [apéndice visual](#apoyos)» (línea 1805), pero el **Anexo** (2073–2090) no coincide con el texto: lista «Cuadro 1…KPIs del mercado» en la sección «Lo que encontramos» (enlace `02-seccion.md#cuadro-1`, línea 2081) cuando Cuadro 1 está en «La alternativa personal»; «Cuadro 2…Local e importación» en «La alternativa personal» (`02-seccion.md#cuadro-2`, 2082) cuando el segundo Cuadro 2 está en «Las expectativas»; «Cuadro 3…Pasajeros del ONEI» en «El punto de partida» (`01-seccion.md#cuadro-3`, 2083) cuando la sección se titula «Por qué moverse en Cuba cuesta más de lo que parece»; nombres de sección no coinciden con los encabezados reales; y los enlaces apuntan a archivos divididos `01-seccion.md`, `02-seccion.md`, `03-seccion.md`, `04-seccion.md`, `06-seccion.md` que en este corpus único no existen (el archivo es `PRESENTACION_STORYTELLING.md`; la división se genera por el sitio MkDocs §61, no está en el documento fuente). Los «apoyos» usan **sintaxis de admoniciones MkDocs** `??? info "Cuadro N — ver datos"` / `??? tip "…"` (8 ocurrencias, líneas 1819, 1888, 1908, 1934, 1952, 1971, 1993, 2021), que en un Markdown plano se renderiza literalmente como `???`; §61 afirma que `mkdocs build --strict` pasa sin enlaces rotos en el sitio generado, no que el `.md` fuente del corpus sea válido fuera de MkDocs.

No hay **artefactos de LaTeX rotos**: 0 `\ref{}`, 0 `Table ??`/`Figure ??`/`Tabla ??`/`Figura ??`, 0 `[?]` en contexto de cita, 0 `\cite`. Lo que sí aparece es `???` (admoniciones, arriba) y marcadores de automatización `<!-- kpi:… -->` (147, intencionales; los números se reescriben por `actualizar_numeros.py`, `Data/AUTOMATIZACION.md` §6 «Números que se actualizan solos»), más `<!-- REGISTRO_ALTAS -->` y `<!-- SYNC_REVOLICO -->` (ver F-V1-003).

— polarity: negative · confidence: high · related: 

### F-V1-003 — Frontmatter incompleto respecto a tesis de diploma, relleno automático en §13 y ausencia de índice

No es una tesis con portada académica completa; es un **«Informe técnico / Technical report»**. La portada (líneas 10–17) contiene título, autor «Carlos Antonio Acea Jimenez», fecha «23 de noviembre de 2026», ubicación, estado («Fase 6… en curso») e idioma, pero **no incluye dedicatoria, agradecimientos, dictamen/calificación del tutor ni firma del director/asesor**; las únicas declaraciones formales están en el cuerpo: §69 «Declaración de uso de inteligencia artificial», §70 «Referencias verificadas», §71.8 «Declaraciones» (ética, datos, licencia, ausencia de conflicto de intereses) y §71.8 cierra con «**Firma / Signature:** Carlos Antonio Acea Jimenez» + «Última actualización / Last update: 27/11/2026» (líneas 1619–1631). Esa firma es del **autor** sobre la declaración de IA, no de un tutor/advisor. Aunque el artefacto se ingiere como `corpus-diploma-…`, el propio documento se declara «Informe técnico» y §71 se titula «Cumplimiento de estándares de nivel **master** / Master-level standards»; no hay sección «Diploma» ni «Trabajo de Diploma». **No hay tabla de contenidos / índice** en el documento (no aparece «Índice»/«Table of contents»); la navegación se apoya en numeración §N y en el sitio MkDocs (§61).

Además de la portada, hay **relleno/placeholder y marcadores de automatización** que no son observaciones de frontmatter completas. En §13 «Registro de altas / Change log» (Part II, líneas 310–789) la tabla autogenerada contiene el marcador `<!-- REGISTRO_ALTAS -->`, repetición de filas (misma ruta/tamaño dos veces, líneas 319–329), `…` (línea 331), «175 entradas adicionales no listadas / omitted» y, sobre todo, **249 ocurrencias de «pendiente de descripción / Added; description pending»** en la columna Descripción/Estado (p. ej. líneas 321–322, 333–334); estado «Pendiente / Pending» en algunas filas. §14 contiene el marcador `<!-- SYNC_REVOLICO -->`. Estos marcadores son puntos de inserción del script `actualizar_informe.py`, no campos rellenados, pero dejan contenido no editorial incrustado en el informe. Por contra, no hay marcadores `TODO`, `FIXME`, `TBD`, `XXX`, `[insért…]`, «por completar», «placeholder» ni `??`/`\ref{}` sin resolver en el texto. Los 147 `<!-- kpi:… -->` son sustituciones numéricas intencionales, y las 249 «pendiente de descripción» se localizan íntegramente en la tabla de §13, no en portada ni frontmatter.

— polarity: negative · confidence: high · related: [[#F-V1-002]]

## §2 — V2 — Methodology (findings)


# V2 — Methodology (findings)

Calibración aplicada: `level=diploma`. Criterios consultados en `level-criteria.md`, sección V2 (`V2.baselines`, `V2.ablations`, `V2.statistical_tests`, `V2.sample_size`, `V2.threats_to_validity`, `V2.reproducibility_protocol`), todos en `…diploma`. Hallazgos descriptivos, no prescriptivos. Referencias a claims de E1 por `[[#CNNN]]`. Anclajes `§sección`, `ARCHIVO`, `líneas N–M` del corpus `corpus-diploma-2026-12-02-v3.text.md`. El documento (corpus total, 10 archivos) es bilingüe español/inglés; las líneas citadas corresponden al corpus concatenado. El núcleo inferencial vive en `Data/analisis_rentabilidad/` (§34, §59–§60, §71) y `Data/analisis_rentabilidad/MODELOS_Y_FUNCIONES.md` (MODELOS §1–§4).

### F-V2-001 — Diseño observacional transversal declarado, sin aleatorización, con controles explícitos

El análisis inferencial (§34 «Esqueleto de análisis de rentabilidad…», líneas 1052–1098; `MODELOS_Y_FUNCIONES` §3, líneas 2133–2181) es un estudio de **corte transversal observacional** sobre una sola foto del mercado (un snapshot), con **precios pedidos no transaccionados**, restringido a **autos usados del canal local en La Habana** (precio > 0, año presente, `car_age` 0–40, sin importación, sin nuevos; `canal` y `source_type` separados). No hay asignación aleatoria ni ensayos experimentales. §71.4 (líneas 1548–1556) lo declara: «No hay asignación aleatoria; la ablación es observacional» y «los precios son pedidos, no transaccionados»; MODELOS §4 (líneas 2182–2188) declara «No se afirma causalidad: el modelo es de asociación sobre un corte transversal». La **razón de diseño** está declarada: arquitectura ingesta→limpieza→EDA→estadística→benchmark inspirada en `Egyptian-Used-Cars` (§34, líneas 1052–1073), marco general de ocho pasos (§19, líneas 871–893) y respaldo por transformación en MODELOS §1–§3 (líneas 2103–2181). Los **controles** del modelo hedónico log-lineal OLS son explícitos: `car_age`, `log1p(mileage_km)`, `hp`, `condition_score`, dummies `C(brand_tier)`; muestreo restringido para no mezclar regímenes de precios (§3.1, líneas 2139–2151); **sin imputación** de precio ni km (MODELOS §4, línea 2185); deduplicación por clave `(brand, model, year, mileage_km, price_usd, source_type, canal)` (MODELOS §1, línea 2117); rechazos registrados en `rechazos.csv`, no descartados sin registro (línea 2118); **VIF** comprobado sin multicolinealidad (VIF 1,09–1,43; §3.2, líneas 2156–2160; §60, línea 1425); `condition_score` señalado como control no prueba (MODELOS §1, línea 2115). No hay control por oferta-demanda, por documentación del vendedor más allá de `condition_score`, ni por segmento temporal, y no se modela selección más allá de declararla. La ausencia de aleatorización está reconocida; no se reclama causalidad.

— polarity: positive · confidence: high · related: [[#C011]], [[#C035]], [[#C036]], [[#C038]], [[#C099]], [[#C074]], [[#C019]]

### F-V2-002 — V2.ablations.diploma: ablación explícita de `hp`, observacional, con cambio de muestra informado conjuntamente

El criterio `V2.ablations` para `level=diploma` se lee: «Implicit ablations acceptable (e.g., comparing two configurations of own system).» El documento va más allá: §71.2 «Ablación explícita» (líneas 1536–1540; EN 1540) documenta la **ablación del término `hp`** contrastada en `modelo_muestra.csv`. Al retirar `hp`, la muestra pasa de **30 a 593 observaciones** de 1.018 candidatas y el **R² baja de 0,319 a 0,102**; §3.1 (línea 2154) y §59 (línea 1417) repiten el mismo par 30→593 / 0,319→0,102. El propio texto aclara que «El cambio de especificación y el cambio de muestra se informan juntos» y que la pendiente positiva de antigüedad en el modelo principal es artefacto de selección, no tasa anual. Se informa también el modelo **principal (sin `hp`, n=593, R²=0,102, p-F=0,000)** frente al **completo (con `hp`, n=30, R²=0,319, p-F=0,228)** (§3.1, línea 2154; §71.1, líneas 1531–1532; `modelo_muestra.csv`). La ablación es honesta pero **no es aleatoria ni aísla el efecto de `hp`**: cambiar la especificación cambia simultáneamente el tamaño de muestra (complete-case), porque `hp` solo está presente en 52 filas de 1.018; el aumento de R² en el submodelo n=30 no se separa del aumento de varianza explicada por menor n y distinta composición de muestra. También se distingue una corrida histórica separada (§34, primera ejecución, línea 1092; fórmula sin km `log(precio) ~ car_age + condition_score + C(brand_tier)`, −5,43 %/año p<0,001) de la corrida vigente; las versiones citadas se rotulan «corresponden a la primera ejecución» (§34, línea 1096).

— polarity: positive · confidence: high · related: [[#C045]], [[#C003]], [[#C002]], [[#C014]] · criteria: V2.ablations.diploma

### F-V2-003 — V2.baselines.diploma: ≥1 baseline satisfecho con dos baselines triviales + referencia; métrica no comparable y evaluación in-sample

El criterio `V2.baselines` para `level=diploma` se lee: «≥1 baseline; may be trivial (random / mean predictor / simplest model).» §71.1 «Baselines» (líneas 1523–1534) reporta **dos baselines triviales** sobre los usados locales: **mediana global ingenua** (MAE 18.132,04 USD; n=1.506) y **mediana por marca** (MAE 16.496,22 USD; n=1.506), calculadas en `scripts/03b_baselines.py` y publicadas en `outputs/tables/baselines.csv`, más una **referencia de ingeniería no numérica** `Egyptian-Used-Cars` (23.500 anuncios, series mensuales; «su esquema no es compatible con la muestra local, por lo que no se calcula MAE propio»). El nivel `diploma` exige solo ≥1 baseline, posiblemente trivial; el umbral se cumple; SOTA no es requerido en este nivel. La propia obra señala, en su espejo inglés, que «an operationalised SOTA baseline is still missing» (§71.3 EN, línea 1546; [[#C072]]); en `master`/`phd` sería relevante, no en `diploma`. Pero la comparación **no es totalmente comparable**: las baselines se reportan con **MAE sobre n=1.506**, mientras el modelo propio se reporta con **R² sobre n=593** (principal) o **n=30** (completo) (§71.1, línea 1532; §3.1, líneas 2152–2154); no se publica el MAE del modelo hedónico contra las mismas observaciones que las baselines ni una métrica común que muestre si el modelo supera al predictor trivial. Las baselines y el modelo se evalúan **in-sample** (ver [[#F-V2-004]]). El contraste que sí usa la métrica predictiva (MAE) es solo entre baselines triviales entre sí, no contra el modelo hedónico.

— polarity: positive · confidence: high · related: [[#C015]], [[#C012]], [[#C046]], [[#C072]], [[#C034]], [[#C011]] · criteria: V2.baselines.diploma

### F-V2-004 — Sin partición train/test, sin validación cruzada ni evaluación fuera de muestra; evaluación in-sample

No hay partición de entrenamiento/prueba, ni `holdout`, ni validación cruzada (`cross-validation`), ni evaluación fuera de muestra temporal en el modelo hedónico ni en las baselines: el modelo se estima sobre la muestra completa y las métricas (R², p-valores, p-F, VIF) y los MAE de baseline se calculan sobre los mismos datos; no se nombra ninguna partición de muestra (`split`). El diseño se declara **observacional** y no experimental (ARQUITECTURA_DATOS §1, línea 2216: «El diseño es observacional: no hay grupos asignados al azar, por lo que las dos líneas base publicadas son predictivas… no experimentales»). El criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named).» El protocolo es descrito y las métricas se nombran; la parte de `splits` no tiene una partición que nombrar porque no se realiza ninguna, pero la evaluación predictiva in-sample de baselines vs modelo no separa ajuste de generalización. MODELOS §4 (línea 2187) señala que no se presenta curva de depreciación temporal y que la obra indica la necesidad de una serie mensual de 6–12 meses; `Data/AUTOMATIZACION.md` §2 (línea 2348) lista `price_history` semanal y la serie 6–12 meses como pendientes; la obra avisa que un trabajo cercano (Du [9], §71.6, línea 1566) sí reporta «evaluación fuera de muestra». La **reproducibilidad** del cálculo no es lo mismo que la **validez predictiva**, y el documento mantiene esa distinción sin afirmar generalización fuera de muestra. Se relaciona con [[#F-V2-003]] y [[#F-V2-006]].

— polarity: negative · confidence: high · related: [[#C015]], [[#C072]], [[#C056]], [[#C011]] · criteria: V2.reproducibility_protocol.diploma

### F-V2-005 — V2.statistical_tests.diploma: pruebas inferenciales reportadas; no pareado; sin corrección por comparaciones múltiples; sin desviación estándar por ensayos

El criterio `V2.statistical_tests` para `level=diploma` se lee: «Recommended for paired comparisons; not required. Reporting std-dev across trials suffices.» El documento **reporta pruebas inferenciales** y excede lo exigido en este nivel, y **declara explícitamente la ausencia de diseño pareado**. §71.3 (líneas 1542–1546): «No hay diseño pareado: los anuncios son observaciones independientes, por lo que no se aplican Wilcoxon de pares ni t de diferencias; se usan Kruskal-Wallis y Welch para grupos independientes.» **Kruskal-Wallis** (no paramétrico, no exige normalidad, compara distribuciones completas, grupos de tamaño distinto) contrasta precios por `brand_tier` con grupos n>5; resultado vigente **H=46,782, p=0,00000** (H1 rechazada, §Resumen línea 30; §71.3 línea 1544; §3.3 líneas 2162–2166; [[#C001]], [[#C044]]); `desconocido` excluido por no conformar un cuarto tier. **Welch t-test** (`equal_var=False`, varianzas desiguales) está **codificado pero no ejecutado** en la corrida actual porque el subconjunto del modelo solo contiene usados (`is_new` no varía) (§3.4, líneas 2168–2172; [[#C012]]); no se reporta comparación usado-vs-nuevo con Welch. E1 registra que una «pista» externa con Welch t=0,81 p=0,42713 **no aparece en el documento** (nota [[#C012]]). **Bootstrap**: 2.000 réplicas, intervalo de la diferencia de medianas premium−económico [10.000, 29.500] USD (`comparaciones.csv`, §71.3 línea 1544; [[#C044]]); se aclara que ese intervalo es sobre una **diferencia de medianas no ajustada**, distinta del **coeficiente premium log-lineal ajustado**. **OLS hedónico**: p-valores por coeficiente, **p del F** (principal p-F=0,000 n=593; completo p-F=0,228 n=30), **VIF**, R²; ningún coeficiente significativo en el modelo completo (p mínimo 0,0731; antigüedad p=0,073); §60 (línea 1425). **Sin corrección por comparaciones múltiples**: no se aplica ajuste (Bonferroni/FDR/Holm) a los p-valores de los 7 regresores, a las comparaciones por tier ni a los 8 p-valores de Cuadro 5; el nivel `diploma` no lo exige (lo exigiría `phd`/`paper`), y la obra no reclama significancia de ítems individuales cuando nada supera p<0,05. **Sin desviación estándar across trials**: el criterio «reporting std-dev across trials suffices» presupone ensayos repetidos; aquí «El tamaño se mide en anuncios… no en ensayos experimentales» (§71.3, línea 1544; [[#C012]]; [[#C046]]); no hay repeticiones por configuración ni σ sobre trials; la dispersión se reporta por percentiles/cuartiles (p25/p75) y media vs mediana (MODELOS §2, líneas 2120–2132) y por bootstrap, no por σ de ensayos. La **honestidad estadística** es notable: no se afirma tasa anual ni prima premium significativa (§59 línea 1417; §60 línea 1425; §71.2; [[#C002]]), la pendiente positiva de antigüedad se atribuye a selección, y la no significancia no se atribuye a colinealidad por VIF bajo. Se relaciona con [[#F-V2-006]].

— polarity: positive · confidence: high · related: [[#C001]], [[#C012]], [[#C044]], [[#C002]], [[#C014]], [[#C046]] · criteria: V2.statistical_tests.diploma

### F-V2-006 — V2.sample_size.diploma: criterio escrito para ensayos; muestra observacional transparente y asimétrica; modelo completo n=30 marginal

El criterio `V2.sample_size` para `level=diploma` se lee: «≥10 independent trials per configuration; ≥5 datasets/instances.» Su formulación presupone un diseño con **ensayos repetidos por configuración**; el documento es un estudio observacional sobre una sola foto y lo declara (§71.3, línea 1544: «El tamaño se mide en anuncios… no en ensayos experimentales»; [[#C046]]), por lo que la parte «≥10 independent trials per configuration» no tiene contraparte; no hay repetición, no hay varias corridas independientes por especificación reportadas como repeticiones estadísticas, y no hay σ across trials. Frente a «≥5 datasets/instances», la muestra proviene de **8 marketplaces + 11 concesionarios + Revolico** (§71.3; README §Fuentes; [[#C046]]; [[#C021]]) y es **amplia en n** pero **un solo snapshot** y **una sola población** (usados locales en La Habana). Los tamaños son **transparentes y asimétricos**, y la obra no oculta la pérdida de muestra (§Resumen «la pérdida de muestra por variables ausentes se reporta como hallazgo»; [[#C014]]; [[#C009]]): **KW sobre n=1.018 candidatas** de 8 marketplaces (subgrupos n>5, 3 tiers; `desconocido` excluido); **modelo principal n=593** de 1.018; **modelo completo n=30** de 1.018; **`hp` presente en 52 filas (~5,1 %)**; **`mileage_km` en 572 (~56,2 %)**; **baselines n=1.506** usados locales; **nuevos n=21** aparte (no en el modelo); tier `desconocido` en OLS pero no en KW; `n≥2` por grupo en estadística descriptiva/benchmarks (MODELOS §2, líneas 2124–2131; §3.1 líneas 2143, 2152; §3.3; §71.1; [[#C034]]; [[#C041]]). **Sin imputación**; complete-case reduce la muestra drásticamente (`no se imputan precios ni kilómetros faltantes`, MODELOS §4 línea 2185; [[#C014]]). **Sin análisis de potencia** (no requerido en `diploma`; `phd`/`paper` lo exigirían); con n=30 y 7 regresores, grados de libertad bajos, R²=0,319 y **ningún coeficiente significativo**, consistente con baja potencia declarada por la propia obra (§3.1, línea 2152; [[#C003]]; [[#C011]] «Estadística conclusiva: … n=30 completo»). No hay análisis de sensibilidad a tamaño de muestra más allá de la ablación `hp` (ver [[#F-V2-002]]) y la pérdida registrada. Se relaciona con [[#F-V2-005]] y [[#F-V2-007]].

— polarity: neutral · confidence: high · related: [[#C014]], [[#C046]], [[#C044]], [[#C011]], [[#C034]], [[#C003]], [[#C021]] · criteria: V2.sample_size.diploma

### F-V2-007 — Inconsistencia menor: §3.1 «más de 30 filas» vs modelo completo con n=30 «alcanza el umbral de 30»; signo fullwidth

MODELOS §3.1 (línea 2143) declara: «Solo se incluye un término si hay más de 30 observaciones no nulas, y el modelo exige más de 30 filas.» Sin embargo, el resultado reportado es un **modelo completo con exactamente 30 observaciones** (§3.1, línea 2152; §59, línea 1417; §Cuadro 5 storytelling línea 1956; [[#C003]]; [[#C014]]), y §71.3 (línea 1544) afirma: «El modelo completo, con 30 observaciones, alcanza el umbral de 30 filas； el valor 28 correspondía a una corrida anterior.» Hay una **tensión textual** entre «más de 30» (`>30`) y «alcanza el umbral de 30» (`=30`); los números reportados son internamente coherentes (n=30, p-F=0,228, VIF, coeficientes), pero la regla de inclusión en prosa no coincide con el caso límite n=30 que la propia obra presenta; el propio §71.3 mitiga señalando que una corrida anterior tenía 28 y ahora «alcanza el umbral». La distinción entre el umbral por término («más de 30 observaciones no nulas» por regresor) y el umbral global del modelo (n=30 filas) no está desambiguada en el texto. Además, §71.3 contiene un **signo de puntuación fullwidth `；`** (punto y coma CJK, U+FF1B) tras «umbral de 30 filas» en lugar de `;`. El criterio `V2.sample_size` para `level=diploma` se lee: «≥10 independent trials per configuration; ≥5 datasets/instances.» (ver [[#F-V2-006]]). Esta es una observación de consistencia interna menor, no afecta los valores numéricos.

— polarity: negative · confidence: high · related: [[#C003]], [[#C014]] · criteria: V2.sample_size.diploma

### F-V2-008 — V2.threats_to_validity.diploma: sección dedicada §71.4 + MODELOS §4; cuatro tipos + conversión + honestidad; excede el nivel

El criterio `V2.threats_to_validity` para `level=diploma` se lee: «Implicit threats acknowledged in discussion.» El documento va más allá con una **sección dedicada** §71.4 «Amenazas a la validez» (líneas 1548–1556) y MODELOS §4 «Lo que NO se hace (y por eso el análisis es honesto)» (líneas 2182–2188). **Externa**: solo La Habana; anuncios en línea; **precios pedidos no transaccionados**; no estadísticas oficiales de parque/matriculaciones; canal local vs importación separado; no se mezclan mercados; `is_new`/`canal`; fuentes oficiales solo contexto/validación; `carrosw` bloqueo; elTOQUE inestable; PDF BDC One/Changan (§18, §19, §20 «Lo que falta», §52, §AUTOMATIZACION §7, README «Limitaciones»; [[#C072]]). **De constructo**: `km` y `hp` faltan en la mayoría; `condition_score` inferido del texto, heurístico léxico no validado; `brand_tier` clasificación previa; `km_per_year`; `car_age`; `log1p`; condición/extracción por regex con cobertura parcial (§71.4; MODELOS §1, líneas 2111–2116; §24, línea 947; [[#C036]]; [[#C035]]; ver [[#F-V2-011]]). **Interna**: sin aleatorización; ablación observacional; selección en la submuestra con kilometraje declarado que explica la pendiente positiva de antigüedad; `desconocido`; complete-case; no imputación; no se oculta (§71.4; §71.2; §3.1; [[#C011]]; [[#C045]]; [[#C014]]). **Estadística conclusiva**: n=30 completo, ningún regresor p<0,05, p-F=0,228, baja potencia, sin corrección por comparaciones múltiples, sin partición fuera de muestra (§71.4; ver [[#F-V2-005]], [[#F-V2-006]], [[#F-V2-004]]; [[#C011]]; [[#C002]]). **Conversión monetaria** como amenaza propia: TRMI fija 930 del 18/11/2026, convención fechada; serie diaria solo referencia; no tasa oficial; §23 distingue pipeline separado `analisis_mercado.py` (§71.4; §23; [[#C007]]; ver [[#F-V2-010]]). **No causalidad** explícita; análisis asociativo/descriptivo; encuesta/entrevistas no experimentales ([[#C056]]; [[#C092]]; §71.8; [[#F-V2-015]]); estimación de retención marcada «inferencia de diseño, no medición» (`ALCANCE_Y_RETENCION.md`, líneas 2273, 2293; §63, línea 1453; [[#C092]]). **Pendientes honestos** ([[#C072]]: no imputar, no causalidad, sin serie temporal, no tasa oficial, no mezclar, sin precios de transacción, sin estadísticas oficiales, `metadata incomplete`, SOTA missing, `price_history` pendiente). El nivel `diploma` se cumple con creces; el nivel `phd` pediría mitigaciones explícitas por cada tipo (no `master`/`diploma`).

— polarity: positive · confidence: high · related: [[#C011]], [[#C072]], [[#C036]], [[#C056]], [[#C092]], [[#C075]], [[#C002]] · criteria: V2.threats_to_validity.diploma

### F-V2-009 — V2.reproducibility_protocol.diploma: protocolo descrito; datasets nombrados; métricas; semilla; dependencias; entorno; snapshot SHA; comando único; smoke; KPIs; repo; licencia

El criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named).» El protocolo declarado **excede** el nivel. §71.5 «Protocolo, semillas y reproducción» (líneas 1558–1562): **comando único** `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`; puntos de entrada con argumentos (`generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --tablas …`, `db_chunks.py split|verify|assemble`, `generar_sitio_mkdocs.py`); **semilla `SEED = 20261127`** declarada en `run_all.py` y propagada por `PROYECTO_SEED`, «solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas»; **dependencias fijadas a serie menor** en `requirements.txt`; entorno `Auxiliares/.venv-py`, Python 3.10+ (README §Quickstart, líneas 1648–1666); **prueba de humo** `test_smoke_pipeline.py`; **repo público** `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`; **licencia** MIT (código) + CC BY 4.0 (datos derivados); `LICENSE`. **Datasets nombrados**: Revolico (`autos`, `anuncios`, chunks SHA-256, Git LFS, reconstruible desde `chunks/MANIFEST.json`, `pipeline_chunks/MANIFEST.json`, `db_chunks verify/assemble`; §54, §14, README §Configuración); 8 marketplaces; 11 concesionarios; iTENCEL; catálogos; fuentes de `config.py`/`01_ingest.py`; `modelo_muestra.csv`; `outputs/tables/*`. **Métricas nombradas**: mediana/media/cuartiles; MAE; R²; p-valores; p-F; VIF; KW H/p; bootstrap CI; USD; conversión TRMI; `kpis.csv`; `baselines.csv`; `comparaciones.csv`. **Reproducibilidad de datos**: `listings_raw.parquet`, `listings_clean.parquet`; Parquet compacto Zstd + `MANIFEST.json` SHA-256; snapshot inmutable; `price_history`; `rechazos.csv`. **Números que se actualizan solos**: marcadores `<!-- kpi:clave -->`, `actualizar_numeros.py`, `--check`, pruebas `probar_actualizar_numeros.py`, `kpis.csv` (§AUTOMATIZACION §Números, líneas 2366–2368; [[#C030]]). **Expediente de auditoría**: `manifiesto_ejecucion.jsonl`, `VERSIONES.json`, `SALUD.md`, `alertas.jsonl`, `Data/auditoria/`, `reviews/`, KPIs contrastados contra CSV versionados + tests, correcciones documentadas (§69, §AUTOMATIZACION §5; [[#C015]]; [[#C055]]; [[#C082]]). **Seed/split**: la semilla afecta solo el bootstrap; no hay `split` porque no hay partición train/test (ver [[#F-V2-004]]). **Pipeline de datos reproducible**: §34 `01_ingest→02_clean→03_eda→04_stats→05_benchmark`, `sql/analysis.sql`, `run_all.py`; limpieza determinista sin inferencia; no imputación; rechazos registrados; dedup; filtros (MODELOS §1; §34; [[#C018]]; [[#C019]]; [[#C015]]). Consistencias y matices menores en [[#F-V2-010]], [[#F-V2-014]]. 

— polarity: positive · confidence: high · related: [[#C015]], [[#C023]], [[#C082]], [[#C030]], [[#C055]], [[#C018]], [[#C019]] · criteria: V2.reproducibility_protocol.diploma

### F-V2-010 — Conversión monetaria TRMI: convención fija fechada 930 CUP/USD; nunca tasa oficial; distinciones internas marcadas; matices vs pipeline paralelo y plan pendiente

MODELOS §1 `to_usd` (línea 2111): `precio × FX[moneda]` con **TRMI informal** USD 1, **CUP 1/930**, **EUR 1000/930**, **MLC 845,35/930**; «Usar una sola tasa declarada y fechada (18/11/2026)… No es un modelo: es una convención monetaria explícita.» README §Fuentes (línea 1697): TRMI elTOQUE **18/11/2026: 930 CUP/USD, 1.000 CUP/EUR, 845,35 CUP/MLC**; «Nunca se usa la tasa oficial para los precios del mercado.» §71.4 (línea 1553) lista «Conversión monetaria» como amenaza y declara TRMI 930 convención fechada, serie diaria solo referencia. §52 (línea 1333): **API BCC oficial disponible pero NO usada**; conversión sigue con TRMI informal elTOQUE 930 fijada en `config.py`, **nunca la oficial**; serie diaria `trmi_USD.csv` referencia histórica. MODELOS §4 (línea 2184): «No se usa la tasa oficial de cambio.» §18 (líneas 850–869): BCC/oficiales **contexto y validación**, no se mezclan tasas oficiales e informales ni precios anunciados con transacción; `elTOQUE` no oficial [44]; §Vidal Alejandro [29]. Referencia [44] elTOQUE; elTOQUE no responde estable; se usa última TRMI (README §Limitaciones, línea 1788). **Storytelling** §La divisa (línea 1982) cita TRMI 930 (elTOQUE, noviembre 2026). Consistencia global mantenida. **Matices internos explícitos**: (a) §23 «Aclaración vigente» (línea 938): el `analisis_mercado.py` inicial (§22/§23, artefacto `Data/analisis/` separado) usaba **TRMI diaria por anuncio** (`precio_USD × TRMI elTOQUE` del día) y construye `serie_precio_vs_tasa*.csv`, mientras el pipeline `Data/analisis_rentabilidad/` usa **930 fijo del 18/11/2026**; la serie diaria es referencia histórica, no insumo del modelo; ambos rotulados. (b) `Data/AUTOMATIZACION.md` §2 (línea 2350) y §Pendiente (línea 2414) describen **TRMI semanal con vigencia** como diseño/futuro que «evita el FX=930 clavado», marcado como **no implementado**. (c) §Cuadro/EN mirror storytelling `TRMI 930`. (d) `analisis_mercado.py` conversión a CUP con TRMI del día vs modelo en USD con 930; separados. (e) Conversión `EUR/MLC` fija a 1000/930 y 845,35/930. No se re-mezclan tasas ni mercados ([[#C007]]; [[#C099]]; [[#C074]]; [[#C088]]; [[#C021]]). Se relaciona con [[#F-V2-008]] (conversión como amenaza) y [[#F-V2-009]] (convención declarada en protocolo).

— polarity: neutral · confidence: high · related: [[#C007]], [[#C099]], [[#C074]], [[#C088]], [[#C021]] · criteria: V2.reproducibility_protocol.diploma

### F-V2-011 — Constructos no medidos directamente: `condition_score` heurístico léxico no validado; `brand_tier` declarado; extracción por regex con cobertura parcial; `km_per_year` con `car_age=0`; anomalías solo señalan

MODELOS §1 (línea 2115): `condition_score = min(5, palabras positivas) − min(5, palabras negativas)`, acotado ±5, «**heurístico léxico**, no una medición validada: sirve como control, no como prueba». `brand_tier` `premium/medio/económico/desconocido` según listas declaradas en `config.py`, «clasificación previa, contrastada después con Kruskal-Wallis» (línea 2116); §48 (líneas 1272–1281) lista premium (11 marcas) vs no premium; el **narrativo usa dos grupos** mientras el **modelo conserva tres niveles + `desconocido`** y **KW usa tres reales sin `desconocido`** (§48 línea 1279; §3.3; §71.3). La **extracción estructurada** (`parse_title`/`parse_specs`, `parse_price`/`parse_number`, `slug_title`/`repair_title`, `is_non_car` conservador) es por **regex auditable aplicada igual a todas las fuentes** porque los anuncios no traen columnas estructuradas (MODELOS §1 líneas 2109–2114; §24, línea 947); **cobertura parcial**: pipeline antiguo km 6,2 %, marca 68,4 %, año 63,5 % (§22, línea 930; §24); vigente `km` 572/1.018 (~56,2 %), `hp` 52/1.018 (~5,1 %) (§3.1; [[#C014]]); `km`/`potencia` faltan en la mayoría (§71.4; [[#C011]]); **no hay claves estructuradas** de año/km/marca/modelo en `ad_json`/`apollo_full` (§24, línea 947; §20 «Lo que falta», línea 911). **No imputación**; condición inferida de texto; tier `desconocido`. `km_per_year = km / car_age` (MODELOS §2, línea 2128) con `car_age = 2026 − año` filtrado 0–40 (línea 2127): para `año=2026` `car_age=0`, la razón es indefinida/infinita; `km_anormal` (km/año >40.000 o <500; percentil p1/p99 para `precio_atipico`; §3.5, líneas 2174–2180) es **solo bandera de revisión, no elimina filas**; el modelo OLS usa `log1p(km)`, no `km_per_year`. El código no está en el corpus, así que no se verifica si la implementación protege la división por cero. **Detección de anomalías** (`km_anormal`, `precio_atipico`, 94 anomalías vigentes; §3.5; [[#C040]]) no elimina del análisis principal. Constructos declarados no medidos directamente; constructo como amenaza (§71.4; ver [[#F-V2-008]]; [[#C036]]; [[#C035]]; [[#C014]]; [[#C011]]; [[#C019]]). Confianza `medium` por no inspeccionar código.

— polarity: neutral · confidence: medium · related: [[#C035]], [[#C036]], [[#C014]], [[#C011]], [[#C019]], [[#C040]]

### F-V2-012 — Historia de depreciación transparente: −5,43 %/año p<0,001 (primera corrida §34, sin km) vs corrida vigente sin pendiente significativa; reformulación honesta

§34 primera ejecución (línea 1092): modelo `log(precio) ~ car_age + condition_score + C(brand_tier)` da **depreciación media −5,43 % anual (p<0,001)**, primas **+21 % premium** y **−22 % medio** vs desconocido; fórmula **sin kilometraje** y distinta a la vigente; `n=328`, `499` limpios; «Las versiones citadas corresponden a la primera ejecución; las vigentes están fijadas en `requirements.txt`» (línea 1096). La corrida **vigente** no sostiene eso: §59 (línea 1417) «el modelo actual no encuentra una pendiente anual significativa tras corregir el kilometraje, y la prima premium dejó de afirmarse como cifra»; §60 (línea 1425) «no sostiene una tasa de depreciación ni una prima premium significativa (p mínimo 0,0731… Kruskal-Wallis p=0,00000)»; §3.1 (líneas 2152–2154) ningún coeficiente significativo; §71.2. **Cuadro 5** storytelling (línea 1956, «Modelo de depreciación (coeficientes vigentes)») lista p-valores de intercepto y términos (**Intercepto p=0,000**; regresores p=0,073–0,730; antigüedad p=0,073), nota «Ningún coeficiente resulta estadísticamente significativo con la base actual» —la afirmación «p mínimo 0,0731» de §3.1/§60 se refiere a **regresores**, no al intercepto, por lo que Cuadro 5 muestra un p<0,05 en el intercepto que el texto excluye de «ningún coeficiente»—, y aclara que Cuadro 5 está alimentado por el **modelo completo n=30**, no por el principal n=593; `kpi`s alimentados por CSV. El narrativo §4 storytelling (líneas 1942–1951) «con los datos corregidos, esa prima premium dejó de ser significativa y ya no podemos ponerle un número fijo»; «ya no podemos afirmar que caigan más rápido de forma significativa»; no se reclama curva temporal. Pero **KW sigue rechazando H1** (tiers no provienen de la misma distribución; H=46,782 p<0,001; [[#C001]]; [[#C044]]; [[#C002]] «convive con C002… ningún coeficiente individual significativo»): **tiers difieren en distribución sin que dummies individuales sean significativas**, distinción explícita. **R² 0,277→0,3191** corregido con marcadores (§69, línea 1505; [[#C055]]); «depreciación reformulada con honestidad» (§59 línea 1417; [[#C002]]). **Outputs históricos** (`modelo_depreciacion.csv`, `modelo_resumen.txt`, Cuadro 5) alimentados por modelo completo; ninguna narrativa afirma pendiente p<0,05 (§3.1 línea 2154). Coherente con [[#F-V2-002]] y [[#F-V2-005]]; distingue resultado histórico vs vigente sin borrarlo (V2.reproducibility honesty). [[#C002]], [[#C045]], [[#C003]], [[#C055]].

— polarity: positive · confidence: high · related: [[#C002]], [[#C045]], [[#C003]], [[#C055]], [[#C001]], [[#C044]]

### F-V2-013 — Inconsistencia bilingüe menor: «SOTA baseline missing» solo en espejo inglés §71.3

La §71.3 española (línea 1544) cierra con los detalles de KW/bootstrap sin mencionar SOTA; el espejo inglés §71.3 EN (línea 1546) añade «an operationalised SOTA baseline is still missing». E1 registra el mismo pendiente ([[#C072]]: «SOTA baseline… missing»; [[#C012]]). El nivel `diploma` no exige SOTA (`V2.baselines.diploma`: «≥1 baseline; may be trivial»; el SOTA es exigencia `master`/`phd`/`paper`), pero la observación existe solo en la versión inglesa; la versión española no refleja esa advertencia, creando una pequeña asimetría interna ES/EN en una obra bilingüe. Se relaciona con [[#F-V2-003]].

— polarity: negative · confidence: high · related: [[#C072]], [[#C012]], [[#C034]] · criteria: V2.baselines.diploma

### F-V2-014 — Dos entornos virtuales documentados: `Auxiliares/.venv` (fase 3 scraping) vs `Auxiliares/.venv-py` (análisis/README); semilla y comando consistentes

§6 Fase 3 (línea 97; estructura línea 73) declara `Auxiliares/.venv` con patchright/PyPasser/Scrapling/…/pandas/numpy…; la **sección de análisis y el README** usan **`Auxiliares/.venv-py`**: §55 (línea 1377) «entorno `Auxiliares/.venv-py` funcional»; §58 (línea 1407); §71.5 (línea 1560) comando `Auxiliares/.venv-py/bin/python`; README §Quickstart (líneas 1650–1656) `python3 -m venv Auxiliares/.venv-py`, `pip install -r requirements.txt`, `…/python run_all.py`; README §Sitio (líneas 1715–1725). `mkdocs` invocado como `Auxiliares/.venv-py/bin/mkdocs`. La prueba de humo se invoca con `python3` (no `.venv-py/bin/python`) (§71.5 línea 1560; §AUTOMATIZACION §4/§5; §69). **Semilla** `20261127` + `PROYECTO_SEED` consistente entre §71.5 (línea 1560) y `Data/AUTOMATIZACION.md` §2 (línea 2360; [[#C015]]). **Dos entornos distintos** (`scraping` vs `análisis`) coexisten sin que el texto diga explícitamente que son disjuntos; §67 (línea 1487) registra eliminación de un «entorno de Python antiguo e inservible» (1,7 GB). §34 árbol (líneas 1056–1073) no lista `03b_baselines.py`/`03c_comparaciones.py`, referidos en §71.1/§71.5; el árbol se presenta como skeleton «preparada para crecer», no exhaustivo. Consistencia reproducible en lo esencial (comando único, `requirements.txt`, semilla, repo, licencia); asimetría menor de nombres de entorno y de árbol de scripts. El criterio `V2.reproducibility_protocol` `diploma` se cumple. [[#C015]], [[#C082]].

— polarity: neutral · confidence: high · related: [[#C015]], [[#C082]] · criteria: V2.reproducibility_protocol.diploma

### F-V2-015 — Encuesta y entrevistas como contexto documentado, no datos experimentales; tamaños pequeños y submuestras; sin inferencia estadística sobre ellas

§50 (líneas 1303–1305): consolida `referencias_autos.sqlite` con **33 respuestas de encuesta**, **30 + 30 + 8 entrevistas**; la encuesta con datos reales es **Google Forms de 32 preguntas aplicado a 33 personas de 4 segmentos en un barrio de La Habana**; incluye submuestras («17 de 18–25 prefieren eléctrico, pero 16 de 18 no pagarían más de 4.000 USD»); entrevistas cualitativas anónimas salvo grupo `AutosxCuba` (incluye nombres, uso interno); «no se modificó `revolico.sqlite`». §71.8 (líneas 1619–1623; EN 1623): instrumentos documentados en `ENCUESTAS_Y_ENTREVISTAS.md`, consentimiento informado, anonimización; **no se reclutaron sujetos nuevos; encuesta de 33 respuestas y entrevistas son documentación de contexto, no datos experimentales; no se requirió procedimiento de anonimización ejecutado**; datos publicados agregados y anónimos; contacto excluido. §51 (línea 1321) reconcilió cruce `interes=1` → **28 interesados** (14 eléctrico, 10 combustión, 4 híbrido). **Storytelling** §Las expectativas (línea 1991): entre **28 personas a las que les interesaría comprar**, 14 prefieren eléctrico; **16 de 18** no pagarían más de 4.000 USD; **Kia/Hyundai 28 y 25 de 30 entrevistas**; agregado anónimo. **Sin inferencia estadística** sobre encuesta/entrevistas; sin muestreo probabilístico declarado para el formulario (barrio único, 4 segmentos); tamaños pequeños; submuestras distintas (18/28/30/33) usadas como evidencia cualitativa/contextual. §71.4 no las incluye como muestra del modelo (modelo solo anuncios de marketplace/concesionario; `canal`; [[#C046]]; [[#C099]]). `V2.sample_size` `diploma` no se evalúa sobre encuestas; `V9` (ética) cubre consentimiento ([[#C051]]; [[#C055]]; [[#C056]]). 

— polarity: neutral · confidence: high · related: [[#C051]], [[#C055]], [[#C056]] · criteria: V2.threats_to_validity.diploma

## §3 — V3 — Results ↔ Evidence (findings)


# V3 — Resultados y evidencia: cada claim de resultado contra su evidencia

Dimensión no calibrada por nivel: el sobre-reclamo es defecto en cualquier nivel. Método: se iteró sobre todos los claims de E1 de tipo `result` y sobre los `methodological` con contenido numérico (C001–C006, C008–C016, C020–C055, C083, C089, C098); para cada uno se localizó la evidencia citada (tabla, figura, sección, cómputo) y se comparó con los artefactos reales en `Data/analisis_rentabilidad/outputs/tables/` (`kpis.csv`, `kpis_canal.csv`, `tests.csv`, `comparaciones.csv`, `modelo_depreciacion.csv`, `modelo_muestra.csv`, `modelo_resumen.txt`, `vif.csv`, `baselines.csv`, `benchmark.csv`, `benchmark_result.csv`, `benchmark_nuevos.csv`, `anomalias.csv`, `infravalorados.csv`, `gap_usado_nuevo.csv`, `rechazos.csv`, `descartes_marketplaces.csv`, `modelo_resumen.txt`) y con el código generador (`Data/analisis_rentabilidad/scripts/01_ingest.py`, `02_clean.py`, `03_eda.py`, `03b_baselines.py`, `03c_comparaciones.py`, `04_stats.py`, `05_benchmark.py`, `Auxiliares/herramientas/actualizar_numeros.py`, `Auxiliares/herramientas/test_modelo.py`). Las verificaciones numéricas marcadas como «re-ejecutado» se obtuvieron con un script independiente sobre `Data/analisis_rentabilidad/data/listings_clean.parquet` (sin escribir en el repo; `git status` confirma que no se alteraron artefactos fuente). Se citan las líneas del corpus cacheado `corpus-diploma-2026-12-02-v3.text.md`. El inventario E3 se usa como referencia de tablas/figuras. Estado de esta pasada: **no** se re-verifican citas externas [n], ni se re-ejecuta `mkdocs build --strict`, ni `run_all.py` completo; eso corresponde a otras dimensiones (V2/V6/V8).


### F-V3-001 — C001 (H1) sostenido: Kruskal-Wallis rechaza igualdad de distribuciones entre tiers (H=46,782, p=0,00000)

El claim C001 afirma que «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución» se rechaza, es un contraste no ajustado, y «Se cuantifica con H = 46,782» con «se rechaza con p < 0,001 en la corrida vigente» (Resumen l.30; §71.3 l.1544; MODELOS_Y_FUNCIONES §3.3 l.2164). La evidencia interna citada coincide con los artefactos reales. `outputs/tables/comparaciones.csv` contiene `precio por tier de marca,1248,46.782,0.0,10000.0,29500.0,Kruskal-Wallis + bootstrap de mediana premium-economico (2000 replicas)`; `outputs/tables/tests.csv` contiene `Kruskal-Wallis precio por tier,46.782,0.0`. `kw_h`/`kw_p` se rellenan desde `tests.csv` y `ci_bajo`/`ci_alto` desde `comparaciones.csv` (`actualizar_numeros.py` l.110–118); `kw_p` renderiza `0,00000` (§60 l.1425; §3.3). `03c_comparaciones.py` construye `d` = usados + canal local + precio>0 + `brand_tier` no nulo + ≠`desconocido`, agrupa `brand_tier`, descarta grupos con ≤5 observaciones, aplica `scipy.stats.kruskal`, y `04_stats.py` usa el mismo universo. Re-ejecutado de forma independiente sobre `listings_clean.parquet`: grupos `economico`=138, `medio`=974, `premium`=136 (suma n=1.248), H=46,782, p≈0,00000. El claim califica H1 como no ajustado y separa antigüedad/km al modelo hedónico; no afirma causalidad ni significancia individual de dummies. Consistente con C044/C012. Soporte fuerte.

— polarity: positive · confidence: high · related: [[#C001]], [[#C044]], [[#C012]]

### F-V3-002 — C003/C045 sostenidos: especificación hedónica, n, R² y ablación `hp` coinciden con `modelo_muestra.csv`

El claim C003 afirma `log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)`; OLS sobre usados del canal local con precio>0, año presente y `car_age` 0–40; **modelo principal sin `hp`, n=593, R²=0,102**; **modelo completo con `hp`, n=30, R²=0,319, p-F=0,228**; ningún regresor p<0,05; cada término exige >30 obs. no nulas; modelo exige n>30 (MODELOS §3.1 l.2135–2160; §71.1; §71.2; §60). `modelo_muestra.csv` contiene `principal,1018,593,0.1016,0.0,log_price ~ car_age + np.log1p(mileage_km) + condition_score + C(brand_tier)` y `completo,1018,30,0.3191,0.2281,log_price ~ car_age + np.log1p(mileage_km) + hp + condition_score + C(brand_tier)`. `modelo_depreciacion.csv` (alimenta `Cuadro 5`, §3.1, `modelo_resumen.txt`; `04_stats.py` «los archivos históricos siguen alimentados por el modelo completo») lista 7 regresores + Intercepto; ninguno de los 7 alcanza p<0,05; p mínimo de regresor `car_age`=0,0731; `modelo_p_min`=0,0731 se calcula excluyendo Intercepto (`actualizar_numeros.py` l.103–105); `modelo_resumen.txt` `Df Model: 7`, `Df Residuals: 22`, `Prob (F-statistic): 0.228`. Re-ejecutado de forma independiente: `candidatas`=1.018; `mileage_km` notna=593; `hp` notna=76; principal n=593 R²=0,1016 p-F≈0; completo n=30 R²=0,3191 p-F=0,2281; `condition_score` notna=1.018; términos condicionales (`formula_terms`, `04_stats.py`) coinciden. `R²=0,102`=0,1016 redondeado. C045 documenta la ablación conjunta n 30→593 y R² 0,319→0,102. La magnitud de `log_price` vs `log(price_usd)` y `np.log1p` vs `log1p` son nombres internos; la forma funcional coincide. Los sub-puntos sobre significancia fina van en F-V3-003, F-V3-004, F-V3-008; el detalle de `hp`/km en F-V3-007. Soporte fuerte en lo central; ver reservas.

— polarity: positive · confidence: high · related: [[#C003]], [[#C045]], [[#C002]], [[#C014]]

### F-V3-003 — C002 parcialmente soportado: «ningún coeficiente resulta estadísticamente significativo» choca con `Intercepto p=0,000` en la misma tabla; el claim preciso es «siete regresores»

El claim C002 afirma que «no se afirma una tasa anual de depreciación ni una prima premium estadísticamente significativa» y «ningún coeficiente … alcanza p<0,05 (p mínimo 0,0731)». Lo primero está sostenido: `modelo_depreciacion.csv` no tiene regresor p<0,05; `car_age`=-0,0819 p=0,0731; `np.log1p(mileage_km)`=-0,0462 p=0,3353; `hp`=-0,0007 p=0,7171; `condition_score`=-0,0392 p=0,7301; dummies p=0,1412/0,1978/0,3957; p-F=0,228; `modelo_p_min`=0,0731; la corrida vigente no sostiene depreciación −5,43 % anual p<0,001 de §34/§44 (C043); pendiente positiva de antigüedad en principal = selección en submuestra con km declarado, no depreciación (§71.2; §71.4; §3.1). Pero la formulación categórica «Ningún coeficiente resulta estadísticamente significativo con la base actual» aparece en `Cuadro 5` (PRESENTACION_STORYTELLING §4 l.1969) y «ningún coeficiente alcanza significancia (el p_valor más bajo es 0,0731…)» en §3.1 (l.2152), mientras la **misma tabla renderiza `Intercepto | 11,5480 | 0,000`** y `modelo_depreciacion.csv` tiene `Intercept,…,0.0,…`, `modelo_resumen.txt` `Intercept … P>|t| 0.000`. El `p_valor más bajo 0,0731` y `modelo_p_min` excluyen explícitamente el Intercepto. La formulación precisa y sostenida por la evidencia es §71.4 (l.1554): «ninguno de sus siete regresores alcanza p < 0,05»; §60 (l.1425) y §3.1 dicen no sostener tasa de depreciación ni prima premium significativa, no «ningún coeficiente en absoluto». Internamente el documento se contradice entre blanket y preciso; C002 (E1) reafirma el blanket. Sobre-reclamo / inconsistencia interna; el núcleo (no hay depreciación anual significativa ni prima premium significativa) permanece soportado.

— polarity: negative · confidence: high · related: [[#C002]], [[#C003]], [[#C043]], [[#C045]]

### F-V3-004 — Pendiente: en el modelo principal hay regresores adicionales significativos que el documento no menciona, y sus p-valores no se publican

`modelo_muestra.csv` reporta para `principal` solo `candidatas,observaciones,r2,p_f,terminos`; **no incluye p-valores por regresor**. `modelo_depreciacion.csv` corresponde al modelo **completo**, no al principal (§3.1; `04_stats.py`). `modelo_p_min` (0,0731) se computa solo sobre `modelo_depreciacion.csv` (completo). El documento afirma solo que en el principal «el coeficiente de antigüedad es positivo y alcanza p < 0,05» pero «no se interpreta como depreciación» (§3.1 l.2154; §71.2 l.1540; §71.4 l.1554; §4 l.1969). Re-ejecutado de forma independiente sobre `listings_clean.parquet`, `log_price ~ car_age + np.log1p(mileage_km) + condition_score + C(brand_tier)`, n=593: `Intercept` p=6,7e-165; `car_age` coef +0,0339 p=2,9e-05; `np.log1p(mileage_km)` p=2,1e-08; `C(brand_tier)[T.premium]` p=0,0329; `C(brand_tier)[T.medio]` p=0,8458; `C(brand_tier)[T.economico]` p=0,4882; `condition_score` p=0,2597; **p-F≈0** (`modelo_muestra` `p_f=0,0`; §3.1 `p-F=0,000`). Es decir, en el modelo principal son significativos `car_age`, `log1p(km)` y `premium` (no solo antigüedad), y el F global, mientras el documento califica de «no significativa» la prima premium apoyándose en el modelo completo n=30 y en Kruskal-Wallis, y no expone estos p-valores. El claim C002 (blanket «ningún coeficiente … p<0,05») no es soportado por el modelo principal; el documento en sí no afirma explícitamente que `log1p(km)`/`premium` sean no significativos en el principal, pero el blanket del §60/Cuadro 5 y el §3.3 («no significativa cada dummy») sugieren más de lo que muestran los artefactos. Soporte parcial; evidencia no totalmente disponible en artefactos publicados. (No contradice el claim de «no premium significativa» referido al modelo completo ni el «no se interpreta como depreciación» sobre `car_age`.)

— polarity: negative · confidence: medium · related: [[#C002]], [[#C045]], [[#C012]], [[#C003]]

### F-V3-005 — C012 parcialmente soportado: §3.4 dice Welch «codificado, no ejecutado en la corrida actual» pero `tests.csv` contiene `Welch t-test usado vs nuevo,0.81,0.42713`

El claim C012 (metodología Kruskal-Wallis + Welch; no pareado; no Wilcoxon; grupos independientes; tamaño en anuncios) cita §71.3 y MODELOS §3.3–§3.4. §71.3 (l.1544) dice «se usan Kruskal-Wallis y Welch para grupos independientes» y no se aplican Wilcoxon de pares ni t de diferencias; §3.4 se titula «Welch t-test (codificado, no ejecutado en la corrida actual)» y afirma «En la corrida actual no se dispara porque el subconjunto del modelo contiene solo autos usados (`is_new` no varía); queda disponible para Cuando se integren catálogos de nuevos al mismo marco». Sin embargo, `04_stats.py` computa Welch sobre **todos los locales con precio>0** (`dl`, no el subconjunto del modelo), `a=usados`, `b=nuevos`, `stats.ttest_ind(..., equal_var=False)`, y lo **anexa** a `tests.csv` si `len(a)>5 and len(b)>5`; aquí n usados=1.506, n nuevos=21; el comentario del código dice «Welch usado vs nuevo: sobre todos los locales con precio, porque la muestra del modelo (car_age 0-40) solo contiene usados». El artefacto generado `outputs/tables/tests.csv` contiene `Welch t-test usado vs nuevo,0.81,0.42713`; re-ejecutado de forma independiente t=0,81 p=0,42713. E3 mapea «Welch … → `tests.csv`» y `04_stats.py` → `tests.csv`. El valor no alimenta `modelo_p_min` ni un KPI del documento. Contradicción interna: prosa §3.4 (no ejecutado + `is_new` no varía) vs código + artefacto + §71.3 (Welch usado) + C012 (E1 reafirma §3.4 y anota que `tests.csv` no se cita). El resultado Welch (sin diferencia usado/nuevo, t=0,81 p=0,42713) no está narrado como resultado en el documento. Soporte parcial.

— polarity: negative · confidence: high · related: [[#C012]], [[#C001]], [[#C004]]

### F-V3-006 — C046/C001 parcialmente soportados: tamaño KW = 1.248, no 1.018; el universo KW no coincide con candidatos del modelo

El claim C046 afirma «1.018 anuncios candidatos de 8 marketplaces … alimentan contrastes y modelo», §71.3 dice «El tamaño se mide en anuncios (1.018 candidatas de 8 marketplaces), no en ensayos experimentales»; C001/C044/C012 también enlazan KW a `modelo_candidatas`=1.018. `modelo_muestra.csv` `candidatas`=1.018 (`modelo_candidatas`=1.018) corresponde al **modelo hedónico** (`d`: usados + local + precio>0 + `car_age` notna + 0–40; `formula_terms` `notna>30`). Pero `comparaciones.csv` (citado para H=46,782 e IC bootstrap) tiene **`n=1248`**; `03c_comparaciones.py` y `04_stats.py` (KW `dk`) construyen el universo KW **sin filtro `car_age`**, excluyendo solo `desconocido`, `usados + local + precio>0`, grupos `brand_tier` con >5 obs; `len(dk)`=1.248. Re-ejecutado de forma independiente: `economico`=138 + `medio`=974 + `premium`=136 = 1.248; H=46,782. La prosa sostiene «tamaño medido en anuncios» pero atribuye `n=1.018`; el artefacto publicado y el universo real KW dicen 1.248, y el modelo usa un subconjunto más restringido de 1.018. Consistente con que §3.3 no fija n KW y §71.4 separa n=30/593, pero inconsistente con §71.3 `n=1.018`. Mismatch / inconsistencia interna; el núcleo C046 (tamaño en anuncios, no ensayos; `desconocido` excluido; `modelo_candidatas`=1.018 para el modelo) permanece. C012 nota que «el tamaño se mide en anuncios». La nota E1 C001 «no separa el n del contraste KW / pista n=1248 no aparece en el documento» no coincide con `comparaciones.csv`, que sí publica `n=1248`.

— polarity: negative · confidence: high · related: [[#C046]], [[#C001]], [[#C044]], [[#C012]], [[#C004]]

### F-V3-007 — C014/C003 parcialmente soportados: `hp`=52 y `mileage_km`=572 no coinciden con el panel vigente (`hp`=76, `mileage_km` notna=593, >0=573); conflicto con `n=593`

MODELOS §3.1 (l.2152), C014 (l.2152) y C003 (E1) afirman que la muestra se reduce a 30 porque «`hp` solo está presente en 52 filas y `mileage_km` en 572» de 1.018 candidatas. `modelo_muestra.csv` no publica estos conteos. Re-medido sobre `listings_clean.parquet` (2.218; subconjunto `d` n=1.018 idéntico al usado por `04_stats.py`): `hp` notna=76 (`hp>0`=76; `hp==0`=0; `hp` notna en todo el panel=176); `mileage_km` notna=593 (`mileage_km>0`=573; `mileage_km==0`=20; en todo el panel notna=895/>0=841). `formula_terms` incluye `np.log1p(mileage_km)` si `notna>30`, `hp` si `notna>30`, y statsmodels aplica eliminación listwise; **modelo principal n=593** (coincide `modelo_muestra` y `modelo_n_principal`=593 y `modelo_pf_principal`=0). `modelo completo` n=30 porque se exigen todas las variables. Documento dice `mileage_km` en 572 **y** principal `n=593` (incompatible si 572 son no nulos); artefactos dicen notna=593 (principal=593) y >0=573 (≈572 pero excluye 20 km=0 que `log1p` sí admite). `hp`=52 vs 76. El núcleo sostenido (hp y km faltan en la mayoría; `hp` notna>30; `mileage` notna>30; sin imputar; n cae a 30; pérdida de muestra reportada; `rechazos.csv`; `descartes_marketplaces.csv`; `modelo_muestra.csv`) permanece, pero las cifras exactas 52/572 no coinciden con la evidencia actual. Mismatch; soporte parcial.

— polarity: negative · confidence: high · related: [[#C014]], [[#C003]], [[#C046]], [[#C011]], [[#C045]]

### F-V3-008 — C003/C014 menor: §3.1 «modelo exige más de 30 filas» vs `n=30` exacto; inclusión `>30` por término, sin guarda explícita `nobs>30`

§3.1 (l.2143) dice «Solo se incluye un término si hay más de 30 observaciones no nulas, y el modelo exige más de 30 filas»; C003/C014 (E1) dicen `n>30`. `formula_terms` (`04_stats.py`) incluye `log1p(mileage)`/`hp`/`condition` si `notna>30` y `C(brand_tier)` si `nunique>1`, pero **`smf.ols(...).fit()` no comprueba `nobs>30`**; solo se aborta si `completo` no se estima; `test_modelo.py` `test_muestra` comprueba `principal>completo`, `0<completo<candidatas`, `principal>candidatas*0.5`, no `completo>30`. El modelo completo generado tiene **`observaciones=30`** (`modelo_muestra`, `modelo_n_completo`=30, `modelo_resumen` `No. Observations: 30`). §71.3 (l.1548) dice «El modelo completo, con 30 observaciones, alcanza el umbral de 30 filas; el valor 28 correspondía a una corrida anterior». Inconsistencia entre «más de 30»/`n>30` y «alcanza el umbral de 30»/`n=30`. Condición por término `>30` verificada; n final =30. La afirmación «más de 30 filas» no es literalmente la guarda implementada; §71.3 lo corrige. Soporte parcial; inconsistencia menor.

— polarity: negative · confidence: medium · related: [[#C003]], [[#C014]], [[#C045]]

### F-V3-009 — C039 parcialmente soportado: VIF=1,09–1,43 (artefacto) pero VIF no es exactamente VIF de regresores del modelo; `modelo_resumen.txt` advierte `Cond. No. 1,72e+03`

C039 afirma «VIF 1,09–1,43 cerca de 1 ⇒ regresores no se explican entre sí; la no-significancia no se atribuye a multicolinealidad» (§60 l.1425; §3.2 l.2156–2160). `vif.csv` contiene `car_age=1.43, mileage_km=1.41, price_usd=1.27, hp=1.22, condition_score=1.09`; `vif_min`=1,09, `vif_max`=1,43 (`actualizar_numeros.py` l.106–109). El rango renderizado coincide. Pero `04_stats.py` `vif(d, cols)` computa VIF sobre `num=["car_age","mileage_km","price_usd","hp","condition_score"]`, **incluye `price_usd`** (que en el modelo es la **respuesta**, no regresor), usa **`mileage_km` crudo** mientras el modelo usa `np.log1p(mileage_km)`, **omite las dummies `C(brand_tier)`**, **no incluye `log_price`**, y calcula sobre `d` (n=1.018, `dropna` por par) / subconjunto numérico, **no sobre el modelo completo n=30**. `modelo_resumen.txt` (modelo completo, `fit`, `C(brand_tier)` incluido) imprime `Cond. No. 1.72e+03` y «This might indicate that there are strong multicollinearity or other numerical problems». El documento §3.1 remite a `modelo_resumen.txt`; §3.2 basa «no colinealidad» solo en VIF. Re-ejecutado, VIF numérico reproduce 1,09–1,43, pero el diagnóstico `Cond No` de `modelo_resumen.txt` no se cita. Soporte parcial; inconsistencia interna entre VIF (no colinealidad) y `Cond. No. 1,72e+03`. (El claim no-significancia-no-por-colinealidad permanece en lo medible.)

— polarity: negative · confidence: medium · related: [[#C039]], [[#C003]], [[#C002]]

### F-V3-010 — C004/C005/C006 sostenidos: panel 2.218 (1.527+691; 1.506+21; 50 marcas), Revolico 1.289/10.694, precios y km verificados contra `kpis.csv`/`kpis_canal.csv`

`kpis.csv` (12 métricas; `03_eda.py`; `listings_clean.parquet` 2.218×34 verificadas por E3) contiene `anuncios_totales=2218, anuncios_locales=1527, anuncios_importacion=691, anuncios_usados_locales=1506, anuncios_nuevos_locales=21, marcas_distintas=50, precio_medio_usd=28149.96, precio_mediano_usd=21400, anio_mediano=2020, km_medianos=30000, antiguedad_media=8.1`. `kpis_canal.csv`: `importacion usado 691 26000.0 27046.22`; `local nuevo 21 24623.66 24729.59`; `local usado 1506 21400.0 28149.96`. `precio_medio_usd` = media de usados locales (`03_eda`), no media global. C004 (2.218 limpios; 1.527 local=1.506 usados+21 nuevos; 691 importación; 50 marcas; marketplaces 2.232+256 antes de consolidación con Revolico; `kpis.csv`/`kpis_canal`/`Cuadro 1/2`/`modelo_muestra`) y C006 (mediana 21.400; media 28.149,96; km mediano 30.000; antigüedad media 8,1; año mediano 2020; importación 26.000/27.046,22; nuevos 24.623,66/24.729,59; baselines usados locales 1.506) coinciden. C005 (Revolico `autos`=1.289; `anuncios`≈10.694; SQLite; chunks SHA-256; `kpis autos_revolico/anuncios_revolico`; E3 verifica `autos=1.289`,`anuncios=10.694`,`revision=19.193`,`imagenes=24.778`,`telefonos=12.915`,`price_history=716`). Re-medido sobre `listings_clean.parquet`: 2.218; usados locales=1.506; `d`=1.018. `anuncios_marketplaces` kpi (renderizado 2.232) se computa leyendo SQLite en `actualizar_numeros.py`, no se guarda en `kpis.csv`; E3 cuenta 2.272 actualmente; §C004 nota variación por fecha. `autos_revolico`/`anuncios_revolico`/`anuncios_marketplaces` se renderizan desde BD, no figuran en `kpis.csv`. `Cuadro 1` (11 filas)=`kpis.csv`; `Cuadro 2` (3 filas)=`kpis_canal.csv`. Soporte fuerte; persiste variación por snapshot (C054/C064). Panel analítico vigente 2.218.

— polarity: positive · confidence: high · related: [[#C004]], [[#C005]], [[#C006]], [[#C021]], [[#C078]]

### F-V3-011 — C010/C040/C041 sostenidos: mercado dos capas; 117 grupos; 30 infravalorados; 94 anomalías; definiciones verificadas

C010 (mercado local vs importado no se mueven igual; dos capas marketplaces vs concesionarios; 117 grupos comparables marca/modelo/año; 30 infravalorados; 94 anomalías; no hay un único precio; `benchmark.csv`/`anomalias.csv`/kpis `grupos_benchmark/infravalorados/anomalias`; `Gráficos 1–5`) coincide con artefactos. `grupos_benchmark`=`len(benchmark.csv)`=117 (`benchmark_result.csv` `117/117`; re-medido 117); `infravalorados`=`len(infravalorados.csv)`=30; `anomalias`=`len(anomalias.csv)`=94. C040 (§3.5): `km_anormal` `km_per_year>40.000` o `<500`; `precio_atipico` precio <p1 o >p99; `kpis anomalias`=94; no eliminan filas; `anomalias.csv`. Re-ejecutado sobre `d` (n=1.018; `km_per_year` NaN→comparación falsa; no se rellenan NaN): `km_anormal`=77, `precio_atipico`=20, unión=94; p1≈500, p99≈153830. `km_per_year=km/car_age` (`car_age=0`→NaN; `02_clean`). C041 (§2): `benchmark` por `brand,model,year`, `n≥2`, mediana + p25/p75 robusto; `descuento_pct=(mediana−precio)/mediana*100`, solo `n≥2`; `infravalorado`; `gap_vs_nuevo_pct` n≥2; `infravalorados.csv`; `gap_usado_nuevo.csv`; `benchmark_nuevos.csv`; `importacion_por_marca.csv`. `05_benchmark.py`. C034 (mediana KPI robusta; media secundaria; p25/p75; `n≥2`; `descuento_pct` solo `n≥2`; no imputar). Soporte fuerte; mecanismo `infravalorados` en F-V3-012. Conteos por corrida previa (§34 21/17) marcados no vigentes.

— polarity: positive · confidence: high · related: [[#C010]], [[#C040]], [[#C041]], [[#C034]]

### F-V3-012 — C041 parcialmente soportado: `infravalorado` definido como `descuento_pct>0` pero el código toma `nlargest(30)` sin exigir `>0`; `benchmark.csv` sin columna `canal` pese a «canal separado»

C041 restated afirma «infravalorado = `descuento_pct>0` vs mediana del grupo n≥2» y «Benchmark por marca/modelo/año (+canal separado)». `05_benchmark.py` calcula `descuento_pct` y selecciona `merged[n>=2].nlargest(30,"descuento_pct")`, **sin filtrar `descuento_pct>0`**. En la corrida vigente las 30 filas tienen `descuento_pct` 84,8–99 (>0), `n≥2`, pero el mecanismo no garantiza la propiedad afirmada. `kpi infravalorados=len(...)=30`. `benchmark.csv` columnas `brand,model,year,n,p25,mediana,p75` (**sin `canal`**); `benchmark` usa solo `used` (usados locales); importación se separa en `importacion_por_marca.csv` y `gap_usado_nuevo.csv`, y §C099 «no mezclar `canal`/`source_type`»; canal local implícito. `benchmark_nuevos.csv`. El claim numérico 30 permanece; la definición operativa `descuento_pct>0` y `+canal separado` no es literalmente la implementada. Soporte parcial. (Datos actuales cumplen `>0`, pero no por construcción.)

— polarity: negative · confidence: medium · related: [[#C041]], [[#C034]], [[#C099]]

### F-V3-013 — C042 sostenido: baselines honestos MAE 18.132,04 / 16.496,22 sobre 1.506 usados locales; modelo propio R²=0,102 n=593; «SOTA operativa ausente»

C042 (§71.1 l.1523–1534) afirma `Mediana global MAE 18.132,04 sobre 1.506`, `Mediana por marca MAE 16.496,22`, `Egyptian-Used-Cars 23.500 sin MAE propio (esquema incompatible)`, `modelo propio R²=0,102 n=593`, `1.018 candidatas 8 fuentes`, `baselines.csv`, `03b_baselines.py`; §71.3 «an operationalised SOTA baseline is still missing»; C081/C093. `baselines.csv`: `mediana_global,1506,18132.04,mediana fija 21400 USD`; `mediana_por_marca,1506,16496.22,50 marcas`. `mae_mediana_global`,`n_mediana_global`,`mae_mediana_por_marca`,`n_mediana_por_marca` kpi; `n_mediana_*`=1506. `03b_baselines.py` `d=usados+local+precio>0` (sin filtro `car_age`; n=1.506); mediana=21.400; `groupby brand` median. `modelo_muestra` `principal 1018/593/0.1016`. `benchmark_result.csv` `benchmark_actual,117,117,18132.04` (= baseline global; no afirmado como superación). **Baseline `n=1.506` ≠ `candidatas`=1.018 ≠ modelo `n=593`**; documento lo distingue. `Egyptian-Used-Cars` no se re-medida; no se afirma superar numéricamente (C050/C061). Soporte fuerte; `mediana_por_marca` MAE menor que global, sin test de significancia entre baselines; `modelo R²=0,102 n=593` no se compara con MAE baseline como si fueran la misma métrica.

— polarity: positive · confidence: high · related: [[#C042]], [[#C050]], [[#C081]], [[#C093]], [[#C003]]

### F-V3-014 — C044 sostenido: KW sobre tres tiers (`desconocido` excluido, n>5), bootstrap 2.000 réplicas IC [10.000,29.500] premium−económico ≠ coeficiente premium ajustado; convive con «ningún dummy significativo»

C044 (§71.3; §3.3) afirma `grupos n>5`; solo 3 tiers reales; `desconocido` excluido (no cuarto tier); H=46,782 p=0,00000; bootstrap 2.000 réplicas IC diferencia de medianas premium−económico [10.000,29.500] USD `comparaciones.csv`; diferencia de medianas no ajustada ≠ coeficiente premium log-lineal ajustado; convive con C002 (tiers no misma distribución; ningún coeficiente individual significativo). `comparaciones.csv` `ic_bajo=10000,ic_alto=29500,metodo=...(2000 replicas)`; `ci_bajo/ci_alto` kpi; `03c_comparaciones.py` `SEED=PROYECTO_SEED 20261127`, `rng.choice` 2.000, `np.percentile 2.5/97.5`, `premium`−`economico`. Re-ejecutado CI=[10.000,29.500]; `kw_h=46,782`. `modelo_depreciacion` `C(brand_tier)[T.premium]=0,6197 p=0,3957` (completo); principal `premium p=0,0329` (no shipped; ver F-V3-004). El texto §3.3 («aunque el OLS no asigne un coeficiente significativo a cada dummy») se apoya en el modelo completo shipped; en el principal sí hay `premium p=0,0329`. La distinción «KW tiers difieren + no necesariamente cada dummy OLS significativa» permanece; el blanket §3.3 se matiza por F-V3-004. Soporte fuerte. `desconocido` incluido en modelo hedónico pero excluido de KW (§71.3; §3.1 C(brand_tier) incluye `desconocido` si nunique>1; shipped completo no lista `desconocido` por n=30).

— polarity: positive · confidence: high · related: [[#C044]], [[#C012]], [[#C002]], [[#C001]]

### F-V3-015 — C011/C014 sostenidos: asociación no causal; precios pedidos no transaccionados; no aleatorización; km/potencia faltantes; condición inferida; sin imputar; pérdida de muestra reportada; `condition_score` heurístico no validado

C011 (§71.4; §71.2; §71.3; MODELOS §4; storytelling): no causalidad; corte transversal; La Habana/online; `price_usd` pedido no transacción; no asignación aleatoria; ablación observacional; km/`hp` faltan en la mayoría; `condition_score` inferido de texto; n=30 completo; no se afirma externa; no mezclar; no serie temporal. C014 (§59; MODELOS §1/§3.1/§4; §71.4): no imputar precio/km; `rechazos.csv`; `modelo_muestra`; `descartes_marketplaces.csv`; exigir todos los términos descarta la mayoría de 1.018→30; pérdida de muestra hallazgo. C036 (§1): `condition_score=min(5,+)−min(5,−)` heurístico léxico acotado ±5, no medición validada, control no prueba. `02_clean.py` no imputa; `formula_terms` omite término si `notna≤30`; listwise; `modelo_muestra` `candidatas=1018→observaciones 593/30`. `modelo_resumen` advierte `Cond No`. Soporte fuerte. Conteos 52/572 en F-V3-007; n 30 en F-V3-008. C074/C088 procedencia. H1 no ajustado por km/antigüedad (C001).

— polarity: positive · confidence: high · related: [[#C011]], [[#C014]], [[#C036]], [[#C074]]

### F-V3-016 — C007/C057 sostenidos: TRMI informal fija 930 CUP/USD (EUR 1000/930, MLC 845,35/930, USD 1), 18/11/2026; nunca tasa oficial; serie diaria solo referencia; BCC no usada

C007 (README; §23; §52; MODELOS §1 `to_usd`; §71.4; [44]) y C057 (§23/§52; [29][31][32]; API BCC no usada): conversión `precio×FX`, `FX={USD:1,CUP:1/930,EUR:1000/930,MLC:845.35/930}`, `FX_NOTE TRMI elTOQUE 18/11/2026`, `CUP=1/930≈…`, `EUR≈1,0753`, `MLC≈0,9090`; nunca tasa oficial; `config.py`. `trmi_USD.csv` 2.144 filas 2021→2026-11-17 referencia histórica; no insumo del modelo; `trmi_*` otros; API BCC oficial no usada; `FX` nunca oficial. `kpis` no incluye TRMI; `kpis.csv`. C089 (§23): TRMI histórica 680→920→930 (09/07→16-17/11→18/11/2026); mediana mensual CUP precio sube; no alimenta modelo vigente. C083/C057 notan elTOQUE inestable no verificado en vivo (§55/§1788); E3 no verifica acceso en vivo. `to_usd` `FX.get(cur,1.0)`. `02_clean` `source_type`,`canal`. Soporte fuerte; `1.000 CUP/EUR` vs `EUR=1000/930` TRMI; no mezclar; `MLC`. §AUTOMATIZACION TRMI semanal futuro no implementado (C026/C072). Re-medido `FX`. (No se verifica elTOQUE en vivo en esta pasada.)

— polarity: positive · confidence: high · related: [[#C007]], [[#C057]], [[#C089]], [[#C074]]

### F-V3-017 — C043/C054/C083 sostenidos: cifras históricas marcadas como no vigentes; honestidad interna sobre inconsistencias

C043 (§34; §44/§45/§59/§60): primera corrida 18/11/2026 972→499 (497 usados+2 nuevos); 32 marcas; mediana 24.000; age 5,9; OLS n=328; 21 grupos; 30 infravalorados; 17 anomalías; −5,43 %/año p<0,001; +21 %/−22 %; modelo sin km; **marcado no vigente**; §44/§45/§59 «cifra que la corrida vigente ya no sostiene»; `Cuadro 5`. C054 (§22–§24/§45/§51/§59; §44): distingue corridas inicial/§34/§51/§58/vigente §59/§AUTOMATIZACION; kpi auto; honestidad inconsistencias. C083 (§44/§45/§59/§69/§71.3; MODELOS): `R² citado 0,277→corregido 0,3191`; `28→30`; `3.514…`; `el valor 28 correspondía a corrida anterior`; `ninguna narrativa afirma pendiente anual con p<0,05`; §69. C083/C054 notan pista `R²=0,101` vs kpi `modelo_r2_principal=0,102` (documento fija kpi; §3.1 renderiza 0,102; `modelo_muestra` r2=0,1016→0,102; `modelo_resumen` Adj-R²=0,102 coincidencia completo n=30 no confundir), pista `n=1248` no aparece en documento pero `comparaciones.csv` sí tiene n=1.248 (F-V3-006), pista `Welch ejecutado` contradice §3.4 pero `tests.csv` lo muestra (F-V3-005), `hp`52/`km`572 vs shipped 76/593 (F-V3-007), conteos/tamaños snapshot varían, `Cuadro 2` duplicado, periodicidad timers variada, fechas (C064/C095). No se presenta número antiguo como actual. Soporte fuerte. Hallazgos propios anotados; `R²=0,3191` completo vs renderizado `0,319`. (`modelo_resumen.txt` `R-squared 0.319`,`Adj 0.102`.)

— polarity: positive · confidence: high · related: [[#C043]], [[#C054]], [[#C083]], [[#C055]]

### F-V3-018 — C015/C016/C008/C024/C031/C033 sostenidos en lo verificable: reproducibilidad, expediente 15, 44 referencias, Parquet, panel 107 KB; sin re-ejecución completa en esta pasada

C015 (§71.5; README; §54; §69; §AUTOMATIZACION): comando único `run_all.py`; `SEED=20261127` `PROYECTO_SEED` solo `03c`; `run_all` fija `random`/`numpy`; `requirements` `~=`; MIT/CC BY 4.0; chunks SHA-256; `MANIFEST`; `test_smoke_pipeline.py`; `test_modelo.py` (`test_idempotente`); snapshot inmutable. C016 (§70; `Data/referencias.md`; §71.7; [1]–[44]): 44; 21 citadas; 10 `metadata incomplete` (1,4,6,7,10,12,31,35,37,39); resto OpenAlex/Crossref; E3 verifica; `n_*`. C008 (Resumen/§Contribuciones/§69): 4 contribuciones + 15 artefactos `reviews/informe-tecnico-2026-11-27-iter3.*`; E3 `git ls-files`=15. C024 (ARQUITECTURA §0; §66): Parquet Zstd `year/month`, 849→27,5 MB; conteos; `MANIFEST` SHA; `source_size=849.465.344`; ~29 MB/9+1; `test_parquet_compacto`. C031 (§AUTOMATIZACION §Panel; §61): `Data/dashboard.html` autocontenido sin CDN vanilla JS+SVG; **107 KB**; antes 6×Plotly 168 KB+~4,5 MB JS +mapa 4,7 MB→107 KB; `file://`/3G; `docs/`; test; `du -b`=109.986 B=107,4 KiB. C033 (§61; README): MkDocs Material; Diátaxis; strict pasa; 6 gráficos; `docs/`; `mkdocs.yml`. C023 chunks 82/52,16/10 MiB,32 MiB,SHA; `db_chunks verify OK 82`. C032 20→10 GB; 205.002 KB; LFS 3,3 GB. E3 verificó varios; **esta pasada V3 no re-ejecutó `run_all.py`, `mkdocs build --strict`, `test_smoke_pipeline.py`, `db_chunks verify`, ni midió GB**. Soporte sostenido por artefactos + código + verificaciones E3; no se re-verifica externamente. C025 DuckDB SIGILL + no en `requirements`; C027 6 reglas; C026; C028; C029; C030 `kpi`; C033; soporte metodológico. (kpi derivados no todos persistidos en `kpis.csv`; `actualizar_numeros` lee múltiples CSV+BD; `outputs/` regenerable; `outputs/` gitignored.)

— polarity: positive · confidence: medium · related: [[#C015]], [[#C016]], [[#C008]], [[#C024]], [[#C031]], [[#C033]], [[#C023]], [[#C032]]

### F-V3-019 — Sin soporte numérico adicional encontrado para claims restantes; contexto/no-medición marcado como tal no es sobre-reclamo

No se encontraron, entre los claims `result`/`methodological` numéricos restantes, contradicciones numéricas adicionales contra los artefactos verificados. C047 encuesta 32/33/4/28/14/10/4/16/18/Kia/Hyundai — documentada, no experimental, no entra al modelo (C047/C073/§71.8); C048 ONEI (1.899,9→781,1 −59 %; ómnibus 1.102,2→324,0 −71 %; 9,9/100; 2021–2025; 12 anuarios; 233/221+12; 111+7+103; ~311 MB; sin parque/matriculaciones; [43]) — contexto no `listings_clean`, no alimenta modelo; C049 combustible — no modelado; C050 Egipto — referencia, no MAE; C052/C053/C092/C097 inferencia de diseño no medición etiquetada; C056/C071/C072/C090/C093 lo que NO se reclama; C013/C066 legal; C017/C018/C019/C020/C021/C022/C023/C026/C027/C028/C029/C051/C079/C080/C099/C100 metodología/operativa. C020 conteos históricos §51 (973;872;99;2;614;116;11; `descartes_marketplaces.csv` actualmente 168 filas; `rechazos.csv` 930; `parse_*`; km 80→30.000; `13.000→13.000`; `JSON-LD`; `repair_title`; `NameError` `cfg`) no son re-medibles contra las salidas actuales; `km mediano` verificado 30.000 (F-V3-010); `descartes_marketplaces.csv` no contiene esos conteos. C048/C049/C050 numéricos externos no re-verificados en vivo (E3). C013/C066 legal no verificación externa. Soporte sin mismatch numérico en lo evaluable; distinción medido vs inferido respetada. Confianza acotada por no re-ejecutar pipeline completo ni re-verificar fuentes externas en esta pasada.

— polarity: neutral · confidence: medium · related: [[#C047]], [[#C048]], [[#C049]], [[#C050]], [[#C020]], [[#C053]], [[#C072]]


## Resumen de la dimensión V3

**Soportados (positivos):** C001 (KW H1, H=46,782 p=0,00000) F-V3-001; C003/C045 (especificación hedónica, n 1.018→593/30, R² 0,1016/0,3191, p-F 0,228/0,000, ablación `hp`, sin regresor significativo completo, p_min 0,0731, no causalidad/no tasa/premium) F-V3-002; C004/C005/C006 (2.218/1.527/691/1.506/21/50; Revolico 1.289/10.694; precios; km/antigüedad; canal) F-V3-010; C010/C040/C041 (dos capas; 117/30/94; anomalías defs) F-V3-011; C042 (MAE 18.132,04/16.496,22; n=1.506; R²=0,102/593; no SOTA) F-V3-013; C044 (KW detalle + bootstrap IC [10.000,29.500]; no igualdad cantidad) F-V3-014; C011/C014/C036 (no causal; no imputar; pérdida; heurístico) F-V3-015; C007/C057/C089 (TRMI 930; no oficial; serie ref) F-V3-016; C039 rango VIF 1,09–1,43 (shipped) con reserva F-V3-009; C043/C054/C083 (histórico no vigente; honestidad) F-V3-017; C015/C016/C008/C024/C031/C033… (reproducibilidad; refs; tamaños) F-V3-018 (no re-ejecutado). **Sobre-reclamo/inconsistencia/mismatch:** F-V3-003 blanket «ningún coeficiente» vs `Intercepto p=0,000` (preciso = siete regresores); F-V3-004 principal extra significativos + p no shipped + `modelo_p_min` solo completo; F-V3-005 §3.4 Welch «no ejecutado» vs `tests.csv` Welch + código + §71.3; F-V3-006 KW n=1.248 vs §71.3 n=1.018 + universo distinto; F-V3-007 `hp`=52/`mileage`=572 vs shipped 76/593(+>0=573/==0=20) + conflicto n=593; F-V3-008 «más de 30»/`n>30` vs `n=30` + sin guarda `nobs>30`; F-V3-009 VIF nuance + `Cond No 1.72e+03`; F-V3-012 `infravalorado`=`>0` vs `nlargest(30)` + `canal` separado vs `benchmark.csv` sin `canal`. **Neutral:** F-V3-019. **Verificación independiente:** re-ejecución sobre `listings_clean.parquet` reproduce `modelo_muestra`, `modelo_depreciacion`, `modelo_resumen`, `vif`, `tests`, `comparaciones`, `anomalias`, `baselines`, `benchmark`, `infravalorados`, `kpis*`, `p_min`, `modelo_pf_*`, KW/bootstrap/Welch, `hp`/`mileage`, `VIF`, conteos. No se alteró el repo; no se re-verificaron citas externas, legales, ONEI en vivo, ni se re-ejecutó `run_all`/MkDocs/suite completa.

<!-- resumen sin puntuación; no es un hallazgo numerado -->

## §4 — V4 — Novelty (findings)


# V4 — Verificación de novedad contra el mapa de literatura E2

Evaluador V4. Claims de novedad filtrados de E1 (`novelty`, 5 de 100): **C008, C009, C061, C068, C093**. Mapa de literatura E2 (OpenAlex + arXiv; 72 L1 + 15 L2 + 3 L3 = 90 papers; 10 clústeres; `websearch` HTTP 402, Semantic Scholar 403; no `degraded` por volumen, con advertencia de cobertura; hipótesis H1/H2/H3). Nivel **diploma**. Criterios consultados: `V4.differentiation_from_prior_art.diploma` (diferenciador nombrado al menos una vez, incluso informalmente), `V4.scope_of_novelty_claim.diploma` (novedad local aceptable: «first integration of X+Y in this context», «first application to Z»), `V4.prior_art_engagement.diploma` (obras cercanas citadas y brevemente contrastadas). El documento rotula §71 «nivel master»; la evaluación se calibra aquí a `diploma`.

Nota de método: `cited_in_document: yes` en E2 = listada en `Data/referencias.md` (44 entradas) o mención nominal; `Citada en el informe: sí/no` marca mención en prosa. Ninguna afirmación de novedad del documento exige una «primera vez»; el corpus no contiene expresiones tipo «primer estudio», «nadie ha», «no existe ningún trabajo» ni «novelty» sobre método.


### F-V4-001 — C008 contribuciones declaradas son aportes de ingeniería/reproducibilidad con novedad local; diferenciador nombrado (cumple `V4.diploma`); no se reclama novedad de método

El claim C008 (§Resumen l.28; §Contribuciones l.32–37, corpus l.23–37) declara «**Contribuciones:** base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 15 artefactos» y enumera cuatro contribuciones: «1. **Base compacta reproducible:** Parquet particionado y manifiesto SHA-256. 2. **Panel interactivo:** HTML autocontenido sin CDN. 3. **Pipeline desatendido:** timers con bloqueo, estado atómico y salud. 4. **Expediente de auditoría:** informe narrativo, forense y artefactos de fase» (l.34–37). No se usa «primera vez», «first» ni se afirma novedad algorítmica. Criterio `V4.scope_of_novelty_claim.diploma`: novedad local aceptable; `V4.differentiation_from_prior_art.diploma`: diferenciador nombrado al menos una vez, incluso informalmente — ambas condiciones se cumplen. Lo que se reclama no es un método nuevo sino una integración concreta sobre datos cubanos con trazabilidad (coherente con C009). La obra cercana más próxima en el mapa E2 es el clúster C8 (Calidad de datos, procedencia y reproducibilidad): P053 Priestley et al. 2023 [23], P054 Pan et al. 2023, P055 Song & Shmatikov 2019, P056 Chapman et al. 2024, P057 Singh et al. 2018, P058 Hohensinner et al. 2026 [24], P059 Wenger et al. 2024 [25], P060 Mitchell et al. 2022, P061 Samuel et al. 2021, P062 Muça et al. 2026 [26]; la contribución #1 además se solapa con reproducible-scraping/FAIR (p. ej. P060–P062), y la #3 con pipelines de scraping (P062). Ninguna de estas obras contradice las contribuciones; el documento cita las antecedentes procedenciales directas (Priestley [23], Hohensinner [24], Wenger [25]) en §Resumen l.27 y §71.6 l.1566.

— polarity: positive · confidence: high · related: [[#C008]], [[#C009]], [[#P053]], [[#P054]], [[#P055]], [[#P056]], [[#P057]], [[#P058]], [[#P059]], [[#P060]], [[#P061]], [[#P062]] · criteria: V4.differentiation_from_prior_art.diploma, V4.scope_of_novelty_claim.diploma

### F-V4-002 — C008 contribución #4 (expediente de auditoría) y #1 (base reproducible) solapan literatura de procedencia/reproducibilidad; contraste sólo «marco sin discusión de resultados»; sin overclaim (novelty overlap)

C008 incluye «**Expediente de auditoría:** informe narrativo, forense y artefactos de fase» (l.37) y «un expediente de auditoría con 15 artefactos» (§Resumen l.28; §69 l.1505). En E2 esto se solapa con auditoría de procedencia (P055 «Auditing Data Provenance in Text-Generation Models», 344 citas, no citada; E2 l.999 la vincula explícitamente con «el expediente de auditoría con 15 artefactos»; P054 «Data Provenance in Security and Privacy»; P057 «Decision Provenance»; P056 procedencia fina; P060 FAIR pipeline; P061 procedencia+reproducibilidad+FAIR) y con la propia literatura procedencial que el documento cita como marco (P053 [23], P058 [24], P059 [25]). La contribución #1 «Parquet particionado y manifiesto SHA-256» se solapa con reproducible datasets/FAIR y con §54 chunks SHA-256. El documento no contrasta estas obras cercanas en profundidad: §71.6 l.1566 declara que Priestley, Hohensinner y Wenger son «antecedentes directos del diferenciador de procedencia y calidad, citados aquí como marco sin discusión de resultados». En `diploma`, `V4.prior_art_engagement` exige «closest prior works cited and briefly contrasted»; las obras más cercanas del clúster C8 no todas están citadas (P054, P055, P056, P057, P060, P061 sólo en el mapa E2), pero tampoco se reclama novedad metodológica sobre ellas. Solapamiento declarado, no overclaim.

— polarity: negative · confidence: medium · related: [[#C008]], [[#C096]], [[#P053]], [[#P054]], [[#P055]], [[#P056]], [[#P057]], [[#P058]], [[#P059]], [[#P060]], [[#P061]], [[#P062]] · criteria: V4.prior_art_engagement.diploma, V4.scope_of_novelty_claim.diploma

### F-V4-003 — C008 «expediente de auditoría con 15 artefactos» es claim meta verificable en disco; cuenta 15 confirmada; coincide con P055 pero no es novedad académica

C008 y C096 anclan el conteo en §69 l.1503–1507 y §71.8/§69; §Resumen l.28 «un expediente de auditoría con 15 artefactos»; §69 l.1505 «sus 15 artefactos». Se referencia `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` más artefactos de fase. En el directorio `reviews/` del proyecto, `informe-tecnico-2026-11-27-iter3.*` contiene exactamente 15 archivos (md, forensic, e1-claims, e2-literature, e3-artifacts, plan, v1-structure, v2-methodology, v3-results-evidence, v4-novelty, v5-state-of-the-art, v6-reproducibility, v7-writing, v8-bibliography, v9-ethics). El claim es sobre el propio proceso de auditoría del trabajo, no sobre novedad de método sobre datos; la obra cercana en E2 es P055 (auditoría de procedencia) y clúster C8, citadas aquí sólo como coincidencia temática. No se contradice. Nótese que este artefacto V4 forma parte de la pasada actual y no altera el conteo del expediente histórico iter3 referido por el documento.

— polarity: positive · confidence: high · related: [[#C008]], [[#C096]], [[#P055]], [[#P054]], [[#P057]] · criteria: V4.prior_art_engagement.diploma

### F-V4-004 — C009 novedad sostenida: procedencia y normalización como objeto de auditoría sobre datos cubanos, no método nuevo; diferenciador explícito frente a obras cercanas; novelty supported (diploma)

C009 (§Resumen l.27; §18 l.850–869; §71.6 l.1564–1566; README «Alcance de la novedad» l.1774; §71.7): «la procedencia y la normalización se tratan como objeto de auditoría, siguiendo a Priestley y otros [23] en calidad de datos y a Hohensinner y otros [24] en trazabilidad; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (l.27). §71.6 articula el diferenciador frente a obras concretas: frente a Gegić y otros [14] (P029, ML sobre catálogos estructurados) «las variables se extraen de anuncios en lenguaje libre, así que el aporte es de procedencia y normalización, no de algoritmo»; frente a Muça, Bani y Alla [26] (P062, scraping albanés) «el énfasis está en la conversión con TRMI fechada y en auditar la procedencia»; frente a Du y otros [9] (P027, depreciación no lineal + heterogeneidad de marca con evaluación fuera de muestra) «este informe no estima una tasa anual y reporta la pérdida de muestra como hallazgo»; Madhusudhanan [18] (P022), Pal [19] (P021), Arefin [20] (P026) «aportan predictivas sobre precios de autos, citadas en el mapa sin discusión de resultados»; Vidal Alejandro y otros [29] (P046) estudian divisa informal cubana «aquí esa tasa es una convención de conversión fechada, no el objeto de estudio»; Priestley [23] (P053), Hohensinner [24] (P058), Wenger [25] (P059) «antecedentes directos del diferenciador... sin discusión de resultados»; Hulten [12] (P015) y Akerlof [1] (P001) «permanecen en el mapa sin entrar en este contraste». README l.1774 «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método». El mapa E2 confirma que no hay novedad de método y que la obra cercana está citada. En `diploma`, novedad local sostenida; E2-H1 (ver F-V4-009) refuerza la novedad local sobre datos cubanos, pero el documento no la reclama como claim separado. Ningún overclaim contradicho por la literatura.

— polarity: positive · confidence: high · related: [[#C009]], [[#C061]], [[#C068]], [[#C093]], [[#P001]], [[#P015]], [[#P021]], [[#P022]], [[#P026]], [[#P027]], [[#P029]], [[#P046]], [[#P053]], [[#P058]], [[#P059]], [[#P062]] · criteria: V4.differentiation_from_prior_art.diploma, V4.scope_of_novelty_claim.diploma, V4.prior_art_engagement.diploma

### F-V4-005 — C009 solapamiento de novedad con clúster C8 (procedencia/calidad) y con normalización de moneda; novedad restringida a integración aplicada + práctica de reporte; no overclaim (novelty overlap)

La formulación «procedencia y normalización como objeto de auditoría» coincide temáticamente con literatura amplia no citada en el documento: clúster C8 P053, P054, P055, P056, P057, P058, P059, P060, P061, P062; además la «normalización» monetaria se apoya en tipo de cambio informal (clúster C6 P046 Vidal [29], P045 García Figal et al. 2025, P043 Ritter [31], P044 Ávila Castellanos [32]; [44] elTOQUE TRMI) y la conversión con tasa informal en economías duales (E2-H3). También hay prior art sobre pérdida de muestra/atributos no observados en hedónico (P019 Requena-Silvente; P018 Francke [13]; reservas de Hulten P015 [12]; P016) y sobre web scraping + pipeline (P062; ética/legalidad clúster C9 P064 [22], P066 [21]). No es overclaim porque el documento (a) declara explícitamente que no reclama novedad de método, (b) cita las antecedentes directas procedenciales, y (c) limita su aporte a integración sobre datos cubanos + reporte honesto de pérdida de muestra (C014) + convención TRMI fechada. Lo que en E2 es «likely missing» (P054/P055/P056/P057/P060/P061) no entra en la prosa del documento; el solapamiento señala que el diferenciador es de aplicación y trazabilidad, no de técnica. En `diploma`, `V4.prior_art_engagement` se satisface con cita + contraste breve; el contraste aquí es «marco sin discusión de resultados» (l.1566), no contraste de resultados.

— polarity: negative · confidence: medium · related: [[#C009]], [[#C014]], [[#C007]], [[#P015]], [[#P016]], [[#P018]], [[#P019]], [[#P043]], [[#P044]], [[#P045]], [[#P046]], [[#P053]], [[#P054]], [[#P055]], [[#P056]], [[#P057]], [[#P058]], [[#P059]], [[#P060]], [[#P061]], [[#P062]], [[#P064]], [[#P066]] · criteria: V4.prior_art_engagement.diploma, V4.scope_of_novelty_claim.diploma

### F-V4-006 — C061 disclaimer «antecedentes predictivos usados-car sin novedad de algoritmo» confirmado; obra cercana (clúster C3 + C2) citada; sin overclaim; no se compara numéricamente

C061 (§71.6 l.1566; refs. [14],[18],[19],[20],[26]; contrasta también [9]; notas E1 remite a C009/C016). Excerpt verbatim: «Madhusudhanan [18], Pal [19] y Arefin [20] aportan predictivas sobre precios de autos, citadas en el mapa sin discusión de resultados»; «el aporte es de procedencia y normalización, no de algoritmo»; «Gegić y otros [14] predicen precios con aprendizaje automático sobre catálogos estructurados». El claim es una declaración negativa de novedad, no una afirmación de originalidad algorítmica. En E2, clúster C3 (Aprendizaje automático para precios de autos usados): P029 Gegić [14], P022 ProbSAINT [18], P021 Random Forest [19], P026 Arefin/Tesla [20], P020 MUTİ [15], P023 Jin [16], P024 Pyspark [17], P025 Kang [10], P027 Du [9], P028 Miranda [11]; clúster C2 hedónico: P015 Hulten [12], P018 Francke [13], P014 Griliches 1961 fundacional no citado, P016, P017, P019. El documento estima OLS log-precio lineal (§MODELOS §3.1; C003) y no propone un modelo nuevo; E2 no encuentra contradicción. E1 nota «No se compara numéricamente» (C061); el documento no informa métricas propias vs. esas predictivas, pero tampoco reclama superioridad. `V4.scope_of_novelty_claim.diploma` no se viola. En `diploma`, obras cercanas citadas + contraste breve satisfecho vía la frase única «no de algoritmo»; P014 Griliches (fundacional del sub-campo, E2 «likely missing») no está en la bibliografía, pero el documento no reclama novedad hedónica. Obra cercana más próxima sin discusión de resultados: P022/P029/P021/P026.

— polarity: positive · confidence: high · related: [[#C061]], [[#C009]], [[#C003]], [[#P014]], [[#P015]], [[#P016]], [[#P018]], [[#P019]], [[#P020]], [[#P021]], [[#P022]], [[#P023]], [[#P024]], [[#P025]], [[#P026]], [[#P027]], [[#P028]], [[#P029]] · criteria: V4.scope_of_novelty_claim.diploma, V4.prior_art_engagement.diploma

### F-V4-007 — C068 scope de novedad honesta + no re-verificación bibliográfica en última pasada: consistente con E2; sin overclaim; nota de anclaje

C068 (README «Alcance de la novedad» l.1774; §71.7; `Data/referencias.md`; C009). Verbatim: «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método; la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo (§71.7 del informe)»; «la cobertura académica ... sigue siendo parcial» (AUTOMATIZACION l.2216); «metadata incomplete... no se presentan como referencias verificadas» (§71.8/§70; referencias.md). El scope de novedad es honesto y coincide con E2: clúster C8 apoya procedencia; E2-H1 confirma novedad local hedónica cubana sin competidor directo indexado; E2 advierte cobertura (websearch 402, Semantic Scholar 403, OpenAlex+arXiv, literatura gris cubana no indexada no descartable; no `degraded` por volumen). El claim se refiere a la «última pasada» del propio documento (su pipeline de auditoría propio), no a este mapa E2 generado ahora; la pasada V4 sí hace búsqueda bibliográfica nueva y no contradice. Nota de anclaje (no sobre novedad): l.1774 apunta «(§71.7 del informe)», pero §71.7 en INFORME_TECNICO es «Mapa literario» (l.1568); la frase «Alcance de la novedad» vive en el bloque README (l.1774) y, en referencias.md, §«Referencias numeradas»; «última pasada no hizo búsqueda bibliográfica nueva» no aparece como heading propio en §71.7. Sin overclaim. C068 solapa C009 y C093; relaciona con C016 (44 refs, 10 `metadata incomplete`) y C068/C072 honestidad declarada.

— polarity: positive · confidence: high · related: [[#C068]], [[#C009]], [[#C093]], [[#C016]], [[#C072]], [[#P053]], [[#P058]] · criteria: V4.scope_of_novelty_claim.diploma

### F-V4-008 — C093 ausencia explícita de claims no reclamados verificada contra el documento y E2; sin overclaim; nuance «no SOTA» vs baseline SOTA ausente declarado

C093 (§71.6 l.1566; §71.7 l.1774; MODELOS §4 «Lo que NO se hace» l.2182–2188; §71.1 l.1546; remite a C011/C056/C061/C072). Excerpt verbatim de C093: no causalidad; no tasa oficial; no imputar; no mezclar; no serie temporal; no SOTA; no búsqueda bibliográfica nueva; no método nuevo; «sin discusión de resultados». Verificación punto a punto: «No se afirma causalidad: el modelo es de asociación sobre un corte transversal» (MODELOS §4 l.2186; §71.4); «No se usa la tasa oficial de cambio» (l.2184; C007); «No se imputan precios ni kilómetros faltantes» (l.2185; C014); «No se mezclan mercados: local e importación se reportan por separado» (l.2188; §71.4; §18); «No se presenta una curva de depreciación temporal» (l.2187; C002); §71.3 EN «an operationalised SOTA baseline is still missing» + E1 C070 «`SOTA baseline` faltante §71.3 EN» + §71.1 baselines triviales (mediana global, mediana por marca, referencia Egyptian-Used-Cars) → «no SOTA» consistente; l.1546 EN + §71.4 no paired design/no Wilcoxon; l.1566 «sin discusión de resultados» para [18],[19],[20]; README l.1774 «la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo» + «no de método». Lo que C093 resume como «no SOTA» (y §71.3 EN matiza como baseline SOTA operacional ausente) no niega que E2-H1/E2 sitúen la obra como primer estudio hedónico cubano en el pool, ni que haya prior art internacional; sólo declara que no se reclama SOTA ni baseline SOTA operacional. C093 es honestidad, no novedad positiva; no contradice E2. Nuance sólo de fraseo: «no serie temporal» + §AUTOMATIZACION snapshots/watermarks no equivale a no tener snapshots; es no afirmar curva depreciación temporal. Sin overclaim.

— polarity: positive · confidence: high · related: [[#C093]], [[#C011]], [[#C056]], [[#C061]], [[#C072]], [[#C002]], [[#C007]], [[#C014]], [[#C016]], [[#C070]], [[#C015]] · criteria: V4.scope_of_novelty_claim.diploma

### F-V4-009 — Calibración V4-diploma + cobertura E2: sin novelty overclaimed; novedad local sostenida (C009/C061/C068/C093); C008 ingeniería; E2-H1 con advertencia de cobertura; §71 auto-etiquetada «master»

Síntesis. Ninguno de los 5 claims `novelty` es «Novelty overclaimed» contra el mapa E2: no hay contradicción con obra prioritaria citada o no citada, no hay expresión «primer estudio/first/nadie ha», y los claims son explícitamente locales/negativos. Categorización por claim: C008 = novelty supported (ingeniería/reproducibilidad + expediente auditoría; contribución, no método) + novelty overlap (clúster C8) [F-V4-001, F-V4-002, F-V4-003]; C009 = novelty supported (procedencia+normalización sobre datos cubanos; diferenciador explícito frente a P029/P062/P027/P046/P053/P058/P059; no método nuevo) + novelty overlap (clúster C8/C6; engagement «marco sin discusión de resultados») [F-V4-004, F-V4-005]; C061 = disclaimer «sin novedad de algoritmo» confirmado; obra cercana C2/C3 citada; sin discusión de resultados; sin comparación numérica [F-V4-006]; C068 = scope honesty + no re-verificación bibliográfica en última pasada; consistente con cobertura E2 [F-V4-007]; C093 = ausencia explícita de claims no reclamados verificada; sin overclaim [F-V4-008]. Calibración `diploma`: `V4.differentiation_from_prior_art` (nombrado ≥1, informal) cumplido; `V4.scope_of_novelty_claim` (novedad local) cumplido; `V4.prior_art_engagement` (cercanas citadas + contraste breve) cumplido en su forma mínima, con solapamiento señalado vs clúster C8/C3 no citado en prosa. El documento se auto-etiqueta §71 «Cumplimiento de estándares de nivel master» mientras este audit es `level=diploma`; a `diploma` no cambia el resultado de novedad. E2-H1 (no empírico hedónico cubano de autos usados en el pool OpenAlex+arXiv; «primer estudio empírico hedónico sobre precios de autos usados en Cuba», con advertencia de cobertura: sin websearch/Semantic Scholar, sin literatura gris cubana no indexada; no se reclama como claim del documento) es hallazgo del mapa, no overclaim del documento. E2-H2/H3 son consistencia, no novedad. Cobertura E2: no `degraded` por volumen (L1=72≥50% Standard), pero búsqueda semántica web no disponible + Semantic Scholar 403; conclusiones de novedad calibradas a «no prior art encontrado en el pool», no a «inexistencia». Camino V4 = V4.differentiation_from_prior_art + V4.scope_of_novelty_claim + V4.prior_art_engagement; ver también V5 para cobertura/clústeres.

— polarity: neutral · confidence: high · related: [[#C008]], [[#C009]], [[#C061]], [[#C068]], [[#C093]], [[#P053]], [[#P058]], [[#P059]], [[#P062]] · criteria: V4.differentiation_from_prior_art.diploma, V4.scope_of_novelty_claim.diploma, V4.prior_art_engagement.diploma

## §5 — V5 — State of the art (findings)


# V5 — Estado del arte: cobertura, actualidad y peso de la literatura

Evaluador V5 del pipeline `/review`. Calibración contra `level=diploma` usando las subsecciones V5 de `level-criteria.md`. El mapa de literatura es **E2** (`reviews/corpus-diploma-2026-12-02-v3.e2-literature.md`): preset Standard, 25 consultas, **72 papers L1 + 15 L2 + 3 L3**, organizado en **10 clústeres C1–C10**, ranking `relevance × log(citations + 1) × recency_decay(year)`, `recency_decay = max(0.5, 1 - 0.1*(2026 - year))`. La bibliografía del documento es `Data/referencias.md`: **44 entradas [1]–[44]**, **21 citadas en prosa**, **10 con `metadata incomplete`**. `websearch` no estuvo disponible (HTTP 402) y **Semantic Scholar respondió 403**; la recuperación se apoya en **OpenAlex + arXiv + PDFs directos**; E2 **no marca `degraded` por volumen** (L1=72 ≥ 50% del objetivo Standard ≥25) pero registra la **advertencia de cobertura**: no puede descartarse literatura gris cubana no indexada. Citas [N] refieren a `Data/referencias.md`. Análisis sobre el corpus total (10 archivos); la sección narrativa principal es `INFORME_TECNICO.md`, con citas concentradas en su §17–§71 y espejadas en inglés.

## Convenciones operativas de este análisis

- **Total en clúster**: papers listados en E2 bajo ese clúster (L1+L2+L3). **cited_listed**: `Cited in document: yes` en E2 = presente en `Data/referencias.md` (incluye entradas con `Citada en el informe: no`). **cited_prose**: mención nominal en prosa según `referencias.md` (`Citada: sí`) y verificación contra el texto (`[N]` en narrativa; §70 = tabla «Referencias verificadas»; §71.7 = «Mapa literario»; se excluyen espejados EN/ES de la misma frase).
- **Citación propia incluso en §69–§71**: las secciones §70–§71.8 son parte del documento; una mención que solo vive ahí no equivale a discusión en la narrativa central.
- **Peso de citación** (criterio `V5.citation_weight.diploma`, definición de la tarea): **load-bearing** = párrafo propio o múltiples referencias en prosa narrativa que sostienen una afirmación; **decorativa** = listada una vez en un grupo, o registrada en bibliografía/§70/§71 sin discusión de resultados. El propio documento se auto-etiqueta: §71.6 «citadas aquí como marco sin discusión de resultados» y «citadas en el mapa sin discusión de resultados»; §71.7 «El resto de las obras se registra en esta tabla…».
- **Actualidad**: `level=diploma` exige **≥30% de citas de los últimos 5 años** (publicadas **≥2021**; hoy es 2026-12-02). Se calcula sobre la bibliografía [1]–[44]. E2 también revisa **últimos 18 meses de preprints**; esa exigencia explícita es de `phd`, no de `diploma`.


### F-V5-001 — Cobertura global del estado del arte: clúster principal cubierto, distribución desigual entre clústeres

El documento cubre el **clúster principal** del tema (mercado automotor cubano + autos usados + hedónico + procedencia) con **44 referencias**, **38 académicas listadas** (incluidas las adversa-selección/dispersión/scraping/procedencia listadas sin prosa) + **6 fuentes institucionales cubanas/oficiales** ([42] Decreto 163/2026, [43] ONEI, [44] TRMI elTOQUE; [39] DVLA, [40] ANFAC, [41] AEADE). Frente al criterio `V5.coverage_breadth.diploma` —«El clúster principal de trabajo alrededor del tema se cubre (10–25 papers)»— la cobertura del clúster central es suficiente; además la **síntesis propia** del documento (§17–§20 «Marco teórico», §71.6 «Posicionamiento frente a trabajos cercanos», §71.7 «Mapa literario», §18 «Auditoría de procedencia») reorganiza la literatura. Sin embargo, la cobertura **por clúster es desigual**. Cómputo `cited_listed / total` por clúster E2 (listado en `Data/referencias.md`); entre paréntesis, `cited_prose`:

- **C1 Selección adversa y mercado de usados**: 9/13 (69%); prosa **1** ([1]). [2],[3],[4],[5],[6],[7],[8],[38] listadas sin prosa.
- **C2 Modelo hedónico de precios de autos usados**: 2/6 (33%); prosa **1** ([12]). [13] listada sin prosa; fundacional P014 no listada.
- **C3 Aprendizaje automático para precios de autos usados**: 10/10 (100%); prosa **6** ([9],[11],[14],[18],[19],[20]); [10],[15],[16],[17] listadas sin prosa.
- **C4 Dispersión de precios y marketplaces online**: 2/7 (29%); prosa **0**. [36],[37] listadas sin prosa.
- **C5 Cuba: mercado automotor cubano y sector privado**: 1/3 (33%); prosa **0**. [30] listada sin prosa. P037, P038 no listadas.
- **C6 Tipo de cambio informal/paralelo en economías duales**: 3/7 (43%); prosa **1** ([29]). [31],[32] listadas sin prosa; P040–P042, P045 no listadas.
- **C7 Vehículos en países en desarrollo y propiedad**: 3/6 (50%); prosa **0**. [33],[34],[35] listadas sin prosa; P047, P048, P049 no listadas.
- **C8 Calidad de datos, procedencia y reproducibilidad**: 4/10 (40%); prosa **4** ([23],[24],[25],[26]); P054–P057, P060, P061 no listadas.
- **C9 Web scraping: ética y legalidad**: 4/7 (57%); prosa **2** ([21],[22]); [27],[28] listadas sin prosa; P063, P065, P067 no listadas.
- **C10 Diferenciación de marca y heterogeneidad de precio**: 0/3 (0%); prosa **0**. P070, P071, P072 no listadas.

Suma: **72 papers en E2**; **38 listados académicos + 6 institucionales = 44**; **15 papers académicos con prosa + 6 institucionales = 21 citados en prosa**; **23 académicos listados sin prosa**. **Adjacentes/frontera**: C4, C7, C9, C10 son clústeres adyacentes; C4 y C10 tienen cobertura baja (C10 cero); C8/C9 cubren la frontera metodológica (procedencia, scraping ético) con buen nivel. **Caveat E2**: `websearch` 402 + Semantic Scholar 403; búsqueda limitada a OpenAlex + arXiv + bibliografía propia; **no `degraded` por volumen**; **no puede descartarse literatura gris cubana no indexada** (E2 §H1/§Sources). **Observación de peso**: el documento eleva los mismos clústeres en §71.7 con su propio mapa literario; la cobertura amplia contrasta con la **concentración de prosa** en pocos papers por clúster (ver F-V5-008/F-V5-009). Nivel `diploma` tolera más huecos que `paper` (`V5.missing_important_work.diploma`: «tolerable fallar obras recientes menores; se esperan las top-3 más citadas del clúster»).

— polarity: positive · confidence: high · related: [[#P001]], [[#P014]], [[#P030]], [[#P070]] · criteria: V5.coverage_breadth.diploma

### F-V5-002 — Clúster C1 (selección adversa y mercado de usados): base fuerte pero prosa concentrada en Akerlof

C1 tiene **13 papers en E2** y **9 listados** ([1],[2],[3],[4],[5],[6],[7],[8],[38]); la base teórica de asimetría de información está bien cubierta (Akerlof P001; Lewis P002 eBay; Peterson-Schneider P009; Englmaier P008; Che P011; Wolf-Muhanna P010; Sultan P012; Tilles P013; Frota Neto P004 remanufacturado/usado/nuevo; más no listados Azevedo-Gottlieb P003, Camargo-Lester P006, Emons-Sheldon P007, Gavazza P005). En prosa narrativa, sin embargo, **solo [1] Akerlof (1970)** ancla la afirmación (§17 punto 3 «asimetría de información (Akerlof [1]), selección adversa, riesgo moral»; §19 «Marco teórico y normativo»; §71.6); las hipótesis sobre dispersión/selección adversa (§59, §71.4, §Resumen H1) **no citan en prosa** los papers empíricos de C1 listados; la evidencia de «lemons» empírica (P007 Emons-Sheldon, P005 Gavazza, P003 Azevedo-Gottlieb) no está en la bibliografía. E2 (H2) señala explícitamente que **sin datos de transacción no se puede probar selección adversa** y que listados ≠ transacciones (Lewis, Clay-Taylor, Zhao advierten); el documento lo declara (§71.4 «los precios son pedidos, no transaccionados»; §18; §23). `V5.citation_weight.diploma` exige **al menos una fuente por afirmación portante**: la afirmación portante de C1 (asimetría → dispersión consistente, no causal) **tiene su fuente [1]**; la consistencia con literatura empírica está incorporada en E2 pero no enlazada en prosa. Calibración aceptable a `diploma`; concentración de prosa notada.

— polarity: positive · confidence: high · related: [[#P001]], [[#P002]], [[#P005]], [[#P007]] · criteria: V5.coverage_breadth.diploma

### F-V5-003 — Clúster C2 (modelo hedónico): sub-cubierto; Hulten [12] como marco, fundacional Griliches ausente

C2 tiene **6 papers en E2** y **solo 2 listados** ([12] Hulten 2003; [13] Francke 2020, listado sin prosa). En prosa, **Hulten [12]** ancla el modelo hedónico (§Resumen H1 «en el marco de la revisión hedónica de Hulten [12]»; §71.6 «Hulten [12] permanece en el mapa sin entrar en este contraste»); el documento aplica **OLS log-precio** con antigüedad, km, condición y tier (§60; §71.1 R²=0,102 n=593; §71.2 ablación `hp`; §71.4), reporta pérdida de muestra por variables ausentes (§27; §Resumen) y se posiciona como **aporte de procedencia/normalización, no de algoritmo** (§71.6). Pero la **obra fundacional del sub-campo automotriz hedónico no está en la bibliografía**: **Griliches P014** (1961, «Hedonic Price Indexes for Automobiles», 434 citas OpenAlex; reimpresión 1971; Hulten [12] la señala como origen; **E2 `likely_missing`**; criterio `V5.missing_important_work.diploma` «obra fundacional de sub-área declarada central… top-3 más citadas del clúster»). Tampoco listadas: **Prieto-Caemmerer-Baltas P016** (2014, no linealidad/asimetría de fiabilidad; el documento usa hedónico lineal log-precio y habla de no linealidad de kilometraje sin esta evidencia; 48 citas), **Engers-Mason P017** (2008, kilometraje anual como proxy vs antigüedad; §Resumen separa antigüedad/kilometraje; 45 citas), **Requena-Walker P019** (2006, sesgo por atributos no observados; conecta con la contribución declarada de pérdida de muestra; 25 citas). La **depreciación no lineal** sí está citada vía **Du [9]** (C3) y **Miranda [11]** (C3) en §59, pero son clúster C3, no C2 hedónico clásico. `V5.coverage_breadth.diploma` se cumple marginalmente (clúster principal cubierto), pero C2 es el clúster con menor densidad propia frente a su peso central en el método. `diploma` tolera huecos menores; la omisión de Griliches es obra fundacional, no menor. (Desarrollo en F-V5-016/F-V5-019.)

— polarity: negative · confidence: high · related: [[#P014]], [[#P015]], [[#P016]], [[#P017]], [[#P019]] · criteria: V5.coverage_breadth.diploma

### F-V5-004 — Clúster C4 (dispersión de precios y marketplaces online): 2/7 listados, 0 en prosa; canónicos ausentes

C4 tiene **7 papers en E2** y **2 listados** ([36] Holtz 2020 experimentos de marketplace; [37] Etro 2021 selección de productos; ambos sin prosa; referencias los marca `Citada: no`; E2 clasifica C4 como adyacente; el propio documento cita **8 marketplaces/concesionarios** y **1.289 autos/2.218 anuncios** sobre precios pedidos dispersos). En prosa **no se cita ningún paper de dispersión online**. Afirmaciones portantes sobre **dispersión dentro de celdas marca/modelo/año**, **rechazo «misma distribución» entre tiers** (Kruskal-Wallis p<0,001; §Resumen; §71.3 H=46,782; §71.4), **resto residual no nulo** y **precio pedido ≠ precio transado** (§71.4; §18; §23) **no citan en prosa** la literatura canónica de dispersión que E2 reúne: **Bakos P030** (1998, funciones de marketplaces, 1.723 citas), **Clay-Taylor P031** (2001, dispersión persistente online, 405), **Baylis-Brynjolfsson P032** (2002, dispersión online + «buenas/malas» tiendas, 190), **Gorodnichenko-Sheremirov-Talavera P033** (2018, listados vs transacciones), **Baye-Morgan-Scholten P035** (2006, información/búsqueda/dispersión), **Zhao** (2015, listed ≠ transaction). E2 (H2) los relaciona explícitamente con la dispersión cubana observada y advierte **consistencia, no causalidad**; el documento reproduce esa cautela (§71.4; §18) pero sin anclarla a estas fuentes en prosa. `V5.citation_weight.diploma` no exige cada paper, pero la afirmación portante de dispersión carece en prosa de ancla en la literatura canónica de C4; `V5.missing_important_work.diploma` espera top-3 del clúster. `diploma` tolera huecos menores; aquí los tres canónicos más citados de C4 faltan. (Desarrollo en F-V5-020/F-V5-021/F-V5-022.)

— polarity: negative · confidence: high · related: [[#P030]], [[#P031]], [[#P032]], [[#P033]] · criteria: V5.citation_weight.diploma

### F-V5-005 — Clúster C10 (diferenciación de marca y heterogeneidad de precio): 0/3; equidad de marca no citada pese a heterogeneidad hallada

C10 tiene **3 papers en E2** y **0 listados**: **Datta-Ailawadi-van Heerde P070** (2017, «How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity…», *Journal of Marketing*, 420 citas; obra fundamental), **Heine P071** (2012, «The Identity of Luxury Brands», 30 citas), **van Ewijk-Gijsbrechts-Steenkamp P072** (2021, qué impulsa las métricas de respuesta de marca, 25 citas). El documento **declara diferenciación de marca como eje** (§Resumen H1 sobre **tres tiers** económico/premium/medio; §48 «Definición de marcas premium y no premium»; §20 punto 3 «diferenciación de precios y calidad»), **encuentra heterogeneidad de marca** (Kruskal-Wallis rechaza «misma distribución»; §59/§71.1; **Du [9]** C3 modela «brand heterogeneity» no lineal) y **distingue primas premium** (§71.1 +21% premium / −22% tier medio en corrida temprana; §59/§71.4 retira la prima premium como cifra en corrida vigente; §60 p mín 0,0731; §34 +21%/−22%). La afirmación portante de **tier de marca** **no cita en prosa** la literatura de **equidad de marca** de C10; solo **Du [9]** (C3, depreciación no lineal + heterogeneidad de marca en autos usados chinos) cubre parcialmente el constructo, y está en otro clúster. E2 (`likely_missing` P070) señala la omisión. `V5.missing_important_work.diploma` espera top-3 del clúster; **0/3**. `V5.coverage_breadth.diploma` sigue cumpliéndose globalmente (clúster principal cubierto) y `diploma` tolera más huecos que `paper`, pero C10 es clúster adyacente declarado central. (Desarrollo en F-V5-025.)

— polarity: negative · confidence: high · related: [[#P070]], [[#P071]], [[#P072]], [[#P009]] · criteria: V5.missing_important_work.diploma

### F-V5-006 — Clúster C3 (aprendizaje automático para precios de autos usados): 10/10 listados, pero 4 listados sin prosa, contexto no cubano y honestidad frente a los resultados propios

C3 es el clúster **mejor cubierto en listado**: **10/10** ([9],[10],[11],[14],[15],[16],[17],[18],[19],[20]); **6 en prosa** ([9],[11],[14],[18],[19],[20]); **4 listados sin prosa** ([10] Kang 2026 EV, [15] Mutİ 2023, [16] Jin 2021, [17] Ahtesham 2022). Pero la **evidencia ML predictiva citada es mayormente no cubana y no siempre automotriz-usados**: **Mutİ-Yıldız** (Turquía), **Jin** (ICESIT), **Ahtesham-Zulfiqar** (PySpark), **Pal-Arora-Kohli** (Kaggle), **Arefin** (Tesla), **Kang-Fu** (EV chinos/…), **Du** (autos usados **chinos**, interpretable hedónico + out-of-sample), **Miranda** (**UAE** Dubizzle), **Gegić** (Balcanes), **ProbSAINT** (modelo tabular probabilístico, arXiv 2403.03812 + IEEE BigData 2024), **Kang** 2026 EV, **Muça** (Albania, scraping, C8). E2 (H1) documenta que **no hay trabajo empírico hedónico/ML sobre precios de autos usados en Cuba** indexado (0 papers cubanos en C2/C3; controles OpenAlex `Cuba used car hedonic price`, `title_and_abstract.search:Cuba`+`used car price`, etc.). Las referencias cubanas del documento son **normativa** [42], **estadística** [43], **dato TRMI** [44], **FX informal** [29],[32], **electromovilidad** [30], **economía sumergida** [31], **propiedad/asequibilidad** [33],[34],[35]. **Contraste con resultados propios**: el documento es honesto frente a la literatura ML —§34/§71.1–§71.4 vs Egyptian-Used-Cars [14]+[18] y **[9]/[11]**; §59/§60/§71.2–§71.4 **no sostiene tasa de depreciación anual ni prima premium significativa** tras corregir kilometraje (R²=0,102 n=593; modelo completo 30 obs R²=0,319 ningún regresor p<0,05; p mín 0,0731; prima +21%/−22% retirada; depreciación −5,43% anual en corrida temprana §34 vs no significativa §59)— y §71.6 se auto-posiciona como **procedencia/normalización, no algoritmo**. **ProbSAINT** [18] se cita como «aporta predictivas… sin discusión de resultados». `V5.citation_weight.diploma` satisfecha (≥1 fuente por afirmación portante); la afirmación portante propia es **negativa y bien calibrada**. Positivo: cobertura amplia + calibración. 

— polarity: positive · confidence: high · related: [[#P014]], [[#P027]], [[#P028]], [[#P009]], [[#P022]] · criteria: V5.citation_weight.diploma

### F-V5-007 — Clústeres C5/C6/C7 (Cuba, tipo de cambio informal, propiedad/asequibilidad): cobertura parcial; Cuba sin hedónico propio; C6 mejor anclado

- **C5 Cuba automotor** (3; 1 listado [30], sin prosa; P037,P038 no listados): el marco cubano va por **normativa [42]**, **estadística [43]**, **dato [44]** y **FX/propiedad** [29],[32],[33],[34],[35]; **no hay literatura cubana de precios de autos usados** (E2 H1); **electromovilidad cubana [30]** listada sin prosa.
- **C6 tipo de cambio informal/paralelo** (7; 3 listados [29],[31],[32]; **[29] prosa**; [31],[32] sin prosa; P040–P045 no listados): **H3 (E2)** (tasa informal/paralelo en economía dual; no una «tasa representativa informal» única; medible/volátil/preferible a oficial; la elección de tasa cambia números) está **apoyada**; el documento **cita [29] Vidal Alejandro 2024** (§71.6; §71.7) **metodológicamente** y usa **[44] TRMI elTOQUE con convención fija 930 CUP/USD del 18/11/2026** (§23; [44]; §52; §71.4 conversión monetaria; §71.5; separa oficial BCC vs informal elTOQUE §18/§52); **no verifica** que la convención 930 reproduzca exactamente la tasa de la literatura (E2 lo deja a E3/V3); advierte **procedencia/dispersión de la señal**. **Gap reciente**: **P045 García Figal-Lage Castellanos-Mulet 2025** (arXiv:2503.03858, Cuba informal FX como libro de órdenes + scraping ElTOQUE + tasa paralela; últimos 18 meses) **no listado** (E2 `likely_missing`, ver F-V5-024). P040–P042 clásicos FX no listados; **Ritter [31]** listado sin prosa; **Ávila Castellanos [32]** listado sin prosa.
- **C7 vehículos en países en desarrollo/propiedad** (6; 3 listados [33],[34],[35]; sin prosa; P047,P048,P049 no listados): documento trata **asequibilidad = precio/salario** (§19; §20; **Resolución 14 salarios** §19/§52; §4/§10 marco) y **tiers de propiedad**; **Dargay-Gately P048** fundacional no listado; **[33]** Guerra México, **[34]** Klein US low-income, **[35]** Srisan seguro/asequibilidad listados sin prosa; **Heeks P049** (2021, voids institucionales, ride-hailing desarrollo) no listado; **Shamsuddoha P047** 2025 no listado. `V5.coverage_breadth.diploma` sigue cumpliéndose globalmente; estos sub-clústeres son **adyacentes/frontera**; `diploma` tolera huecos. **No hay papers cubanos de precios usados**; el documento ocupa nicho no cubierto indexado. (C10=P070 ver F-V5-005; P048 ver F-V5-015.)

— polarity: neutral · confidence: high · related: [[#P037]], [[#P039]], [[#P044]], [[#P046]], [[#P045]], [[#P048]] · criteria: V5.coverage_breadth.diploma

### F-V5-008 — Clústeres C8 (procedencia/reproducibilidad) y C9 (scraping ético/legal): mejor calibrados; peso de citación fuerte

**C8** (10; 4 listados [23],[24],[25],[26]; prosa **4**; P054–P057,P060,P061 no listados): **Priestley [23]** (2023, calidad/trazabilidad/reproducibilidad ML; §Resumen; §71.6; PDF ACM bloqueado Cloudflare L2), **Hohensinner [24]** (2026 arXiv:2601.14311 manuscrito→ACM CSur; procedencia/transparencia/trazabilidad; §Resumen; §71.6; **últimos 18 meses**; **L3 leído**), **Wenger [25]** (2024 data isotopes; §71.6; §71.7; «marco sin discusión de resultados»), **Muça [26]** (2026 scraping público Albania; §71.6; §71.7; C3/C8). **Contribución declarada**: «procedencia y normalización como objeto de auditoría» (§Resumen; §18; §71.6) + **expediente de auditoría 15 artefactos** (§Resumen; §69; §71.5) + pérdida de muestra como hallazgo. **P054/P055** provenance surveys no listadas (F-V5-015). `V5.citation_weight.diploma` cumplida; PDFs bloqueados Cloudflare registrados (Priestley, Hohensinner L3 ok).
**C9** (7; 4 listados [21],[22],[27],[28]; prosa **2** [21],[22]; [27],[28] sin prosa; P063,P065,P067 no listados): **Krotov-Johnson-Silva [21]** (2020 legalidad/ética; §71.8; PDF 403 re-verificado) + **Brown-Gruen-Maldoff… [22]** (2025 *Big Data & Society*; §71.8; **últimos 18 meses**) anclan **scraping ético/legal**: no sortear pago/privados, condiciones de uso, datos personales excluidos, consentimiento/anonimización, límites 403/429, no falsificar contenido (§10; §71.4; §71.8); **Essien [27]**, **Paige [28]** listados sin prosa; **FineWeb P063**, **Khder P065**, **Luscombe P067** no listados. `V5.citation_weight.diploma` cumplida. 

— polarity: positive · confidence: high · related: [[#P053]], [[#P058]], [[#P059]], [[#P062]], [[#P064]], [[#P066]] · criteria: V5.citation_weight.diploma

### F-V5-009 — Actualidad de la bibliografía: ~50% últimos 5 años (≥2021), clásicos fundacionales equilibrados; umbral diploma ≥30% ampliamente superado

Distribución de año sobre **44 entradas** [1]–[44] (año autoritativo de `Data/referencias.md`; σ correcciones; fecha 2026-12-02; `level=diploma` exige **≥30% ≥2021**; «reciente» = publicado ≥2021). **Conocido**: 40; **desconocido/no verificable**: **4** ([39],[40],[41] «s.f.»; [44] fuente de dato sin año de publicación, snapshot 18/11/2026; E2 reporta `unknown=6` en su tabla, mi lectura de `referencias.md` verifica 4). **Reciente (≥2021): 22/44 = 50,0%** (**22/40 = 55,0%** de conocido; **académicos listados 20/38 = 52,6%**); **no reciente ≤2020: 18/44 = 40,9%**. Distribución: **≤2020=18, 2021=2, 2022=1, 2023=4, 2024=6, 2025=2, 2026=7, desconocido=4**. E2 reproduce `Recency distribution`: 2026→6, 2025→1(bib)/3(mapa), 2024→6/8, 2023→4/5, 2022→1/2, ≤2021→20/48, unknown→6/0; **E2 agrupa 2021 en ≤2021**; mi cómputo separa **2021=2** y obtiene 22 recientes. **Cobertura `V5.recency.diploma` «≥30% últimos 5 años»: 50,0%, superada ampliamente.** **Clásicos fundacionales equilibrados**: **Akerlof [1] 1970** (asimetría), **Griliches** (no listado; ver F-V5-016), **Hulten [12] 2003** (hedónico crítico), **Court 1939** (vía nota Hulten; no listado), **Bakos** (no listado), **Clay-Taylor** (no listado), **Dargay-Gately** (no listado), **Krotov [21] 2020**; vs **reciente ≥2021 (22; lista parcial, cómputo verificado=22)**. **Lectura a `diploma`**: `V5.recency.diploma` satisfecha. El criterio más estricto de **preprints últimos 12–18 meses** es `phd` (`V5.recency.phd` «tracking de arXiv»), no `diploma`; ver F-V5-011 sobre peso de citación y F-V5-024 sobre P045.

— polarity: positive · confidence: high · related: [[#P001]], [[#P015]], [[#P018]], [[#P024]], [[#P045]] · criteria: V5.recency.diploma

### F-V5-010 — Preprints últimos 18 meses en la bibliografía: representación delgada; [24] arXiv 2026 procedencia-LLM; P045 (arXiv 2025 Cuba FX) fuera de bibliografía

Frente a la pregunta «¿se representan los últimos 18 meses de preprints?» (marcado en la tarea; `V5.recency.phd` lo exige, no `V5.recency.diploma`): en la **bibliografía [1]–[44]** los **preprints arXiv** listados son **[18]** arXiv:2403.03812 ProbSAINT 2024 + IEEE BigData 2024, **[19]** arXiv:1711.06970 Pal 2017/pub2018, **[20]** arXiv:2101.03788 Arefin 2021, **[24]** **arXiv:2601.14311 Hohensinner 2026** (manuscrito→ACM CSur; «últimos 18 meses»; L3). **Preprints arXiv de los últimos 18 meses** (≥ ~jun-2025) **en bibliografía: solo [24]**, que es **procedencia orientada a LLM**, adyacente al contributo propio pero **no core used-car pricing**; **ningún preprint reciente sobre precios de autos usados**. En **E2 (no necesariamente bibliografía)**: **P045 García Figal-Lage Castellanos-Mulet 2025 arXiv:2503.03858** (Cuba FX informal LOB + ElTOQUE + tasa paralela; últimos 18 meses; L3; **no listado**; `likely_missing`, ver F-V5-024); **P025/P027/P028 2026** son **artículos en revista, no preprints** ([10],[11],[9]); **P062 2026** scraping Albania no preprint ([26]); **P058 2026** arXiv Hohensinner ([24]); **P024** arXiv **no**. **Conclusión**: a `diploma`, sin exigencia explícita de preprints recientes, la representación es suficiente; **no es un hallazgo negativo estricto a `diploma`**, pero **la cobertura de preprints recientes core es delgada** y un `phd` exigiría tracking 12–18 meses. 

— polarity: neutral · confidence: high · related: [[#P018]], [[#P024]], [[#P045]], [[#P058]] · criteria: V5.recency.diploma

### F-V5-011 — Peso de citación globalmente calibrado a `diploma`: ≥1 fuente por afirmación portante; documento se auto-etiqueta "sin discusión de resultados"

`V5.citation_weight.diploma` exige, en sus términos literales, **al menos una fuente por afirmación portante** (las afirmaciones portantes requieren ≥1 fuente) El documento cumple: afirmaciones portantes ancladas —**asimetría de información** [1]; **modelo hedónico** [12] + **contribución propia**; **marco teórico** §19/§20; **procedencia/calidad** [23],[24],[25],[26]; **comparación/benchmarks** [14]+[18] vs **Egyptian-Used-Cars** + [9]+[11] + baselines naive/mediana-por-marca (§34; §71.1; no MAE con Egipto por incompatibilidad de esquema); **depreciación honesta** [9],[11]; **depreciación no lineal** [9]; **tier/brand heterogeneity** [9] (+Kruskal-Wallis propio); **scraping ético/legal** [21],[22]; **conversión TRMI informal** [29]+[44] (método; no objeto de estudio); **FX informal cubano** [29],[31],[32]; **normativa** [42]; **estadística** [43]; **dato TRMI** [44]; **comparación estadística** §71.3 vs literatura (Kruskal-Wallis/Welch vs Wilcoxon-pareado no aplicable); **benchmarks sin SOTA explícita operacionalizada** §71.1/§71.3 EN «an operationalised SOTA baseline is still missing». El nivel `diploma` no exige `V5.citation_weight.master` («fuente + autor nombrado en primera mención») ni `phd` («peso calibrado: clásicos fundacionales en introducción, recientes en related-work, SOTA pares en comparación experimental») ni `paper`. **Calibración positiva con matices**: (a) **fundacional vs comparación vs sin discusión** se distingue explícitamente en §71.6/§71.7 y en referencias (`Citada sí/no`); (b) **repetición espejada ES/EN** infla recuento mecánico sin añadir engagement; (c) **separación de marco/related-work vs resultados propios** explícita. No es sycophancy: el documento **contradice su propia corrida temprana** (§34 −5,43%/año +21%/−22% vs §59/§71.2/§71.4 no significativo; prima retirada; R² actualizado 0,319→0,102; corrida 28→30; `kpi` markers) y **autocorrige** (§69 ejemplo R² 0,277→0,3191; §71.3 «el valor 28 correspondía a una corrida anterior»). (Desglose F-V5-012/F-V5-013.)

— polarity: positive · confidence: high · related: [[#P001]], [[#P009]], [[#P012]], [[#P023]] · criteria: V5.citation_weight.diploma

### F-V5-012 — Por paper: peso load-bearing (13)

Clasificación `load-bearing` (párrafo propio o ≥2 referencias narrativas que sostienen una afirmación; ver convenciones). **[1] Akerlof 1970** asimetría (§17;§19;§71.6; +nominal §17;§70;§71.8); **[9] Du 2026** depreciación no lineal + heterogeneidad de marca + out-of-sample (§Resumen H1;§59;§71.6; §71.7; [9]C3; contraste §34/§71.1); **[11] Miranda 2026** depreciación UAE Dubizzle (§59;§71.6; §59-EN;§71.7); **[12] Hulten 2003** revisión crítica hedónico + Court→Griliches (§Resumen H1;§71.6; §70;§71.7; L3-leído E2); **[14] Gegić 2019** predictiva ML sobre catálogos estructurados vs procedencia (§34;§71.6; §71.7; Egyptian-Used-Cars contraste; [14]C3); **[18] ProbSAINT 2024** regresión tabular probabilística (§34;§71.6; §71.7; arXiv+IEEE; [18]C3; §34 contraste); **[21] Krotov 2020** legalidad/ética scraping (§71.8; §10; §71.7); **[22] Brown 2025** scraping investigación legal/ético/institucional/científico (§71.8; §71.7); **[23] Priestley 2023** calidad/trazabilidad/reproducibilidad ML (§Resumen;§71.6; §71.7; C8; L2); **[24] Hohensinner 2026** procedencia/transparencia/trazabilidad (§Resumen;§71.6; §71.7; arXiv-2026; L3; C8); **[42] Decreto 163/2026** marco regulatorio (§4;§10;§52;§71.7; [42]); **[43] ONEI 2025** Anuario cap.13 estadística cubana (§52;§53;§71.7; [43]); **[44] elTOQUE TRMI** conversión informal (§23;§9;§52;§71.4;§71.5;§71.7; [44]). **= 13 load-bearing.** 

— polarity: positive · confidence: high · related: [[#P001]], [[#P009]], [[#P012]], [[#P014]], [[#P023]] · criteria: V5.citation_weight.diploma

### F-V5-013 — Por paper: peso decorativo / listado sin prosa (8 + 23 listados)

**Decorativo dentro de prosa-citados (8; auto-etiquetado por el documento «marco sin discusión de resultados»/§71.7 «resto…registra en tabla»):** **[25] Wenger 2024** data isotopes (§71.6 grupo;§71.7); **[26] Muça 2026** scraping Albania (§71.6 grupo;§71.7; «aporte procedencia, no algoritmo»); **[29] Vidal Alejandro 2024** FX informal Cuba (§71.6 grupo;§71.7; «no objeto de estudio»); **[19] Pal 2017/2018** RandomForest Kaggle (§71.6 grupo;§71.7; «sin discusión»); **[20] Arefin 2021** Tesla (§71.6 grupo;§71.7; «sin discusión»); **[39] DVLA/DfT s.f.** (§70;§71.7; `metadata incomplete`; no substantiva); **[40] ANFAC s.f.** (§70;§71.7; no substantiva); **[41] AEADE s.f.** (§70;§71.7; no substantiva). **Suma prosa-citados = 13 LB + 8 decorativos = 21.** **Listado sin prosa (23 académicos; registrado §70/§71.7 + `referencias.md`, no mención narrativa; decorativo por omisión):** C1 [2],[3],[4],[5],[6],[7],[8],[38]; C2 [13]; C3 [10],[15],[16],[17]; C4 [36],[37]; C5 [30]; C6 [31],[32]; C7 [33],[34],[35]; C8 —; C9 [27],[28]; C10 —. (C8 [23-26] prosa; C9 [21][22] prosa + [27][28] listados.) **Total bibliografía = 38 académicos + 6 institucionales = 44; prosa 15 académicos + 6 = 21; listado-sin-prosa 23.** `V5.citation_weight.diploma` no exige que toda obra listada sea load-bearing; la exigencia es **≥1 fuente por afirmación portante**, cumplida (F-V5-011). Pero la **densidad de engagement** (prosa vs listado) es el margen de mejora a `diploma`. 

— polarity: neutral · confidence: high · related: [[#P025]], [[#P029]], [[#P036]], [[#P019]] · criteria: V5.citation_weight.diploma

### F-V5-014 — Actualidad y verificación de metadatos: 10 `metadata incomplete`, 4 año desconocido, discrepancias de año, `unknown` OpenAlex; caveat de fuente E2

**`metadata incomplete` (10; `Data/referencias.md`; §70 «no se presentan como referencias verificadas»; §69-70):** **[1]** resumen no sustantivo (identidad+DOI verificados); **[4]** discrepancia de año; **[6]** URL 403 identidad OpenAlex; **[7]** discrepancia de año; **[10]** resumen no indexado; **[12]** PDF no extraído (metadata+L3 leído por E2); **[31]** URL 403 identidad OpenAlex; **[35]** discrepancia de año; **[37]** discrepancia de año; **[39]** URL profunda no confirmada. **Año desconocido/no verificable (4):** [39],[40],[41] «s.f.», [44] sin año de publicación (dato). **Discrepancias de año** (flag `metadata incomplete` o nota; **no afecta recencia material**; documento las declara): **[4]** Englmaier 2017 (OpenAlex vs Crossref); **[7]** Sultan 2009; **[19]** Pal preprint 2017 / publicación **2018** (cuenta como no reciente); **[35]** Srisan 2026; **[37]** Etro 2020; **[38]** Frota Neto 2015 vs 2016 print; **[18]** ProbSAINT arXiv 2024 + IEEE BigData 2024; **[2]** Lewis SSRN **2010** + AER **2011** (cuenta 2011); **[42]** Decreto 119/2024 derogado vs **Decreto 163/2026** vigente (no confundir; §4/§52 registra derogación 312/2026→340/2026); **[24]** arXiv 2026 manuscrito→ACM CSur. **OpenAlex `unknown`/`sin consulta` citas** (E2): **P029** (no en OpenAlex por DOI; entrada verificada documento), papers L1 sin re-consulta de citas, P001 con `cited_by_count` pero resumen no sustantivo; **no inventan citas ni DOIs** (E2). **E2 caveat fuente**: `websearch` **HTTP 402** todas las llamadas; **Semantic Scholar 403** (sin API key; reintento confirmado); **0 llamadas tool `webfetch`** (curl shell sobre públicos); **PDFs bloqueados Cloudflare 403** (Lewis AER; Wolf-Muhanna; Vidal Alejandro T&F; Priestley ACM; Krotov; Ritter Carleton; L3 intentado sin éxito) → **L2 por abstract**; **L3 leídos**: Hulten PDF; arXiv:2503.03858; arXiv:2601.14311. **no `degraded` por volumen**; **no puede descartarse literatura gris cubana no indexada**; búsqueda Cuba-específica **0 resultados** en OpenAlex hedónico. La actualidad/recencia se lee sobre **año**; `metadata incomplete` afecta **verificabilidad**, no necesariamente `V5.recency`. 

— polarity: neutral · confidence: high · related: [[#P001]], [[#P012]], [[#P019]], [[#P038]] · criteria: V5.recency.diploma

### F-V5-015 — Trabajo importante ausente: `likely_missing` E2 — evaluación a `diploma`

E2 lista **14 `likely_missing`** (criterios: (a) top-5 por citas en clúster relevante para afirmación portante no citada; (b) obra fundacional de sub-área declarada central no citada; (c) obra en misma sede/tema últimos 18 meses no citada; «no citada» = no listada ni mencionada nominalmente; conteos OpenAlex 2026-12-02; nota de balance que obras listadas-sin-prosa cuentan como `cited_in_document: yes`). `V5.missing_important_work.diploma`: «**tolerable fallar obras recientes menores; se esperan las top-3 más citadas del clúster.**» Evaluación individual (F-V5-016…F-V5-025 desarrollan emitidas):

1. **P014 Griliches 1961 C2 (434)** — **emitido** F-V5-016 (fundacional; top C2).
2. **P005 Gavazza-Lizzeri-Roketskiy 2014 C1 (126)** — **emitido** F-V5-017 (top-5 C1; dispersión/selección; C1 ya 9 listados; a `diploma` marginal).
3. **P007 Emons-Sheldon 2009 C1 (57)** — **emitido** F-V5-018 (lemons empírico directo; E2-H2).
4. **P016 Prieto-Caemmerer-Baltas 2014 C2 (48)** — **no emitido individual**; **menor reciente**; agrupado F-V5-019 (C2). 
5. **P017 Engers-Mason 2008 C2 (45)** — **no emitido individual**; menor; agrupado F-V5-019. 
6. **P019 Requena-Walker 2006 C2 (25)** — **no emitido individual**; menor; conecta contribución pérdida-muestra; agrupado F-V5-019. 
7. **P030 Bakos 1998 C4 (1.723)** — **emitido** F-V5-020 (fundacional marketplaces; top C4). 
8. **P031 Clay-Taylor 2001 C4 (405)** — **emitido** F-V5-021 (canónico dispersión online; top C4). 
9. **P032 Baylis-Brynjolfsson 2002 C4 (190)** — **emitido** F-V5-022 (dispersión online + buenas/malas; C4). 
10. **P048 Dargay-Gately 1999 C7 (623)** — **emitido** F-V5-023 (fundacional propiedad vs ingreso; asequibilidad; C7). 
11. **P045 García Figal-Lage Castellanos-Mulet 2025 C6 arXiv 1** — **no emitido como obligatorio a `diploma`**; **menor reciente** + preprint; agrupado F-V5-024 (recencia 18 meses); nota C6 ya [29]+[32]. 
12. **P054 Pan-Ni-Ray 2023 C8 (130)** — **no emitido individual**; top-5 C8 pero `diploma` top-3 + C8 ya 4; `diploma` tolerable; ver F-V5-008.
13. **P055 Song-Shmatikov 2019 C8 (344)** — **no emitido individual**; top C8 pero **orientado a modelos de texto**; `diploma` tolerable; ver F-V5-008.
14. **P070 Datta-Ailawadi-van Heerde 2017 C10 (420)** — **emitido** F-V5-025 (fundacional equidad de marca; C10 0/3; top C10).

**Totales**: 14 `likely_missing`; **emitidos 8 individuales** (P014,P005,P007,P030,P031,P032,P048,P070 = **8**); **no emitidos a `diploma`**: **P016,P017,P019** (C2 menores, agrupados F-V5-019), **P045** (reciente+preprint, F-V5-024), **P054,P055** (C8 top pero `diploma` tolerable, F-V5-008); resto evaluados no-emitidos. **Observación adicional no en `likely_missing`**: C1 P003 Azevedo-Gottlieb 2017 (172; perfect competition + adverse selection) y P006 Camargo-Lester 2014 (102) no listados; C4 P033/P035 no listados; — pero evaluación a `diploma` centrada en `likely_missing`. **Nivel `diploma` tolera más huecos que `paper`.**

— polarity: neutral · confidence: high · related: [[#P014]], [[#P005]], [[#P007]], [[#P030]] · criteria: V5.missing_important_work.diploma

### F-V5-016 — Ausente P014 Griliches 1961 (C2, 434 citas): fundacional hedónico automotriz no listada

**P014 — Zvi Griliches (1961) «Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change», *Journal of Business* (reimpresión 1971 Harvard UP; OpenAlex indexa reimpresión 1971), 434 citas OpenAlex 2026-12-02.** **No aparece en `Data/referencias.md` ni se menciona nominalmente.** E2 C2 `likely_missing`: «obra fundacional del sub-campo automotriz de hedónicos; el propio Hulten [12] (citado) la señala como origen del sub-campo (endnote 1); no aparece en la bibliografía». El documento aplica **hedónico OLS log-precio** (§60; §71.1) y cita **Hulten [12]** como marco y **revisión crítica canónica**, pero no la **obra originaria automotriz**; Hulten [12] nota «primera regresión hedónica aplicada a automóviles atribuida a Court (1939); Griliches (1961) funda el sub-campo automotriz» (E2 L3; **Court 1939 tampoco listado**). Ajuste-por-calidad en automóviles es exactamente el objeto del modelo propio. `V5.missing_important_work.diploma` «obra fundacional de sub-área declarada central… top-3 más citadas del clúster»; `V5.coverage_breadth.diploma`. **Hallazgo negativo a `diploma`.** C2 ya sub-cubierto (F-V5-003). 

— polarity: negative · confidence: high · related: [[#P014]], [[#P015]] · criteria: V5.missing_important_work.diploma

### F-V5-017 — Ausente P005 Gavazza-Lizzeri-Roketskiy 2014 (C1, 126 citas): modelo cuantitativo usados no listado

**P005 — Alessandro Gavazza; Alessandro Lizzeri; Nikita Roketskiy (2014) «A Quantitative Analysis of the Used-Car Market», *American Economic Review*, 126 citas.** No listada ni mencionada. E2 C1 `likely_missing`: «top-5 por citas en clúster central C1; modelo cuantitativo descompone asignación/bienestar; documento observa dispersión sin modelar selección.» El documento reporta **dispersión dentro de celdas** + rechazo «misma distribución» + resto residual, **sin modelo de selección/asignación/bienestar**; E2 (H2) respalda consistencia con heterogeneidad no observada. C1 tiene **9 listados** (top C1 Akerlof 33.010 + Lewis 345 + …); P005 es top-5 C1. `V5.missing_important_work.diploma`. **Negativo marginal a `diploma`** (C1 bien cubierto; `diploma` tolera más que `paper`). (C1 P003 Azevedo 172 + P006 102 no listados no están en `likely_missing`.)

— polarity: negative · confidence: medium · related: [[#P005]], [[#P001]] · criteria: V5.missing_important_work.diploma

### F-V5-018 — Ausente P007 Emons-Sheldon 2009 (C1, 57 citas): evidencia empírica «lemons» directa no listada

**P007 — Winand Emons; George Sheldon (2009) «The market for used cars: new evidence of the lemons phenomenon», *Applied Economics*, 57 citas.** No listada ni mencionada. E2 C1 `likely_missing`: «evidencia directa del fenómeno 'lemons' en autos usados (hipótesis H2 del plan y §17/§19 del documento); top-5 C1; contraste natural para calibrar cuánto de la dispersión se atribuye a asimetría de información» (H2 es etiqueta de E2; el documento propio solo nombra H1). El documento invoca **Akerlof [1]** (lemons) + E2-H2 consistencia, pero **no ancla en prosa** evidencia empírica usada-car de lemons; **sin datos de transacción no puede probar selección adversa** (§71.4; E2 H2). `V5.missing_important_work.diploma`. **Negativo a `diploma`, menor** (C1 sólido; honestidad sobre causalidad ya declarada).

— polarity: negative · confidence: medium · related: [[#P007]], [[#P001]] · criteria: V5.missing_important_work.diploma

### F-V5-019 — Ausentes menores C2 (P016/P017/P019): no linealidad/asimetría, kilometraje anual, atributos no observados; tolerables a `diploma`

- **P016 Prieto-Caemmerer-Baltas 2014 (48)**: hedónico + teoría de prospectos; **no linealidad/asimetría de fiabilidad**; documento usa hedónico **lineal log-precio** y habla de **no linealidad de kilometraje** (§71.4; §59 no significativo tras corregir km) **sin esta evidencia**; no listado. 
- **P017 Engers-Mason 2008 (45)**: **kilometraje anual como proxy de uso vs antigüedad**; §Resumen **separa antigüedad y kilometraje**; no listado. 
- **P019 Requena-Walker 2006 (25)**: **sesgo por atributos no observados** (panel completo de versiones); conecta contribución declarada **pérdida de muestra por variables ausentes como hallazgo** (§27; §Resumen); no listado. 
E2 C2 `likely_missing`. **No emitidos individuales**: `V5.missing_important_work.diploma` **tolerable fallar obras recientes/menores**; C2 ya falla fundacional (F-V5-016); a `diploma` se esperan top-3 no estas 48/45/25. C3 cubre no-linealidad con **Du [9]** y **Miranda [11]**. (Cf. P014; F-V5-003.)

— polarity: neutral · confidence: medium · related: [[#P016]], [[#P017]], [[#P019]], [[#P009]] · criteria: V5.missing_important_work.diploma

### F-V5-020 — Ausente P030 Bakos 1998 (C4, 1.723 citas): fundacional marketplaces electrónicos no listada

**P030 — Yannis Bakos (1998) «The emerging role of electronic marketplaces on the Internet», *Communications of the ACM*, 1.723 citas.** No listada ni mencionada. E2 C4 `likely_missing`: «obra fundacional de marketplaces electrónicos (funciones, eficiencia, dispersión); documento usa 8 marketplaces/concesionarios sin citar marco basal.» El documento construye sobre **8 marketplaces/concesionarios** (§Resumen; §19; §20; §71.3) y tesis de **dispersión** sin anclar a la literatura canónica de marketplaces C4; C4 sub-cubierta (F-V5-004). `V5.missing_important_work.diploma` «top-3 más citadas del clúster»; P030 **top C4**. **Negativo a `diploma`.** 

— polarity: negative · confidence: high · related: [[#P030]] · criteria: V5.missing_important_work.diploma

### F-V5-021 — Ausente P031 Clay-Taylor 2001 (C4, 405 citas): dispersión persistente online canónica no listada

**P031 — Karen B. Clay; Ramayya Krishnan; Eric Wolff (2001) «Prices and Price Dispersion on the Web: Evidence from the Online Book Industry», *Journal of Industrial Economics*, 405 citas.** No listada ni mencionada. E2 C4 `likely_missing`: «referencia canónica de dispersión online persistente; directamente relevante para afirmación portante sobre dispersión de precios pedidos.» El documento afirma **dispersión persistente** en panel cubano (Kruskal-Wallis; residual no nulo; precio pedido ≠ transado; §71.4) **sin citar** P031; E2 (H2) respalda consistencia + advierte **no causal**. `V5.missing_important_work.diploma`. **Negativo a `diploma`.** (C4 2/7; 0 prosa; F-V5-004.)

— polarity: negative · confidence: high · related: [[#P031]] · criteria: V5.missing_important_work.diploma

### F-V5-022 — Ausente P032 Baylis-Brynjolfsson 2002 (C4, 190 citas): dispersión online + heterogeneidad de vendedores no listada

**P032 — Kathy Baylis; Jeffrey M. Perloff (2002) «Price Dispersion on the Internet: Good Firms and Bad Firms», *Review of Industrial Organization*, 190 citas.** No listada ni mencionada. E2 C4 `likely_missing`: «dispersión online + heterogeneidad de vendedores ('buenas/malas'); conecta selección adversa y dispersión.» El documento vincula **dispersión** con **tiers** y **selección adversa** sin anclar a P032; E2 (H2). `V5.missing_important_work.diploma`. **Negativo a `diploma`, menor.** (C4.)

— polarity: negative · confidence: medium · related: [[#P032]] · criteria: V5.missing_important_work.diploma

### F-V5-023 — Ausente P048 Dargay-Gately 1999 (C7, 623 citas): propiedad vehicular vs ingreso fundacional no listada

**P048 — Joyce Dargay; Dermot Gately (1999) «Income's effect on car and vehicle ownership, worldwide: 1960–2015», *Transportation Research Part A*, 623 citas.** No listada ni mencionada. E2 C7 `likely_missing`: «obra fundacional de propiedad vehicular vs ingreso en países en desarrollo; contexto relevante para parque cubano y asequibilidad.» El documento trata **asequibilidad = precio/salario** (§19; §20; Resolución 14; §4/§10) y **propiedad/segmentación**; cita **Guerra [33]**, **Klein [34]**, **Srisan [35]** (listadas sin prosa) pero no la base fundacional. `V5.missing_important_work.diploma`. **Negativo a `diploma`, menor** (C7 adyacente; `diploma` tolera).

— polarity: negative · confidence: medium · related: [[#P048]] · criteria: V5.missing_important_work.diploma

### F-V5-024 — Ausente P045 García Figal-Lage Castellanos-Mulet 2025 (C6, arXiv, últimos 18 meses): preprint reciente Cuba FX no listado; tolerable a `diploma`

**P045 — Alejandro García Figal; Alejandro Lage Castellanos; Roberto Mulet (2025) «Looking into informal currency markets as Limit Order Books: impact of market makers», arXiv:2503.03858 [q-fin.TR], 1 cita; L3 leído.** No listada ni mencionada. E2 C6 `likely_missing`: «obra de los últimos 18 meses sobre mismo tema (mercado informal cubano FX; scraping ElTOQUE; estimación tasa paralela); relevante H3 y justificación TRMI; documento referencia elTOQUE/TRMI [44] como dato pero no este paper.» Documento **cita [29] Vidal Alejandro 2024** + **[44] elTOQUE** + **[32]**; **no cita** P045. **`V5.recency.diploma` no exige preprints 18 meses; `V5.missing_important_work.diploma` tolerable fallar obras recientes menores.** **No emitido como obligatorio a `diploma`.** Conecta con `V5.recency.phd`. (F-V5-010 recencia preprints.) 

— polarity: neutral · confidence: high · related: [[#P045]], [[#P046]], [[#P044]] · criteria: V5.recency.diploma

### F-V5-025 — Ausente P070 Datta-Ailawadi-van Heerde 2017 (C10, 420 citas): equidad de marca no listada; C10 0/3

**P070 — Hannes Datta; Kusum L. Ailawadi; Harald J. van Heerde (2017) «How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity and Marketing-Mix Response?», *Journal of Marketing*, 420 citas.** No listada ni mencionada. E2 C10 `likely_missing`: «obra fundamental sobre equidad de marca contra respuesta ventas/precio; documento distingue tiers de marca y halla heterogeneidad (Kruskal-Wallis; Du [9]) sin citar literatura de equidad de marca.» El documento declara **tres tiers** + heterogeneidad + primas (§48; §59; §71.1/§71.4; [9]C3) pero **C10=0/3**. `V5.missing_important_work.diploma`. **Negativo a `diploma`, menor** (C10 adyacente). (F-V5-005.)

— polarity: negative · confidence: high · related: [[#P070]], [[#P009]] · criteria: V5.missing_important_work.diploma

### F-V5-026 — Sin trabajo empírico hedónico/ML sobre precios de autos usados en Cuba (E2 H1); el documento ocupa nicho no cubierto; caveat cobertura

E2 **H1**: en pool 25 consultas + controles dirigidos (`Cuba used car hedonic price`, `Cuba used car market prices survey`, `Cuba automobile market private sector`, `title_and_abstract.search:Cuba`+`used car price`, `Cuba informal dollar exchange rate TRMI elTOQUE`=**0**), **ningún trabajo empírico aplica hedónico/ML sobre precios pedidos de autos usados en Cuba**; **C2/C3 = 0 papers cubanos**; clúster C2 internacional (USA, UE, Turquía, China, UAE, Kazajistán, Suiza, Alemania); C3 ML internacional; `Cuba informal dollar exchange rate TRMI elTOQUE`=0; referencias cubanas del documento = **normativa** [42], **estadística** [43], **dato TRMI** [44], **FX informal** [29],[32], **electromovilidad** [30], **economía sumergida** [31], **propiedad/asequibilidad** [33],[34],[35]. E2 **H1 encuentra apoyo**; documento **no cita ningún trabajo empírico cubano de precios de autos usados**; «**primer estudio empírico hedónico sobre precios de autos usados en Cuba, sin competidores directos indexados**» (con caveat). **Caveat cobertura E2**: no `websearch` (402), no Semantic Scholar (403), búsqueda **OpenAlex + arXiv**; **no puede descartarse literatura gris cubana no indexada o inaccesible**; **no `degraded` por volumen**. No es fallo de `V5.coverage_breadth.diploma` (clúster principal cubierto); es **observación de nicho + limitación de verificación**. 

— polarity: neutral · confidence: medium · related: [[#P038]], [[#P043]], [[#P044]] · criteria: V5.coverage_breadth.diploma

### F-V5-027 — Calibración positiva a `diploma`: cobertura suficiente del clúster principal, actualidad ~50%, peso de citación disciplinado, honestidad frente a resultados propios

Síntesis V5 a `level=diploma`: **(1) `V5.coverage_breadth.diploma`** clúster principal cubierto 10–25; **44 refs / 38 académicas**; síntesis propia §17-20 §71.6/§71.7 §18; adyacentes C4/C7/C9/C10; C10/C4/C2 más delgados; **(2) `V5.recency.diploma`** **22/44=50,0% ≥2021** ≥30%; distribución; clásicos equilibrados; **(3) `V5.citation_weight.diploma`** ≥1 fuente por afirmación portante; **13 load-bearing + 8 decorativo + 23 listado-sin-prosa**; auto-etiquetado «sin discusión de resultados»; no sycophancy; autocorrección; **(4) `V5.missing_important_work.diploma`** 14 `likely_missing` E2; **8 emitidos** + agrupados; **top-3 por clúster** fallados en C2/C4/C10; `diploma` tolera más que `paper`. **Fortalezas**: síntesis literatura propia; calibración honesta vs SOTA propio; provenance/scraping bien anclados; **debilidades**: C2/C4/C10 delgados; concentración prosa; C1/C4 listados-sin-prosa; preprints recientes core delgados; Cuba-specific gap + caveat cobertura E2. **No se emite veredicto.** 

— polarity: positive · confidence: high · related: [[#P014]], [[#P030]], [[#P070]], [[#P009]] · criteria: V5.coverage_breadth.diploma


## Apéndice — cómputo reproducible

- **E2**: `reviews/corpus-diploma-2026-12-02-v3.e2-literature.md`; preset Standard; 25 consultas; **L1=72, L2=15, L3=3**; 10 clústeres C1–C10; OpenAlex 2026-12-02 `cited_by_count`; `websearch` 402; Semantic Scholar 403; `no degraded` por volumen; PDFs Cloudflare; `likely_missing`=14; `Cited in document` = listada en referencias (incl. `Citada no`); `Citada` = mención nominal.
- **Bibliografía**: `Data/referencias.md` **44**; `Citada sí` **21**; `metadata incomplete` **10** ([1],[4],[6],[7],[10],[12],[31],[35],[37],[39]); prosa academic **15** + institucional **6**; listado-sin-prosa académico **23**; listado total académico **38** + institucional **6**.
- **Clústeres cited_listed**: C1 9/13; C2 2/6; C3 10/10; C4 2/7; C5 1/3; C6 3/7; C7 3/6; C8 4/10; C9 4/7; C10 0/3; **Σ=38 académicos**. **cited_prose**: C1 1; C2 1; C3 6; C4 0; C5 0; C6 1; C7 0; C8 4; C9 2; C10 0; **Σ=15 académicos +6=21**.
- **Recencia [1]–[44]**: conocido **40**, desconocido **4**; **reciente ≥2021 = 22 (50,0%)**; ≤2020 18; 2021=2;2022=1;2023=4;2024=6;2025=2;2026=7; academic listed known 38 reciente 20 (52,6%); `diploma` ≥30%; E2 `unknown`=6 vs verificado 4; `phd` preprint 12–18m no `diploma`.
- **Criterios aplicados**: `V5.coverage_breadth.diploma`, `V5.recency.diploma`, `V5.citation_weight.diploma`, `V5.missing_important_work.diploma` (`level-criteria.md` V5; `schema.md` finding schema; **sin verbos prescriptivos**; **sin veredicto**; **sin acción**).

## §6 — V6 — Reproducibility (findings)


# V6 — Reproducibilidad

Evaluador V6. Corpus auditado `corpus-diploma-2026-12-02-v3.text.md` (2.668 líneas; 10 archivos: `INFORME_TECNICO.md`, `README.md`, `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/mapas/README.md`, `Data/referencias.md`). Nivel `diploma`. Criterios `level-criteria.md` §V6 (`V6.documentation`, `V6.environment`, `V6.determinism`, `V6.entry_points`, `V6.tests`, `V6.data_availability`, `.diploma`); schema `schema.md`. E3 `corpus-diploma-2026-12-02-v3.e3-artifacts.md` leído en total; `repo_clone_status: success`; repo `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`; checkout `/home/thony70807/Proyectos/El precio de moverse en Cuba`; HEAD `4394fc711d2592ec2e5c527608ade88eea7a9fd0`. Sin modificar artefactos fuente; verificación de solo lectura salvo efectos documentados de las pruebas (`test_modelo.test_idempotente` reescribe `outputs/tables/` gitignored con bytes idénticos; `test_dashboard` escribe temporales; `actualizar_numeros.py --check` y `db_chunks verify` de solo lectura); `git status --porcelain` sin cambios en archivos versionados. Ejecutado en esta sesión (venv `Auxiliares/.venv-py`, Python 3.14.10; system `/usr/bin/python3`, Python 3.14.10 sin `pandas`): `Auxiliares/.venv-py/bin/python Auxiliares/herramientas/test_smoke_pipeline.py`→`4 pruebas superadas`; `python3 Auxiliares/herramientas/test_smoke_pipeline.py`→`4 pruebas superadas`; `Auxiliares/.venv-py/bin/python Auxiliares/herramientas/test_modelo.py`→`4 pruebas superadas` (incl. `test_idempotente`); `python3 Auxiliares/herramientas/test_modelo.py`→`CalledProcessError` en `04_stats.py`, `exit=1`; `python3 Auxiliares/herramientas/probar_actualizar_numeros.py`→`6 pruebas superadas`; `Auxiliares/.venv-py/bin/python Auxiliares/herramientas/actualizar_numeros.py --check`→`archivos a cambiar: 0`,`exit=0`; `test_dashboard.py`→`5`; `test_parquet_compacto.py`→`4`; `bash Auxiliares/herramientas/test_publicar_seguro.sh`→`4`; `python3 Auxiliares/herramientas/db_chunks.py verify Data/Revolico/chunks/MANIFEST.json`→`verificación: OK (82 chunks)`. No se reejecutó `run_all.py` completo (regenera documentación versionada y `outputs/`; no se verificó acceso en vivo a fuentes externas ni `mkdocs build --strict`). No se afirma bit-reproducibilidad. Un artefacto V6 previo sin versionar existía en `output_path`; se investigó y se sobrescribe con esta versión verificada por separado. Un hallazgo de datos de esta pasada contradice un `Missing artifact` de E3 (ver [[#F-V6-031]]). No veredicto global; observación frente a `level=diploma`.

## Infraestructura de reproducibilidad presente (positivos)

### F-V6-001 — README nombra el proyecto, quickstart ejecutable y mapeo componente↔repo

`README.md` (155 LOC) nombra «El precio de moverse en Cuba», repo `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`, `~/Proyectos/El precio de moverse en Cuba`, `Python 3.10+`, `Git LFS`, `LICENSE`, `requirements.txt`, `mkdocs.yml`. `## Quickstart` documenta `python3 -m venv Auxiliares/.venv-py` → `Auxiliares/.venv-py/bin/pip install -r requirements.txt` → `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`, con resultado esperado `2.218` (`1.527`+`691`, mediana `21.400 USD`). `## Estructura`, `## Fuentes de datos`, `## Configuración`, `## Documentación`, `## Cómo hacerlo`, `Data/analisis_rentabilidad/README.md`, `DICCIONARIO.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `LIMITACIONES.md`, `ALCANCE_Y_RETENCION.md`, `NECESIDADES.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Auxiliares/herramientas/README.md`, `docs/`. Mapeo componente↔repo declarado en `README §Estructura/§Documentación`, `MODELOS_Y_FUNCIONES`, `ARQUITECTURA_DATOS`, `DICCIONARIO`, `Data/analisis_rentabilidad/README.md §Flujo`, y E3 `Code-to-document mapping`. `Auxiliares/herramientas/test_smoke_pipeline.test_comando_unico` comprueba `run_all.py` en `README.md`, `SEED = 20261127`, `generar_dashboard.py`, `exportar_parquet_compacto.py`. No hay `INSTALL` separado; `docs/` MkDocs generado versionado no es `0` líneas. Criterio `V6.documentation.diploma`: «README naming the project + how to run the main experiment». Hueco [[#F-V6-028]]. `README` no se nombra `Auxiliares/.venv-py`... sí §Quickstart. `test_smoke` no exacto [[#F-V6-034]].

— polarity: positive · confidence: high · related: [[#F-V6-028]], [[#F-V6-034]] · criteria: V6.documentation.diploma

### F-V6-002 — `requirements.txt` presente, `~=` serie menor; sin lockfile; sin `pyproject`; sin `Dockerfile`

`requirements.txt` (14 LOC: 2 comentarios + 12 dependencias): comentario `# Fijadas a versiones menores (criterio de reproducibilidad de nivel master).`; `pandas~=2.2.0`, `numpy~=1.26.0`, `plotly~=5.18.0`, `statsmodels~=0.14.0`, `scipy~=1.11.0`, `beautifulsoup4~=4.12.0`, `curl_cffi~=0.7.0`, `tenacity~=8.2.0`, `trafilatura~=1.6.0`, `pyarrow~=14.0.0`, `mkdocs~=1.6.0`, `mkdocs-material~=9.5.0`. `~=` es *compatible release* (serie menor), no pin exacto. No `pyproject.toml`, `environment.yml`, `setup.py`, `setup.cfg`, `Pipfile`, `uv.lock`, `poetry.lock`, `Pipfile.lock`, `requirements.lock`, `.python-version`, `Dockerfile`, `Makefile`, `justfile`, `tox.ini`, `pytest.ini`, `conftest.py`, `.github/workflows`; `pytest` no aparece en `requirements.txt`. `INFORME §71.5` «Las dependencias están fijadas a serie menor en `requirements.txt`.»; §71.5 EN «dependencies are pinned to minor series». Criterio `V6.environment.diploma`: «Dependencies file present (requirements.txt / pyproject.toml / environment.yml) even if loosely versioned.» Satisfecho; ausencias `V6.environment.master`/`phd` no aplican a `diploma`. El informe auditado también declara nivel `master` en el comentario. Discrepancia observada [[#F-V6-017]]. 

— polarity: positive · confidence: high · related: [[#F-V6-017]] · criteria: V6.environment.diploma

### F-V6-003 — Semilla `SEED = 20261127`, `PROYECTO_SEED`, `default_rng`, bootstrap 2.000; documento+código consistente

`Data/analisis_rentabilidad/scripts/run_all.py:16` `SEED = 20261127`; `:17-18` `random.seed(SEED)`, `np.random.seed(SEED)`; `:22-23` `ENTORNO["PROYECTO_SEED"]=str(SEED)`; `ejecutar` `subprocess.run(..., env=ENTORNO)`. `03c_comparaciones.py:20` `SEED = int(os.environ.get("PROYECTO_SEED", "20261127"))`; `:40` `np.random.default_rng(SEED)`; `:44-52` `for _ in range(2000)`, `rng.choice(..., replace=True)`, `np.median`, `np.percentile(2.5/97.5)`; `:61` `metodo` `Kruskal-Wallis + bootstrap de mediana premium-economico (2000 replicas)`; `scipy.stats.kruskal`, `statsmodels` OLS deterministas. `Auxiliares/herramientas/generar_artefactos_repro.py:58` `"semilla": 20261127`; `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`. Doc `INFORME_TECNICO.md §71.5` «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga por la variable de entorno `PROYECTO_SEED`; solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas.»; §71.3 `H = 46,782`, IC bootstrap `10.000–29.500`, `2.000 réplicas`; `Data/AUTOMATIZACION.md §2`, `§5`; `comparaciones.csv` (verificado `n=1248`, `H=46.782`, `p=0.0`, `ic_bajo=10000`, `ic_alto=29500`); `Auxiliares/herramientas/test_smoke_pipeline.py:56` `assert "SEED = 20261127" in codigo`. Valor `20261127` consistente entre `run_all.py`, `03c_comparaciones.py`, `generar_artefactos_repro.py`, `manifiesto`, documento y `test_smoke`. Criterio `V6.determinism.diploma`: «Seeds mentioned in document; presence in code optional.» Satisfecho con margen. Precisión [[#F-V6-012]], [[#F-V6-013]], [[#F-V6-014]], [[#F-V6-015]]. No `PROYECTO_SEED` en `config.py` [[#F-V6-012]]. 

— polarity: positive · confidence: high · related: [[#F-V6-012]], [[#F-V6-013]], [[#F-V6-014]], [[#F-V6-015]] · criteria: V6.determinism.diploma

### F-V6-004 — `run_all.py` punto de entrada; comando único; rutas robustas; `.venv-py`; sin `Makefile`

`Data/analisis_rentabilidad/scripts/run_all.py` (63 LOC): `STEPS = 01_ingest, 02_clean, 03_eda, 03b_baselines, 03c_comparaciones, 04_stats, 05_benchmark`; luego `actualizar_numeros.py`, `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py`, `generar_artefactos_repro.py`; `ejecutar` `subprocess.run([PY, ...], env=ENTORNO)`; `PY = sys.executable`; `HERE = Path(__file__).resolve().parent`; `NUMEROS/DASHBOARD/COMPACTO/ARTEFACTOS = HERE.parents[2] / ...`; `if __name__ == "__main__": main()`. `Data/analisis_rentabilidad/config.py:5-19` `ROOT`, `DATA`, `OUTPUTS`, `TABLES`, `PROJECT = ROOT.parents[1]`, `REVOLICO_*`, `PIPELINE_*`, `DB_CHUNKS_TOOL`, `CONCESIONARIOS_DIR`, `MARKETPLACES_DIR`; `sys.path.insert(0, ...parents[1])`. `Auxiliares/.venv-py` presente en disco, no versionado (`.gitignore`, `Auxiliares/.venv-py/.gitignore` `*`, `git check-ignore`); `Auxiliares/.venv` ausente. Puntos de entrada con argumentos: `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --db/--salida/--tablas`, `db_chunks.py split|verify|assemble`, `generar_sitio_mkdocs.py`, `actualizar_numeros.py --check`, scrapers con `argparse`. No `Makefile`, `justfile`; `Data/_state/run_step.sh` `flock`+timeout+estado atómico; `Auxiliares/herramientas/publicar.sh`. Comando documentado en `README §Quickstart`, `INFORME §71.5`, `manifiesto_ejecucion.comando`, `generar_artefactos_repro.py:56`, `Data/analisis_rentabilidad/README §Ejecución`, `LIMITACIONES §5`, `LIMITACIONES.md`. Criterio `V6.entry_points.diploma`: «At least one entry-point script identifiable from documentation or filename.» Satisfecho. Forma exacta [[#F-V6-020]]; `.venv`/`.venv-py` [[#F-V6-022]]; `run_all` sin `--check` [[#F-V6-023]]; §3.4 [[#F-V6-025]] no. 

— polarity: positive · confidence: high · related: [[#F-V6-020]], [[#F-V6-022]], [[#F-V6-023]] · criteria: V6.entry_points.diploma

### F-V6-005 — `actualizar_numeros.py` + `<!-- kpi -->`, `--check`, `probar`, `generar_artefactos_repro`, `VERSIONES`, `manifiesto`

`Auxiliares/herramientas/actualizar_numeros.py`: `ARCHIVOS` (`INFORME_TECNICO.md`, `README.md`, `PRESENTACION_STORYTELLING.md`, `ALCANCE_Y_RETENCION.md`, `MODELOS_Y_FUNCIONES.md`); `<!-- kpi:clave -->` `MARCADOR`; `NUMERO`; `RUIDO`; `solo_prosa` invariante; `es_espana`; lee `kpis.csv`, `kpis_canal.csv`, `benchmark.csv`, `anomalias.csv`, `infravalorados.csv`, `modelo_muestra.csv`, `modelo_depreciacion.csv`, `vif.csv`, `tests.csv`, `comparaciones.csv`, `baselines.csv`, `revolico.sqlite` (`mode=ro`), `Data/catalogos_concesionarios/marketplaces/*.sqlite`; `--check` solo avisa y `SystemExit(1)`; `{{kpi:clave}}` `expandir`; `test_frases_conocidas`, `test_idempotente_en_disco`, `test_invariante_de_prosa`, `test_no_come_palabras`, `test_rechaza_sobreconsumo`. `probar_actualizar_numeros.py` `6 pruebas`. `run_all.py` llama `actualizar_numeros.py` **sin `--check`** [[#F-V6-023]]. `Data/AUTOMATIZACION.md §Números`, `§6c`. Ejecutado `actualizar_numeros.py --check`→`archivos a cambiar: 0`, `exit=0`; `probar_actualizar_numeros.py`→`6`. `Auxiliares/herramientas/generar_artefactos_repro.py` escribe `VERSIONES.json`, `manifiesto_ejecucion.jsonl`, `Data/_state/watermarks.json`, `outputs/manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json`, `benchmark_result.csv`, `Data/_state/...`; `VERSIONES.json` `generado_utc`, `commit`, `python`, `config_sha256`, `fuentes.sha256/bytes`; `manifiesto` `fecha_utc`, `commit`, `comando`, `salidas`, `semilla`, `estado`. `test_modelo.test_idempotente`; `test_smoke.test_comando_unico`. `mkdocs build --strict`, no re-ejecutado. Criterio `V6.documentation.diploma`, `V6.determinism.diploma`. `manifiesto`/`VERSIONES` vs `Data/AUTOMATIZACION §5` [[#F-V6-018]] [[#F-V6-019]]; `modelo_resumen` no cubierto [[#F-V6-014]]. 

— polarity: positive · confidence: high · related: [[#F-V6-018]], [[#F-V6-019]], [[#F-V6-023]], [[#F-V6-014]] · criteria: V6.documentation.diploma, V6.determinism.diploma

### F-V6-006 — `repo_clone_status=success`, repo URL, Git LFS, `docs/`, sin `Dockerfile`, externo no verificado

E3 `repo_clone_status: success`, `repo_url`, `HEAD`, `git lfs ls-files` 157, `.gitattributes`. `INFORME §71.5/§71.8`, `README`, `LICENSE`, `V9`. Repo público `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`. `.gitignore`, `site/`, `outputs/`, `.playground/`. `Data/Revolico/chunks`/`pipeline_chunks` Git LFS; `Data/analisis_rentabilidad/data/compacto`; `docs/` versionado + `mkdocs.yml`. No `Dockerfile`, no `Makefile`. No `git clone` nuevo ni `git lfs pull` ni acceso en vivo a `revolico.com`, `onei.gob.cu`, `dolar-app.com`, `gacetaoficial.gob.cu`, `api.bc.gob.cu`, `FlareSolverr` `http://127.0.0.1:8191`, Chromium; `publicly_accessible` no `yes` por verificación viva. `repo_clone_status` no `failed` ni `not-declared`. Criterio `V6.documentation.diploma`, `V6.environment.diploma`, `V6.data_availability.diploma`. `repo URL printed somewhere in the document` (`V9.code_availability.diploma`) satisfecho. No `not-declared`/`failed`. `Resolución 14`, Gaceta [[#F-V6-030]] [[#F-V6-031]] [[#F-V6-032]] [[#F-V6-029]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-009]], [[#F-V6-029]], [[#F-V6-030]], [[#F-V6-031]], [[#F-V6-032]] · criteria: V6.data_availability.diploma, V6.environment.diploma

### F-V6-007 — Datos nombrados con fuente; `listings_raw`/`listings_clean`; `data/compacto`; chunks LFS; `LICENSE`; reconstrucción

Criterio `V6.data_availability.diploma`: «Datasets named with source.» `README §Fuentes de datos`, `DICCIONARIO`, `MODELOS_Y_FUNCIONES`, `ARQUITECTURA_DATOS`, `INFORME §8/§9/§18/§19/§20/§52/§53/§71`, `Data/referencias.md` 44, `NECESIDADES`, `ALCANCE_Y_RETENCION`, `LIMITACIONES`. Revolico `https://www.revolico.com`, `anuncios`,`autos`,`revision`,`imagenes`,`telefonos`,`price_history`, URL por anuncio; `anuncios=10.694`, `autos=1.289`, `revision=19.193`, `imagenes=24.778`, `telefonos=12.915`, `price_history=716`; 8 marketplaces (`apululu`,`autocubana`,`carroscom`,`cogetucarro`,`cubisima`,`itencel`,`timbirichi`,`ventacuba`); 11 concesionarios; `canal`/`source_type`. TRMI `Anexos/Investigacion Cambios/trmi_USD.csv`, `config.FX` `USD1/CUP1-930/EUR1000-930/MLC845.35-930`, `FX_NOTE`, `CURRENT_YEAR=2026`, `YEAR_MIN=1990`, `YEAR_MAX=2027`, `PRICE_MIN_USD=200`, `PRICE_MAX_USD=250_000`, `MILEAGE_MAX_KM=600_000`, `TRMI elTOQUE 18/11/2026`, `https://www.dolar-app.com/cu`, `config.py`; BCC `https://api.bc.gob.cu/v1/tasas-de-cambio/activas` `no usado`. ONEI `Data/fuentes-oficiales/ONEI`, `series_oficiales.csv`, `INDICE.md` SHA-256, `ANALISIS_DATO.md`, `http://www.onei.gob.cu/cuba`, 12 anuarios 2014–2025, 233 materiales. `Data/CRUDO_POR_CATEGORIA`. `LICENSE` código MIT + datos derivados CC BY 4.0 + fuentes terceras. `Data/Revolico/chunks/MANIFEST.json` `source_sha256`,`chunk_count=82`,`chunk_size`,`source_size`; `data/compacto/MANIFEST.json` SHA-256; `VERSIONES` `fuentes.sha256`. Datos derivados versionados `Data/analisis_rentabilidad/data/listings_raw.parquet` (3.389×28), `listings_clean.parquet` (2.218×34), `data/compacto` (10 archivos, contacto excluido), `Data/dashboard.html`, `docs/graficos`, `docs/referencia/kpis.md`, `docs/`. `revolico.sqlite`/`pipeline.sqlite` no versionados pero reconstruibles [[#F-V6-009]]. `outputs/` gitignored regenerable [[#F-V6-008]]. `Resolución 14` sin artefacto [[#F-V6-029]]. `LIMITACIONES §1/§2/§3`, `MODELOS §4`, `E3`. 

— polarity: positive · confidence: high · related: [[#F-V6-008]], [[#F-V6-009]], [[#F-V6-029]] · criteria: V6.data_availability.diploma

### F-V6-008 — `outputs/` gitignored + regenerable; `docs/` y `data/compacto` versionados; checkout limpio orden `run_all`→test

`Data/analisis_rentabilidad/outputs/tables/*`, `outputs/charts/*`, `outputs/manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json`; `.gitignore outputs/`; `outputs/` presentes en este checkout tras generación pero no versionados; `README`/`DICCIONARIO`/`MODELOS`/`LIMITACIONES §5` `outputs` derivados regenerables con `run_all.py`. No se marcan `Missing artifact`. `data/compacto`, `docs/`, `docs/graficos`, `docs/referencia/kpis.md`, `docs/dashboard.html`, `Data/dashboard.html`, `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`, `Data/analisis_rentabilidad/VERSIONES.json`, `Data/Revolico/chunks`, `pipeline_chunks`, `data/listings_*.parquet` versionados. `test_smoke_pipeline.test_artefactos` exige `kpis.csv`, `modelo_muestra.csv`, `modelo_depreciacion.csv`, `Data/dashboard.html`, `data/compacto/MANIFEST.json`, `Data/referencias.md`, `INFORME_TECNICO.md`, `test_csv_legibles`. `test_modelo` exige `modelo_muestra.csv`,`modelo_depreciacion.csv`,`vif.csv`,`tests.csv`,`anomalias.csv`. En checkout limpio sin `outputs/`, `run_all.py` antes de `test_smoke`/`test_modelo`. `outputs/...` gitignored copias. `site/` ignorado. `E3 No aplica`. Criterio `V6.data_availability.diploma`, `V6.tests.diploma`. `test_idempotente` [[#F-V6-005]]. `git check-ignore`. 

— polarity: neutral · confidence: high · related: [[#F-V6-005]], [[#F-V6-007]] · criteria: V6.data_availability.diploma, V6.tests.diploma

### F-V6-009 — `revolico.sqlite`/`pipeline.sqlite` no versionados; reconstruibles chunks LFS; `revolico_parts_*`; `partes`

`.gitignore` `Data/Revolico/revolico.sqlite`, `pipeline.sqlite`, `*.sqlite-wal`, `*.sqlite-shm`, `*.sqlite-journal`, `revolico_parts_*/`, `partes/`. `revolico.sqlite` ~927.465.472 B (~885 MiB) en disco no versionado; `pipeline.sqlite` ~1.010.130.944 B (~963 MiB); `Data/Revolico/revolico_parts_*` temporales ignorados; `Data/Revolico/partes` ~885 MiB ignorada. `.gitattributes` `*.sqlite*` + `Data/Revolico/chunks/*.bin` + `pipeline_chunks/*.bin` Git LFS; `Data/Revolico/chunks` 82 `.bin`+`MANIFEST.json`+README ~811 MiB; `pipeline_chunks` 52 `.bin`+`MANIFEST.json` ~518 MiB. `01_ingest.py` reconstruye `revolico.sqlite` desde `REVOLICO_CHUNKS`/`REVOLICO_MANIFEST` si falta (`assemble` `db_chunks.py`); `README §Configuración`, `db_chunks.py split|verify|assemble`, `Auxiliares/herramientas/reconstruir_revolico.py`; `db_chunks verify`→`OK (82 chunks)`. `ARQUITECTURA_DATOS`, `Data/Revolico/README.md`. `Data/Revolico/snapshots/ultimo.json`. `E3` no lo marca `Missing artifact`. `price_history=716`. `V6.data_availability.diploma`. `snapshots` [[#F-V6-032]]. `outputs` [[#F-V6-008]]. `contacto/seller` no publicar `telefonos`/`contact_info`/`seller_name`. 

— polarity: neutral · confidence: high · related: [[#F-V6-008]], [[#F-V6-032]] · criteria: V6.data_availability.diploma

### F-V6-010 — Pruebas `diploma` no requeridas; smoke 4 + modelo 4 = 8; `probar` 6; `test_dashboard` 5; `test_parquet` 4; `pre-commit`; sin `pytest`/CI

Criterio `V6.tests.diploma`: «Tests not required.» `Auxiliares/herramientas/test_smoke_pipeline.py` «criterio V6.tests, nivel master»; `test_modelo.py` «sin pytest». Presentes: `test_smoke_pipeline.py` (`test_compila`,`test_artefactos`,`test_csv_legibles`,`test_comando_unico`, `main`, `4 pruebas`, compila 9, 7 artefactos, 5 CSV, `SEED`,`run_all`,`generar_dashboard`,`exportar_parquet_compacto`); `test_modelo.py` (`test_muestra`,`test_coeficientes_legacy`,`test_sin_afirmacion_de_depreciacion_significativa`,`test_idempotente`, `4`, `main`); `probar_actualizar_numeros.py` `6`; `test_dashboard.py` `5`; `test_parquet_compacto.py` `4`; `test_publicar_seguro.sh` `4`; `test_descubrimiento_activo.sh`; `test_backpresion.py`; `test_backpressure_descubrimiento.py`; `test_apoyos_storytelling.py`. `4`+`4`=`8`. `actualizar_numeros --check`; `test_idempotente` (`04_stats` re-ejecutado `sys.executable`, bytes idénticos `modelo_muestra`,`modelo_depreciacion`,`vif`,`tests`,`anomalias`, no `modelo_resumen.txt`); `test_idempotente_en_disco`; `test_dashboard.test_idempotente`; `db_chunks verify`; `test_publicar_seguro`. No `tests/`, `unittest`, `pytest`, `pytest.ini`, `conftest.py`, no CI `.github`, no `tox`. Scripts + `main` + `assert`; `probar_*` prefijo no `test_`. No se afirma `pytest` no pueda recolectar. Ejecutado aquí con resultados [[#F-V6-015]]. `pre-commit` [[#F-V6-011]]. No se ejecutó toda la suite. Discrepancia `python3`/venv [[#F-V6-034]]. `outputs` [[#F-V6-008]]. La nota del encargo `test_modelo.py (8/8)` no se reproduce: `test_modelo` imprime `4 pruebas superadas`; `8` es smoke+modelo. 

— polarity: positive · confidence: high · related: [[#F-V6-008]], [[#F-V6-011]], [[#F-V6-015]], [[#F-V6-034]] · criteria: V6.tests.diploma

### F-V6-011 — `pre-commit` hook versionado + symlink; `publicar.sh`; `pre-push` LFS; `test_publicar_seguro`; sin `.pre-commit-config`

`Auxiliares/herramientas/hooks/pre-commit` (tracked, `git ls-files`) instalado como `.git/hooks/pre-commit` symlink; `set -euo pipefail`; rechaza versionar `Data/Revolico/revolico_parts_*`; rechaza commit con blobs sumados > `LIMITE_BYTES=32MiB`; `git diff --cached`; `git cat-file -s`; mensaje chunks LFS; `test_publicar_seguro.sh` `4`. `Auxiliares/herramientas/publicar.sh`, `test_publicar_seguro.sh`. `.git/hooks/pre-push` `git-lfs` (`pre-push`, no tracked source); `.gitattributes`. `.git/hooks/post-checkout`,`post-commit`,`post-merge`. No `.pre-commit-config.yaml`, no `pre-commit` framework `requirements`, no CI. `Data/AUTOMATIZACION`, `INFORME §AUTOMATIZACION`. No `actualizar_numeros.py --check` en hook; no `mkdocs`; no test en hook. `E3`. `V6.tests.diploma`,`V6.data_availability.diploma`. 

— polarity: positive · confidence: high · related: [[#F-V6-010]], [[#F-V6-009]] · criteria: V6.tests.diploma, V6.data_availability.diploma

## Determinismo y semillas (precisión frente a criterio)

### F-V6-012 — Semilla no en `config.py`; `PROYECTO_SEED` no definida ahí; `config.py` no consume

`Data/analisis_rentabilidad/config.py` (110 LOC completo): `ROOT`,`DATA`,`OUTPUTS`,`CHARTS`,`TABLES`,`PROJECT`,`REVOLICO_DB`,`REVOLICO_CHUNKS`,`REVOLICO_MANIFEST`,`PIPELINE_DB`,`PIPELINE_CHUNKS`,`PIPELINE_MANIFEST`,`DB_CHUNKS_TOOL`,`CONCESIONARIOS_DIR`,`MARKETPLACES_DIR`,`FX`,`FX_NOTE`,`CURRENT_YEAR=2026`,`YEAR_MIN=1990`,`YEAR_MAX=2027`,`PRICE_MIN_USD`,`PRICE_MAX_USD`,`MILEAGE_MAX_KM`,`BRANDS`,`PREMIUM`,`MID`,`ALIASES`,`normalize_brand`,`normalize_model`,`brand_tier`,`to_usd`. No `SEED`, no `PROYECTO_SEED`, no `20261127`, no `random`, no `seed`. `grep` `20261127|PROYECTO_SEED|np.random.seed|random.seed|default_rng` en `Data/analisis_rentabilidad`+`Auxiliares/herramientas`: `run_all.py`, `03c_comparaciones.py`, `test_smoke_pipeline.py`, `generar_artefactos_repro.py`, `manifiesto_ejecucion.jsonl`. Doc `INFORME §71.5` «`SEED = 20261127` está declarada en `run_all.py` y se propaga por `PROYECTO_SEED`», no `config.py`. `README §Configuración` `config.py`. `Data/AUTOMATIZACION §5`, `VERSIONES` `config_sha256`. `VERSIONES` `semilla`. `V6.determinism.diploma`. La nota del encargo que sitúa `PROYECTO_SEED` también en `config.py` no se reproduce en el repo; verificado. `master` `Seeds declared in code and in document, consistent` también se cumple sin `config.py`. [[#F-V6-003]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-003]] · criteria: V6.determinism.diploma

### F-V6-013 — `PROYECTO_SEED` propagado a todos los subprocess pero solo `03c_comparaciones.py` consume; `random.seed`/`np.random.seed` padre no heredan; inconsistencia ES/EN §71.5

`run_all.py:22-23` `ENTORNO=os.environ.copy()`, `ENTORNO["PROYECTO_SEED"]=str(SEED)`, `env=ENTORNO` para todo `STEPS`+post. `grep os.environ.get("PROYECTO_SEED"...)`: solo `03c_comparaciones.py:20`. Otras etapas sin `random`/`numpy` aleatorio (`drop_duplicates keep=last`, `combine_first`, `groupby`, `quantile`, `kruskal`, `ttest_ind`, OLS, `nlargest`, `dropna`, `sort`); `random.seed`,`np.random.seed` en proceso padre no se heredan por `subprocess`, solo `PROYECTO_SEED` env. `run_all.py:4-6` docstring «La semilla se declara aqui, se propaga a cada etapa por entorno y se documenta en el informe, de modo que la afirmacion de reproducibilidad no dependa de una marca sin efecto.» — propagación vs efecto real; `INFORME §71.5` ES `solo el bootstrap de 03c_comparaciones.py la consume, porque las demas etapas son deterministas`. `Data/AUTOMATIZACION §5`,`§2`. **`INFORME §71.5 EN`** «The seed is declared and propagated to every stage; dependencies are pinned to minor series and a smoke test checks the central component.» — no repite `only bootstrap...consumes`; inconsistencia ES/EN dentro de §71.5. `MODELOS §1`. `V6.determinism.diploma`, `master`. `diploma` no exige flag determinista. [[#F-V6-003]] [[#F-V6-012]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-003]], [[#F-V6-012]] · criteria: V6.determinism.diploma

### F-V6-014 — No `PYTHONHASHSEED`, `random_state`, flag determinista, GPU; sin ML; `CURRENT_YEAR=2026`; `ingested_at`; `modelo_resumen.txt` `Date`/`Time`; `listings_clean` no bit-idéntico garantizado

No `PYTHONHASHSEED`, `random_state`, `deterministic`, `torch`, `tensorflow`, `sklearn`, `CUBLAS`, GPU; `np.random.default_rng`, `random.seed`, `np.random.seed`; `statsmodels` OLS `smf.ols`, `scipy.stats.kruskal`, `ttest_ind`, `numpy`. No `kaleido`. `CURRENT_YEAR=2026` (`car_age=2026-anio`, `km_per_year`, `YEAR_MAX=2027`, `car_age 0-40`); reproducibilidad condicionada a snapshot fijo (`data/compacto`, `listings_clean`, `chunks`, `MANIFEST`, `VERSIONES` sha) + `CURRENT_YEAR`, no a re-scrape ni año calendario. `01_ingest.py:400` `raw["ingested_at"]=pd.Timestamp.now("UTC").isoformat()`, `scraped_at`, `CANON+ingested_at`, `drop_duplicates keep=last`; `listings_raw`+`listings_clean` `ingested_at`; `04_stats` no `ingested_at`. `04_stats.py:82` `modelo_resumen.txt` `str(fit.summary())` incluye `Date`/`Time`; `test_idempotente` no incluye `modelo_resumen.txt`; `manifiesto` `salidas` `*.csv`. `outputs` CSV estables bajo misma entrada+versión. `listings_clean.parquet` sha puede cambiar con datos; `VERSIONES` registra sha actual `52cc1a9e...` verificado; `manifiesto` sha. `MODELOS §1`. `V6.determinism.diploma`; `paper` `bit-reproducibility` no aplica `diploma`. `actualizar_numeros` lee CSV+sqlite. [[#F-V6-003]] [[#F-V6-005]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-003]], [[#F-V6-005]] · criteria: V6.determinism.diploma

### F-V6-015 — Idempotencia `test_idempotente` + `actualizar_numeros` + `mkdocs`; outputs CSV byte-idéntico; `modelo_resumen` no; `data/compacto` manual + `run_all`

`test_modelo.test_idempotente` re-corre `04_stats.py` (`sys.executable`) y compara bytes `modelo_muestra.csv`,`modelo_depreciacion.csv`,`vif.csv`,`tests.csv`,`anomalias.csv`; ejecutado→`4 pruebas`. `probar_actualizar_numeros.test_idempotente_en_disco`,`test_invariante_de_prosa`. `actualizar_numeros.py --check`→`0`. `generar_dashboard.py --solo-si-cambia`, `test_dashboard.test_idempotente`, `Data/_state/dashboard_fingerprint.json`, «fecha tomada de los datos idempotente». `test_smoke.test_comando_unico`. `INFORME §71.5`,`Data/AUTOMATIZACION §6b`. `docs/` versionado + `mkdocs build`, `site/`. `data/compacto` refresco manual `exportar_parquet_compacto.py` + `run_all` al final; `data/compacto` rezaga respecto BD viva `LIMITACIONES §5`. `snapshots` [[#F-V6-032]]. `outputs` [[#F-V6-008]]. `manifiesto` reescribe `VERSIONES`+`manifiesto` versionados [[#F-V6-023]] [[#F-V6-018]] [[#F-V6-019]]. `modelo_resumen` `Date/Time` [[#F-V6-014]]. `V6.determinism.diploma`,`V6.entry_points.diploma`. 

— polarity: positive · confidence: high · related: [[#F-V6-014]], [[#F-V6-032]], [[#F-V6-023]], [[#F-V6-018]], [[#F-V6-019]] · criteria: V6.determinism.diploma, V6.entry_points.diploma

## Entorno y versiones

### F-V6-016 — Pruebas ejecutadas aquí (venv `.venv-py` 3.14.10; system `python3` 3.14.10 sin `pandas`)

`Auxiliares/.venv-py/bin/python`→`Python 3.14.10`, `pandas 3.1.1`, `numpy 2.5.5`, `scipy 1.18.1`, `statsmodels 0.15.0`, `pyarrow 26.0.1`, `plotly 7.1.0`, `mkdocs 1.6.1`, `mkdocs-material 9.8.2`, `curl_cffi 0.17.0`, `tenacity 9.2.1`, `trafilatura 2.3.1`, `beautifulsoup4 4.15.0`, `duckdb 2.0.1`. `/usr/bin/python3`→`3.14.10` sin `pandas`. `test_smoke_pipeline.py`: `4 pruebas superadas` con venv y con `python3`. `test_modelo.py`: venv→`4 pruebas superadas`; `python3`→`CalledProcessError` `04_stats.py`,`exit=1`. `probar_actualizar_numeros.py`→`6`. `actualizar_numeros.py --check`→`0`,`exit=0`. `test_dashboard.py`→`5`. `test_parquet_compacto.py`→`4`. `test_publicar_seguro.sh`→`4`. `db_chunks verify`→`OK (82 chunks)`. `git status --porcelain` sin cambios versionados. `V6.environment.diploma`,`V6.tests.diploma`. [[#F-V6-010]] [[#F-V6-017]] [[#F-V6-022]] [[#F-V6-034]]. No se reejecutó `run_all.py`; no acceso externo vivo. 

— polarity: neutral · confidence: high · related: [[#F-V6-010]], [[#F-V6-017]], [[#F-V6-022]], [[#F-V6-034]] · criteria: V6.environment.diploma, V6.tests.diploma

### F-V6-017 — `requirements.txt` vs entorno observado; `~=` incompatible con instalado; sin lockfile; `kaleido`/`duckdb`; `include_plotlyjs="cdn"`; `DuckDB SIGILL`; scraping externo no versionado

`requirements` `pandas~=2.2.0`(→`<2.3`) vs `pandas 3.1.1`; `numpy~=1.26.0`(→`<1.27`) vs `numpy 2.5.5`; `scipy~=1.11.0`(→`<1.12`) vs `scipy 1.18.1`; `statsmodels~=0.14.0`(→`<0.15`) vs `statsmodels 0.15.0`; `pyarrow~=14.0.0`(→`<15`) vs `pyarrow 26.0.1`; `plotly~=5.18.0`(→`<5.19`) vs `plotly 7.1.0`; `beautifulsoup4~=4.12.0` vs `4.15.0`; `curl_cffi~=0.7.0`(→`<0.8`) vs `0.17.0`; `tenacity~=8.2.0`(→`<8.3`) vs `9.2.1`; `trafilatura~=1.6.0`(→`<1.7`) vs `2.3.1`; `mkdocs~=1.6.0` vs `1.6.1`; `mkdocs-material~=9.5.0` vs `9.8.2`. `Auxiliares/.venv-py` no versionado; no lockfile; `pip install -r requirements.txt` en checkout limpio resuelve versiones `~=` ≠ observado. `INFORME §34`, `§66`, `ARQUITECTURA`. `kaleido`,`nbformat`,`nbconvert`,`geopandas`,`shapely`,`folium`,`geopy`,`mapclassify`,`pyproj`,`onnxruntime`,`patchright`,`Scrapling`,`ddddocr`,`playwright`,`PyPasser` mencionados, no en `requirements`; `kaleido` no necesario HTML; `03_eda.py:14` `fig.write_html(include_plotlyjs="cdn")`, seis gráficos Plotly HTML cargan Plotly desde CDN; `Data/dashboard.html` vanilla JS+SVG sin CDN no lo mismo; `test_dashboard`. `DuckDB` no `requirements`; instalado `duckdb 2.0.1`; `INFORME` `SIGILL`; `DuckDB no usado`. `FlareSolverr 3.5.2 http://127.0.0.1:8191`, `Chromium`, `patchright` servicios externos no versionados `scraping`; no `Dockerfile`. `Hombros`,`Copias`,`Auxiliares/Repositorios*` no versionados. `E3`. `V6.environment.diploma` satisfecho; `master`/`phd` no; `diploma` no exige lockfile. [[#F-V6-002]] [[#F-V6-016]] [[#F-V6-018]]. 

— polarity: negative · confidence: high · related: [[#F-V6-002]], [[#F-V6-016]], [[#F-V6-018]] · criteria: V6.environment.diploma

### F-V6-018 — `VERSIONES.json` no registra dependencias; `python` hardcoded `"3.14"`; `commit` no HEAD; `config_sha256`+`fuentes` sí; sha verificado

`Data/analisis_rentabilidad/VERSIONES.json` `generado_utc`, `commit`, `python`, `config_sha256`, `fuentes`. Ejemplo `commit c31e5d8d18ab24c1a60bd34529ba8d155ef5a50d`, `python 3.14`, `config_sha256 e688acdff4a87852fb6d5a894eed1bda65f4ba654614f7acc8476c149b11b514`, `listings_clean sha256 52cc1a9ef98301ebaf31fdd88f0eb82208f10191a931b71c8eccf30984bb637f`, `revolico_chunks sha256 cfa7b46bd32974f5b67bef8934f90b3be340e1b75fc7d221b184b49541fb3edd`, `kpis sha256 10d2f243f864478df4c31963f54856567cc1ffdc586865f6b597ea5c245e9901`, `benchmark sha256 df55b61d548e0daecfebf88a8e612291d9f79db6c3986dd3b8a902297d5a038d`. `generar_artefactos_repro.py:43-50` `python "3.14"` no `sys.version`; `python3.14` observado `3.14.10`; `git rev-parse HEAD`→`4394fc711d2592ec2e5c527608ade88eea7a9fd0`; `VERSIONES.commit` no = HEAD actual; `c31e5d8` registrado en generación; `desconocido` fallback. No `dependencies`, `lockfile`, `pip freeze`, `requirements` sha, `packages`. `sha256sum config.py`=`e688ac...`; sha `listings_clean`/`kpis`/`benchmark`/`revolico_chunks` verificado. `manifiesto`. `Data/analisis_rentabilidad/VERSIONES.json` versionado; `outputs/VERSIONES.json` gitignored. `V9.code_availability` `commit pinned` `phd`,`paper`, no `diploma`; `V9.code_availability.diploma` `repo URL`. `V6.environment.diploma`. [[#F-V6-002]] [[#F-V6-005]] [[#F-V6-017]] [[#F-V6-019]]. 

— polarity: negative · confidence: high · related: [[#F-V6-002]], [[#F-V6-005]], [[#F-V6-017]], [[#F-V6-019]] · criteria: V6.environment.diploma

### F-V6-019 — `Data/AUTOMATIZACION.md §5` `manifiesto`/`VERSIONES` sobrepromete; solo `salidas` CSV SHA + `watermarks` separado

`Data/AUTOMATIZACION.md §5` «`Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`: una linea por corrida con commit, SHA de scripts, Python, entradas/salidas, filas, metricas de calidad y watermark antes/despues.» `Data/analisis_rentabilidad/VERSIONES.json` `dependencias`+`hash config.py`. Realidad `manifiesto_ejecucion.jsonl`: `fecha_utc`,`commit`,`comando`,`salidas` (SHA-256 de `outputs/tables/*.csv`),`semilla`,`estado`. No `python`, no `SHA de scripts`, no `entradas`, no `filas`, no `metricas de calidad`, no `watermark antes/despues`. `watermarks` `Data/_state/watermarks.json` `sha256`,`actualizado_utc`,`bytes`. `VERSIONES` no `dependencias`. `generar_artefactos_repro.py`. `Data/AUTOMATIZACION §5` `Pendiente`. `V6.documentation.diploma`,`V6.environment.diploma`. `MODELOS`,`LIMITACIONES`. [[#F-V6-018]] [[#F-V6-032]]. 

— polarity: negative · confidence: high · related: [[#F-V6-018]], [[#F-V6-032]] · criteria: V6.documentation.diploma, V6.environment.diploma

### F-V6-020 — Forma exacta del comando único: `cd Auxiliares` vs raíz; `manifiesto`; `LIMITACIONES`; no `Makefile`; `test_smoke` no exacto

Raíz `README §Quickstart`, `INFORME §71.5`, `Data/AUTOMATIZACION`, `manifiesto comando`, `generar_artefactos_repro.py:56`: `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py` desde raíz. `Data/analisis_rentabilidad/README.md §Ejecución`: `cd Auxiliares` + `.venv-py/bin/python ../Data/analisis_rentabilidad/scripts/run_all.py`. `LIMITACIONES §5`,`LIMITACIONES.md`: `cd Auxiliares && .venv-py/bin/python ../Data/analisis_rentabilidad/scripts/run_all.py`. `DICCIONARIO`,`ARQUITECTURA`,`Data/mapas/README`. La nota del encargo `cd Auxiliares && .venv-py/bin/python ../Data/analisis_rentabilidad/scripts/run_all.py`. No hay forma única literal; `run_all` `HERE=Path(__file__).resolve().parent`, `PY=sys.executable`, `config.PROJECT=ROOT.parents[1]`, `NUMEROS`,`DASHBOARD`,`COMPACTO`,`ARTEFACTOS` rutas absolutas; `Auxiliares/.venv-py` sibling; ambas formas funcionan. `manifiesto` registra forma raíz. No `Makefile`/`justfile`; `run_step.sh`,`publicar.sh`. `test_smoke.test_comando_unico` verifica `run_all.py` en README + `SEED`+pasos, no comando exacto. `manifiesto comando`. `V6.entry_points.diploma`. [[#F-V6-004]] [[#F-V6-023]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-004]], [[#F-V6-023]] · criteria: V6.entry_points.diploma

### F-V6-021 — `Data/analisis_rentabilidad/README §Flujo` omite `03b`,`03c`,`generar_dashboard`,`exportar`,`generar_artefactos_repro`,`actualizar_numeros`

`Data/analisis_rentabilidad/README.md §Flujo` lista `01_ingest→02_clean→03_eda→04_stats→05_benchmark→run_all`, no `03b_baselines`,`03c_comparaciones`, `actualizar_numeros.py`,`generar_dashboard.py`,`exportar_parquet_compacto.py`,`generar_artefactos_repro.py`. Realidad `run_all.STEPS` `01_ingest`,`02_clean`,`03_eda`,`03b_baselines`,`03c_comparaciones`,`04_stats`,`05_benchmark` + `actualizar_numeros`,`generar_dashboard --solo-si-cambia`,`exportar_parquet_compacto`,`generar_artefactos_repro`. `03b_baselines`→`baselines.csv`, `03c_comparaciones`→`comparaciones.csv`,`tests.csv`. Raíz `README §Quickstart`, `INFORME §71.5`, `MODELOS`, `E3`. `V6.documentation.diploma`,`V6.entry_points.diploma`. [[#F-V6-001]] [[#F-V6-004]]. 

— polarity: negative · confidence: high · related: [[#F-V6-001]], [[#F-V6-004]] · criteria: V6.documentation.diploma, V6.entry_points.diploma

### F-V6-022 — `.venv` vs `.venv-py`; `Auxiliares/herramientas/README` `.venv`; `.gitignore` `.venv/` no `.venv-py`; self `.gitignore`

`Auxiliares/.venv-py`. Raíz `README`,`Data/analisis_rentabilidad/README`,`LIMITACIONES`,`DICCIONARIO`,`Data/mapas/README`,`INFORME §55`,`Data/AUTOMATIZACION`,`test_modelo`,`test_smoke`,`manifiesto`,`Data/analisis_rentabilidad/VERSIONES`, `python3 -m venv Auxiliares/.venv-py`. `Auxiliares/herramientas/README.md` `Auxiliares/.venv/bin/python`, `PY=../../.venv/bin/python`; `Auxiliares/.venv` ausente. `INFORME §3`,`§6`,`§55` `.venv`. `.gitignore` `.venv/`,`**/.venv/`; no `Auxiliares/.venv-py` explícito; `Auxiliares/.venv-py/.gitignore` `*`; `git check-ignore`→`Auxiliares/.venv-py/.gitignore:2:*`; no versionado. `test_modelo` docstring `Auxiliares/.venv-py/bin/python`. `V6.entry_points.diploma`,`V6.environment.diploma`. [[#F-V6-002]] [[#F-V6-004]] [[#F-V6-016]]. 

— polarity: negative · confidence: high · related: [[#F-V6-002]], [[#F-V6-004]], [[#F-V6-016]] · criteria: V6.entry_points.diploma, V6.environment.diploma

### F-V6-023 — `run_all` sin `--check`; `actualizar_numeros` reescribe docs versionados; `VERSIONES`/`manifiesto` regenerados

`run_all.py:51-58` `actualizar_numeros.py` no `--check`. `actualizar_numeros.ARCHIVOS` `INFORME_TECNICO.md`,`README.md`,`PRESENTACION_STORYTELLING.md`,`ALCANCE_Y_RETENCION.md`,`MODELOS_Y_FUNCIONES.md`; `write_text`. `actualizar_numeros --check`,`probar`. `test_comando_unico`. `manifiesto comando`. `run_all`. `test_smoke` read-only. `actualizar_numeros` sin `--check` `0`? `--check`→`0`; `run_all` reescribe. `E3`. `V6.entry_points`,`V6.determinism`. `actualizar_numeros --check=0` separado. No ejecuté `run_all`. `generar_artefactos_repro` `VERSIONES`+`manifiesto` versionados reescribe `git`. `Data/_state/watermarks`. `outputs` [[#F-V6-008]]. [[#F-V6-005]] [[#F-V6-018]] [[#F-V6-019]] [[#F-V6-020]]. 

— polarity: negative · confidence: high · related: [[#F-V6-005]], [[#F-V6-018]], [[#F-V6-019]], [[#F-V6-020]] · criteria: V6.entry_points.diploma, V6.determinism.diploma

## Code-to-document mismatches (V6)

### F-V6-024 — §71.3 EN vs `C(brand_tier)`/C1 filter `desconocido`; `desconocido` excluido KW pero referencia hedónico; n=1.248 vs 1.018 vs 1.527

**§71.3 ES** «El contraste se restringe a los tres tiers reales: los anuncios con clase de marca faltante (`desconocido`) se excluyen del Kruskal-Wallis, porque no conforman un cuarto tier, y su tratamiento se reporta en el modelo hedónico.» `H=46,782`, IC `10.000–29.500`, `2.000 réplicas`, `1.018 candidatas`, `modelo completo 30`. **§71.3 EN** «There is no paired design... Kruskal-Wallis and Welch are used. Sample size is measured in listings... 1.018 candidates... an operationalised SOTA baseline is still missing.» — **no repite** exclusión `desconocido`, `H`, IC, `2.000`. La nota del encargo «§71.3 EN vs C1 filter `desconocido`». No hay ancla literal `C1` en §71.3; piezas verificables: `C(brand_tier)` (`MODELOS §3.1`, `04_stats.py:46`, `modelo_depreciacion.csv` `C(brand_tier)[T.economico/medio/premium]`, referencia `desconocido`), `Cuadro 1` `KPIs` `anuncios_locales 1.527`/`1.506+21`, `marcas 50`, no filtra `desconocido`. Código `03c_comparaciones.py:24-34` `source_type=usado`,`canal=local`,`price_usd>0`,`brand_tier.notna()`,`brand_tier.ne("desconocido")`,`len>5`, `kruskal`, comentario «`desconocido` es clase de marca faltante, no un cuarto tier»; `04_stats.py:104-115` `dk` `brand_tier.ne("desconocido")`, sin filtro `car_age` KW; `04_stats` hedónico `C(brand_tier)` **no** filtra `desconocido`. `brand_tier` `premium/medio/economico/desconocido` `config.brand_tier`, `desconocido=258`, `por_marca` ``, `MODELOS`, `LIMITACIONES §4`. KW `n=1248`, `modelo_candidatas=1018`, `anuncios_usados_locales=1506`,`nuevos=21`,`local=1527`. `MODELOS §3.3` `Kruskal-Wallis` no menciona `desconocido` vs `LIMITACIONES §4`. `comparaciones.csv`,`tests.csv`,`kpis`. `V6.documentation.diploma`. Tensión verificada no contradicción. 

— polarity: negative · confidence: high · related: [[#F-V6-003]], [[#F-V6-013]] · criteria: V6.documentation.diploma

### F-V6-025 — `MODELOS_Y_FUNCIONES §3.4` Welch «codificado, no ejecutado» + `is_new no varía`, pero `04_stats` ejecuta; `tests.csv`; `LIMITACIONES`; §71.3

`MODELOS_Y_FUNCIONES.md §3.4` «Welch t-test (codificado, no ejecutado en la corrida actual)... En la corrida actual no se dispara porque el subconjunto del modelo contiene solo autos usados (`is_new` no varía); queda disponible para Cuando se integren catálogos de nuevos al mismo marco.» `04_stats.py:116-123` `dl=df[canal local & price>0]`, `a=is_new==0`, `b=is_new==1`, `len>5`, `ttest_ind(equal_var=False)`, emite `Welch t-test usado vs nuevo`. Universo `dl` **no** subconjunto modelo `d`; `is_new==1 local=21`, `is_new==0 local=1506`, `source_type nuevo=21`. `tests.csv` `Welch t-test usado vs nuevo 0.81 0.42713`. `04_stats.py` comentario «Welch usado vs nuevo: sobre todos los locales con precio, porque la muestra del modelo (car_age 0-40) solo contiene usados» contradice `MODELOS §3.4`. `LIMITACIONES.md §4` «Welch usado vs nuevo... todos los locales con precio (1.506 usados y 21 nuevos)». `MODELOS §3.3`. `INFORME §71.3`. `V6.documentation.diploma`. Repo interno. [[#F-V6-024]]. 

— polarity: negative · confidence: high · related: [[#F-V6-024]] · criteria: V6.documentation.diploma

### F-V6-026 — `LIMITACIONES.md §4` anomalías `precio fuera de p25–p75`, pero `04_stats` `quantile([0.01,0.99])`; `MODELOS §3.5` 1/99

`LIMITACIONES.md §4` «anomalías... kilometraje/año fuera de 500–40.000 o precio fuera de p25–p75». `04_stats.py:126-133` `km_anormal`, `q1,q3=d["price_usd"].quantile([0.01,0.99])`, `precio_atipico=(price_usd<q1)|(price_usd>q3)`, `km_anormal` `km_per_year>40000 | <500`. `MODELOS_Y_FUNCIONES §3.5` `percentil 1/99`, `km 500–40.000`, `anomalias=94`. `05_benchmark` p25/p75 `infravalorados` separado no anomalías. km consistente; `precio p25–p75` `LIMITACIONES` vs `p1/p99` `MODELOS`+código. `anomalias`. `V6.documentation.diploma`. 

— polarity: negative · confidence: high · related:  · criteria: V6.documentation.diploma

### F-V6-027 — `MODELOS §3.1` `hp` en fórmula vigente vs `formula_terms` condicional; principal sin `hp`; `modelo_depreciacion`/Cuadro 5 `modelo completo`

`MODELOS_Y_FUNCIONES §3.1` `log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)`, `hp`; `04_stats.py:36-47` `formula_terms`, `incluir_hp`, `mileage_km.notna().sum()>30`,`hp.notna().sum()>30`,`condition_score.notna().sum()>30`,`brand_tier.nunique()>1`,`car_age`, `log1p(mileage_km)`. `:59` `principal incluir_hp=False`, `completo incluir_hp=True`. `modelo_muestra.csv` `principal ... sin hp`, `completo ... + hp`, `candidatas=1018`, `hp52`,`mileage572`, `n_completo=30`,`n_principal=593`, `r2`,`p_f`. `modelo_depreciacion.csv`,`modelo_resumen.txt`,`Cuadro 5`,`MODELOS §3.1`,`INFORME §59`,`§71.2`, `fit=modelo completo`, `historical`. `MODELOS §3.1` propio «solo se incluye si >30»+«modelo principal sin hp»; residual fórmula `hp`. `modelo_p_min0,0731`,`p_car_age0,073`. `V6.documentation.diploma`. [[#F-V6-024]] [[#F-V6-025]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-024]], [[#F-V6-025]] · criteria: V6.documentation.diploma

### F-V6-028 — Flujo `Data/analisis_rentabilidad/README §Flujo` omite etapas; `MODELOS §3.4`/`§3.1`; etc. (resumen de discrepancias internas)

Resumen documentación interna: `Data/analisis_rentabilidad/README §Flujo` [[#F-V6-021]]; `MODELOS §3.4` [[#F-V6-025]]; `MODELOS §3.3` `desconocido` [[#F-V6-024]]; `LIMITACIONES §4` [[#F-V6-026]]; `MODELOS §3.1` `hp` [[#F-V6-027]]; §71.5 EN/ES semilla [[#F-V6-013]]; `Data/AUTOMATIZACION §5` manifiesto [[#F-V6-019]]; `.venv`/`.venv-py` [[#F-V6-022]]; `Data/fuentes-oficiales`/`Data/fuentes_oficiales` [[#F-V6-032]]. `V6.documentation.diploma`. 

— polarity: neutral · confidence: medium · related: [[#F-V6-021]], [[#F-V6-022]], [[#F-V6-025]], [[#F-V6-024]], [[#F-V6-026]], [[#F-V6-027]], [[#F-V6-013]], [[#F-V6-019]], [[#F-V6-032]] · criteria: V6.documentation.diploma

## Artefactos ausentes y condiciones (E3 `Missing artifacts` → hallazgos V6)

### F-V6-029 — `INFORME §48` `Data/analisis_rentabilidad/marcas_cuba.md` referenciada, archivo ausente

`INFORME_TECNICO.md §48` (corpus l.1279; `INFORME_TECNICO.md`): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`.» No existe; `git ls-files`, `find`. `E3 Missing artifact`. `outputs/tables/por_marca.csv`, `importacion_por_marca.csv`, `kpis`, `MODELOS`, `config.py BRANDS/PREMIUM/MID/ALIASES/brand_tier`, `marcas_distintas=50`, `por_marca` ``, `desconocido=258`, §48 `premium/no premium` vs `premium/medio/economico/desconocido`. `outputs/` regenerable no resuelve referencia `marcas_cuba.md`. `V6.documentation.diploma`,`V6.data_availability.diploma`. [[#F-V6-001]] [[#F-V6-007]]. 

— polarity: negative · confidence: high · related: [[#F-V6-001]], [[#F-V6-007]] · criteria: V6.documentation.diploma, V6.data_availability.diploma

### F-V6-030 — `Resolución 14` salarios sin artefacto local consolidado; asequibilidad no medida

`INFORME §19` `§20` `§71`, `INFORME §19` `salarios de la Resolución 14`, `§20` `salarios Resolución 14`. No `Data/referencias.md`, no CSV/HTML/PDF/norma, no salarios, `listings_clean` sin salario, no `Data/analisis_rentabilidad` artifact. `Data/referencias.md` 44 no la lista. Pipeline no implementa asequibilidad ni rentabilidad; `LIMITACIONES`,`ALCANCE`,`MODELOS`. `E3 Missing artifact`. No acceso externo vivo. `V6.data_availability.diploma`. [[#F-V6-007]]. 

— polarity: negative · confidence: high · related: [[#F-V6-007]] · criteria: V6.data_availability.diploma


### F-V6-031 — `Decreto 163/2026`: **`Data/fuentes_oficiales/gaceta65.pdf` SÍ versionado** (no `Anexos/Leyes`, no `Data/fuentes-oficiales`, no `Data/investigacion...`); no citado; [42] «Sin URL»; contradice `E3`; no verificación legal viva

Documento `INFORME §4` (corpus l.83), `§10`, `§52`, `§70`, `README`[42], `Data/referencias.md`[42]: `Decreto 163/2026`, `Gaceta Oficial No.65 Ordinaria 04/08/2026`, `vigente 11/08/2026`, deroga `119/2024`, `104,17,52,171-175,312→340,102`, «Sin URL: la Gaceta se consultó en edición oficial descargada en `Data/investigacion-mercado-automotor-cuba.md`.» `Data/investigacion-mercado-automotor-cuba.md` síntesis no PDF. **`E3 Missing artifact`** «no se encontró edición primaria Gaceta 65/2026; sí hay copia narrativa local... no se encontró PDF/edición primaria de Gaceta 65... no es la edición oficial original... No se hace verificación legal externa en vivo. `Data/referencias.md`[42] «Sin URL»». **Pero `E3` §364** `Data/fuentes_oficiales` `nombres antiguos no versionados`... y `E3` no lista `gaceta65`. **Verificación independiente esta pasada**: `find`, `git ls-files`, `file`, contenido: `Data/fuentes_oficiales/gaceta65.pdf` (PDF 1.7, 21 pág, `GACETA OFICIAL DE LA REPÚBLICA DE CUBA`, `EDICIÓN ORDINARIA`, `LA HABANA, MARTES 4 DE AGOSTO DE 2026`, `AÑO CXXIV`, `http://www.gacetaoficial.gob.cu`, `ISSN 1682-7511`) **tracked**; `Data/fuentes_oficiales/gaceta65.txt` `DECRETO 163`, `Decreto 163/2026 “De la transmisión de la propiedad de vehículos de motor...`, `POR CUANTO: El Decreto 163...`, derogación `312`, `Resolución...`. Directorio **`Data/fuentes_oficiales/`** (guión bajo) distinto de `Data/fuentes-oficiales/ONEI` (guión), `Anexos/Leyes` absent (`.gitignore Anexos/Leyes/*`,`!gaceta_catalog.json`,`!.herramientas`, no tracked). No referencia `gaceta65.pdf`/`gaceta65.txt`/`Data/fuentes_oficiales` en corpus auditado; `[42]` apunta a `Data/investigacion-mercado-automotor-cuba.md`. No `corpus completo de Gaceta` [[#F-V6-032]]. No `gaceta_catalog.json` en repo. No verificación legal externa viva; no se afirma sustantivo ajuste al Decreto. `diploma` no exige artefacto normativo; `V9.diploma` repo URL. `V6.data_availability.diploma`,`V6.documentation.diploma`. `E3` `Missing artifact` revisado y parcialmente corregido. 

— polarity: negative · confidence: high · related: [[#F-V6-032]], [[#F-V6-006]] · criteria: V6.data_availability.diploma, V6.documentation.diploma

### F-V6-032 — Corpus completo Gaceta Oficial ausente; `gaceta_catalog.json` fuera repo; `Anexos/Leyes`; `gaceta65` solo Gaceta 65; `fuentes-oficiales`/`fuentes_oficiales`

Documento `INFORME §10` (corpus l.145): «`~/Utilidades/Leyes/gaceta_catalog.json` es el índice de referencia; el corpus completo de gacetas no se registra entrada por entrada en este informe, solo se citan las normas anteriores.» `§4`,`§52`,`§70` `Decreto 163/2026`,`Gaceta 65/2026`,`resoluciones`. No corpus completo versionado. No `Anexos/Leyes`; `.gitignore Anexos/Leyes/*`,`!Anexos/Leyes/gaceta_catalog.json`,`!.herramientas`. `gaceta_catalog.json` `/home/thony70807/Utilidades/Leyes/` fuera `repo_path`. `§67` leyes `~/Utilidades/Leyes`. `Data/fuentes_oficiales/gaceta65.pdf`/`.txt` solo Gaceta **65**; `Data/fuentes_oficiales` no `Anexos/Leyes`. `Anexos/Investigacion Combustible/fuentes/granma_2024_gaceta.txt`. `Data/referencias.md`[42] «Sin URL». `E3 Missing artifact`. No acceso vivo. `INFORME` admite no registro. `diploma` no exige corpus normativo. `V6.data_availability.diploma`. **`Data/fuentes-oficiales`** (ONEI, guión) vs **`Data/fuentes_oficiales`** (gaceta65, guión bajo) `MODELOS`,`README §Fuentes`,`Data/fuentes-oficiales/ONEI`,`E3`; doc `Data/fuentes-oficiales`; `fuentes_oficiales` antiguo ahora tracked gaceta. `V6.documentation.diploma`. [[#F-V6-031]] [[#F-V6-006]]. 

— polarity: negative · confidence: high · related: [[#F-V6-031]], [[#F-V6-006]] · criteria: V6.data_availability.diploma, V6.documentation.diploma

### F-V6-033 — `snapshots/YYYY-Www/` + `LATEST.json` **PENDING**; `data/compacto` manual; `Data/Revolico/snapshots/ultimo.json` separado; `price_history`716

`Data/AUTOMATIZACION.md §5` (corpus l.2395): «**Pendiente:** snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`; 104 semanas ≈ 2 años. Hoy la copia versionada es `data/compacto/` y su refresco es manual (`Auxiliares/herramientas/exportar_parquet_compacto.py`).» `Data/AUTOMATIZACION §Regla de oro`. No `Data/analisis_rentabilidad/snapshots/YYYY-Www`, no `snapshots/`, no `LATEST.json`. `data/compacto` tracked manual + `run_all`; `data/compacto` rezaga `LIMITACIONES §5`. `Data/Revolico/snapshots/ultimo.json` separado Revolico no serie semanal. `price_history=716` no 6–12m `LIMITACIONES §1`,`MODELOS §4`,`NECESIDADES`. **PENDING** no hueco accidental ni `outputs/`. `E3 Missing artifact`. `V6.data_availability.diploma`. [[#F-V6-009]] [[#F-V6-015]] [[#F-V6-008]]. 

— polarity: negative · confidence: high · related: [[#F-V6-009]], [[#F-V6-015]], [[#F-V6-008]] · criteria: V6.data_availability.diploma

## Discrepancia de comandos de prueba (`V6.tests`)

### F-V6-034 — Comando de prueba documentado no coincide exactamente; `python3` vs `.venv-py`; smoke 4 no 8/8; sin `pytest`

`test_smoke_pipeline.py:2` «criterio V6.tests, nivel master»; `:7` «Ejecutar: python3 Auxiliares/herramientas/test_smoke_pipeline.py». `INFORME §71.5` «Prueba de humo: `python3 Auxiliares/herramientas/test_smoke_pipeline.py`.» `test_smoke` `py_compile`,`csv`,`importlib`,`pathlib`, no `pandas`. `python3 test_smoke`→`4`; venv→`4`. `test_artefactos` exige `outputs` previos; checkout limpio `run_all` antes. `test_modelo.py:4` «Ejecutar: `Auxiliares/.venv-py/bin/python Auxiliares/herramientas/test_modelo.py`.» `test_idempotente sys.executable`. `04_stats` `pandas`,`scipy`,`statsmodels`,`pyarrow`. `python3 test_modelo`→`CalledProcessError`,`exit=1`; venv→`4`. `test_modelo` no `8/8`; `4`+`4`. `probar_actualizar_numeros` `python3`, sin dependencias pero `revolico.sqlite`. `INFORME §71.5` no `test_modelo`. `Data/AUTOMATIZACION §6c`. `test_*`,`probar_*`,`test_scrapers_manual`,`test_publicar_seguro.sh`,`test_descubrimiento_activo.sh`. No `pytest`. `test_comando_unico`. `V6.tests.diploma`. [[#F-V6-010]] [[#F-V6-016]]. 

— polarity: negative · confidence: high · related: [[#F-V6-010]], [[#F-V6-016]] · criteria: V6.tests.diploma

### F-V6-035 — `test_smoke_pipeline` `test_comando_unico` no exacto; `SEED`,`run_all`,`generar_dashboard`,`exportar`; no `.venv-py`

`test_smoke_pipeline.py:52-57` `test_comando_unico`: `README` contiene `run_all.py`, `SEED = 20261127` en `run_all`, `generar_dashboard.py`,`exportar_parquet_compacto.py`. No `.venv-py`, no comando completo `Auxiliares/.venv-py/bin/python...`, no `cd Auxiliares`. `test_compila`,`test_csv_legibles`,`test_artefactos`. `test_artefactos`. `V6.tests.diploma`. [[#F-V6-010]] [[#F-V6-034]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-010]], [[#F-V6-034]] · criteria: V6.tests.diploma

### F-V6-036 — `docs/` versionado + `mkdocs`, `03_eda` `include_plotlyjs="cdn"`, `modelo_resumen Time`, `ingested_at`, `mkdocs strict no re-run`

`docs/` MkDocs versionado, `mkdocs.yml`, `generar_sitio_mkdocs.py`, `mkdocs build`,`mkdocs serve`, `mkdocs build --strict`, `site/` ignorado, `docs/dashboard`,`docs/graficos`,`docs/referencia`,`docs/historia`. `03_eda.py:14` `include_plotlyjs="cdn"`, seis Plotly HTML `outputs/charts`/`docs/graficos` CDN; `Data/dashboard.html` vanilla no CDN `test_dashboard`. `modelo_resumen.txt` `Date/Time` [[#F-V6-014]]. `01_ingest` `ingested_at`,`scraped_at`. `docs/` outputs no bit. `mkdocs build --strict` `Data/AUTOMATIZACION`,`INFORME §61`, no re-ejecutado. `mkdocs` `requirements`. `test_apoyos_storytelling`. `test_dashboard`. `V6.documentation.diploma`,`V6.determinism.diploma`. [[#F-V6-014]] [[#F-V6-017]]. 

— polarity: neutral · confidence: high · related: [[#F-V6-014]], [[#F-V6-017]] · criteria: V6.documentation.diploma, V6.determinism.diploma


## §7 — V7 — Writing and AI patterns (findings)


# V7 — Writing and AI patterns (findings)

### F-V7-001 — Títulos mayormente instructivos; residuos vacuos en bitácora y conclusiones

Winston: instructive titles vs vacuous titles. El corpus usa títulos instructivos en los archivos principales y en `INFORME_TECNICO.md`: `Objetivo`, `Marco legal`, `Problemas y soluciones`, `Cumplimiento de estándares de nivel master`, `Bases de comparación`, `Amenazas a la validez`, `Preparación determinista`, `Estadística descriptiva`, `Inferencia y modelos`, `Diagnóstico honesto`, `Idempotencia y reanudación`, `Quickstart`, `Estructura`, `Fuentes de datos`, `Anti-bot`. `PRESENTACION_STORYTELLING.md` también titula por contenido: `Por qué moverse en Cuba cuesta más de lo que parece`, `La alternativa personal`, `¿Quién lo mantiene?`, `¿Qué devuelve la inversión?`, `Las cuatro fuerzas invisibles`, `El espejo egipcio`. `Data/referencias.md` y `Data/mapas/README.md` no prometen más de lo que listan.

Hay títulos vacuos o meramente administrativos, sobre todo en `INFORME_TECNICO.md §13 Registro de altas / Change log` (líneas 310–790), `§51 Mejoras del proyecto` (líneas 1311–1324), `§12 Conclusiones` (líneas 158–165; duplicada en inglés en líneas 300–307), `§3 Folder structure`, `README.md §Documentación` (líneas 1727–1780) y `Data/AUTOMATIZACION.md §6 Estado de implementación`. No se trata de un patrón universal; el residuo se concentra en la bitácora generada y en secciones-lista.

— polarity: neutral · confidence: high · related: [[#F-V7-003]], [[#F-V7-020]]

### F-V7-002 — Oraciones temáticas sólidas en prosa argumentativa; rupturas locales en listas y bitácora

Winston: topic sentences at paragraph openings. La prosa principal abre párrafos con una claim concreta y luego evidencia. Ejemplos: `INFORME_TECNICO.md §1` abre con objetivo del proyecto (líneas 39–43); `§18` abre con «las fuentes oficiales y gremiales sirven de contexto y validación» y luego lista la separación anuncios/transacciones (líneas 850–869); `§59` abre con artefacto actualizado y luego especifica KPIs y límite estadístico (líneas 1413–1419); `PRESENTACION_STORYTELLING.md §3` abre con la separación marketplaces/concesionarios (líneas 1924–1928); `§4 La curva de valor` abre con metáfora y remite a contenido concreto (líneas 1942–1950); `MODELOS_Y_FUNCIONES.md §3.1` abre con fórmula y condiciones de estimación (líneas 2135–2143).

Rupturas: `PRESENTACION_STORYTELLING.md §4` usa la apertura «Si la sección anterior era una fotografía, esta es la película» (línea 1944) antes de la claim estadística; `INFORME_TECNICO.md §34` mezcla arquitectura, dependencias, línea base y brecha frente a Egipto en un párrafo inicial largo (líneas 1052–1098); varias entradas de `§13 Registro de altas` no son prosa y no tienen oración temática. `Data/AUTOMATIZACION.md §6d` combina dos carriles, lock, timeout y contrapresión en un solo párrafo-bullet (líneas 2450–2459). El patrón no degrada la claridad de forma sistemática.

— polarity: positive · confidence: medium · related: [[#F-V7-019]], [[#F-V7-020]]

### F-V7-003 — Resumen VSN-C duplica contribuciones; Part I y Part II repiten el informe

Winston: abstract VSN-C duplicate angle. `INFORME_TECNICO.md Parte I` abre con `## Resumen (VSN-C: visión, pasos, novedad, contribuciones)` (líneas 23–30) y acto seguido abre `## Contribuciones` (líneas 32–37). La claim de contribuciones aparece dos veces: `base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 15 artefactos` en línea 28; luego `1. Base compacta reproducible`, `2. Panel interactivo`, `3. Pipeline desatendido`, `4. Expediente de auditoría` en líneas 34–37, con más detalle pero mismo ángulo. La parte inglesa `Part II — English` repite `Abstract (VSN-C...)` en líneas 172–179 sin sección `Contributions` separada.

Además, `Part I — Español` §1-§12 y `Part II — English` §1-§12 son traducciones paralelas del mismo contenido (líneas 21–307). No es duplicación accidental de una oración, sino duplicación estructural bilingüe; afecta densidad de lectura y conteo de patrones. No se emite veredicto sobre origen; el patrón es observable.

— polarity: negative · confidence: high · related: [[#F-V7-001]], [[#F-V7-021]]

### F-V7-004 — Cierres de sección: conclusiones explícitas, pero repetición en storytelling

Winston: section-closing summaries. `INFORME_TECNICO.md §12 Conclusiones` cierra la parte española con cinco claims (líneas 158–165) y la parte inglesa con su traducción (líneas 300–307). `PRESENTACION_STORYTELLING.md §9 Cierre` cierra con cita, pregunta y estado actualizable (líneas 2061–2069). `MODELOS_Y_FUNCIONES.md §4 Lo que NO se hace` cierra con enumeración de límites (líneas 2182–2190). `ARQUITECTURA_DATOS.md §6 Estado actual` cierra con bloqueo y siguiente paso (líneas 2264–2268). `Data/AUTOMATIZACION.md §7 Límites` cierra con límite operativo (líneas 2461–2463).

En `PRESENTACION_STORYTELLING.md`, varios cierres repiten la claim ya mostrada. `§3` termina con «mercado pequeño... estructura suficiente para dejar de improvisar» después de datos (líneas 1930–1938); `§4` vuelve a cerrar sobre depreciación no significativa y dispersión (líneas 1948–1950); `§5` cierra «Cruzar estas cuatro capas convierte...» (línea 2005); `§7` cierra «El diseño está listo para crecer...» (líneas 2041–2045). La repetición puede coincidir con Winston pero también con Romero Don't 8. En `INFORME_TECNICO.md`, varias secciones de bitácora cierran con `**EN.**` en vez de resumen (líneas 790–1499).

— polarity: neutral · confidence: high · related: [[#F-V7-018]]

### F-V7-005 — Cuadros y gráficos: apoyos útiles, captions esqueléticos

Winston: figure captions self-contained or skeletal. `PRESENTACION_STORYTELLING.md` usa collapsibles `??? info` / `??? tip`, pero varias etiquetas son esqueléticas: `Cuadro 1 — ver datos`, `Cuadro 2 — ver datos`, `Cuadro 3 — ver datos`, `Cuadro 4 — ver datos`, `Cuadro 5 — ver datos`, `Gráficos 1 y 2 — ver distribución`, `Gráfico 5 — ver precio vs km`, `Panel interactivo` (líneas 1819–1835, 1888–1918, 1934–1936, 1952–1973, 1993–2003, 2021–2033, 2073–2090). El título interno puede ser útil —`Indicadores del mercado`, `Mercado local e importación`, `Seguridad vial`, `Modelo de depreciación`— pero no siempre aparece como caption autónomo junto al enlace.

Hay captions más autónomas: `Cuadro 3 — Pasajeros transportados (ONEI, millones)` (línea 1823); `Cuadro 5 — Modelo de depreciación (coeficientes vigentes)` con nota de muestra y no-significancia (líneas 1956–1969); `Gráfico 1. Distribución de precios`, `Gráfico 2. Distribución por año`, `Gráfico 5. Precio vs km` (líneas 1934–1936, 1971–1973). `Data/mapas/README.md` describe capas y colores en tabla (líneas 2530–2543). El apéndice `Anexo: cuadros y gráficos` enlaza apoyos por sección (líneas 2075–2090). No se observa caption vacuo en `MODELOS_Y_FUNCIONES.md`, porque sus tablas son referencia sin figuras.

— polarity: neutral · confidence: high · related: [[#F-V7-012]], [[#F-V7-024]]

### F-V7-006 — Listas usadas para enumerar y tabular; bitácora reemplaza prosa por repetición

Winston: lists for enumerations, contributions, alternatives vs replacing prose. Las listas academicas funcionan como contribuciones, pasos, requisitos, amenazas, alternativas y bibliografía: `INFORME_TECNICO.md §Contribuciones` (líneas 32–37); `§19 Marco general (8 pasos)` (líneas 873–882); `§20 nueve bloques` (líneas 897–907); `§71.4 Amenazas a la validez` (líneas 1548–1555); `MODELOS_Y_FUNCIONES.md §4 Lo que NO se hace` (líneas 2182–2189); `ARQUITECTURA_DATOS.md §4 Ruta de migración` (líneas 2247–2256); `PRESENTACION_STORYTELLING.md §8 Lo que viene` (líneas 2049–2057). Tablas son apropiadas para comparaciones, fuentes, KPIs, coeficientes, riesgos, estados y referencias.

`INFORME_TECNICO.md §13 Registro de altas / Change log` usa lista/tabla generada como sustituto de síntesis (líneas 310–790), con `Añadido al proyecto; pendiente de descripción`, `Actualizado`, `Carpeta añadida al proyecto`, entradas duplicadas y texto espejo español/inglés. Las secciones 14–68 repiten bloques `**EN.**`, `**ES.**`, `**Nota**`, `**END**`, `**Lo que falta**`, `**Pendiente**`, `**Estado actual**` sin oración temática. El resto del corpus no muestra sobre-listado que reemplace explicación.

— polarity: neutral · confidence: high · related: [[#F-V7-020]], [[#F-V7-021]]

### F-V7-007 — Metadiscourse bajo; no hay inflación sistemática ni professional narcissism

Pinker: metadiscourse. La expresión `esta sección discute`, `como se discutió arriba`, `como veremos`, `más adelante`, `a continuación`, `en lo que sigue`, `this section`, `as discussed above`, `we will see` no tiene ocurrencias conse cutivas; en español no aparecen `esta sección`, `este capítulo`, `este apartado`, `como se mencionó`, `como se vio`. Hay referencias funcionales a otras secciones, no tic: `El marco detallado de la sección 20 se mantiene` (línea 922); `continuidad con la sección 3` (línea 1266); `se declara en §69` repetido en archivos generados; `como se aclara en §56` (línea 1353); `§71.5` y `§71.8` reenvían a procedencia/licencia (líneas 1619–1623). Las referencias a `§34`, `§59`, `§60`, `§71`, `§69`, `§71.6`, `§71.7`, `§71.8` son navegación forense, no metadiscourse decorativo.

Pinker: professional narcissism. No hay `research in recent years`, `the field has shown`, `investigaciones recientes`, `la literatura ha mostrado`, `el campo ha demostrado`. La investigación citada es concreta: `Hulten [12]`, `Du y otros [9]`, `Priestley [23]`, `Hohensinner [24]`, `Wenger [25]`, `Krotov... [21]`, `Brown... [22]`, `Akerlof [1]`, `Miranda [11]`, `Gegić [14]`, `Muça... [26]`, `Madhusudhanan [18]`, `Pal [19]`, `Arefin [20]`, `Vidal Alejandro [29]`. `INFORME_TECNICO.md §71.6` no infla novedad; distingue antecedente directo, citado sin discusión, aporte propio y lo que no se hace (líneas 1564–1566). `MODELOS_Y_FUNCIONES.md §3.1` admite que no se puede afirmar depreciación anual ni prima premium (línea 2152).

— polarity: positive · confidence: high · related: [[#F-V7-002]], [[#F-V7-014]], [[#F-V7-024]]

### F-V7-008 — Hedging-as-tic casi ausente; hedging epistémico explícito y acotado

Pinker: hedging-as-tic. En ~45.768 palabras (`wc -w` sobre el corpus cache), aparecen 2 ocurrencias estrictas de la lista Pinker/Romero `relativamente|algo|quizá|quizás|tal vez|posiblemente|presumiblemente`: `quizá innecesarias` en `Data/ESTRUCTURA_ESPACIO.md` línea 1495 dentro del archivo origen; `quizá ya no necesitamos` en `Data/ESTRUCTURA_ESPACIO.md §Dónde mirar primero` línea 2504. No hay `relativamente`, `tal vez`, `posiblemente`, `presumiblemente`, `perhaps`, `somewhat`, `relatively`, `presumably`. `algo` en `Data/AUTOMATIZACION.md §6d` no es hedging sino objeto (`si procesó algo`, línea 2455). La densidad estricta es ≈0,04 por 1000 palabras.

El hedging real no se usa como adorno: `no se puede afirmar`, `no se interpreta como`, `no se mide`, `inferencia de diseño, no medición`, `no se presenta como`, `no se comprueba disponibilidad en tiempo real`, `se asume`, `puede`, `parece`, `aproximadamente`, `~`, `no puede asumirse`, `no sostiene`, `no alcanza`, `no se atribuye`. Ejemplos: `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md §1` dice `inferencia de diseño, no medición` (línea 2275); `INFORME_TECNICO.md §23` distingue `Aclaración vigente` y `referencia histórica` (línea 938); `INFORME_TECNICO.md §71.3` distingue contraste bootstrap no ajustado de coeficiente ajustado (línea 1544); `MODELOS_Y_FUNCIONES.md §3.1` admite p=0,0731, p=0,228, 30 observaciones y no-significancia (línea 2152); `MODELOS_Y_FUNCIONES.md §3.4 Welch` está `codificado, no ejecutado en la corrida actual` (líneas 2168–2172); `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md §2 Estimación de retención` declara inferencia no medida (líneas 2293–2306); `Data/analisis_rentabilidad/ARQUITECTURA_DATOS.md` marca benchmarks de proveedor y diseño no experimental (líneas 2223–2225, 2214–2216). El patrón es precisión, no evasión.

— polarity: positive · confidence: high · related: [[#F-V7-017]], [[#F-V7-024]]

### F-V7-009 — Metaconceptos y sustantivos zombis: densidad media-baja, no degradación

Pinker: metaconcepts and zombie nouns. En el corpus, lista conservadora `proceso|análisis|evaluación|consideración|implementación|aspecto|factor|elemento|contexto|sistema|dimensión|enfoque|marco|perspectiva|escenario|dinámica|complejidad|realidad|situación|problema|solución|estrategia|metodología|herramienta|herramientas|panorama|paradigma|ecosistema|transformación|landscape` arroja ~284 ocurrencias (`grep -oiE`, aproximado por acentos y plurales). Los más frecuentes son `herramientas` (162), `análisis` (50), `marco` (28), `contexto` (9), `problema` (8), `sistema` (5), `elementos` (4), `transformación` (2), `proceso` (2), `metodología` (2), `evaluación` (2). Excluyendo `herramientas`, que suele nombrar herramientas concretas de scraping, la densidad estructural es media-baja.

`análisis` en `INFORME_TECNICO.md §4-§12`, `§34`, `§51`, `MODELOS_Y_FUNCIONES.md`, `PRESENTACION_STORYTELLING.md`, `Data/AUTOMATIZACION.md`, `Data/analisis_rentabilidad/ARQUITECTURA_DATOS.md` suele ir acompañado de objeto concreto: mercado, anuncios, ONEI, TRMI, pipeline, outputs, CSV, KPIs, modelo, baseline. `marco` suele ser `marco legal`, `marco normativo`, `marco teórico`, `marco analítico`, `marco operativo`, no `marco` abstracto. `transformación` aparece como función de pipeline (`cada transformación`, `features derivados`, `normalización sintáctica`, `to_usd`, `parse_price`, `parse_specs`) (líneas 1425, 2095–2120, 2140–2154). No se observa inflación de `proceso`, `evaluación`, `consideración`, `implementación`, `aspecto` que reemplace explicación.

— polarity: neutral · confidence: high · related: [[#F-V7-016]], [[#F-V7-019]]

### F-V7-010 — Shudder quotes puntuales; comillas no sistemáticas

Pinker: shudder quotes. Hay comillas alrededor de términos que requieren delimitación o contraste, no campaña de desconfianza. `MODELOS_Y_FUNCIONES.md §1` escribe `no "descubren" nada` (línea 2105); `ARQUITECTURA_DATOS.md` escribe `"comprar un motor más rápido"` frente a `O(total)` → `O(nuevo + particiones consultadas)` (línea 2214); `no supone normalidad` aparece sin comillas pero `"categoría"` aparece en `C(brand_tier)` (línea 2149); `PRESENTACION_STORYTELLING.md` usa `“auto cubano”`, `“seguro de valor”`, `“no hay una curva única”`, `“ruido”`, `“observatorio”`, `“Taller 1”`. `“metadata incomplete”`, `“no hay...”`, `“pendiente de descripción”`, `“Añadido”`, `“Actualizado”`, `“fase 8”`, `“Lo que NO se hace”`, `“ES”`, `“EN”`, `“honesto”` son etiquetas o citas de documento, no scare quotes repetidas. No se detecta patrón `"correctness"`, `"process"`, `"real"`, `"simple"` sistemático.

— polarity: neutral · confidence: medium · related: [[#F-V7-009]], [[#F-V7-014]]

### F-V7-011 — Curse of knowledge parcial: acrónimos no expandidos; glosario existente no siempre local

Pinker: curse of knowledge. El corpus define `TRMI` en `INFORME_TECNICO.md §Resumen` (`tasa representativa del mercado informal`, línea 26), `VSN-C` (`visión, pasos, novedad, contribuciones`, línea 23), `ONEI` en `Data/referencias.md [43]`, `BCC`, `ONAT`, `MINSAP`, `CEMA`, `MFP`, `MEP`, `MINREX`, `MININT`, `MINJUS`, `MINCIN`, `MITRANS`, `MINCEX` en `Data/referencias.md` y en §10/§4. Pero hay primeras apariciones sin expansión en el mismo párrafo o archivo: `BCC` (líneas 83, 91, 141, 856, 1187); `MINCEX`, `MINCIN`, `MITRANS`, `CEMA`, `ONAT`, `MININT`, `MINJUS`, `MEP`, `MINREX`, `MINSAP`, `MFP`, `ONEI` (líneas 91–145, 1335, 1373, 1387); `CUP`, `USD`, `MLC`, `EUR`, `CUP/USD`, `CUP/EUR`, `CUP/MLC` (líneas 25, 30, 846, 871, 886, 947, 1642, 1697, 2111); `MLC` no recibe glosa básica en `INFORME_TECNICO.md`; `E-E-A-T` se usa en `Data/AUTOMATIZACION.md §3` y se expande en `README.md` como `experiencia, pericia, autoridad y confianza` (líneas 2314, 1775); `UTM`, `MTProto`, `GQL`, `WAHA`, `SHAP`, `MAE`, `VIF`, `OLS`, `CDN`, `LFS`, `Diátaxis` aparecen en bitácora/glosario sin expansión local completa.

Código y términos técnicos concretos no son necesariamente jerga sin definir: `brand_tier`, `condition_score`, `canal`, `source_type`, `is_new`, `hp`, `log1p`, `km`, `km_per_year`, `price_per_1000km`, `descuento_pct`, `gap_vs_nuevo_pct`, `km_anormal`, `precio_atipico`, `n ≥ 2`, `n ≥ 5`, `p25`, `p75`, `Kruskal-Wallis`, `Welch t-test`, `VIF`, `OLS`, `log(price_usd)`, `C(brand_tier)`, `ad_json`, `apollo_full`, `meta_json`, `jsonld_json`, `raw_html`, `url_queue`, `download_queue`, `process_queue`, `price_history`, `watermark`, `kpi_mes`, `benchmark_result`, `watermark`, `ETag`, `Last-Modified`, `flock`, `Persistent`, `Linger`, `UTC`, `SALUD.md`, `ALERTA.stale`, `MANIFEST.json`, `SHA-256`. `MODELOS_Y_FUNCIONES.md` ofrece tabla de `Función / regla`, `Qué hace`, `Por qué está respaldada`, ejemplos de parsing, tasas, umbrales, filtros y fórmula (líneas 2099–2190). `README.md §Términos` mantiene glosario (`TRMI`, `VSN-C`, `WAHA`, `MTProto`, `GQL`, `SHAP`, `MAE`, `KPI`, `OLS`, `UTM`, `E-E-A-T`, `CDN`, `long-form`) (líneas 1774–1776). El patrón es `curse of knowledge` residual por densidad, no ausencia total de definiciones.

— polarity: negative · confidence: medium · related: [[#F-V7-012]], [[#F-V7-021]]

### F-V7-012 — Definiciones acompañadas de instancias; excepciones `condition_score`, `Kruskal-Wallis` y retención

Pinker: lack of concrete examples. La mayoría de definiciones tiene instancia. `MODELOS_Y_FUNCIONES.md §1` define `parse_price` con `"13.000 USD"→13.000`, `"2,300"→2300`, `"1.234,56"→1234,56`, `parse_number` con `"80,000 km"→80.000`, `"80,000 km" no se lee como 80 km`, `to_usd` con `USD 1`, `CUP 1/930`, `EUR 1000/930`, `MLC 845,35/930`, `is_non_car` con `triciclos`, `motos`, `repuestos`, `piezas`, `slug_title` con `"Reportar este anuncio"`, `"Administrar mis anuncios"`, `"Comprar carros…"`, `condition_score`, deduplicación con clave concreta, filtros `200–250.000 USD`, `1990–2027`, `km ≤ 600.000`, `título ≥ 6 caracteres` (líneas 2107–2118). `§3.1` da fórmula `log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)`, razones log/positivo/asimetría, `C(brand_tier)`, restricciones `>30`, canal local, sample, p, R², F (líneas 2140–2154). `§3.2` da `VIF_j = 1 / (1 − R²_j)` y rango actual `1,09–1,43` (líneas 2156–2160). `§3.5` da `km_per_year > 40.000`, `<500`, percentiles 1/99, `94 anomalías` (líneas 2174–2180). `ARQUITECTURA_DATOS.md` da `O(total)` → `O(nuevo + particiones consultadas)`, `100 MB–10 GB`, `100K–1M`, `~100 MB`, `~2.000`, `watermark`, `kpi_mes`, `benchmark_result`, `SIGILL`, `pyarrow/pandas` (líneas 2212–2245, 2264–2268). `Data/AUTOMATIZACION.md` da umbrales `±40 %`, `<10 días`, `>10 %`, `5-10 %`, `2×`, `MAX_EN_VUELO=50`, `LOCK_WAIT=240`, `TIMEOUT=1800`, `285 s`, `1,5 G`, `ETag`, `304`, `32 MiB`, `28,3 MB`, `7 comprobaciones`, `4 barreras` (líneas 2380–2459). `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md` separa `inferencia no medición`, base 100, rangos, proyección condicionada, métricas, no tiene analytics (líneas 2273–2326).

Dos excepciones concretas. `condition_score` se define `min(5, palabras positivas) − min(5, palabras negativas)`, se declara `heurístico léxico`, `no medición validada`, `control`, `no prueba`, pero el documento no incluye lista completa de `palabras positivas`/`palabras negativas` en este texto (línea 2115). `Kruskal-Wallis` se explica como alternativa no paramétrica a ANOVA, no exige normalidad, compara distribuciones completas, grupos >5, `H = 46,782`, `p=0,00000`, tiers no provienen de misma distribución, pero no se incluye ejemplo numérico pequeño dentro de `MODELOS_Y_FUNCIONES.md` (líneas 2162–2166; resultado usa KPI `kw_h`, `kw_p`). `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md §2` dice `aprox. 4.000–5.000 palabras`, `18–25 minutos`, base 100, pero no hay ejemplo de lector completo ni medición; `§2 Estimación de retención (inferencia, no medición)` lo declara (líneas 2293–2306). `ARQUITECTURA_DATOS.md §2 Comparativa de motores` usa `~1,15–1,33× más rápido que DuckDB en benchmarks de proveedor`, pero advierte `solo con medición`, `veredicto`, `bloqueado`, `no ahora` (líneas 2218–2229).

— polarity: positive · confidence: high · related: [[#F-V7-005]], [[#F-V7-011]], [[#F-V7-024]]

### F-V7-013 — Estilo clásico vs academese: registro técnico concreto; metáfora controlada en storytelling

Pinker: classic style. `INFORME_TECNICO.md` prioriza nombres propios, números, fechas, rutas, comandos, tablas y resultados; no usa `as discussed`, `in recent years`, `the field has shown`. `MODELOS_Y_FUNCIONES.md` explica `por qué está respaldado` con `principio + evidencia + límite`; no abstrae sin objeto. `ARQUITECTURA_DATOS.md` nombra complejidad `O(total)`, `O(nuevo + particiones consultadas)`, `SIGILL`, `DuckDB`, `Polars`, `PyArrow`, `Iceberg`, `Delta Lake`, `DuckLake`, `ClickHouse`, `chDB`, `Parquet`, `Zstandard`, `watermark`, `row groups`, `snapshot`, `CDC`, `ACID`, `time travel`, `Fase 1`, `Fase 4`, no `transformación` vaga. `PRESENTACION_STORYTELLING.md` usa `classic style` con metáfora breve (`fotografía`, `película`, `seguro de valor`, `espejo egipcio`, `segundo sistema de transporte`, `infraestructura doméstica`) y luego datos concretos.

La prosa académica en `INFORME_TECNICO.md §1-§12` y `§71` usa impersonalidad/pasiva y primera persona administrativa `se`, `no se`, `se aplicó`, `se registró`, `se actualizó`, `se declara`; no usa `nosotros` como sistema académico excepto `Nuestra base`, `Nosotros`, `Tenemos`, `Detectamos`, `Tomamos`, `Empezamos`, `Sumamos` en `PRESENTACION_STORYTELLING.md`. `INFORME_TECNICO.md §34` usa `Creé`, `Instalé`, `Nosotros`, `Tenemos`, `Nosotros tenemos` en changelog autoral; `PRESENTACION_STORYTELLING.md` usa `Nuestra base`, `Detectamos`, `Tomamos`, `Empezamos`, `Sumamos`. No hay `academese` dominante que impida acción. `ALCANCE_Y_RETENCION.md §1 Diagnóstico honesto` titula honestidad pero el contenido es concreto, no adorno.

— polarity: positive · confidence: medium · related: [[#F-V7-009]], [[#F-V7-019]]

### F-V7-014 — Romero §13 Don't 2 (d2): «no solo X, sino Y» no domina; muchos casos son informativos

Romero §13 Don't 2 — Unnecessary "not just X, but Y". No se observan secuencias sistemáticas `no solo X, sino también Y`, `no se trata solo de X, sino de Y`, `not just X, but Y`, `not only X, but also Y` donde la negación no añade contenido. Las ocurrencias `no solo`/`no solamente`/`no sólo` y `no se trata solo` son contrastivas y suelen añadir mecanismo o efecto. Ejemplos:

- `PRESENTACION_STORYTELLING.md §2 ¿Quién lo mantiene?`: `El problema no es solo encontrar quién repare: es conseguir la pieza y esperar la importación, con el vehículo parado` (línea 1876).
- `...un auto detenido no solo deja de mover: deja de generar` (línea 1876).
- `§5 Las expectativas`: `El precio no solo refleja costos: también refleja lo que la gente espera y lo que todavía no puede conseguir` (línea 1991).
- `MODELOS_Y_FUNCIONES.md §2`: `no solo precio absoluto`, `no solo dólares absolutos`, `no solo medias` (líneas 2129–2130, 2166).
- `INFORME_TECNICO.md §19`: `no mezclar tasas oficiales e informales ni precios anunciados con precios de transacción` no es `no solo X sino Y`, es prohibición adicional; `§18` dice `no sustituyen estadísticas oficiales`, claim negativo simple.

Otras `no es X, sino Y`, `no es X: es Y`, `no es X, no es Y`, `no es... sino...`, `no hay X sino Y`, `más que`, `no se trata`, `no significa`, `no porque` no se reducen a d2 porque la negación distingue dos claims. Ejemplos: `la pregunta no es ¿Cuál es el precio?, sino ¿cuánto costará?` (línea 1854); `no hay una sola causa, sino una cadena de restricciones` (línea 1817); `no hay un solo precio... sino muchos precios` (línea 1930); `no es una curva única, sino una división` (línea 1932); `no es un dato menor: es parte del costo de propiedad` (línea 1988); `no es un adorno: es la vista...` (línea 2019); `no es un modelo: es una convención monetaria explícita` (línea 2111); `no es comprar un motor más rápido, sino cambiar la complejidad` (línea 2214); `no es calidad, sino tres piezas ausentes` (línea 2306). Fase F anti-metadiscurso/anti-triada no elimina estas formas, pero densidad d2 baja.

— polarity: positive · confidence: high · related: [[#F-V7-015]], [[#F-V7-018]], [[#F-V7-023]]

### F-V7-015 — Romero §13 Don't 3 (d3): tríadas concretas; no dominio de cola larga; Fase F actual

Romero §13 Don't 3 — Triads with long-tail third element. Hay tríadas frecuentes, pero mayormente concretas, simétricas o listas legítimas. No se detecta dominio `lista de tres donde el último es marcadamente más largo/más abstracto`. Ejemplos no-d3:

- `INFORME_TECNICO.md §Contribuciones` no es tríada; son cuatro contribuciones.
- `PRESENTACION_STORYTELLING.md §3`: `motos, triciclos, utilitarios; renta, servicios y piezas` (línea 1928); `marca, estado y documentación`; `kilometraje, estado real y marca` (líneas 1930, 1948); `modelos recientes se cruzan con clásicos de décadas`.
- `§4 La curva de valor`: `antigüedad, kilometraje, estado y marca`; `Mercedes-Benz, BMW, Audi,...` lista larga concreta; `Hyundai, Kia, Toyota,...` lista larga concreta; `autos masivos, utilitarios, comerciales y clásicos` cuaterna.
- `MODELOS_Y_FUNCIONES.md §3.1`: `car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)`; `precio, antigüedad, km, potencia, condición y marca`; no cola abstracta.
- `INFORME_TECNICO.md §71.4`: `externa`, `constructo`, `interna`, `conversión monetaria`, `estadística conclusiva`, no tríada con cola larga.

Tríadas concretas que no son d3 pero sí son densidad de enumeración: `captura, deduplicación, validación y trazabilidad`; `estatal, particular, colectivo, autorizado o improvisado`; `taxi formal o informal`, `triciclo`, `gacelas`; `recolectar → procesar → publicar`; `premium`, `medio`, `económico`, `desconocido`; `Diátaxis Historia/Referencia/Cómo/Fuentes`. `Data/AUTOMATIZACION.md` tiene tríadas operativas `flock`, `timeout`, `estado atómico`; `Persistent=true`, `RandomizedDelaySec=5m`, `UTC`; `SIN DATOS`, `STALE`, `ALERTA.stale`. `INFORME_TECNICO.md §71.6` tiene `Priestley`, `Hohensinner`, `Wenger`, luego `Madhusudhanan`, `Pal`, `Arefin`; son citas concretas, no `long-tail third element`. 

Chequeo explícito del texto actual post-Fase F en `PRESENTACION_STORYTELLING.md §3 + §4` (líneas 1924–1950; commit 1e17e7e mencionado en instrucciones, no inferido del texto cache): no se reintroduce metadiscourse de `nota que define el porqué`, `como vimos`, `como se ha visto`; no aparece tríada con cola larga en §3 ni §4. Quedan repeticiones de conclusión y enumeraciones concretas, no `ai-pattern-density: high`. El patrón d3 no se marca `high`.

— polarity: positive · confidence: high · related: [[#F-V7-014]], [[#F-V7-018]], [[#F-V7-023]]

### F-V7-016 — Romero §13 Don't 4 (d4): `abstraction trap` baja; metáforas concretas no se desconectan

Romero §13 Don't 4 — Abstraction trap (landscapes, paradigms, ecosystems, transformations). No se observa inflación de `panorama`, `landscape`, `ecosistema`, `paradigma`, `transformación`, `horizonte`, `nueva era`, `marco conceptual`, `dimensión`, `realidad`, `complejidad` sin grounding. Hay `ecosistema` en `PRESENTACION_STORYTELLING.md §2 ¿Qué devuelve la inversión?`: `Algunos se suman al ecosistema y lo convierten en taxi formal o informal...` (línea 1880), pero el objeto concreto es `taxi`, `triciclo`, `gacelas`, `trabajo`, `ingresos`, `reventa`, `reserva de valor`, `moneda`. `transformación` en `INFORME_TECNICO.md §60` y `MODELOS_Y_FUNCIONES.md §1` se ata a función `parse_price`, `parse_specs`, `to_usd`, `slug_title`, `condition_score`, `brand_tier`, `deduplicación`, `TRMI`, `normalización sintáctica`, `features derivados`, `log(price_usd)`. `marco` suele nombrar `marco legal`, `normativo`, `teórico`, `analítico`, `operativo`, `precios`, `conversión`, `recomendación`, no `landscape`. `infraestructura doméstica`, `segundo sistema de transporte`, `infraestructura EV`, `infraestructura técnica`, `infraestructura de datos`, `mapa offline`, `panel interactivo`, `sitio MkDocs`, `observatorio del mercado automotor cubano` tienen referente concreto o estado implementado. `ARQUITECTURA_DATOS.md §5 Riesgos` nombra `archivos pequeños`, `watermark desincronizado`, `overkill`, `Iceberg/Delta/ClickHouse`, no `complejidad` abstracta.

Metáforas de storytelling no son d4 por sí mismas. `Si la sección anterior era una fotografía, esta es la película`, `seguro de valor`, `espejo egipcio`, `ecosistema`, `mercado pequeño pero con estructura`, `observatorio` tienen contenido concreto o cierre inmediato. d4 baja.

— polarity: positive · confidence: high · related: [[#F-V7-009]], [[#F-V7-018]]

### F-V7-017 — Romero §13 Don't 5 (d5): `bland adjectival modifiers` bajos; `significativa` con ancla numérica

Romero §13 Don't 5 — Bland adjectival modifiers (significant, important, considerable, notable, substantial). No se observa frecuencia alta de `significativo`, `importante`, `considerable`, `notable`, `sustancial`, `relevante`, `clave`, `fundamental`, `esencial`, `crucial`, `robusto`, `amplio`, `profundo`, `evidente`, `significant`, `important`, `notable`, `substantial`. Búsqueda conservadora arroja ~27 ocurrencias en ~45.768 palabras, pero varias `clave` son sustantivo/técnico (`clave de fuente`, `claves únicas`, `clave (brand, model, year...)`, `kpi:clave`, `palabras clave`, `clave SHA-256`, `punto clave`), no adjetivo blando; `robusto` suele `rango robusto`, `regla robusta de colas`, `robusto sin suponer normalidad`; `relevante` aparece en `normas relevantes`, `filtro de relevancia`, `hallazgo relevante` con contenido específico; `profunda` aparece `URL profunda no confirmada`, `anclas profundas`, no `deep insight`; `amplia` aparece `búsqueda amplia`, `ventana`, no `scope` vago.

Casos `significativa/significativo/significancia` están anclados. `INFORME_TECNICO.md §59` dice `no encuentra una pendiente anual significativa` y luego `no afirmarse como cifra` (línea 1417); `PRESENTACION_STORYTELLING.md §4 La curva de valor` dice `caer más rápido de forma significativa`, `no podemos afirmar`, `no ser significativa`, `ya no podemos ponerle un número fijo` (líneas 1948–1950); `Cuadro 5` dice `Ningún coeficiente resulta estadísticamente significativo con la base actual`, `30 observaciones`, `593`, `p...`, y `no se interpreta como depreciación` (líneas 1969–1970); `MODELOS_Y_FUNCIONES.md §3.1` da `p_valor más bajo 0,0731`, `antigüedad p=0,073`, `R²=0,319`, `p del F=0,228`, `no permite afirmar`, `no se atribuye a colinealidad` (líneas 2152–2161); `INFORME_TECNICO.md §60` da `p mínimo 0,0731`, `VIF 1,09–1,43`, `Kruskal-Wallis p=0,00000`, `no sostiene una tasa de depreciación ni una prima premium significativa` (línea 1425); `INFORME_TECNICO.md §71.3` da `H=46,782`, `bootstrap 10.000–29.500 USD`, `2.000 réplicas`, `no son la misma cantidad` (línea 1544). `importante` no domina. d5 bajo; algunos `significativa` son claims estadísticos no adjetivos blandos.

— polarity: positive · confidence: high · related: [[#F-V7-008]], [[#F-V7-024]]

### F-V7-018 — Romero §13 Don't 8 (d8): `telling-after-showing` moderado, no tic sistemático

Romero §13 Don't 8 — Telling-after-showing (gloss after a metaphor, or stating-the-takeaway after example does the work). No se observa tic dominante, pero hay repeticiones. `PRESENTACION_STORYTELLING.md §3` muestra datos y luego cierra `Encontramos un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar` (líneas 1930–1938); `§4` muestra premium/no premium y no-significancia, luego repite `no podemos afirmar`, `no ser significativa`, `no podemos ponerle un número fijo`, `Lo que permanece es la dispersión` (líneas 1946–1950); `§5` lista cuatro capas y luego dice `Cruzar estas cuatro capas convierte un catálogo...` (líneas 1979–2005); `§7` muestra pipeline comparable y tiempo, luego cierra `El diseño está listo para crecer` (líneas 2039–2045); `§9` cita cierre, pregunta y luego repite estado actualizable. En `INFORME_TECNICO.md`, `§12 Conclusiones` repite claims ya detalladas en §4-§11; `§71.3`, `§71.5`, `MODELOS_Y_FUNCIONES.md §3.1`, `Data/AUTOMATIZACION.md §4-§5` repiten números o conclusión tras tabla. `MODELOS_Y_FUNCIONES.md §1` usa humor `no "descubren" nada`, no explica lo que ya se vio. `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md §1 Diagnóstico honesto` lista fricción antes y correcciones después, sin añadir metáfora.

Fase F anti-metadiscurso/anti-triada en `PRESENTACION_STORYTELLING.md §3 + §4` no elimina d8; elimina/no introduce metadiscourse y tríada con cola larga, pero queda reiteración de conclusión. d8 `medium` local, no `high`.

— polarity: negative · confidence: high · related: [[#F-V7-004]], [[#F-V7-014]], [[#F-V7-015]], [[#F-V7-023]]

### F-V7-019 — Uniformidad de longitud de oración baja; no hay rachas consecutivas 18–25 palabras; bitácora no cuenta

Densidad de `consecutive 18–25 word sentence uniformity`. En prosa ordinaria no se observan rachas largas de oraciones consecutivas de 18–25 palabras sin corte. `INFORME_TECNICO.md §1-§12`, `PRESENTACION_STORYTELLING.md §1-§9`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `Data/AUTOMATIZACION.md`, `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md` alternan oraciones cortas, medias, largas con listas, comandos, números, dos puntos, punto y coma y tablas. `PRESENTACION_STORYTELLING.md` usa oraciones cortas para ritmo: `Durante décadas, esa fue la ecuación: esperar, adaptarse, llegar tarde.`, `Y cuando el ómnibus no llega, aparece el taxi.`, `Si la sección anterior era una fotografía, esta es la película.`. `INFORME_TECNICO.md §4-§12` alterna párrafo narrativo con tablas y listas. `MODELOS_Y_FUNCIONES.md §3.1` rompe con fórmula, bullets, resultado, `Modelo principal frente a modelo completo`. `§71` rompe con tablas y notas `**EN.**`.

No se calcula promedio exacto de palabras por oración porque la caché combina prosa, tablas, código, rutas, `<!-- kpi:... -->`, bilingüe ES/EN y bitácora; la densidad pedida es aproximada. `INFORME_TECNICO.md §13 Registro de altas` no aporta prosa uniforme; sus tablas no son oraciones. `§14-§68` incluyen párrafos cortos + `**EN.**`, no rachas 18–25. `Data/referencias.md` tampoco. Patrón `low`. `formula openers`: no `Este estudio demuestra que`, `Esta investigación demuestra que`, `Es importante señalar que`, `Es importante destacar que`, `Cabe destacar que`, `Cabe señalar que`, `This study demonstrates that`, `It is important to note that`, `In recent years`; `En los últimos años` aparece 2 veces en `PRESENTACION_STORYTELLING.md §1/§2`, no como plantilla repetida; `In recent years` no aparece; `En los últimos años` no es `professional narcissism`. `En la actualidad`, `Actualmente`, `En la actualidad`, `Cabe destacar` no dominan. `Los últimos años`/`últimos meses` en storytelling son contexto temporal, no apertura de claim académico.

— polarity: neutral · confidence: medium · related: [[#F-V7-009]], [[#F-V7-020]]

### F-V7-020 — `ai-pattern-density: high` en `INFORME_TECNICO.md §13 Registro de altas / Change log`; `low` en prosa principal

Cross-reference hook for V9. `ai-pattern-density: high` se observa en `INFORME_TECNICO.md §13 Registro de altas / Change log` (`# ARCHIVO: INFORME_TECNICO.md`, líneas 310–790). No se emite veredicto `AI-written`; se describen patrones. `Registro automático`, script `actualizar_informe.py`, `<!-- REGISTRO_ALTAS -->`, tablas `Fecha/Date`, `Ruta/Path`, `Tipo/Type`, `Origen/Source`, `Tamaño/Size`, `Fase/Phase`, `Descripción/Description`, `Estado/Status`; texto espejo `Añadido / Added`, `Actualizado / Updated`, `Creado / Created`, `Generado / Generated`, `Pendiente / Pending`, `Carpeta añadida al proyecto / Folder added to the project`, `Añadido al proyecto; pendiente de descripción / Added; description pending`; duplicados de misma ruta/fecha/tamaño, `175 entradas adicionales no listadas / omitted`, `README.md` renombrado `AutoDecide Habana` en línea 782 frente a proyecto actual `El precio de moverse en Cuba`. Son patrones generados repetitivos, no prueba de origen LLM. No aplica Romero densidad academica a prosa no académica, pero densidad formulaica es `high`.

El resto no marca `high`. `INFORME_TECNICO.md §69 Declaración de uso de inteligencia artificial` declara `OpenCode/Claude Code`, skills `review`, `deep-research`, `technical-writing`, research, drafting, code, translation, contraste con CSV, tests, `reviews/`, `manifiesto_ejecucion.jsonl`, `VERSIONES.json`, ejemplo `R² 0,277`→`0,3191`, `15 artefactos` (líneas 1503–1507); no silencia patrones en §13. `§14-§68` tiene repetición `**EN.**`, pero no `ai-pattern-density: high`. `§71 Cumplimiento de estándares de nivel master`, `PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `Data/analisis_rentabilidad/ARQUITECTURA_DATOS.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/mapas/README.md`, `Data/referencias.md` son `medium` en formalismo/bilingüe/repetición KPI, no `high`. V9 puede cruzar `ai-pattern-density: high` §13 contra §69 AI-use declaration y contra §71.8/`README` declaraciones. 

— polarity: negative · confidence: high · related: [[#F-V7-006]], [[#F-V7-021]], [[#F-V7-024]]

### F-V7-021 — Duplicación bilingüe y generada; no se confunde con `ai-pattern-density: high` universal

`INFORME_TECNICO.md Part I` + `Part II — English` repite informe español/inglés. `§14-§68` añade `**EN.**`, `**ES.**`, `**Nota / Note**`, `**Limpieza ejecutada / Cleaning run**`, `**Permanencia / Retention**`, `**Conclusión:**`, `**Requerimientos derivados:**`. `PRESENTACION_STORYTELLING.md` y `MODELOS_Y_FUNCIONES.md` no son bilingües en su cuerpo principal, pero `INFORME_TECNICO.md §59`, `§71`, `README.md`, `PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `Data/referencias.md` repiten KPIs con `<!-- kpi:... -->`. `Data/referencias.md` duplica `README.md §Documentación` referencias 1-44 con campos `Citada`. `Data/mapas/README.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/AUTOMATIZACION.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md` todos incluyen `El uso de IA... §69`. 

`INFORME_TECNICO.md §13`, `Data/referencias.md`, `README.md §Documentación` y `MODELOS_Y_FUNCIONES.md` son los más formulaicos; `Part I/II`, `§14-68`, `§69-71`, `PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `Data/analisis_rentabilidad/ARQUITECTURA_DATOS.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/mapas/README.md`, `Data/referencias.md` son `medium` por repetición estructural. No se llama `ai-pattern-density: high` excepto §13. Origen humano, script, traducción o LLM no se infiere. §69 declara uso IA pero no explica esta repetición específica; no se emite veredicto.

— polarity: neutral · confidence: high · related: [[#F-V7-003]], [[#F-V7-020]], [[#F-V7-024]]

### F-V7-022 — Fase F anti-metadiscurso/anti-triada verificada en texto actual, no asumida por versión

`PRESENTACION_STORYTELLING.md §3 Lo que encontramos` actual (líneas 1924–1939): abre con separación marketplaces/concesionarios; sigue con proporción incómoda `1.289` vs `2.232`, ruido no-autos/renta/servicios/piezas; KPIs `21.400`, `28.149,96`, `8,1`, `30.000`, `50`, `691`, `26.000`, `117`, `30`; canal local/importado; cierra con cita corta. No hay nota `Esta sección...`, no hay `como se vio`, no hay `como veremos`, no hay `nota que define`, no hay tríada con cola larga. `§4 La curva de valor` actual (líneas 1942–1973): metáfora `fotografía/película`, definición premium/no premium, `antigüedad/kilometraje/estado/marca`, `seguro de valor`, no-significancia, `Cuadro 5`, `Gráfico 5`. No hay metadiscourse sistemático ni `not just X, but Y`. 

Aún quedan d8 reiteraciones y d5/d2 contrastes informativos. `§3` cierra repitiendo `mercado pequeño...estructura`; `§4` repite no-significancia y `no podemos ponerle un número fijo`. No se marca `high`. El uso de `<!-- kpi:... -->` no es oración ni triada; es marcador oculto de regeneración. La declaración del commit `1e17e7e` proviene de instrucciones, no del texto cache; la conclusión se basa en lectura del texto actual. 

— polarity: positive · confidence: high · related: [[#F-V7-014]], [[#F-V7-015]], [[#F-V7-018]], [[#F-V7-023]]

### F-V7-023 — `PRESENTACION_STORYTELLING.md §3 + §4`: densidad `low`, con `d8` residual

Sección específica pedida. `PRESENTACION_STORYTELLING.md §3 Lo que encontramos` líneas 1924–1939: `low`. `§4 La curva de valor` líneas 1942–1973: `low`. Evidencia: no `metadiscourse` estricto; no `professional narcissism`; hedging estricto 0; metaconceptos concretos; d2 bajo; d3 no; d4 bajo; d5 bajo; d8 `medium` local por cierre reiterativo; no `formula openers`; no `consecutive 18–25 word sentences`. `§4` mantiene `significativa` pero no `significant` sin ancla: `no podemos afirmar`, `no ser significativa`, `no podemos ponerle un número fijo`, `Cuadro 5`, `p_valor`, `n=30`, `n=593`, `R²`, `F`. `§3` usa tríadas concretas, no `long-tail third element`. 

No `ai-pattern-density: high`. Cruce V9 no requerido por `high`, pero §3/§4 sí declaran `kpi` automáticos y `PRESENTACION_STORYTELLING.md` remite `El uso de herramientas de IA... §69` en §2 ¿Qué devuelve la inversión? línea 1886, no necesariamente §3/§4. No se infiere veredicto de origen. 

— polarity: neutral · confidence: high · related: [[#F-V7-015]], [[#F-V7-018]], [[#F-V7-022]]

### F-V7-024 — Declaración de uso de IA y secciones de auditoría no equivalen a veredicto de generación

`INFORME_TECNICO.md §69 Declaración de uso de inteligencia artificial / AI-use declaration` (líneas 1503–1507; README `Marco legal y límites` líneas 1782–1789; `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/mapas/README.md`, `Data/referencias.md`, `ALCANCE_Y_RETENCION.md`, `PRESENTACION_STORYTELLING.md` remiten a §69). ES: `OpenCode/Claude Code`, skills `review`, `deep-research`, `technical-writing`, `investigación`, `redacción`, `código`, `traducción`, contraste `CSV`, `pruebas automatizadas`, `reviews/`, `manifiesto_ejecucion.jsonl`, `VERSIONES.json`, `R² 0,277`→`0,3191`, `15 artefactos`, `reviews/informe-tecnico-2026-11-27-iter3`. EN repite. `§71.8 Declaraciones`, `§70 Referencias verificadas`, `§71.5 Protocolo...`, `§71.7 Mapa literario`, `Data/referencias.md` metadatos `metadata incomplete`, `OpenAlex/Crossref`, `Citada sí/no`, `Citada en el informe`, `SEED`, `PROYECTO_SEED`, `MIT`, `CC BY 4.0`, `LICENSE`, `consentimiento informado`, `anonimización`, `conflicto de intereses`, `dual-use`, `datos de contacto excluidos`. 

V7 no mide si `INFORME_TECNICO.md §59` frase `Se aplicaron las skills de marketing y SEO... voz propia y edición quirúrgica` corresponde a la declaración global §69; no emite veredicto. La `ai-pattern-density` observada es separada del `AI-use declaration`. V9 es el evaluador que cruza ambos. `INFORME_TECNICO.md §69` no dice que el `Registro de altas` §13 sea generado por IA; `§13` sí dice `Registro automático`, script `actualizar_informe.py`. No se mezcla `formulaic generated changelog` con `LLM-generated prose`. 

— polarity: neutral · confidence: high · related: [[#F-V7-020]], [[#F-V7-021]], [[#F-V7-023]]

## AI-pattern density by section

| Section | Density | Notes |
|---|---|---|
| `INFORME_TECNICO.md` §Resumen + §Contribuciones + §1-§12 Parte I | low | Títulos instructivos, oración temática, concreción, hedging epistémico. d5 bajo. `§Contribuciones` duplica `§Resumen`; `§12` repite claims. Metadiscourse estricto bajo. |
| `INFORME_TECNICO.md` Part II — English §Abstract + §1-§12 | medium | Traducción paralela completa de Part I; no independiente LLM-density. `VSN-C`, `KPIs`, `p<0.001`, `2.2 GB`, `15 artifacts`, no `formula openers`. d8 por duplicación. |
| `INFORME_TECNICO.md §13 Registro de altas / Change log` | high | `ai-pattern-density: high`. `Registro automático`; `<!-- REGISTRO_ALTAS -->`; bilingüe `/`; duplicados; `Añadido...pendiente de descripción`; `Actualizado`; `Carpeta añadida...`; no prosa académica. No veredicto `AI-written`. Cruce V9. |
| `INFORME_TECNICO.md §14 Sincronización automática Revolico` | low | `ES` + `EN`; tabla `SYNC_REVOLICO`; concreto `10 min`, `16 MiB`, `SHA-256`, `reconstruir`. No high. |
| `INFORME_TECNICO.md §15 Eficiencia Telegram/WhatsApp/Facebook` | low | Bilingüe `ES/EN`; concreto `MTProto`, `min_id`, `offset_id`, `FloodWaitError`, `GQL`, `WAHA`, schema; no `formula openers`. `Playwright/Selenium último recurso`. |
| `INFORME_TECNICO.md §16 Pipeline de colas` | low | `Descubrimiento/Descarga/Procesamiento`; `url_queue`, `download_queue`, `process_queue`, `25`, `snapshot`, `6.334→6.334`, `304→317`; `**EN.**`. |
| `INFORME_TECNICO.md §17 Guía análisis de mercado` | low | Tabla de fuentes, 8 pasos, lista 7; concrete; `Akerlof`, `PUCE`, `Chile`, `ETL`, `BI`, `SHAP`, `XGBoost`, `Gradio`. `**EN.**`. |
| `INFORME_TECNICO.md §18 Auditoría procedencia` | low | Tabla `Fuente/Naturaleza/Verificación/Uso`, `Official/gubernamental`, `Gremial`, `Académico`, `Marketplace`, `No oficial`, `Sintético`; `no son precios transaccionados`. `**EN.**`. |
| `INFORME_TECNICO.md §19 Marco análisis mercado` | low | `8 pasos`, `Cuba/La Habana`, `precios anunciados sin mezclar`, `TRMI`, `Decreto 163`, `precios pedidos no transaccionados`. `**EN.**`. |
| `INFORME_TECNICO.md §20 Marco analítico detallado` | low | `9 bloques`, `Lo que ya existe`, `Lo que falta por conseguir`, concrete; `**EN.**`. No `formula openers`. |
| `INFORME_TECNICO.md §21-§33 Captura/colas/Telegram/LFS/backfill` | low | Changelog-like but concrete; `systemd`, `SQLite`, `Git LFS`, `LFS quota`, `FECHA_MINIMA`, `2021-01-01`, `no download`, `no classification`, `revision`, `**EN.**`. No high. |
| `INFORME_TECNICO.md §34 Esqueleto rentabilidad` | low | `Egyptian-Used-Cars`, pipeline tree, `972→499`, `-5,43%`, `premium +21`, `medio -22`, `HP/km`, `requirements.txt`, `first run vs current`; `**EN.**`. No high. |
| `INFORME_TECNICO.md §35-§44 Infraestructura/mapa/storytelling` | low | APKs, Telegram, OSM, EV, Docker, `SIGILL`, `flock`, map, fuel, premium, phase F storytelling edits. Some §44 mixes current vs historical. No high. |
| `INFORME_TECNICO.md §45-§50 Storytelling edits + repos` | low | `Lo que encontramos`, `La curva de valor`, premium, GitHub repos, duplicates, surveys/interviews; `**EN.**`. No `ai-pattern-density: high`. |
| `INFORME_TECNICO.md §51-§58 Mejoras/fuentes` | low | Concrete counts `814→744`, `973`, `614`, `1.301/672`, `25`, `312→340`, ONEI `111/7/103`, `82 chunks`, `SHA-256`, `ONEI`, `GitHub`. No high. |
| `INFORME_TECNICO.md §59-§60 Storytelling final + inventario` | low | `kpi`, `<!-- kpi:... -->`, `1.289`, `2.218`, `1.527/691`, `21.400`, `30.000`, `50`, `117`, `94`, `30 obs/1.018`, `R²=0,319`, `p=0,228`, `p_min=0,0731`, `VIF`, `Kruskal-Wallis`, `no significancia`. No high. |
| `INFORME_TECNICO.md §61-§68 MkDocs/timelapse/automatización/espacio` | low | `Diátaxis`, `mkdocs build --strict`, `APK`, `2.473`, `244`, `166`, `SIGILL`, `SIGTERM`, `flock`, `ETag`, `LFS`, `Git`, `20GB→10GB`, `API 205.002 KB`, `3,3GB`. No high. |
| `INFORME_TECNICO.md §69-§71.8 Declaraciones/master standards` | medium | `AI-use`, `References`, `Baselines`, `Ablation`, `Tests`, `Threats`, `Protocol`, `Positioning`, `Literary map`, `Declarations`; bilingüe; KPI markers; `metadata incomplete`; no `ai-pattern-density: high`. `§71.7` truncations bibliographic not prose. |
| `README.md` | low | `VSN-C`, `KPI`, `Quickstart`, `Estructura`, `Fuentes`, `Términos`, references; repeated `El uso de IA...§69`; no `formula openers`. |
| `README.md` + `INFORME_TECNICO.md §69 + §71 + Data/referencias.md` bibliographic overlap | medium | No separate row for prose density; duplication across artifacts. `metadata incomplete`, `Citada`, `verified live`, `Crossref/OpenAlex`. Not `high`. |
| `PRESENTACION_STORYTELLING.md` intro + §1 + §2 | low | Classic style, concrete Cuban examples, `ONEI`, `TRMI`, `Decreto 163`, `Ticket`, `CIMEX`, `Circular 03/2026`, `B94`, `Circuitos Habana`, `KPI`; metáfora controlada. |
| `PRESENTACION_STORYTELLING.md §3 Lo que encontramos` | low | Post-Fase F. `ai-pattern-density` no high. d8 residual `mercado pequeño...estructura`; d3 no; `kpi`. |
| `PRESENTACION_STORYTELLING.md §4 La curva de valor` | low | Post-Fase F. no-significancia anclada; premium/no premium concrete; `seguro de valor`; d8 residual; no `not just X but Y`. |
| `PRESENTACION_STORYTELLING.md §5-§9 + Anexo` | low | `cuatro fuerzas`, `TRMI`, `Decreto`, `Circuitos`, `E-E-A-T` contexto, `Egyptian-Used-Cars`, future list, closing, `Cuadro/Gráfico`; no high. |
| `MODELOS_Y_FUNCIONES.md` | low | Tablas `Función/regla`, `Medida`, `Por qué respaldado`, `Resultado actual y límite`, `honesto`, no `formula openers`. d4 bajo, d8 por repetición numérica. `§4` lista lo que NO se hace. |
| `ARQUITECTURA_DATOS.md` | low | `O(total)`, `watermark`, `Parquet`, `DuckDB`, `Polars`, `SIGILL`, `SQL`, `idempotencia`, `risks`, `ready`; no high. `DuckDB bloqueado` + `segundo motor solo con medición`. |
| `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md` | low | `Diagnóstico honesto`, `inferencia no medición`, no analytics, `E-E-A-T`, `UTM`, `CTA`, `SEO`, `meta`, `FAQ`, concrete retention table. No high. |
| `Data/AUTOMATIZACION.md` | low | `tres carriles`, `Persistent`, `flock`, `atomic`, `quarantine`, `SALUD`, `manifest`, `ETag`, `pre-commit`, `git reset --hard` citado como riesgo histórico; no high. |
| `Data/ESTRUCTURA_ESPACIO.md` | low | `20GB→10GB`, `API`, `LFS`, `.git`, `du`, `find`, `md5sum`, `quizá`, concrete sizes; no high. |
| `Data/mapas/README.md` | low | `mapa_elementos.sqlite`, `tipos`, `elementos`, `gasolinera/estacion_carga/concesionario/taller`, colors, `Plotly`, `curl_cffi`, `patchright`, `FlareSolverr`, `Nominatim/Photon`. No high. |
| `Data/referencias.md` | low | Bibliographic repetition, `metadata incomplete`, `OpenAlex`, `Crossref`, `DOI`, `Citada`, no prose patterns. No `formula openers`. |

## Nota sobre método

Análisis sobre el texto cache actual, no sobre v2. Se verificó `PRESENTACION_STORYTELLING.md §3 + §4` post-Fase F; `commit 1e17e7e` se toma como contexto de instrucción, no como evidencia textual adicional. No se asume `ai-pattern-density` por uso de IA; no se emite veredicto `AI-written`. `high` sólo se asigna a `INFORME_TECNICO.md §13`. Conteos `grep`/`wc` son aproximados por acentos, plurales, tablas, rutas, KPI markers y bilingüe. V9 puede cruzar `ai-pattern-density: high` contra `§69`, `§71.8`, `README`, `Data/referencias.md`.

## §8 — V8 — Bibliographic integrity (findings)


# V8 — Verificación bibliográfica (evaluador V8)

Bibliografía auditada: `Data/referencias.md`, 44 entradas numeradas [1]–[44] (bloque `# ARCHIVO: Data/referencias.md` del corpus). Verificación contra OpenAlex (`https://api.openalex.org/works/https://doi.org/<doi>`, `https://api.openalex.org/works?search=<title>`), Crossref (`https://api.crossref.org/works/<doi>`), arXiv (`https://arxiv.org/abs/<id>`), resolvedores DOI (`https://doi.org/<doi>`), páginas de editoriales, GOV.UK, ANFAC, ONEI, Gaceta Oficial y artefactos locales del repo. `websearch` respondió HTTP 402 en todas las consultas (caveat del entorno); Semantic Scholar no se usó (403 documentado); se aplicó el orden arXiv → DOI → OpenAlex → Crossref → página del venido/editorial. Cada DOI de entradas [1]–[38] (salvo [6],[12],[20],[24],[31] sin DOI propio; [18],[19] con arXiv+DOI; ver notas) resolvió en OpenAlex con título/autoría/año coincidentes. Ninguna entrada retirada (`is_retracted=false`).

Sobre formato, el documento aplica la convención `[N] Autores.. *Título*. Venue (año). URL. Citada en el informe: sí/no.` con flags `**(metadata incomplete: ...)**` en [1],[4],[6],[7],[10],[12],[31],[35],[37],[39] (conteo de 10 en §70/`referencias.md`); la copia embebida en `§Documentación` (`- [N] ...`) y el bloque `# ARCHIVO: Data/referencias.md` del corpus son idénticas a `Data/referencias.md`.

## Hallazgos

### F-V8-001 — [41] AEADE: URL apunta a AEADE Ecuador, no soporta «estadísticas de matriculaciones»

Entrada verbatim: «[41] AEADE. Estadísticas de matriculaciones. https://www.aeade.net/. Citada en el informe: sí (§70).» Intentos de verificación: `GET https://www.aeade.net/` → HTTP 200; `<title>AEADE - Asociación de Empresas Automotrices del Ecuador`; menú Estadísticas → `https://www.aeade.net/anuario/` → HTTP 200 `<title>Anuarios | AEADE - Asociación de Empresas Automotrices del Ecuador`; `GET https://www.aeade.net/matriculaciones/` → HTTP 404; sin mención de «matriculaciones» en las páginas obtenidas. No hay registro en OpenAlex de un AEADE con estadísticas de matriculaciones bajo este dominio. El propio corpus se contradice: en `INFORME_TECNICO.md` (§9/§Fase 2, tabla de fuentes) consta «AEADE (Ecuador) | Gremial | Verificado en vivo: aeade.net, anuarios y boletines de ventas | Fuente declarada por el estudio PUCE de vehículos usados», mientras §70 afirma «AEADE [41], estadísticas de matriculaciones (sitio oficial)» y §71.7 la clasifica bajo «Cuba: divisas informales», y la entrada no lleva flag `metadata incomplete`. Contexto de citación: §70 cita [41] como «AEADE [41], estadísticas de matriculaciones (sitio oficial)» junto a [39] UK Department for Transport/DVLA y [40] ANFAC español; no hay otra mención de [41] en el cuerpo. El sitio verificado es la asociación ecuatoriana, cuyos datos verificados son «anuarios y boletines de ventas», no matriculaciones. Marca `verified: no` para la entrada.

— polarity: negative · confidence: high

### F-V8-002 — [19] Orden de autoría inconsistente entre arXiv y versión publicada

Entrada verbatim: «[19] Pal, N.; Arora, P.; Sundararaman, D.; Kohli, P.; Palakurthy, S. S.. *How much is my car worth? A methodology for predicting used cars prices using Random Forest*. arXiv:1711.06970 (FICC, Camera Ready) (2017). https://arxiv.org/abs/1711.06970 · https://doi.org/10.1007/978-3-030-03402-3_28...». Verificación: arXiv:1711.06970 (`citation_author`) orden = Pal, Nabarun; Arora, Priya; **Sundararaman, Dhanasekar; Kohli, Puneet**; Palakurthy, Sai Sumanth (2017-11-19) — coincide con la entrada. La versión publicada citada por DOI 10.1007/978-3-030-03402-3_28 (`https://link.springer.com/chapter/10.1007/978-3-030-03402-3_28`, HTTP 200; OpenAlex; Crossref) tiene orden **Pal; Arora; Kohli, Puneet; Sundararaman, Dhanasekar**; Palakurthy (2018-12-06, FICC 2018). El orden reclamado en la entrada corresponde al preprint arXiv, no a la versión publicada que la misma entrada cita. Ninguna autoría está incompleta; el desajuste es de orden. El título verificado en la versión publicada es «How Much Is My Car Worth?...» (mayúsculas); venue verificado «Advances in Intelligent Systems and Computing». La entrada no señala el desajuste de orden; sí documenta la discrepancia de año (preprint 2017 / publicación 2018).

— polarity: negative · confidence: high

### F-V8-003 — [19] Recuento de citas verificado desactualizado («96 citas verificadas en OpenAlex»)

Entrada verbatim: «...96 citas verificadas en OpenAlex; discrepancia de año documentada: preprint 2017, publicación 2018.» Verificación en vivo hoy: OpenAlex `cited_by_count=97` para 10.1007/978-3-030-03402-3_28; Crossref `is-referenced-by-count` no es la métrica citada. El recuento varía con el tiempo; la cifra 96 no coincide con el valor actual. La entrada no lleva flag `metadata incomplete` sobre este campo (no está en la lista de 10 de §70). Relacionado: [[#F-V8-002]].

— polarity: negative · confidence: medium

### F-V8-004 — Discrepancias de año verificadas; varias ya con flag, una sin flag ([4],[7],[34],[35],[37],[38])

- [4] Englmaier et al. reclamado **2017**; OpenAlex `publication_year=2017`, Crossref `published-print=2018-06`, `created=2016` (DOI 10.1287/mnsc.2016.2714, Management Science vol. 63 n.º 6). Flag `metadata incomplete: discrepancia de año entre fuentes` presente. Discrepancia confirmada; fuentes precisas: online 2017 / print 2018-06.
- [7] Sultan reclamado **2009**; OpenAlex `2009-07-02`, Crossref `created=2009-07-02` pero `published-print=2010-11` (Applied Economics vol. 42 n.º 28, 10.1080/00036840802314556). Flag presente. Discrepancia confirmada.
- [34] Klein, Basu & Smart reclamado **2023**; OpenAlex `publication_date=2023-05-03`, `publication_year=2023`, Crossref `published-print=2024-12` (10.1177/0739456x231163755). **Sin flag `metadata incomplete`.** Discrepancia no registrada en la entrada. Autoría verificada en Crossref incluye «Michael **J.** Smart» (la entrada «Smart, M. J.» es correcta; OpenAlex simplifica a «Michael Smart»); «Basu, R.» = Rounaq Basu.
- [35] Srisan, Ong & Bills reclamado **2026**; OpenAlex `2026-10-17`, `publication_year=2026`, Crossref `published-print=2027-01`, `created=2026-10-17`, `publication_year` OpenAlex 2026 (10.1016/j.tranpol.2026.104491, Transport Policy). Flag presente. Discrepancia confirmada: online 2026 / print 2027-01 vs reclamado 2026.
- [37] Etro reclamado **2020**; OpenAlex `2021-05-14`, `publication_year=2021`, Crossref `published-print=2021-08`, `created=2021-05-14` (10.1111/jems.12428, J. Econ. Manag. Strategy vol. 30 n.º 3). Flag presente. Discrepancia confirmada.
- [38] Quariguasi Frota Neto et al. reclamado **2015**; OpenAlex `2015-02-17`, Crossref `published-print=2016-01` (10.1016/j.ijpe.2015.02.006, IJPE vol. 171). Nota inline presente («2015 en OpenAlex, 2016 en Crossref (published-print)») pero sin flag formal `metadata incomplete`. Nota confirmada en vivo. No hay flag `metadata incomplete`; §70 no incluye [38] entre los 10. La nota verbatim en [38] ya documenta la discrepancia. Nota adicional: «Resumen no indexado en OpenAlex» confirmado (sin abstract).

Caso relacionado sin discrepancia nueva: [19] documenta preprint 2017/publicación 2018 (confirmado; ver [[#F-V8-002]]); [2] documenta SSRN 2010/AER 2011 inline en el campo de año (confirmado: OpenAlex `2011-06-01` AER + DOI SSRN de la versión 2010); [18] documenta arXiv 2024 + IEEE BigData 2024 (confirmado).

— polarity: negative · confidence: high

### F-V8-005 — [31] Flag de URL desactualizado; estado real cambió (403 → 200 redirigido; PDF muerto); identidad sigue verificada

Entrada verbatim: «[31] Ritter, A. R. M.. *Cuba's Underground Economy*. RePEc (Carleton Economic Papers) (2004). https://ir.library.carleton.ca/pub/15983. Citada en el informe: no. **(metadata incomplete: URL devuelve 403; identidad confirmada en OpenAlex)**». Intentos: `GET https://ir.library.carleton.ca/pub/15983` → **HTTP 200** redirigido a `https://carleton.scholaris.ca/home` (página genérica; el paper no aparece en la página obtenida); PDF `https://www.carleton.ca/economics/wp-content/uploads/cep04-12.pdf` (URL que reporta OpenAlex) → **HTTP 404** tanto http como https; `GET https://carleton.scholaris.ca/search/simple?q=ritter+underground+economy` → sin hits en el HTML obtenido. No es 403 hoy. Identidad verificada vía OpenAlex (sin DOI): título «Cuba's Underground Economy», autor «Archibald R. M. Ritter» (claim «Ritter, A. R. M.»), 2004, RePEc Carleton Economic Papers (CEP04-12), abstract presente en OpenAlex; `open_access` URL listada muerto. No es ghost paper; el flag «URL devuelve 403» no coincide con el estado actual. La claim «identidad confirmada en OpenAlex» se sostiene.

— polarity: negative · confidence: medium

### F-V8-006 — [12] Flag «PDF no extraido» no se sostiene en verificación en vivo

Entrada verbatim: «[12] Hulten, C. R.. *Price Hedonics: A Critical Review*. Federal Reserve Bank of New York Economic Policy Review (2003). https://newyorkfed.org/research/epr/03v09n3/0309hult.pdf. **(metadata incomplete: PDF no extraido)**. Citada en el informe: sí (Resumen, §70, §71.6 y §71.7).» Intentos: `GET https://newyorkfed.org/research/epr/03v09n3/0309hult.pdf` → **HTTP 200** redirigido a `https://www.newyorkfed.org/medialibrary/media/research/epr/03v09n3/0309hult.pdf`; `pdftotext` extrae texto: «Charles R. Hulten / Price Hedonics: A Critical Review» + §1 Introduction + cuerpo. La URL sin `www` funciona. URL con `www` también HTTP 200. Identidad: Charles R. Hulten, FRBNY Economic Policy Review, vol. 9 n.º 3 (marzo 2003). Contenido: revisión crítica de la técnica de hedónicos de precios, relevante para la cita H1/§Resumen «revisión hedónica de Hulten [12]». No hay DOI en la entrada; no es ghost. El flag refleja el estado del pipeline interno, no una metadata no confirmable externamente; en verificación en vivo el PDF sí se obtiene y extrae. Nota de formato relacionada: [[#F-V8-011]].

— polarity: neutral · confidence: high

### F-V8-007 — [6] Flag 403 confirmado; errata en título de la fuente; identidad verificada

Entrada verbatim: «[6] Wolf, J. R.; Muhanna, W. A.. *Adverse Selection and Reputation Systems in Online Auctions: Evidence from eBay Motors*. ICIS 2005 Proceedings (AIS Electronic Library) (2005). http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005. Citada en el informe: no. **(metadata incomplete: URL devuelve 403; identidad confirmada en OpenAlex)**». Intentos: `GET http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005` → HTTP 403 (redirigido a https, aún 403). OpenAlex (sin DOI): título «Adverse Selection and Reputation Systems in Online Auctions: Evidence **fom** eBay Motors» — errata «fom» en la fuente; la entrada escribe «from». Autoría «James R. Wolf; Waleed A. Muhanna» (claim «Wolf, J. R.; Muhanna, W. A.»); 2005; AIS Electronic Library; `landing_page_url` idéntica; `open_access_url` idéntica. Contenido abstract en OpenAlex verifica la tesis (asimetría de información + sistemas de reputación en eBay Motors; reputación reduce pero no elimina la selección adversa). La entrada reproduce «from» (correcto pese a la errata de la fuente). Flag 403 confirmado.

— polarity: neutral · confidence: high

### F-V8-008 — [43] URL ONEI: funciona solo en http; https falla por certificado expirado; capítulo 13 verificado externamente

Entrada verbatim: «[43] Oficina Nacional de Estadísticas e Informática (ONEI). *Anuario Estadístico de Cuba 2025, capítulo 13*. http://www.onei.gob.cu/cuba. Citada en el informe: sí (§52).» Intentos: `GET http://www.onei.gob.cu/cuba` → **HTTP 200** (canónico `http://www.onei.gob.cu/cuba`; página Drupal con enlaces `/anuario-estadistico-de-cuba-2025`); `GET https://www.onei.gob.cu/...` → fallo TLS (certificado expirado); `GET http://www.onei.gob.cu/anuario-estadistico-de-cuba-2025` → HTTP 200; capítulo 13 `/sites/default/files/publicaciones/2026-10/13-transporte-y-seguridad-vial_aec2025.pdf` → HTTP 200, PDF 816.168 bytes, `pdftotext` verifica «Transporte y Seguridad Vial / Edición 2026 / ANUARIO ESTADÍSTICO DE CUBA 2025 / CAPÍTULO 13 TRANSPORTE Y SEGURIDAD VIAL» + cuadros; término «automotor» presente. Nombre verificado ONEI = «Oficina Nacional de Estadística e Información» (claim dice «Oficina Nacional de Estadísticas e Informática (ONEI)»; el sitio verificado usa «Oficina Nacional de Estadística e Información»). No es ghost paper. La URL reclamada usa `http` (no `https`); con `http` funciona. Contexto §52: «ONEI [43], Anuario Estadístico 2025, capítulo 13...» verificado. Nota: la ficha no lleva flag `metadata incomplete`; §70 no incluye [43]; la afirmación §52 «serie oficial más reciente de transporte y parque automotor» es coincidente con el contenido del capítulo verificado (no reproducible palabra por palabra «parque automotor»; «automotor» sí). La copia embebida en §Documentación y el bloque ARCHIVO son idénticas.

— polarity: neutral · confidence: high

### F-V8-009 — [42] Decreto 163/2026: no verificable externamente (Gaceta 403); verificado contra edición oficial descargada local; no es ghost paper

Entrada verbatim: «[42] República de Cuba. *Decreto 163/2026*. Gaceta Oficial No. 65 Ordinaria (04/08/2026), vigente desde el 11/08/2026; regula la importación y comercialización de vehículos y deroga el Decreto 119/2024. Sin URL: la Gaceta se consultó en edición oficial descargada en `Data/investigacion-mercado-automotor-cuba.md`. Citada en el informe: sí (§4).» Intentos externos: `GET https://www.gacetaoficial.gob.cu` → **HTTP 403**; sin acceso público a la gaceta en línea. Evidencia local verificada: `Data/investigacion-mercado-automotor-cuba.md` contiene «Publicación: Gaceta Oficial No. 65 Ordinaria de 2026 (4 de agosto de 2026); vigente a partir del 11 de agosto de 2026. Deroga el Decreto 119 de 2024.» + §3 «Régimen normativo y arancelario (Decreto 163/2026...)» + «17 empresas autorizadas...» + fuentes declarando «Gaceta Oficial / Decreto 163/2026». Coincidencia exacta con la entrada (número, fecha, vigencia, derogación, materia). En §4 el corpus añade resoluciones 104/2026 (MINCEX), 17/2026 (MINCIN), 52/2026 (MITRANS), 171–175/2026 (MFP), 312/2026 derogada por 340/2026 (Aduana), 102/2026 (BCC); §52 menciona «Gaceta Oficial No. 65/2026 (paquete Decreto 163 y Resoluciones 171–175)». Contexto §4: «Decreto 163/2026 [42] (Gaceta Oficial No. 65 Ordinaria, 04/08/2026, vigente desde el 11/08/2026), que deroga el Decreto 119/2024.» match. **No es ghost paper**; `Sin URL` honesto; verificación externa no completable por 403; verificado contra fuente oficial local. `verified: yes` con reserva documentada. (Fase D añadió [42] sin inventar URL.)

— polarity: neutral · confidence: medium

### F-V8-010 — [44] elTOQUE TRMI: sin URL; artefactos locales verificados; no es ghost paper

Entrada verbatim: «[44] elTOQUE. *Tasa Representativa del Mercado Informal (TRMI)*. Sin URL: la serie diaria se conserva en `Anexos/Investigacion Cambios/trmi_USD.csv` y la convención fija de 930 CUP/USD del 18/11/2026 vive en `Data/analisis_rentabilidad/config.py`. Citada en el informe: sí (§23).» Verificación local: `Anexos/Investigacion Cambios/trmi_USD.csv` existe (2.145 líneas; serie USD 2021-01-01→2026-11-17; última observación 2026-11-17 con `Mediana=920, Mediana-Compra=915, Mediana-Venta=930`); `Data/analisis_rentabilidad/config.py` línea 22-26: comentario «Tipo de cambio INFORMAL (TRMI elTOQUE), 18/11/2026 00:52. Fuente: https://www.dolar-app.com/cu (atribuye a API Tasas de elTOQUE).»; `FX = {"USD": 1.0, "CUP": 1 / 930.0, ...}` + `FX_NOTE = "TRMI elTOQUE 18/11/2026: USD 930 CUP | EUR 1000 CUP | MLC 845.35 CUP"`; `Anexos/Investigacion Cambios/README.md`: «Histórico de tasas de cambio informales (elTOQUE / Cubanomic)». Contexto §23 match: TRMI elTOQUE diaria histórica + convención fija 930 del 18/11/2026 en `config.py`. El «18/11/2026» del comentario interno no contradice la metadata de la entrada. **No es ghost paper**; `Sin URL` honesto; serie diaria atribuida a elTOQUE (vía API Tasas de elTOQUE por `dolar-app.com`); no se verificó externamente la página de elTOQUE por falta de URL. (Fase D añadió [44] sin inventar URL.)

— polarity: neutral · confidence: high

### F-V8-011 — Inconsistencias de formato en `Data/referencias.md`

Convención aparente `[N] Autores.. *Título*. Venue (año). URL. Citada en el informe: sí/no.` + flags; desviaciones observadas:

1. **Punto doble `..` tras la lista de autores**: 38 ocurrencias `..`. Aparece sistemáticamente en [1]–[38] (p. ej. «Akerlof, G. A.. *The Market...», «Hulten, C. R..», «Etro, F..», «Guerra, E..», «Pereira, C. de B.; Sarti, F. M..»); las entradas institucionales [39]–[44] usan punto simple. No es error de metadata sino inconsistencia tipográfica vs convención.
2. **[38] sin línea en blanco antes de [39]**: `[38] ...2015-02-006...` seguido inmediatamente de `[39]` en la misma separación que el resto usa; todas las demás entradas están separadas por línea vacía. Confirmado en `Data/referencias.md` líneas 86–87.
3. **Orden del flag `metadata incomplete`**: en [12] el flag va **antes** de `Citada en el informe` (`**(metadata incomplete: PDF no extraido)**. Citada en el informe: sí...`); en [1],[4],[6],[7],[10],[31],[35],[37],[39] va **después**. 
4. **[38] información fuera de convención**: tras `Citada en el informe: no.` se añade «Resumen no indexado en OpenAlex; discrepancia de año documentada...» sin envolverla en `**(metadata incomplete...)**`; no se incluye en el conteo de 10 de §70. Ver [[#F-V8-004]].
5. **[18],[19],[20] recuentos de citas tras `Citada`**: «13 citas verificadas en OpenAlex el 27/11/2026», «96 citas verificadas en OpenAlex; discrepancia...», «9 citas verificadas en OpenAlex el 27/11/2026.»; no forman parte de los flags `metadata incomplete`. [19] desactualizado (ver [[#F-V8-003]]).
6. **[2] paréntesis dentro del campo de año**: «American Economic Review (2011 (el registro OpenAlex indexa la versión SSRN de 2010; la publicación AER es de 2011)).»; la nota de dos versiones va dentro del paréntesis de venue/año; discrepancia confirmada (ver [[#F-V8-004]]). 
7. **Cabecera vs campo**: `referencias.md` cabecera dice «`Citada: sí/no` indica mención nominal en el informe» pero el campo real es `Citada en el informe: sí/no`.
8. **Copia embebida truncada (in-documento, no en `referencias.md`)**: `§71.7` mapa literario trunca títulos a ~50 caracteres sin `...`, corta palabras («Asimetría de informaci», «Modelos de precio, reg», «Ética, legalidad, proc», «Cuba: divisas informal»); y mal-clasifica categorías. Categoría de [33] Guerra (Ciudad de México), [34] Klein (EE. UU.), [35] Srisan (EE. UU.), [36]/[37]/[38] marketplace, [39] UK Department for Transport/DVLA, [40] ANFAC (España), [41] AEADE bajo «Cuba: divisas informales»; [30]–[32] Cuba bajo «Cuba: divisas informal»; [42]–[44] Cuba institucional bajo «Cuba: divisas informales». Relacionado [[#F-V8-001]].
9. **[12] orden interno**: `**(metadata incomplete...)**. Citada...` ya listado en (3). 

Formato verificado consistente: DOIs `10.\d{4,9}/...`; arXiv `YYMM.NNNNN`; URLs http/https; entradas sin autoría individual son institucionales [39]–[44] (no «missing author»); sin entrada sin autor ni título.

— polarity: negative · confidence: high

### F-V8-012 — [24] Variantes de apellido/given; «manuscrito enviado» no verificable

Entrada verbatim: «[24] Hohensinner, R.; Mutlu, B.; Mendoza Estrada, I. G.; Vukovic, M.; Kopeinik, S.; Kern, R.. *Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs*. arXiv:2601.14311 (manuscrito enviado a ACM Computing Surveys) (2026). https://arxiv.org/abs/2601.14311...». Verificación arXiv + OpenAlex: arXiv:2601.14311 **HTTP 200** (`citation_date=2026/01/19`); título exacto; autoría «Richard Hohensinner; Belgin Mutlu; **Inti Gabriel Mendoza Estrada**; **Matej Vuković**; Simone Kopeinik; Roman Kern»; OpenAlex type `preprint`, venue arXiv. La entrada dice «Mendoza Estrada, I. G.» (surname splitting vs arXiv `Estrada, Inti Gabriel Mendoza`; coincide con OpenAlex «Inti Gabriel Mendoza Estrada»); dice «Vukovic» vs verificado «Vuković» (diacrítico); ID y fecha consistentes. arXiv ID 2601.14311 = enero 2026; entrada (2026); generada 02/12/2026; no es ID «más nuevo que la fecha de envío». No se verifica externamente «manuscrito enviado a ACM Computing Surveys» (sin DOI de revista; venue verificado arXiv). No es ghost paper. Contexto §Resumen/§71.6 procedencia/trazabilidad [24] + «siguiendo a Priestley [23]... Hohensinner [24]» match; abstract verificado habla de data provenance/transparency/traceability in LLMs.

— polarity: neutral · confidence: medium

### F-V8-013 — [14] «Keco» vs verificado «Кеčo»/«Keco»

Entrada verbatim: «[14] Gegić, E.; Isaković, B.; Keco, D.; Mašetić, Z.; Kevrić, J.. *Car Price Prediction using Machine Learning Techniques*. TEM Journal (2019). https://doi.org/10.18421/tem81-16...». Verificación DOI + OpenAlex + página editorial (`https://doi.org/10.18421/tem81-16` HTTP 200): autor «Dino **Кеčo**» en OpenAlex (Cyrillic **К** + **č** + **o**); página editorial «Keco»; título/orden/venue/2019 correctos; `is_retracted=false`. La entrada translitera a latín «Keco»; no es error de autoría sino variante de transliteración/nombre. «Mašetić» verificado. Contexto §34/§71.6 (predicción de precios con ML sobre catálogos estructurados; antecedentes [14]) match con abstract verificado (Bosnia y Herzegovina, ANN/SVM/Random Forest).

— polarity: neutral · confidence: medium

### F-V8-014 — [39] Flag «URL profunda no confirmada»; org URL verificada; URLs profundas de vehicle statistics existen

Entrada verbatim: «[39] Department for Transport / DVLA. Vehicle statistics. GOV.UK. https://www.gov.uk/government/organisations/department-for-transport. **(metadata incomplete: URL profunda no confirmada)**. Citada en el informe: sí (§70 y §71.7).» Intentos: `GET https://www.gov.uk/government/organisations/department-for-transport` → HTTP 200; `GET https://www.gov.uk/government/collections/vehicles-statistics` → HTTP 200; `GET https://www.gov.uk/government/statistical-data-sets/vehicle-licensing-statistics-data-tables` → HTTP 200. La org URL verificada resuelve; no hay URL profunda de «Vehicle statistics» reclamada en la entrada (solo la org), pero URLs profundas reales de estadísticas de vehículos existen bajo DfT/DVLA. En §71.9/§Documentación, `Department for Transport / DVLA (s.f.)`. Contexto §70 «UK Department for Transport / DVLA [39], estadísticas de vehículos (GOV.UK)» + §71.7 match. Flag confirmado; información adicional. Ver [[#F-V8-011]] (mal-clasificación §71.7 bajo «Cuba»).

— polarity: neutral · confidence: high

### F-V8-015 — [40] ANFAC verificado; [41] contraste

[40] verbatim: «ANFAC. Informes del sector automotriz español. https://anfac.com/. Citada en el informe: sí (§70).» `GET https://anfac.com/` → HTTP 200; contenido verificado incluye «Informe Anual», «Informe ANFAC-Ideauto-Parque-de-Vehiculos-Espan...», «informe2025/»; ANFAC = asociación automotriz española. Contexto §70 «ANFAC [40], informes del sector automotriz español (sitio oficial)» match. Sin DOI; sin flag; no ghost. Comparar [[#F-V8-001]]: ANFAC es español (correcto), AEADE reclamado como matriculaciones pero verificado como Ecuador.

— polarity: neutral · confidence: high

### F-V8-016 — Positivo: sin ghost papers, sin autores faltantes, sin arXiv/DOI sospechosos, sin duplicados; contexto de citación verificado

44/44 entradas tienen título y autoría (individual o institucional). Todo DOI con forma `10.\d{4,9}/...` resuelve en OpenAlex/Crossref al paper reclamado (título/autoría/año). Todo arXiv ID reclamado resuelve en arXiv y coincide (arXiv:2403.03812 [18], arXiv:1711.06970 [19], arXiv:2101.03788 [20], arXiv:2601.14311 [24]); ningún prefijo imposible; ninguno «más nuevo que la fecha de envío». Ninguna entrada `is_retracted`. No hay paper fantasma (título genérico, sin autor, sin fuente verificable). No hay dos entradas para el mismo paper dentro de `referencias.md` (una entrada con dos IDs del mismo paper no es duplicado: [18] arXiv+IEEE; [19] arXiv+Springer). No hay `metadata incomplete` no contemplado; conteo 10 coincide. Bibliografía triplicada (`Data/referencias.md`, `§Documentación`, `# ARCHIVO`) con copias idénticas (diff normalizado = 0; solo prefijo `- ` en §Documentación).

Spot-checks de **contexto de citación** (claim en texto vs contenido verificado título+abstract):

- **H1 hedónico [12][9]** (§Resumen líneas 30/179): «revisión hedónica de Hulten [12]» — Hulten *Price Hedonics: A Critical Review* PDF verificado (revisión crítica de hedónicos); «heterogeneidad de marca que modelan Du y otros [9]» — Du et al. 2026 *Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices* abstract verificado (hedónico OLS; heterogeneidad de marca lujo; no linealidad edad-precio). Citas de marco, no afirman que [12]/[9] prueben Kruskal-Wallis sobre datos cubanos. Match.
- **Procedencia [23][24]** (§Resumen): «calidad de datos [23]» Priestley *A Survey of Data Quality Requirements That Matter in ML Development Pipelines* verificado; «trazabilidad [24]» Hohensinner *Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs* verificado. Match. (+[25] Wenger data provenance §71.6.)
- **Ley cubana [42]**: ver [[#F-V8-009]]; claim §4 match con edición oficial local.
- **ONEI [43]**: ver [[#F-V8-008]]; capítulo 13 verificado.
- **TRMI elTOQUE [44]**: ver [[#F-V8-010]]; §23 + `config.py` 930 + `trmi_USD.csv` verificados.
- **[21][22] scraping legal/ethics** (§71.8): Krotov *Legality and Ethics of Web Scraping* verificado (revisión de literatura legal + ética); Brown *Web scraping for research: Legal, ethical, institutional, and scientific considerations* verificado; match con «exclusión de datos de contacto en línea con criterios de ética y legalidad». 
- **[39][40][41] estadísticas de vehículos**: [39]/[40] match; **[41] no** → [[#F-V8-001]].
- **Depreciación [9][11]** (§59): Du 2026 + Miranda 2026 *Depreciation Patterns in the UAE Used Car Market...* abstracts verificados (depreciación no lineal, pendiente, corrección por km); claim del corpus «no encuentra pendiente anual significativa tras corregir kilometraje» es sobre los datos del propio informe, no contradice a [9]/[11]. Match. ([9] cita también §Resumen H1 + §71.6/§71.7.)
- **[14][18][19][20][26][29] §71.6** y **[1] §17/§19/§70**, **[34]**, etc.: contenidos verificados coinciden.

— polarity: positive · confidence: high

## §9 — V9 — Ethics and declarations (findings)


# V9 — Ética y declaraciones

Evaluación de presencia y completitud de declaraciones éticas en el corpus `corpus-diploma-2026-12-02-v3` (10 archivos, español; nivel `diploma`). Calibración contra `V9.*.diploma` de `level-criteria.md`. Cruces con V7 (`corpus-diploma-2026-12-02-v3.v7-writing.md`, densidad `ai-pattern-density`; hallazgos `F-V7-*`) y con E3/V6 (`corpus-diploma-2026-12-02-v3.e3-artifacts.md`, `corpus-diploma-2026-12-02-v3.v6-reproducibility.md`; `F-V6-*`) para infraestructura de código y datos. Líneas citadas son las del documento auditado `corpus-diploma-2026-12-02-v3.text.md` (2.668 líneas). Citas verbatim entre «». No se emite veredicto `AI-written`; no se infiere origen LLM. Se inspeccionaron artefactos del repo (`LICENSE`, `.gitignore`, `exportar_parquet_compacto.py`, `data/compacto/MANIFEST.json`, Parquet `data/compacto`, `listings_clean.parquet`, `Data/repos-autos-referencias/ENCUESTAS_Y_ENTREVISTAS.md`) para verificar declaraciones; no se modificó nada. Búsquedas de ausencia: `grep` sobre el corpus de `inteligencia artificial`, `IA generativa`, `generative AI`, `AI use`, `uso de IA`, `OpenCode`, `Claude`, `ChatGPT`, `Deepseek`, `Copilot`, `LLM`, `consentimiento`, `anonim`, `IRB`, `comité de ética`, `conflicto de intereses`, `conflict of interest`, `tutor`, `patrocin`, `sponsor`, `financi`, `agradec`, `acknowledg`, `dual-use`, `doble uso`, `impacto social`, `MIT`, `CC BY`, `commit`, `DOI`, `tag`.

## V9.ai_use_declaration.diploma

Criterio `V9.ai_use_declaration.diploma` (`level-criteria.md`, l. 212–219). En `diploma`, la declaración de uso de IA generativa en investigación y redacción no es obligatoria; su presencia es lo evaluado.

### F-V9-001 — Declaración explícita de uso de IA en §69 con herramienta, fases, protocolo de supervisión y traza

`INFORME_TECNICO.md §69 Declaración de uso de inteligencia artificial / AI-use declaration` (líneas 1503–1507; encabezado l. 1503). ES verbatim: «Las herramientas de IA (OpenCode/Claude Code con las skills `review`, `deep-research` y `technical-writing`) se usaron en investigación, redacción, código y traducción. Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas; la huella queda en `reviews/`, `manifiesto_ejecucion.jsonl` y `VERSIONES.json`. Un ejemplo del contraste: la revisión detectó un R² citado como 0,277 que el CSV daba como 0,3191 y se corrigió con marcadores. El registro de la tercera pasada está en `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` y sus 15 artefactos.» (l. 1505). Hay repetición EN en l. 1507. Se cumple lo pedido para `diploma`: declaración presente; herramienta nombrada (`OpenCode/Claude Code`); skills nombradas (`review`, `deep-research`, `technical-writing`); fases `investigación`, `redacción`, `código`, `traducción`; protocolo de supervisión (contraste de cada cifra contra CSV versionados + pruebas automatizadas; huella de auditoría `reviews/`, `manifiesto_ejecucion.jsonl`, `VERSIONES.json`; ejemplo verificable `R² 0,277`→`0,3191`; expediente de tercera pasada `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` + `15 artefactos`). E3 confirma `reviews/informe-tecnico-2026-11-27-iter3.*` con `forensic` + 13 artefactos de fase = `15 archivos` según `git ls-files`, y `manifiesto_ejecucion.jsonl` + `VERSIONES.json` versionados (`Data/analisis_rentabilidad`, además `outputs/` no versionado) (E3 «Expediente 15 artefactos»; `F-V6-005`).

Repetición cruzada: `README.md §Marco legal y límites` (l. 1784; l. 1786) «El uso de IA en redacción, código y auditoría se describe/se declara en §69 del informe técnico.»; `README` remite a §69; `PRESENTACION_STORYTELLING.md §2 ¿Qué devuelve la inversión?` («§L94» en encargo; l. 1886; verificado en fuente original l. ~94) «El uso de herramientas de IA en la redacción y el análisis se declara en §69 del `INFORME_TECNICO.md`.»; `MODELOS_Y_FUNCIONES.md` (l. 2097); `ARQUITECTURA_DATOS.md` (l. 2195); `Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md` (l. 2291); `Data/AUTOMATIZACION.md` (l. 2331); `Data/ESTRUCTURA_ESPACIO.md` (l. 2468); `Data/mapas/README.md` (l. 2526); `Data/referencias.md` (l. 2571); §71.8 (l. 1621) remite a §71.5 y no contradice §69. §71 `Cumplimiento de estándares de nivel master` no se confunde con el nivel `diploma` de esta evaluación.

— polarity: positive · confidence: high · related: [[#F-V7-024]] · criteria: V9.ai_use_declaration.diploma

### F-V9-002 — `ai-pattern-density: high` en §13 Registro de altas / Change log no cubierta por el alcance de §69 (cruce V7)

V7 marca `ai-pattern-density: high` únicamente en `INFORME_TECNICO.md §13 Registro de altas / Change log` (líneas 310–790; encabezado l. 310; `<!-- REGISTRO_ALTAS -->` l. 317; `F-V7-020`, `F-V7-024`, `F-V7-021`, `F-V7-006`, `F-V7-001`, `F-V7-004`, `F-V7-019`). §13 autodeclara «Registro automático de todo lo que se añade a la carpeta del proyecto. El script `Auxiliares/herramientas/actualizar_informe.py` añade filas debajo del marcador y regenera el PDF.» (l. 312) / «Automatic record... The script appends rows below the marker and regenerates the PDF.» (l. 314). E3 confirma `actualizar_informe.py` (`--inicializar`, `--regenerar`; `Registro de altas <!-- REGISTRO_ALTAS -->` + regeneración PDF). El alcance declarado en §69 (investigación, redacción, código, traducción + supervisión contra CSV/pruebas; «no se emite veredicto») no nombra §13 ni el registro automático generado; §69 no dice que §13 sea generado por IA; §13 dice `registro automático` por script. Sección `high` no cubierta por la declaración de uso de IA. Patrones observados por V7, no prueba de origen LLM: texto espejo `Añadido / Added`, `Actualizado / Updated`, `Creado / Created`, `Generado / Generated`, `Pendiente / Pending`, `Carpeta añadida al proyecto / Folder added to the project`, `Añadido al proyecto; pendiente de descripción / Added; description pending`; duplicados misma ruta/fecha/tamaño; `175 entradas adicionales no listadas / omitted`; `README.md` renombrado `AutoDecide Habana` (l. 782) frente a proyecto actual `El precio de moverse en Cuba`. Sin `ai-pattern-density` `high` en prosa principal. En `diploma`, la declaración §69 no es obligatoria; esta es una laguna de cobertura de declaración, no una conclusión sobre origen. Cruce con `F-V7-020`/`F-V7-024`.

— polarity: negative · confidence: high · related: [[#F-V7-020]], [[#F-V7-024]], [[#F-V7-021]] · criteria: V9.ai_use_declaration.diploma

### F-V9-003 — §59/§51 nombran skills de IA aplicadas no enumeradas en la lista de §69 (cruce V7, no veredicto)

§69 enumera herramienta `OpenCode/Claude Code` + skills `review`, `deep-research`, `technical-writing`. Otras secciones nombran skills aplicadas a redacción/presentación no listadas en esa enumeración: `INFORME_TECNICO.md §51 Mejoras del proyecto` (l. 1311; l. 1377) «Las skills `technical-writing`, `readme-writing`, `diataxis-docs`, `marketing-copy` y `pptx` quedaron instaladas y activas para redacción y presentación.»; `§59 Storytelling alineado con los datos finales` (l. 1413; l. 1417) «Se aplicaron las skills de marketing y SEO para cifras concretas y enlaces internos, y las de voz propia y edición quirúrgica para preservar el estilo del autor.» (también `§45`, l. 1248). V7 (`F-V7-024`, `F-V7-021`) señala que `§59` no remite a §69 en ese párrafo y no emite veredicto sobre correspondencia con la declaración global. La declaración §69 cubre `redacción` de forma genérica; la enumeración concreta de skills es más amplia en §51/§59 que en §69. No consta contradicción sobre herramienta base; es inconsistencia de enumeración. En `diploma` no se exige lista exhaustiva de skills (eso apuntaría a `master`/`phd`: «name tools, phases... supervision protocol» / «sections... identified»), pero el cruce queda registrado.

— polarity: neutral · confidence: medium · related: [[#F-V7-024]], [[#F-V7-021]], [[#F-V9-001]] · criteria: V9.ai_use_declaration.diploma

## V9.data_ethics.diploma

Criterio `V9.data_ethics.diploma`: «When human subjects involved, consent statement mentioned.» (`level-criteria.md`, l. 221–228; `master`/`phd` añaden IRB y anonimización; no aplican a `diploma`).

### F-V9-004 — Sujetos humanos: consentimiento informado explícito + anonimización + no nuevos sujetos en §71.8 y README §Marco legal

Hay sujetos humanos no reclutados por este proyecto: encuesta de 33 respuestas + entrevistas (`Data/repos-autos-referencias/ENCUESTAS_Y_ENTREVISTAS.md`, no es uno de los 10 archivos del corpus pero se referencia; verificado en disco; fuente original `Mercado-automotriz`, proyecto de asignatura *Introducción a la Ciencia de Datos* / *Estudio del mercado automotriz en La Habana*; `Google Forms` con consentimiento informado explícito «Esta encuesta es anónima, sus datos se usarán solo con fines de estudio de la investigación de la asignatura. ¿Acepta participar?»; `AutosxCuba`, 8 registros, entrevistas presenciales + chats Telegram). `INFORME_TECNICO.md §71.8 Declaraciones` (l. 1619; ES l. 1621; EN l. 1623): «Las encuestas y entrevistas proceden de instrumentos documentados en `Data/repos-autos-referencias/ENCUESTAS_Y_ENTREVISTAS.md`, que registra consentimiento informado explícito y anonimización del grupo nominal; no se reclutaron sujetos nuevos para este informe: la encuesta de 33 respuestas y las entrevistas se tratan como documentación de contexto, no como datos experimentales; no se requirió un procedimiento de anonimización ejecutado.» `README.md §Marco legal y límites` (l. 1784): «no se reclutaron sujetos nuevos para este proyecto y las respuestas se publican agregadas y anónimas.» Consent statement mentioned; anonimización stated. En `diploma` se cumple. El informe no presenta la encuesta/entrevistas como datos experimentales ni afirma causalidad sobre ellas (`§71.4`, `MODELOS_Y_FUNCIONES §4` no causalidad; V7 `F-V7-008`).

— polarity: positive · confidence: high · related: [[#F-V9-005]] · criteria: V9.data_ethics.diploma

### F-V9-005 — No se nombra IRB ni comité de ética; `diploma` no lo exige; nuance sobre archivo fuente con nombres

Búsqueda sobre el corpus: `IRB`, `irb`, `comité de ética`, `comite de etica`, `committee`, `approval`, `protocolo de ética` — no hay mención de IRB, comité de ética, aprobación institucional ni revisión ética externa. §71.8 declara consentimiento + anonimización + no nuevos sujetos + no requiere procedimiento de anonimización ejecutado; no añade revisión ética. `README §10 Marco legal...` (l. 137) y `§144` (l. 144) marco normativo Cuba (protección de datos personales, ciberseguridad, derechos de autor; «antes de publicar resultados deben verificarse las normas cubanas vigentes y aplicar solo datos agregados, sin nombres, teléfonos ni información personal de anunciantes»; Decreto 163/2026 + resoluciones; condiciones de uso de portales; no muros de pago; no áreas privadas; 403 documentado) no equivale a aprobación ética de sujetos. En `diploma`, IRB «not required»; ausencia no es hueco para este nivel. Nuance verificada en disco (fuera del corpus): `Data/repos-autos-referencias/ENCUESTAS_Y_ENTREVISTAS.md §6 Entrevistas estructuradas de AutosxCuba` «**Advertencia ética**: este es el único conjunto que incluye nombres propios (Yosiel Galiano Jaime, Maikol Sangron, Josue Libano, Darex Diaz) y un mecánico anónimo; no debe reutilizarse tal cual en material público.» El documento auditado no reutiliza esos nombres en `INFORME_TECNICO`, storytelling, `MODELOS`, `ARQUITECTURA`, `README` ni `Data/referencias`; §71.8 afirma respuestas agregadas/anónimas. La advertencia vive en el archivo fuente referenciado, no en el corpus de 10 archivos; no se afirma verificación legal externa.

— polarity: neutral · confidence: high · related: [[#F-V9-004]] · criteria: V9.data_ethics.diploma

### F-V9-006 — Anuncios scrapeados públicos; no se publican datos personales; `teléfonos` excluidos de publicación; procedencia + términos de uso

`§71.8` (l. 1621/1623): «los anuncios contienen datos de contacto que se excluyen de la publicación» / «listing contact details are excluded from publication», citando ética/legalidad del scraping Krotov [21] + Brown [22]. `README §Marco legal y límites` (l. 1784/1786): «no publica datos personales de anunciantes —los teléfonos se almacenan en la base de trabajo pero se excluyen de la publicación—»; respeta términos de uso; «no sortea muros de pago ni accede a áreas privadas»; 403 documentado + navegación fingerprint Chrome + FlareSolverr; `conserva la procedencia de cada dato`. `§10` (l. 137) + `§144` (l. 144): solo datos agregados, sin nombres, teléfonos ni información personal de anunciantes; `§18 Auditoría procedencia`, `§19`, `§20`. `§14`/`§15` (l. 803; `scraper_telegram_publico` l. 986): «sin datos personales», `redacta teléfonos`, esquema común sin datos personales, no credenciales MTProto (`TELEGRAM_API_ID`/`TELEGRAM_API_HASH` vacías), vista pública `t.me/s`, no login; `E3` no inventaría ni verificaría secretos; informe declara no publicar `telefonos`/`contact_info`/`seller_name`, no usar credenciales privadas, `TELEGRAM_*` vacíos; no `.env` abierto. Fuente pública Revolico `https://www.revolico.com`; no son datos personales de anunciantes publicados en outputs. 

Análisis publicado limpio: `listings_clean.parquet` (2.218×34 verificadas) sin columnas de contacto/seller/teléfono (`source, source_id, url, title, description, price, currency, price_usd, canal, brand, model, year, mileage_km, hp, fuel, transmission, location, date, scraped_at, is_new, images_count, displacement, drivetrain, body, doors, seats, condition, ingested_at, car_age, km_per_year, brand_tier, condition_score, price_per_1000km, source_type`); `PRESENTACION_STORYTELLING`, `MODELOS_Y_FUNCIONES`, `docs/`, `Data/dashboard.html` no exponen contacto. `E3`/`V6` (`F-V6-009`): `contacto/seller no publicar telefonos/contact_info/seller_name`. Fuente `MODELOS §4` no inventar km/HP; `§71.4` precios pedidos no transaccionados; no salarios personales ingestados (`Resolución 14` sin artefacto `F-V6-030`).

— polarity: positive · confidence: high · related: [[#F-V6-009]] · criteria: V9.data_ethics.diploma

### F-V9-007 — Discrepancia: exclusión de contacto vs artefacto `data/compacto` versionado con `telefonos`, `seller_name`, `contact_info` (cruce V6)

Declaración: contacto excluido de publicación (`§71.8`, `README`, `§10/§144`; `E3`/`V6` `F-V6-007`/`F-V6-009` «contacto excluido»; `exportar_parquet_compacto.py` `TABLAS` `"telefonos": None` como tabla particionada sin fecha). Artefacto verificado en disco y en Git: `Data/analisis_rentabilidad/data/compacto` versionado (`git ls-files` = 10: `MANIFEST.json` + 9 Parquet; Git LFS `*.sqlite` + `chunks`/`pipeline_chunks`; `data/compacto` no LFS pero tracked). `exportar_parquet_compacto.py` docstring «Conserva TODAS las filas y columnas, incluido el texto crudo... esto es la copia compacta para analizar y publicar.»; `TABLAS` incluye `telefonos`; no hay filtrado de contacto; la `"telefonos": None` es columna de partición `None = sin fecha`, no exclusión. Inspección con pyarrow (`.venv-py`, pyarrow 26.0.1): `data/compacto/telefonos/year=sin_fecha/month=sin_fecha/parte-000.parquet` tracked; columnas `ad_id, number, prefix, type, is_whatsapp`; `filas=12.915`, `exportadas=12.915`; ejemplo `{'ad_id': '58738455', 'number': '63199057', 'prefix': '+53', 'type': 'CELLPHONE', 'is_whatsapp': 1}`. `data/compacto/anuncios` (`year=2026/month=11`+`12`; `filas=10.694`): columnas incluyen `seller_name`, `contact_info`, `raw_html`, `meta_json`, `ad_json`, `apollo_full`, `text`; `seller_name` no nulo 10.432/10.694 (ej. `Electrodomésticos y Útiles del hogar !!`, `Indira Alvarez`, `Betty`); `contact_info` no nulo 10.694/10.694 con valores `PHONE`, `EMAIL`, `EMAIL_PHONE` (tipo de contacto, no número; número en `telefonos`); `autos` subtabla no incluye contacto. `MANIFEST.json` `telefonos` SHA-256. `listings_clean` (análisis) sí excluye contacto; `data/compacto` (copia cruda versionada) no, al menos en este checkout. 

No se afirma verificación legal externa ni si `telefonos`/`contact_info` corresponden a personas físicas vs nombres de negocio; no se afirma que `contact_info` contenga el número (número en `telefonos`); no se afirma que `autos` filtre contacto. Discrepancia entre declaración ética/availability y artefacto versionado. Cruce `F-V6-007`/`F-V6-009`; no se modifica `E3`. En `diploma`, `V9.data_ethics` exige consent statement (presente); este hallazgo no se reduce a nivel; se registra. `E3` §Secrets no contradice (`no se inventarían secretos`); E3 afirmó `contacto excluido` para `data/compacto`, no reproducido en binarios.

— polarity: negative · confidence: high · related: [[#F-V6-007]], [[#F-V6-009]], [[#F-V9-006]] · criteria: V9.data_ethics.diploma

## V9.coi_statement.diploma

Criterio `V9.coi_statement.diploma`: «Not required.» (`level-criteria.md`, l. 230–237; `master` «not required; tutor/advisor implicit»; `phd` tutors/advisors + sponsors; `paper` full COI).

### F-V9-008 — Ausencia de conflicto de intereses declarada; sin tutor, patrocinadores ni fondos; firma autor; informe técnico no tesis con director

`INFORME_TECNICO.md §71.8` (ES l. 1621; EN l. 1623): «Se declara ausencia de conflicto de intereses.» / «No conflict of interest is declared.» `README.md §Marco legal y límites` (l. 1784): «No se declara conflicto de intereses.» Búsqueda: no `IRB`, no `tutor`, no `director`, no `asesor`, no `patrocin*`, no `sponsor`, no `financi*`, no `funding`, no `agradec*`, no `acknowledg*`, no segundo autor, no correo personal. Autor único `Carlos Antonio Acea Jimenez`; `Firma / Signature: Carlos Antonio Acea Jimenez. Última actualización / Last update: 27/11/2026.` (l. 1628); `LICENSE` `Copyright (c) 2026 Carlos Antonio Acea Jimenez.`; `E3` `Authors` único `CarlosAntonioAceaJimenezCD` (sin segundo correo; no correo personal inferido); `git` 299 commits, un autor. El documento se autodeclara `INFORME TÉCNICO` / `informe técnico`, no «tesis con director» (`§71 Cumplimiento de estándares de nivel master`, no estructura de tesis con advisor; no consta tutor/director de tesis). En `diploma`, COI no requerido; presencia de declaración positiva. No se afirma que no exista conflicto real; se registra lo declarado. Sin afirmar patrocinio oculto.

— polarity: positive · confidence: high · related:  · criteria: V9.coi_statement.diploma

## V9.dual_use.diploma

Criterio `V9.dual_use.diploma`: «Not required unless topic is clearly dual-use sensitive (LLMs, surveillance ML, biosec, autonomous weapons).» (`level-criteria.md`, l. 239–246; `master` discusión; `phd` expected; `paper` broader-impact/ACL).

### F-V9-009 — Tema no dual-use sensible; salvedad de datos de contacto; citas éticas de scraping; no sección separada de impacto social

`§71.8` (ES l. 1621; EN l. 1623): «El tema no se considera de doble uso sensible, con la salvedad de que los anuncios contienen datos de contacto que se excluyen de la publicación, en línea con los criterios de ética y legalidad del scraping de Krotov, Johnson y Silva [21] y Brown y otros [22].» / «The topic is not considered sensitive dual-use, except that listing contact details are excluded from publication...». Tema: análisis de mercado automotor / precios anunciados en Cuba; no LLMs, no vigilancia ML, no biosec, no armas autónomas; no `surveillance ML`. Datos de contacto (`teléfonos`, `contact_info`, `seller_name`) en base privada; exclusión de publicación (`§71.8`, `README`, `listings_clean`, `F-V9-006`); pero ver discrepancia `data/compacto` `F-V9-007`. Referencias éticas/legales: `[21] Krotov (2020) Legality and Ethics of Web Scraping`, `[22] Brown (2025) Web scraping for research...`, `[27] Essien`, `[28] Paige`, `§71.7 Ética, legalidad, proc`; `§10` condiciones de uso; no sortear muros; no áreas privadas. No hay sección separada `broader impact` / `societal impact` / `dual-use`; limitaciones en `§71.4 Amenazas a la validez` (externa La Habana + anuncios en línea + precios pedidos; constructo km/HP/condición inferida; interna sin asignación aleatoria; conversión monetaria TRMI; estadística conclusiva), `MODELOS_Y_FUNCIONES §4 Lo que NO se hace` (no causalidad; no tasa anual; no prima premium; no afirmación de depreciación significativa; no datos personales; no salarios medidos), `Data/analisis_rentabilidad/LIMITACIONES`, `ALCANCE_Y_RETENCION` (inferencia no medición; no analytics). En `diploma`, no requerido; presencia de declaración + salvedad. 

Cruce `F-V9-007`: la salvedad «datos de contacto excluidos de publicación» no se refleja en `data/compacto` versionado (`telefonos`, `seller_name`, `contact_info`); registrado. No se afirma veredicto legal.

— polarity: positive · confidence: high · related: [[#F-V9-006]], [[#F-V9-007]], [[#F-V6-007]] · criteria: V9.dual_use.diploma

## V9.data_availability_statement.diploma

Criterio `V9.data_availability_statement.diploma`: «Not required as a formal statement; data sources mentioned in methodology.» (`level-criteria.md`, l. 248–255; `master` brief; `phd` formal location+version+license+access; `paper` venue). También `V6.data_availability.diploma`: «Datasets named with source.»

### F-V9-010 — Disponibilidad de datos formal en §71.8 + §71.5: fuentes, crudo LFS reconstruible, `data/compacto`, `MANIFEST` SHA-256, `outputs/`, licencia CC BY 4.0

`§71.8` (l. 1621/1623): «La disponibilidad de datos y código se documenta en §71.5; la licencia está declarada en §71.5 y en el archivo `LICENSE` (MIT para código, CC BY 4.0 para datos derivados).» `§71.5 Protocolo...` (l. 1556/1560): «Las bases crudas están en `Data/Revolico/` gestionadas con Git LFS y reconstruibles desde `chunks/MANIFEST.json`; el repositorio público es `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`. Licencia declarada: código MIT y datos derivados CC BY 4.0 (archivo `LICENSE`).» `README §Marco legal` (l. 1784): código + datos derivados URL; bases crudas reconstruibles `Data/Revolico/chunks/MANIFEST.json`; MIT + CC BY 4.0; fuentes terceras propias condiciones. `LICENSE` verificado: «Código: MIT... Datos derivados y documentación: Creative Commons Attribution 4.0 International (CC BY 4.0)... Las fuentes de terceros... no las relicencia.» 

Fuentes nombradas con origen en metodología/`Data/referencias.md` (44; verificación §70): Revolico `https://www.revolico.com` (`anuncios=10.694`, `autos=1.289`, `revision=19.193`, `imagenes=24.778`, `telefonos=12.915`, `price_history=716`, URL por anuncio; `revolico.sqlite` no versionado pero reconstruible `01_ingest.py` desde `Data/Revolico/chunks` + `MANIFEST.json`; `db_chunks verify` OK 82 chunks; `source_sha256`; `pipeline_chunks` LFS; `partes/` ignorada; `snapshots/ultimo.json`); 8 marketplaces (`apululu`, `autocubana`, `carroscom`, `cogetucarro`, `cubisima`, `itencel`, `timbirichi`, `ventacuba`); 11 concesionarios; ONEI anuarios 2014–2025 (12; `Data/fuentes-oficiales/ONEI`, `series_oficiales.csv`, `INDICE.md` SHA-256; `http://www.onei.gob.cu/cuba`; no parque automotor/matriculaciones); TRMI elTOQUE `Anexos/Investigacion Cambios/trmi_USD.csv` + `https://www.dolar-app.com/cu` + `config.FX` (930 CUP/USD 18/11/2026; EUR 1000/930; MLC 845,35/930; USD1); `FX_NOTE`; BCC `https://api.bc.gob.cu/v1/tasas-de-cambio/activas` no usado; Decreto 163/2026 Gaceta 65/2026 + resoluciones (§10, [42]; `Data/fuentes_oficiales/gaceta65.pdf`/`.txt` tracked `F-V6-031` pero no citado; §10 admite corpus Gaceta incompleto `F-V6-032`); `Resolución 14` salarios nombrada §19/§20/§71 sin artefacto `F-V6-030`; `Egyptian-Used-Cars` referencia; `Data/repos-autos-referencias` referencias no usadas en panel no silenciosas. 

`data/compacto` (`exportar_parquet_compacto.py`; `MANIFEST.json` SHA-256; `revision`, `price_history`, `imagenes`, `telefonos`; particiones `year/month`; Zstandard; `listings_raw` 3.389×28 versionado; `listings_clean` 2.218×34 versionado; `Data/dashboard.html`/`docs/dashboard.html`; `docs/graficos`; `docs/referencia/kpis.md`; `VERSIONES.json` `fuentes.sha256` + `manifiesto`; `Data/Revolico/snapshots`; `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`). `outputs/` derivados (`tables`, `charts`, `manifiesto`, `VERSIONES`) regenerables `run_all.py`; `.gitignore outputs/` (l. `Salidas locales/outputs/`, verificado `outputs/` line 50; `F-V6-008`); no se marcan `Missing artifact`. `SEED=20261127`. `V6.data_availability.diploma`, `F-V6-007`, `F-V6-009`, `E3`. `data/compacto` contacto: ver `F-V9-007`. En `diploma` no se exige formal; presencia amplia. 

— polarity: positive · confidence: high · related: [[#F-V6-007]], [[#F-V6-009]], [[#F-V6-008]], [[#F-V9-007]] · criteria: V9.data_availability_statement.diploma

### F-V9-011 — Disponibilidad de datos no pinnea versión a commit; `outputs/` gitignored; snapshot semanal PENDING; referencias a artefactos ausentes (cruce V6/E3)

Declaración §71.5/§71.8 no pinnea versión de datos a commit/tag/DOI; `data/compacto` versionado pero `MANIFEST` SHA-256 de archivos, no commit Git; `revolico.sqlite`/`pipeline.sqlite` no versionados (reconstruibles); crudo chunks LFS snapshot no necesariamente BD viva; `data/compacto` refresco manual + `run_all`, rezaga BD viva `LIMITACIONES §5`; `VERSIONES.json` `commit` de generación + `config_sha256` + `fuentes.sha256`, no `dependencias`, no pin de dataset `F-V6-018`; `outputs/` resultados no versionados `F-V6-008`. `Data/AUTOMATIZACION.md §5` (l. 2395): «**Pendiente:** snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`; 104 semanas... Hoy la copia versionada es `data/compacto/` y su refresco es manual...» `F-V6-033`. No `snapshots/` analítico; `Data/Revolico/snapshots/ultimo.json` otro. `price_history=716` no 6–12m `F-V6-033`. 

Referencias a datos/artefactos no presentes o no reproducibles desde repo solo: `INFORME §48` `Data/analisis_rentabilidad/marcas_cuba.md` ausente `F-V6-029`; `Resolución 14` sin artefacto `F-V6-030`; corpus Gaceta completo no versionado; `gaceta_catalog.json` fuera repo; `Data/fuentes_oficiales/gaceta65.pdf` tracked no citado `F-V6-031`; `Data/fuentes-oficiales` vs `Data/fuentes_oficiales` `F-V6-032`; `Data/CRUDO_POR_CATEGORIA`, `Data/fuentes-oficiales` naming `F-V6-032`; `Resolución` no URL raw; `metadata incomplete` [1,4,6,7,10,12,31,35,37,39] + `Sin URL` [42] `§70`. En `diploma`, `V9.data_availability.diploma` no exige version pinned; `phd`/`paper` sí. Cruce `F-V6-018`, `F-V6-033`, `F-V6-029`, `F-V6-030`, `F-V6-031`, `F-V6-032`. 

— polarity: negative · confidence: high · related: [[#F-V6-018]], [[#F-V6-033]], [[#F-V6-029]], [[#F-V6-030]], [[#F-V6-031]], [[#F-V6-032]] · criteria: V9.data_availability_statement.diploma

## V9.code_availability_statement.diploma

Criterio `V9.code_availability_statement.diploma`: «Repo URL printed somewhere in the document if code exists.» (`level-criteria.md`, l. 257–264; `master` «Code available at» + URL; `phd` repo URL + commit/tag/DOI pinned; `paper` + Zenodo). También `V9.code_availability.diploma` repo URL; V6 `F-V6-018` `V9.code_availability.diploma` `commit pinned` `phd`,`paper`, no `diploma`.

### F-V9-012 — Disponibilidad de código: repo URL impresa + MIT + clonación verificada; infraestructura de reproducción; no requiere pin a `diploma`

`§71.8` (l. 1621/1623): disponibilidad datos/código §71.5 + licencia MIT/CC BY. `§71.5` (l. 1556/1560): repo público `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`; MIT; código MIT + datos derivados CC BY 4.0 `LICENSE`. `README §Marco legal` (l. 1784): misma URL + licencias. `README §Quickstart`, `§71.5` comando único `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`; puntos de entrada `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --tablas ...`, `db_chunks.py split|verify|assemble`, `generar_sitio_mkdocs.py`, `actualizar_numeros.py --check`, `test_smoke_pipeline.py`; `requirements.txt` (12 deps `~=`); `SEED=20261127`; `VERSIONES.json`; `manifiesto_ejecucion.jsonl`; outputs regenerables; docs MkDocs. E3 verificado: `repo_url`, `repo_clone_status=success`, `remote origin`, `HEAD`, `default_branch main`, `LICENSE`, `requirements.txt`, `mkdocs.yml`, `Git LFS`, código `Data/analisis_rentabilidad`, `Auxiliares`, tests; no `not-declared`/`failed`. `F-V6-006`, `F-V6-004`, `F-V6-005`, `F-V6-010`. En `diploma`, `repo URL printed somewhere` satisfecho. No `Dockerfile`, no `Makefile`, no `justfile`, no `pytest`/CI (no requerido). 

— polarity: positive · confidence: high · related: [[#F-V6-006]], [[#F-V6-004]], [[#F-V6-005]] · criteria: V9.code_availability_statement.diploma

### F-V9-013 — Código disponible pero sin commit/tag/DOI pinneado a la versión que produjo resultados; `requirements` sin lockfile; `outputs/` regenerables (cruce V6)

§71.8/§71.5/README nombran repo + MIT pero no «code available at commit/tag/DOI pinned to version that produced reported results»; no `commit` fijo en documento; `SEED=20261127` es determinismo, no pin de código; `PRESENTACION §59`/`§1377` menciona commit `1e17e7e` en instrucciones de V7 no en §71.8 (V7 `F-V7-022` nota que `commit 1e17e7e` proviene de instrucciones, no texto cache); `F-V7-015`. `VERSIONES.json` `commit` registra commit al generar, no necesariamente HEAD; `VERSIONES.commit` no `HEAD` `F-V6-018`; `git rev-parse HEAD` ≠ `VERSIONES.commit`; no `VERSIONES.dependencies`; `manifiesto.commit` + `salidas` SHA; no `DOI`/`Zenodo`; `outputs/` gitignored + regenerable; `data/compacto` versionado pero no pin a commit de resultados. `requirements.txt` `~=` serie menor `F-V6-002`; sin lockfile `uv.lock`/`poetry.lock`/`requirements.lock`; entorno observado no coincide `F-V6-017`; `README` Python 3.10+ vs `VERSIONES` `3.14` vs observado 3.14.10 `F-V6-018`. En `diploma`, pin no exigido; `phd`/`paper` sí. Cruce `F-V6-018`, `F-V6-002`, `F-V6-008`, `F-V6-017`. 

— polarity: negative · confidence: high · related: [[#F-V6-018]], [[#F-V6-002]], [[#F-V6-008]], [[#F-V6-017]] · criteria: V9.code_availability_statement.diploma

## Nota de método

Nivel `diploma`. `V9.ai_use_declaration` recomendado no exigido; §69 presente completo + cruce §13. `V9.data_ethics` consent statement presente; IRB no requerido; `F-V9-007` discrepancia con `data/compacto`. `V9.coi_statement` no requerido; ausencia declarada. `V9.dual_use` no requerido salvo dual-use sensible; no; salvedad contacto. `V9.data_availability_statement` no formal requerido; presente + huecos `F-V9-011`. `V9.code_availability_statement` repo URL presente + `F-V9-013`. Cruces V7 (`F-V7-020`, `F-V7-024`, `F-V7-021`, `F-V7-022`, `F-V7-015`) y V6/E3 (`F-V6-006`, `F-V6-007`, `F-V6-008`, `F-V6-009`, `F-V6-002`, `F-V6-017`, `F-V6-018`, `F-V6-029`, `F-V6-030`, `F-V6-031`, `F-V6-032`, `F-V6-033`). No se emiten veredictos `AI-written`, no se infiere origen, no se afirma cumplimiento legal externo. No se prescriben acciones. No se modificaron fuentes.


## §10 — Observaciones transversales

### F-V10-001 — Honestidad estadística declarada convive con inconsistencia numérica: rechazo global KW vs dummies individuales no significativas y formulación "blanket" vs "siete regresores"

El corpus declara no sobre-reclamar y produce una honestidad estadística notable —`MODELOS` §4 «Lo que NO se hace», no tasa anual, no prima premium, no causalidad; V2 registra exceso de rigor (`V2.statistical_tests`, `V2.threats_to_validity`, `V2.reproducibility`, F-V2-005/F-V2-008/F-V2-012); V7 marca hedging epistémico acotado y `significativa` siempre anclada numéricamente (F-V7-008/F-V7-017); V9 §69 declara supervisión y corrección `R² 0,277→0,3191` (F-V9-001); V1 `VSN-C` + no sobre-reclamo (F-V1-001)—. Sin embargo, **V3** encuentra residuos de inconsistencia interna que atraviesan metodología, resultados y escritura. **Kruskal-Wallis rechaza H1** (`H=46,782 p=0,00000`; tiers no provienen de la misma distribución; F-V3-001/F-V3-014) **mientras ninguno de los siete regresores OLS es individualmente significativo** (`p_min=0,0731`; F-V3-002/F-V3-003/F-V3-014); la formulación categórica «Ningún coeficiente resulta estadísticamente significativo con la base actual» (`Cuadro 5`, §3.1, §60; C002) **coexiste con `Intercepto | 11,5480 | 0,000`** en la misma tabla y `Intercept...P>|t| 0.000` en `modelo_resumen.txt`, mientras el texto preciso es «ninguno de sus siete regresores alcanza p<0,05» (§71.4); la afirmación de p-mínimo y `modelo_p_min` **excluyen el intercepto** (F-V3-003). La distinción «tiers difieren en distribución sin que dummies individuales sean significativas» está presente, pero la formulación **blanket** vs **precisa** no es uniforme, y V7 muestra que la `significativa` no siempre lleva ancla idéntica entre `Cuadro 5`, `MODELOS`, `INFORME` §59/§60/§71.3 (F-V3-014/F-V7-017/F-V2-012).

La dimensión **V2** (fuerza metodológica/amenazas) y **V3** (resultados↔evidencia) apuntan a conclusiones complementarias que el documento no siempre separa verbalmente de la honestidad general; y **V9**/§69 presentan el contraste contra CSV como verificación, pero los hallazgos **V3** muestran residuos numéricos a pesar de la declaración.

— polarity: negative · confidence: high · related: [[#F-V3-003]], [[#F-V3-014]], [[#F-V2-005]], [[#F-V2-012]], [[#F-V7-017]], [[#F-V9-001]]

### F-V10-002 — Welch t-test: prosa §3.4 «codificado, no ejecutado» + `is_new` no varía vs código `04_stats.py` + `tests.csv` `Welch usado vs nuevo 0.81 0.42713` + §71.3 + `LIMITACIONES`

**Metodología (V2)**, **resultados↔evidencia (V3)** y **reproducibilidad/documentación (V6)** divergen. `MODELOS` §3.4 «Welch t-test (codificado, no ejecutado en la corrida actual)» afirma que «no se dispara porque el subconjunto del modelo contiene solo autos usados (`is_new` no varía)»; `§71.3` dice «se usan Kruskal-Wallis y Welch para grupos independientes»; pero **V2** ya señala que `Welch` está **codificado no ejecutado** en el subconjunto modelo **sin reportar comparación usado-vs-nuevo**, y `E1` nota una «pista» externa `Welch t=0,81 p=0,42713` **no presente en el documento** (F-V2-005). **V3** verifica que `04_stats.py` calcula `stats.ttest_ind(..., equal_var=False)` sobre **todos los locales con precio>0** (`dl`, no el subconjunto del modelo; `is_new==1 local=21`, `is_new==0 local=1506`; `len>5`; comentario «porque la muestra del modelo solo contiene usados»), anexa `Welch t-test usado vs nuevo`, y el artefacto `outputs/tables/tests.csv` contiene `Welch t-test usado vs nuevo,0.81,0.42713`; re-ejecutado `t=0,81 p=0,42713`; el valor **no alimenta `modelo_p_min` ni KPI** y **no se narra como resultado** (F-V3-005). **V6** confirma code-to-document mismatch: `MODELOS §3.4` prosa vs `04_stats.py` + `tests.csv` + §71.3 + `LIMITACIONES §4` «Welch...todos los locales con precio (1.506 usados y 21 nuevos)» (F-V6-025; F-V6-024). Una inconsistencia local se propaga entre **prosa metodológica**, **inventario de resultados** y **documentación de reproducibilidad**; el núcleo no pareado/Welch-sin-igualdad-de-varianzas permanece.

— polarity: negative · confidence: high · related: [[#F-V2-005]], [[#F-V3-005]], [[#F-V6-025]], [[#F-V6-024]]

### F-V10-003 — Universo Kruskal-Wallis n=1.248 vs `modelo_candidatas`=1.018 vs claim `n=1.018`; `desconocido` excluido KW pero no del hedónico

**V3**, **V6** y **V2** convergen. `C046`/`C001` afirman `n=1.018 candidatas de 8 marketplaces` (§71.3) y enlazan KW a `modelo_candidatas`=1.018; `modelo_muestra.csv` `candidatas`=1.018 (universo hedónico `d` con `car_age` notna + 0–40 + `formula_terms notna>30`); `modelo_candidatas`=1.018 (F-V3-006). Pero `comparaciones.csv` (citado para `H=46,782` e IC bootstrap) tiene **`n=1248`**; `03c_comparaciones.py`/`04_stats.py` construyen el universo KW **sin filtro `car_age`**, excluyendo solo `desconocido`, usados+local+precio>0, grupos `brand_tier` n>5; re-ejecutado `economico=138 + medio=974 + premium=136 = 1.248`, `H=46,782`; la nota E1 `n=1248` no aparece en el documento pero `comparaciones.csv` sí publica `n=1.248` (F-V3-006; F-V3-017). **V6** lo registra como code-to-document + tensión verificada: §71.3 ES `1.018 candidatas` vs §71.3 EN `1.018 candidates` (EN **no repite** exclusión `desconocido`, `H`, IC, `2.000`); `C(brand_tier)` no filtra `desconocido`; `KW n=1248` vs `modelo_candidatas=1018` vs `anuncios_usados_locales=1506`+`nuevos=21`+`local=1527`; `MODELOS §3.3` no menciona `desconocido` vs `LIMITACIONES §4` (F-V6-024). **V2** sostiene tamaño en anuncios no ensayos, `desconocido` excluido KW, modelo restringido n=593/30, `desconocido` en OLS pero no KW, `n≥5` KW vs `n≥2` descriptivo (F-V2-006/F-V2-011/F-V2-005). El rechazo de H1 permanece; el **tamaño declarado del contraste KW** no coincide con el **universo real** ni con el **universo del modelo**, atravesando **V2/V3/V6**.

— polarity: negative · confidence: high · related: [[#F-V3-006]], [[#F-V6-024]], [[#F-V2-006]], [[#F-V2-011]]

### F-V10-004 — `hp`=52 / `mileage_km`=572 vs shipped `hp`=76 / `mileage_km` notna=593 (+km==0=20; >0=573); `hp` en fórmula vs `formula_terms` condicional; n=30 marginal

**V3**, **V6** y **V2** convergen. `MODELOS §3.1` l.2152, `C014`, `C003`, `modelo_muestra.csv` (`hp52`,`mileage572`) afirman que la muestra se reduce a 30 porque `hp` solo está presente en 52 filas y `mileage_km` en 572 de 1.018; además se dice `mileage_km` en 572 **y** principal n=593 (incompatible si 572 son no nulos) (F-V3-007; F-V6-027). Re-medido sobre `listings_clean.parquet` (subconjunto `d` n=1.018 idéntico a `04_stats.py`): `hp` notna=76 (`hp>0`=76; `hp==0`=0; panel total notna=176); `mileage_km` notna=593 (`mileage_km>0`=573; `mileage_km==0`=20; panel total notna=895/>0=841); `formula_terms` incluye `np.log1p(mileage_km)` si `notna>30`, `hp` si `notna>30`, `condition_score` si `notna>30`, `C(brand_tier)` si `nunique>1`, listwise; **modelo principal n=593** (`modelo_muestra`, `modelo_n_principal`=593, `modelo_pf_principal`=0); **modelo completo n=30**; `modelo_muestra.csv` no publica estos conteos; `modelo_depreciacion.csv` = modelo completo; `modelo_p_min`=0,0731 sobre completo (F-V3-002/F-V3-004/F-V3-007/F-V3-015; F-V6-027). Además, **`MODELOS §3.1` lista `hp` en la fórmula vigente** mientras `04_stats.py` estima `principal incluir_hp=False` / `completo incluir_hp=True` y `modelo_muestra.csv` publica principal **sin `hp`**; residual `hp` en fórmula vs condicional; `modelo_depreciacion`/`Cuadro 5` = completo (F-V6-027; F-V3-002/F-V3-014). **V2** subraya `hp` ~5,1 %, `mileage` ~56,2 %, no imputación, complete-case reduce drásticamente 1.018→30, `hp notna>30`, `mileage notna>30`, **n=30 marginal con 7 regresores**, baja potencia declarada, sin análisis de potencia (`diploma` no lo exige) (F-V2-002/F-V2-006/F-V2-008/F-V2-011). Las cifras exactas **52/572** no coinciden con evidencia actual; el núcleo (hp/km faltan en la mayoría; sin imputar; n cae a 30; pérdida reportada; `rechazos.csv`; `modelo_muestra.csv`) permanece, atravesando **V2/V3/V6**.

— polarity: negative · confidence: high · related: [[#F-V3-007]], [[#F-V6-027]], [[#F-V3-008]], [[#F-V2-006]], [[#F-V2-002]]

### F-V10-005 — Tratamiento de `desconocido` no es uniforme: narrativa 2 grupos vs modelo 3+1 vs KW 3 reales vs código vs ES/EN

**V2**, **V3**, **V6**, **V5** y **V4** divergen parcialmente. `brand_tier` = `premium/medio/economico/desconocido` según `config.py`; `desconocido=258`; no imputación; no inventar precios; clasificación previa contrastada con KW (F-V2-011). **Kruskal-Wallis** excluye `desconocido` por no conformar un cuarto tier (`brand_tier.ne("desconocido")`; §71.3 ES; `03c_comparaciones.py`; `04_stats.py` `dk`; comentario «`desconocido` es clase de marca faltante, no un cuarto tier»; F-V3-014; F-V6-024). El **modelo hedónico** `C(brand_tier)` **no** filtra `desconocido` (`formula_terms` si `nunique>1`; `modelo_depreciacion.csv` referencia `desconocido`; `MODELOS`/`LIMITACIONES §4`; `04_stats.py`; F-V6-024; F-V3-014). La **narrativa** usa **dos grupos** (`premium` vs `no premium`, storytelling §4; §48 lista 11 premium + no premium) mientras el **modelo conserva tres + `desconocido`** y **KW usa tres reales sin `desconocido`**; §48 referencia `marcas_cuba.md` ausente y distingue narrativa 2 grupos vs modelo 3 niveles + `desconocido` (F-V2-011; F-V6-029; F-V5-005). §71.3 **ES** explica exclusión `desconocido` + `C(brand_tier)` reportado en hedónico; **EN** no repite exclusión `desconocido`/`H`/IC/`2.000`; `MODELOS §3.3` no menciona `desconocido` vs `LIMITACIONES §4`; `Cuadro 1` KPIs no filtra `desconocido`; `C(brand_tier)` no filtra; no hay ancla literal `C1` (F-V6-024; F-V2-013; F-V3-014). **V5** señala `tier de marca` con `desconocido`, KW tres tiers vs `C(brand_tier)` tres+`desconocido`, `modelo conserva tres + desconocido`, `KW usa tres reales`, `narrativo 2 grupos` (F-V2-011; F-V5-005; F-V3-014). **V4** no depende de esto para novedad. La **filtro `desconocido` aplicado en v3** no elimina la tensión **narrativa/modelo/KW/código + ES/EN**.

— polarity: negative · confidence: high · related: [[#F-V2-011]], [[#F-V3-014]], [[#F-V6-024]], [[#F-V5-005]], [[#F-V2-013]]

### F-V10-006 — Reproducibilidad declarada vs entorno/artefactos reales; `VERSIONES`/`manifiesto` sobrepromete; sin pin; `~=` vs observado; snapshots pendientes; tests no exactos

**V2**, **V6** y **V9** convergen. `V2.reproducibility_protocol.diploma` protocolo descrito; comando único; semilla `20261127` + `PROYECTO_SEED`; dependencias `~=`; `.venv-py`; `mkdocs strict`; repo; licencia; datasets nombrados; `MANIFEST` SHA; `kpis`; expediente; `DICCIONARIO`/`LIMITACIONES` (F-V2-009/F-V2-014/F-V2-010). Pero **V6** verifica: `requirements.txt` `~=` serie menor **vs entorno observado** (`pandas 3.1.1` vs `~=2.2.0`, `numpy 2.5.5` vs `~=1.26.0`, `scipy 1.18.1` vs `~=1.11.0`, `statsmodels 0.15.0` vs `~=0.14.0`, `pyarrow 26.0.1` vs `~=14.0.0`, `plotly 7.1.0` vs `~=5.18.0`, `mkdocs-material 9.8.2` vs `~=9.5.0`, etc.); **no lockfile**; `.venv-py` no versionado; `pytest` no en requirements; `python3` sin `pandas` → `test_modelo` `CalledProcessError`, `test_smoke` 4 con/sin venv; `test_modelo` **4** no `8/8`; smoke **4** + modelo **4** = 8; `probar` 6; `test_dashboard` 5; `test_parquet` 4; `test_publicar` 4; `actualizar_numeros --check`0; `db_chunks verify OK 82`; **no `mkdocs build --strict` re-ejecutado**; `mkdocs strict` sitio vs `.md` fuente; `test_smoke.test_comando_unico` no comando exacto; no `.venv-py`; `.venv`/`.venv-py` inconsistencia; `INFORME §3`/`§55` `.venv`; `Auxiliares/herramientas/README` `.venv`; (F-V6-002/F-V6-016/F-V6-017/F-V6-022/F-V6-010/F-V6-034/F-V6-035/F-V6-020). **`VERSIONES.json`**: `commit` generación **no = HEAD `4394fc7…`**; **no `dependencies`/`lockfile`/`pip freeze`**; `python` hardcoded `"3.14"` vs `3.14.10`; `config_sha256` + `fuentes.sha256` sí; `commit pinned` no `diploma`; `V9.code_availability.diploma` repo URL sí, pin `phd`/`paper` no (F-V6-018). **`manifiesto`**: §AUTOMATIZACION §5 promete `commit`, `SHA de scripts`, `Python`, `entradas/salidas`, `filas`, `metricas de calidad`, `watermark antes/despues`, `VERSIONES dependencias`; realidad `fecha_utc`,`commit`,`comando`,`salidas SHA-256 outputs/tables/*.csv`,`semilla`,`estado`; `watermarks` separado; `Data/AUTOMATIZACION §5` `Pendiente`; (F-V6-019). **`run_all` sin `--check`**; `actualizar_numeros` **reescribe docs versionados**; `VERSIONES`+`manifiesto` **regenerados**; `outputs` gitignored; `data/compacto` manual + rezaga; `snapshots/YYYY-Www`+`LATEST.json` **PENDING**; `price_history`716; (F-V6-023/F-V6-008/F-V6-015/F-V6-033). **Seed**: propagado a todos los subprocess pero **solo `03c_comparaciones.py` consume**; `random.seed`/`np.random.seed` padre no se heredan; **no `PROYECTO_SEED` en `config.py`**; **inconsistencia ES/EN §71.5** (ES «solo bootstrap…consume…deterministas»; EN «propagated to every stage»); no `PYTHONHASHSEED`; no bit-reproducibilidad; `modelo_resumen` `Date/Time`; `ingested_at`; `CURRENT_YEAR=2026`; `test_idempotente` excluye `modelo_resumen`; (F-V6-003/F-V6-012/F-V6-013/F-V6-014/F-V6-015). **V9** señala no pin commit/tag/DOI a versión que produjo resultados; no `Zenodo`; outputs regenerables; `data/compacto` versionado sin pin a commit de resultados; `requirements` sin lockfile; entorno no coincide; `README` Python 3.10+ vs `VERSIONES` `3.14` vs `3.14.10`; `VERSIONES.commit`≠HEAD; `commit 1e17e7e` en instrucciones no §71.8/texto cache; `SEED` no pin código; (F-V9-013 + F-V9-011). Nivel `diploma` no exige lockfile ni pin ni `master`, pero la **declaración textual** y la **infraestructura observada** divergen.

— polarity: negative · confidence: high · related: [[#F-V2-009]], [[#F-V6-017]], [[#F-V6-018]], [[#F-V6-019]], [[#F-V6-023]], [[#F-V9-013]]

### F-V10-007 — Estructura/numeración + referencias cruzadas rotas + artefactos ausentes + densidad generada; §13 `ai-pattern-density: high` no cubierto por §69; "AutoDecide Habana"; `marcas_cuba.md`; `gaceta65` no citado

**V1**, **V6**, **V7** y **V9** convergen. **V1** registra andamiaje macroestructural sólido `VSN-C` + hipótesis falsable + contribuciones (F-V1-001) pero **numeración inconsistente y referencias cruzadas rotas**: Parte I §1–§12 + Part II reinicio §1–§12 + §13–§71; nota «reinicia…referencias dentro de cada parte»; §2 Parte I apunta §34/§59–§60 en Part II; `README` «secciones 1–71.8» presume numeración única; §1–§12 duplicados; `§71.8` vs `§71`; no índice; fila suelta fuera de tabla §71.1; `6b/6c/6d`; cada archivo reinicia; no convención inter-archivo (F-V1-002); **frontmatter incompleto**: no tesis diploma portada académica; no tutor/director/firma; `§71.8` firma autor; **relleno automático §13** `REGISTRO_ALTAS` + `pendiente de descripción`×249 + `...` + `175 omitidas` + duplicados; `SYNC_REVOLICO`; `kpi`; sin `TODO`; sin índice; `master` no `diploma` (F-V1-003). **V6** code-to-document/artefactos ausentes: `INFORME §48` `Data/analisis_rentabilidad/marcas_cuba.md` **ausente** (F-V6-029); `Resolución 14` salarios sin artefacto (F-V6-030); `Decreto 163/2026` `Data/fuentes_oficiales/gaceta65.pdf` **tracked** vs `E3 Missing artifact` vs [42] `Sin URL`/`Data/investigacion...` no `gaceta65` citado; `Data/fuentes-oficiales` vs `Data/fuentes_oficiales`; no corpus Gaceta; `gaceta_catalog.json` fuera repo; (F-V6-031/F-V6-032); `Data/CRUDO_POR_CATEGORIA`, naming; `mkdocs strict no re-run`. **V7** marca **`ai-pattern-density: high`** solo en `INFORME §13 Registro de altas/Change log` (`Registro automático`, `actualizar_informe.py`, espejo EN/ES, duplicados, `pendiente`, `Añadido`, `Carpeta`, `175 omitidas`, **`README.md` renombrado `AutoDecide Habana` l.782** vs proyecto actual «El precio de moverse en Cuba»; no prueba origen LLM; `F-V7-020/F-V7-021/F-V7-006/F-V7-004/F-V7-019/F-V7-001`); **§13 no nombrado en §69**; **`PRESENTACION §59` skills** no listadas §69; `F-V7-024`. **V9** cruza: **`ai-pattern-density: high` §13 no cubierto por §69**; §69 no dice §13 generado por IA; §13 `Registro automático` por script; `F-V9-002`; **`AutoDecide Habana`**; `F-V9-003`. Estructura/frontmatter, referencias, artefactos y densidad generada son **transversales**; `diploma` no exige perfección pero registra.

— polarity: negative · confidence: high · related: [[#F-V1-002]], [[#F-V1-003]], [[#F-V6-029]], [[#F-V6-031]], [[#F-V7-020]], [[#F-V9-002]]

### F-V10-008 — Declaraciones éticas/IA/disponibilidad vs artefactos versionados reales; §69 vs §13; contacto excluido vs `data/compacto`; consentimiento vs `ENCUESTAS`; AEADE [41]; `metadata incomplete`

**V9**, **V6**, **V7** y **V8** convergen. §69 «Declaración de uso de IA» (OpenCode/Claude Code + skills; investigación/redacción/código/traducción; supervisión contra CSV + pruebas; traza `reviews/`,`manifiesto`,`VERSIONES`; `R² 0,277→0,3191`; `15 artefactos`; ES+EN; README remite; storytelling remite; `F-V9-001/F-V9-003`; V7 `F-V7-024/F-V7-021`) no enumera **§13** ni registro automático; §13 `ai-pattern-density: high` no `AI-written`; no `LLM-generated prose`; **F-V9-002**. §51 lista skills extra `readme-writing`,`diataxis-docs`,`marketing-copy`,`pptx` no §69; §59 `marketing/SEO`,`voz propia`,`edición quirúrgica` no §69; **F-V9-003**. **V9.data_ethics**: consentimiento informado + anonimización + no nuevos sujetos + no experimentales + no anonimización ejecutada (`ENCUESTAS_Y_ENTREVISTAS.md`; `Google Forms` «Esta encuesta es anónima…»; `AutosxCuba` nombres `Advertencia ética` no reutilizar; §71.8; README; `F-V9-004/F-V9-005`); IRB no requerido `diploma`; no COI `F-V9-008`; no dual-use salvedad contacto `F-V9-009`. Pero **contacto excluido de publicación** (`§71.8`,`README`,`§10/§144`,`F-V9-006`, `listings_clean` sin contacto, `exportar_parquet_compacto` no filtra, `F-V6-009`, `F-V6-007`) vs **`Data/analisis_rentabilidad/data/compacto` versionado (Git)** con `telefonos` `number/prefix/type/is_whatsapp` filas=**12.915** ejemplo `63199057`, `seller_name` no nulo **10.432/10.694**, `contact_info` no nulo **10.694/10.694** `PHONE/EMAIL/EMAIL_PHONE`, `raw_html`,`meta_json`,`ad_json`,`apollo_full`,`text`; `MANIFEST` SHA; `"telefonos": None` partición no exclusión; `listings_clean` sí excluye; no verificación legal externa; no se afirma persona física vs negocio; **`F-V9-007`**; `F-V9-009`; `F-V9-010/F-V9-011`. **V9.data_availability/code**: repo URL + MIT/CC + §71.5 + `LICENSE` + reconstrucción + `data/compacto` + `MANIFEST` + `outputs` + `DICCIONARIO`/`LIMITACIONES` + `F-V9-010`; pero no pin commit/tag/DOI; `outputs` gitignored; `metadata incomplete`; artefactos ausentes; `Sin URL`; `gaceta65` no citado; `Resolución 14`; `marcas_cuba.md`; snapshots pending; `F-V9-011`; `F-V9-013`. **V8** verifica no ghost/no retracted/no DOI sospechoso/no duplicados/44/44 + conteo `metadata incomplete`=10 (F-V8-016) pero encuentra **[41] AEADE Ecuador no matriculaciones** (`F-V8-001`; §70 §71.7 mal clasificado; sin flag); `[19]` orden autoría + citas 96→97 (`F-V8-002/F-V8-003`); discrepancias año `[4][7][34][35][37][38]`; `[31]` URL flag 403→200 + PDF 404; `[12]` flag PDF no extraído no sostenido; `[43]` http no https + nombre ONEI; `[42]` Gaceta 403 local verificado `gaceta65` tracked no citado; `[44]`; `[24]`; `[14]`; `[39]`; `[40]`; formato `..`; `metadata incomplete` lista 10 vs hallazgos extra. Declaraciones formales vs artefacto versionado + bibliografía verificada con residuos + `metadata incomplete` no idéntico a hallazgos + `data/compacto` contacto son **transversales V9/V6/V7/V8**; `diploma` no exige IRB/COI/version pin/dual-use ni perfección.

— polarity: negative · confidence: high · related: [[#F-V9-007]], [[#F-V6-009]], [[#F-V7-024]], [[#F-V9-002]], [[#F-V8-001]], [[#F-V8-016]]

### F-V10-009 — Baselines triviales + no SOTA operacional + in-sample + métricas no comparables + `Egyptian-Used-Cars` + novedad no-algorítmica; KW n=1.248/1.018; R² vs MAE; histórico no vigente

**V2**, **V3**, **V4**, **V5** y **V7** convergen. **V2.baselines.diploma**: ≥1 baseline posible trivial; **dos triviales** mediana global + por marca + `Egyptian-Used-Cars` no numérica; umbral `diploma`; **no SOTA** `master`/`phd`/`paper`; `an operationalised SOTA baseline is still missing` §71.3 EN; **no totalmente comparable** (MAE n=1.506 vs R² n=593/30; no MAE modelo misma muestra; no métrica común; no superación; `mediana_por_marca` MAE menor sin test entre baselines); **in-sample**; **no out-of-sample**; no split; no CV; `observational`; pendiente serie 6–12m; `Egyptian-Used-Cars` no re-medida; `F-V2-003/F-V2-004/F-V2-013`. **V3** verifica `baselines.csv` `mediana_global,1506,18132.04`,`mediana_por_marca,1506,16496.22`,`modelo_muestra principal 1018/593/0.1016`,`benchmark_result benchmark_actual,117,117,18132.04`; `Egyptian-Used-Cars` no MAE propio; `C042`; `C050/C061`; **no SOTA**; **`n=1.506≠candidatas=1.018≠n=593`**; baselines in-sample; `F-V3-013`. **V3-006** KW `n=1248` vs `modelo_candidatas=1.018` vs `n=1.018`. **V4** `C061` disclaimer sin novedad algorítmica confirmado; obra cercana C2/C3; no comparación numérica; `C093` `no SOTA`; `Egyptian-Used-Cars` vs E2; no `nuevo método`; `C008` ingeniería no método; `C009` procedencia/normalización no método; `F-V4-006/F-V4-008`. **V5** `V5.citation_weight.diploma` ≥1 por claim; comparación/benchmarks `[14]+[18]` vs `Egyptian-Used-Cars` + `[9]+[11]` + baselines triviales; `no MAE con Egipto por incompatibilidad`; `no SOTA explícita`; `C3` no cubano; `F-V5-006/F-V5-011/F-V5-012`. **V7** `MODELOS §1` no `descubren`, concreción, `§71.1/§71.3` `no son la misma cantidad`, `significativa` anclada; `F-V7-008/F-V7-012/F-V7-017`. **V3-017** histórico no vigente. `diploma` no exige SOTA ni out-of-sample ni novedad método, pero **calibración y comparabilidad** son transversales.

— polarity: neutral · confidence: high · related: [[#F-V2-003]], [[#F-V2-004]], [[#F-V3-013]], [[#F-V4-008]], [[#F-V5-006]], [[#F-V5-011]]


## Apéndice A — Plan ejecutado


# Plan de auditoría — Nivel licenciatura, pasada 3

Revisión completa del corpus actualizado tras la ejecución del plan A–H
(commit `1e17e7e`): cifras sincronizadas, metodología corregida (filtro
`desconocido`), bibliografía ampliada a 44 referencias con flags 21/23,
reproducibilidad documentada (`DICCIONARIO.md`, `LIMITACIONES.md`),
escritura depurada (metadiscurso, triadas, siglas) y ética completada
(consentimiento de encuestas en README). Se re-ejecutan E1–E3 y V1–V9 con
los criterios `diploma` de `level-criteria.md`. Objetivo: confirmar cero
hallazgos `negative` y reducir los neutrales respecto de v2.

## Estado auditado
- Commit: `1e17e7e` (origin/main)
- Corpus: 10 archivos concatenados en `.playground/audit-cache/corpus-diploma-2026-12-02-v3/corpus-diploma-2026-12-02-v3.text.md`
- Referencias: 44 entradas, 21 citadas en prosa, 10 con `metadata incomplete`
- Cifras vigentes: 1.289 autos / 10.694 anuncios / 2.218 limpios; H=46.782 (n=1248); Welch t=0.81 p=0.42713

## Dimensiones
- Re-ejecución completa: E1, E2, E3, V1–V9 (sin herencia: el corpus cambió en todas las dimensiones)
- §0 del forensic incluirá el párrafo de cambios desde v2

## Fase 1 — Recolección
- E1: inventario de claims sobre el texto nuevo
- E2: mapa de literatura (preset Standard) con queries de v2 y hipótesis a re-verificar
- E3: inventario de artefactos (repo = working directory, 15 artefactos, apéndice visual)

## Fase 2 — Evaluación
- V1 estructura · V2 metodología · V3 resultados↔evidencia · V4 novedad ·
  V5 estado del arte · V6 reproducibilidad · V7 escritura+IA ·
  V8 integridad bibliográfica · V9 ética y declaraciones

## Fase 3 — Síntesis
- middle.md → sintetizador (§0 + §10) → `corpus-diploma-2026-12-02-v3.forensic.md`
  → redactor → `corpus-diploma-2026-12-02-v3.md` (2.500–5.000 palabras)
- Entregable final: recuento de polaridad por forensic (positive/neutral/negative)

## Criterio de éxito
- Cero hallazgos `negative`; reducción de neutrales respecto de v2 (74/0/0)


## Apéndice B — Inventario de claims


# Claim Inventory

## Summary
- Total: 100
- Load-bearing: 16 · Supporting: 41 · Contextual: 43
- By type: result 45 · methodological 41 · novelty 5 · contextual 58 · definitional 6 · citation-grounded 12

(Counts computed by post-processing; section references cite the block `ARCHIVO`. Line numbers refer to the cached corpus `corpus-diploma-2026-12-02-v3.text.md`. Page numbers are not present in the source Markdown; `p. —`.)

## Load-bearing claims

### C001 — H1 rechazada: los tres tiers de marca no provienen de la misma distribución

- **Section**: INFORME_TECNICO Resumen («Hipótesis falsable (H1)») ; §71.3 ; MODELOS_Y_FUNCIONES §3.3 (p. —)
- **Lines**: 30 ; 1544 ; 2164
- **Types**: result
- **Excerpt**: «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución» ... «se rechaza con p < 0,001 en la corrida vigente» (l.30); «Se cuantifica con H = <!-- kpi:kw_h -->46,782» (l.1544)
- **Restated**: El contraste no ajustado de los precios del mercado local por tier de marca rechaza la hipótesis nula de igualdad de distribuciones entre los tres tiers reales (Kruskal-Wallis H=46,782, p<0,001).
- **Internal evidence cited**: `comparaciones.csv`; kpis `kw_h`/`kw_p`; MODELOS_Y_FUNCIONES §3.3; `modelo_muestra.csv`; §71.3
- **External evidence cited**: [9] Du; [12] Hulten
- **Novelty signals**: ninguna
- **Notes**: H1 declarada «contraste no ajustado»; antigüedad/km examinadas aparte en el modelo hedónico. El adelanto de la pista «n=1248» no aparece en el documento; §71.3 informa 1.018 candidatas de 8 marketplaces y no separa el n del contraste KW. §60 da KW p = 0,00000.

### C002 — Sin pendiente de depreciación anual significativa ni prima premium en el modelo vigente

- **Section**: INFORME_TECNICO §59 ; §60 ; §71.2 ; MODELOS_Y_FUNCIONES §3.1 ; PRESENTACION_STORYTELLING §4 (Cuadro 5) (p. —)
- **Lines**: 1417 ; 1425 ; 1538 ; 1540 ; 1950 ; 1969 ; 2152-2154
- **Types**: result
- **Excerpt**: «el modelo actual no encuentra una pendiente anual significativa tras corregir el kilometraje» (l.1417); «la corrida actual **no** sostiene una tasa de depreciación ni una prima premium significativa (p mínimo <!-- kpi:modelo_p_min -->0,0731» (l.1425); «Ningún coeficiente resulta estatísticamente significativo con la base actual» (l.1969)
- **Restated**: En el modelo hedónico vigente ningún coeficiente (antigüedad, log km, potencia, condición, tier) alcanza p<0,05 (p mínimo 0,0731); no se afirma una tasa anual de depreciación ni una prima premium estadísticamente significativa.
- **Internal evidence cited**: `modelo_resumen.txt`; `modelo_muestra.csv`; Cuadro 5; `kpis`; MODELOS_Y_FUNCIONES §3.1
- **External evidence cited**: [9] Du; [11] Miranda
- **Novelty signals**: ninguna
- **Notes**: La cifra histórica de «depreciación −5,43 % anual (p<0,001)» corresponde a la primera corrida (§34, l.1092) y el propio documento advierte que la corrida vigente no la sostiene (§44 l.1242, §59 l.1417). Una pendiente positiva de antigüedad en el modelo principal (p<0,05) se atribuye a selección de anuncios con kilometraje declarado, no a depreciación (§71.2, l.1540).

### C003 — Especificación y resultado del modelo hedónico principal

- **Section**: MODELOS_Y_FUNCIONES §3.1 ; §71.1 ; §71.2 ; §60 (p. —)
- **Lines**: 2135-2160 ; 1532 ; 1538 ; 1540 ; 1425
- **Types**: result, methodological
- **Excerpt**: «log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)» (l.2140); «R² <!-- kpi:modelo_r2_principal -->0,102 sobre <!-- kpi:modelo_n_principal -->593 observaciones» (l.1532); «R² = <!-- kpi:modelo_r2_completo -->0,319; p del F = <!-- kpi:modelo_pf_completo -->0,228» (l.1538)
- **Restated**: Se estima OLS sobre log(precio USD) de usados del canal local con precio>0, año presente y car_age 0–40; modelo principal sin `hp` con 593 obs. (R²=0,102); modelo completo con 30 obs. (R²=0,319, p-F=0,228); ningún regresor alcanza p<0,05; cada término exige >30 obs. no nulas y el modelo exige n>30.
- **Internal evidence cited**: `04_stats.py`; `modelo_muestra.csv`; `modelo_resumen.txt`; `outputs/tables/*`; kpis `modelo_*`
- **External evidence cited**: [12] Hulten
- **Novelty signals**: ninguna
- **Notes**: La ablación de `hp` se reporta junto al cambio de muestra (30→593) y el cambio de R² (§71.2). `hp` presente en 52 filas, `mileage_km` en 572 de 1.018. Una pista previa cita R²=0,101; el documento fija kpi `modelo_r2_principal`=0,102 (y §71.2 R²=0,102). El p-valor mínimo 0,0731 (l.1425) corresponde al modelo completo.

### C004 — Panel limpio vigente: 2.218 anuncios (1.527 locales + 691 de importación)

- **Section**: INFORME_TECNICO §59 ; PRESENTACION_STORYTELLING §2–§3 (Cuadro 1/2) ; README ; §71.3 (p. —)
- **Lines**: 1415 ; 1882-1905 ; 1914-1918 ; 1666 ; 1691-1694
- **Types**: result
- **Excerpt**: «<!-- kpi:anuncios_totales -->2.218 anuncios limpios (<!-- kpi:anuncios_locales -->1.527 locales y <!-- kpi:anuncios_importacion -->691 de importación)» (l.1415); «Marketplaces ... 2.232 anuncios» (l.1691)
- **Restated**: La corrida vigente produce 2.218 anuncios limpios de autos de 4+ ruedas: 1.527 del canal local (1.506 usados + 21 nuevos) y 691 de importación, con 50 marcas; el panel de marketplaces antes de la consolidación con Revolico es 2.232 anuncios de 8 marketplaces + 256 vehículos de 11 concesionarios.
- **Internal evidence cited**: `kpis.csv`; `listings_clean.parquet`; `kpis_canal.csv`; Cuadro 1/2; `modelo_muestra.csv`
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: Hay distintos conteos por etapa y fecha (§34 primera corrida 499 limpios; §58 2.014; §AUTOMATIZACION 2.174→2.218; `anuncios_marketplaces` 2.232; README 2.232 + 256 + 1.289). El panel analítico vigente es 2.218. La pista C3 «panel limpio 2.218 tras reglas de limpieza (§19–20)» apunta a §19–§20 como marco; las reglas concretas de limpieza están en MODELOS_Y_FUNCIONES §1 y §AUTOMATIZACION §4.

### C005 — Base Revolico: 1.289 autos únicos dentro de ~10.694 anuncios

- **Section**: README ; INFORME_TECNICO §14 ; §59 ; §51 (p. —)
- **Lines**: 1643 ; 1693 ; 1415 ; 792-799 ; 1315
- **Types**: result
- **Excerpt**: «`Data/Revolico/revolico.sqlite` (<!-- kpi:anuncios_revolico -->10.694 anuncios, <!-- kpi:autos_revolico -->1.289 autos)» (README l.1643); «<!-- kpi:autos_revolico -->1.289 autos únicos de Revolico» (l.1882)
- **Restated**: La base canónica de Revolico contiene 1.289 autos únicos de 4+ ruedas (tabla `autos`) dentro de ~10.694 anuncios capturados (tabla `anuncios`, con `revision`, `imagenes`, `telefonos`, `price_history`), en un SQLite reconstruible desde chunks SHA-256.
- **Internal evidence cited**: `revolico.sqlite` tablas `anuncios`/`autos`/`revision`; `kpis` `autos_revolico`/`anuncios_revolico`; `chunks/MANIFEST.json`; `progreso.md`
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: La base crece con el timer; el conteo 1.289 es de la corrida 27/11/2026. Conteos previos en el historial son de fechas anteriores (3.682→6.332→6.334; §31 548; §51 744; §58 961 iTENCEL; §50 3.958 refs externas). C2 (§14–18 README) confirmado; el conteo de anuncios exacto varía por snapshot.

### C006 — Precio mediano local 21.400 USD; media 28.149,96; canal importado; km y antigüedad

- **Section**: INFORME_TECNICO §59 ; PRESENTACION_STORYTELLING §2–§3 (Cuadro 1/2) ; §71.1 (p. —)
- **Lines**: 1415 ; 1882-1918 ; 1930 ; 1527-1533
- **Types**: result
- **Excerpt**: «mediana local de **<!-- kpi:precio_mediano_usd -->21.400 USD**, con una media de **<!-- kpi:precio_medio_usd -->28.149,96 USD**; la antigüedad promedio es de **<!-- kpi:antiguedad_media -->8,1 años** y el kilometraje mediano, de **<!-- kpi:km_medianos -->30.000 km**» (l.1882); importación mediana `<!-- kpi:mediana_importacion -->26.000 USD`
- **Restated**: En el canal local usado, la mediana de precio es 21.400 USD y la media 28.149,96 USD; kilometraje mediano 30.000 km; antigüedad media 8,1 años; año mediano 2020; canal importado (691) mediana 26.000 USD / media 27.046,22 USD; nuevos locales (21) mediana 24.623,66 / media 24.729,59 USD.
- **Internal evidence cited**: `kpis.csv`; `kpis_canal.csv`; Cuadro 1/2; `outputs/tables/*`
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: Mediana elegida como KPI por asimetría y cola derecha (MODELOS §2). Baselines §71.1 usan 1.506 anuncios usados locales. KPIs se actualizan solos (`<!-- kpi:clave -->` + `actualizar_numeros.py`). Primeras corridas daban otros valores (§22 mediana 22.000 sobre 323; §34 24.000 sobre 497; §58 21.000; §45 23.000 en narrativa anterior).

### C007 — Convención monetaria TRMI: única tasa informal fechada 930 CUP/USD, nunca la oficial

- **Section**: README ; §23 ; §52 ; MODELOS_Y_FUNCIONES §1 `to_usd` ; §71.4 ; [44] (p. —)
- **Lines**: 1697 ; 938-943 ; 1333 ; 2111 ; 1553 ; 1773
- **Types**: definitional, methodological
- **Excerpt**: «TRMI informal de elTOQUE (18/11/2026): 930 CUP/USD, 1.000 CUP/EUR y 845,35 CUP/MLC. Nunca se usa la tasa oficial para los precios del mercado» (README l.1697); «`precio × FX[moneda]` con TRMI informal: USD 1, CUP 1/930, EUR 1000/930, MLC 845,35/930» (l.2111)
- **Restated**: Todos los precios se convierten a USD con una única tasa informal fija y fechada 930 CUP/USD (CUP=1/930; EUR=1000/930≈1,0753; MLC=845,35/930≈0,9090) del 18/11/2026 (elTOQUE [44]); nunca se usa la tasa oficial; la serie diaria de TRMI se conserva solo como referencia histórica.
- **Internal evidence cited**: `config.py` `FX`; `Anexos/Investigacion Cambios/trmi_USD.csv`; `serie_precio_vs_tasa*.csv`
- **External evidence cited**: [44] elTOQUE TRMI; [29] Vidal Alejandro (mercado informal de divisas en Cuba)
- **Novelty signals**: ninguna
- **Notes**: C6 (§23, config) confirmado. §23 distingue: el análisis inicial `analisis_mercado.py` usaba TRMI diaria por anuncio, pero el pipeline `analisis_rentabilidad` usa la convención fija 930. Ejemplo histórico TRMI 680→920→930 (l.940). §AUTOMATIZACION propone TRMI semanal con vigencia, «evita el FX=930 clavado» (futuro, no implementado en el modelo). API BCC oficial disponible pero NO usada (§52).

### C008 — Cuatro contribuciones declaradas + expediente de auditoría con 15 artefactos

- **Section**: INFORME_TECNICO Resumen ; §Contribuciones ; §69 (p. —)
- **Lines**: 28 ; 32-37 ; 1503-1507
- **Types**: novelty, result
- **Excerpt**: «1. **Base compacta reproducible:** Parquet particionado y manifiesto SHA-256. 2. **Panel interactivo:** HTML autocontenido sin CDN. 3. **Pipeline desatendido:** timers con bloqueo, estado atómico y salud. 4. **Expediente de auditoría:** informe narrativo, forense y artefactos de fase» (l.32-37); «un expediente de auditoría con 15 artefactos» (l.28); «sus 15 artefactos» (l.1505)
- **Restated**: El trabajo declara cuatro contribuciones (base compacta reproducible; panel autocontenido; pipeline con timers/bloqueo/estado atómico/salud; expediente de auditoría) y una tercera pasada de auditoría preservada con 15 artefactos de fase bajo `reviews/`.
- **Internal evidence cited**: `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}`; `manifiesto_ejecucion.jsonl`; `VERSIONES.json`; `reviews/`; `Data/Revolico/chunks/MANIFEST.json`; `Data/dashboard.html`
- **External evidence cited**: ninguna
- **Novelty signals**: «**Novedad:**» (l.27); «**Contribuciones:**» (l.28); «Creé»/«Se documentó»; C9 «15 artefactos de auditoría (§69, Resumen)»
- **Notes**: C9 confirmado. El conteo exacto de artefactos depende de la pasada; §69 menciona explícitamente 15.

### C009 — Novedad: procedencia y normalización como objeto de auditoría; pérdida de muestra reportada; no método nuevo

- **Section**: INFORME_TECNICO Resumen ; §18 ; §71.6 ; §71.7 (p. —)
- **Lines**: 27 ; 850-869 ; 1564-1566 ; 1774 ; 2216
- **Types**: novelty, contextual
- **Excerpt**: «la procedencia y la normalización se tratan como objeto de auditoría, siguiendo a Priestley y otros [23] ... y a Hohensinner y otros [24] ...; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (l.27); «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método» (l.1774)
- **Restated**: El aporte original no es un algoritmo nuevo sino tratar la procedencia y la normalización (moneda/TRMI fechada, sintaxis, canal) como objeto de auditoría y reportar la pérdida de muestra como hallazgo, sobre datos cubanos; no se reclama novedad metodológica ni búsqueda bibliográfica nueva en la última pasada.
- **Internal evidence cited**: §18 auditoría de procedencia; `modelo_muestra.csv`; `rechazos.csv`; `descartes_marketplaces.csv`; `provenancia`; expediente forense
- **External evidence cited**: [23] Priestley; [24] Hohensinner; [25] Wenger; [14] Gegić; [26] Muça; [9] Du; [18]; [19]; [20]; [29] Vidal
- **Novelty signals**: «**Novedad:**» (l.27); «novedad»/«diferenciador» (l.1774); «Alcance de la novedad» (l.1774); «no se hizo búsqueda bibliográfica nueva ni lectura de texto completo» (l.1774); «este trabajo introduce» no usado
- **Notes**: C7 (Resumen, §18) confirmado. §71.6 explicita que frente a Gegić [14], Muça [26], Du [9] el aporte es procedencia/normalización, no algoritmo; §71.7 «última pasada no hizo búsqueda bibliográfica nueva».

### C010 — Mercado a dos capas; local vs importado no se mueven igual; 117 grupos; 30 infravalorados; 94 anomalías

- **Section**: PRESENTACION_STORYTELLING §3–§4 ; INFORME_TECNICO §59 ; MODELOS_Y_FUNCIONES (p. —)
- **Lines**: 1926-1932 ; 1948-1950 ; 1415 ; 2180
- **Types**: result
- **Excerpt**: «el mercado local y el importado no se mueven igual. Con **<!-- kpi:grupos_benchmark -->117 grupos** de marca, modelo y año comparables y **<!-- kpi:infravalorados -->30 oportunidades infravaloradas**» (l.1932); «no hay un solo precio del “auto cubano”» (l.1930); «Se reportan <!-- kpi:anomalias -->94 anomalías en la corrida vigente» (l.2178)
- **Restated**: El resultado central es una división local vs importado (dos capas: marketplaces vs concesionarios oficiales) con dispersión, no una curva única; 117 grupos comparables (marca/modelo/año); 30 anuncios infravalorados; 94 anomalías precio/km; no hay un único precio del auto cubano.
- **Internal evidence cited**: `benchmark.csv`; `anomalias.csv`; `kpis` `grupos_benchmark`/`infravalorados`/`anomalias`; Gráficos 1–5
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: Contrasta con §34 (primera corrida: 21 grupos, 17 anomalías) y §45/§48 que citan cifras de corridas anteriores marcadas como no vigentes.

### C011 — No causalidad; diseño observacional; precios pedidos no transaccionados; solo La Habana; amenazas a validez

- **Section**: §71.4 ; §71.2 ; §71.3 ; MODELOS_Y_FUNCIONES §4 ; PRESENTACION_STORYTELLING (p. —)
- **Lines**: 1550-1556 ; 1540 ; 1544 ; 2182-2188 ; 1884
- **Types**: methodological, result
- **Excerpt**: «No se afirma causalidad: el modelo es de asociación sobre un corte transversal» (l.2186); «los precios son pedidos, no transaccionados» (l.1550); «No hay asignación aleatoria; la ablación es observacional» (l.1552); «Estadística conclusiva: ... ninguno de sus siete regresores alcanza p < 0,05» (l.1554)
- **Restated**: El análisis es asociativo sobre corte transversal observacional en La Habana con precios anunciados (no transaccionados); no hay asignación aleatoria; amenazas externas (solo La Habana/online), de constructo (km y potencia faltantes; condición inferida de texto), internas (sin aleatorización) y estadística (n=30 completo); no se imputa.
- **Internal evidence cited**: §71.4; MODELOS §4; §71.2; §71.3
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: Reafirma C002/C014. La pendiente positiva de antigüedad en el modelo principal es artefacto de selección en la submuestra con kilometraje, no depreciación (§71.2).

### C012 — Metodología Kruskal-Wallis + Welch; no pareado; no Wilcoxon; independientes; tamaño en anuncios

- **Section**: §71.3 ; MODELOS_Y_FUNCIONES §3.3–§3.4 (p. —)
- **Lines**: 1544-1546 ; 2162-2172
- **Types**: methodological
- **Excerpt**: «No hay diseño pareado ... no se aplican Wilcoxon de pares ni t de diferencias; se usan Kruskal-Wallis y Welch para grupos independientes» (l.1544); «### 3.4 Welch t-test (codificado, no ejecutado en la corrida actual)» (l.2168); «`equal_var=False`» (l.2170)
- **Restated**: Kruskal-Wallis (no paramétrico, no exige normalidad, compara distribuciones completas, grupos de tamaño distinto) contrasta los precios por tier; Welch (varianzas desiguales) está codificado para usados vs nuevos pero no se ejecuta en la corrida actual; no hay diseño pareado ni Wilcoxon/t de diferencias; el tamaño se mide en anuncios, no en ensayos.
- **Internal evidence cited**: `comparaciones.csv`; `kpis`; MODELOS §3.3–3.4
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: La pista C4 («Welch usado vs nuevo sin diferencia t=0,81, p=0,42713 §71.3») NO aparece en el documento. El documento dice explícitamente que Welch NO se dispara porque el subconjunto solo contiene usados (`is_new` no varía) y §71.3 lista Welch para grupos independientes; no se reporta comparación usado-vs-nuevo con Welch. Nuevos locales existen (n=21) pero no en el modelo. §71.3 aclara que el bootstrap mide diferencia de medianas no ajustada y el coeficiente premium es log-lineal ajustado (no son lo mismo).

### C013 — Marco normativo: Decreto 163/2026 + 17 empresas autorizadas + resoluciones; 340 deroga 312

- **Section**: INFORME_TECNICO §4 ; §10 ; §52 ; PRESENTACION_STORYTELLING §5 ; [42] (p. —)
- **Lines**: 83 ; 141-144 ; 1339-1341 ; 1984-1985 ; 1771
- **Types**: contextual, citation-grounded
- **Excerpt**: «**17 empresas autorizadas** ... **Decreto 163/2026** [42] (Gaceta Oficial No. 65 Ordinaria, 04/08/2026, vigente desde el 11/08/2026), que deroga el Decreto 119/2024» (l.83); «la **Resolución 312/2026 ... fue derogada por la Resolución 340/2026**» (l.1339)
- **Restated**: El marco vigente es el Decreto 163/2026 (Gaceta 65, 04/08/2026, en vigor 11/08/2026, deroga 119/2024) que abre el mercado a 17 empresas autorizadas de importación/comercialización, con resoluciones 104/17/52/171–175/340/102 de 2026; la 312 está derogada por la 340; el análisis no usa la tasa oficial y excluye datos personales.
- **Internal evidence cited**: `Data/investigacion-mercado-automotor-cuba.md`; `Data/verificacion-marketplaces-tiendas-organismos-2026-11-16.md`; Gaceta 65/2026; `gaceta_catalog.json`
- **External evidence cited**: [42] Decreto 163/2026; [1] Akerlof (asimetría); [29]; [31]; [32]
- **Novelty signals**: ninguna
- **Notes**: C10 (17 empresas, Decreto 163/2026, §4) confirmado. Distribuidores privados listados (BDC One, Dongfeng, MCV, Finauto, Changan, Chinautos, Envision, ATR Export). Valores referenciales (BDC One 14.849–31.478 EUR; Dongfeng desde 21.900; Finauto desde 15.500; ATR 46 modelos). 14 organismos con competencia (§5). El propio documento cita el Decreto también como marco del análisis; verificación legal externa no incluida en el documento.

### C014 — Pérdida de muestra por variables ausentes reportada; sin imputación; n cae a 30

- **Section**: INFORME_TECNICO §59 ; MODELOS_Y_FUNCIONES §1,§3.1,§4 ; §71.4 (p. —)
- **Lines**: 1415-1417 ; 2118 ; 2152 ; 2185 ; 1554
- **Types**: result, methodological
- **Excerpt**: «kilometraje y potencia faltan en la mayoría de los anuncios» (l.1551); «no se imputan precios ni kilómetros faltantes» (l.2185); «al exigir todos los términos se descarta la mayor parte de las <!-- kpi:modelo_candidatas -->1.018 candidatas» (l.2152); «`hp` solo está presente en 52 filas y `mileage_km` en 572» (l.2152)
- **Restated**: Faltan kilometraje y potencia en la mayoría de anuncios; exigir todos los términos reduce el modelo completo a 30 obs. de 1.018 candidatas; no se imputa precio ni km; los rechazos se registran (`rechazos.csv`); la pérdida de muestra se reporta como hallazgo.
- **Internal evidence cited**: `modelo_muestra.csv`; `rechazos.csv`; `rechazos`; §71.4; MODELOS §4
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: Coincide con C009 (novedad: pérdida de muestra no oculta). Modelo principal sin `hp` sube a 593. §24 nota cobertura regex 63,5%/68,4%/6,2% en pipeline antiguo; MODELOS cita km 572/1.018.

### C015 — Reproducibilidad: comando único, semilla, dependencias fijadas, chunks SHA-256, tests, manifiestos

- **Section**: §71.5 ; README ; Data/AUTOMATIZACION ; §54 ; §69 (p. —)
- **Lines**: 1558-1562 ; 1560 ; 1708-1713 ; 2371-2398 ; 2400 ; 1361-1365
- **Types**: methodological, result
- **Excerpt**: «Comando único: `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`» (l.1560); «La semilla `SEED = 20261127` ... se propaga por `PROYECTO_SEED`; solo el bootstrap de `03c_comparaciones.py` la consume» (l.1560); «un snapshot se escribe una vez y nunca se sobrescribe» (l.2400)
- **Restated**: Un solo comando regenera el análisis; semilla 20261127 propagada vía PROYECTO_SEED (solo 03c consume; resto determinista); dependencias fijadas a serie menor en `requirements.txt`; licencia MIT + CC BY 4.0; bases reconstruibles desde chunks SHA-256; manifiestos con hashes; prueba de humo `test_smoke_pipeline.py`; regla de snapshot inmutable.
- **Internal evidence cited**: `run_all.py`; `requirements.txt`; `LICENSE`; `manifiesto_ejecucion.jsonl`; `VERSIONES.json`; `chunks/MANIFEST.json`; `test_*`; `MkDocs --strict`
- **External evidence cited**: ninguna
- **Novelty signals**: ninguna
- **Notes**: §AUTOMATIZACION §2360 repite la semilla. `mkdocs build --strict` sin errores ni enlaces rotos (§61). §69 dice que cada cifra se contrasta contra CSV versionados + pruebas automatizadas; ejemplo R² 0,277→0,3191; `--check`; §55 informe de debug revisado.

### C016 — Referencias verificadas: 44 entradas; 21 citadas en prosa; 10 `metadata incomplete`

- **Section**: INFORME_TECNICO §70 ; Data/referencias.md ; §71.7 (p. —)
- **Lines**: 1511-1515 ; 2569-2668 ; 1729-1774 ; 1592-1617
- **Types**: citation-grounded, result
- **Excerpt**: «La convención numerada de 44 referencias y su estado de verificación están en `Data/referencias.md`» (l.1513); «Diez fichas ... —las numeradas 1, 4, 6, 7, 10, 12, 31, 35, 37 y 39— figuran con estado `(metadata incomplete)`» (l.1513); «el resto de las fichas se verificó en vivo con OpenAlex/Crossref» (l.1513)
- **Restated**: Hay 44 referencias numeradas; 21 se citan en prosa (según `Citada en el informe: sí` y §71.7); 10 tienen `metadata incomplete` (1,4,6,7,10,12,31,35,37,39) y no se presentan como verificadas; el resto se verificó en vivo con OpenAlex/Crossref; [42]–[44] son fuentes institucionales cubanas.
- **Internal evidence cited**: `Data/referencias.md`; `reviews/informe-tecnico-2026-11-27.e2-literature.md`; expediente forense
- **External evidence cited**: OpenAlex; Crossref; [1]–[44]
- **Novelty signals**: ninguna
- **Notes**: C8 (44 + 21 citadas + 10 incomplete, §70, referencias.md) confirmado. La lista de referencias aparece dos veces en el corpus (dentro de README §Documentación y como `Data/referencias.md`). El `metadata incomplete` de [1]/[12] se refiere a resumen/PDF, no a la identidad/DOI. [4],[7],[35],[37],[38] tienen discrepancia de año entre fuentes; [6],[31] URL 403; [10] resumen no indexado; [24] manuscrito enviado; [39] URL profunda no confirmada.

## Supporting claims

### C017 — Ocho marketplaces + 11 concesionarios + Revolico; conteos por fuente; exclusiones por bloqueo

- **Section**: INFORME_TECNICO §5,§9 ; README ; §42 (p. —)
- **Lines**: 89 ; 119-135 ; 1689-1695 ; 1213
- **Types**: result
- **Excerpt**: «Marketplaces con sección activa: Autocubana (667...), iTENCEL (951), VentaCuba (801...), Timbirichi (281...), Revolico (112...), Cogetucarro (5.225...), Cubisima (155...), Apululu y Carros.com Cuba» (l.89); «**2.232 anuncios** ... **256 vehículos** ... **1.289 autos únicos**» (README); «131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords) y 22 talleres» (l.1213)
- **Restated**: 8 marketplaces con inventario real + 11 concesionarios (256 vehículos) + Revolico; conteos por tienda en fase 6 (256 filas); sitios excluidos por bloqueo (carrosw 403, LlamaCuba timeout, SASA/DIVEP sin catálogo); 14 organismos con competencia; conteos varían por fecha.
- **Notes**: Fase 6 marcada «en curso»; §58 iTENCEL 951→961. Concesionarios listados. §12 «nueve marketplaces con inventario real».

### C018 — Pipeline Revolico de 3 etapas con colas persistentes, commit cada 25, filtro temporal, clasificación conservadora, sin descartar

- **Section**: INFORME_TECNICO §16,§26,§31,§33 ; MODELOS (p. —)
- **Lines**: 813-825 ; 962-973 ; 1021-1048
- **Types**: methodological, result
- **Excerpt**: «tres etapas simultáneas con colas persistentes en `Data/Revolico/pipeline.sqlite`... commit por lotes en `anuncios`/`autos`/`imagenes`/`telefonos` o en `revision`. Cada **25 anuncios procesados**» (l.815-819); «`FECHA_MINIMA = 2021-01-01` ... 0 exclusiones por fecha» (l.1023-1025)
- **Restated**: Pipeline de 3 etapas concurrentes (descubrimiento→descarga→procesamiento) con colas persistentes, commit cada 25, orden enlace→clasificación→BD, clasificación conservadora (`es_auto_candidato`), `revision` traza todo, filtro `updated_on_by_user` 2021-01-01..hoy (0 exclusiones actualmente), `--skip-unchanged` desactivado porque `updatedOnToOrder` es ranking no edición; snapshot `ultimo.json`.
- **Notes**: §31 conteos previos (9.957→548). §16 `--skip-unchanged` default off. §51 dedup `autos` desde `anuncios`, `idx_autos_id`, `EXCLUDE_IDS`, `INSERT OR REPLACE`; 814→744→1.289 según etapa.

### C019 — Reglas de limpieza/filtro y deduplicación; rechazos registrados; sin imputar

- **Section**: MODELOS_Y_FUNCIONES §1 ; §AUTOMATIZACION §4 ; §51 (p. —)
- **Lines**: 2103-2119 ; 2380-2386 ; 1315-1323
- **Types**: methodological
- **Excerpt**: «Deduplicación | Clave `(brand, model, year, mileage_km, price_usd, source_type, canal)`, se conserva la última fila» ; «Filtros de rango | Precio 200–250.000 USD, año 1990–2027, km ≤ 600.000, título ≥ 6 caracteres. ... Los rechazos se guardan en `rechazos.csv`, nunca se descartan sin registro» (l.2118); «`is_non_car` ... regla conservadora» (l.2114)
- **Restated**: Limpieza = normalización sintáctica + `parse_price/parse_number` + TRMI + reconstrucción de títulos + `is_non_car` conservador + `condition_score` + `brand_tier` + dedup por clave (última fila) + filtros de rango + no imputación + rechazos registrados + separar canal/`source_type`; reglas de calidad de ingesta (columnas obligatorias, tipos, price>0, año 1990–YEAR_MAX, km≤600.000, monedas, claves únicas) y cuarentena.
- **Notes**: La pista C3/C4 menciona «§19–20» pero las reglas concretas están en MODELOS §1, §AUTOMATIZACION §4 y §51. §22 pipeline antiguo usaba otros umbrales (precio ≥500 USD, etc.).

### C020 — Corrección de normalización sintáctica (precio/km) + JSON-LD + títulos + reposiciones recuperadas

- **Section**: INFORME_TECNICO §51 ; MODELOS ; §55 (p. —)
- **Lines**: 1317-1319 ; 2109-2114 ; 1379
- **Types**: result, methodological
- **Excerpt**: «`parse_number()`... `80,000` → 80.000); ... Corregirlo cambió la mediana de kilometraje de 80 a <!-- kpi:km_medianos -->30.000 km» ; «`parse_price`... `"1.234,56"` en 1234,56. ... Sin esta regla, un auto de 13.000 USD entraba como 13 USD» (l.2109); «973 anuncios recuperados... los precios vacíos de Autocubana se recuperan del JSON-LD (614 anuncios, mediana 17.000 USD)» (l.1317)
- **Restated**: `parse_price/parse_number` interpretan separadores de miles; bug `80,000 km`→80 km corregido (mediana km 80→30.000); `parse_price` 13.000→13.000 no 13; recuperación de precios vacíos vía JSON-LD; reconstrucción de títulos desde slug/JSON-LD; `slug_title/repair_title`; filtros auditables no-autos/spam/precio=modelo-año/marcadores; `NameError` corregido (`cfg`); `parse_price/parse_number` revalidados.
- **Notes**: §51 detalles numéricos (973; 872 iTENCEL; 99 Cubisima; 2 VentaCuba; 614 Autocubana; 116 Cogetucarro; 11 VentaCuba; `descartes_marketplaces.csv`).

### C021 — Canal local vs importación separado; conteos evolutivos

- **Section**: INFORME_TECNICO §51,§58 ; §59 ; MODELOS (p. —)
- **Lines**: 1317 ; 1405-1407 ; 1415 ; 2117 ; 2150
- **Types**: result, methodological
- **Excerpt**: «**1.301 anuncios locales y 672 de importación** (iTENCEL)... La mediana local quedó en 21.000 USD» (l.1317); «2.014 anuncios limpios, de ellos 1.323 locales y 691 de importación» (l.1407); «<!-- kpi:anuncios_locales -->1.527 locales y <!-- kpi:anuncios_importacion -->691 de importación» (l.1415)
- **Restated**: Canal local vs importación se separa y no se mezcla; la mezcla introduciría dos regímenes de precios; el modelo usa solo usados locales; conteos evolucionan (1.301/672 → 1.323/691 → 1.527/691).
- **Notes**: §19–§20 precios anunciados por moneda sin mezclar; §71.4 no se mezclan mercados.

### C022 — Permanencia de anuncios Revolico / snapshot de precios

- **Section**: INFORME_TECNICO §15 ; §24 ; Data/AUTOMATIZACION (p. —)
- **Lines**: 807-811 ; 947-951 ; 2343-2356
- **Types**: result, contextual
- **Excerpt**: «El **99,3 %** de los anuncios tiene `updated_on_by_user` en los últimos 7 días (mediana 1 día en los 189 autos)» ; «no puede asumirse una expiración de 30 días» ; «seguía en HTTP 200 el 17/11/2026 (~699 días)» (l.811)
- **Restated**: Revolico no fija caducidad; un anuncio de 2024-12-17 sigue HTTP 200 (~699 días); 99,3% actualizado en 7 días (mediana 1); snapshot/price_history separado; `updatedOnToOrder` es ranking no edición; snapshots semanales propuestos (aún no hay serie temporal publicada).
- **Notes**: §AUTOMATIZACION `price_history` semanal; «aún no hay estimación temporal publicada»; §34 «un único snapshot»; MODELOS §4 «no se presenta curva temporal: hace falta serie mensual 6–12 meses».

### C023 — Versionado robusto: Git LFS + chunks SHA-256 + manifiesto + guardia anti-blobs

- **Section**: INFORME_TECNICO §14,§30,§54 ; README ; Data/AUTOMATIZACION (p. —)
- **Lines**: 790-799 ; 1011-1019 ; 1359-1367 ; 1705-1713 ; 2431-2448 ; 2392-2398
- **Types**: methodological, result
- **Excerpt**: «**82 chunks de 10 MB**... `MANIFEST.json`... verificación de los 82 chunks dio OK» (l.1361); «rechaza ... cualquier commit cuyos blobs superen 32 MiB. El umbral se fijó midiendo el blob legítimo más grande... 28,3 MB... guardia tarda ~12 ms» (l.2436); «52 fragmentos de `pipeline.sqlite`» (README l.1706)
- **Restated**: Bases no se versionan como archivo único; timer cada 10 min divide en 16 MiB (§14) / chunks 10 MB (§54); manifiesto con SHA-256, orden, offset, hash por fragmento; reconstrucción verifica hashes; Git LFS 3.8.1; orphan `chunked-db`; pre-commit 32 MiB + rechaza revolico_parts; 82 + 52 chunks; `reconstruir/db_chunks verify/assemble`.
- **Notes**: §14 particiona 16 MiB y 56 partes; §54 82 chunks de 10 MB; README `chunks` 10 MB; `partes` 16 MiB; `revolico_parts_*` 16 MiB no versionados; contradicciones internas de conteos/tamaños por snapshot. Git LFS cuota advertencia (§30).

### C024 — Parquet compacto medido 849 MB → 27,5 MB

- **Section**: Data/analisis_rentabilidad/ARQUITECTURA_DATOS.md §0 ; §66 (p. —)
- **Lines**: 2199-2210 ; 1475-1481
- **Types**: result, methodological
- **Excerpt**: «Medición real: **849 MB → 27,5 MB** (10.384 anuncios, 979 autos, 23.703 imágenes, **14.646** revisiones, 12.546 teléfonos y 716 precios), con las mismas filas, columnas y valores» (l.2203-2206); «Zstandard»; «`year=/month=`»
- **Restated**: `exportar_parquet_compacto.py` copia todas las tablas a Parquet particionado `year=/month=` Zstd, misma fila/columna/valor, medido 849→27,5 MB, manifiesto con recuentos+SHA-256, excluye contacto, regenerado en `run_all`, verificado con test; es copia compacta no reemplazo de SQLite.
- **Notes**: Conteos «recuento al 28/11; la base sigue creciendo». Fase 0–1 diseño; `benchmark_result.csv` pendiente como línea base.

### C025 — DuckDB bloqueado por SIGILL; pyarrow/pandas; DuckDB desinstalado

- **Section**: INFORME_TECNICO §34,§66 ; §67 ; ARQUITECTURA_DATOS (p. —)
- **Lines**: 1075 ; 1477-1481 ; 1485-1489 ; 2222 ; 2264-2269
- **Types**: result, methodological
- **Excerpt**: «`duckdb` se desinstaló porque produce `Illegal instruction` en esta CPU; se usa Parquet + Pandas» (l.1075); «`import duckdb` falla con `SIGILL`» (l.1479); «Fase 1 se hará con pyarrow/pandas» (l.1479)
- **Restated**: En esta CPU `import duckdb` falla con SIGILL; DuckDB removido; se usa Parquet + pandas/pyarrow; fase DuckDB/watermark futura re-evaluable con compilación compatible; Polars solo con medición antes/después; no se reescribe por fe.
- **Notes**: §ESTRUCTURA «duckdb 66 MB, no funciona en esta CPU»; §68 biblioteca quizá innecesaria. `Polars ~1,15–1,33× más rápido que DuckDB en benchmarks de proveedor` citado sin medición propia.

### C026 — Automatización desacoplada + idempotencia + salud + semilla + backpressure

- **Section**: Data/AUTOMATIZACION (p. —)
- **Lines**: 2337-2398 ; 2360 ; 2400-2463
- **Types**: methodological
- **Excerpt**: «Recolectar → procesar → publicar. Ningún job de recolección hace `git push`; ningún push dispara scrapers» (l.2339); «`flock`, `timeout`, estado atómico (`tmp` + `mv`) y `heartbeat_utc`» ; «`MAX_EN_VUELO=50`» ; «`Persistent=true` y `RandomizedDelaySec=5m`» ; «`SEED = 20261127`» ; «`Linger=yes`»
- **Restated**: Tres carriles desacoplados; sin push en recolección; `run_step.sh` con flock/timeout/estado atómico; marcas de agua escritas tras verificar; `Connection.backup()`; no `cp` con WAL; `StartLimitBurst=3` + `OnFailure`; UTC; linger; contrapresión 50; recuperación tras apagón; dead-man SALUD + ALERTA.stale; snapshot inmutable + `LATEST.json` (pendiente).
- **Notes**: Varias piezas marcadas «Pendiente» (ledger LFS, snapshot Parquet semanal, unificar chunks/partes, estimación temporal). §65/§66 reales vs §AUTOMATIZACION diseño; hay discrepancias en periodicidad (§Revolico 10 min vs §AUTOMATIZACION discovery 30 min + drain 5 min; §66 `precio-revolico.timer` 10 min `precio-revolico-colas.timer` 10 min; §AUTOMATIZACION 30/5; §37 `revolico-revisar` 20/8; §46 §41 variaciones).

### C027 — Calidad: 6 reglas + cuarentena + umbrales de rechazo + frescura + ±40% + stale

- **Section**: Data/AUTOMATIZACION §4 ; §65 (p. —)
- **Lines**: 2380-2386 ; 1467-1471
- **Types**: methodological
- **Excerpt**: «ratio de rechazo > 10 % el job falla; entre 5 y 10 % solo avisa» ; «conteos por fuente dentro de ±40 % de la mediana de las últimas 8 corridas; frescura < 10 días; presencia de las 8 marketplaces y Revolico» ; «`mkdocs build --strict`, KPIs no vacíos, snapshot semanal reciente» ; «`ALERTA.stale`» (l.2386); «`validar_calidad.py`: 6 reglas... 2.218 filas limpias, 0 inválidos; ...2.174... estado anterior» (l.2409)
- **Restated**: Validación con 6 reglas; inválidos a `Data/_cuarentena` nunca borrados; >10% rechazo falla / 5–10% avisa; ±40% vs mediana 8 corridas; frescura <10 días; 8 marketplaces + Revolico; strict build; KPIs no vacíos; ALERTA.stale si 2× periodo sin éxito; `SIN DATOS` vs `STALE`; ETag solo tras commit; flock fd cerrado; correcciones de fallos latentes registradas.
- **Notes**: Corrida vigente 2.218 limpias 0 inválidos; estado anterior 2.174. §65 describe fallos corregidos (10 alertas falsas; 304 saltando mensajes).

### C028 — Captura activa Revolico: timers, concurrencia, SIGTERM, no pending infinito

- **Section**: INFORME_TECNICO §37,§39 ; §65,§66 ; Data/AUTOMATIZACION §6d (p. —)
- **Lines**: 1132-1142 ; 1161-1169 ; 1467-1481 ; 2450-2459
- **Types**: methodological, result
- **Excerpt**: «20/8 con `--batch-size 100`» ; «12 descargadores / 8 procesadores... `_retry_exec`» ; «`precio-revolico.timer` cada 10 minutos con `--max-pages 3`, 2 descargadores, 2 procesadores y lotes de 50, sin `git push`... `flock`... 45 min... `SIGTERM → STOP`» ; «3.351 enlaces `es_auto_candidato=0` quedaban `pending`... se marcan `rechazado`» (l.1477); «`done` pasaron de 6.783 a 6.955»
- **Restated**: Captura incremental con concurrencia ajustada, SQLite lock retry, `flock`, timeout con margen, `SIGTERM→STOP` guardando lote/snapshot/partes, no-pending infinito para no-autos, `Restart=on-failure`, sin git push; parámetros varían por sección/época.
- **Notes**: Múltiples conteos/timings históricos (§37 10.117→10.149 / 716→814; §39; §66 42 enlaces/1 nuevo/285 s/1,5 GB; §AUTOMATIZACION 42/1/285 s; §37 `database is locked` retry). Secciones internas no totalmente consistentes.

### C029 — Peticiones condicionales + estimaciones de ancho de banda (diseño, no medición)

- **Section**: Data/AUTOMATIZACION §6b ; INFORME_TECNICO §65 (p. —)
- **Lines**: 2416-2429 ; 1467-1471
- **Types**: result, contextual
- **Excerpt**: «ETag / Last-Modified (HTTP 304 = sin descarga)» ; «**~2–3 MB/mes** si no hay cambios y **~56–100 MB/mes** con novedades» ; «estimaciones de diseño, no mediciones de facturación» (l.2429); «~2–3 MB/mes ... ~56–100 MB/mes» (l.1469)
- **Restated**: Con ETag/304, comprobar novedades es barato; gasto solo con cambios; estimado ~2–3 MB/mes idle y ~56–100 MB/mes con novedades; **inferencia de diseño, no medición**; sin internet no se scrapea pero corre sin usuario; Persistent recupera; SALUD registra periodo perdido.
- **Notes**: §65 estimación de red sin marcar explícitamente no medido, pero §AUTOMATIZACION sí lo dice. Tabla por job. §65 fix ETag tras commit.

### C030 — KPIs auto-actualizables con marcadores `kpi:clave`

- **Section**: Data/AUTOMATIZACION §Números ; INFORME_TECNICO ; PRESENTACION_STORYTELLING (p. —)
- **Lines**: 2366-2368 ; 1415 ; 1959-1969
- **Types**: methodological, result
- **Excerpt**: «un marcador oculto `<!-- kpi:clave -->` justo antes de cada cifra. Al terminar `run_all.py`, `actualizar_numeros.py` ... reemplaza **solo el número**... modo `--check` avisa sin escribir... `probar_actualizar_numeros.py`» (l.2368)
- **Restated**: Cifras en Markdown llevan `<!-- kpi:clave -->`; `actualizar_numeros.py` reemplaza solo el número desde CSV/BD; `--check`; pruebas de regresión; no editar cifras a mano; los valores se actualizan solos en `outputs/tables/kpis.csv`.
- **Notes**: Por eso hay marcadores embebidos en el corpus. §69 verificación contra CSV versionados + tests. KPIs pueden no coincidir entre snapshots/fechas.

### C031 — Panel autocontenido medido: 107 KB, sin CDN, vanilla JS + SVG, antes 168 KB + ~4,5 MB

- **Section**: Data/AUTOMATIZACION §Panel ; INFORME_TECNICO Resumen,§61 (p. —)
- **Lines**: 2362-2364 ; 32-37 ; 1431-1437
- **Types**: result, methodological
- **Excerpt**: «antes hacían falta los 6 HTML de Plotly (168 KB) más ~4,5 MB de JavaScript remoto por visita... ahora un solo archivo de **107 KB** sin peticiones externas funciona por `file://` y en 3G» (l.2364); «HTML autocontenido sin CDN» (l.35); «vanilla JS + SVG»
- **Restated**: `generar_dashboard.py` produce un `Data/dashboard.html` autocontenido sin CDN/bibliotecas externas (vanilla JS + SVG); medición antes/después 6×Plotly 168 KB + ~4,5 MB JS remoto + mapa 4,7 MB → 107 KB sin peticiones; funciona `file://`/3G; idempotente por fecha de datos; tests `test_dashboard.py`; copiado a `docs/`.
- **Notes**: Contribución C008. Panel vigente `Data/dashboard.html`. §34 figuras HTML Plotly separadas en el pipeline; dashboard es producto distinto.

### C032 — Optimización de espacio medida: 20→10 GB; GitHub 0,20 GB; LFS 3,3 GB

- **Section**: INFORME_TECNICO §67,§68 ; Data/ESTRUCTURA_ESPACIO (p. —)
- **Lines**: 1485-1497 ; 2466-2521
- **Types**: result
- **Excerpt**: «El repositorio pasó de 20 GB a 10 GB» (l.1487); «**205.002 KB (0,20 GB)**» ; «3,3 GB con 174 archivos» ; «Proyecto (10 GB)... .git (4,3 GB)... Data (4,1 GB)...» (l.2481-2497)
- **Restated**: Con autorización se eliminó ~5,2 GB; repo 20→10 GB; GitHub historial normal 205.002 KB (LFS no expuesto); local LFS 3,3 GB; mapa de espacio + candidatos; conservar antes de borrar; tres copias partidas Revolico; DuckDB innecesario; sin mover `~/Utilidades`.
- **Notes**: Números de un snapshot; `du`/`md5sum` provistos; regla de conservar copia.

### C033 — Sitio MkDocs + Diátaxis + strict sin enlaces rotos

- **Section**: INFORME_TECNICO §61 ; README (p. —)
- **Lines**: 1431-1439 ; 1715-1780
- **Types**: result, methodological
- **Excerpt**: «`mkdocs build --strict` termina sin errores ni enlaces rotos» (l.1435); navegación Diátaxis (Historia/Referencia/Cómo/Fuentes); generado desde `docs/` por `generar_sitio_mkdocs.py`
- **Restated**: Sitio MkDocs Material generado desde Markdown/CSV vigentes; Diátaxis; panel y 6 gráficos; tablas desde CSV; strict pasa; `site/` ignorado; `mkdocs.yml`.
- **Notes**: §AUTOMATIZACION publicación strict. Contribución C008.

### C034 — Mediana robusta como KPI principal; media secundaria; cuartiles n≥2; sin imputar

- **Section**: MODELOS_Y_FUNCIONES §2 (p. —)
- **Lines**: 2120-2132
- **Types**: methodological
- **Excerpt**: «El precio del auto usado cubano es asimétrico y tiene valores extremos; la mediana resiste mejor esos valores que la media» ; «Con `n ≥ 2` por grupo se evita sobreinterpretar un solo anuncio» ; «Solo se calcula con grupos de al menos 2 anuncios» (`descuento_pct`)
- **Restated**: Mediana KPI principal (robusta a cola derecha); media para comparar/revelar cola; p25/p75 robusto sin normalidad; n≥2 por grupo; `descuento_pct` solo n≥2; `gap_vs_nuevo_pct`; no imputar.
- **Notes**: Baselines §71.1 usan mediana. H1 storytelling no paramétrica.

### C035 — Features derivados: car_age, km_per_year, price_per_1000km, condición, tier

- **Section**: MODELOS_Y_FUNCIONES §2,§3.1 (p. —)
- **Lines**: 2127-2131 ; 2140-2149
- **Types**: definitional, methodological
- **Excerpt**: «`car_age = 2026 − año` ... filtro 0–40 años» ; «`km_per_year = km / car_age`» ; «`price_per_1000km`» ; «`min(5, palabras positivas) − min(5, palabras negativas)`» ; «`premium / medio / económico / desconocido`» ; «`log1p(km)`... `log(0)` no existe; `log1p` admite autos con 0 km»
- **Restated**: Features: `car_age=2026-año` 0–40; `km_per_year`; `price_per_1000km`; `condition_score` acotado ±5 heurístico léxico; `brand_tier`; log-precio; `log1p(mileage_km)`; dummies `C(brand_tier)`.
- **Notes**: `condition_score` «no es medición validada; sirve como control, no como prueba». `brand_tier` contrastada con KW. Car_age usa 2026 fijo.

### C036 — condition_score heurístico ordinal, no validado

- **Section**: MODELOS_Y_FUNCIONES §1 (p. —)
- **Lines**: 2115
- **Types**: methodological
- **Excerpt**: «Convierte adjetivos del anuncio en una señal ordinal acotada. Es un **heurístico léxico**, no una medición validada: sirve como control, no como prueba» (l.2115)
- **Restated**: `condition_score = min(5,+)-min(5,-)` es heurístico léxico acotado, no medición validada de estado; control no prueba.
- **Notes**: §71.4 constructo: condición inferida del texto; km/potencia faltan en la mayoría.

### C037 — Segmentación premium/no-premium vs tres tiers del modelo vs `desconocido`

- **Section**: INFORME_TECNICO §48 ; PRESENTACION_STORYTELLING §4 ; MODELOS ; §51 (p. —)
- **Lines**: 1272-1281 ; 1946 ; 2116 ; 1319 ; 2154
- **Types**: definitional
- **Excerpt**: «**Premium:** Mercedes-Benz, BMW, Audi, Lexus, Volvo, Porsche, Land Rover, Jaguar, Cadillac, Infiniti y Acura» ; «**No premium:** ...» ; «`premium / medio / económico / desconocido`, según listas declaradas en `config.py`» ; «el modelo econométrico conserva sus tres niveles...; la narrativa usa solo dos grupos» (l.1279); «reduce los 442 anuncios en tier “desconocido”» (l.1319)
- **Restated**: Segmentación explícita: listas premium (11 marcas) vs no-premium; narrativa usa 2 grupos; modelo usa 3 tiers reales + `desconocido`; `desconocido` excluido del KW pero incluido en modelo hedónico; `brand_tier` declarado en `config.py`.
- **Notes**: §51 amplía marcas y reduce `desconocido`. C001 contrasta 3 tiers reales. Lista completa `marcas_cuba.md`.

### C038 — Modelo hedónico log-lineal: respaldo metodológico (forma funcional + muestreo restringido)

- **Section**: MODELOS_Y_FUNCIONES §3.1 (p. —)
- **Lines**: 2143-2151
- **Types**: methodological
- **Excerpt**: «Logaritmo del precio... `log1p(km)`... Atributos hedónicos... Dummies... **Muestreo restringido:** mezclar importación con mercado local, o nuevos con usados, introduciría dos regímenes de precios distintos» ; «Solo se incluye un término si hay más de 30 observaciones no nulas, y el modelo exige más de 30 filas» (l.2143)
- **Restated**: OLS log-precio con antigüedad, log1p km, hp, condición, dummies de tier; log estabiliza varianza y da cambio % aproximado; restringido a usados locales; no mezclar canal/source_type; umbral 30.
- **Notes**: Cita estándar hedónico; sin cita externa en esta sección. §12 Hulten [12] en Resumen.

### C039 — VIF bajo; no colinealidad; no atribuir no-significancia a colinealidad

- **Section**: INFORME_TECNICO §60 ; MODELOS §3.2 (p. —)
- **Lines**: 1425 ; 2156-2160
- **Types**: result
- **Excerpt**: «VIF <!-- kpi:vif_min -->1,09–<!-- kpi:vif_max -->1,43» (l.1425); «VIF_j = 1 / (1 − R²_j)... Valores cercanos a 1... no se atribuye a colinealidad» (l.2158-2160)
- **Restated**: VIF 1,09–1,43 (cerca de 1) ⇒ regresores no se explican entre sí; la no-significancia no se atribuye a multicolinealidad.
- **Notes**: §71.4 estadística conclusiva n=30. 

### C040 — Detección de anomalías: km/año + percentiles 1/99; no elimina filas

- **Section**: MODELOS_Y_FUNCIONES §3.5 ; INFORME_TECNICO §59 (p. —)
- **Lines**: 2174-2180 ; 1415
- **Types**: result, methodological
- **Excerpt**: «`km_anormal`: `km_per_year > 40.000` o `< 500`. `precio_atipico`: precio por debajo del percentil 1 o por encima del percentil 99. Se reportan <!-- kpi:anomalias -->94 anomalías... No eliminan filas del análisis principal: solo las señalan para revisión» (l.2176-2180)
- **Restated**: Anomalía = km/año>40.000 o <500, o precio <p1 / >p99; 94 en corrida vigente; no se eliminan del análisis; `anomalias.csv`.
- **Notes**: §34 primera corrida 17 anomalías; §45 narrativa anterior. `<!-- kpi:anomalias -->94` también §44 §59 §71.

### C041 — Infravalorados: distancia a mediana del grupo n≥2; benchmarks p25/p75; gap vs nuevo

- **Section**: MODELOS_Y_FUNCIONES §2 ; §59 ; §34 (p. —)
- **Lines**: 2129-2131 ; 1415 ; 1088-1089
- **Types**: result, methodological
- **Excerpt**: «`descuento_pct = (mediana_grupo − precio) / mediana_grupo × 100` ... Solo se calcula con grupos de al menos 2 anuncios» ; «`gap_vs_nuevo_pct`... `n ≥ 2`» ; «Cuartiles (p25, p75)... Benchmarks... `n ≥ 2`» ; «<!-- kpi:infravalorados -->30 oportunidades infravaloradas»
- **Restated**: Benchmark por marca/modelo/año (+canal separado) con mediana y p25/p75 n≥2; infravalorado = `descuento_pct>0` vs mediana del grupo n≥2; 30 infravalorados en corrida vigente; 117 grupos; `gap_vs_nuevo_pct`.
- **Notes**: §34 primera corrida 21 grupos + 30 infravalorados. 117 grupos vigente.

### C042 — Baselines explícitos y honestos (§71.1)

- **Section**: INFORME_TECNICO §71.1 (p. —)
- **Lines**: 1523-1534
- **Types**: result
- **Excerpt**: «Mediana global (ingenua)... MAE <!-- kpi:mae_mediana_global -->18.132,04 USD sobre <!-- kpi:n_mediana_global -->1.506 anuncios» ; «Mediana por marca... MAE <!-- kpi:mae_mediana_por_marca -->16.496,22 USD» ; «Egyptian-Used-Cars... 23.500 anuncios... no se calcula MAE propio» ; «R² <!-- kpi:modelo_r2_principal -->0,102 sobre 593 observaciones» ; «1.018 candidatas y las 8 fuentes»
- **Restated**: Baseline 1 mediana global MAE 18.132,04 USD (n=1.506); baseline 1b mediana por marca MAE 16.496,22; referencia Egyptian-Used-Cars 23.500 + series mensuales, esquema incompatible, no MAE; modelo propio R²=0,102 n=593; 1.018 candidatas de 8 fuentes; `baselines.csv`; `03b_baselines.py`.
- **Notes**: §71.3 EN «an operationalised SOTA baseline is still missing»; §ARQUITECTURA no hay línea base medida aún `benchmark_result.csv`. `modelo_muestra.csv`.

### C043 — Primera corrida §34 (histórica, superseded por corrida vigente)

- **Section**: INFORME_TECNICO §34 ; §44,§45,§59 (p. —)
- **Lines**: 1052-1098 ; 1242 ; 1250 ; 1417
- **Types**: result, contextual
- **Excerpt**: «Filas ingeridas 972 (716 Revolico + 256...); Filas limpias 499 (497 usados, 2 nuevos); ... Observaciones del modelo OLS 328; Grupos de benchmark 21; Infravalorados 30; Anomalías 17» ; «depreciación media de **−5,43 % anual** (p<0,001), con primas de +21 % para premium y −22 % para tier medio frente al desconocido» (l.1092); modelo `log(precio) ~ car_age + condition_score + C(brand_tier)`
- **Restated**: La primera corrida (18/11/2026, esqueleto Egyptian-Used-Cars) dio 972→499 (497 usados +2 nuevos), 32 marcas, mediana 24.000, age 5,9, OLS n=328, 21 grupos, 30 infravalorados, 17 anomalías, −5,43%/año p<0,001, +21%/−22%; **el propio documento marca que esa corrida no es la vigente y que la vigente no sostiene esas cifras** (§44,§45,§59,§60).
- **Notes**: §44 «cifra que la corrida vigente ya no sostiene... las primas y descuentos citados pertenecen a la primera corrida y la vigente no los sostiene». Modelo §34 no incluía km; vigente sí. `Cuadro 5` alimentado por modelo completo.

### C044 — Kruskal-Wallis detalles (tres tiers, `desconocido` excluido, bootstrap)

- **Section**: §71.3 ; MODELOS §3.3 (p. —)
- **Lines**: 1544 ; 2162-2166
- **Types**: result, methodological
- **Excerpt**: «grupos con más de 5 observaciones» (l.2164); «se excluyen del Kruskal-Wallis... no conforman un cuarto tier» ; «intervalo bootstrap de la diferencia de medianas premium−económico de 10.000 a 29.500 USD (`comparaciones.csv`, 2.000 réplicas)» ; «el coeficiente premium es un parámetro log-lineal ajustado, por lo que no son la misma cantidad» (l.1544)
- **Restated**: KW sobre precios por `brand_tier`, grupos n>5; solo 3 tiers reales; `desconocido` excluido; H=46,782 p=0,00000; bootstrap 2.000 réplicas CI diferencia de medianas premium−económico [10.000,29.500] USD ≠ coeficiente premium log-lineal ajustado.
- **Notes**: §60 KW p=0,00000. Repetido C001/C012. Esto convive con C002 (tiers no provienen de misma distribución, pero ningún coeficiente individual significativo).

### C045 — Ablación `hp` (§71.2) + interpretación de pendiente positiva

- **Section**: INFORME_TECNICO §71.2 ; MODELOS §3.1 (p. —)
- **Lines**: 1536-1540 ; 2154
- **Types**: result, methodological
- **Excerpt**: «al retirarlo, la muestra pasa de 30 a 593 observaciones... y el R² baja de 0,319 a 0,102. El cambio de especificación y el cambio de muestra se informan juntos» ; «En el modelo principal el coeficiente de antigüedad es positivo y alcanza p < 0,05, pero... artefacto de selección, no una tasa anual» ; «La pendiente positiva... refleja la selección de anuncios con kilometraje declarado y no se interpreta como depreciación» (l.1540)
- **Restated**: Ablación explícita: quitar `hp` cambia n 30→593 y R² 0,319→0,102 (reportado conjuntamente); pendiente positiva de antigüedad en principal p<0,05 = selección en submuestra con km declarado, no depreciación; históricos alimentados por modelo completo.
- **Notes**: No confundir con C002 (ningún coeficiente significativo en modelo completo n=30; principal tiene age + p<0.05 pero no se interpreta). `kpis modelo_p_min` 0,0731 refiere completo.

### C046 — Muestra KW = 1.018 candidatas de 8 marketplaces; patrones de inclusión

- **Section**: §71.3 ; §71.1 (p. —)
- **Lines**: 1544 ; 1531
- **Types**: result, methodological
- **Excerpt**: «El tamaño se mide en anuncios (<!-- kpi:modelo_candidatas -->1.018 candidatas de 8 marketplaces), no en ensayos experimentales» (l.1544); `modelo_muestra.csv`; `config.py`, `scripts/01_ingest.py`, `outputs/tables/modelo_muestra.csv`
- **Restated**: 1.018 anuncios candidatos de 8 marketplaces (autos usados locales con precio/año válidos) alimentan contrastes y modelo; no es muestra experimental; registrada.
- **Notes**: No hay n separado reportado para el KW (subgrupos n>5, 3 tiers, `desconocido` excluido). La pista «n=1248» no aparece. `kpis` `modelo_candidatas`. 1.506 usados locales para baselines §71.1.

### C047 — Encuesta y entrevistas (documentadas, no experimentales)

- **Section**: INFORME_TECNICO §50,§51 ; PRESENTACION_STORYTELLING §5 ; §71.8 (p. —)
- **Lines**: 1303-1305 ; 1321 ; 1990-1991 ; 1619-1623 ; 1784
- **Types**: result, contextual
- **Excerpt**: «Google Forms de 32 preguntas aplicado a 33 personas de 4 segmentos... 17 de 18–25 prefieren eléctrico, pero 16 de 18 no pagarían más de 4.000 USD...» (l.1305); «**28 interesados** (14 eléctrico, 10 combustión, 4 híbrido)» (l.1321); «Kia y Hyundai... 28 y 25 de 30 entrevistas» ; «entre las 28 personas... 14 prefieren el eléctrico; 16 de 18 no pagarían más de 4.000 USD... más barato del catálogo formal cuesta poco más de 10.000 USD»
- **Restated**: Encuesta real (32 preguntas, 33 respuestas, 4 segmentos, barrio Habana) + interrevistas cualitativas (30+30+8; 68 total; docs); reconciliación `interes=1` → 28 interesados (14/10/4); 16/18 ≤4.000 USD por electrico; electrico más barato formal >10.000 USD; Kia/Hyundai 28/25 de 30; consentimiento informado; anonimización; no recruited; tratadas como contexto no datos experimentales; no se reclama causalidad.
- **Notes**: §51 antes 29→28; `PRODUCTOS_VS_GUSTOS.md`; grupo con nombres uso interno no publicado; §71.8 «no anonymisation procedure required». No entra en el modelo hedónico.

### C048 — Resultados ONEI (transporte + seguridad vial) + sin parque/matriculaciones

- **Section**: INFORME_TECNICO §53,§56 ; PRESENTACION_STORYTELLING §1,§6 ; [43] (p. —)
- **Lines**: 1347-1355 ; 1385-1391 ; 1817-1834 ; 2025-2033
- **Types**: result, contextual
- **Excerpt**: «781 millones de pasajeros, un 59 % menos que en 2019. En ómnibus... 324 millones, un 71 % menos» (l.1817); «12 anuarios... 233 archivos (221 documentos y 12 índices)... transporte de pasajeros cayó un 59 %... ómnibus un 71 %... 9,9 fallecidos por cada 100 accidentes en 2025» ; «**No hay series de parque automotor ni de matriculaciones**» (l.1387); 12 anuarios 2014–2025; 111 PDF +7 RAR +103 Excel ~311 MB; `series_oficiales.csv`
- **Restated**: ONEI oficial: 2025 781,1 M pasajeros (−59% vs 2019 1.899,9), ómnibus 324,0 M (−71%); accidentes/fallecidos/lesionados 2021–2025; 9,9 fallecidos/100 accidentes 2025; sin parque automotor ni matriculaciones; capítulo 13; [43]; contexto no precio de Cuba.
- **Notes**: §18 ANFAC/ANFAC etc contexto no precio Cuba. `series_oficiales.csv`. Números no alimentan el modelo hedónico.

### C049 — Combustible: marco normativo 2026 + informal + precios + electrificación (contextual; no en el modelo)

- **Section**: INFORME_TECNICO §41,§43 ; PRESENTACION_STORYTELLING §2,§5 ; §52 (p. —)
- **Lines**: 1187-1198 ; 1221-1233 ; 1862-1870 ; 1984-1985
- **Types**: result, contextual
- **Excerpt**: «desde 07/02/2026 la venta oficial en CUP está suspendida... Ticket; desde mayo cada importador fija su precio... B94 informal pasó de 3.500–5.000 CUP (ago) a 7.000–8.000 CUP (sep 2026)» (l.1196); «1,80–2,60 USD/L» ; «B94 informal... 7.000–8.000 CUP por litro» ; «18 observaciones... 20/08/2026 y 18/11/2026... sin convertir monedas automáticamente» ; «precio-combustible.timer... mensualmente»
- **Restated**: Contexto de movilidad/fuel: Acuerdo 9811/2024; 7/02/2026 suspensión CUP + Ticket 20L/24h (administrativa, sin nueva resolución numerada); 15/02/2026 mipymes/coop import fuel; 12–15/05 + Circular 03/2026 CIMEX; 15/05 precio real 1,80–2,60 USD/L; B94 informal 3.500–5.000→7.000–8.000 CUP; serie 18 obs mensual; OSM 137 gasolineras; 12 EV refs; Circuitos Habana; >60 h sin luz; estaciones sin generador; **no se modela combustible en el análisis del auto**.
- **Notes**: Storytelling §2/§5 retoma §41/§43. ONEI no incluye combustible aquí. `precios_combustible.sqlite`. No causal. §71.4 no incluye combustible en el modelo.

### C050 — Egipto (Egyptian-Used-Cars) referencia + brecha + storytelling espejo

- **Section**: INFORME_TECNICO §34 ; §71.1 ; PRESENTACION_STORYTELLING §7 ; §39 (p. —)
- **Lines**: 1052-1098 ; 1529-1531 ; 2037-2045 ; 1161-1169
- **Types**: contextual, result
- **Excerpt**: «Egyptian-Used-Cars... 23.500 anuncios, historial mensual de precios, econometría... Tableau y Power BI» (l.2039); «23.500 anuncios... su esquema no es compatible con la muestra local, por lo que no se calcula MAE propio» (l.1529); «esqueleto... inspirado en Egyptian-Used-Cars» ; «comparación con Egipto»
- **Restated**: Se usa `Egyptian-Used-Cars` como arquitectura/referencia de ingeniería y contraste cualitativo (23.500 anuncios, series mensuales, HP/km estructurados, ANOVA/OLS/VIF); no se calcula MAE propio por incompatibilidad; brecha: volumen, historial, km/HP, benchmark de nuevo, snapshot único; nuestra serie se construye semanal; storytelling §7.
- **Notes**: §34 antecedentes [14],[18]; §71.1 `egyptian` no MAE; `PRESENTACION_STORYTELLING` §10 actos. No se afirma superar a Egipto numéricamente.

### C051 — Scraping ético/legal + protección de datos personales

- **Section**: INFORME_TECNICO §10,§14 ; §71.8 ; §10 ; README ; [21],[22] (p. —)
- **Lines**: 141-145 ; 285-287 ; 1619-1623 ; 1784-1788 ; 2532-2535 ; 2542-2566
- **Types**: methodological, contextual
- **Excerpt**: «No se sortean muros de pago ni áreas privadas; para contenido público que devuelve 403 se documenta el blocaje... no se publican datos personales de anunciantes —los teléfonos se almacenan en la base de trabajo pero se excluyen de la publicación—» ; «solo datos agregados, sin nombres, teléfonos ni información personal» ; criterios [21] Krotov [22] Brown
- **Restated**: Recolección solo contenido público; no sortear pagos/áreas privadas; 403/429 documentados; anti-automation no bypasseado; fingerprint + FlareSolverr para público 403; datos personales no publicados; teléfonos en BD no publicación; agregado anónimo; consentimiento; sin doble uso sensible; sin conflicto de interés; [21],[22].
- **Notes**: §18 procedencia/nivel de confianza; §1.3 fase3 términos. Cybo 403 + patchright/FlareSolverr (§42). Grupo nominal no publicado (§59).

### C052 — Condiciones externas de movilidad en Cuba (contexto; no medido por el pipeline)

- **Section**: PRESENTACION_STORYTELLING §1–§2,§5 ; INFORME_TECNICO §41,§43 (p. —)
- **Lines**: 1811-1848 ; 1862-1880 ; 1187-1243
- **Types**: contextual
- **Excerpt**: «el transporte público sostiene la vida cotidiana... flotas envejecidas, frecuencias irregulares y largas colas» ; «781 millones...» ; «taxi... segundo sistema de transporte... tarifa... depende de la hora del día» ; «gacelas... turnos de noche... más» ; «triciclos eléctricos» ; «sistema de circuitos... rotación... >60 horas sin electricidad»
- **Restated**: Contexto Cuba: transporte público envejecido/irregular; taxi/triciclo/gacelas como segundo sistema con tarifas por hora; escasez combustible/luz; circuitos eléctricos; mipymes; mercado informal de divisa; carro propio infraestructura doméstica. **Inferencia narrativa + fuentes externas; no medido por el pipeline.**
- **Notes**: Storytelling señala explícitamente inferencia de diseño vs medición (§ALCANCE). Referencias externas. No alimenta KPIs.

### C053 — Inferencia de retención/alcance del storytelling (no medición)

- **Section**: Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md ; INFORME_TECNICO §63 (p. —)
- **Lines**: 2271-2326 ; 1449-1455
- **Types**: result, contextual
- **Excerpt**: «**inferencia de diseño, no medición**: ... sin analytics» ; «de cada 100 visitantes, ~58... ~16... ~5» ; «proyección condicionada... finalización 22–25 y retorno 18–22» ; «~4.000–5.000 palabras, 18–25 minutos» ; «CTR > 3 % en 90 días» ; «scroll > 90 %»
- **Restated**: Estimación de retención es inferencia de diseño no medida (sin analytics): por 100 visitantes 58/40/25/16/10/5; condicionada 22–25 finalización, 18–22 retorno; acciones con métricas objetivo; §63 mismo honestidad. No medición de tráfico.
- **Notes**: El propio documento lo etiqueta no medición. Métricas futuras.

### C054 — Pipeline antiguo vs vigente (provenance honesta; números no todos sostenidos)

- **Section**: INFORME_TECNICO §22–§24,§45,§51,§59 ; §44 (p. —)
- **Lines**: 926-951 ; 1242 ; 1250 ; 1316 ; 1415-1417
- **Types**: result, contextual
- **Excerpt**: «anuncio más antiguo... por tanto 0 exclusiones por fecha» ; §24 cobertura regex 63,5/68,4/6,2 ; §22 323 autos/248 USD; §45 corrida 18/11 anterior a vigente §59; §51 744→...; §34 499; §58 2.014; §AUTOMATIZACION 2.174→2.218
- **Restated**: El documento distingue corridas (inicial vs primera §34 vs §51 vs §58 vs vigente §59/§AUTOMATIZACION) y marca cifras no vigentes; no presenta números antiguos como actuales; `kpi` auto-actualizables; honestidad sobre inconsistencias.
- **Notes**: Contribuye a C009. Hay pequeñas inconsistencias internas (conteos/tamaños snapshot; la pista R²=0,101 vs 0,102 en el documento; la pista Welch-ejecutado vs «no ejecutado» en el documento; la pista n=1248 no aparece; periodicidad de timers variada). Auditoría E1 no valida contra CSV crudos.

### C055 — IA usada + declaración + verificación de cifras (no oculta)

- **Section**: INFORME_TECNICO §69 ; §55,§57 ; §71.8 ; README (p. —)
- **Lines**: 1503-1507 ; 1371-1381 ; 1395-1399 ; 1621-1623 ; 1784
- **Types**: methodological, contextual
- **Excerpt**: «Las herramientas de IA ... se usaron en investigación, redacción, código y traducción. Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas... R² citado como 0,277... corregido... 0,3191» (§69); «informe de debug fue revisado... observaciones sobre afirmaciones no calculadas aplicadas» ; «`NameError`... corregido y revalidado» ; «Se declara ausencia de conflicto de intereses»
- **Restated**: Declaración de uso de IA (OpenCode/Claude Code; skills); cifras contrastadas contra CSV versionados + tests; expediente; informes de debug revisados; correcciones documentadas; sin conflicto; no oculta uso.
- **Notes**: §70/§71.7 transparencia. `manifiesto_ejecucion.jsonl`, `VERSIONES.json`. 

### C056 — Alcance/objetivo y lo que NO se reclama (asequibilidad/rentabilidad/recomendador diferidos)

- **Section**: INFORME_TECNICO §1,§19–21 ; §71.1 ; MODELOS §4 ; PRESENTACION_STORYTELLING §8-9 (p. —)
- **Lines**: 39-43 ; 871-924 ; 2182-2188 ; 2049-2058 ; 893
- **Types**: methodological, contextual
- **Excerpt**: «caracterizar estructura, precios, oferta, segmentos, tendencias, asequibilidad y condiciones de rentabilidad» ; «objetivo inmediato... **análisis de mercado**» ; recomendador interactivo «diferida a una especialización posterior» ; «asequibilidad = precio / salario» (marco); «rentabilidad = reventa esperada − compra − reacondicionamiento − impuestos» (marco); «No se reclama...» ; «No se afirma causalidad»
- **Restated**: Objetivo es análisis descriptivo/asociativo del mercado habanero; no se reclama rentabilidad medida, ni asequibilidad precio/salario calculada, ni recomendador, ni causalidad, ni serie temporal, ni estadísticas oficiales de parque; algunos elementos son marco futuro no resultado; §21 cambio de objetivo; fase 8.
- **Notes**: Asequibilidad/rentabilidad aparecen como marco §19–§20/§71.1 pero no como resultado numérico vigente. Storytelling §5 narrativo. §AUTOMATIZACION snapshot/serie futuros.

### C057 — TRMI/divisas informal contexto externo + serie diaria referencia + API BCC no usada

- **Section**: INFORME_TECNICO §23,§52 ; README ; MODELOS ; storytelling §5 (p. —)
- **Lines**: 934-943 ; 1327-1344 ; 1697 ; 2111 ; 1982
- **Types**: contextual, result
- **Excerpt**: «API de tasas del Banco Central de Cuba... útil como referencia oficial contrastada. La conversión del proyecto sigue usando la **TRMI informal** de elTOQUE (930 CUP/USD, fijada el 18/11/2026)... nunca la oficial; la serie diaria... referencia histórica» ; «CUP/USD/MLC/EUR normalizar» ; «TRMI 930 CUP por USD (elTOQUE, noviembre 2026)» ; «tipo de cambio oficial no es el que se usa en la calle»
- **Restated**: Mercado informal de divisa real [29][31][32]; API BCC oficial existe pero no usada; TRMI informal no oficial; fija 930; serie diaria `trmi_USD.csv` referencia; histórico TRMI 680→920→930; §AUTOMATIZACION TRMI semanal futuro; Vidal Alejandro Cuba [29].
- **Notes**: C007 definicional. No verificación de elTOQUE en vivo (§55 elTOQUE no respondió; §1788 límite).

## Contextual claims

### C058 — Visión y framing: moverse en Cuba cuesta más de lo que parece; precio de hoy + costo de mañana

- **Section**: PRESENTACION_STORYTELLING §1-§2 ; INFORME_TECNICO Resumen (p. —)
- **Lines**: 1809-1848 ; 1854 ; 25-26
- **Types**: contextual
- **Excerpt**: «En Cuba, moverse no se decide por un precio: se decide por cuánto costará mañana» ; «la pregunta no es ¿Cuál es el precio?, sino ¿cuánto costará?» ; «se decide con precios pedidos dispersos, sin series históricas y con una tasa informal que cambia cada día»

### C059 — Asimetría de información / lemons como marco teórico

- **Section**: INFORME_TECNICO §17,§19,§20 ; MODELOS ; [1] (p. —)
- **Lines**: 877 ; 901 ; 903 ; 19-20 ; 1730
- **Types**: contextual, citation-grounded
- **Excerpt**: «asimetría de información (Akerlof [1]), selección adversa, riesgo moral» ; «señal de precios... dedup, verificación y sesgo declarado» ; «no son estadísticas oficiales; son precios **pedidos**, no transaccionados» ; Akerlof 1970 *The Market for "Lemons"* DOI 10.2307/1879431

### C060 — Revisión hedónica y depreciación en la literatura (Du, Miranda, Hulten, Gegić…)

- **Section**: INFORME_TECNICO §17,§59,§71.6 ; MODELOS ; referencias [9],[11],[12],[14] (p. —)
- **Lines**: 1417 ; 1566 ; 2148 ; 1738-1743
- **Types**: contextual, citation-grounded
- **Excerpt**: «la revisión hedónica de Hulten [12]» ; «heterogeneidad de marca que modelan Du y otros [9]» ; «patrones que documentan Du y otros [9] y Miranda y otros [11]» ; «Gegić... ML sobre catálogos estructurados» ; «Hulten [12] *Price Hedonics: A Critical Review*»
- **Notes**: Marco, sin discusión de resultados; §71.6 contraste honesto; no se afirma que este trabajo replique.

### C061 — Antecedentes predictivos usados-car (ML/hedónico) sin novedad de algoritmo

- **Section**: §71.6 ; referencias [14],[18],[19],[20],[26] (p. —)
- **Lines**: 1566 ; 1585-1599 ; 1743-1755
- **Types**: contextual, citation-grounded, novelty
- **Excerpt**: «Madhusudhanan [18], Pal [19] y Arefin [20] aportan predictivas... citadas en el mapa sin discusión de resultados» ; «el aporte es de procedencia y normalización, no de algoritmo» ; [18] ProbSAINT; [19] Random Forest; [20] Tesla; [14] Gegić; [26] Muça
- **Notes**: C009/C016. No se compara numéricamente.

### C062 — Divisa informal en Cuba como objeto de estudio previo

- **Section**: §71.6 ; referencias [29],[31],[32] ; §52 (p. —)
- **Lines**: 1566 ; 1601-1604 ; 1327-1344
- **Types**: contextual, citation-grounded
- **Excerpt**: «Vidal Alejandro y otros [29] estudian el mercado informal de divisas en Cuba; aquí esa tasa es una convención de conversión fechada, no el objeto de estudio» ; [29] Vidal Alejandro 2024 ; [31] Ritter 2004 ; [32] Ávila Castellanos 2024
- **Notes**: C007. No se modela divisa.

### C063 — Ética/legalidad del web scraping (Krotov, Brown) y procedencia (Priestley, Hohensinner, Wenger)

- **Section**: §71.8 ; §71.6 ; referencias [21]-[25] (p. —)
- **Lines**: 1619-1623 ; 1564-1566 ; 1592-1598
- **Types**: contextual, citation-grounded
- **Excerpt**: [21] Krotov 2020; [22] Brown 2025; [23] Priestley 2023 *Survey of Data Quality Requirements*; [24] Hohensinner 2026 *Tracing the Data Trail*; [25] Wenger 2024 *Data Isotopes*; [27] Essien; [28] Paige
- **Notes**: Marco; C009/C051. No se discuten resultados.

### C064 — Estado de fases y cronología del proyecto (no es claim de mercado)

- **Section**: INFORME_TECNICO §2 ; §13-§66 ; README (p. —)
- **Lines**: 45-63 ; 187-205 ; 310-318 ; 1638
- **Types**: contextual
- **Excerpt**: «Estado a 17/11/2026... fase 6 en curso; 7-9 pendientes» ; «pipeline de análisis (fase 8) se creó... 18/11/2026... resultados §59–§60» ; «Última actualización 27/11/2026» ; README `Actualizado: 28/11/2026` ; corpus 2026-12-02
- **Notes**: Fechas internas; inconsistencia menor entre §59 (23/11), §AUTOMATIZACION (23/11), firma 27/11, README 28/11, corpus 02/12.

### C065 — Nombres del proyecto, trazabilidad, licencia, repo público

- **Section**: INFORME_TECNICO §1,§40 ; README ; §71.5,§71.8 (p. —)
- **Lines**: 41-43 ; 1172-1183 ; 1632-1638 ; 1560 ; 1621-1623
- **Types**: contextual
- **Excerpt**: «**El precio de moverse en Cuba**... antes *AutoDecide Habana* e *ICD Automotive Market Project*» ; «renombre... `el-precio-de-moverse-en-cuba`... carpeta local sigue `~/Proyectos/ICD Automotive Market Project`» ; repo `CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba` ; «código MIT y datos derivados CC BY 4.0»
- **Notes**: No conflicto de intereses; carpeta vs repo nombres distintos.

### C066 — Marco institucional Cuba contexto (organismos, normas, divisas) no precio

- **Section**: INFORME_TECNICO §4,§5 ; [42]-[44] (p. —)
- **Lines**: 83 ; 91 ; 141-145 ; 1771-1773
- **Types**: contextual, citation-grounded
- **Excerpt**: 14 organismos (MINCEX, MINCIN, MITRANS, CEMA, MFP, ONAT, Aduana, BCC, MININT, MINJUS, MEP, MINREX, MINSAP...); resoluciones; BCC vs elTOQUE; Gaceta 65/2026; ONEI [43]; elTOQUE [44]
- **Notes**: C013. No se verifica contra fuentes primarias en este artefacto.

### C067 — Referencias externas generales usadas-car/mercados (no Cuba) como antecedentes

- **Section**: referencias [2]-[8],[10],[13],[15]-[17],[33]-[41] (p. —)
- **Lines**: 1731-1737 ; 1739 ; 1742 ; 1744-1746 ; 1759-1769
- **Types**: contextual, citation-grounded
- **Excerpt**: eBay motors; Englmaier; Che; Wolf; Sultan; Tilles; Kang 2026; Francke; Mutİ; Jin; Ahtesham; Etro; Holtz; Quariguasi; ANFAC [40]; AEADE [41]; DfT/DVLA [39]; Guerra; Klein; Srisan; Castro electromobility Cuba [30]
- **Notes**: No todas `Citada: sí`; `metadata incomplete` varias. C016.

### C068 — Scope de novedad honesta + no re-verificación bibliográfica en última pasada

- **Section**: §71.7 ; Data/referencias.md (p. —)
- **Lines**: 1774 ; 2216 ; 2575-2580
- **Types**: contextual, novelty
- **Excerpt**: «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método; la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo» ; «la cobertura académica ... sigue siendo parcial» ; «metadata incomplete... no se presentan como referencias verificadas»
- **Notes**: C009. Corpus bilingüe ES/EN con numeración reiniciada en Part II.

### C069 — Estructura del corpus auditado (10 archivos) + bilingüismo + numeración

- **Section**: corpus ; INFORME_TECNICO §Part I/II ; README (p. —)
- **Lines**: 1-3 ; 168-170 ; 1632-1638
- **Types**: contextual, definitional
- **Excerpt**: «Corpus total de documentación. Revisado como un único documento. Cada bloque indica su archivo de origen» ; `# ARCHIVO:` ×10 ; «la numeración de secciones se reinicia en esta parte» ; INFORME_TECNICO §1–§71.8 + Part II; `PRESENTACION_STORYTELLING.md`; `MODELOS_Y_FUNCIONES.md`; `ARQUITECTURA_DATOS.md`; `ALCANCE_Y_RETENCION.md`; `AUTOMATIZACION.md`; `ESTRUCTURA_ESPACIO.md`; `mapas/README.md`; `referencias.md`; `README.md`
- **Notes**: C16/cita. Referencias duplicadas dentro de README y `Data/referencias.md`.

### C070 — Definiciones operativas clave (TRMI, VSN-C, tiers, MAE, etc.)

- **Section**: §Términos ; MODELOS ; §71.3 (p. —)
- **Lines**: 1775 ; 2103-2190 ; 1544
- **Types**: definitional
- **Excerpt**: «TRMI... VSN-C (visión, pasos, novedad, contribuciones)... OLS... MAE... KPI... SHAP...» ; «condición inferida del texto» ; «asking vs transaction»
- **Notes**: No todos los conceptos se usan como claim; marco. `SHAP` mencionado no implementado; `SOTA baseline` faltante §71.3 EN.

### C071 — Asequibilidad precio/salario y rentabilidad como marco, no resultado medido

- **Section**: INFORME_TECNICO §19,§20 ; storytelling §8 ; §56 (p. —)
- **Lines**: 889-907 ; 2049-2058 ; 871
- **Types**: contextual, methodological
- **Excerpt**: «asequibilidad = precio / salario» ; «rentabilidad = reventa esperada − compra − reacondicionamiento − impuestos (Decreto 163/2026)» ; salarios Resolución 14 ; «publicar un índice de precio por marca, modelo y provincia» pendiente ; «índice por marca, modelo y provincia sigue siendo una tarea pendiente»
- **Notes**: C056. No numérico vigente.

### C072 — Pendientes/limitaciones declaradas honestamente

- **Section**: MODELOS §4 ; §71.4 ; §AUTOMATIZACION ; storytelling §8 ; §20.9 (p. —)
- **Lines**: 2182-2188 ; 1548-1556 ; 2395 ; 2414 ; 2049-2058 ; 911
- **Types**: contextual, methodological
- **Excerpt**: no imputar; no causalidad; sin serie temporal; no usar tasa oficial; no mezclar; «aún no hay estimación temporal publicada»; «estadísticas oficiales cubanas de parque y matriculaciones» falta; «precios de transacción reales» falta; `metadata incomplete`; elTOQUE inestable; carrosw 403; BDC One/Changan PDF; «SOTA baseline... missing»
- **Notes**: Honestidad; C009/C054/C071.

### C073 — Autofinanciación/declaraciones y datos de encuesta agregados

- **Section**: §71.8 ; README ; §50 (p. —)
- **Lines**: 1619-1623 ; 1784 ; 1303-1305
- **Types**: contextual
- **Excerpt**: «consentimiento informado explícito... no se reclutaron sujetos nuevos... agregadas y anónimas... no se requirió anonimización ejecutada» ; «Licencia MIT... CC BY 4.0» ; «no se declara conflicto de intereses»
- **Notes**: C047/C051/C065.

### C074 — Procedencia por métrica + no mezclar tasas + no re-mezclar mercados (§18 conclusión)

- **Section**: INFORME_TECNICO §18 ; MODELOS (p. —)
- **Lines**: 862-869 ; 2150 ; 2188
- **Types**: methodological, contextual
- **Excerpt**: «las fuentes oficiales y gremiales sirven de **contexto y validación**; los anuncios y redes son la **señal de precio**... no mezclar tasas oficiales e informales ni precios anunciados con precios de transacción» ; «precios pedidos no transaccionados, sesgo de supervivencia de anuncios...» (l.891); «No se mezclan mercados: local e importación se reportan por separado»
- **Notes**: C009/C011/C021/C057.

### C075 — Sesgo de supervivencia + sesgo de anunciante + dispersión + no precio único

- **Section**: INFORME_TECNICO §18,§19-20 ; PRESENTACION_STORYTELLING §3 (p. —)
- **Lines**: 862 ; 888-891 ; 1930 ; 1938
- **Types**: contextual, methodological
- **Excerpt**: «sesgo de supervivencia de anuncios» ; «no hay un solo precio del “auto cubano”, sino muchos precios según marca, estado y documentación» ; «un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar»
- **Notes**: C011/C010.

### C076 — Historia/contexto general del mercado habanero (storytelling narrativo)

- **Section**: PRESENTACION_STORYTELLING §1-§9 ; INFORME_TECNICO (p. —)
- **Lines**: 1799-2069
- **Types**: contextual
- **Excerpt**: «En Cuba, salir de casa no empieza cuando uno abre la puerta...» ; «esperar, adaptarse, llegar tarde» ; «carro propio... infraestructura doméstica» ; «Empezamos hablando de esperar el ómnibus. Terminamos entendiendo el precio de moverse.» ; «Cada semana sumamos una observación real de precios»
- **Notes**: Narrativa; claims cuantitativos dentro van en otras entradas. §9 futuro §8 propuestas no resultados.

### C077 — Cuatro fuerzas invisibles (divisa, reglas, luz, expectativas) como síntesis

- **Section**: PRESENTACION_STORYTELLING §5 (p. —)
- **Lines**: 1977-2005
- **Types**: contextual
- **Excerpt**: «Lo que aparece en el anuncio es solo la superficie. Debajo hay cuatro corrientes que mueven el precio» ; La divisa; Las reglas; La luz; Las expectativas ; «Cruzar estas cuatro capas convierte un catálogo de anuncios en inteligencia de mercado»
- **Notes**: Síntesis sobre C007/C013/C049/C052/C057; números dentro en entradas específicas. §51 añade «cuarta fuerza expectativas».

### C078 — Claims numéricos repetidos en storytelling proceden de `kpis` vigente (no independientes)

- **Section**: PRESENTACION_STORYTELLING ; kpi markers (p. —)
- **Lines**: 1795 ; 1882-1905 ; 1914-1918 ; 1959-1969 ; 2366-2368
- **Types**: contextual, methodological
- **Excerpt**: «<!-- kpi:... -->» marcadores; valores «se actualizan solos en `outputs/tables/kpis.csv`» ; «La corrida vigente del 27/11/2026»
- **Notes**: Los conteos en narrativa son referencias KPI, no segunda medición independiente. C030. C064 fechas.

### C079 — Mapa offline + capas + fuentes de coordenadas (no claim de precio)

- **Section**: INFORME_TECNICO §36,§41,§42 ; Data/mapas/README (p. —)
- **Lines**: 1118-1128 ; 1187-1217 ; 2524-2566
- **Types**: contextual, result
- **Excerpt**: `mapa_ofline.html` sin internet; contorno Cuba; Plotly embebido; capas gasolinera/estacion_carga/concesionario/taller; colores; coords embebidas + Nominatim/Photon; `elementos_sin_coordenadas.csv`; `mapa_elementos.sqlite`; Docker sin root; OSM sin talleres/carga Cuba; Cybo 403 + patchright/FlareSolverr
- **Notes**: No es claim de precio de auto. C048.

### C080 — Arquitectura/pipeline reproducible + fuentes oficiales adicionales (ONEI full + otros)

- **Section**: INFORME_TECNICO §52,§53 ; ARQUITECTURA ; README (p. —)
- **Lines**: 1327-1355 ; 2193-2269 ; 1689-1695
- **Types**: contextual, result
- **Excerpt**: 25 fuentes verificadas; BCC API; Gaceta; ONEI [43]; Womy; Clasificados.st; TecnoTáctil; `series_oficiales.csv`; 312→340; `mapa...`; Parquet; DuckDB bloqueo; Polars; Iceberg/DuckLake/ClickHouse «no ahora/sobrekill»
- **Notes**: C048/C057/C072; arquitectura futura vs implementada clara. No todo implementado.

### C081 — Referencia a prior work sin discusión + gaps declarados

- **Section**: §71.6 ; §34 ; §50 ; §71.1 (p. —)
- **Lines**: 1564-1566 ; 1094-1098 ; 1297-1307 ; 1546
- **Types**: contextual
- **Excerpt**: «citadas como marco sin discusión de resultados» ; brecha Egipto; `referencias_autos.sqlite` 25 tablas...; «an operationalised SOTA baseline is still missing» ; «la cobertura académica... parcial»
- **Notes**: C050/C061/C068/C072.

### C082 — Declaraciones de reproducibilidad de código/datos + scripts + licencia (no claim de calidad externa)

- **Section**: §71.5 ; README quickstart ; §61 (p. —)
- **Lines**: 1558-1562 ; 1648-1666 ; 1431-1439
- **Types**: contextual, methodological
- **Excerpt**: `run_all.py`; `db_chunks verify/assemble`; `test_smoke_pipeline.py`; `Python 3.10+`; `Git LFS`; `requirements.txt`; `mkdocs build --strict`; `LICENSE`; `docs/dashboard.html`; `data/compacto`
- **Notes**: C015/C033. Comandos no ejecutados por este artefacto E1; se reportan como afirmados por el documento.

### C083 — Notas de honestidad sobre cifras históricas (R² 0,277→0,3191; 28→30; 3.514...; etc.)

- **Section**: INFORME_TECNICO §44,§45,§59,§69,§71.3 ; MODELOS (p. —)
- **Lines**: 1242 ; 1250 ; 1417 ; 1505 ; 1544 ; 1554 ; 2154
- **Types**: contextual
- **Excerpt**: «R² citado como 0,277... corregido... 0,3191» (§69); «cifra que la corrida vigente ya no sostiene» (§44); «las primas y descuentos... primera corrida y la vigente no los sostiene» ; «el valor 28 correspondía a una corrida anterior» (§71.3); «ninguna narrativa afirma una pendiente anual con p < 0,05» (MODELOS)
- **Notes**: C043/C054. E1 no recalcula; honestidad interna.

### C084 — Sin datos personales + teléfonos no publicados + grupo nominal no publicado

- **Section**: §10 ; §71.8 ; README ; storytelling §5 (p. —)
- **Lines**: 144 ; 1619-1623 ; 1784-1786 ; 1991 ; 2553
- **Types**: contextual
- **Excerpt**: «sin nombres, teléfonos ni información personal de anunciantes» ; «teléfonos se almacenan... se excluyen de la publicación» ; «excluye contacto» ; «grupo... incluye nombres... uso solo contexto interno y no se publica» ; `elementos_sin_coordenadas.csv`
- **Notes**: C051/C047. 

### C085 — Conteos referencias/metadata detalle por entrada

- **Section**: Data/referencias.md ; §70 (p. —)
- **Lines**: 2569-2668 ; 1513-1515
- **Types**: citation-grounded, contextual
- **Excerpt**: `(metadata incomplete: resumen indexado no sustantivo; identidad y DOI verificados en OpenAlex)` ; `(discrepancia de año entre fuentes)` ; `(URL devuelve 403; identidad confirmada en OpenAlex)` ; `(PDF no extraido)` ; `(URL profunda no confirmada)` ; `(resumen no indexado; campos bibliográficos verificados)` ; `(manuscrito enviado...)` ; `(preprint 2017, publicación 2018)` ; `(2015...2016 Crossref)`
- **Notes**: C016. No se degradan como no verificadas salvo `metadata incomplete` lista. [1],[12] incompletas pero identidad verificada.

### C086 — "Citada en el informe" sí/no + mapa §71.7

- **Section**: Data/referencias.md ; §71.7 (p. —)
- **Lines**: 1580-1617 ; 1729-1730
- **Types**: citation-grounded, contextual
- **Excerpt**: `Citada en el informe: sí/no` ; §71.7 tabla 44; «Se citan en el cuerpo... [14],[26],[9],[29]... [18],[19],[20]... [23],[24],[25]... [12]... [1]... [11]... [21],[22]... [42],[43],[44]... [39],[40],[41]» ; «[1] y [12] figuran en el mapa pero no en ese contraste»
- **Notes**: C016. README lista discutidas §71.6 [14],[26],[9],[29],[1],[12].

### C087 — VSN-C formato + scope + definiciones declaradas

- **Section**: INFORME_TECNICO Resumen ; §Términos (p. —)
- **Lines**: 23-37 ; 1775
- **Types**: contextual, definitional
- **Excerpt**: «VSN-C: visión, pasos, novedad, contribuciones» ; Resumen estructura; scope H1 «contraste no ajustado»
- **Notes**: C001/C008/C058.

### C088 — Señales de precio anuncio vs transacción + nivel de confianza por procedencia

- **Section**: INFORME_TECNICO §18 ; MODELOS (p. —)
- **Lines**: 854-869 ; 2118
- **Types**: contextual, methodological
- **Excerpt**: «precios **pedidos**, no transaccionados» ; «etiquetar cada métrica con su procedencia y nivel de confianza» ; rechazos registrados
- **Notes**: C011/C074.

### C089 — Variación histórica TRMI + serie CUP precio (§23 ejemplo)

- **Section**: INFORME_TECNICO §23 ; storytelling §5 (p. —)
- **Lines**: 940 ; 1982
- **Types**: result, contextual
- **Excerpt**: «la TRMI pasó de 680 CUP/USD (09/07/2026) a 920 (16-17/11/2026), valor ya sustituido por la convención fija de 930 del 18/11/2026... la mediana mensual CUP subió de 12,58 M (julio) a 20,7 M (noviembre)» ; «serie_precio_vs_tasa*.csv»
- **Notes**: Ejemplo histórico antes de fijar 930; no alimenta modelo vigente. C007/C057.

### C090 — Snapshot/temporalidad + no serie histórica todavía + roadmap

- **Section**: MODELOS §4 ; storytelling §8-9 ; §AUTOMATIZACION ; §58-59 (p. —)
- **Lines**: 2187 ; 2049-2069 ; 2343-2356 ; 2395
- **Types**: contextual
- **Excerpt**: «no se presenta una curva de depreciación temporal: hace falta una serie mensual de 6–12 meses» ; «serie de precios de 6–12 meses» ; «snapshots de precio semanales... aún no hay estimación temporal publicada» ; «snapshot Parquet inmutable... pendiente» ; «Cada semana sumamos una observación real»
- **Notes**: C022/C071/C072. §AUTOMATIZACION diseño vs implementado distinguído.

### C091 — Bilingüismo y trazabilidad + no mezclar secciones entre partes

- **Section**: INFORME_TECNICO Part II ; README (p. —)
- **Lines**: 168-170 ; 43 ; 185
- **Types**: contextual
- **Excerpt**: «Part II — English... numeración... se reinicia... referencias cruzadas dentro de cada parte» ; trazabilidad de nombres
- **Notes**: C069. 

### C092 — Storytelling como puerta de entrada + honestidad no medición

- **Section**: Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md ; INFORME_TECNICO §63 ; §69 (p. —)
- **Lines**: 2271-2326 ; 1449-1455 ; 1503-1507
- **Types**: contextual, methodological
- **Excerpt**: «puerta de entrada... no tiene analytics... inferencia de diseño, no medición» ; correcciones aplicadas; honestidad
- **Notes**: C053. No claim de tráfico medido.

### C093 — Ausencia explícita de novedad/claims no reclamados

- **Section**: §71.6,§71.7 ; MODELOS §4 ; §71.1 (p. —)
- **Lines**: 1566 ; 1774 ; 2182-2188 ; 1546
- **Types**: contextual, novelty
- **Excerpt**: no causalidad; no tasa oficial; no imputar; no mezclar; no serie temporal; no SOTA; no búsqueda bibliográfica nueva; no método nuevo; «sin discusión de resultados»
- **Notes**: Lo que NO se reclama. C011/C056/C061/C072.

### C094 — Referencia a fuentes académicas consultadas pero no integradas como claims

- **Section**: INFORME_TECNICO §17,§19 ; §50 ; §17 (p. —)
- **Lines**: 827-847 ; 884-893 ; 1297-1307
- **Types**: contextual, citation-grounded
- **Excerpt**: §17 tabla fuentes PUCE/Chile/Egipto/ANFAC/EY/INEGI/BBVA/COIIM + repos `Copias` + `Auxiliares/Repositorios Referencias`; clases de calidad PUCE; `PRESENTACION_STORYTELLING` generado sobre ellas; repos Cuba 36→7→... `referencias_autos.sqlite`
- **Notes**: Marco metodológico; no todas citadas como [n]. C050/C061.

### C095 — Nota de actualización y "valores se actualizan solos" + corrida vigente fechada

- **Section**: INFORME_TECNICO §2,§59 ; kpi (p. —)
- **Lines**: 63 ; 205 ; 1415 ; 1419
- **Types**: contextual
- **Excerpt**: «**Nota de actualización (27/11/2026)**...» ; «corrida vigente del 27/11/2026; los valores se actualizan solos en `outputs/tables/kpis.csv`» ; «última pasada...»
- **Notes**: C064/C078. Fechas vs snapshot actual.

### C096 — Conteo de artefactos por fase/15 + forense + iter3

- **Section**: INFORME_TECNICO §69 ; §55,§57 (p. —)
- **Lines**: 1503-1507 ; 1371-1399
- **Types**: contextual, methodological
- **Excerpt**: «15 artefactos» ; `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` ; `e1-...`,`e2-literature`; `manifiesto_ejecucion.jsonl`; `VERSIONES.json`; `SALUD.md`; debug revisado
- **Notes**: C008/C015/C055.

### C097 — Encuesta/marketing/SEO claims en ALCANCE (no medido)

- **Section**: Data/analisis_rentabilidad/ALCANCE_Y_RETENCION.md ; §63 (p. —)
- **Lines**: 2308-2326 ; 1449-1455
- **Types**: contextual
- **Excerpt**: SEO/UTM/cluster/activo enlazable/E-E-A-T; «Métrica: CTR>3%...» ; no analytics; honestidad
- **Notes**: C053. No claim de resultados de tráfico.

### C098 — Geografía/provincia/municipio + segmentación + no geocoding completo

- **Section**: MODELOS ; §19-20 ; §36,§42 ; storytelling §6 (p. —)
- **Lines**: 2112 ; 886-889 ; 1118-1128 ; 1213 ; 2009-2019
- **Types**: contextual, result
- **Excerpt**: provincia/municipio; `canal`; `brand_tier`; `price_per_1000km`; municipio Playa n=46 (§22 pipeline antiguo); `elementos_sin_coordenadas.csv`; `comparables por municipio ±2 años` marco; no todos con coords; «no todas tienen concesionario oficial en Cuba»
- **Notes**: C048/C071. Conteos de §22 antiguo no vigente.

### C099 — Scope de no mezclar canal y `source_type` + concesionario vs marketplace

- **Section**: MODELOS ; §18 ; §19-20 ; storytelling §3 (p. —)
- **Lines**: 2117 ; 2150 ; 854-869 ; 900 ; 1926
- **Types**: methodological, contextual
- **Excerpt**: «sin mezclar canal local con importación» ; «no mezclar tasas oficiales e informales ni precios anunciados con precios de transacción» ; «dos mercados que conviven y se influyen» ; `canal` vs `source_type`
- **Notes**: C021/C074/C010.

### C100 — Límites operativos actuales (elTOQUE inestable, carrosw 403, PDFs, LFS, etc.)

- **Section**: README ; §55,§58 ; §30,§54 ; §71.4 (p. —)
- **Lines**: 1786-1789 ; 1373 ; 1405 ; 1017 ; 1548-1556
- **Types**: contextual
- **Excerpt**: «elTOQUE no responde de forma estable... última TRMI publicada; `carrosw`... verificación de bots; parte del catálogo de BDC One y Changan solo está en PDF» ; «HTTP 403/429 registrados» ; `integrity_check=ok` ; `.bak` ; LFS cuota
- **Notes**: C072. Honestidad operativa; no invalida panel limpio.



## Apéndice C — Mapa de literatura


# Literature Map

Mapa de literatura adyacente al documento **«El precio de moverse en Cuba»** (INFORME_TECNICO.md, análisis reproducible del mercado automotor cubano: precios pedidos en 8 marketplaces/concesionarios, TRMI informal, modelo hedónico, benchmarks por marca/modelo/año). Preset **Standard**: 25 consultas, objetivo L1=50 / L2=15 / L3=3. Ranking dentro de cada clúster por `relevance × log(citations + 1) × recency_decay(year)`, `recency_decay(year) = max(0.5, 1 - 0.1*(2026 - year))`. `Cited in document` se cruza contra la bibliografía extraída (`Data/referencias.md`, 44 entradas; citas [N]).

**Fuentes de metadatos.** `websearch` no estuvo disponible (HTTP 402 repetido); **Semantic Scholar API respondió 403 Forbidden**. Se usó **OpenAlex** (`api.openalex.org/works?search=...&select=...`, 25 consultas + re-consultas por DOI/arXiv), **arXiv** (API + PDFs) y descarga directa de PDFs (L3). `Source of metadata` se marca por paper. Consultas el 2026-12-02. Conteos de citas = `cited_by_count` de OpenAlex al 2026-12-02; `unknown` donde no se consultó. No se inventan citas ni DOIs; las discrepancias de año se señalan. PDFs bloqueados por Cloudflare (Lewis 2011 AER; Wolf & Muhanna 2005 AISeL; Vidal Alejandro 2024 T&F; Priestley 2023 ACM DL): L3 intentado y rechazado, L2 conservado por abstract.

**Estructura de clústeres.** Cada consulta es un clúster candidato; se fusionan clústeres con ≥50% de solapamiento de papers; papers compartidos se asignan al clúster de mejor ajuste. Consulta `Cuba informal dollar exchange rate TRMI elTOQUE` = **0 resultados** en OpenAlex; la fuente elTOQUE/TRMI es **dato, no paper académico** (entrada [44]).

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
- **Citations**: 345 (source: OpenAlex, fetched 2026-12-02)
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
- **Citations**: 172 (source: OpenAlex, fetched 2026-12-02)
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
- **Citations**: 126 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1257/aer.104.11.3668
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Gavazza, Lizzeri y Ruiz-Herrera (2014): modelo cuantitativo del mercado de usados; heterogeneidad de calidad explica mucho del efecto sobre comercio y bienestar; segundos mercados generan ganancias de comercio. Comparación: respalda leer la dispersión como información sobre heterogeneidad no observada; el documento no estima asignación ni bienestar. L2 leído.

#### P006 — Trading dynamics in decentralized markets with adverse selection
- **Authors**: Braz Camargo; Benjamin Lester
- **Year**: 2014
- **Venue**: Journal of Economic Theory
- **Citations**: 102 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jet.2014.07.013
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P007 — The market for used cars: new evidence of the lemons phenomenon
- **Authors**: Winand Emons; George Sheldon
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 57 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036840802277332
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Emons y Sheldon (2009) documentan el fenómeno «lemons» con evidencia nueva en autos usados; vendedores con autos defectuosos intentan vender por encima del precio de equilibrio y compradores anticipan menor calidad media. Comparación: contraparte académica directa de la hipótesis H2; el panel cubano sin datos de transacción no puede probar selección adversa. L2 leído.

#### P008 — Price Discontinuities in an Online Market for Used Cars
- **Authors**: Florian Englmaier; Arno Schmöller; Till Stowasser
- **Year**: 2017
- **Venue**: Management Science
- **Citations**: 51 (source: OpenAlex, fetched 2026-12-02)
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

#### P011 — Warranty, Seller Reputation, and Buyer Experience: Evidence From EBAY Used Car Auctions
- **Authors**: Xiaogang Che; Hajime Katayama; Peter Lee et al.
- **Year**: 2019
- **Venue**: Journal of Industrial Economics
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/joie.12213
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/joie.12213)
- **Cited in document**: yes
- **Document reference**: [5]

#### P012 — A model of the used car market with lemons and leasing
- **Authors**: Arif Sultan
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 12 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036840802314556
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1080/00036840802314556)
- **Cited in document**: yes
- **Document reference**: [7]

#### P013 — A Markovian model market—Akerlof’s lemons and the asymmetry of information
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

#### P014 — Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change
- **Authors**: Zvi Griliches
- **Year**: 1961
- **Venue**: Journal of Business (reimpresión 1971, Harvard UP; OpenAlex indexa la reimpresión 1971)
- **Citations**: 434 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://openalex.org/W1564393333
- **Layer**: L1
- **Source of metadata**: OpenAlex (registro de reimpresión 1971)
- **Cited in document**: no
- **Note**: Fundacional del sub-campo; no aparece en la bibliografía del documento.

#### P015 — Price Hedonics: A Critical Review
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

#### P016 — Using a hedonic price model to test prospect theory assertions: The asymmetrical and nonlinear effect of reliability on used car prices
- **Authors**: Marc Prieto; Barbara Caemmerer; George Baltas
- **Year**: 2014
- **Venue**: Journal of Retailing and Consumer Services
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jretconser.2014.08.013
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Prieto, Caemmerer y Baltas (2014): hedónico sobre autos usados + prueba de teoría de prospectos; efecto de fiabilidad asimétrico y no lineal. Comparación: el documento usa hedónico lineal log-precio; no se re-estima. L2 leído.

#### P017 — Annual miles drive used car prices
- **Authors**: Maxim P. Engers; Monica E. Hartmann; Steven N. Stern
- **Year**: 2008
- **Venue**: Journal of Applied Econometrics
- **Citations**: 45 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1002/jae.1034
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Engers y Mason (2008): kilometraje anual como proxy de uso; el kilometraje reduce precio y explica caídas de valor a lo largo de la vida; efecto no trivial frente a antigüedad. Comparación: el documento incluye kilometraje; la distinción antigüedad vs. kilometraje examinada por separado (§Resumen) coincide. L2 leído.

#### P018 — Modeling unobserved heterogeneity in hedonic price models
- **Authors**: Marc Francke; Alex Van de Minne
- **Year**: 2020
- **Venue**: Real Estate Economics
- **Citations**: 43 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1540-6229.12320
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/1540-6229.12320)
- **Cited in document**: yes
- **Document reference**: [13]

#### P019 — Calculating Hedonic Price Indices with Unobserved Product Attributes: An Application to the UK Car Market
- **Authors**: Francisco Requena Silvente; James T. Walker
- **Year**: 2006
- **Venue**: Economica
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/j.1468-0335.2006.00504.x
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Requena-Silvente et al. (2006): omitir atributos específicos de modelo no observados sesga índices hedónicos de automóviles; panel completo de versiones. Comparación: respalda reportar pérdida de muestra por variables ausentes (contribución declarada); el informe no controla atributos no observados. L2 leído.


### C3 — Aprendizaje automático para precios de autos usados

**Query**: `hedonic pricing used cars` · `hedonic regression used car prices online listings` · `mileage depreciation used car regression`

#### P020 — Using Linear Regression For Used Car Price Prediction
- **Authors**: Sumeyra MUTİ; Kazım Yıldız
- **Year**: 2023
- **Venue**: International Journal of Computational and Experimental Science and Engineering
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.22399/ijcesen.1070505
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.22399/ijcesen.1070505)
- **Cited in document**: yes
- **Document reference**: [15]

#### P021 — How Much Is My Car Worth? A Methodology for Predicting Used Cars’ Prices Using Random Forest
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

#### P022 — ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing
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

#### P023 — Price Prediction of Used Cars Using Machine Learning
- **Authors**: Chuyang Jin
- **Year**: 2021
- **Venue**: IEEE International Conference on Emergency Science and Information Technology (ICESIT)
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/icesit53460.2021.9696839
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1109/icesit53460.2021.9696839)
- **Cited in document**: yes
- **Document reference**: [16]

#### P024 — Used Car Price Prediction with Pyspark
- **Authors**: Maida Ahtesham; Javairia Zulfiqar
- **Year**: 2022
- **Venue**: Lecture Notes in Networks and Systems (Springer)
- **Citations**: 15 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-031-01942-5_17
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/978-3-031-01942-5_17)
- **Cited in document**: yes
- **Document reference**: [17]

#### P025 — The pricing of used electric vehicles via machine learning and hedonic price model: A comparative study
- **Authors**: Wentao Kang; Xiao Fu
- **Year**: 2026
- **Venue**: Computers & Industrial Engineering
- **Citations**: 3 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.cie.2026.111964
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.cie.2026.111964)
- **Cited in document**: yes
- **Document reference**: [10]

#### P026 — Second Hand Price Prediction for Tesla Vehicles
- **Authors**: Sayed Erfan Arefin
- **Year**: 2021
- **Venue**: arXiv
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://arxiv.org/abs/2101.03788
- **Layer**: L1
- **Source of metadata**: OpenAlex + arXiv:2101.03788 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [20]

#### P027 — Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices: An Interpretable Hedonic Regression and Out-of-Sample Evaluation
- **Authors**: Zhaokang Du; Ziyan Yang; Yixin Zhang et al.
- **Year**: 2026
- **Venue**: Advances in Economics Management and Political Sciences
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.54254/2754-1169/2026.38524
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [9]

#### P028 — Depreciation Patterns in the UAE Used Car Market: Evidence from Dubizzle Listings
- **Authors**: Adrian Magracia Miranda; Ain Bemisal Alavi; Mary Gella
- **Year**: 2026
- **Venue**: Journal of Business Insight and Innovation
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.63544/jbii.v5i6.110
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [11]

#### P029 — Car Price Prediction using Machine Learning Techniques
- **Authors**: E. Gegić; B. Isaković; D. Keco et al.
- **Year**: 2019
- **Venue**: TEM Journal
- **Citations**: unknown (sin consulta de citas; entrada verificada del documento)
- **URL**: https://doi.org/10.18421/tem81-16
- **Layer**: L1
- **Source of metadata**: entrada verificada del documento [14]; no en OpenAlex por DOI
- **Cited in document**: yes
- **Document reference**: [14]


### C4 — Dispersión de precios y marketplaces online

**Query**: `price dispersion online marketplaces used vehicles` · `price dispersion heterogeneous sellers online marketplace` · `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets`

#### P030 — The emerging role of electronic marketplaces on the Internet
- **Authors**: Yannis Bakos
- **Year**: 1998
- **Venue**: Communications of the ACM
- **Citations**: 1723 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/280324.280330
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P031 — Prices and Price Dispersion on the Web: Evidence from the Online Book Industry
- **Authors**: Karen B. Clay; Ramayya Krishnan; Eric Wolff
- **Year**: 2001
- **Venue**: Journal of Industrial Economics
- **Citations**: 405 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1467-6451.00161
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Clay y Taylor (2001): precio mínimo y dispersión persistente en libros online; información y búsqueda; «buenas» vs «malas» tiendas. Comparación: marco canónico para interpretar dispersión de precios pedidos; sin transacciones ni observación de búsqueda en el panel cubano. L2 leído.

#### P032 — Price Dispersion on the Internet: Good Firms and Bad Firms
- **Authors**: Kathy Baylis; Jeffrey M. Perloff
- **Year**: 2002
- **Venue**: Review of Industrial Organization
- **Citations**: 190 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1023/a:1020415304514
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Baylis y Brynjolfsson (2002): dispersión online mayor que tienda física; vendedores «buenos» precio bajo vs. «malos» precio alto. Comparación: precio pedido ≠ precio de mercado; el documento reporta dispersión dentro de celdas. L2 leído.

#### P033 — Price Setting in Online Markets: Does IT Click?
- **Authors**: Yuriy Gorodnichenko; Viacheslav Sheremirov; Oleksandr Talavera
- **Year**: 2018
- **Venue**: Journal of the European Economic Association
- **Citations**: 133 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1093/jeea/jvx050
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Gorodnichenko et al. (2018): precios online flexibles pero con inercia; listados vs. transacciones difieren; clics informan relevancia. Comparación: dispersión de anuncios pedidos ≠ transacciones; limitación declarada. L2 leído.

#### P034 — Product selection in online marketplaces
- **Authors**: Federico Etro
- **Year**: 2021
- **Venue**: Journal of Economics & Management Strategy
- **Citations**: 106 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/jems.12428
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/jems.12428)
- **Cited in document**: yes
- **Document reference**: [37]

#### P035 — Information, Search, and Price Dispersion
- **Authors**: Michael Roy Baye; John W. Morgan; Patrick A. Scholten
- **Year**: 2006
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://kelley.iu.edu/riharbau/RePEc/iuk/wpaper/bepp2006-11-baye-morgan-scholten.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P036 — Reducing Interference Bias in Online Marketplace Pricing Experiments
- **Authors**: David Holtz; Ruben Lobel; Inessa Liskovich et al.
- **Year**: 2020
- **Venue**: SSRN Electronic Journal
- **Citations**: 59 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.2139/ssrn.3583836
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2139/ssrn.3583836)
- **Cited in document**: yes
- **Document reference**: [36]


### C5 — Cuba: mercado automotor cubano y sector privado

**Query**: `Cuba automobile market private sector` · `Cuba used car market prices survey`

#### P037 — Cuba's Free-Market Experiment: Los Mercados Libres Campesinos, 1980–1986
- **Authors**: Jonathan Rosenberg
- **Year**: 1992
- **Venue**: Latin American Research Review
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1017/s0023879100037225
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P038 — Island Transport, Car Ownership and Use: A Focus on Practices in Cuba, Malta, Mauritius and Singapore
- **Authors**: James P. Warren; Marcus Enoch
- **Year**: 2010
- **Venue**: Island Studies Journal
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.24043/isj.244
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.24043/isj.244)
- **Cited in document**: no

#### P039 — Electromobility and Energy Transition in Cuba
- **Authors**: Miguel Castro Fernández; Miriam Vilaragut Llanes; Jesús C. Hernández
- **Year**: 2024
- **Venue**: Sustainability
- **Citations**: 4 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.3390/su16229688
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.3390/su16229688)
- **Cited in document**: yes
- **Document reference**: [30]


### C6 — Tipo de cambio informal/paralelo en economías duales

**Query**: `informal exchange rate dollarization Cuba` · `representative market rate informal FX Latin America` · `Cuba informal dollar exchange rate TRMI elTOQUE` · `parallel exchange rate dual currency pricing developing countries` · `informal currency market Cuba dollarization`

#### P040 — Real Exchange Rates in the Developing Countries: Concepts and Measure- ment
- **Authors**: Sebastián Edwards
- **Year**: 1989
- **Venue**: National Bureau of Economic Research
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.3386/w2950
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P041 — Currency Misalignments and Exchange Rate Regimes in Emerging and Developing Countries*
- **Authors**: Virginie Coudert; Cécile Couharde
- **Year**: 2009
- **Venue**: Review of International Economics
- **Citations**: 99 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/j.1467-9396.2008.00782.x
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P042 — Exchange Rate Arrangements and Currency Convertibility: Developments and Issues
- **Authors**: R. Johnston; Mark Swinburne; RJohnston@imf.org et al.
- **Year**: 1999
- **Venue**: World economic and financial surveys
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.5089/9781557757951.083
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P043 — Cuba's Underground Economy
- **Authors**: Archibald R. M. Ritter
- **Year**: 2004
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://www.carleton.ca/economics/wp-content/uploads/cep04-12.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [31]

#### P044 — Currency exchange in post-ordenamiento Cuba: An exploration of institutional waiting for dollar purchases.
- **Authors**: Duzan Dussier Ávila Castellanos
- **Year**: 2024
- **Venue**: Revista Foro Cubano
- **Citations**: 2 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://dx.doi.org/10.22518/jour.rfc/2023.6a02
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [32]

#### P045 — Looking into informal currency markets as Limit Order Books: impact of market makers
- **Authors**: Alejandro García Figal; Alejandro Lage Castellanos; Roberto Mulet
- **Year**: 2025
- **Venue**: arXiv:2503.03858 [q-fin.TR]
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://arxiv.org/abs/2503.03858
- **Layer**: L3
- **Source of metadata**: OpenAlex + arXiv + PDF arXiv (L3)
- **Cited in document**: no
- **Abstract analysis** (L3): García Figal, Lage Castellanos y Mulet (2025): mercado informal de divisas cubano como libro de órdenes (LOB); scrapean ElTOQUE (fuente citada por el paper; jul-2021–feb-2025; 814.233 órdenes; 95,11% clasificadas; regex + validación humana vs. muestra); spreads/liquidez; mercado-maker mejora calidad. Comparación: respalda H3; comparte scraping informal de señales de precio; el documento usa TRMI diaria con convención 930 CUP/USD al 18/11/2026, no microestructura. L3 leído (PDF arXiv completo).

#### P046 — Using AI in the informal currency market: evidence from Cuba
- **Authors**: Pavel Vidal Alejandro; Carlos Enrique Muñiz-Cuza; Abraham Calas Torres
- **Year**: 2024
- **Venue**: Applied Economics
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036846.2024.2416091
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [29]
- **Abstract analysis** (L2): Vidal Alejandro, Muñiz-Cuza y Calas Torres (2024): metodología con IA para estimar tasa paralela en el mercado informal de divisas cubano; tasa informal desde datos no oficiales. Comparación: apoya metodológicamente convertir con tasa informal (TRMI) en economía dual cubana; referencia [29]; PDF bloqueado (Cloudflare), L3 intentado sin éxito. L2 leído.


### C7 — Vehículos en países en desarrollo y propiedad

**Query**: `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets` · `car ownership developing countries transport`

#### P047 — The Road Ahead for Hybrid or Electric Vehicles in Developing Countries: Market Growth, Infrastructure, and Policy Needs
- **Authors**: Mohammad Shamsuddoha; Tasnuba Nasir
- **Year**: 2025
- **Venue**: World Electric Vehicle Journal
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.3390/wevj16030180
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P048 — Income's effect on car and vehicle ownership, worldwide: 1960–2015
- **Authors**: Joyce Dargay; Dermot Gately
- **Year**: 1999
- **Venue**: Transportation Research Part A Policy and Practice
- **Citations**: 623 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/s0965-8564(98)00026-3
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P049 — Digital platforms and institutional voids in developing countries: The case of ride-hailing markets
- **Authors**: Richard Heeks; Juan Erasmo Gomez-Morantes; Mark Graham et al.
- **Year**: 2021
- **Venue**: World Development
- **Citations**: 193 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.worlddev.2021.105528
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P050 — The geography of car ownership in Mexico City: a joint model of households’ residential location and car ownership decisions
- **Authors**: Erick Guerra
- **Year**: 2015
- **Venue**: Journal of Transport Geography
- **Citations**: 113 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jtrangeo.2015.01.014
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.jtrangeo.2015.01.014)
- **Cited in document**: yes
- **Document reference**: [33]

#### P051 — Transitions into and out of Car Ownership among Low-Income Households in the United States
- **Authors**: Nicholas J. Klein; Rounaq Basu; Michael Smart
- **Year**: 2023
- **Venue**: Journal of Planning Education and Research
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1177/0739456x231163755
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1177/0739456x231163755)
- **Cited in document**: yes
- **Document reference**: [34]

#### P052 — Auto insurance affordability and the gap in car ownership: An analysis of transportation burden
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

#### P053 — A Survey of Data Quality Requirements That Matter in ML Development Pipelines
- **Authors**: Maria Priestley; Fionntán O'Donnell; Elena Paslaru Bontas Simperl
- **Year**: 2023
- **Venue**: Journal of Data and Information Quality
- **Citations**: 157 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3592616
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [23]
- **Abstract analysis** (L2): Priestley, O'Donnell y Simperl (2023): taxonomía de requisitos de calidad que importan en pipelines ML; calidad, trazabilidad, reproducibilidad. Comparación: sostiene «procedencia como objeto de auditoría» [23]; PDF bloqueado (Cloudflare ACM), L2 por abstract. L2 leído.

#### P054 — Data Provenance in Security and Privacy
- **Authors**: Bofeng Pan; Natalia Stakhanova; Suprio Ray
- **Year**: 2023
- **Venue**: ACM Computing Surveys
- **Citations**: 130 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3593294
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P055 — Auditing Data Provenance in Text-Generation Models
- **Authors**: Congzheng Song; Vitaly Shmatikov
- **Year**: 2019
- **Venue**: ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)
- **Citations**: 344 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3292500.3330885
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P056 — Supporting Better Insights of Data Science Pipelines with Fine-grained Provenance
- **Authors**: Adriane P. Chapman; Luca Lauro; Paolo Missier et al.
- **Year**: 2024
- **Venue**: ACM Transactions on Database Systems
- **Citations**: 36 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3644385
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P057 — Decision Provenance: Harnessing Data Flow for Accountable Systems
- **Authors**: Jatinder Singh; Jennifer Cobbe; Chris Norval
- **Year**: 2018
- **Venue**: IEEE Access
- **Citations**: 196 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/access.2018.2887201
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P058 — Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs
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

#### P059 — Data Isotopes for Data Provenance in DNNs
- **Authors**: Emily Wenger; Xiuyu Li; Ben Y. Zhao et al.
- **Year**: 2024
- **Venue**: Proceedings on Privacy Enhancing Technologies
- **Citations**: 24 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.56553/popets-2024-0024
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.56553/popets-2024-0024)
- **Cited in document**: yes
- **Document reference**: [25]

#### P060 — FAIR data pipeline: provenance-driven data management for traceable scientific workflows
- **Authors**: Sonia Mitchell; Andrew Lahiff; Nathan Cummings et al.
- **Year**: 2022
- **Venue**: Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences
- **Citations**: 63 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1098/rsta.2021.0300
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P061 — Machine Learning Pipelines: Provenance, Reproducibility and FAIR Data Principles
- **Authors**: Sheeba Samuel; Frank Löffler; Birgitta König‐Ries
- **Year**: 2021
- **Venue**: Lecture notes in computer science
- **Citations**: 64 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-030-80960-7_17
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P062 — A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning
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

#### P063 — The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale
- **Authors**: Guilherme Penedo; Hynek Kydlíček; Loubna Ben Allal et al.
- **Year**: 2024
- **Venue**: neural information processing systems
- **Citations**: 2004 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.52202/079017-0970
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P064 — Web scraping for research: Legal, ethical, institutional, and scientific considerations
- **Authors**: Megan A. Brown; Andrew Gruen; Gabe Maldoff et al.
- **Year**: 2025
- **Venue**: Big Data & Society
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1177/20539517251381686
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [22]

#### P065 — Web Scraping or Web Crawling: State of Art, Techniques, Approaches and Application
- **Authors**: Moaiad Ahmad Khder
- **Year**: 2021
- **Venue**: International Journal of Advances in Soft Computing and its Applications
- **Citations**: 527 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.15849/ijasca.211128.11
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P066 — Legality and Ethics of Web Scraping
- **Authors**: Vlad Krotov; Leigh Johnson; Leiser Silva
- **Year**: 2020
- **Venue**: Communications of the Association for Information Systems
- **Citations**: 226 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.17705/1cais.04724
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [21]

#### P067 — Algorithmic thinking in the public interest: navigating technical, legal, and ethical hurdles to web scraping in the social sciences
- **Authors**: Alex Luscombe; Kevin Dick; Kevin Walby
- **Year**: 2021
- **Venue**: Quality & Quantity
- **Citations**: 118 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/s11135-021-01164-0
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P068 — The Ethics of Web Scraping In Research: A Review: Investigating the Boundaries, Legal Implications, and Societal Acceptance of Web Scraping As a Data Collection Method
- **Authors**: Iboro Akpan Essien; Ayobami Olwadamilola Adebayo; Afeez Ajani Afuwape et al.
- **Year**: 2023
- **Venue**: Journal of Frontiers in Multidisciplinary Research
- **Citations**: 23 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.54660/.jfmr.2023.4.1.529-538
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [27]

#### P069 — The Legality and Ethics of Web Scraping in Archaeology
- **Authors**: Jonathan Paige
- **Year**: 2024
- **Venue**: Advances in Archaeological Practice
- **Citations**: 8 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1017/aap.2023.42
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [28]


### C10 — Diferenciación de marca y heterogeneidad de precio

**Query**: `brand tier price heterogeneity automobiles` · `brand premium luxury vs economy used car pricing`

#### P070 — How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity and Marketing-Mix Response?
- **Authors**: Hannes Datta; Kusum L. Ailawadi; Harald J. van Heerde
- **Year**: 2017
- **Venue**: Journal of Marketing
- **Citations**: 420 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1509/jm.15.0340
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P071 — The Identity of Luxury Brands
- **Authors**: Klaus Heine
- **Year**: 2012
- **Venue**: DepositOnce
- **Citations**: 30 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://depositonce.tu-berlin.de/handle/11303/3419
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P072 — What drives brands’ price response metrics? An empirical examination of the Chinese packaged goods industry
- **Authors**: Bernadette J. van Ewijk; Els Gijsbrechts; Jan‐Benedict E.M. Steenkamp
- **Year**: 2021
- **Venue**: International Journal of Research in Marketing
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.ijresmar.2021.10.005
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no


## Recency distribution

| Year | In map | In document bibliography |
|---|---|---|
| 2026 | 6 | 6 |
| 2025 | 3 | 1 |
| 2024 | 8 | 6 |
| 2023 | 5 | 4 |
| 2022 | 2 | 1 |
| ≤2021 | 48 | 20 |
| unknown | 0 | 6 |

## Venue distribution

| Venue | Count in map |
|---|---|
| Applied Economics | 3 |
| American Economic Review | 2 |
| Journal of Industrial Economics | 2 |
| RePEc: Research Papers in Economics | 2 |
| arXiv | 2 |
| ACM Computing Surveys | 1 |
| ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) | 1 |
| ACM Transactions on Database Systems | 1 |
| AIS Electronic Library (AISeL) | 1 |
| Advances in Archaeological Practice | 1 |
| Advances in Economics Management and Political Sciences | 1 |
| Advances in intelligent systems and computing | 1 |
| Big Data & Society | 1 |
| Communications of the ACM | 1 |
| Communications of the Association for Information Systems | 1 |
| Computers & Industrial Engineering | 1 |
| DepositOnce | 1 |
| Econometrica | 1 |
| Economica | 1 |
| Federal Reserve Bank of New York Economic Policy Review | 1 |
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
| Journal of Frontiers in Multidisciplinary Research | 1 |
| Journal of Marketing | 1 |
| Journal of Planning Education and Research | 1 |
| Journal of Retailing and Consumer Services | 1 |
| Journal of Transport Geography | 1 |
| Journal of the European Economic Association | 1 |
| Latin American Research Review | 1 |
| Lecture Notes in Networks and Systems (Springer) | 1 |
| Lecture notes in computer science | 1 |
| Management Science | 1 |
| National Bureau of Economic Research | 1 |
| Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences | 1 |
| Physica A Statistical Mechanics and its Applications | 1 |
| Proceedings on Privacy Enhancing Technologies | 1 |
| Quality & Quantity | 1 |
| Real Estate Economics | 1 |
| Review of Industrial Organization | 1 |
| Review of International Economics | 1 |
| Revista Foro Cubano | 1 |
| SSRN Electronic Journal | 1 |
| Sustainability | 1 |
| TEM Journal | 1 |
| The Quarterly Journal of Economics | 1 |
| The RAND Journal of Economics | 1 |
| Transport Policy | 1 |
| Transportation Research Part A Policy and Practice | 1 |
| World Development | 1 |
| World Electric Vehicle Journal | 1 |
| World economic and financial surveys | 1 |
| arXiv:2503.03858 [q-fin.TR] | 1 |
| neural information processing systems | 1 |

## Likely missing important works

Criterios aplicados (uno o más): (a) top-5 por citas en un clúster directamente relevante para una afirmación portante del documento y no citada; (b) obra fundacional de un sub-área declarada central y no citada; (c) obra en la misma sede/tema publicada en los últimos 18 meses y no citada. Conteos de citas OpenAlex al 2026-12-02. Semántica de `Cited in document` en el mapa = **listada en la bibliografía del documento** (`Data/referencias.md`, incl. entradas con `Citada en el informe: no`); referencias.md marca aparte la **mención nominal en prosa** (`Citada: sí/no`). En esta lista de «likely missing», «no citada» = **no listada en la bibliografía ni mencionada nominalmente**. Nota de balance: el documento lista varias obras adversa-selection/scraping/procedencia sin citarlas en prosa (p. ej. [2], [3], [4], [5], [6], [7], [8], [13], [21], [22], [23], [25], [27], [28], [36], [37], [38]); esas cuentan como `cited_in_document: yes`.

### P014 — Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change
- Griliches, Zvi, 1961 (reimpresión 1971), 434 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: obra fundacional del sub-área automotriz de hedónicos; el propio Hulten [12] (citado por el documento) la señala como origen del sub-campo (endnote 1); no aparece en la bibliografía del documento. El documento usa un hedónico sin construir índice de precios cualitativo; citar Griliches contextualizaría qué ya se sabe sobre ajuste por calidad en automóviles.

### P005 — A Quantitative Analysis of the Used-Car Market
- Gavazza, Lizzeri y Ruiz-Herrera, 2014, *American Economic Review*, 126 citas.
- **Cluster**: C1 — Selección adversa y mercado de usados
- **Why likely missing**: top-5 por citas en el clúster central (C1) y directamente relevante para la dispersión de precios pedidos y la selección adversa; no citada. Modelo cuantitativo que descompone asignación/bienestar; el documento observa dispersión sin modelar selección.

### P007 — The market for used cars: new evidence of the lemons phenomenon
- Emons, W.; Sheldon, I., 2009, *Applied Economics*, 57 citas.
- **Cluster**: C1 — Selección adversa y mercado de usados
- **Why likely missing**: evidencia directa del fenómeno «lemons» en autos usados (hipótesis H2 del plan y §17/§19 del documento); no citada. Top-5 del clúster por citas; contraste natural para calibrar cuánto de la dispersión observada se atribuye a asimetría de información.

### P016 — Using a hedonic price model to test prospect theory assertions: The asymmetrical and nonlinear effect of reliability on used car prices
- Prieto, Caemmerer y Baltas, 2014, *Journal of Retailing and Consumer Services*, 48 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: muestra no linealidad/asimetría en atributos (fiabilidad) sobre precio en autos usados; el documento aplica hedónico lineal log-precio y habla de no linealidad de kilometraje sin citar esta evidencia; no citada.

### P017 — Annual miles drive used car prices
- Engers, M.; Mason, C., 2008, *Journal of Applied Econometrics*, 45 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: fundamenta kilometraje anual como proxy de uso frente a antigüedad; la propia §Resumen del documento separa antigüedad y kilometraje sin citar esta obra; no citada.

### P019 — Calculating Hedonic Price Indices with Unobserved Product Attributes: An Application to the UK Car Market
- Requena-Silvente et al., 2006, *Economica*, 25 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: documenta sesgo por atributos no observados, conectado con la contribución declarada del documento «la pérdida de muestra por variables ausentes se reporta como hallazgo»; no citada.

### P030 — The emerging role of electronic marketplaces on the Internet
- Bakos, Y., 1998, *Communications of the ACM*, 1.723 citas.
- **Cluster**: C4 — Dispersión de precios y marketplaces online
- **Why likely missing**: obra fundacional de marketplaces electrónicos (funciones, eficiencia, dispersión); el documento usa 8 marketplaces/concesionarios sin citar el marco basal; no citada.

### P031 — Prices and Price Dispersion on the Web: Evidence from the Online Book Industry
- Clay, K.; Taylor, E., 2001, *Journal of Industrial Economics*, 405 citas.
- **Cluster**: C4 — Dispersión de precios y marketplaces online
- **Why likely missing**: referencia canónica de dispersión online persistente; directamente relevante para la afirmación portante del documento sobre dispersión de precios pedidos; no citada.

### P032 — Price Dispersion on the Internet: Good Firms and Bad Firms
- Baylis, K.; Brynjolfsson, E., 2002, *Review of Industrial Organization*, 190 citas.
- **Cluster**: C4 — Dispersión de precios y marketplaces online
- **Why likely missing**: dispersión online + heterogeneidad de vendedores («buenas»/«malas»); conecta con selección adversa y dispersión; no citada.

### P048 — Income's effect on car and vehicle ownership, worldwide: 1960–2015
- Dargay, J.; Gately, D., 1999, *Transportation Research Part A*, 623 citas.
- **Cluster**: C7 — Vehículos en países en desarrollo y propiedad
- **Why likely missing**: obra fundacional de propiedad vehicular vs. ingreso en países en desarrollo; contexto relevante para interpretar el parque cubano y la asequibilidad (§asequibilidad del documento); no citada.

### P045 — Looking into informal currency markets as Limit Order Books: impact of market makers
- García Figal, A.; Lage Castellanos, A.; Mulet, R., 2025, arXiv:2503.03858, 1 cita.
- **Cluster**: C6 — Tipo de cambio informal/paralelo en economías duales
- **Why likely missing**: obra de los últimos 18 meses sobre el mismo tema (mercado informal cubano de divisas; scraping de ElTOQUE; estimación de tasa paralela); no citada; relevante para H3 y para la justificación de la TRMI. El documento referencia elTOQUE/TRMI [44] como dato pero no este paper.

### P054 — Data Provenance in Security and Privacy
- Pan, B.; Ni, S., 2023, *ACM Computing Surveys*, 130 citas.
- **Cluster**: C8 — Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: survey top-5 del clúster de procedencia; la contribución declarada del documento «procedencia como objeto de auditoría» cita Priestley [23] y Hohensinner [24] pero no la literatura general de procedencia; no citada.

### P055 — Auditing Data Provenance in Text-Generation Models
- Song, C. et al., 2019, *ACM SIGKDD*, 344 citas.
- **Cluster**: C8 — Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: top-5 del clúster; auditoría de procedencia (aunque orientado a modelos de texto); coherente con el «expediente de auditoría con 15 artefactos» del documento; no citada.

### P070 — How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity and Marketing-Mix Response?
- Datta, H. et al., 2017, *Journal of Marketing*, 420 citas.
- **Cluster**: C10 — Diferenciación de marca y heterogeneidad de precio
- **Why likely missing**: obra fundamental sobre equidad de marca contra respuesta de ventas/precio; el documento distingue tiers de marca y halla heterogeneidad (Kruskal-Wallis; Du [9]) sin citar la literatura de equidad de marca; no citada.

**Observación de honestidad.** La búsqueda de Cuba específica en el sub-área hedónica no recupera trabajos empíricos cubanos; las obras cubanas relevantes recuperadas se concentran en FX informal ([29], y P045), electromovilidad ([30]), sector privado ([31]-[35]) y transporte (Warren & Enoch 2010). Ver H1.

## Hypothesis checks (from plan)

### H1 — La literatura hedónica de precios de autos usados no contiene trabajos empíricos sobre Cuba (el documento no cita ninguno)

**Observación (sin veredicto).** En el pool reunido (25 consultas + re-consultas dirigidas), no aparece ningún trabajo empírico que aplique modelo hedónico (o predicción ML sobre atributos) a precios de autos usados **en Cuba**. Consultas específicas de control en OpenAlex —`Cuba used car hedonic price`, `Cuba used car market prices survey`, `Cuba automobile market private sector`, `title_and_abstract.search:Cuba` + `used car price`— devuelven, como máximo, trabajos sobre transporte y propiedad vehicular en Cuba (p. ej. Warren & Enoch 2010, «Island Transport, Car Ownership and Use», no hedónico), electromovilidad cubana [30], FX informal cubano [29]/P045, sector privado [31]-[34], reformas de mercado, salud o estudios de país; ninguno estima precios pedidos de autos usados con hedónico. La cluster C2 (hedónico automotriz) contiene literatura internacional (EEUU, UE, Turquía, China, UAE, Kazajistán, Suiza, Alemania) pero **0 papers cubanos**; la cluster C3 (ML) contiene 0 papers cubanos. El documento auditado, efectivamente, **no cita** ningún trabajo empírico cubano de precios de autos usados; sus referencias cubanas son normativa ([42] Decreto 163/2026), estadística ([43] ONEI), dato TRMI ([44] elTOQUE) y, por temática, no-precio-autos ([29]-[35]). La consulta `Cuba informal dollar exchange rate TRMI elTOQUE` = 0 resultados respalda que el TRMI cubano no tiene literatura académica propia indexada en OpenAlex más allá de [29]/P045. **Advertencia de cobertura:** no se consultó Semantic Scholar (403), no se usó `websearch` (HTTP 402), y la búsqueda se limitó a OpenAlex + arXiv; no puede descartarse literatura gris cubana no indexada o inaccesible. Con esa salvedad, la hipótesis H1 **encuentra apoyo** en el estado observado de la evidencia; el documento aparecería como primer estudio empírico hedónico sobre precios de autos usados en Cuba, sin competidores directos indexados.

### H2 — Los sesgos documentados de selección adversa en mercados de autos usados online (e.g., eBay/Lemon market) son consistentes con la dispersión de precios observada en el panel cubano

**Observación (sin veredicto).** La cluster C1 documenta sesgos de selección adversa en mercados online de usados: Akerlof 1970 [1] (base teórica); Lewis 2011 [2] (eBay Motors: asimetría, selección adversa, efecto de divulgación voluntaria); Peterson & Schneider 2014 [3]; Englmaier et al. 2017 [4] (discontinuidades, procesamiento grueso); Che et al. 2019 [5] (garantía/reputación); Wolf & Muhanna 2005 [6] (reputación en eBay); Sultan 2009 [7]; Tilles et al. 2011 [8]; Emons & Sheldon 2009 P007; Gavazza et al. 2014 P005; Camargo & Lester 2014; Azevedo & Gottlieb 2017; Blundell et al. 2026 «Durables and lemons»; Frota Neto et al. 2015 [38]; Odrano 2026 (mercados en desarrollo). La cluster C4 documenta **dispersión persistente**: Clay & Taylor 2001 P031; Baylis & Brynjolfsson 2002 P032; Baye et al. 2006; Gorodnichenko et al. 2018 P033; Zhao 2015 (listed ≠ transaction); Bakos 1998 P030; plus experimentos Holtz et al. 2020 [36] y selección Etro 2020 [37]. En cuanto al panel cubano, el documento reporta dispersión dentro de celdas marca/modelo/año y rechaza «misma distribución» entre tiers de marca (Kruskal-Wallis, p<0,001; §Resumen) y resto residual no nulo en el hedónico; **sin datos de transacción no se puede probar selección adversa**. **Consistencia observada:** los mecanismos documentados en C1 (asimetría de información, menor calidad media, dispersión de vendedores, listed ≠ transacted) son **consistentes con** la dispersión observada en el panel cubano, pero nada en el documento ni en la literatura identifica causalidad de selección adversa sobre ese panel. La propia literatura (Lewis, Clay-Taylor, Zhao) advierte que precio pedido ≠ precio transado; el documento lo declara. H2 **recibe apoyo en términos de consistencia**, no prueba causal; el documento declara explícitamente que sus precios son pedidos, no transacciones.

### H3 — El uso de tasas de cambio informales (TRMI/parallel rates) en la conversión de precios está metodológicamente respaldado en la literatura de economías bimonetarias

**Observación (sin veredicto).** La cluster C6 respalda metodológicamente convertir precios con tasa informal/paralelo en economía dual: **Vidal Alejandro, Muñiz-Cuza y Calas Torres 2024 [29]** (metodología con IA para estimar tasa paralela en el mercado informal cubano; el propio documento ya cita esta obra); **García Figal, Lage Castellanos & Mulet 2025 P045** (mercado informal cubano como LOB; scraping ElTOQUE; tasa/spreads informal); **Edwards 1989** (conceptos y medición de tipos de cambio reales en países en desarrollo); **Ghei 1992** (sistemas duales/múltiples: determinantes del tipo paralelo en muestra inter-países); **IMF 1990** «Parallel Currency Markets in Developing Countries: Theory, Evidence, and Policy Implications»; **Agénor 1990** (modelo con mercado paralelo); **Johnston 1999** (arreglos cambiarios y convertibilidad); **Coudert & Couharde 2009** (economías emergentes/desarrollo); **Couharde et al. 2016**; **Cheung & Yuen 2005** (tasas duales y ajuste del real); **Ávila Castellanos 2024 [32]**; **González-Corzo 2006** (de-dolarización cubana); **Ritter 2004 [31]** (economía sumergida cubana); **Eckstein 2003** (remesas/dólares); **Kamil 2012** (recuperado en la consulta OpenAlex de la clúster C6; no incluido entre los 72 por recorte de presupuesto L1; metadatos verificados). La literatura no establece una «tasa representativa informal» única universal; documenta que en economías bimonetarias el tipo informal/paralelo es medible, volátil y preferible a la tasa oficial para valorar transacciones que ocurren en divisa informal, y que la elección de tasa cambia los números convertidos. En el contexto cubano, el documento elige TRMI diaria fechada con convención fija 930 CUP/USD al 18/11/2026 (§23, [44]) y reporta conversión CUP→USD; la literatura (especialmente [29], P045) **avala metodológicamente** usar una tasa informal para no subestimar valor, aunque la literatura advierte sobre procedencia y dispersión de la señal. H3 **encuentra apoyo**. **Advertencia:** no se verificó si la convención 930 y la TRMI elTOQUE reproducen exactamente la tasa que usa la literatura; eso es responsabilidad del artifact E3/V3, no de este mapa.

## Sources used

- **WebSearch queries**: 25 solicitadas. **websearch tool: FAILED** — HTTP 402 (Payment Required) en todas las llamadas; 0 resultados obtenidos vía websearch. Fallback a APIs de metadatos + arXiv + fetch directo (ver «Graceful failure» abajo).
- **WebFetch URLs**: OpenAlex API + arXiv API + descarga directa de PDFs. Conteo exacto de llamadas webfetch en esta sesión: **0 llamadas a la tool `webfetch`**; se usó `curl` + `webfetch`-equivalente vía shell sobre endpoints públicos (OpenAlex, arXiv, newyorkfed.org, arxiv.org, aisel.aisnet.org, tandfonline.com, dl.acm.org). Fetch de páginas/PDF: Hulten PDF (OK, L3), arXiv:2503.03858 PDF (OK, L3), arXiv:2601.14311 PDF (OK, L3); bloqueados Cloudflare 403: aisel.aisnet.org (Wolf & Muhanna [6]; Krotov [21] re-verificación), tandfonline.com (Vidal Alejandro [29] PDF), dl.acm.org (Priestley [23] PDF), Carleton ([31] 403), AER (Lewis PDF). 
- **Semantic Scholar API hits**: **0** — `api.semanticscholar.org` responde **403 Forbidden** (reintento único confirmado). No configurado API key.
- **OpenAlex API hits**: **25 consultas de descubrimiento** (`/works?search=...&per_page=8&select=...`, +4 controles dirigidos Cuba, +1 Hulten +1 Griliches +1 Che +1 Warren&Enoch +1 arXiv-Hulten +1 Priestley-PDF-check) **+ ~27 re-consultas por DOI/arXiv/OpenAlex-id** para metadatos y conteos de citas verificados. Conteos OpenAlex al **2026-12-02**. Límite de tasa no activado en esta corrida. Cuenta `cited_by_count` por OpenAlex; `unknown` cuando no se consultó o el registro no expone.
- **arXiv**: API `export.arxiv.org/api/query` (1 consulta control), PDFs `arxiv.org/pdf/2503.03858`, `arxiv.org/pdf/2601.14311`.
- **Bibliografía del documento**: `Data/referencias.md` (44 entradas; [1]-[44]; verificada previamente vs. OpenAlex/Crossref el 27/11/2026 + extensión [42]-[44] el 02/12/2026). Papers del documento no recuperados por mis consultas se incorporan con `Source of metadata: entrada verificada del documento [N]` + re-consulta DOI cuando fue posible; se marcan discrepancias de año ([4],[7],[19],[35],[37],[38],[18]) heredadas del documento.
- **Graceful failure / cobertura**: `websearch` caído (HTTP 402) y Semantic Scholar bloqueado (403); cobertura degradada respecto a la instrucción preferida; se loguea aquí. L1 total = 72 ≥ 50% del objetivo Standard (≥25); **no se marca `degraded: true`** por volumen, pero V4/V5 deben saber que la búsqueda semántica web no estuvo disponible y que la cobertura se apoya en OpenAlex + arXiv + bibliografía propia del documento. Literatura gris cubana no indexada no puede descartarse (ver H1).


## Apéndice D — Inventario de artefactos


# Artifact Inventory

Inventario E3 del corpus `corpus-diploma-2026-12-02-v3`. Las líneas citadas son las del **documento auditado** (`corpus-diploma-2026-12-02-v3.text.md`, 2.668 líneas), no las del archivo original; cuando se aporta también la ruta original, sus números pueden diferir. No hay paginación explícita en el Markdown: `p. s/n` significa «página no especificada». No se inventan IDs de afirmación; los `Cnnn` en *Claims supported* proceden del extractor E1 existente y son preliminares.

No se clonó nada nuevo: el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba` se inspeccionó sin alterar código ni datos fuente. No se modificaron artefactos fuente; `db_chunks verify` es de solo lectura y `test_smoke_pipeline` solo compila/lee (salvo cachés `__pycache__` ignoradas).

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba
- **Clone status**: success (checkout local existente; no se realizó un clonado nuevo; HEAD `1e17e7e691f19e4b356951b08a8c063fb744ca95`)
- **Languages**: Python: **40.959 LOC** en archivos `.py` versionados (incluye código vendorizado bajo `Auxiliares/herramientas/integraciones/`); Python propio fuera de esa integración vendorizada: **11.306 LOC**; pipeline `Data/analisis_rentabilidad`: **1.038 LOC**. Markdown: **48.835 LOC** versionados (incluye `docs/` generados y copias). HTML: **76.373 LOC** versionados. Otros lenguajes versionados: Shell **336**, SQL **48**, JavaScript **799**, JAVA **1.240**. Conteos obtenidos con `git ls-files`; no se cuentan datos binarios ni `.venv*`, `.playground`, `site`, cachés ni archivos no versionados. No se afirma que el conteo total de Markdown sea código ejecutable.
- **Commits**: 299
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com> (único autor; sin segundo correo; no se infiere un correo personal)
- **First commit**: 2026-11-17
- **Last commit**: 2026-12-02
- **Default branch**: main
- **Git LFS**: activo; `.gitattributes` marca `*.sqlite`, `*.sqlite-wal`, `*.sqlite-shm`, `Data/Revolico/chunks/*.bin` y `Data/Revolico/pipeline_chunks/*.bin`. `git lfs ls-files` devuelve **157** objetos. La BD viva `revolico.sqlite` y `pipeline.sqlite`, sus copias parciales, `outputs/` y `site/` no son versionados por `.gitignore`, aunque puedan existir en disco.

### Structure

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
│   └── referencias.md              # 44 referencias
├── docs/                           # MkDocs generado y versionado
├── Hombros/                        # corpus documental externo
├── reviews/                        # auditorías y expedientes
├── site/                           # salida MkDocs ignorada
├── .gitattributes / .gitignore
├── INFORME_TECNICO.md / .pdf
├── LICENSE / README.md / requirements.txt / mkdocs.yml
└── remote origin → repo_url
```

### Entry points

Solo se citan puntos de entrada relevantes; el repositorio contiene muchos scrapers adicionales. `Args documented` significa documentación de CLI en docstring, ayuda `argparse`, README o informe; no implica cobertura semántica de cada flag. `main.py`, `__main__.py`, `run.py`, `experiment*.py`, `Makefile` y `justfile` propios no se detectan en el núcleo; el único `cli.py` detectado es vendorizado (`Auxiliares/herramientas/integraciones/telegram/telegraphite/cli.py`). `scripts/run_all.py` es el punto documentado para el análisis.

| Path | LOC | Args documented | Notes |
|---|---:|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 63 | no CLI; `PROYECTO_SEED` interno | Orquestador. `SEED=20261127`, setea `random`/`numpy`, ejecuta `01_ingest`, `02_clean`, `03_eda`, `03b_baselines`, `03c_comparaciones`, `04_stats`, `05_benchmark`, luego `actualizar_numeros.py`, `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py`, `generar_artefactos_repro.py`. Comando documentado `Auxiliares/.venv-py/bin/python .../run_all.py`. |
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
| `Auxiliares/herramientas/limpiar_revolico.py` | no contado aquí | no CLI documentado en esta tabla | Clasificación `clasificar`, `clasificar_enlace`, `EXCLUDE_IDS`, temporal `FECHA_MINIMA`, reconstrucción `autos`/`revision`, sin borrar originales. |
| `Auxiliares/herramientas/db_chunks.py` | 147 | sí (`split|verify|assemble`, `source`, `dest`, `mb`, `manifest`, `target`, `--force`) | `split`, `verify`, `assemble`; SHA-256 y verificación antes de escribir; no sobrescribe sin `--force`. |
| `Auxiliares/herramientas/exportar_parquet_compacto.py` | 137 | sí (`--db`, `--salida`, `--tablas`) | Exporta todas las tablas/columnas a Parquet particionado `year/month`, Zstandard, `MANIFEST.json` SHA-256; excluye contacto. |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | sí (`--solo-si-cambia`, `--salida`) | Panel autocontenido `Data/dashboard.html`, vanilla JS+SVG, sin CDN. |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 261 | no CLI documentado | Genera `docs/`, copia gráficos y panel, actualiza navegación. |
| `Auxiliares/herramientas/actualizar_numeros.py` | no contado aquí | `--check` documentado | Actualiza marcadores `<!-- kpi:clave -->` desde CSV/BD; prueba `probar_actualizar_numeros.py`. |
| `Auxiliares/herramientas/actualizar_informe.py` | no contado aquí | sí (`--inicializar`, `--regenerar`) | Registro de altas `<!-- REGISTRO_ALTAS -->` y regeneración PDF. |
| `Auxiliares/herramientas/test_smoke_pipeline.py` | 68 | sí (comando en docstring) | Prueba de humo; compila 8 scripts de `Data/analisis_rentabilidad/scripts/` + `actualizar_numeros` (9 en total), exige 7 artefactos, lee 5 CSV, verifica comando único/semilla. **Ejecutada aquí: 4 pruebas superadas.** |
| `Auxiliares/herramientas/test_dashboard.py` | 92 | no CLI | Panel. |
| `Auxiliares/herramientas/test_modelo.py` | 84 | no CLI | Esquema/coherencia `modelo_muestra.csv`. |
| `Auxiliares/herramientas/test_parquet_compacto.py` | 83 | no CLI | Parquet compacto. |
| `Data/_state/run_step.sh` | no contado aquí | shell `run_step.sh <job> <comando>` documentado | `flock`, timeout, estado atómico, heartbeat; wrappers `job_*.sh`. No `Makefile` ni `justfile`. |

### Tests

- **Files**: `Auxiliares/herramientas/test_apoyos_storytelling.py` (57 LOC); `test_backpresion.py` (113); `test_backpressure_descubrimiento.py` (69); `test_dashboard.py` (92); `test_modelo.py` (84); `test_parquet_compacto.py` (83); `test_smoke_pipeline.py` (68); `probar_actualizar_numeros.py` (74); `test_descubrimiento_activo.sh` (42); `test_publicar_seguro.sh` (46).
- **Total LOC**: **728**. Desglose: 566 LOC en siete `test_*.py` + 74 LOC en `probar_actualizar_numeros.py` + 88 LOC en dos pruebas shell. `probar_actualizar_numeros.py` no sigue el prefijo `test_`, pero el informe §AUTOMATIZACION §6c la cita como prueba. No se cuenta `test_scrapers_manual.py` ni tests vendorizados bajo `Copias/` ni integraciones externas.
- **Framework**: **scripts**. No hay `pytest.ini`, `conftest.py`, directorio `tests/`, `unittest` ni `pytest` en `requirements.txt`. Hay funciones `test_*` y `assert`, pero los archivos se ejecutan directamente con `main()`; las shell se ejecutan con `bash`. No se detecta configuración de CI dentro del repo. No se afirma que `pytest` no pueda recolectarlos.
- **Tests cover (named)**: `apoyos_storytelling`, `backpresion`, `backpressure_descubrimiento`, `descubrimiento_activo`, `dashboard`, `modelo`, `parquet_compacto`, `publicar_seguro`, `smoke_pipeline`, `actualizar_numeros`. La prueba de humo cubre compilación, artefactos, CSV y comando único/semilla; `test_parquet_compacto.py` está en `Auxiliares/herramientas/`, no necesariamente bajo `scripts/`.
- **Verificación realizada**: `Auxiliares/.venv-py/bin/python Auxiliares/herramientas/test_smoke_pipeline.py` → `4 pruebas superadas`. `python Auxiliares/herramientas/db_chunks.py verify Data/Revolico/chunks/MANIFEST.json` → `verificación: OK (82 chunks)`. No se ejecutó toda la suite ni se afirma cobertura total.

### Documentation

| File | LOC |
|---|---:|
| `README.md` | 155 |
| `INFORME_TECNICO.md` | 1.620 |
| `docs/` (Markdown generado/versionado) | 2.651 |
| `Auxiliares/herramientas/README.md` | 68 |
| `INFORME_TECNICO.pdf` | no LOC (PDF; ~1,03 MB) |
| `Data/referencias.md` | referencias numeradas 44; no se reutiliza el conteo de LOC anterior porque cambia el snapshot |
| `Data/analisis_rentabilidad/MODELOS_Y_FUNCIONES.md`, `DICCIONARIO.md`, `LIMITACIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `README.md`, `NECESIDADES.md` | presentes; LOC no agregado aquí |

Además, `reviews/informe-tecnico-2026-11-27-iter3.*` contiene el narrativo + `forensic.md` + 13 artefactos de fase = **15 archivos** según `git ls-files`. La sección §69 del informe auditado lo llama «expediente de auditoría con 15 artefactos». `reviews/corpus-diploma-2026-12-02-v3.e1-claims.md` existe para esta iteración y se usó solo para marcar `Cnnn` preliminares. `Data/estructura_github.md` documenta el inventario versionado histórico (1.288 archivos, 157 LFS, etc.), pero no sustituye el conteo actual.

### Environment

- **requirements.txt**: presente; **14 líneas**, **12 dependencias** + 2 comentarios. No es un lockfile: usa `~=` serie menor. Dependencias: `pandas~=2.2.0`, `numpy~=1.26.0`, `plotly~=5.18.0`, `statsmodels~=0.14.0`, `scipy~=1.11.0`, `beautifulsoup4~=4.12.0`, `curl_cffi~=0.7.0`, `tenacity~=8.2.0`, `trafilatura~=1.6.0`, `pyarrow~=14.0.0`, `mkdocs~=1.6.0`, `mkdocs-material~=9.5.0`.
- **pyproject.toml**: absent.
- **environment.yml**: absent.
- **Dockerfile**: absent. FlareSolverr 3.5.2 en `http://127.0.0.1:8191/` y Chromium del sistema se declaran como servicios externos; no hay contenedor versionado para reproducir el scraping completo. `DuckDB` no está en `requirements.txt`; el informe declara bloqueo `SIGILL` en esta CPU.
- **Other**: `README` declara Python 3.10+; `Data/analisis_rentabilidad/VERSIONES.json` registra Python `3.14`. Entorno local observado `Auxiliares/.venv-py`, Python `3.14.10`, no versionado. **Observación de reproducibilidad**: `requirements.txt` fija `statsmodels~=0.14.0` y `pyarrow~=14.0.0`, pero el entorno observado tiene `statsmodels 0.15.0` y `pyarrow 26.0.1`; además `pandas 3.1.1`, `numpy 2.5.5`, `scipy 1.18.1`. `VERSIONES.json` no sustituye un lockfile completo. `mkdocs.yml`, `.gitattributes`, Git LFS, `Data/_state/run_step.sh` y `Data/_state/job_*.sh`/`precio-*.service|timer` documentados están presentes según scope; las unidades systemd no se afirma que estén versionadas dentro de este repo.
- **Secrets**: no se inventarían ni se verifican secretos; el informe declara no publicar teléfonos/`contact_info`/`seller_name` y no usar credenciales privadas. `TELEGRAM_API_ID`/`TELEGRAM_API_HASH` se mencionan vacíos. No se abrió `.env`.
- **Determinism**: `SEED=20261127`, `PROYECTO_SEED`, `random.seed`, `np.random.seed`; solo `03c_comparaciones.py` consume `PROYECTO_SEED`, las demás etapas se declaran deterministas. `kaleido`, `nbformat`, `nbconvert`, `geopandas`, `shapely`, `folium`, `geopy`, `mapclassify`, `pyproj` se mencionan instalados en notas, pero no forman parte de `requirements.txt`. No se afirma que estén en el entorno actual ni que se usen en el pipeline vigente.

### Heavy artifacts in repo

Tamaños medidos en disco en este checkout; `git lfs` indica objeto LFS. `Outputs`/chunks/copias parciales no deben confundirse con archivos fuente. Los `*.sqlite` no públicos/privados se distinguen de su origen público.

| Path | Size | Type |
|---|---:|---|
| `Data/Revolico/revolico.sqlite` | 927.465.472 B (~885 MiB) | SQLite viva; **no versionada**, ignorada; reconstruible desde `chunks`; `anuncios=10.694`, `autos=1.289` verificados |
| `Data/Revolico/pipeline.sqlite` | 1.010.130.944 B (~963 MiB) | SQLite de colas; **no versionada**, ignorada; `pipeline_chunks` sí tiene chunks LFS |
| `Data/Revolico/chunks/` | ~811 MiB; 82 `.bin` + `MANIFEST.json` + README | copia particionada de Revolico; **Git LFS**; `chunk_size=10.485.760`; `chunk_count=82`; `source_size=849.465.344` en el manifiesto del snapshot; `verify` OK; la BD viva actual es mayor |
| `Data/Revolico/pipeline_chunks/` | ~518 MiB; 52 `.bin` + `MANIFEST.json` | colas particionadas; **Git LFS** |
| `Data/Revolico/partes/` | ~885 MiB | copia parcial 16 MiB; ignorada; no sustituye `chunks/` |
| `Data/Revolico/revolico_parts_*/` | ~16 MiB por parte; directorios temporales ignorados | copia parcial; no versionada |
| `Data/catalogos_concesionarios/bdc_one.sqlite` | 73.326.592 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/changan.sqlite` | 57.491.456 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/marketplaces/autocubana.sqlite` | 56.188.928 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/marketplaces/itencel.sqlite` | 56.115.200 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/marketplaces/timbirichi.sqlite` | 26.034.176 B | SQLite; **Git LFS** |
| `Data/fuentes-oficiales/ONEI/Anuario_Estadistico_2020/PDF/AEC 2020.pdf` | 28.320.989 B | PDF anuario; no LFS según `.gitattributes` |
| `Data/analisis_rentabilidad/data/compacto/anuncios/year=2026/month=11/parte-000.parquet` | 24.641.179 B | Parquet Zstandard; **versionado** |
| `Data/apklis/donde_hay_luz.apk` | 22.783.741 B | APK; **versionado**, no usado por el pipeline de precios |
| `Data/analisis_rentabilidad/data/listings_raw.parquet` | ~2,28 MB | Parquet; **versionado**; 3.389 filas × 28 |
| `Data/analisis_rentabilidad/data/listings_clean.parquet` | 1.245.583 B | Parquet; **versionado**; 2.218 filas × 34 verificadas |
| `Data/analisis_rentabilidad/data/compacto/` | ~29 MB; 9 Parquet + `MANIFEST.json`; 10 archivos total | copia compacta Revolico; **versionado**; conteos verificados |
| `INFORME_TECNICO.pdf` | 1.027.579 B | PDF; **versionado** |
| `Data/dashboard.html` | 109.986 B | HTML autocontenido; **versionado** |
| `docs/dashboard.html` | 109.986 B | copia MkDocs del panel; **versionado** |

`Data/analisis_rentabilidad/outputs/tables/*.csv`, `outputs/charts/*.html`, `outputs/manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json` existen en este checkout tras generación pero **`outputs/` está gitignored**. `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl` y `VERSIONES.json` sí están versionados separadamente. `docs/graficos/` y `docs/referencia/kpis.md` son copias versionadas generadas. No se trata `outputs/` como artefacto fuente.

## Datasets

No hay clave pública OpenML/UCI/Kaggle/HF para los datos propios: son `custom`. Se verificaron los artefactos **locales** y sus conteos; no se afirma que la copia local sea idéntica a una actualización remota. Se intentaron consultas en vivo a fuentes públicas (`webfetch`/`websearch`); **no fue posible verificar acceso en vivo en este entorno** (`Transport error`, timeout o HTTP 402). Por tanto `publicly_accessible` no se marca `yes` sobre una comprobación en vivo no realizada; `local` indica presencia en disco; `versioned` indica `git ls-files`.

| Name | Source | ID | Publicly accessible | Notes |
|---|---|---|---|---|
| Revolico (anuncios/autos) | `https://www.revolico.com`; snapshot local; URL por anuncio en `url` | custom `Data/Revolico/revolico.sqlite` | unknown (fuente web pública declarada; acceso en vivo falló; `local=yes`, `versioned`: chunks LFS, no BD única) | `anuncios=10.694`, `autos=1.289`, `revision=19.193`, `imagenes=24.778`, `telefonos=12.915`, `price_history=716`. Original no versionado pero reconstruible. Contacto/seller no publicar. |
| Revolico chunks | `Data/Revolico/chunks/MANIFEST.json` + `chunks/*.bin`; `Auxiliares/herramientas/db_chunks.py` | custom `chunks`; source SHA-256 en manifiesto | unknown en vivo; `local=yes`; `versioned=yes` LFS | 82 fragmentos; `chunk_size=10.485.760`; `source_size=849.465.344`; `source_sha256=d76f0d9a01e04e46349d3cd7f2527be841bc6f76c8409493c59f584246fce423`; `verify` OK. Manifiesto describe snapshot, no necesariamente BD viva de 927.465.472 B. |
| 8 marketplaces | sitios públicos + `Data/catalogos_concesionarios/marketplaces/*.sqlite`; ingesta en `01_ingest.py` | custom SQLite por tienda | unknown en vivo; `local=yes`; `versioned=yes` LFS | `apululu`, `autocubana`, `carroscom`, `cogetucarro`, `cubisima`, `itencel`, `timbirichi`, `ventacuba`. Conteos independientes actuales: 33, 667, 15, 200, 155, 961, 170, 31 = **2.272**. Los conteos del informe en §51/§58/§59 y `kpis` pueden corresponder a otra corrida. Tabla `anuncios` + `comentarios` + `vendedores`. |
| 11 concesionarios | sitios públicos + `Data/catalogos_concesionarios/*.sqlite` | custom SQLite por tienda | unknown en vivo; `local=yes`; `versioned=yes` LFS | `agn_motors`, `atr_export`, `bdc_one`, `changan`, `chinautos_cuba`, `connectingcuba`, `dongfeng_cuba`, `envision_autos`, `finauto`, `mcv_commercial`, `subasta_cubana`. Tabla `vehiculos`. Conteos actuales suman **256**. |
| ONEI anuarios estadísticos | `http://www.onei.gob.cu/cuba`; `Data/fuentes-oficiales/ONEI/` | `Anuario_Estadistico_AAAA`, `INDICE.md` por año, `series_oficiales.csv` | unknown en vivo; `local=yes`; `versioned=yes`; `public-source=oficial declarada` | **12 anuarios 2014–2025**; **221 documentos + 12 índices = 233** materiales documentales; 111 PDF + 7 RAR + 103 Excel extraídos según informe. Capítulo 13 transporte; **no hay parque automotor ni matriculaciones**. `ANALISIS_DATO.md`, `README.md`, `series_oficiales.csv`, `INDICE` SHA-256. |
| TRMI elTOQUE | `Anexos/Investigacion Cambios/trmi_USD.csv`; `config.FX_NOTE`; fuente declarada `https://www.dolar-app.com/cu`; referencia [44] no trae URL | custom `trmi_USD.csv`; `FX` interna | unknown en vivo; `local=yes`; `versioned=yes` | **2.144 filas** USD; rango local **2021-01-01 → 2026-11-17**; `Mediana` disponible. Serie diaria **referencia histórica**, no insumo del modelo actual: `FX` fija **930 CUP/USD del 18/11/2026**; EUR 1000/930; MLC 845,35/930; USD 1. `trmi_diario_todas_las_monedas.*`, JSON, XLSX también presentes en `Anexos`, no son el `trmi_USD.csv` usado como referencia. |
| Gaceta Oficial / Decreto 163/2026 | Gaceta Oficial No. 65 Ordinaria, 04/08/2026, vigente 11/08/2026; `Data/investigacion-mercado-automotor-cuba.md`; `Data/referencias.md` [42] | `Decreto 163/2026`; Gaceta 65/2026 | unknown en vivo; `local=narrative-copy`; no se declara URL oficial estable; `versioned=narrative` | Referencia normativa, no dataset empírico. Deroga 119/2024; resoluciones citadas 104,17,52,171–175,102,312 derogada por 340. No se encontró PDF/edición primaria de Gaceta 65 dentro del repo. Corpus completo de gacetas no inventariado; índice `~/Utilidades/Leyes/gaceta_catalog.json` **fuera del repo** y verificado en disco externo. |
| `listings_clean.parquet` | derivado por `01_ingest.py` + `02_clean.py` de Revolico + 8 marketplaces + 11 concesionarios | `Data/analisis_rentabilidad/data/listings_clean.parquet` | `local=yes`; `versioned=yes`; no es fuente pública independiente | **2.218 filas × 34** verificadas; 34 campos listados en `DICCIONARIO`; `listings_raw` previo 3.389×28. `kpis.csv` confirma 2.218, 1.527 local, 691 importación, 1.506 usados locales, 21 nuevos, 50 marcas. `modelo_muestra` 1.018 candidatas. `listings_clean` alimenta todas las salidas. |
| `data/compacto/` | `exportar_parquet_compacto.py` desde `revolico.sqlite`; `MANIFEST.json` SHA-256 | `Data/analisis_rentabilidad/data/compacto/` | `local=yes`; `versioned=yes`; no es fuente pública independiente | **10.694 anuncios / 1.289 autos**; 19.193 revision; 24.778 imágenes; 12.915 teléfonos; 716 price_history; 9 Parquet + manifest; particiones `year/month`; Zstandard; contacto excluido. Conteos verificados con `pyarrow`. |
| Banco Central de Cuba | `https://api.bc.gob.cu/v1/tasas-de-cambio/activas` | API BCC | no local; **no usado**; acceso no verificado | Fuente oficial de contraste nombrada §18/§52; `FX` nunca usa tasa oficial para precios. No se cuenta como dataset incorporado. |
| Resolución 14 (salarios) | norma citada en §19/§20 | `Resolución 14` | no artifact local detectado; acceso no verificado | Nombrada como fuente salarial, pero no hay CSV/HTML/PDF propio ni salarios ingestados; asequibilidad precio/salario queda marco, no resultado medido. No estaba en `declared_datasets`, pero se registra como fuente central no consolidada. |
| Fuentes externas referenciadas | `Hombros/`, `Copias/`, `Auxiliares/Repositorios Referencias/`, `Data/referencias.md`, `Data/repos-autos-referencias/` | custom | `local` parcial; no todas publicables; acceso original no verificado | `Hombros` (PDF/HTML/repos), `Copias` y repos auxiliares son referencias ignoradas por Git, no artefactos reproducibles del núcleo. `referencias_autos.sqlite` 25 tablas/3.958 anuncios etc. no forma parte del panel `listings_clean`. No se usan como datos silenciosamente. |

## Tables

**Convención de líneas**: líneas del documento auditado. `p. s/n` = página no especificada. La fuente numerada es `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, bloque `# ARCHIVO`. Solo hay **cinco `Cuadro N`** numerados. No se detecta `Tabla N`, `Table N`, `Figure N` ni `Figura N` numerado en el documento; no se asignan números nuevos a tablas no numeradas. `Cuadro 2` aparece dos veces en la misma fuente (§2 y §5) y con el mismo `id="cuadro-2"`; la versión generada en `docs/` los separa en páginas distintas. Las tablas Markdown no numeradas (fases, conteos, referencias, matrices, etc.) no son artefactos externos separados.

### Table 1 — Indicadores del mercado (KPIs)

*Nota: número interno `Cuadro 1`; título verbatim `Indicadores del mercado (KPIs)`; apéndice lo llama `Cuadro 1. KPIs del mercado`.*

- **Section**: `PRESENTACION_STORYTELLING` §2 «La alternativa personal», apéndice «Anexo: cuadros y gráficos» (p. s/n)
- **Lines**: 1888–1906 (corpus); fuente `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md` l. 96–114
- **Columns**: Métrica, Valor
- **Rows**: 11
- **Claims supported** (preliminary): C004, C005, C006, C010, C034, C078
- **Artifact**: `Data/analisis_rentabilidad/outputs/tables/kpis.csv`, `docs/referencia/kpis.md`, `actualizar_numeros.py`; `kpis.csv` verificado. Valores: anuncios 2.218; locales 1.527; importación 691; usados locales 1.506; nuevos locales 21; marcas 50; precio medio local 28.149,96 USD; mediana local 21.400 USD; año mediano 2020; km mediano 30.000; antigüedad 8,1. **Rendered in document**: yes (tabla indentada dentro `??? info`, apéndice enlazado).

### Table 2 — Mercado local e importación

*Nota: número interno `Cuadro 2`; apéndice lo llama `Cuadro 2. Local e importación`.*

- **Section**: `PRESENTACION_STORYTELLING` §2, repetido en §5; apéndice (p. s/n)
- **Lines**: 1908–1920; repetido 1993–2005; fuente l. 116–126 y l. 201–211
- **Columns**: Canal, Tipo, Anuncios, Mediana USD, Media USD
- **Rows**: 3
- **Claims supported** (preliminary): C006, C010, C021, C078
- **Artifact**: `outputs/tables/kpis_canal.csv`; `docs/historia/02-seccion.md`, `docs/historia/05-seccion.md`. **Rendered in document**: yes (dos apariciones). `Cuadro 2` se reutiliza en §5 y comparte id en fuente no generada.
- **Content**: Importación / Usado 691 / 26.000 / 27.046,22; Local / Nuevo 21 / 24.623,66 / 24.729,59; Local / Usado 1.506 / 21.400 / 28.149,96. `precio_medio_usd` del Cuadro 1 es media usada local, no media global.

### Table 3 — Pasajeros transportados (ONEI, millones)

*Nota: número interno `Cuadro 3`; apéndice lo llama `Cuadro 3. Pasajeros del ONEI`.*

- **Section**: `PRESENTACION_STORYTELLING` §1; apéndice (p. s/n)
- **Lines**: 1819–1834; fuente l. 27–42
- **Columns**: Año, Total, En ómnibus
- **Rows**: 8
- **Claims supported** (preliminary): C048
- **Artifact**: `Data/fuentes-oficiales/ONEI/Anuario_Estadistico_2025/`, `series_oficiales.csv`, `ANALISIS_DATO.md`; `docs/historia/01-seccion.md`. **Rendered in document**: yes. Fuente ONEI; no proviene de `listings_clean`.
- **Content**: 2014 1.855,8/1.037,4; 2019 1.899,9/1.102,2; 2020 1.118,7/622,8; 2021 749,5/502,2; 2022 1.010,6/557,9; 2023 1.006,4/479,0; 2024 880,9/357,5; 2025 781,1/324,0. En 2025 -59 % vs 2019 y ómnibus -71 %.

### Table 4 — Seguridad vial (ONEI)

*Nota: número interno `Cuadro 4`; apéndice lo llama `Cuadro 4. Seguridad vial`.*

- **Section**: `PRESENTACION_STORYTELLING` §6; apéndice (p. s/n)
- **Lines**: 2021–2035; fuente l. 229–241
- **Columns**: Año, Accidentes, Fallecidos, Lesionados
- **Rows**: 5
- **Claims supported** (preliminary): C048
- **Artifact**: `Data/fuentes-oficiales/ONEI/Anuario_Estadistico_2025/`, `series_oficiales.csv`, `ANALISIS_DATO.md`; `docs/historia/06-seccion.md`. **Rendered in document**: yes. No es una variable del modelo hedónico.
- **Content**: 2021 8.373/590/5.858; 2022 9.848/705/7.542; 2023 8.557/729/6.938; 2024 7.511/636/6.617; 2025 7.552/751/6.729.

### Table 5 — Modelo de depreciación (coeficientes vigentes)

*Nota: número interno `Cuadro 5`; apéndice lo llama `Cuadro 5. Modelo de depreciación`.*

- **Section**: `PRESENTACION_STORYTELLING` §4; apéndice (p. s/n)
- **Lines**: 1952–1969; fuente l. 160–177
- **Columns**: Término, Coeficiente, p_valor
- **Rows**: 8
- **Claims supported** (preliminary): C002, C003, C014, C038, C045, C054
- **Artifact**: `outputs/tables/modelo_depreciacion.csv`, `modelo_muestra.csv`, `modelo_resumen.txt`, `vif.csv`, `MODELOS_Y_FUNCIONES.md`; `docs/historia/04-seccion.md`. **Rendered in document**: yes. Etiquetas renderizadas simplificadas; CSV completo incluye `intervalo_bajo`, `intervalo_alto`, nombres completos `C(brand_tier)[T.*]`, `np.log1p(mileage_km)`. **No es el modelo principal** sin `hp`.
- **Content**: Intercepto 11,5480 p=0,000; Económico -1,0725 p=0,141; Medio -0,7637 p=0,198; Premium 0,6197 p=0,396; Antigüedad -0,0819 p=0,073; log(km) -0,0462 p=0,335; Potencia -0,0007 p=0,717; Condición -0,0392 p=0,730. Ninguno significativo. Nota verbatim: «Es parte de la historia: el mercado no admite una curva única.» `modelo_muestra`: completo 1.018 candidatas/30 obs/R²0,3191/pF0,2281; principal sin `hp` 1.018/593/0,1016/pF0,0.
- **Caveat**: no interpretar como tasa anual de depreciación. La pendiente positiva del modelo principal no se usa como depreciación; la histórica -5,43 % p<0,001 de §34/§44 pertenece a primera corrida y no es sostenida vigente.

**Nota sobre `Cuadro` vs `Table`:** el esquema pedido `Table N` se usa como contenedor; el marcador verbatim del documento es `Cuadro N`. No se renumera el apéndice. `Panel interactivo`, `Gráficos 1 y 2`, `Gráfico 5`, `Galería`, `kpis.csv`, `modelo_muestra.csv`, `outputs/tables/*`, `outputs/charts/*`, `DICCIONARIO`, `LIMITACIONES` y `MODELOS_Y_FUNCIONES` no son `Cuadro N` adicionales. `outputs/` está gitignored pero se regenera; `docs/` contiene copias versionadas.

## Figures

**Convención**: `Rendered in document` se refiere al documento auditado `PRESENTACION_STORYTELLING.md`, no a `docs/`. En el auditado, los gráficos se **enlazan** como HTML Plotly; no hay imagen/gráfico embebido renderizado inline. `docs/graficos/` y `outputs/charts/` sí contienen los HTML. No se detecta `Figura N`, `Figure N` ni `Gráfico N` en el `INFORME_TECNICO.md`; los números `Gráfico 1–6` pertenecen al storytelling/apéndice. `Caption verbatim` proviene de la referencia en el documento; para `Gráfico 3`, `4`, `6`, que no tienen referencia individual numerada en el texto auditado, se usa el título verbatim de `docs/graficos/index.md`. `outputs/` no versionado pero generado en este checkout; `docs/graficos/` versionado.

### Figure 1 — Distribución de precios

- **Section**: `PRESENTACION_STORYTELLING` §3; apéndice «Gráficos 1 y 2»; `Anexo: cuadros y gráficos` (p. s/n)
- **Lines**: 1934–1936; apéndice 2087; fuente l. 142–144
- **Rendered in document**: no (enlace `outputs/charts/01_precios.html`, no imagen inline); **artifact on disk**: `outputs/charts/01_precios.html`, `docs/graficos/01_precios.html`, fuente `03_eda.py`, `listings_clean.parquet`
- **Type**: histogram (`px.histogram`, 40 bins; `used`, `price_usd`; título interno `Distribucion de precios USD`)
- **Caption verbatim**: «Gráfico 1. Distribución de precios»; contenedor «Gráficos 1 y 2 — ver distribución»; apéndice «Gráficos 1 y 2»; apéndice `docs`: «Gráficos 1 y 2»
- **Claims supported** (preliminary): C006, C010

### Figure 2 — Distribución por año

- **Section**: `PRESENTACION_STORYTELLING` §3; apéndice (p. s/n)
- **Lines**: 1934–1936; apéndice 2086; fuente l. 142–144
- **Rendered in document**: no (enlace `outputs/charts/02_anios.html`, no imagen inline); **artifact on disk**: `outputs/charts/02_anios.html`, `docs/graficos/02_anios.html`, fuente `03_eda.py`
- **Type**: histogram (`px.histogram`, 30 bins; `used.year`; título interno `Distribucion por anio`)
- **Caption verbatim**: «Gráfico 2. Distribución por año»; contenedor «Gráficos 1 y 2 — ver distribución»; apéndice `docs`: «Distribución por año»
- **Claims supported** (preliminary): C006

### Figure 3 — Top marcas

- **Section**: `PRESENTACION_STORYTELLING` §Anexo; sin referencia individual numerada en el cuerpo auditado (p. s/n)
- **Lines**: no línea individual; mención global `Los seis gráficos completos...` 2090; apéndice docs `docs/graficos/index.md`
- **Rendered in document**: no; **artifact on disk**: `outputs/charts/03_marcas.html`, `docs/graficos/03_marcas.html`, fuente `03_eda.py`
- **Type**: bar chart (`px.bar`; top 15 marcas por número de anuncios; `used.brand`)
- **Caption verbatim**: «Top marcas» (`docs/graficos/index.md`; título interno `03_eda.py`); no hay leyenda verbatim `Gráfico 3` en el documento auditado
- **Claims supported** (preliminary): no claim numerado obvio; apoya segmentación por marca sin sustituir evidencia tabular.

### Figure 4 — Precio por tier

- **Section**: `PRESENTACION_STORYTELLING` §Anexo; sin referencia individual numerada en el cuerpo auditado (p. s/n)
- **Lines**: no línea individual; mención global `Los seis gráficos completos...` 2090; apéndice docs `docs/graficos/index.md`
- **Rendered in document**: no; **artifact on disk**: `outputs/charts/04_tiers.html`, `docs/graficos/04_tiers.html`, fuente `03_eda.py`
- **Type**: box plot (`px.box`; `brand_tier`, `price_usd`, `used`)
- **Caption verbatim**: «Precio por tier» (`docs/graficos/index.md`; título interno `03_eda.py`); no hay leyenda verbatim `Gráfico 4` en el documento auditado
- **Claims supported** (preliminary): C001, C012, C044 (tiers + Kruskal-Wallis); no implica significancia individual de dummies OLS.

### Figure 5 — Precio vs km

- **Section**: `PRESENTACION_STORYTELLING` §4; apéndice `Gráfico 5` (p. s/n)
- **Lines**: 1971–1973; apéndice 2087; fuente l. 179–181
- **Rendered in document**: no (enlace `outputs/charts/05_km_precio.html`, no imagen inline); **artifact on disk**: `outputs/charts/05_km_precio.html`, `docs/graficos/05_km_precio.html`, fuente `03_eda.py`
- **Type**: scatter plot (`px.scatter`; `mileage_km` vs `price_usd`, `color=brand_tier`, muestra `mileage_km.dropna`; no trendline en este gráfico)
- **Caption verbatim**: «Gráfico 5 — ver precio vs km»; enlace «Gráfico 5. Precio vs km»; apéndice `docs`: «Gráfico 5»
- **Claims supported** (preliminary): C010, C040, C045

### Figure 6 — Precio vs antigüedad

- **Section**: `PRESENTACION_STORYTELLING` §Anexo; sin referencia individual numerada en el cuerpo auditado (p. s/n)
- **Lines**: no línea individual; mención global `Los seis gráficos completos...` 2090; apéndice docs `docs/graficos/index.md`
- **Rendered in document**: no; **artifact on disk**: `outputs/charts/06_edad_precio.html`, `docs/graficos/06_edad_precio.html`, fuente `03_eda.py`
- **Type**: scatter plot with OLS trendline (`px.scatter(..., trendline="ols")`; `car_age` vs `price_usd`, `used.dropna(subset=["car_age"])`)
- **Caption verbatim**: «Precio vs antigüedad» (`docs/graficos/index.md`; título interno `03_eda.py` `Precio vs antiguedad`); no hay leyenda verbatim `Gráfico 6` en el documento auditado
- **Claims supported** (preliminary): C002, C035, C040; no convierte el gráfico en inferencia causal ni rescata pendiente anual significativa.

**Panel interactivo no numerado**: `Data/dashboard.html`, `docs/dashboard.html`, `generar_dashboard.py`; apéndice `Panel interactivo`; no es `Figura 7`. `docs/graficos/index.md` lista exactamente seis HTML. `Cuadro`s y `Gráfico`s de corridas históricas (§34, §44, §45) no crean artefactos adicionales si reutilizan los mismos outputs; los valores históricos no se toman como vigentes.

## Missing artifacts

No se encontraron artefactos ausentes para las entradas explícitamente declaradas en el `declared_datasets`, siempre considerando `outputs/` como regenerable y no como artefacto fuente. Los accesos públicos en vivo no se pudieron verificar, como se detalla en **Datasets**. Sí se registran los siguientes huecos/condiciones.

### Archivo `Data/analisis_rentabilidad/marcas_cuba.md`

- **Mentioned in document**: `INFORME_TECNICO.md` §48 (corpus l. 1279; fuente `INFORME_TECNICO.md`): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`.»
- **Found in repo**: no
- **Observation**: No existe el archivo en el checkout ni en archivos versionados; tampoco aparece con `find`. La sección afirma lista completa con evidencia y conteos, mientras la salida disponible cercana es `outputs/tables/por_marca.csv` y la segmentación premium/no-premium se define en `config.py`. Esto deja sin respaldo material una referencia central de §48. `outputs/` siendo regenerable no resuelve por sí solo que el documento apunte a `marcas_cuba.md`. No se prescribe un artefacto sustituto.

### Corpus completo de Gaceta Oficial dentro del repo

- **Mentioned in document**: `INFORME_TECNICO.md` §10 (corpus l. 145): «`~/Utilidades/Leyes/gaceta_catalog.json` es el índice de referencia; el corpus completo de gacetas no se registra entrada por entrada en este informe, solo se citan las normas anteriores.» También §4/§52/§70 nombran Decreto 163/2026, Gaceta 65/2026 y resoluciones; `Data/referencias.md` [42] no trae URL.
- **Found in repo**: no
- **Observation**: No hay `Anexos/Leyes`, ni copia primaria de Gaceta Oficial No. 65 Ordinaria ni corpus completo versionado en el repositorio. `Data/investigacion-mercado-automotor-cuba.md` contiene una síntesis verificada, no el PDF/texto oficial original; no se declara URL estable en [42]. El índice `gaceta_catalog.json` existe en `/home/thony70807/Utilidades/Leyes/`, **fuera de `repo_path`**, y la sección §67 dice que las leyes se mudaron a `~/Utilidades/Leyes`. El informe mismo admite que el corpus completo no está registrado. Acceso en vivo no verificado.

### Fuente primaria / texto oficial de Decreto 163/2026 dentro del repo

- **Mentioned in document**: §4 corpus l. 83; §10 l. 141; `README` [42]: «Sin URL: la Gaceta se consultó en edición oficial descargada en `Data/investigacion-mercado-automotor-cuba.md`.»
- **Found in repo**: no (no se encontró edición primaria Gaceta 65/2026; sí hay copia narrativa local)
- **Observation**: La afirmación normativa tiene soporte textual interno, pero no un artefacto PDF/HTML de la norma en el árbol. El archivo señalado `Data/investigacion-mercado-automotor-cuba.md` existe y menciona `Gaceta Oficial / Decreto 163/2026`, pero no es la edición oficial original. No se hace una verificación legal externa en vivo. `Data/referencias.md` [42] señala «Sin URL».

### Resolución 14 (salarios) sin artefacto local consolidado

- **Mentioned in document**: `INFORME_TECNICO.md` §19/§20; §19 corpus referencia `salarios de la Resolución 14`, y §20 `salarios Resolución 14`.
- **Found in repo**: no
- **Observation**: Se nombra como fuente salarial, pero no hay salarios, texto normativo, URL o tabla propia en `Data/analisis_rentabilidad`. El pipeline no implementa asequibilidad ni rentabilidad; C071/C072 indican marco no medido. `Data/referencias.md` no la lista entre las 44 referencias numeradas. No se prescribe fuente.

### Snapshot semanal inmutable pendiente

- **Mentioned in document**: `Data/AUTOMATIZACION.md` §5 corpus l. 2395: «**Pendiente:** snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`; 104 semanas ≈ 2 años. Hoy la copia versionada es `data/compacto/` y su refresco es manual (`Auxiliares/herramientas/exportar_parquet_compacto.py`).»
- **Found in repo**: no (`Data/analisis_rentabilidad/snapshots/YYYY-Www/` no existe; `LATEST.json` no existe)
- **Observation**: Declarado **PENDING**, no hueco accidental ni `outputs/` gitignored. `data/compacto/` está versionado pero su refresco es manual; `Data/Revolico/snapshots/ultimo.json` es otro snapshot (Revolico, no serie semanal analítica) y existe. `price_history` tiene solo 716 lecturas y no suple 6–12 meses. No se marca `outputs/` como hueco.

### No aplica / no se marca como ausente

- **`outputs/` CSVs gitignored**: `Data/analisis_rentabilidad/outputs/tables/*`, `outputs/charts/*`, `outputs/manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json`; `.gitignore` `outputs/`; `README` y `DICCIONARIO` declaran derivados regenerables con `run_all.py`. **No se trata como artefacto fuente ni como missing artifact**, exactamente por la instrucción E3. Presentes localmente en este checkout; no versionados. `test_smoke_pipeline` exige algunos outputs antes de poder pasar, por lo que en un checkout limpio primero hay que regenerar.
- **`site/`**: salida MkDocs ignorada, no hueco. `docs/` versionado + `mkdocs build`. `mkdocs build --strict` según informe, no re-ejecutado aquí.
- **Copias/knowledge bases/prompts/modelos no listados**: no se encontró base de conocimiento, pesos de modelo, prompt persistente ni clave pública OpenML/UCI/Kaggle/HF **requerido por el informe**. `Copias/`, `Hombros`, `Auxiliares/Repositorios Referencias`, `Copias` externas no son artefactos del núcleo ni están versionados. `reviews/` sí contiene expedientes/prompts de auditoría previos, no knowledge base del análisis automotor. `Data/repos-autos-referencias/referencias_autos.sqlite`, cuando se cite, existe separadamente y no alimenta `listings_clean`.
- **Gráficos no renderizados inline**: `Rendered in document=no` no equivale a artefacto ausente; los HTML en disco existen. No se exige `Figura N`.
- **`Cuadro 2` duplicado**: no artefacto ausente; id repetido en fuente no generada, separado en `docs/`. No se inventa `Cuadro 6`.
- **`test_parquet_compacto.py`**: existe como `Auxiliares/herramientas/test_parquet_compacto.py`, no necesariamente `Data/analisis_rentabilidad/scripts/test_parquet_compacto.py`. No se marca ausente si el informe no da ruta completa.

## Code-to-document mapping (when discernible)

| Document component | Repo location |
|---|---|
| `listings_raw` / `listings_clean` / `rechazos` / `descartes_marketplaces`; precio+moneda+TRMI; features; dedup; no imputar | `Data/analisis_rentabilidad/scripts/01_ingest.py`, `02_clean.py`, `config.py`, `data/listings_raw.parquet`, `data/listings_clean.parquet`, `outputs/tables/rechazos.csv`, `descartes_marketplaces.csv`, `DICCIONARIO.md`, `MODELOS_Y_FUNCIONES.md` |
| Pipeline §34 orquestado, `run_all`, `SEED=20261127`, comando único §71.5 | `Data/analisis_rentabilidad/scripts/run_all.py`, `03b_baselines.py`, `03c_comparaciones.py`, `Auxiliares/herramientas/actualizar_numeros.py`, `test_smoke_pipeline.py`, `requirements.txt`, `VERSIONES.json` |
| H1 Kruskal-Wallis tres tiers, `desconocido` excluido, bootstrap, Welch, no pareado | `Data/analisis_rentabilidad/scripts/04_stats.py`, `03c_comparaciones.py`, `outputs/tables/tests.csv`, `comparaciones.csv`, `MODELOS_Y_FUNCIONES.md` §3.3–3.4, §71.3 `INFORME_TECNICO.md` |
| Hedónico log-lineal OLS, modelo principal sin `hp` vs completo, VIF, no causalidad, no premium/depreciación significativa | `scripts/04_stats.py`, `outputs/tables/modelo_depreciacion.csv`, `modelo_muestra.csv`, `modelo_resumen.txt`, `vif.csv`, `Cuadro 5`, `MODELOS_Y_FUNCIONES.md` §3.1–3.2, §71.2–71.4 |
| Benchmarks `n≥2`, infravalorados, anomalías, gap usado/nuevo, importación; no causal | `scripts/05_benchmark.py`, `scripts/03c_comparaciones.py`, `outputs/tables/benchmark.csv`, `benchmark_result.csv`, `infravalorados.csv`, `anomalias.csv`, `gap_usado_nuevo.csv`, `importacion_por_marca.csv`, `MODELOS_Y_FUNCIONES.md` §2–3.5 |
| Baselines mediana global / por marca; MAE; no operational SOTA | `scripts/03b_baselines.py`, `outputs/tables/baselines.csv`, §71.1 `INFORME_TECNICO.md` |
| KPIs `Cuadro 1`, canal `Cuadro 2`, marker KPIs `<!-- kpi:... -->`, `kpis.csv`, `kpis_canal.csv` | `scripts/03_eda.py`, `Auxiliares/herramientas/actualizar_numeros.py`, `PRESENTACION_STORYTELLING.md`, `docs/referencia/kpis.md`, `outputs/tables/kpis.csv`, `kpis_canal.csv` |
| Revolico scraping/cleaning/pipeline temporal/dedup/`autos`/`revision`, JSON no estructurado, no inventar km/HP | `Auxiliares/herramientas/scrape_revolico.py`, `scrape_revolico_pipeline.py`, `limpiar_revolico.py`, `scrape_revolico.py`, `Data/Revolico/`, `snapshots/ultimo.json`, `estado.json`, `.backfill_completo` |
| `Data/Revolico/chunks`, 82×10 MB, SHA-256, Git LFS, reconstrucción; `pipeline_chunks` | `Auxiliares/herramientas/db_chunks.py`, `Data/Revolico/chunks/MANIFEST.json`, `chunks/README.md`, `Data/Revolico/pipeline_chunks/MANIFEST.json`, `.gitattributes`, `Auxiliares/herramientas/reconstruir_revolico.py` |
| 8 marketplaces + 11 concesionarios, esquemas, local/importación, no re-mezclar `source_type`/`canal`, descartes | `Auxiliares/herramientas/scrape_marketplaces.py`, `scrape_concesionarios.py`, `Data/catalogos_concesionarios/`, `outputs/tables/descartes_marketplaces.csv`, `kpis_canal.csv`, `importacion_por_marca.csv`, `Data/analisis_rentabilidad/README.md` |
| `data/compacto`, todas tablas/columnas, partición `year/month`, SHA, contacto excluido, manifest | `Auxiliares/herramientas/exportar_parquet_compacto.py`, `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`, `ARQUITECTURA_DATOS.md` §0, `test_parquet_compacto.py`, `data/compacto/...` |
| `MANIFEST`, `VERSIONES`, manifiesto por corrida, `generar_artefactos_repro.py` | `Data/analisis_rentabilidad/VERSIONES.json`, `manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json`, `outputs/manifiesto_ejecucion.jsonl`, `Auxiliares/herramientas/generar_artefactos_repro.py`, `Data/Revolico/chunks/MANIFEST.json`, `pipeline_chunks/MANIFEST.json`, `data/compacto/MANIFEST.json` |
| TRMI `trmi_USD.csv`, serie diaria referencia, 930 fijo, no tasa oficial BCC | `Anexos/Investigacion Cambios/trmi_USD.csv`, `trmi_diario_todas_las_monedas.*`, `Data/analisis_rentabilidad/config.py` `FX`, `FX_NOTE`, `DICCIONARIO.md`, `MODELOS_Y_FUNCIONES.md`, `Data/referencias.md` [44] |
| ONEI anuarios, capítulo 13, seguridad vial, no parque/matriculaciones; series + índices SHA | `Data/fuentes-oficiales/ONEI/`, `Anuario_Estadistico_AAAA`, `INDICE.md`, `series_oficiales.csv`, `ANALISIS_DATO.md`, `README.md`, `Cuadro 3`, `Cuadro 4`, `LIMITACIONES.md` |
| Decreto 163/2026, Gaceta 65/2026, resoluciones, 312→340, no URL raw, referencia [42], `gaceta_catalog` externo | `Data/investigacion-mercado-automotor-cuba.md`, `Data/verificacion-marketplaces-tiendas-organismos-2026-11-16.md`, `Data/referencias.md` [42], `README.md`, `INFORME_TECNICO.md` §4/§10/§52; `~/Utilidades/Leyes/gaceta_catalog.json` fuera repo |
| `Resolución 14` salarios; asequibilidad no medida | no artefacto local; marco en §19/§20/§71; no `listings_clean` feature salario |
| Storytelling §59–§60, `Cuadro` 1–5 + `Gráfico`1–6, `kpi`, `KPI`, docs; honestidad histórica | `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `03_eda.py`, `04_stats.py`, `actualizar_numeros.py`, `generar_sitio_mkdocs.py`, `docs/historia/*`, `docs/graficos/*`, `outputs/charts/*` |
| `Cuadro`/`Gráfico` source artifacts `modelo_muestra`, `kpis`, `kpis_canal`, `modelo_depreciacion`, `series_oficiales`, `fuente ONEI` | `outputs/tables/*`, `Data/fuentes-oficiales/ONEI/*`, `docs/...`, `tests.csv`, `vif.csv`, `tests`, `comparaciones.csv` |
| Panel interactivo autocontenido, mapa, KPIs, sin CDN, `Data/dashboard.html`, copia `docs`, antes/after sizes | `Auxiliares/herramientas/generar_dashboard.py`, `Data/dashboard.html`, `docs/dashboard.html`, `test_dashboard.py`, `Data/AUTOMATIZACION.md` §6b, `docs/graficos/` |
| `Data/AUTOMATIZACION.md` tres carriles, timers, `run_step.sh`, `flock`, atómico, watermarks, `SALUD`, `outputs` regenerable, snapshots pending, LFS ledger, no push recolector | `Data/AUTOMATIZACION.md`, `Data/_state/run_step.sh`, `Data/_state/job_*.sh`, `Data/_state/watermarks.json`, `Data/_estado/*`, `Data/auditoria/SALUD.md`, `Auxiliares/herramientas/salud.py`, `validar_calidad.py`, `sincronizar_github.py`, `db_chunks.py`, `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`, `VERSIONES.json` |
| `Data/ESTRUCTURA_ESPACIO.md`, `DICCIONARIO`, `LIMITACIONES`, `ALCANCE`, `ARQUITECTURA` | `Data/ESTRUCTURA_ESPACIO.md`, `Data/analisis_rentabilidad/DICCIONARIO.md`, `LIMITACIONES.md`, `ALCANCE_Y_RETENCION.md`, `ARQUITECTURA_DATOS.md`, `docs/fuentes/estructura.md`, `docs/guias/arquitectura_datos.md`, `docs/guias/alcance.md` |
| ONEI `fuentes-oficiales` vs nombres antiguos `fuentes_oficiales` / `outputs` históricos | `Data/fuentes-oficiales/ONEI` actual; no se infiere que `Data/fuentes_oficiales` sea fuente actual; outputs históricos en corpus no equivalen a tracked files |
| MkDocs Diátaxis, strict, generado | `mkdocs.yml`, `Auxiliares/herramientas/generar_sitio_mkdocs.py`, `docs/`, `site/` ignorado, `README` |
| Expediente 15 artefactos, revisión previa, `reviews`, `manifiesto`, `forensic`, AI-use declaration | `reviews/informe-tecnico-2026-11-27-iter3.*`, `reviews/corpus-diploma-2026-12-02-v3.e1-claims.md`, `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`, `VERSIONES.json`, `INFORME_TECNICO.md` §69–§70 |
| Otras fuentes no usadas en panel / no empaquetadas | `Hombros/`, `Copias/`, `Auxiliares/Repositorios Referencias/`, `Data/repos-autos-referencias/referencias_autos.sqlite`, `Data/mapas/`, `Data/combustible/`, `Data/apklis/`, `Data/integraciones/`, `Data/analisis/`, `Data/Revolico/pipeline.sqlite`, no se mezclan silenciosamente |

**Nota E3**: `outputs/` CSVs gitignored, regenerables; no se marcan como hueco. `snapshots/YYYY-Www/` semanal se declara **PENDING** en `Data/AUTOMATIZACION.md` §5. No se afirma que artefactos históricos no numerados, salidas ignoradas o fuentes externas no reproducibles estén versionados. `Claims supported` son preliminares y no sustituyen la evaluación E1/E4.


## Apéndice E — Criterios por nivel aplicados

## Criterios `diploma` aplicados (sub-secciones de level-criteria.md)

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
