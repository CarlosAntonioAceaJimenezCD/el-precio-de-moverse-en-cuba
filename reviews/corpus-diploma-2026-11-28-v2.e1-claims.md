---
type: audit-artifact
phase: e1-claims
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T23:45:00-05:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

# Claim Inventory

## Summary

- Total: 120
- Load-bearing: 12 · Supporting: 46 · Contextual: 62
- By type: result 61 · methodological 56 · novelty 2 · contextual 41 · definitional 24 · citation-grounded 13

> Convención: los números de línea son absolutos dentro del documento cacheado (10 archivos concatenados, 2.612 líneas). `⚠️ CONTRADICCIÓN VIGENTE` marca choques entre afirmaciones que el corpus sigue presentando como corrientes (o contra la tabla versionada vigente). `⚠️ CONTRA CSV` marca cotejo directo con `Data/analisis_rentabilidad/outputs/tables/` y `data/compacto/MANIFEST.json` (lectura 28/11/2026). `ᵛ` marca cifra de corrida histórica ya superada por la vigente. Los tipos se cuentan por etiqueta, así que una afirmación aporta más de un tipo.

> Índice de contradicciones vigentes: C001/C009/C010 (modelo completo: 28 vs 30 observaciones; R² 0,274 vs 0,3191). C004 (significancia de antigüedad: «no significativa» vs «p<0,05 en el principal»). C005 (prima premium: «sin cifra fija» vs coeficiente 0,6197 e IC 10.000–30.000 USD). C006/C011/C067 (2.174 vs 2.191 anuncios limpios; 10.384/979 vs 10.419/1.014). C039 (ruta local del proyecto: `ICD Automotive Market Project` vs `El precio de moverse en Cuba`). C046 ([23]–[25]: «citados como marco» vs «Citada en el informe: no»). C043 (red de carga: 11+21 estaciones «existentes» vs red «aún no desarrollada» y 12 referencias en el mapa).

## Load-bearing claims

### C001 — H1: los tres tiers provienen de la misma distribución (y se rechaza)

- **File**: `INFORME_TECNICO.md` (ES §Resumen l. 30; EN §Abstract l. 179; §60 l. 1425; §71.3 l. 1544); `MODELOS_Y_FUNCIONES.md` l. 2136–2138
- **Lines**: 30, 179, 1425, 1544, 2136–2138
- **Types**: result, methodological
- **Excerpt**: «**Hipótesis falsable (H1):** «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución». Es un contraste no ajustado: antigüedad y kilometraje se examinan por separado en el modelo hedónico. Se usa Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente.»
- **Restated**: El contraste Kruskal-Wallis de precios por `brand_tier` rechaza H1 con H=45,881 y p≈0 en la corrida vigente, sin ajustar por antigüedad ni kilometraje.
- **Internal evidence cited**: §60 (1425), §71.3 (1544), §3.3 de `MODELOS_Y_FUNCIONES.md` (2134–2138), `tests.csv`, `comparaciones.csv`
- **External evidence cited**: —
- **Novelty signals**: «Hipótesis falsable» (30, 179)
- **Notes**: Cotejado: `tests.csv` registra «Kruskal-Wallis precio por tier, H=45.881, p=0,0»; el rechazo se sostiene. ⚠️ CONTRADICCIÓN VIGENTE (colateral): §1544 y §1554 atribuyen 28 observaciones al modelo completo cuando §2124/§2126 y `modelo_muestra.csv` dan 30 (ver C009, C010).

### C002 — La novedad declarada es de procedencia y normalización, no de algoritmo

- **File**: `INFORME_TECNICO.md` (ES §Resumen l. 27; EN §Abstract l. 176; §71.6 l. 1566); `README.md` l. 1770
- **Lines**: 27, 176, 1505, 1566, 1770
- **Types**: novelty, methodological
- **Excerpt**: «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta.»
- **Restated**: El aporte original declarado es la auditoría de procedencia/normalización sobre datos cubanos y el reporte explícito de pérdida de muestra, no un método predictivo nuevo.
- **Internal evidence cited**: §69 (1505), §71.6 (1566), §4 de `MODELOS_Y_FUNCIONES.md` (2154–2160), README «Alcance de la novedad» (1770)
- **External evidence cited**: [14], [26], [9], [29] (contraste en §71.6)
- **Novelty signals**: «Novedad» (27, 176); «el aporte es de procedencia y normalización, no de algoritmo» (1566); «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método» (1770)
- **Notes**: Falsifiable por cotejo con los trabajos citados, no por CSV. §1770 admite que «la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo», lo que acota el alcance de la comparación.

### C003 — Cuatro contribuciones verificables

- **File**: `INFORME_TECNICO.md` (ES §Resumen l. 28; EN §Abstract l. 177; §61 l. 1433–1437); `ARQUITECTURA_DATOS.md` l. 2175–2184; `AUTOMATIZACION.md` l. 2339
- **Lines**: 28, 177, 1433–1437, 1505, 2175–2184, 2339
- **Types**: result, novelty
- **Excerpt**: «**Contribuciones:** base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 13 artefactos.»
- **Restated**: El trabajo entrega cuatro artefactos comprobables: Parquet con manifiesto SHA-256, dashboard sin CDN, pipeline con timers/estado atómico y 13 artefactos de auditoría.
- **Internal evidence cited**: §34–§37, §61 (1433–1437), §69 (1505), `ARQUITECTURA_DATOS.md` §0 (2175–2184), `AUTOMATIZACION.md` §2 (2339)
- **External evidence cited**: —
- **Novelty signals**: «Contribuciones» (28, 177); «panel interactivo autocontenido» (28)
- **Notes**: ⚠️ CONTRADICCIÓN VIGENTE (menor): §1435 describe el panel vigente junto a «los seis gráficos Plotly de `docs/graficos/` … enlazados desde el apéndice», mientras §2339 afirma «un solo archivo de 107 KB sin peticiones externas». ⚠️ CONTRA MANIFEST: las cifras de compactación en §2178 (10.384 anuncios, 979 autos) difieren de `compacto/MANIFEST.json` (10.419, 1.014) y de §1642 (ver C067).

### C004 — La corrida vigente no sostiene una tasa de depreciación anual

- **File**: `INFORME_TECNICO.md` §59 l. 1417; §60 l. 1425; §71.2 l. 1538; §71.4 l. 1554; Cuadro 5 l. 2044, 2049; `MODELOS_Y_FUNCIONES.md` l. 2124–2126
- **Lines**: 1417, 1425, 1538, 1554, 2044, 2049, 2124–2126
- **Types**: result
- **Excerpt**: «La depreciación se reformuló con honestidad: el modelo actual no encuentra una pendiente anual significativa tras corregir el kilometraje, y la prima premium dejó de afirmarse como cifra.»
- **Restated**: En el modelo hedónico completo, `car_age` tiene coeficiente −0,0819 con p=0,0731 (>0,05), por lo que no se puede afirmar una tasa de depreciación anual con los datos vigentes.
- **Internal evidence cited**: `modelo_depreciacion.csv` (`car_age,-0.0819,0.0731`), `modelo_resumen.txt`, Cuadro 5 (2036–2049), §71.4 (1554)
- **External evidence cited**: —
- **Notes**: ᵛ §34 (1092) y §44 (1242) repiten «−5,43 % anual (p<0,001)» de la primera corrida; §44 ya advierte que la vigente no la sostiene, y §45 (1250) la marca como cifra anterior a §59. ⚠️ CONTRADICCIÓN VIGENTE: §2126 afirma que en el modelo principal la antigüedad es positiva y alcanza p<0,05, mientras §1867, §1903 y §1554 niegan significancia; la reconciliación ofrecida es que ese signo es un artefacto de selección de anuncios con kilometraje declarado.

### C005 — La prima premium dejó de ser significativa

- **File**: `INFORME_TECNICO.md` §59 l. 1417; §60 l. 1425; Cuadro 5 l. 2043; `PRESENTACION_STORYTELLING.md` l. 1903
- **Lines**: 1092, 1242, 1417, 1425, 1903, 2043
- **Types**: result
- **Excerpt**: «En una primera lectura parecía que la marca funcionaba como un **seguro de valor**; con los datos corregidos, esa prima premium dejó de ser significativa y ya no podemos ponerle un número fijo.»
- **Restated**: El coeficiente `C(brand_tier)[T.premium]` del modelo completo es 0,6197 con p=0,3957, por lo que no se sostiene una prima premium estadísticamente significativa.
- **Internal evidence cited**: `modelo_depreciacion.csv` (`C(brand_tier)[T.premium],0.6197,0.3957`), Cuadro 5 (2043), §71.6 (1566)
- **External evidence cited**: —
- **Notes**: ᵛ «+21 % para premium y −22 % para tier medio» de la primera corrida (1092, 1242). ⚠️ CONTRADICCIÓN VIGENTE (presentacional): el propio Cuadro 5 sigue publicando 0,6197 y §1544 publica un IC bootstrap de 10.000–30.000 USD, aunque el texto afirme que «ya no podemos ponerle un número fijo».

### C006 — KPIs vigentes del mercado

- **File**: `README.md` l. 1635, 1665; `PRESENTACION_STORYTELLING.md` l. 1793, 1865, 1885, 1993–2003; `INFORME_TECNICO.md` §59 l. 1415
- **Lines**: 1415, 1635, 1665, 1793, 1865, 1885, 1993–2003, 2178, 2386
- **Types**: result
- **Excerpt**: «**Resultado esperado:** <!-- kpi:anuncios_totales -->2.191 anuncios limpios (<!-- kpi:anuncios_locales -->1.500 locales + <!-- kpi:anuncios_importacion -->691 de importación), mediana local <!-- kpi:precio_mediano_usd -->21.500 USD.»
- **Restated**: La corrida vigente produce 2.191 anuncios limpios (1.500 locales + 691 de importación), 1.014 autos únicos de Revolico, mediana local 21.500 USD, 50 marcas, 115 grupos comparables y 93 anomalías.
- **Internal evidence cited**: `kpis.csv`, `kpis_canal.csv`, Cuadro 1 y Cuadro 2 (1993–2011), §59 (1415), storytelling (1865, 1885)
- **External evidence cited**: —
- **Notes**: ⚠️ CONTRADICCIÓN VIGENTE: §2386 afirma «Corrida vigente: 2.174 filas limpias, 0 inválidos; la corrida de 2.014 filas quedó registrada como estado anterior», frente a `kpis.csv`=2.191 y al resto del corpus. ⚠️ CONTRA MANIFEST: §2178 da «10.384 anuncios, 979 autos» frente a 10.419/1.014 en `compacto/MANIFEST.json` y §1642. Tensión de procedencia: «2.232 anuncios de 8 marketplaces» (1635, 1690, 1883) son crudos, frente a 2.191 limpios; el corpus no lo explicita en un solo lugar.

