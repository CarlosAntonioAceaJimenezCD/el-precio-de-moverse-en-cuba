---
type: audit-artifact
phase: e1-claims
slug: corpus-diploma-2026-12-02-v3
generated_at: 2026-12-02T00:00:00Z
audited_document: corpus total (10 archivos)
language: es
---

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

