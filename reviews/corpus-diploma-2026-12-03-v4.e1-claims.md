---
type: audit-artifact
phase: e1-claims
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T15:09:12Z
audited_document: corpus total (10 archivos)
language: es
---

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