### C007 — Conversión con TRMI informal fija de 930 CUP/USD

- **File**: `MODELOS_Y_FUNCIONES.md` l. 2083; `INFORME_TECNICO.md` §23 l. 938, §52 l. 1333, §71.4 l. 1553; `README.md` l. 1696; storytelling l. 1914
- **Lines**: 938, 940, 1333, 1553, 1696, 1914, 2083
- **Types**: methodological, definitional
- **Excerpt**: «`to_usd(precio, moneda)` | `precio × FX[moneda]` con TRMI informal: USD 1, CUP 1/930, EUR 1000/930, MLC 845,35/930. | En Cuba la tasa oficial no representa la transacción cotidiana. Usar una sola tasa declarada y fechada (18/11/2026) permite comparar anuncios…»
- **Restated**: Toda conversión a USD usa la TRMI informal de elTOQUE del 18/11/2026 (930 CUP/USD, 1.000 CUP/EUR, 845,35 CUP/MLC) y nunca la tasa oficial.
- **Internal evidence cited**: §23 (938–940), §52 (1333), README (1696), §71.4 (1553), `config.py`, storytelling §5 (1914)
- **External evidence cited**: elTOQUE (no oficial), BCC (oficial, solo referencia)
- **Notes**: ᵛ La serie diaria 680 CUP/USD (09/07/2026) → 920 (16–17/11/2026) en §940 es referencia histórica, no insumo del modelo actual; convención coherente entre todas las secciones vigentes.

### C008 — Pérdida de muestra y campos derivados heurísticos

- **File**: `INFORME_TECNICO.md` §22 l. 930, §24 l. 947, §20 l. 911, §34 l. 1096; `MODELOS_Y_FUNCIONES.md` l. 2084, 2124
- **Lines**: 911, 930, 947, 1096, 2084, 2124
- **Types**: result, methodological
- **Excerpt**: «**No hay claves estructuradas de año, kilometraje, marca, modelo, combustible ni transmisión**: por eso `anio_est`, `marca_est` y `km_est` se derivan con regex del texto visible (cobertura 63,5 %, 68,4 % y 6,2 %).»
- **Restated**: Los anuncios no traen año/km/marca estructurados; esos campos se infieren por regex con cobertura parcial y la consiguiente pérdida de muestra se reporta como hallazgo.
- **Internal evidence cited**: §22 (930), §24 (947), §34 (1096), §71.2 (1538), `MODELOS_Y_FUNCIONES.md` (2084, 2124), `modelo_muestra.csv`
- **External evidence cited**: —
- **Notes**: ᵛ Las coberturas 63,5 %/68,4 %/6,2 % corresponden al análisis inicial sobre 323 autos (§22) y a la primera ejecución; la mediana de km vigente es 30.400 km. La afirmación cualitativa («no hay claves estructuradas») sigue vigente en §947 y §2084.

### C009 — Modelo hedónico completo: 30 observaciones, ningún coeficiente significativo

- **File**: `MODELOS_Y_FUNCIONES.md` l. 2112–2126; `INFORME_TECNICO.md` §60 l. 1425, §71.4 l. 1554, Cuadro 5 l. 2036–2049
- **Lines**: 1425, 1554, 2040–2049, 2112–2126
- **Types**: result, methodological
- **Excerpt**: «con **<!-- kpi:modelo_n_completo -->30 observaciones completas** de <!-- kpi:modelo_candidatas -->1.006 candidatas ningún coeficiente alcanza significancia (el p_valor más bajo es <!-- kpi:modelo_p_min -->0,0731; R² = <!-- kpi:modelo_r2_completo -->0,319; p del F = 0,228).»
- **Restated**: El modelo `log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)` se estima con 30 observaciones, R²=0,319 y ningún coeficiente con p<0,05.
- **Internal evidence cited**: `modelo_muestra.csv` (`completo,1006,30,0.3191,0.2281`), `modelo_resumen.txt`, `modelo_depreciacion.csv`, Cuadro 5 (2036–2049)
- **External evidence cited**: —
- **Notes**: ⚠️ CONTRADICCIÓN VIGENTE: §1544 («El modelo completo, con 28 observaciones, queda por debajo del umbral de 30 filas») y §1554 («usa 28 observaciones y ningún coeficiente alcanza p<0,05») contra 30 en §1417, §2038, §2124 y en el CSV. ⚠️ CONTRA CSV: §1538 y §1505 citan R²=0,274 para el completo; `modelo_muestra.csv` y `modelo_resumen.txt` dan 0,3191.

### C010 — Ablación de `hp`: cambio de especificación y de muestra a la vez

- **File**: `INFORME_TECNICO.md` §71.1 l. 1532, §71.2 l. 1536–1540, §71.5 l. 1560; `MODELOS_Y_FUNCIONES.md` l. 2126
- **Lines**: 1532, 1536–1540, 1560, 2126
- **Types**: result, methodological
- **Excerpt**: «`modelo_muestra.csv` documenta la ablación del término `hp`: al retirarlo, la muestra pasa de 30 a 591 observaciones de 1.006 candidatas y el R² baja de 0,274 a 0,101. El cambio de especificación y el cambio de muestra se informan juntos.»
- **Restated**: Retirar `hp` lleva la muestra de 30 a 591 y el R² de 0,319 a 0,101; la pendiente positiva de antigüedad del modelo principal es un artefacto de selección, no una tasa de depreciación.
- **Internal evidence cited**: `modelo_muestra.csv` (`principal,1006,591,0.1012,0.0`; `completo,1006,30,0.3191,0.2281`), §71.1 (1532), `MODELOS_Y_FUNCIONES.md` (2126)
- **External evidence cited**: —
- **Notes**: ⚠️ CONTRADICCIÓN VIGENTE: el propio §1538 da 0,274 como R² del completo contra 0,3191 del CSV; §1544/§1554 dan 28 observaciones contra 30. La ablación en sí (30→591, 0,319→0,101) coincide con el CSV.

### C011 — Cifras actualizadas por marcadores `kpi:`

- **File**: `AUTOMATIZACION.md` l. 2339–2343; `INFORME_TECNICO.md` §61 l. 1435, §69 l. 1505
- **Lines**: 1435, 1505, 2339–2343
- **Types**: result, methodological
- **Excerpt**: «`README.md`, el storytelling … el inventario de modelos llevan un marcador oculto `<!-- kpi:clave -->` justo antes de cada cifra. Al terminar `run_all.py`, `actualizar_numeros.py` lee los CSV y las bases vigentes y reemplaza **solo el número**. No hay que editar las cifras a mano.»
- **Restated**: Las cifras de esos documentos se regeneran automáticamente desde CSV y bases mediante marcadores `<!-- kpi:… -->`, sin edición manual.
- **Internal evidence cited**: `actualizar_numeros.py`, `probar_actualizar_numeros.py`, §61 (1435), §69 (1505), `kpis.csv`
- **External evidence cited**: —
- **Notes**: ⚠️ CONTRADICCIÓN VIGENTE (operativa): varios números siguen como literales sin marcador —§2386 «2.174 filas limpias», §2178 «10.384 anuncios, 979 autos», §1544/§1554 «28 observaciones», §1538/§1505 «0,274»— de modo que la cobertura real del mecanismo es parcial y esas cifras quedaron desincronizadas.

### C012 — Marco normativo vigente: Decreto 163/2026 y 340/2026

- **File**: `README.md` l. 1782; `INFORME_TECNICO.md` §4 l. 83, §10 l. 141–145, §52 l. 1339, storytelling §5 l. 1917
- **Lines**: 83, 141–145, 1339, 1782, 1917
- **Types**: contextual, citation-grounded
- **Excerpt**: «El marco normativo es el **Decreto 163/2026** y las resoluciones 104, 17, 52, 171–175, 340 (que derogó la 312) y 102/2026.»
- **Restated**: El marco legal aplicable es el Decreto 163/2026 (que derogó el 119/2024) junto al paquete de resoluciones citado, con la Resolución 312/2026 derogada por la 340/2026.
- **Internal evidence cited**: §4 (83), §10 (141–145), §52 (1339), §5 del storytelling (1917), §70 (1513)
- **External evidence cited**: Gaceta Oficial No. 65 Ordinaria (04/08/2026); [29] como contexto de divisa informal
- **Notes**: citation-grounded; §142 y §902 todavía enumeran la 312/2026 entre «las resoluciones citadas», pero la aclaran como derogada, y §1339 registra la corrección explícita. Coherente con la versión vigente.

## Supporting claims (46)

### C013 — Kruskal-Wallis vigente: H=45,881, p≈0

- **Section**: §60, §71.3; `MODELOS_Y_FUNCIONES.md` §3.3
- **Lines**: 1425, 1544, 2134–2138
- **Types**: result, methodological
- **Excerpt**: «Resultado vigente: H = <!-- kpi:kw_h -->45,881 p = <!-- kpi:kw_p -->0,00000»
- **Restated**: El Kruskal-Wallis sobre precios por tier da H=45,881 con p redondeado a 0,00000.
- **Internal/External evidence**: `tests.csv` (H=45,881, p=0,0), `comparaciones.csv`; §3.3 (2136–2138). ⚠️ El entorno no es pareado (§1544) y el test es no paramétrico; p=0,00000 es redondeo, no cero exacto. Ver C001.

### C014 — Intervalo bootstrap de la diferencia premium−económico

