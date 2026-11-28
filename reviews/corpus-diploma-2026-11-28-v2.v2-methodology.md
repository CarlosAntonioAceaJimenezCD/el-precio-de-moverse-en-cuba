---
type: audit-artifact
phase: v2-methodology
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T23:55:00-05:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

# V2 — Methodology (findings)

### F-V2-001 — Dos baselines triviales y una referencia de campo superan el mínimo diploma

§71.1 (líneas 1523–1534) registra «Mediana global ( ingenua )» con MAE 18.257,48 USD sobre 1.479 anuncios y «Mediana por marca» con MAE 16.666,23 USD sobre el mismo n, además de «Egyptian-Used-Cars» como contraste cualitativo: «su esquema no es compatible con la muestra local, por lo que no se calcula MAE propio». El modelo principal propio se reporta aparte con R² 0,101 sobre 591 observaciones (línea 1532). `ARQUITECTURA_DATOS.md` (línea 2190) aclara que las dos líneas base publicadas son predictivas, no experimentales, porque el diseño es observacional y no hay grupos asignados al azar. El criterio `V2.baselines` para `level=diploma` se lee: «≥1 baseline; may be trivial (random / mean predictor / simplest model).» El corpus presenta dos baselines triviales con métrica, una referencia de ingeniería del campo y el modelo propio.