- **Section**: §71.3
- **Lines**: 1527, 1544
- **Types**: result, methodological
- **Excerpt**: «un intervalo bootstrap de la diferencia de medianas premium−económico de <!-- kpi:ci_bajo -->10.000 a <!-- kpi:ci_alto -->30.000 USD (`comparaciones.csv`, 2.000 réplicas).»
- **Restated**: El IC bootstrap de la diferencia no ajustada de medianas premium−económico es 10.000–30.000 USD con 2.000 réplicas.
- **Internal/External evidence**: `comparaciones.csv` (`ic_bajo=10000, ic_alto=30000, n=1479`); §71.3 advierte que no es el mismo parámetro que el coeficiente log-lineal. ⚠️ CONTRADICCIÓN VIGENTE (presentacional): convive con C005 («ya no podemos ponerle un número fijo»).

### C015 — Líneas base predictivas: MAE de mediana global y por marca

- **Section**: §71.1
- **Lines**: 1525–1534
- **Types**: result, methodological
- **Excerpt**: «Mediana global ( ingenua ) … MAE <!-- kpi:mae_mediana_global -->18.257,48 USD sobre <!-- kpi:n_mediana_global -->1.479 anuncios … Mediana por marca … MAE 16.666,23 USD sobre 1.479 anuncios»
- **Restated**: La mediana global tiene MAE 18.257,48 USD y la mediana por marca 16.666,23 USD, ambas sobre 1.479 anuncios.
- **Internal/External evidence**: `baselines.csv` (mediana_global 18257.48; mediana_por_marca 16666.23; n=1479); §71.1 aclara que son líneas base predictivas, no experimentales. Nota estructural: la fila del «Modelo principal propio» (1532) queda fuera de la tabla, después del párrafo EN (1534).

### C016 — VIF 1,09–1,43: la no significancia no se atribuye a colinealidad

- **Section**: §60, §71.4; `MODELOS_Y_FUNCIONES.md` §3.2
- **Lines**: 1425, 2130–2132
- **Types**: result, methodological
- **Excerpt**: «Valores cercanos a 1 (los actuales van de <!-- kpi:vif_min -->1,09 a <!-- kpi:vif_max -->1,43) indican que los regresores no se explican entre sí; por tanto, la falta de significancia no se atribuye a colinealidad.»
- **Restated**: El VIF de los regresores del modelo completo está entre 1,09 y 1,43, por debajo de niveles problemáticos.
- **Internal/External evidence**: §71.4 (1554), §3.2 (2130–2132), tabla de VIF en `outputs/tables/`.

### C017 — 93 anomalías detectadas y no eliminadas

- **Section**: §59, §60; Cuadro 5; `MODELOS_Y_FUNCIONES.md` §3.5
- **Lines**: 1415, 1417, 2049, 2146–2152
- **Types**: result, methodological
- **Excerpt**: «Se reportan <!-- kpi:anomalias -->93 anomalías en la corrida vigente.»
- **Restated**: La detección por km/año extremo y percentiles 1/99 señala 93 anomalías, que no se eliminan del análisis principal.
- **Internal/External evidence**: `anomalias.csv`, §3.5 (2148–2152), storytelling (1867). ᵛ §1242 menciona «93 anomalías» con marcador ya alineado; §930 hablaba de 5 outliers por IQR en la primera corrida.

### C018 — 115 grupos comparables y 30 oportunidades infravaloradas

- **Section**: §59; storytelling §3
- **Lines**: 1415, 1867, 1887
- **Types**: result
- **Excerpt**: «Con **<!-- kpi:grupos_benchmark -->115 grupos** de marca, modelo y año comparables y **<!-- kpi:infravalorados -->30 oportunidades infravaloradas**, la diferencia entre comprar bien y comprar mal puede medirse en miles de dólares.»
- **Restated**: El benchmark vigente produce 115 grupos de marca/modelo/año y 30 anuncios infravalorados respecto a la mediana de su grupo.
- **Internal/External evidence**: `benchmark_result.csv`, §71.2 (`descuento_pct` en 2102), Cuadro 1/2. ᵛ §1250 daba 27 grupos y 30 infravalorados en la corrida del 18/11.

### C019 — Estado de fases: tabla al 17/11 vs note de actualización

- **Section**: §2 (ES/EN), §12
- **Lines**: 47–63, 189–205, 164, 306
- **Types**: contextual, methodological
- **Excerpt**: «**Nota de actualización (27/11/2026):** esta tabla registra el estado al 17/11/2026. El pipeline de análisis (fase 8) se creó después, el 18/11/2026 (§34), y sus resultados vigentes se documentan en §59–§60.»
- **Restated**: La tabla de fases 1–9 describe el estado al 17/11/2026 y no refleja que la fase 8 quedó implementada el 18/11/2026.
- **Internal/External evidence**: §34 (1052), §12.5 (164), §12.5 EN (306). ⚠️ CONTRADICCIÓN APARENTE resuelta por la nota: la tabla sigue marcando «Fase 6 — En curso» y «Fase 8 — Pendiente» (56–58, 198–200) mientras el texto afirma lo contrario; la nota la explicita.

### C020 — Inventario de fuentes: 8 marketplaces, 11 concesionarios, 256 filas

- **Section**: §9, README «Fuentes de datos»
- **Lines**: 119–135, 259–277, 1635, 1688–1694
- **Types**: result
- **Excerpt**: «Se prepararon 11 bases y se obtuvieron **256 filas** … Excluidas por bloqueo técnico: carrosw (HTTP 403 con Bot Verification), LlamaCuba (timeout) y SASA/DIVEP (sin catálogo).»
- **Restated**: La captura inicial de concesionarios produjo 256 filas en 11 bases, con 109 filas con precio y tres fuentes excluidas por bloqueo.
- **Internal/External evidence**: Tabla de §9 (121–134): 60+6+19+2+70+1+45+1+45+4+3=256; con precio 45+5+3+2+0+1+16+0+34+0+3=109. README (1691) repite 256 vehículos/11 concesionarios.

### C021 — Descubrimiento y verificación de fuentes

- **Section**: §5 (ES/EN), §12.1
- **Lines**: 87–91, 160, 229–233, 302
- **Types**: result, contextual
- **Excerpt**: «Se consolidaron **409 resultados, 400 únicos**. Se inventariaron **35 sitios** de compraventa … Se verificaron **40 sitios/URLs**.»
- **Restated**: El descubrimiento consolidó 409 resultados (400 únicos), inventarió 35 sitios y verificó 40 URLs, con nueve marketplaces con inventario real.
- **Internal/External evidence**: §5 (87–91), conclusión §12.1 (160), versión EN (229–233). ᵛ Los conteos por marketplace (Autocubana 667, iTENCEL 951, Cogetucarro 5.225) son de la verificación del 16/11 y fueron superados por capturas posteriores (§1163, §1407).

### C022 — Marco normativo de fase 1: 17 empresas y precios de referencia

- **Section**: §4 (ES/EN)
- **Lines**: 83, 225
- **Types**: result, citation-grounded
- **Excerpt**: «Se documentaron **17 empresas autorizadas** a importar y comercializar vehículos … precios de referencia (BDC One 14.849–31.478 EUR; Dongfeng desde 21.900 EUR; Finauto desde 15.500 EUR; ATR Export con 46 modelos)»
- **Restated**: La fase 1 documentó 17 empresas autorizadas y rangos de precios de referencia por distribuidor.
- **Internal/External evidence**: `Data/investigacion-mercado-automotor-cuba.md`, `Data/verificacion-marketplaces-tiendas-organismos-2026-11-16.md`; conclusión §12.2 (161). citation-grounded (Gaceta 65/2026).

### C023 — Infraestructura técnica: 61 repos, 92 proyectos CAPTCHA, entorno

- **Section**: §6 (ES/EN)
- **Lines**: 95–99, 237–241
- **Types**: result
- **Excerpt**: «Se clonaron **61 repositorios** … (2,2 GB, 61 entradas `OK`). … Se clasificaron **92 proyectos** de CAPTCHA … y se seleccionaron 9.»
- **Restated**: La fase 3 clonó 61 repositorios, clasificó 92 proyectos CAPTCHA y seleccionó 9, con un entorno virtual con versiones declaradas de dependencias.
- **Internal/External evidence**: §6 (95–99), EN (237–241); `~/Utilidades/HerramientasScraping/_clone_log.tsv`. ⚠️ CONTRA CSV/no verificable en este corpus: las versiones de paquetes (patchright 1.64.4, Scrapling 0.5.1, etc.) son afirmaciones de estado no contrastadas aquí.

### C024 — Corpus documental: tres búsquedas con regla de parada

- **Section**: §7 (ES/EN)
- **Lines**: 103–111, 245–253, 163
- **Types**: result, methodological
- **Excerpt**: «| `mercado automovilistico trabajos investigativos` | 112 | 1.086 | 11 | página 19 | … El material se guardó en `Hombros/`: descarga inicial **93 OK / 17 fallos**, rentabilidad **23 OK / 10 fallos**, calidad/precio **78 OK / 36 fallos**»
- **Restated**: Las tres búsquedas produjeron 1.086, 226 y 230 resultados con 11, 2 y 10 trabajos útiles, y las descargas dieron 93/23/78 OK frente a 17/10/36 fallos.
- **Internal/External evidence**: Tablas (105–111, 247–253), conclusión §12.4 (163); `Hombros/manifest.jsonl`, `Hombros/indice.md`.

### C025 — Revolico: 6.332→6.334 anuncios y limpieza a 304/317 autos

- **Section**: §15, §16
- **Lines**: 807–809, 823–825, 949–951
- **Types**: result
- **Excerpt**: «El scraper había ampliado la BD de 3.682 a **6.332 anuncios** (520,6 MB) antes de detenerse … Prueba con 1 página: **119 enlaces** descubiertos y procesados … BD principal de 6.332 a **6.334 anuncios** y de 304 a **317 autos**.»
- **Restated**: Tras la parada manual y la prueba del pipeline de colas, la BD pasó de 3.682 a 6.334 anuncios y de 304 a 317 autos, con 6.028 exclusiones registradas en `revision`.
- **Internal/External evidence**: §15 (807–809), §16 (815–825), §24 (949). ᵛ Corridas sucesivas elevaron estas cifras a 6.955 anuncios (§1477) y 10.419 en el `MANIFEST.json` vigente.

### C026 — Permanencia de anuncios: 99,3 % actualizados en 7 días

- **Section**: §15 «Permanencia»
- **Lines**: 811
- **Types**: result, contextual
- **Excerpt**: «El 99,3 % de los anuncios tiene `updated_on_by_user` en los últimos 7 días (mediana 1 día en los 189 autos), lo que indica renovación frecuente por parte del vendedor.»
- **Restated**: El 99,3 % de los anuncios de Revolico fue actualizado por el vendedor en los últimos 7 días, con mediana de 1 día en 189 autos.
- **Internal/External evidence**: Condiciones de Uso de Revolico (23/09/2026), anuncio de 2024-12-17 aún HTTP 200 el 17/11/2026 (~699 días). citation-grounded; §1023 fija después el rango 2021-01-01..hoy.

### C027 — Colas persistentes y commit cada 25 anuncios

- **Section**: §16, §25
- **Lines**: 815–825, 953–960
- **Types**: methodological, result
- **Excerpt**: «Cada **25 anuncios procesados** (aceptados o rechazados) se hace un commit por lotes en `anuncios`/`autos`/`imagenes`/`telefonos` o en `revision`.»
- **Restated**: El pipeline de tres etapas (descubrimiento, descarga, procesamiento) hace commit cada 25 anuncios en las tablas canónicas o de revisión.
- **Internal/External evidence**: §16 (817–823), §25 (956–958), `Data/Revolico/pipeline.sqlite`; patrón adaptado de `output_writer.py`/`diff_runs.py` de spinny-scraper (821). ᵛ §66 (1477) cambia el lote a 50.

### C028 — Orden corregido: enlace → clasificación → BD

- **Section**: §26
- **Lines**: 962–973
- **Types**: result, methodological
- **Excerpt**: «Prueba con 1 página: 120 enlaces descubiertos, 63 descartados tempranamente y 185 candidatos descargados; `autos` pasó de 323 a 326 y `revision` de 6.085 a 6.134.»
- **Restated**: Tras mover la clasificación al momento del descubrimiento, una prueba con una página descartó 63 enlaces antes de descargar y elevó `autos` de 323 a 326.
- **Internal/External evidence**: §26 (964–971), EN (973); causa raíz: el timer ejecutaba `actualizar_revolico.py`, que nunca escribía `autos`/`revision` (964). ⚠️ Tensión de versiones: otra «prueba con 1 página» en §16 (823) da 119 enlaces y 317 autos; corresponden a revisiones distintas del pipeline (17/11 vs 18/11).

### C029 — Umbral de revisión de 4.000 anuncios sin revisar

- **Section**: §27
- **Lines**: 975–982
- **Types**: result, methodological
- **Excerpt**: «cuando `anuncios WHERE pagina_revisada=0` llega a **4.000** (configurable con `REVISAR_UMBRAL`), el aviso lanza `revolico-revisar.service` … Estado actual: 3.623 sin revisar, por debajo del umbral; 266 URLs, 11 descargas y 24 decisiones pendientes en colas.»
- **Restated**: El aviso de cada 10 minutos dispara el drenaje de colas al alcanzar 4.000 anuncios sin revisar; al 17/11/2026 había 3.623.
- **Internal/External evidence**: §27 (977–982), `revolico-aviso.py`, `Data/Revolico/progreso.md`. ᵛ Estado superado por corridas posteriores (§1477).

### C030 — Telegram público: 54 anuncios, ninguno con precio explícito

- **Section**: §28, §29
- **Lines**: 984–1009
- **Types**: result
- **Excerpt**: «Corrida final (50 páginas): **152 mensajes**, **54 anuncios de autos** del canal `goldenbullbusinessfamilycars`, 45 con año detectable y **ninguno con precio explícito** … esta fuente sirve hoy para señal de oferta/modelo/año, no de precio.»
- **Restated**: El scraper público de Telegram capturó 54 anuncios de autos sin precio explícito; la BD de Telegram consolidó 119 canales y 54 anuncios.
- **Internal/External evidence**: §28 (986–992), §29 (996–1009), `Data/integraciones/telegram/{anuncios.jsonl,anuncios.csv,estado.json}`, `telegram.sqlite` (puntero LFS de 131 bytes).

### C031 — Gestión con Git LFS y advertencia de cuota

- **Section**: §30
- **Lines**: 1011–1019
- **Types**: methodological, result
- **Excerpt**: «Se instaló **Git LFS 3.8.1** y se activó en el repositorio. `.gitattributes` marca `*.sqlite`, `*.sqlite-wal` y `*.sqlite-shm` con `filter=lfs diff=lfs merge=lfs -text` … «Advertencia:** la cuota LFS del plan gratuito es limitada; una BD que cambia cada 10 minutos genera un blob nuevo por commit.»
- **Restated**: Las bases SQLite se gestionan con Git LFS 3.8.1, conservando el esquema de partes como respaldo, con riesgo de consumo de cuota por blobs diarios.
- **Internal/External evidence**: §30 (1013–1019), §54 (1365), README (1703–1705), `ESTRUCTURA_ESPACIO.md` (2423–2425).

### C032 — Rango temporal de anuncios: 0 exclusiones por fecha

- **Section**: §31
- **Lines**: 1021–1027
- **Types**: result, methodological
- **Excerpt**: «Se fijó el rango permitido de `updated_on_by_user` entre **2021-01-01 y la fecha actual** en `limpiar_revolico.py`. Estado actual: anuncio más antiguo **2024-12-17**, más reciente **2026-11-17**; por tanto **0 exclusiones por fecha**. La limpieza general sobre 9.957 anuncios conservó **548 autos**.»
- **Restated**: El filtro temporal 2021-01-01..hoy no excluyó ningún anuncio en la corrida del 17/11; de 9.957 anuncios se conservaron 548 autos.
- **Internal/External evidence**: §31 (1023–1027), EN (1027); §32 (1035) usa la misma `FECHA_MINIMA` como condición de parada del backfill.

### C033 — Primera ejecución del esqueleto de rentabilidad (histórica)

- **Section**: §34 «Línea base real de la primera ejecución»
- **Lines**: 1077–1098
- **Types**: result
- **Excerpt**: «| Filas ingeridas | 972 (716 Revolico + 256 concesionarios) | | Filas limpias | 499 (497 usados, 2 nuevos) | … | Precio mediano usado | 24.000 USD | … da una depreciación media de **−5,43 % anual** (p<0,001), con primas de +21 % para premium y −22 % para tier medio frente al desconocido.»
- **Restated**: La primera ejecución del pipeline ingirió 972 filas, limpió 499 y estimó −5,43 % anual de depreciación con p<0,001.
- **Internal/External evidence**: §34 (1081–1092), EN (1098). ᵛ Superada por la corrida vigente (§59–§60, `kpis.csv`, `modelo_muestra.csv`); §44 y §45 ya lo señalan. §1096 admite que la brecha con Egipto se debe a volumen/historial/specs.

### C034 — App Circuitos Habana: scraping del canal público de Telegram

- **Section**: §35
- **Lines**: 1102–1114
- **Types**: result, methodological
- **Excerpt**: «La app **no usa una API privada**: hace scraping del canal público de Telegram `https://t.me/s/EmpresaElectricaDeLaHabana` con Jsoup y User-Agent de Chrome. … Paginación con `?before=<message_id>`, hasta 16 páginas / 300 mensajes / 8 días, con sincronización incremental.»
- **Restated**: La app de circuitos obtiene los datos del canal público de Telegram por scraping con paginación incremental, sin API privada.
- **Internal/External evidence**: §35 (1104–1112), EN (1114), evidencia en `Data/apklis/`, descompilación con jadx 1.5.6. citation-grounded (APK analizado).

### C035 — Docker sin root y coordenadas embebidas en webs

- **Section**: §36
- **Lines**: 1118–1128
- **Types**: result, methodological
- **Excerpt**: «**el daemon Docker no arranca sin root** en este entorno (`dockerd needs to be started with root privileges`), por lo que se descartó esa vía. … Overpass/OSM … no devuelve talleres ni estaciones de carga etiquetadas en Cuba, pero sí 137 gasolineras georreferenciadas»
- **Restated**: El scraper de Google Maps vía Docker fue descartado por falta de privilegios y OSM solo aportó gasolineras; las coordenadas de concesionarios se tomaron de mapas embebidos en sus webs.
- **Internal/External evidence**: §36 (1120–1124), §41 (1190), `Data/mapas/mapa_ofline.html`, `concesionarios.csv`.

### C036 — Optimización de pipelines: sesión TLS por hilo y 20/8 workers

- **Section**: §37
- **Lines**: 1132–1142
- **Types**: result, methodological
- **Excerpt**: «`scrape_revolico.py` ahora usa una **sesión curl_cffi por hilo** (`threading.local`) con impersonación Chrome … El servicio `revolico-revisar.service` pasó de 8 descargadores/4 procesadores a **20/8** … en minutos, los anuncios de Revolico pasaron de 10.117 a **10.149** y los autos de 716 a **814**.»
- **Restated**: La optimización concurrente elevó los anuncios de Revolico de 10.117 a 10.149 y los autos de 716 a 814 en minutos.
- **Internal/External evidence**: §37 (1136–1140), EN (1142), §39 (1164) reinicia con 12/8. ᵛ Cifras intermedias; el `MANIFEST.json` vigente da 10.419 anuncios y 1.014 autos.

### C037 — Ampliación de límites de marketplaces

- **Section**: §39
- **Lines**: 1161–1168
- **Types**: result, methodological
- **Excerpt**: «Cogetucarro de 200 → **5.008**, Autocubana y Timbirichi a 40 páginas. El servicio `marketplaces-scrape.service` se relanzó con 6 workers; en minutos Autocubana pasó de 400 a **566** y Timbirichi de 110 a **170**, totalizando **2.121 anuncios**.»
- **Restated**: Los límites de paginación se ampliaron y, tras el relanzamiento con 6 workers, los marketplaces sumaron 2.121 anuncios.
- **Internal/External evidence**: §39 (1163–1165), EN (1168). ⚠️ CONTRADICCIÓN VIGENTE (menor): §89 (y §231) registró 5.225 anuncios en Cogetucarro durante la verificación, cifra superior al nuevo límite de 5.008; el corpus no explica la reducción del tope.