— polarity: positive · confidence: high · related: [[#C015]], [[#C001]], [[#C020]] · criteria: V2.baselines.diploma

### F-V2-002 — Ablación explícita de `hp`: dos configuraciones propias con CSV de respaldo

§71.2 (líneas 1536–1540) y `MODELOS_Y_FUNCIONES.md` §3.1 (líneas 2112–2126) documentan dos especificaciones del mismo sistema: el modelo completo `log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)` (30 observaciones, R² 0,319, p del F 0,228) y el modelo principal sin el término `hp` (591 observaciones, R² 0,101). `outputs/tables/modelo_muestra.csv` consigna ambas filas con n, R² y p del F. El criterio `V2.ablations` para `level=diploma` se lee: «Implicit ablations acceptable (e.g., comparing two configurations of own system).» La comparación entre dos configuraciones propias está aquí declarada de forma explícita, con fórmula y CSV de respaldo.

— polarity: positive · confidence: high · related: [[#C010]], [[#C009]] · criteria: V2.ablations.diploma

### F-V2-003 — La ablación de `hp` cambia especificación y muestra en el mismo contraste

El propio §71.2 (línea 1538) afirma: «El cambio de especificación y el cambio de muestra se informan juntos». §3.1 (línea 2124) detalla que la muestra se reduce a 30 porque `hp` solo está presente en 52 filas y `mileage_km` en 572, de 1.006 candidatas; sin `hp` la especificación usa 591. El contraste entre R² 0,319 y 0,101 no aísla el efecto del término retirado: las dos configuraciones difieren simultáneamente en tamaño y en la submuestra con kilometraje declarado. El documento atribuye la pendiente positiva de antigüedad del modelo principal a selección, no a una tasa de depreciación (líneas 1540 y 2126). El criterio `V2.ablations` para diploma admite ablaciones implícitas sin exigir aislamiento del componente; la observación es que el contraste publicado es conjunto.

— polarity: neutral · confidence: high · related: [[#C010]], [[#F-V2-002]], [[#F-V2-006]] · criteria: V2.ablations.diploma

### F-V2-004 — Tests no pareados y bootstrap declarados con justificación del diseño

§60 (línea 1425) y §71.3 (líneas 1542–1546) reportan Kruskal-Wallis (H=45,881; marcador `kw_p`=0,00000), Welch t-test codificado pero no ejecutado en la corrida vigente (§3.4, líneas 2140–2144), un intervalo bootstrap de 2.000 réplicas para la diferencia de medianas premium−económico de 10.000 a 30.000 USD (líneas 1527 y 1544) y VIF de 1,09 a 1,43 (líneas 1530–1532 y 2132). La justificación es explícita: «No hay diseño pareado: los anuncios son observaciones independientes, por lo que no se aplican Wilcoxon de pares ni t de diferencias; se usan Kruskal-Wallis y Welch para grupos independientes» (línea 1544). El criterio `V2.statistical_tests` para `level=diploma` se lee: «Recommended for paired comparisons; not required. Reporting std-dev across trials suffices.» No hay comparaciones pareadas en el diseño y el corpus reporta pruebas no paramétricas más intervalos bootstrap, por encima del estándar de desviación estándar entre ensayos.

— polarity: positive · confidence: high · related: [[#C001]], [[#C013]], [[#C014]], [[#C016]] · criteria: V2.statistical_tests.diploma

### F-V2-005 — Cifras literales desincronizadas frente a los marcadores de actualización

§71.5 (línea 1560) declara que `actualizar_numeros.py` reemplaza «solo el número» a partir de los CSV al terminar `run_all.py`; §61 (línea 1435) y §69 (línea 1505) reiteran el mecanismo. Varias cifras siguen como literales sin marcador: §71.2 (línea 1538) publica «R² baja de 0,274 a 0,101» contra 0,3191 en §59 (línea 1417) y `modelo_muestra.csv`; §71.3 (línea 1544) y §71.4 (línea 1554) afirman «28 observaciones» contra 30 en §59 (línea 1417) y §3.1 (línea 2124); `ARQUITECTURA_DATOS.md` (línea 2178) fija «10.384 anuncios, 979 autos» y `AUTOMATIZACION.md` (línea 2386) «2.174 filas limpias», frente a los marcadores vigentes de 2.191 anuncios y 1.014 autos (línea 1415). En la misma §71.5, la versión ES acota el consumo de la semilla al bootstrap «porque las demás etapas son deterministas» (línea 1560) mientras la EN la describe como «propagated to every stage» (línea 1562). El criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named).» La consistencia interna entre declaraciones de distintas secciones queda así parcial.

— polarity: negative · confidence: high · related: [[#C011]], [[#C009]], [[#C010]], [[#C006]], [[#C003]] · criteria: V2.reproducibility_protocol.diploma

### F-V2-006 — Tamaño muestral desigual: 30 observaciones completas frente a 591 y 1.479

§71.3 (línea 1544) mide el tamaño «en anuncios (1.006 candidatas de 8 marketplaces), no en ensayos experimentales» y describe el modelo completo como «por debajo del umbral de 30 filas». §71.1 y §71.2 reportan n=1.479 para los baselines, 591 para el modelo principal y 30 para el completo; §3.1 (línea 2124) precisa que exigir todos los términos descarta la mayor parte de las 1.006 candidatas. §22 (línea 930) y §24 (línea 947) consignan las coberturas parciales de los campos derivados por regex (año 63,5 %, marca 68,4 %, km 6,2 %) sobre 323 autos iniciales. El criterio `V2.sample_size` para `level=diploma` se lee: «≥10 independent trials per configuration; ≥5 datasets/instances». Las ocho fuentes de marketplaces más once concesionarios (§9, líneas 119–135) superan las cinco instancias y cada configuración supera diez observaciones; la asimetría 30 frente a 591 queda documentada como límite.

— polarity: neutral · confidence: high · related: [[#C009]], [[#C010]], [[#C008]], [[#C020]], [[#F-V2-005]] · criteria: V2.sample_size.diploma

### F-V2-007 — Subsección dedicada a amenazas con cuatro tipos y conversión monetaria

§71.4 (líneas 1548–1556) dedica una subsección a «Amenazas a la validez» con entrada para validez externa («solo La Habana y anuncios en línea; los precios son pedidos, no transaccionados»), de constructo («kilometraje y potencia faltan en la mayoría de los anuncios; la condición se infiere del texto»), interna («no hay asignación aleatoria; la ablación es observacional»), estadística conclusiva y conversión monetaria («la TRMI fija de 930 CUP/USD del 18/11/2026 es una convención fechada»). §19 (línea 891) y §20 (línea 911) anticipan los límites de precios pedidos, sesgo de supervivencia y datos faltantes. El criterio `V2.threats_to_validity` para `level=diploma` se lee: «Implicit threats acknowledged in discussion». El reconocimiento aquí es explícito y está estructurado en una subsección, por encima del estándar diploma.

— polarity: positive · confidence: high · related: [[#C087]], [[#C088]], [[#C007]], [[#C083]] · criteria: V2.threats_to_validity.diploma

### F-V2-008 — Protocolo reproducible: semilla, comando único, entradas y dependencias

§71.5 (líneas 1558–1562) declara `SEED = 20261127` en `run_all.py`, propagada por `PROYECTO_SEED` y consumida por el bootstrap de `03c_comparaciones.py`, comando único `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`, puntos de entrada con argumentos (`generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --tablas ...`, `db_chunks.py split|verify|assemble`, `generar_sitio_mkdocs.py`), dependencias fijadas a serie menor en `requirements.txt`, prueba de humo `test_smoke_pipeline.py`, bases crudas bajo Git LFS reconstruibles desde `chunks/MANIFEST.json` y repositorio público. §34 (líneas 1056–1075) enumera la secuencia `01_ingest.py` → `02_clean.py` → `03_eda.py` → `04_stats.py` → `05_benchmark.py` → `run_all.py`, con KPIs, MAE, R², H y VIF publicados en `outputs/tables/`. El criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named).» Dataset, etapas, métricas y comando de regeneración están descritos.

— polarity: positive · confidence: high · related: [[#C057]], [[#C011]], [[#C117]] · criteria: V2.reproducibility_protocol.diploma