### C038 — Renombre del repositorio en GitHub

- **Section**: §40
- **Lines**: 1172–1183
- **Types**: result
- **Excerpt**: «antes: CarlosAntonioAceaJimenezCD/autodecide-habana / ahora: CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba … GitHub no permite espacios en los nombres de repositorio, por lo que se usó el slug `el-precio-de-moverse-en-cuba`.»
- **Restated**: El repositorio remoto pasó a llamarse `el-precio-de-moverse-en-cuba` y `gh` actualizó el remoto `origin` local.
- **Internal/External evidence**: §40 (1174–1183), README (1637), §71.5 (1560). Coherente con la URL pública citada en §1560 y §1780.

### C039 — Ruta local del proyecto (contradicción vigente)

- **Section**: §40, cabecera del informe, README
- **Lines**: 15, 1181, 1321, 1637
- **Types**: contextual, result
- **Excerpt**: «La carpeta local sigue siendo `~/Proyectos/ICD Automotive Market Project` para no romper las rutas absolutas de los servicios systemd ni los enlaces desde AutoDecide.»
- **Restated**: La carpeta local del proyecto se llama `~/Proyectos/ICD Automotive Market Project`.
- **Internal/External evidence**: §40 (1181), cabecera (15: `~/Proyectos/El precio de moverse en Cuba`), README (1637: misma ruta nueva), §51 (1321: «se corrigieron las rutas de 11 unidades systemd»).
- **Notes**: ⚠️ CONTRADICCIÓN VIGENTE: dos rutas distintas se presentan como corrientes; la ruta física del corpus auditado es `/home/thony70807/Proyectos/El precio de moverse en Cuba/…`, por lo que la afirmación de §1181 quedó obsoleta pese a usar «sigue siendo».

### C040 — Gasolineras, carga eléctrica y serie de combustible

- **Section**: §41
- **Lines**: 1187–1198
- **Types**: result, citation-grounded
- **Excerpt**: «**Overpass/OSM devolvió 137 gasolineras en La Habana** … **Kargalaya** aportó 9 estaciones de carga … **Electromaps** añadió 3 referencias sin coordenadas. … **18 observaciones** entre 20/08/2026 y 18/11/2026. La B94 informal pasó de 3.500–5.000 CUP (ago) a 7.000–8.000 CUP (sep).»
- **Restated**: Se georreferenciaron 137 gasolineras y 12 referencias de carga, y se creó una serie de 18 precios de combustible con el alza de la B94 informal a 7.000–8.000 CUP/L.
- **Internal/External evidence**: `Data/mapas/gasolineras.csv`, `estaciones_carga.csv`, `Data/combustible/precios_combustible.sqlite`, `precio-combustible.timer` (1194). ⚠️ CONTRADICCIÓN VIGENTE: §42 (1213) reporta 131 gasolineras en la base unificada, frente a 137 en §41 y §1192; §1937 afirma 11+21 estaciones de carga frente a las 12 del mapa.

### C041 — Base unificada del mapa y talleres geolocalizados

- **Section**: §42; `Data/mapas/README.md`
- **Lines**: 1202–1217, 2483–2493
- **Types**: result
- **Excerpt**: «Estado final: **131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords) y 22 talleres (todos con coords)**. Los 8 concesionarios sin coords se exportan a `elementos_sin_coordenadas.csv`.»
- **Restated**: La base `mapa_elementos.sqlite` contiene 131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coordenadas) y 22 talleres (todos con coordenadas).
- **Internal/External evidence**: §42 (1204–1215), `mapas/README.md` (2483–2493), Cybo 403 resuelto con patchright/FlareSolverr (1215). ⚠️ Ver C040 para el desacuerdo 131 vs 137 y 12 vs 11+21.

### C042 — Marco normativo del combustible en el storytelling

- **Section**: §43; storytelling §2
- **Lines**: 1221–1233, 1845–1849
- **Types**: contextual, citation-grounded
- **Excerpt**: «Hasta el **7 de febrero de 2026** regía … el **Acuerdo 9811 de 2024 del Consejo de Ministros** … **CIMEX S.A.** anunció medidas temporales … que suspendieron la venta en moneda nacional y activaron **Ticket**: turno previo, tope de **20 litros** y **24 horas** … entre **1,80 y 2,60 USD por litro**.»
- **Restated**: El marco de precios de combustible pasó del Acuerdo 9811/2024 a las medidas de CIMEX del 7/02/2026, la importación privada del 15/02 y la liberalización de precios del 15/05/2026.
- **Internal/External evidence**: §43 (1225–1231), storytelling (1847–1849), §41 (1196). Fuentes: Cubadebate, Directorio Cubano, CubaTrámite, D-Cuba. Verificación web declarada; no disponible en el corpus más que como texto.

### C043 — Red de electrolineras: «no desarrollada» vs 32 estaciones

- **Section**: storytelling §2 y §6; §36
- **Lines**: 1124, 1851, 1937
- **Types**: result, contextual
- **Excerpt**: «**Carga eléctrica:** 11 estaciones solares de Dongfeng/NWI y 21 estaciones de CIMEX+MITRANS; conectores CCS2 mayoritarios.»
- **Restated**: Existen 32 estaciones de carga (11 solares Dongfeng/NWI + 21 CIMEX+MITRANS) con conectores CCS2 mayoritarios.
- **Internal/External evidence**: §36 (1124), storytelling §6 (1937), §42/§41 (12 referencias en el mapa), `Data/mapas/infraestructura_ev_cuba.md`. ⚠️ CONTRADICCIÓN VIGENTE: storytelling §2 (1851) afirma que «la red de electrolineras todavía no está desarrollada en el país: se anuncia que está en construcción, y aun cuando se complete será insuficiente», mientras §6 las presenta como infraestructura existente; el corpus no distingue entre estaciones anunciadas y operativas.

### C044 — Cifras de la corrida del 18/11 en el storytelling (históricas)

- **Section**: §45
- **Lines**: 1248–1252
- **Types**: result
- **Excerpt**: «(cifras de la corrida del 18/11/2026, anteriores a la corrida vigente de §59): la mediana de 23.000 USD, la antigüedad media de 6,3 años, las 34 marcas, la depreciación de −5,43 % anual, los 27 grupos comparables y las 30 oportunidades infravaloradas.»
- **Restated**: La versión del storytelling previa a §59 usaba mediana 23.000 USD, antigüedad 6,3 años, 34 marcas y −5,43 % anual.
- **Internal/External evidence**: §45 (1250), §59 (1415), `kpis.csv`. ᵛ Explícitamente marcada como anterior a la corrida vigente; no contradicción vigente.

### C045 — Segmentación premium/no premium para la narrativa

- **Section**: §48; storytelling §4
- **Lines**: 1272–1281, 1899
- **Types**: definitional, methodological
- **Excerpt**: «**Premium:** Mercedes-Benz, BMW, Audi, Lexus, Volvo, Porsche, Land Rover, Jaguar, Cadillac, Infiniti y Acura. … El modelo econométrico conserva sus tres niveles (`premium`, `medio`, `economico`); la narrativa usa solo dos grupos para ser legible.»
- **Restated**: La narrativa agrupa 11 marcas como premium y el resto como no premium, mientras el modelo mantiene tres tiers.
- **Internal/External evidence**: §48 (1276–1279), `Data/analisis_rentabilidad/marcas_cuba.md`, storytelling (1899), `config.py`. ⚠️ Coherencia: §1319 (20/11) añadió Land Rover, Jaguar, Infiniti y Acura al tier premium, alineándose con esta lista.

### C046 — [23], [24] y [25]: «citados como marco» vs «Citada: no»

- **Section**: §71.6; README «Documentación»; `Data/referencias.md`
- **Lines**: 1566, 1614, 1751–1753, 2577–2581
- **Types**: citation-grounded
- **Excerpt**: «Priestley [23], Hohensinner [24] y Wenger [25] son los antecedentes directos del diferenciador de procedencia y calidad, citados aquí como marco sin discusión de resultados; Hulten [12] y Akerlof [1] permanecen en el mapa sin entrar en este contraste.»
- **Restated**: Las referencias [23], [24] y [25] están citadas en el informe como marco de procedencia y calidad.
- **Internal/External evidence**: §71.6 (1566), README (1751–1753), `Data/referencias.md` (2577–2581). ⚠️ CONTRADICCIÓN VIGENTE: README y `referencias.md` marcan exactamente esas tres entradas como «Citada en el informe: no». Tensión similar para [12] («en el clúster 2 del mapa» en §1566 vs «Citada: no» en 1740/2555), aunque la distinción mapa/cuerpo pudiera resolverla; para [23]–[25] el choque es directo.

### C047 — Búsqueda de repositorios cubanos: 648 resultados, 36 relevantes

- **Section**: §49
- **Lines**: 1285–1293
- **Types**: result
- **Excerpt**: «usando 31 consultas en español e inglés … Tras deduplicar se obtuvieron **648 repos**, de los que se depuraron **36 con relación directa o instrumental** al mercado automotor cubano.»
- **Restated**: 31 consultas a la API de GitHub produjeron 648 repos únicos, de los cuales 36 tenían relación con el mercado automotor cubano.
- **Internal/External evidence**: §49 (1287–1291), `Data/github-repos-automotriz-cuba-2026-11-19.md`, EN (1293).

### C048 — Consolidación de repositorios de autos: 25 tablas y 3.958 anuncios

- **Section**: §50
- **Lines**: 1297–1307, 1321
- **Types**: result, methodological
- **Excerpt**: «Se compararon 233 archivos de datos por hash y 76 CSV por contenido ordenado. Se detectaron 12 grupos de duplicados bytes y 11 de duplicados por contenido … Se creó … `referencias_autos.sqlite` con **25 tablas** … De los 3.958 anuncios, **369 ya estaban en nuestra base** y 3.589 son nuevos.»
- **Restated**: La consolidación deduplicó 23 grupos y reunión 25 tablas no duplicadas, con 3.958 anuncios de los que 369 ya estaban en el proyecto.
- **Internal/External evidence**: §50 (1299–1305), `Data/repos-autos-referencias/referencias_autos.sqlite`, `ENCUESTAS_Y_ENTREVISTAS.md`, EN (1307). Encuesta de 33 respuestas; §1321 reconcató 28 interesados.

### C049 — Mejoras del 20/11: deduplicación y reparación de precios

- **Section**: §51
- **Lines**: 1311–1323
- **Types**: result, methodological
- **Excerpt**: «La tabla se reconstruyó desde `anuncios` (fuente canónica): 814 filas con 748 IDs únicos → **744 autos únicos** … `parse_price` ahora interpreta separadores de miles (973 anuncios recuperados …) … **1.301 anuncios locales y 672 de importación** … La mediana local quedó en 21.000 USD.»
- **Restated**: La deduplicación redujo `autos` de 814 filas a 744 únicos y la reparación de precios recuperó 973 anuncios, separando 1.301 locales de 672 de importación.
- **Internal/External evidence**: §51 (1315–1319), EN (1323), `descartes_marketplaces.csv`, `kpis_canal.csv`. ᵛ Cifras del 20/11; la corrida vigente da 1.014 autos, 1.500 locales/691 importación y mediana 21.500 USD.

### C050 — 25 fuentes adicionales y hallazgo normativo 312→340

- **Section**: §52
- **Lines**: 1327–1343
- **Types**: result, citation-grounded
- **Excerpt**: «El resultado está en `Data/fuentes-adicionales-2026-11-20.md`: **25 fuentes** verificadas … **Hallazgo normativo crítico:** la **Resolución 312/2026 de la Aduana General fue derogada por la Resolución 340/2026**.»
- **Restated**: Se verificaron 25 fuentes adicionales y se confirmó que la Resolución 312/2026 fue derogada por la 340/2026.
- **Internal/External evidence**: §52 (1329–1341), EN (1343), README (1694), §4 (83). Fuentes: BCC API, Gaceta 65/2026, ONEI 2025, Womy, Clasificados.st (1.623 anuncios), TecnoTáctil.

### C051 — Descarga completa de los anuarios del ONEI

- **Section**: §53
- **Lines**: 1347–1355
- **Types**: result
- **Excerpt**: «se recorrieron las 12 páginas de anuarios disponibles (2014–2025) y se descargaron **todos los documentos enlazados**: 111 PDF, 7 RAR y 103 archivos Excel extraídos, unos 311 MB en total. … Los 117 enlaces de documento encontrados se descargaron todos; solo se omitieron CSS y favicon.»
- **Restated**: Se descargaron todos los documentos enlazados de los 12 anuarios del ONEI: 111 PDF, 7 RAR y 103 Excel extraídos (~311 MB), sin archivos sospechosos por MIME.
- **Internal/External evidence**: §53 (1349–1353), `Data/fuentes-oficiales/ONEI/{README.md,INDICE.md}`, EN (1355). ⚠️ Tensión aritmética/documental: §56 (1387) y README (1644) hablan de «233 archivos», frente a 111+7+103=221 archivos contados aquí.

### C052 — Fragmentación de la BD en 82 chunks

- **Section**: §54
- **Lines**: 1359–1367
- **Types**: result, methodological
- **Excerpt**: «`Data/Revolico/revolico.sqlite` (849.465.344 bytes en el momento del chunk; la base viva es mayor) se dividió en **82 chunks de 10 MB** … con un `MANIFEST.json` que guarda el SHA-256 del archivo completo, el orden, el offset y el hash de cada fragmento. La verificación de los 82 chunks dio OK.»
- **Restated**: La BD de Revolico se dividió en 82 fragmentos de 10 MB con manifiesto SHA-256 y verificación OK.
- **Internal/External evidence**: §54 (1361–1365), `db_chunks.py`, `chunks/MANIFEST.json`, rama huérfana `chunked-db`. ⚠️ CONTRA MANIFEST vigente: las cifras de filas en §2178 no coinciden con el manifiesto actual (ver C067).

### C053 — Auditoría de 15 fuentes web (14 HTTP 200)

- **Section**: §55
- **Lines**: 1371–1381
- **Types**: result, methodological
- **Excerpt**: «Se consultaron **15 fuentes web**: 14 respondieron HTTP 200 y elTOQUE no respondió desde este entorno. … Se revisaron los 33 repositorios auxiliares: los **7 cubanos** tienen cambios locales sin commitear y solo `AutosxCuba` tiene el remoto atrasado.»
- **Restated**: 14 de 15 fuentes web respondieron HTTP 200; elTOQUE no respondió y 7 repos cubanos tenían cambios locales sin commitear.
- **Internal/External evidence**: `Data/auditoria-fuentes-2026-11-23.md`, `auditar_fuentes.py`, EN (1381). Coherente con §1784 («elTOQUE no responde de forma estable»).

### C054 — Análisis de anuarios: −59 % pasajeros, sin series de parque

- **Section**: §56; storytelling §1; Cuadro 3/4
- **Lines**: 1385–1391, 1815, 2013–2034
- **Types**: result, contextual
- **Excerpt**: «el transporte de pasajeros cayó un 59 % entre 2019 y 2025 y el ómnibus un 71 %; los accidentes bajaron pero la gravedad aumentó (9,9 fallecidos por cada 100 accidentes en 2025). **No hay series de parque automotor ni de matriculaciones**, por lo que esa laguna … no se resuelve con los anuarios.»
- **Restated**: Los anuarios del ONEI muestran una caída del 59 % en pasajeros (2019–2025) y 9,9 fallecidos por cada 100 accidentes en 2025, pero no contienen series de parque automotor ni matriculaciones.
- **Internal/External evidence**: `ONEI/series_oficiales.csv`, `ANALISIS_DATO.md`, Cuadro 3 (2017–2024: 1.899,9→781,1 millones; 1.102,2→324,0 en ómnibus), Cuadro 4 (2025: 7.552 accidentes, 751 fallecidos), §20 (911). Cálculo verificado: 58,9 % y 70,6 %.

### C055 — Reclasificación de enlaces e incorporación de 10 anuncios iTENCEL

- **Section**: §57, §58
- **Lines**: 1395–1409
- **Types**: result
- **Excerpt**: «7 fuentes sin enlaces nuevos; **iTENCEL mostró 10 anuncios nuevos** … La BD pasó de 951 a **961 anuncios** (961 URLs únicas, `integrity_check=ok`). El pipeline se regeneró … **2.014 anuncios limpios**, de ellos 1.323 locales y 691 de importación; mediana local 21.000 USD»
- **Restated**: La reclasificación detectó 10 anuncios nuevos en iTENCEL y su inserción elevó la BD de 951 a 961 anuncios con el pipeline regenerado en 2.014 limpios.
- **Internal/External evidence**: `Data/novedades-fuentes-2026-11-23.md`, `revisar_novedades.py`, copia `itencel.sqlite.bak-20261123`. ᵛ La corrida vigente (§59, `kpis.csv`) da 2.191 limpios, 1.500 locales y mediana 21.500 USD.

### C056 — Storytelling alineado con datos finales y apéndice visual

- **Section**: §59
- **Lines**: 1413–1419
- **Types**: result, methodological
- **Excerpt**: «El relato ahora usa **1.014 autos únicos**, **2.191 anuncios limpios** (1.500 locales y 691 de importación), mediana local de **21.500 USD**, kilometraje mediano de **30.400 km**, **50 marcas**, **115 grupos comparables** y **93 anomalías** (corrida vigente del 27/11/2026 …).»
- **Restated**: La versión vigente del storytelling usa los KPIs de `kpis.csv` y sustituye la depreciación única por una narrativa de no significancia.
- **Internal/External evidence**: `kpis.csv`, `PRESENTACION_STORYTELLING.md` (1793, 1865, 1885, 1993–2003), Cuadro 5 (2036–2049), §60 (1425), `MODELOS_Y_FUNCIONES.md` (2124–2126). Coherente con la tabla versionada.

### C057 — MkDocs Material con build estricto

- **Section**: §61
- **Lines**: 1431–1437
- **Types**: result, methodological
- **Excerpt**: «`mkdocs build --strict` termina sin errores ni enlaces rotos. `site/` queda ignorado por Git y `mkdocs.yml` contiene la configuración.»
- **Restated**: El sitio de documentación compila en modo estricto sin errores ni enlaces rotos.
- **Internal/External evidence**: `generar_sitio_mkdocs.py`, `mkdocs.yml`, §61 (1433–1435), EN (1437). Verificación por ejecución declarada; no reproducible desde este corpus.

### C058 — Factibilidad del timelapse eléctrico y primera corrida

- **Section**: §62
- **Lines**: 1441–1445
- **Types**: result, methodological
- **Excerpt**: «Del APK se extrajeron 2.473 puntos, 244 circuitos y 166 polígonos de zonas a `Data/mapas/circuitos/`. … en su primera corrida real capturó 40 mensajes, deduplicó por ID y dejó 35 circuitos sin luz, 23 mixtos y 2 con luz en `Data/mapas/circuitos_estado.sqlite`.»
- **Restated**: El canal público responde HTTP 200 con mensajes del 23/11/2026 y el primer scrape útil produjo 35 circuitos sin luz, 23 mixtos y 2 con luz.
- **Internal/External evidence**: `Data/mapas/TIMELAPSE_CIRCUITOS.md`, `scraper_circuitos.py`, `circuitos_estado.sqlite`, EN (1445). Informe de debug corrigió fecha local, filtro de relevancia y palabras de afectación.

## Contextual claims (62)

**C059 — Visión: precios dispersos, sin series y tasa informal diaria** — `INFORME_TECNICO.md` §Resumen ES/EN, l. 25, 174 · Types: contextual · «en Cuba, quien busca un auto usado decide con precios pedidos dispersos, sin series históricas y con una tasa informal que cambia cada día.»

**C060 — Objetivo actual: análisis de mercado, producto interactivo diferido** — `INFORME_TECNICO.md` §1, l. 41, 183; §21, l. 917–924 · Types: definitional, contextual · «Su objetivo actual es realizar un **análisis del mercado automotor cubano** … La definición de un producto interactivo … queda diferida a una especialización posterior.»

**C061 — Nombres anteriores conservados por trazabilidad** — `INFORME_TECNICO.md` §1, l. 43, 185 · Types: definitional · «Se conservan los nombres anteriores, *AutoDecide Habana* e *ICD Automotive Market Project*, para mantener la trazabilidad de la documentación ya producida.»

**C062 — El panel y el README son soporte transversal** — `INFORME_TECNICO.md` §2, l. 61, 203 · Types: definitional · «La creación de este informe y del `README.md` es soporte transversal y no cambia la fase activa.»

**C063 — Decisiones de organización de carpetas** — `INFORME_TECNICO.md` §3, l. 67–79, 207–221 · Types: definitional, methodological · «todo el material auxiliar vive dentro de `Auxiliares/`; los clones se hicieron con `--depth 1` … `Copias/` no se registra en este informe por decisión explícita.»

**C064 — Norma marco y resoluciones cotejadas** — `INFORME_TECNICO.md` §4, l. 83, 225 · Types: contextual, citation-grounded · «La norma marco es el **Decreto 163/2026** (Gaceta Oficial No. 65 Ordinaria, 04/08/2026, vigente desde el 11/08/2026), que deroga el Decreto 119/2024.»

**C065 — 14 organismos con competencia sobre el mercado** — `INFORME_TECNICO.md` §5, l. 91, 233 · Types: contextual · «Se documentaron **14 organismos** con competencia sobre el mercado: Consejo de Ministros/Estado, MINCEX, MINCIN, MITRANS, CEMA, MFP, ONAT, Aduana General, BCC, MININT, MINJUS, MEP, MINREX y MINSAP.»

**C066 — Cambio de buscador tras CAPTCHA** — `INFORME_TECNICO.md` §5/§11, l. 87, 151, 229, 293 · Types: contextual, methodological · «Dos búsquedas iniciales en DuckDuckGo, 30 páginas cada una, con bloqueo por CAPTCHA: se cambió a Yahoo y visitas directas.»

**C067 — Criterio operativo de términos de uso** — `INFORME_TECNICO.md` §10, l. 143, 285; README l. 1782 · Types: definitional, contextual · «No se sortean muros de pago ni áreas privadas; para contenido público que devuelve 403 se documenta el bloqueo y se usa navegación con fingerprint de Chrome y FlareSolverr.»

**C068 — Protección de datos antes de publicar** — `INFORME_TECNICO.md` §10, l. 144, 286 · Types: definitional · «antes de publicar resultados deben verificarse las normas cubanas vigentes y aplicar solo datos agregados, sin nombres, teléfonos ni información personal de anunciantes.»

**C069 — Problemas resueltos del scraping** — `INFORME_TECNICO.md` §11, l. 147–156, 289–298 · Types: methodological, contextual · «| HTTP 202 y página “anomaly” | Pausa 7–10 s con jitter, backoff exponencial y cooldown. | … | Repetidos y mirrors | Deduplicación por título normalizado, prefijo y dominio. |»

**C070 — Esquema SQLite por tienda con 30 campos** — `INFORME_TECNICO.md` §8, l. 115, 257 · Types: definitional, methodological · «Se diseñó una base SQLite por tienda con una tabla `vehiculos`: identificación … y 30 campos estructurados (`marca`, `modelo`, `anio`, `precio`, `moneda`, `km` …).»

**C071 — Nueve marketplaces con inventario real y una docena vacía** — `INFORME_TECNICO.md` §12.1, l. 160, 302 · Types: result, contextual · «El mercado habanero tiene nueve marketplaces con inventario real y una docena con categorías vacías o solo piezas.»

**C072 — El scraping sostenible depende del ritmo, no del TLS** — `INFORME_TECNICO.md` §12.3, l. 162, 304 · Types: contextual, methodological · «El scraping sostenible depende del ritmo, la sesión y la reanudación, no principalmente del fingerprint TLS.»

**C073 — La regla de las 10 páginas evitó repetidos** — `INFORME_TECNICO.md` §12.4, l. 163, 305 · Types: methodological · «La regla de las 10 páginas evitó consumir resultados repetidos.»

**C074 — Asimetría de información y calidad por antigüedad (PUCE)** — `INFORME_TECNICO.md` §17, l. 833; §19, l. 877 · Types: contextual, citation-grounded · «Asimetría de información (Akerlof); clasificación de calidad por antigüedad (≤5 años alta, >5 años con defectos); encuesta a 130 comerciantes».

**C075 — Aporte de los trabajos de variación de precios** — `INFORME_TECNICO.md` §17, l. 834–844 · Types: contextual, citation-grounded · «| `Hombros/RESUMEN_NUEVAS_BUSQUEDAS.md` (variaciones de precio, 2 trabajos útiles) | Variación de precios en seminuevos | Serie temporal de precio y depreciación por año |»

**C076 — Requerimientos derivados para fases 7–8** — `INFORME_TECNICO.md` §17, l. 846, 848 · Types: definitional, methodological · «(1) esquema común con precio+moneda normalizada … (4) modelo de rentabilidad = precio de reventa esperado − precio de compra − costos − impuestos; (5) serie temporal con snapshots … La ponderación de preferencias del usuario y el producto interactivo quedan para la especialización futura.»

**C077 — Fuentes oficiales/gremiales vs anuncios como señal de precio** — `INFORME_TECNICO.md` §18, l. 854–869 · Types: contextual, methodological · «las fuentes oficiales y gremiales sirven de **contexto y validación**; los anuncios y redes son la **señal de precio** pero no sustituyen estadísticas oficiales.»

**C078 — Marketplaces publican precios pedidos, no transaccionados** — `INFORME_TECNICO.md` §18, l. 862; §71.4, l. 1550 · Types: definitional · «No son estadísticas oficiales; son precios **pedidos**, no transaccionados … requiere dedup, verificación y sesgo declarado.»

**C079 — elTOQUE es medio independiente, no BCC** — `INFORME_TECNICO.md` §18, l. 864 · Types: contextual, definitional · «No verificados en vivo; elTOQUE es medio independiente, no BCC | Tasa informal/P2P, separada de la oficial»

**C080 — Datasets sintéticos solo como referencia metodológica** — `INFORME_TECNICO.md` §18, l. 865 · Types: contextual · «Declarado en los propios README | Solo referencia metodológica, nunca precio real de Cuba»

**C081 — Marco general de análisis en 8 pasos** — `INFORME_TECNICO.md` §19, l. 873–882 · Types: definitional, methodological · «1. **Pregunta y decisión**: qué se decide, para quién y en qué horizonte … 8. **Entrega y monitoreo**: dashboard de mercado, limitaciones y actualización periódica.»

**C082 — Adaptación a Cuba/Habana: monedas sin mezclar** — `INFORME_TECNICO.md` §19, l. 886–891 · Types: definitional · «La Habana; autos de 4+ ruedas; canales formal e informal; precios anunciados en CUP/USD/MLC/EUR **sin mezclar**.»

**C083 — Métodos adaptados y límites declarados** — `INFORME_TECNICO.md` §19, l. 889–891 · Types: methodological, contextual · «comparables por modelo ±2 años y municipio; rentabilidad = reventa esperada − compra − reacondicionamiento − impuestos … Límites: precios pedidos no transaccionados, sesgo de supervivencia de anuncios, sin datos personales.»

**C084 — Marco analítico detallado en nueve bloques** — `INFORME_TECNICO.md` §20, l. 897–907 · Types: definitional · «El marco operativo completo consta de nueve bloques … 9. **Validación y entrega**: dedup, manejo de missing, sensibilidad a moneda y supuestos …»

**C085 — Lo que ya existe y lo que falta** — `INFORME_TECNICO.md` §20, l. 909–911 · Types: contextual, result · «**Lo que ya existe:** BD de 6.334 anuncios / 317 autos … **Lo que falta por conseguir:** extracción estructurada de año/km/marca/modelo … precios de transacción reales; estadísticas oficiales cubanas de parque y matriculaciones …» ᵛ Cifras de anuncios/autos superadas.

**C086 — Cambio de objetivo a petición del usuario** — `INFORME_TECNICO.md` §21, l. 915–924 · Types: contextual, definitional · «A petición del usuario, el objetivo inmediato deja de ser la recomendación interactiva de compra y pasa a ser **un análisis de mercado**.»

**C087 — Supuesto de anuncio activo = comprable** — `INFORME_TECNICO.md` §23, l. 939, 943 · Types: definitional, methodological · «todos los registros tienen `status=PUBLISHED` y página verificada en la captura, por lo que se asume que son comprables; no se comprueba disponibilidad en tiempo real.»

**C088 — Supuesto de catálogos: disponible y publicado el día de captura** — `INFORME_TECNICO.md` §25, l. 957 · Types: definitional, methodological · «para concesionarios y páginas similares (`CATALOGOS`) se asume que todo el catálogo está disponible salvo que la página indique lo contrario y que se publicó el día de la captura (`fecha_publicacion = scraped_at`)»

**C089 — Reinicio automático del servicio de Revolico** — `INFORME_TECNICO.md` §25, l. 956 · Types: methodological · «`revolico-scrape.service` ahora tiene `Restart=on-failure`, `RestartSec=30`, `StartLimitIntervalSec=300` y `StartLimitBurst=20` …»

**C090 — Librerías de mapas instaladas** — `INFORME_TECNICO.md` §25, l. 955 · Types: contextual · «`geopandas 1.2.0`, `shapely 2.2.0`, `pyproj`, `folium 1.0.0`, `mapclassify`, `geopy` (además de matplotlib/seaborn/plotly ya instaladas).»

**C091 — `updatedOnToOrder` es marcador de ranking, no de edición** — `INFORME_TECNICO.md` §16, l. 821, 825 · Types: methodological, result · «el campo `updatedOnToOrder` del listado resultó ser un marcador de ranking y no de edición, así que el salto de descarga queda desactivado por defecto (`--skip-unchanged`)»

**C092 — Sin credenciales MTProto; vista pública de Telegram** — `INFORME_TECNICO.md` §28, l. 986 · Types: contextual, methodological · «No hay credenciales MTProto (`TELEGRAM_API_ID`/`TELEGRAM_API_HASH` vacías), así que se implementó … que lee la vista pública `t.me/s/<canal>` y pagina con `?before=<id>`.»

**C093 — Once canales adicionales descartados** — `INFORME_TECNICO.md` §28, l. 990, 992 · Types: contextual · «Ninguno publicó anuncios de autos accesibles sin unirse: son noticias, eventos, compra-venta general, repuestos o grupos con invitación.»

**C094 — Objetivo de 100 canales superado** — `INFORME_TECNICO.md` §29, l. 1007 · Types: result · «Objetivo de 100 canales de referencia superado (119). El descubrimiento usa 26 búsquedas en tgden.com y valida cada usuario con `t.me/s/`, filtrando por contexto cubano.»

**C095 — Modo `--solo-descubrimiento` sin escribir en BD** — `INFORME_TECNICO.md` §32, l. 1031–1039 · Types: definitional, methodological · «**no hay descarga de anuncios, ni clasificación definitiva, ni inserción en `anuncios`/`autos`/`revision`**; se detiene al llegar a `FECHA_MINIMA = 2021-01-01` …»

**C096 — Instalación de librerías para el esqueleto de análisis** — `INFORME_TECNICO.md` §34, l. 1075 · Types: contextual · «Instalé además `statsmodels 0.15`, `pyarrow 26`, `kaleido`, `nbformat` y `nbconvert`. `duckdb` se desinstaló porque produce `Illegal instruction` en esta CPU; se usa Parquet + Pandas en su lugar.»

**C097 — Puerto Eléctrico de La Habana como fuente abierta** — `INFORME_TECNICO.md` §35, l. 1104, 1114 · Types: contextual · «Descargué tres APKs desde la API de Apklis … **Circuitos Habana** (`com.ermetic.circuitoshabana`, v2.2), **Apagones Habana** y **Donde Hay Luz Habana**.»

**C098 — Coordenadas de concesionarios extraídas de sus webs** — `INFORME_TECNICO.md` §36, l. 1122 · Types: contextual, result · «BDC One: 23.1155203,-82.3596368 y 23.0992805,-82.3050631; Dongfeng: 23.1250339,-82.4227564 … geocodificó una dirección adicional con Nominatim.»

**C099 — Mapa offline sin internet** — `INFORME_TECNICO.md` §36, l. 1123; §42, l. 1213 · Types: result · «Se generó `Data/mapas/mapa_ofline.html`: contorno de Cuba embebido + marcadores + Plotly incluido, funciona sin internet.»

**C100 — Reporte automático cada 5 minutos** — `INFORME_TECNICO.md` §38, l. 1146–1157 · Types: result, methodological · «actualiza **`Data/progreso_reporte.md` cada 5 minutos** con: conteos de `revolico.sqlite` … estado de las colas … estado de los servicios systemd.»

**C101 — Descripción actual del repositorio** — `INFORME_TECNICO.md` §40, l. 1183 · Types: contextual · «Descripción actual del repo: *"Minimizar los gastos de la compra de coches en La Habana Cuba"*.»

**C102 — Color y símbolo por tipo de elemento del mapa** — `INFORME_TECNICO.md` §42, l. 1206–1211; `mapas/README.md` l. 2488–2493 · Types: definitional · «| Gasolinera | negro | círculo | … | Estación de carga | verde | diamante | … | Concesionario | azul | cuadrado | … | Taller | rojo | triángulo |»

**C103 — Fuentes de talleres y anti-bot** — `INFORME_TECNICO.md` §42, l. 1215 · Types: contextual, methodological · «**Cybo devolvió 403 con curl_cffi**, por lo que se aplicó el stack anti-bot disponible: `patchright` … y FlareSolverr en `http://127.0.0.1:8191/v1`. Las direcciones se geocodificaron con Nominatim y Photon»

**C104 — Reconciliación de la encuesta de demanda** — `INFORME_TECNICO.md` §51, l. 1321; storytelling l. 1923 · Types: result · «el cruce filtra ahora `interes=1`, dando **28 interesados** (14 eléctrico, 10 combustión, 4 híbrido) en lugar de los 29 que contaba el script anterior»

**C105 — Retención estimada, no medida** — `INFORME_TECNICO.md` §63, l. 1453; `ALCANCE_Y_RETENCION.md` l. 2269–2282 · Types: methodological, contextual · «La estimación de retención … es **inferencia de diseño, no medición**: de cada 100 visitantes, ~58 leerían el primer párrafo, ~16 llegarían al cierre y ~5 volverían con intención de consulta.»

**C106 — Corrección quirúrgica del storytelling como landing** — `INFORME_TECNICO.md` §63, l. 1449–1451; `ALCANCE_Y_RETENCION.md` l. 2257–2265 · Types: methodological · «antes de la revisión tenía fricción inicial (metadatos antes de la promesa), un H2 genérico, el dato fuerte enterrado y ninguna llamada a la acción. Se aplicaron correcciones quirúrgicas … se corrigió además un carácter cirílico en «largo».»

**C107 — Arquitectura de tres carriles desacoplados** — `AUTOMATIZACION.md` l. 2315–2317; §64, l. 1461 · Types: definitional, methodological · «**Recolectar → procesar → publicar.** Ningún job de recolección hace `git push`; ningún push dispara scrapers.»

**C108 — `Linger=yes` y timers persistentes** — `AUTOMATIZACION.md` l. 2352, 2382–2389; §65, l. 1469 · Types: methodological · «`loginctl enable-linger` **ya ejecutado** (Linger=yes) … timers `Persistent=true`: los jobs sobreviven al logout y recuperan el ciclo perdido tras un apagón.»

**C109 — Regla de oro de los snapshots inmutables** — `AUTOMATIZACION.md` l. 2363–2375 · Types: definitional · «un snapshot se escribe una vez y nunca se sobrescribe; el estado actual es un puntero. Así se puede reconstruir qué se sabía en cualquier fecha.»

**C110 — Estimación de ancho de banda** — `AUTOMATIZACION.md` l. 2397–2406; §65, l. 1469 · Types: methodological, contextual · «**Total estimado** … **~2–3 MB/mes** … **~56–100 MB/mes** … Son estimaciones de diseño, no mediciones de facturación.»

**C111 — Sin internet no se puede scrapear** — `AUTOMATIZACION.md` l. 2395, 2410 · Types: contextual · «**Sin internet no se puede scrapear**: la recolección necesita red. Lo que sí es posible es que ocurra **sin que tú estés presente ni conectado a la sesión** …»

**C112 — Watermark en la misma transacción que el KPI** — `ARQUITECTURA_DATOS.md` l. 2217, 2235 · Types: definitional, methodological · «el watermark se actualiza en la misma transacción que el KPI. Si la corrida muere, el watermark no avanza. … actualizarlo antes del cómputo pierde datos; después, duplica.»

**C113 — Reglas de tamaño de archivos Parquet** — `ARQUITECTURA_DATOS.md` l. 2203 · Types: contextual, citation-grounded · «archivos Parquet de 100 MB a 10 GB, row groups de 100K–1M filas, al menos 100 MB por partición, evitar particiones diarias si cada día pesa poco y evitar más de ~2.000 archivos.»

**C114 — Polars como segundo motor solo con medición** — `ARQUITECTURA_DATOS.md` l. 2197, 2230 · Types: contextual, citation-grounded · «~1,15–1,33× más rápido que DuckDB en benchmarks de proveedor … Segundo motor, solo con medición … Evaluar Polars con medición antes/después antes de reescribir transforms»

**C115 — Peso en GitHub y mapa de espacio** — `ESTRUCTURA_ESPACIO.md` l. 2421–2425; §68, l. 1493–1497 · Types: contextual, result · «La API de GitHub reporta **205.002 KB ≈ 0,20 GB**. Ese número cuenta solo el historial normal … En esta computadora, la copia de esos archivos grandes ocupa **3,3 GB** (174 archivos).»

**C116 — Reducción de 20 GB a 10 GB con mudanzas** — `INFORME_TECNICO.md` §67, l. 1485–1489 · Types: result · «El repositorio pasó de 20 GB a 10 GB. … Las leyes y las herramientas de scraping **no se borraron**: se mudaron a `~/Utilidades/Leyes` y `~/Utilidades/HerramientasScraping`.»

**C117 — Declaración de uso de IA con huella en reviews/** — `INFORME_TECNICO.md` §69, l. 1503–1507; `MODELOS_Y_FUNCIONES.md` l. 2069 · Types: contextual, methodological · «Las herramientas de IA … se usaron en investigación, redacción, código y traducción. Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas; la huella queda en `reviews/`, `manifiesto_ejecucion.jsonl` y `VERSIONES.json`.»

**C118 — Referencias externamente verificadas** — `INFORME_TECNICO.md` §70, l. 1511–1515; README l. 1729 · Types: citation-grounded · «Akerlof (1970), *The Market for "Lemons"* (identidad y DOI 10.2307/1879431 verificados …); UK Department for Transport / DVLA …; ANFAC …; AEADE …»

**C119 — Convención de 41 referencias y estados de verificación** — `INFORME_TECNICO.md` §71.7, l. 1568–1614; `Data/referencias.md` l. 2526–2531 · Types: citation-grounded · «Los metadatos se verificaron en vivo con OpenAlex/Crossref. `metadata incomplete` indica que algún campo no pudo confirmarse; esas entradas no se presentan como referencias verificadas.»

**C120 — Declaraciones: consentimiento, licencia y conflictos** — `INFORME_TECNICO.md` §71.8, l. 1616–1620; README l. 1780 · Types: contextual, definitional · «Se declara ausencia de conflicto de intereses. El tema no se considera de doble uso sensible, con la salvedad de que los anuncios contienen datos de contacto que se excluyen de la publicación. … licencia MIT para código, CC BY 4.0 para datos derivados»
