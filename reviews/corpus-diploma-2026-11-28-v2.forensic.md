---
type: audit-forensic
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T23:45:00-05:00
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
  plan: corpus-diploma-2026-11-28-v2.plan.md
  e1: corpus-diploma-2026-11-28-v2.e1-claims.md
  e2: corpus-diploma-2026-11-28-v2.e2-literature.md
  e3: corpus-diploma-2026-11-28-v2.e3-artifacts.md
  v1: corpus-diploma-2026-11-28-v2.v1-structure.md
  v2: corpus-diploma-2026-11-28-v2.v2-methodology.md
  v3: corpus-diploma-2026-11-28-v2.v3-results-evidence.md
  v4: corpus-diploma-2026-11-28-v2.v4-novelty.md
  v5: corpus-diploma-2026-11-28-v2.v5-state-of-the-art.md
  v6: corpus-diploma-2026-11-28-v2.v6-reproducibility.md
  v7: corpus-diploma-2026-11-28-v2.v7-writing.md
  v8: corpus-diploma-2026-11-28-v2.v8-bibliography.md
  v9: corpus-diploma-2026-11-28-v2.v9-ethics.md
  forensic: corpus-diploma-2026-11-28-v2.forensic.md
previous_iterations: [reviews/corpus-diploma-2026-11-28.md]
---
# Auditoría forense — Nivel licenciatura, pasada 2

## §0 — Resumen del documento

Corpus de diez archivos unificados (2.612 líneas), con firma de Carlos Antonio Acea Jimenez, nivel `diploma`, preset `Standard`, pasada 2. Incluye resumen VSN-C bilingüe, hipótesis H1 falsable con Kruskal-Wallis y contribuciones propias. El diferenciador se autolimita a procedencia y normalización, y la pérdida de muestra se reporta como hallazgo. El ecosistema de artefactos (repositorio, chunks, dependencias, semilla, entry point, pruebas, LICENSE, 41 referencias y once CSV) está descrito y verificado en disco. La pasada re-ejecutó E1–E3 y V1–V9 con los criterios `diploma`; E2 funcionó con mapa `degraded: true` y cero consultas de descubrimiento. Respecto de la pasada anterior se reclasificaron 45 hallazgos y se corrigió la autoría.


## §1 — v1-structure


# V1 — Structure (findings)

### F-V1-001 — VSN-C completo, H1 falsable con contraste y cuatro contribuciones enumeradas

El bloque `INFORME_TECNICO.md` abre con dos resúmenes etiquetados: «## Resumen (VSN-C)» (L23) y «## Abstract (VSN-C)» (L172), cada uno con las cuatro casas «Visión / Pasos / Novedad / Contribuciones» (L25–L28) y «Vision / Steps / News / Contributions» (L174–L177). La Visión enuncia el problema —«en Cuba, quien busca un auto usado decide con precios pedidos dispersos, sin series históricas y con una tasa informal que cambia cada día» (L25)—, los Pasos enumeran ocho marketplaces, la normalización con TRMI fechada, la estadística descriptiva, el modelo hedónico y los benchmarks (L26), y la Novedad declara que «la procedencia y la normalización se tratan como objeto de auditoría; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (L27). Las cifras —8 marketplaces, 13 artefactos— se replican en el resumen inglés (L175, L177).

La proposición «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución» aparece bajo el rótulo «Hipótesis falsable (H1)» (L30) y su espejo «Falsifiable hypothesis (H1)» (L179), con test y resultado declarados: «Se usa Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente» (L30). La enunciación acota además el alcance —«Es un contraste no ajustado: antigüedad y kilometraje se examinan por separado en el modelo hedónico» (L30); «This is an unadjusted contrast: age and mileage are examined separately in the hedonic model» (L179)— y el estadístico H = 45,881 se reporta en §71.3 (L1544). La sección «## Contribuciones» (L32–L37) enumera cuatro entregables con rótulos en negrita —«Base compacta reproducible», «Panel interactivo», «Pipeline desatendido», «Expediente de auditoría»— y es el único apartado del corpus titulado con ese rótulo; los mismos cuatro se condensan en la viñeta «Contributions» del abstract (L28, L177).

— polarity: positive · confidence: high · related: [[#F-V1-002]]

### F-V1-002 — Firma a nombre del autor, sin dictamen de tutor ni mapeo de objetivos

El corpus declara diez bloques `# ARCHIVO:` (L8, L1631, L1789, L2067, L2167, L2247, L2307, L2415, L2475, L2522) bajo el encabezado «Revisado como un único documento. Cada bloque indica su archivo de origen» (L1–L3). Ninguno abre con frontmatter YAML ni contiene dedicatoria, agradecimientos u opinión de tutor. El cierre del informe registra «**Firma / Signature:** Carlos Antonio Acea Jimenez.» (L1625), nombre que coincide con el «Autor / Author» de L13 y con «**Última actualización / Last update:** 27/11/2026» (L1626). §71.8 «Declaraciones» (L1616–L1620) consigna consentimiento informado, ausencia de conflicto de intereses, doble uso y licencia MIT para código y CC BY 4.0 para datos derivados, sin dictamen de tutor.

El objetivo de §1 enumera siete dimensiones —«caracterizar estructura, precios, oferta, segmentos, tendencias, asequibilidad y condiciones de rentabilidad» (L41)— sin tabla ni ancla que las mapee a secciones: el marco analítico de §20 (L895–L913) y los resultados de §§22–23, §34, §59–§60 y §71.1–§71.8 no llevan rótulos que las identifiquen como desarrollo de cada dimensión. La sección «Contribuciones» existe solo en la Parte I; la Parte II pasa del «Abstract (VSN-C)» (L172–L177) a «## 1. Objective» (L181) sin apartado propio. La hipótesis enuncia «los tres tiers de marca» (L30, L179), mientras §71.3 reporta que «El contraste incluye la categoría `desconocido` (248 anuncios)» (L1544).

— polarity: neutral · confidence: high · related: [[#F-V1-001]], [[#F-V1-003]]

### F-V1-003 — Serie § resuelta; seis apoyos sin destino y un §71.7 sin el contenido citado

La dimensión V1 es universal, no calibrada por nivel (`evaluator-1-structure.md`, líneas 13–14); el corpus se audita con `level=diploma`. No aparecen marcadores `??`, `Tabla ??`, `Figura ??` ni `\ref{}`. La serie `§N` resuelve contra encabezados existentes: la nota de L63 remite a «§34» (L1052) y «§59–§60» (L1413, L1423), L1121 a «§41» (L1187), L1353 a «§56» (L1385), L1614 a «§17/§19» (L827, L871), «§70» (L1511) y «§71.6» (L1564), y las nueve menciones a «§69» de los bloques y de `Data/referencias.md` remiten a L1503. El recuento bibliográfico coincide en cuatro puntos: «41 referencias» en §70 (L1513), [1]–[41] en la tabla de §71.7 (L1572–L1612), «Referencias y trabajos cercanos (41)» en el README (L1728) y `[1]`–`[41]` en `Data/referencias.md` (L2533–L2612).

Dos anclas no corresponden a su contenido. El README atribuye a «§71.7 del informe» (L1770) la afirmación «la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo»; §71.7 (L1568–L1614) es una tabla de 41 obras y esa frase no figura en él, mientras el diferenciador «de procedencia y normalización, no de algoritmo» que el README adelanta en la misma línea se formula en §71.6 (L1566). El README declara además `INFORME_TECNICO.md (secciones 1–71.15)` (L1773), pero la numeración de §71 se detiene en 71.8 «Declaraciones» (L1616): no existen 71.9–71.15. La nota de L170 —«la numeración de secciones se reinicia en esta parte; las referencias cruzadas se interpretan dentro de cada parte»— convive con la secuencia continua §13–§71 (L310–L1521) a la que apuntan todas las referencias citadas.

En el storytelling, «[Empieza por el principio](#1-por-qué-moverse-en-cuba-cuesta-más-de-lo-que-parece)» (L1799) coincide con «## 1. Por qué moverse en Cuba cuesta más de lo que parece» (L1807), y «[apéndice visual](#apoyos)» (L1803) con `<a id="apoyos"></a>` (L1983). Las seis líneas «*Apoyo: …*» (L1817, L1871, L1889, L1905, L1925, L1943) contienen nueve enlaces a `apendice.md` —ocho anclas distintas: `cuadro-1` a `cuadro-5`, `grafico-1`, `grafico-2` y `grafico-5`— sin destino entre los diez bloques: los cuadros 1–5 y los gráficos 1–6 están insertos en el propio archivo (L1989–L2058), y `apendice.md` solo existe fuera del texto auditado, en `docs/historia/apendice.md`, reescrito por `Auxiliares/herramientas/generar_sitio_mkdocs.py:24-28,50,59`.

— polarity: negative · confidence: high · related: [[#F-V1-002]]

## Resumen

- VSN-C completo en español e inglés, H1 falsable con Kruskal-Wallis y p < 0,001, y cuatro contribuciones enumeradas en su sección propia.
- La firma nombra al autor declarado, pero ningún bloque trae frontmatter, dedicatoria, agradecimientos ni dictamen de tutor, y las siete dimensiones del objetivo quedan sin mapeo a secciones.
- La serie § resuelve y no hay marcadores `??`, pero seis líneas de apoyo apuntan a un `apendice.md` ajeno al corpus, el README cita un §71.7 que no contiene lo atribuido y declara secciones hasta 71.15 cuando el informe termina en 71.8.


## §2 — v2-methodology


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


## §3 — v3-results-evidence


# V3 — Resultados ↔ Evidencia

## Resumen

- Desfase del capturador: `28` vs `30` observaciones, `0,274/0,277` vs `0,3191` de R², `2.174` vs `2.191` filas limpias y `10.384/979` vs `10.419/1.014` del manifiesto; son literales sin marcador `<!-- kpi:… -->` junto a ocurrencias marcadas correctas.
- Divergencias reales: las 30 «oportunidades infravaloradas» son los 30 anuncios con mayor sobreprecio; «ningún coeficiente significativo» contradice el Intercepto p=0,000 del propio Cuadro 5; y el relato publica cifras que él mismo declara retiradas.
- Soporte pleno: KPIs y Cuadros 1–2, baselines, VIF, anomalías, Kruskal-Wallis y series del ONEI coinciden con los CSV vigentes y con el cálculo reproducible.

### F-V3-001 — «30 oportunidades infravaloradas» — `infravalorados.csv` contiene los 30 anuncios con mayor sobreprecio

El storytelling afirma en §2, línea 1867: «detectamos **<!-- kpi:infravalorados -->30 oportunidades infravaloradas** y **<!-- kpi:anomalias -->93 anomalías** entre precio y kilometraje», y reitera en §3, línea 1887: «Con **<!-- kpi:grupos_benchmark -->115 grupos** de marca, modelo y año comparables y **<!-- kpi:infravalorados -->30 oportunidades infravaloradas**, la diferencia entre comprar bien y comprar mal puede medirse en miles de dólares». El Cuadro 1 (línea 1996) solo aporta el denominador de 1.479 usados locales; el respaldo nominal es `outputs/tables/infravalorados.csv` y `benchmark_result.csv` (`grupos=115`, `observaciones=115`).

El CSV citado no sostiene la dirección del claim: sus 30 filas tienen `descuento_pct` negativo en los 30 casos y `price_usd > mediana_grupo` en los 30 casos. El primer registro es un Adler Diplomat de 143.000 USD frente a una mediana de grupo de 12.000 USD, con `descuento_pct = -1091,7`. En `Data/analisis_rentabilidad/scripts/05_benchmark.py:34–37` la magnitud se define como `(mediana_grupo - price_usd) / mediana_grupo * 100` y la selección es `nsmallest(30, "descuento_pct")`, es decir, los 30 mayores sobreprecios del conjunto con `n >= 2`. El número 115 y el número 30 coinciden con los CSV; la etiqueta «infravaloradas» y la interpretación narrativa invierten el signo de la evidencia citada. Divergencia real, no desfase de actualización.

— polarity: negative · confidence: high · related: [[#C018]], [[#C056]]

### F-V3-002 — «Ningún coeficiente resulta estadísticamente significativo» — el Intercepto del propio Cuadro 5 tiene p=0,000

El Cuadro 5, línea 2049, cierra con: «Ningún coeficiente resulta estadísticamente significativo con la base actual». La misma afirmación aparece en §59, línea 1417 («ningún coeficiente alcanza significancia»), en §60, línea 1425 («p mínimo 0,0731») y en `MODELOS_Y_FUNCIONES.md`, línea 2124: «ningún coeficiente alcanza significancia (el p_valor más bajo es 0,0731; antigüedad tiene p = 0,073)».

La tabla citada se contradice en su primera fila: «| Intercepto | 11,5480 | 0,000 |» (línea 2040), y `outputs/tables/modelo_depreciacion.csv` registra `Intercept,11.548,0.0,...`. El p_valor más bajo de la tabla es 0,000, no 0,0731. La afirmación es sostenible para los siete regresores (mínimo `car_age`, 0,0731 en `modelo_resumen.txt` y en el CSV), pero la generalización «ningún coeficiente» y «el p_valor más bajo» excede la evidencia que se cita. Divergencia real de alcance del claim.

— polarity: negative · confidence: high · related: [[#C004]], [[#C009]], [[#C016]]

### F-V3-003 — «28 observaciones» frente a 30 — desfase del capturador con consecuencia analítica

§71.3, línea 1544: «El modelo completo, con 28 observaciones, queda por debajo del umbral de 30 filas y se reporta como límite, no como cumplimiento». §71.4, línea 1554: «el modelo completo usa 28 observaciones y ningún coeficiente alcanza p < 0,05», y la versión EN, línea 1556, repite «28 complete cases». La misma sección, en cambio, lleva marcadores para otras cifras: «<!-- kpi:modelo_n_completo -->30 observaciones completas» en §59 (línea 1417), en Cuadro 5 (línea 2049) y en `MODELOS_Y_FUNCIONES.md` (línea 2124).

`outputs/tables/modelo_muestra.csv` registra `completo,1006,30,0.3191,0.2281` y `modelo_resumen.txt` declara `No. Observations: 30`. El literal `28` carece de marcador y es un desfase del capturador frente a las ocurrencias marcadas. Aquí el desfase no es solo cosmético: la conclusión «queda por debajo del umbral de 30 filas» depende de ese número y deja de sostenerse con 30 observaciones, que igualan el umbral en lugar de quedar por debajo. Se trata, por tanto, de un desfase del capturador que produce una divergencia real en la interpretación del tamaño muestral.

— polarity: negative · confidence: high · related: [[#C001]], [[#C009]], [[#C010]], [[#C011]], [[#F-V3-004]]

### F-V3-004 — R² 0,274 y el ejemplo «0,277 → 0,274» — desfase del capturador

§71.2, línea 1538: «al retirarlo, la muestra pasa de 30 a 591 observaciones de 1.006 candidatas y el R² baja de 0,274 a 0,101». §69, línea 1505: «la revisión detectó un R² citado como 0,277 que el CSV daba como 0,274 y se corrigió con marcadores» (repetido en EN, línea 1507). En la misma §69 se afirma: «Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas».

`outputs/tables/modelo_muestra.csv` da `completo,1006,30,0.3191,0.2281` y `principal,1006,591,0.1012,0.0`, y `modelo_resumen.txt` muestra `R-squared: 0.319`. Las ocurrencias marcadas de §59 (línea 1417), Cuadro 5 (línea 2049) y §3.1 (línea 2124) publican 0,319 y 0,101. Tanto 0,274 como 0,277 son literales sin marcador: el ejemplo con el que §69 ilustra el contraste exhaustivo quedó desfasado respecto del CSV que dice haber corregido. La dirección de la ablación (0,319 → 0,101) sigue sosteniéndose; la cifra de partida y la garantía «cada cifra» no. Desfase del capturador con overclaim procesal.

— polarity: negative · confidence: high · related: [[#C010]], [[#C011]], [[#C117]], [[#F-V3-003]]

### F-V3-005 — «ya no podemos ponerle un número fijo» — el texto publica un coeficiente y un intervalo para la prima premium

Storytelling §4, línea 1903: «con los datos corregidos, esa prima premium dejó de ser significativa y ya no podemos ponerle un número fijo»; §59, línea 1417: «la prima premium dejó de afirmarse como cifra». El respaldo estadístico es correcto: `modelo_depreciacion.csv` da `C(brand_tier)[T.premium],0.6197,0.3957` y Cuadro 5, línea 2043, publica 0,6197 con p 0,396.

La misma evidencia citada incluye dos cifras nominales para la prima: el coeficiente 0,6197 en el Cuadro 5 y el intervalo bootstrap de la diferencia de medianas premium−económico de 10.000 a 30.000 USD en §71.3, línea 1544, con `comparaciones.csv` (`ic_bajo=10000`, `ic_alto=30000`, 2.000 réplicas). El propio §1544 distingue ambos parámetros («no son la misma cantidad»), de modo que la no significancia del coeficiente ajustado está bien descrita; la frase «ya no podemos ponerle un número fijo» no describe el documento que la contiene, que sí fija dos números. Divergencia real presentacional.

— polarity: negative · confidence: high · related: [[#C005]], [[#C014]], [[#F-V3-008]]

### F-V3-006 — KPIs vigentes y Cuadros 1–2 — coincidencia exacta con `kpis.csv` y `kpis_canal.csv`

§59, línea 1415, enumera «<!-- kpi:autos_revolico -->1.014 autos únicos», «<!-- kpi:anuncios_totales -->2.191 anuncios limpios (1.500 locales y 691 de importación)», mediana 21.500 USD, 50 marcas y 93 anomalías. El Cuadro 1 (líneas 1993–2003) añade 1.479 usados, 21 nuevos, media 28.325,49 USD, año 2020, km 30.400 y antigüedad 8,1. `outputs/tables/kpis.csv` contiene exactamente `2191.0`, `1500.0`, `691.0`, `1479.0`, `21.0`, `50.0`, `28325.49`, `21500.0`, `2020.0`, `30400.0`, `8.1`.

El Cuadro 2 (líneas 2009–2011) registra importación usada 691 / 26.000 / 27.046,22; local nuevo 21 / 24.623,66 / 24.729,59; local usado 1.479 / 21.500 / 28.325,49. `outputs/tables/kpis_canal.csv` reproduce las tres filas con los mismos valores. La cadena claim → tabla → CSV es íntegra en este bloque.

— polarity: positive · confidence: high · related: [[#C006]], [[#C056]]

### F-V3-007 — Baselines, VIF y anomalías — tres cifras auxiliares verificadas en sus CSV

§71.1, líneas 1527–1528, reporta «MAE 18.257,48 USD sobre 1.479 anuncios» para la mediana global y «16.666,23 USD sobre 1.479 anuncios» para la mediana por marca; `outputs/tables/baselines.csv` da `mediana_global,1479,18257.48` y `mediana_por_marca,1479,16666.23`. §60, línea 1425, cita «VIF 1,09–1,43»; `outputs/tables/vif.csv` va de `condition_score,1.09` a `car_age,1.43`. §59, línea 1415, cita «93 anomalías»; `outputs/tables/anomalias.csv` tiene 93 filas. Las tres afirmaciones están respaldadas por la evidencia que citan.

— polarity: positive · confidence: high · related: [[#C015]], [[#C016]], [[#C017]]

### F-V3-008 — H1 y Kruskal-Wallis — H=45.881 con p≈0 respaldado por `tests.csv` y `comparaciones.csv`

El resumen, línea 30, declara: «**Hipótesis falsable (H1):** «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución»… Se usa Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente». §60, línea 1425, y §3.3, línea 2136, repiten «H = 45,881 p = 0,00000». `outputs/tables/tests.csv` registra `Kruskal-Wallis precio por tier,45.881,0.0` y `outputs/tables/comparaciones.csv` `precio por tier de marca,1479,45.881,0.0,...`.

El rechazo está sostenido. La formulación «p < 0,001» es más cauta que el dato: el `0,0` de los CSV es un redondeo, no una probabilidad exactamente nula, y el propio §71.3 (línea 1544) lo trata como redondeo. No se observa aquí overclaiming estadístico.

— polarity: positive · confidence: high · related: [[#C001]], [[#C013]]

### F-V3-009 — «El tamaño se mide en anuncios (1.006 candidatas)» frente a n=1479 en `comparaciones.csv`

§71.3, línea 1544, afirma: «El tamaño se mide en anuncios (1.006 candidatas de 8 marketplaces), no en ensayos experimentales», y en el mismo párrafo cuantifica el contraste con H=45.881 y el intervalo bootstrap citando `comparaciones.csv`. Ese archivo registra `n=1479` para «precio por tier de marca», mientras que `modelo_muestra.csv` asocia 1.006 candidatas a los dos modelos hedónicos (`principal` y `completo`).

Ambas cifras son vigentes y están respaldadas en sus fuentes respectivas, pero responden a poblaciones distintas: 1.006 candidatas del modelo y 1.479 anuncios usados locales del contraste. El párrafo presenta 1.006 como medida del tamaño del contraste que cita, sin explicitar el cambio de población. Divergencia real de población, no desfase de actualización.

— polarity: negative · confidence: medium · related: [[#C001]], [[#C013]], [[#C015]]

### F-V3-010 — «2.174 filas limpias» y «10.384 anuncios, 979 autos» — desfase del capturador frente a CSV y manifiesto

`AUTOMATIZACION.md` §6, línea 2386: «Corrida vigente: 2.174 filas limpias, 0 inválidos; la corrida de 2.014 filas quedó registrada como estado anterior». `ARQUITECTURA_DATOS.md` §0, línea 2178: «849 MB → 27,5 MB (10.384 anuncios, 979 autos, 23.703 imágenes, 14.646 revisiones, 12.546 teléfonos y 716 precios), con las mismas filas, columnas y valores; `MANIFEST.json` guarda recuentos y SHA-256 por archivo».

Los respaldos citados dan otras cifras: `outputs/tables/kpis.csv` = 2.191 anuncios limpios, y `data/compacto/MANIFEST.json` = `anuncios.filas 10419`, `autos.filas 1014`, `imagenes 23829`, `revision 15097`, `telefonos 12588`, `price_history 716`. Las ocurrencias marcadas del README (línea 1642: «<!-- kpi:anuncios_revolico -->10.419 anuncios, <!-- kpi:autos_revolico -->1.014 autos») y del storytelling (línea 1865: 2.191 y 1.014) están alineadas. Las dos citas desfasadas son literales sin marcador: desfase del capturador, no una divergencia metodológica.

— polarity: negative · confidence: high · related: [[#C006]], [[#C011]], [[#C052]], [[#C067]], [[#F-V3-003]]

### F-V3-011 — «No hay que editar las cifras a mano» — cobertura parcial de los marcadores

`AUTOMATIZACION.md` §2, línea 2343: «`README.md`, el storytelling, el análisis de alcance y el inventario de modelos llevan un marcador oculto `<!-- kpi:clave -->` justo antes de cada cifra… reemplaza **solo el número**… No hay que editar las cifras a mano». La formulación «justo antes de cada cifra» describe una cobertura total.

Los propios ejemplos rastreados en F-V3-003, F-V3-004 y F-V3-010 son literales sin marcador que quedaron desincronizados: «28 observaciones» (1544, 1554, 1556), «0,274» (1505, 1507, 1538), «2.174 filas limpias» (2386) y «10.384 anuncios, 979 autos» (2178). El mecanismo existe y las ocurrencias marcadas coinciden con los CSV; la afirmación de cobertura completa no se sostiene con esas cuatro cifras. El alcance real del marcador es parcial.

— polarity: negative · confidence: high · related: [[#C011]], [[#C003]], [[#F-V3-003]], [[#F-V3-004]], [[#F-V3-010]]

### F-V3-012 — Gasolineras y carga eléctrica — 137/12, 131/12 y 11+21 conviven sin reconciliación

§41, líneas 1190–1192, reporta «Overpass/OSM devolvió 137 gasolineras en La Habana», «Kargalaya aportó 9 estaciones de carga» más «3 referencias sin coordenadas» de Electromaps, y `gasolineras.csv` (137) y `estaciones_carga.csv` (12); la versión EN, línea 1198, resume «137 Havana fuel stations, 12 EV charging references». §42, línea 1213, cierra con «131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords) y 22 talleres (todos con coords)». La base `Data/mapas/mapa_elementos.sqlite` confirma estos últimos valores: 131 `gasolinera`, 12 `estacion_carga`, 25 `concesionario`, 22 `taller`.

El storytelling añade dos cifras más en línea 1937: «11 estaciones solares de Dongfeng/NWI y 21 estaciones de CIMEX+MITRANS» (32), mientras la línea 1851 sostiene que «la red de electrolineras todavía no está desarrollada en el país: se anuncia que está en construcción». Ninguna sección distingue estaciones anunciadas de operativas ni explica el paso de 137 a 131 gasolineras. Divergencias reales entre fuentes presentadas como corrientes, no desfases de marcador.

— polarity: negative · confidence: high · related: [[#C040]], [[#C041]], [[#C043]]

### F-V3-013 — ONEI — «233 archivos» frente a 111 PDF + 7 RAR + 103 Excel del propio corpus

§53, línea 1349: «se descargaron **todos los documentos enlazados**: 111 PDF, 7 RAR y 103 archivos Excel extraídos, unos 311 MB en total», cifra repetida en EN, línea 1355. §56, línea 1387, habla de «los 12 anuarios del ONEI y sus 233 archivos», y el README, línea 1644, de «los 12 anuarios del ONEI (2014–2025), 233 archivos».

La suma declarada en §53 es 221 documentos, 12 menos que 233. En el directorio `Data/fuentes-oficiales/ONEI/` hay 234 entradas de archivo recursivas, entre ellas los `INDICE.md` anuales y el `README.md`; esa diferencia de 12 coincide con el número de índices, pero el corpus no enuncia esa equivalencia, de modo que las dos cifras presentadas como inventario del mismo conjunto no se reconcilian internamente.

— polarity: negative · confidence: medium · related: [[#C051]], [[#C054]]

### F-V3-014 — Series del ONEI — «−59 %» y «9,9 fallecidos por cada 100 accidentes» verificados por cálculo

§56, línea 1387, afirma «el transporte de pasajeros cayó un 59 % entre 2019 y 2025 y el ómnibus un 71 %; los accidentes bajaron pero la gravedad aumentó (9,9 fallecidos por cada 100 accidentes en 2025)». El Cuadro 3 (líneas 2018 y 2024) da 1.899,9 → 781,1 millones de pasajeros y 1.102,2 → 324,0 en ómnibus; el Cuadro 4 (línea 2034) da 7.552 accidentes y 751 fallecidos en 2025.

El cálculo sobre las cifras citadas reproduce los porcentajes: (781,1 − 1.899,9)/1.899,9 = −58,9 %; (324,0 − 1.102,2)/1.102,2 = −70,6 %; 751/7.552 × 100 = 9,94 %. La afirmación «No hay series de parque automotor ni de matriculaciones» (línea 1387) coincide con la limitación declarada en §53, línea 1353. Claim y evidencia concuerdan con el nivel de redondeo empleado.

— polarity: positive · confidence: high · related: [[#C054]], [[#F-V3-013]]


## §4 — v4-novelty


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


## §5 — v5-state-of-the-art


# V5 — Estado del arte (nivel diploma, pasada 2)

Unidad auditada: el corpus cacheado de 10 archivos (2.612 líneas). Mapa de entrada: `reviews/corpus-diploma-2026-11-28-v2.e2-literature.md`, con 93 solicitudes externas de **verificación**, `degraded: true` y 0 consultas de descubrimiento. Se aplican solo las filas `diploma` de `level-criteria.md` V5: clúster principal de 10–25 obras, ≥30 % de citas de los últimos cinco años, una fuente por afirmación load-bearing y las tres obras más citadas del clúster. Los recuentos del corpus se contrastan con el archivo vivo `Data/referencias.md` allí donde el encargo lo pide.

### F-V5-001 — Mapa de entrada verificado en su identidad, sin búsqueda de descubrimiento

El frontmatter del mapa E2 registra `queries_run: 93`, `papers_l1: 41`, `papers_l2: 10` y `degraded: true` (líneas 1–15), y el §Alcance y método precisa que Crossref, OpenAlex, la API de arXiv y los fetch se usaron para verificar las 41 referencias y sus flags, no para ampliar la bibliografía (líneas 19–38). El apartado «Likely missing important works» declara que, sin consultas de descubrimiento, los tres criterios del skill —top-5 por citas no citada, obra fundacional ausente y obra reciente en la misma sede— quedan no verificables (E2-11, línea 341; §Likely missing, línea 354). El criterio `V5.coverage_breadth.diploma` se lee en `level-criteria.md` línea 118: «The main cluster of work surrounding the thesis topic is covered (10–25 papers)»; los recuentos siguientes se aplican al inventario del documento y a las verificaciones ejecutadas, no a un estado del arte fresco.

— polarity: neutral · confidence: high · related: [] · criteria: V5.coverage_breadth.diploma

### F-V5-002 — Los seis falsos negativos del flag `Citada` están corregidos en `Data/referencias.md`

E2-05 identificó seis falsos negativos —[12], [19], [20], [23], [24] y [25]— que figuraban como «Citada en el informe: no» pese a que §71.6 las nombra con su número (E2-05, línea 335; filas de verificación, líneas 298, 305–306, 309–311). En el archivo vivo `Data/referencias.md` las seis entradas hoy consignan «Citada en el informe: sí (§71.6/§71.7)» en las líneas 32 ([12] Hulten), 46 ([19] Pal), 48 ([20] Arefin), 54 ([23] Priestley), 56 ([24] Hohensinner) y 58 ([25] Wenger). La convención declarada en la cabecera del propio archivo es «`Citada: sí/no` indica mención nominal en el informe» (línea 8), y la corrección es coherente con el texto de §71.6 (corpus, línea 1566). El recuento de entradas con flag «sí» pasa de 9 a 15 de 41: [1], [9], [12], [14], [18], [19], [20], [23], [24], [25], [26], [29], [39], [40] y [41]. Bajo `V5.citation_weight.diploma` («Load-bearing claims must cite at least one source per claim», `level-criteria.md` línea 136), la desincronización que reducía el peso de esas seis obras queda resuelta en el archivo de referencias.

— polarity: positive · confidence: high · related: [[#P012]], [[#P019]], [[#P020]], [[#P023]], [[#P024]], [[#P025]] · criteria: V5.citation_weight.diploma

### F-V5-003 — Deriva residual: el corpus cacheado y la copia del README conservan el flag «no» en esas seis entradas

La corrección verificada en F-V5-002 no alcanza a la unidad cacheada ni a la copia del README: en el bloque `README.md` del corpus, [12], [19], [20], [23], [24] y [25] siguen con «Citada en el informe: no» (líneas 1740, 1747, 1748, 1751, 1752 y 1753), y lo mismo ocurre en el bloque `Data/referencias.md` congelado el 27/11/2026 (líneas 2555, 2569, 2571, 2577, 2579 y 2581). E2-04 ya había registrado una deriva análoga en cinco marcadores `metadata incomplete` entre el archivo vivo y la copia del README (línea 334). C046 del inventario E1 (líneas 460–467) describe todavía el choque como vigente sobre la base del corpus, de modo que la contradicción operacionalizada allí refleja el estado cacheado, no el del archivo corregido. La sección §71.7 sigue siendo el catálogo de 41 filas (corpus, líneas 1568–1614), así que la referencia «§71.6/§71.7» añadida a las seis entradas es imprecisa en su segundo término, del mismo modo que E2-06 la señala para [18] (línea 336).

— polarity: neutral · confidence: high · related: [[#C046]], [[#F-V5-002]] · criteria: V5.citation_weight.diploma

### F-V5-004 — Clúster principal completo en inventario: 12 de 12 obras, dentro de la banda de diploma

El clúster «Modelos de precio, regresión y aprendizaje automático» reúne P009–P020, 12 obras (E2 §Clusters, líneas 86–88), y las entradas [9]–[20] del catálogo §71.7 las cubren íntegramente (corpus, líneas 1580–1591). La bibliografía del documento suma 41 referencias (§70, línea 1513; README, línea 1728) y el mapa E2 confirma la identidad bibliográfica de 41 de 41 (E2-01, línea 331). El rango de `V5.coverage_breadth.diploma` es de 10 a 25 obras: el inventario del clúster principal (12) cae dentro de la banda, mientras el total de la bibliografía (41) la supera por incorporación de clústeres vecinos. La novedad declarada se sitúa en §71.6 (corpus, línea 1566) y en el README (línea 1770).

— polarity: positive · confidence: high · related: [[#P009]], [[#P020]] · criteria: V5.coverage_breadth.diploma

### F-V5-005 — Una fuente por afirmación load-bearing en §71.6, con siete obras en papel argumental

La ampliación de §71.6 vigente en el corpus v2 nombra doce obras: [23], [24] y [25] como «los antecedentes directos del diferenciador de procedencia y calidad»; [14], [26], [9] y [29] en cuatro contrastes explícitos (predicción sobre catálogos estructurados, integración de datos albaneses por scraping, depreciación no lineal y mercado informal de divisas); [18], [19] y [20] «citadas en el mapa sin discusión de resultados»; y [12] y [1] «en el mapa sin entrar en este contraste» (corpus, línea 1566). C002 (E1, líneas 37–47) registra [14], [26], [9] y [29] como evidencia externa de la afirmación load-bearing sobre la novedad. El criterio `V5.citation_weight.diploma` («Load-bearing claims must cite at least one source per claim») queda satisfecho en esos puntos: siete obras sostienen el argumento del diferenciador y cada afirmación de contraste lleva una fuente nominal. Las cinco restantes tienen peso decorativo o están nominalmente excluidas del contraste, sin que el nivel diploma imponga una calibración más fina.

— polarity: positive · confidence: high · related: [[#C002]], [[#P023]], [[#P024]], [[#P025]] · criteria: V5.citation_weight.diploma

### F-V5-006 — Recencia: 18 de 41 referencias (43,9 %) de 2022–2026, por encima del 30 % de diploma

La distribución de años del E2 (líneas 253–265) registra 6 entradas de 2026, 1 de 2025, 6 de 2024, 4 de 2023 y 1 de 2022: 18 de 41 (43,9 %) en la ventana 2022–2026. Incluyendo las dos entradas de 2021 ([16] y [20]) el cómputo es 20 de 41 (48,8 %); el grupo `≤2021` incluye además tres fuentes sin fecha ([39]–[41]) y [38] con año discrepante documentado. Ambas cifras superan el «At least 30% of citations from the last 5 years» de `V5.recency.diploma` (`level-criteria.md` línea 127). Entre las obras con papel argumental en §71.6, tres de siete son de 2022 o posteriores ([9] y [26] de 2026, [29] de 2024), acompañadas de [1] (1970), [14] (2019), [23] (2023) y [25] (2024).

— polarity: positive · confidence: high · related: [[#P009]], [[#P026]], [[#P029]] · criteria: V5.recency.diploma

### F-V5-007 — Top-3 por citas: presentes y verificadas, con peso decorativo en el cuerpo

Los únicos conteos de citas declarados entre las 41 entradas son [19] Pal 2017 (96), [18] Madhusudhanan 2024 (13) y [20] Arefin 2021 (9), las tres del clúster principal. E2-02 (línea 332) los confirma contra OpenAlex al 28/11/2026 y revierte el hallazgo de la pasada 1 que los marcaba como no verificables. Las tres están en la bibliografía y, tras F-V5-002, las tres tienen flag «sí»; sin embargo §71.6 las agrupa como «citadas en el mapa sin discusión de resultados» (corpus, línea 1566). El criterio `V5.missing_important_work.diploma` («the top-3 most-cited of the cluster expected», `level-criteria.md` línea 145) se satisface en presencia y en verificabilidad de los conteos; la ausencia de discusión de resultados no es un incumplimiento de la fila diploma de `V5.citation_weight`.

— polarity: positive · confidence: high · related: [[#P018]], [[#P019]], [[#P020]] · criteria: V5.missing_important_work.diploma

### F-V5-008 — Cobertura efectiva por clúster: 6 de 12 en el principal y 0 de 3 en señales de precio

Con la corrección de los seis flags, las 15 menciones nominales se reparten así: Cluster 1 (asimetría de información, P001–P008) 1 de 8, [1]; Cluster 2 (modelos de precio, P009–P020) 6 de 12, [9], [12], [14], [18], [19] y [20]; Cluster 3 (ética, legalidad y procedencia, P021–P028) 4 de 8, [23]–[26]; Cluster 4 (Cuba y fuentes institucionales, P029–P035 y P039–P041) 4 de 11, [29], [39], [40] y [41]; Cluster 5 (señales de precio en marketplaces, P036–P038) 0 de 3 (E2 §Clusters, líneas 45–251; corpus §71.6 y §70). Las 26 entradas restantes (63,4 %) figuran solo en el catálogo §71.7 o en la tabla de referencias. El criterio `V5.coverage_breadth.diploma` exige el clúster principal de 10–25 obras y no impone cobertura de clústeres adyacentes ni de frontera, por lo que esta distribución se registra como descriptiva y no como incumplimiento del nivel auditado.

— polarity: neutral · confidence: high · related: [[#P001]], [[#P026]], [[#P036]] · criteria: V5.coverage_breadth.diploma

### F-V5-009 — Sin obras ausentes identificadas; los criterios de descubrimiento quedan no verificables

El mapa E2 no identifica títulos ausentes: las 41 entradas reproducen el mapa de origen (`reviews/informe-tecnico-2026-11-27.e2-literature.md`) y las 93 solicitudes se emplearon en verificarlas (E2 §Likely missing, línea 354; E2-11, línea 341). La única laguna visible es de granularidad, no de títulos: [39] GOV.UK, [40] ANFAC y [41] AEADE apuntan a portales y no a documentos o series concretas, y el contenido estadístico atribuido en §70 no es verificable desde las entradas (E2-09, línea 339). Bajo `V5.missing_important_work.diploma` no se emite hallazgo de ausencia: el cotejo de «obra fundacional ausente», «top-5 por citas no citada» y «obra de los últimos 18 meses en la misma sede» no se ejecutó en este encargo.

— polarity: neutral · confidence: medium · related: [[#P039]], [[#P040]], [[#P041]] · criteria: V5.missing_important_work.diploma


## §6 — v6-reproducibility


# V6 — Reproducibilidad (nivel diploma)

## Resumen (3 líneas)

- Los cinco criterios `V6.*.diploma` consultados quedan cubiertos: README con quickstart, `requirements.txt` con 12 dependencias fijadas a serie menor, semilla `SEED = 20261127` declarada en el documento y en el código, entry point `run_all.py` con comando único, y datasets nombrados con fuente y licencia.
- Se registran seis hallazgos positivos y siete negativos/neutros; las lagunas se concentran en artefactos citados que no están en el checkout (`Auxiliares/.venv`, paquete de auditoría diferido, `marcas_cuba.md`, `.bak` de iTENCEL, `revolico-aviso.py`, skills de redacción) y en dos desajustes de redacción.
- Ninguna laguna rompe el umbral diploma —que no exige pinning completo, flag determinista, lockfile, tests ni versiones congeladas—; las contradicciones son internas entre secciones del documento o entre documento y disco.

## Hallazgos

### F-V6-001 — README nombra el proyecto y documenta cómo ejecutar el experimento principal

`README.md` (152 líneas) abre con «# El precio de moverse en Cuba» y declara el repositorio en `README.md:5`. La sección «Quickstart» (`README.md:15–33`, reproducida en el corpus cacheado L1647–1665) contiene el comando `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py` y el resultado esperado de la corrida. El criterio `V6.documentation.diploma` se lee: «README naming the project + how to run the main experiment»; ambos elementos están presentes y el segundo es ejecutable desde la raíz del proyecto.

— polarity: positive · confidence: high · related: [[#F-V6-004]] · criteria: V6.documentation.diploma

### F-V6-002 — requirements.txt presente con 12 dependencias fijadas a serie menor

`requirements.txt` (14 líneas; 12 dependencias activas, de `pandas~=2.2.0` a `mkdocs-material~=9.5.0`) existe en la raíz. Su propia cabecera declara «Fijadas a versiones menores (criterio de reproducibilidad de nivel master)». El §71.5 (L1560) afirma «Las dependencias están fijadas a serie menor en `requirements.txt`», coherente con el archivo. `pyproject.toml`, `environment.yml` y `Dockerfile` están ausentes (E3 §Environment), pero el criterio `V6.environment.diploma` exige únicamente «Dependencies file present … even if loosely versioned»: el archivo satisface el nivel y lo supera en granularidad.

— polarity: positive · confidence: high · related: [[#F-V6-007]] · criteria: V6.environment.diploma

### F-V6-003 — Semilla SEED = 20261127 declarada en el documento y en el código, sin divergencia de valor

El §71.5 (L1560) y `AUTOMATIZACION` (L2335) declaran «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga por la variable de entorno `PROYECTO_SEED`». `Data/analisis_rentabilidad/scripts/run_all.py:16–23` contiene exactamente `SEED = 20261127`, `random.seed(SEED)`, `np.random.seed(SEED)` y `ENTORNO["PROYECTO_SEED"] = str(SEED)`; `scripts/03c_comparaciones.py:20,37` lee `os.environ.get("PROYECTO_SEED", "20261127")` para el bootstrap. El criterio `V6.determinism.diploma` pide «Seeds mentioned in document; presence in code optional», de modo que la mención documental basta y la coincidencia con el código refuerza el claim. El alcance de esa propagación se matiza en F-V6-012.

— polarity: positive · confidence: high · related: [[#F-V6-012]] · criteria: V6.determinism.diploma

### F-V6-004 — Entry point único identificable y comando de reproducción documentado

`Data/analisis_rentabilidad/scripts/run_all.py` (63 líneas) orquesta siete etapas (`STEPS`, L28–36) y encadena actualización de marcadores, panel, Parquet compacto y artefactos (L51–59). El quickstart de `README.md:20–23` y el §71.5 (L1560) lo designan como «Comando único: `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`». El criterio `V6.entry_points.diploma` exige «At least one entry-point script identifiable from documentation or filename»; el documento declara además puntos de entrada con argumentos en L1560 (`generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --tablas ...`, `db_chunks.py split|verify|assemble`, `generar_sitio_mkdocs.py`).

— polarity: positive · confidence: high · related: [[#F-V6-001]], [[#F-V6-013]] · criteria: V6.entry_points.diploma

### F-V6-005 — Datasets nombrados con fuente, rutas verificables y licencia declarada

La tabla «Fuentes de datos» de `README.md:54–64` nombra los 8 marketplaces (Autocubana, iTENCEL, Cogetucarro, Cubisima, Timbirichi, Carros.com, Apululu, VentaCuba), los concesionarios, Revolico, las referencias externas y las fuentes oficiales (ONEI, Gaceta Oficial 65/2026, BCC, elTOQUE). E3 §Datasets inventaría 12 entradas con su ruta de acceso. En disco se verifican `Data/analisis_rentabilidad/outputs/tables/kpis.csv`, `.../baselines.csv`, `Data/Revolico/chunks/MANIFEST.json`, `Data/Revolico/pipeline_chunks/MANIFEST.json`, `Data/fuentes-oficiales/ONEI/series_oficiales.csv` y `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`. `LICENSE` (14 líneas) declara MIT para código y CC BY 4.0 para datos derivados, en acuerdo con `README.md:148` y §71.8 (L1618). El criterio `V6.data_availability.diploma` —«Datasets named with source»— queda cubierto. Nota operativa: `outputs/` está excluido en `.gitignore:45`; los CSV se generan en la corrida y no se versionan, pero existen en el checkout auditado.

— polarity: positive · confidence: high · related: [[#F-V6-008]] · criteria: V6.data_availability.diploma

### F-V6-006 — Pruebas presentes aunque el nivel diploma no las exige

E3 §Tests inventaría cuatro ficheros (`Auxiliares/herramientas/test_dashboard.py`, `test_parquet_compacto.py`, `test_modelo.py`, `test_smoke_pipeline.py`; 327 LOC) y el §71.5 (L1560) cita la prueba de humo `python3 Auxiliares/herramientas/test_smoke_pipeline.py`, verificada en disco. El criterio `V6.tests.diploma` dice «Tests not required», por lo que su presencia es un exceso respecto al nivel y no un requisito pendiente. No hay `pytest.ini` ni `conftest.py` (E3), detalle sin efecto en este nivel.

— polarity: positive · confidence: high · related: [[#F-V6-005]] · criteria: V6.tests.diploma

### F-V6-007 — La ruta Auxiliares/.venv citada en infraestructura describe un entorno retirado

El §6 (L90, L97) afirma «Se creó `Auxiliares/.venv` con patchright 1.64.4, PyPasser 1.1.0, Scrapling 0.5.1…». E3 §Environment registra `Auxiliares/.venv` ausente y solo `Auxiliares/.venv-py/` (885 MB); el §67 (L1487) declara retirado «el entorno de Python antiguo e inservible (1,7 GB)». El quickstart vigente (`README.md:20–22`, L1652–1654) usa `.venv-py`, coherente con el disco. La divergencia se limita a la sección de infraestructura histórica: quien siga L90 no encuentra la ruta, y `Data/mapas/README.md` (L2500–2501) todavía muestra comandos con `.venv/bin/python`. El criterio `V6.environment.diploma` sigue satisfecho por `requirements.txt` (F-V6-002).

— polarity: negative · confidence: high · related: [[#F-V6-002]] · criteria: V6.environment.diploma

### F-V6-008 — Paquete de auditoría a dos años presentado como guardado, ausente en el checkout

`AUTOMATIZACION` §5 (L2370, L2373) describe «Un snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`» y «`DICCIONARIO.md` y `LIMITACIONES.md`»; §3 (L2351) menciona el ledger `_state/lfs_push_ledger.jsonl`. E3 §Missing artifacts y la comprobación en disco confirman que no existen `Data/analisis_rentabilidad/snapshots/`, `LATEST.json`, `DICCIONARIO.md`, `LIMITACIONES.md` ni `Data/_state/lfs_push_ledger.jsonl`; el propio §6 (L2391) declara el ledger y la unificación de chunks como pendientes. Sí existen `Data/_state/watermarks.json`, `Data/_estado/alertas.jsonl`, `Data/_estado/salud.json` y los manifiestos de chunks. Para `V6.data_availability.diploma` el nivel solo exige datasets nombrados con fuente, así que la ausencia no rompe el criterio; introduce una contradicción interna entre §5 (hecho) y §6 (pendiente) sobre la disponibilidad de versiones congeladas.

— polarity: negative · confidence: high · related: [[#F-V6-005]] · criteria: V6.data_availability.diploma

### F-V6-009 — Artefactos de apoyo citados que no resuelven a un archivo inspeccionable

§48 (L1279): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`»; el archivo no existe (comprobado en disco) y la segmentación premium/no premium está en el cuerpo (L1276–1277) y en `config.py`. §58 (L1405): «se hizo copia de seguridad de `itencel.sqlite` antes de escribir (`itencel.sqlite.bak-20261123`)»; la BD existe (54 MB, 961 anuncios) pero no el `.bak`, retirado según §67 (L1487). §27 (L977): «`revolico-aviso.timer` avisa cada 10 minutos mediante `revolico-aviso.py`»; ni el script con guion ni la unidad están presentes (existe `Auxiliares/herramientas/aviso_revolico.py`). §55 (L1377) declara instaladas las skills `technical-writing`, `readme-writing`, `diataxis-docs`, `marketing-copy` y `pptx`, no localizables en los directorios de skills. Ninguno es necesario para `V6.entry_points.diploma` —ya cubierto en F-V6-004—, pero los cuatro son nombres citados en el documento sin contraparte verificable en el checkout.

— polarity: negative · confidence: medium · related: [[#F-V6-004]] · criteria: V6.entry_points.diploma

### F-V6-010 — Enlace relativo apendice.md no resuelve desde el Markdown auditado

`PRESENTACION_STORYTELLING.md` (L1817, L1871, L1889, L1905, L1925, L1943) usa referencias del tipo «*[Cuadro 3](apendice.md#cuadro-3)*». E3 §Missing artifacts verifica que el apéndice existe como `docs/historia/apendice.md` (102 líneas, anclas `#cuadro-1`…`#cuadro-5` y `#grafico-1`…`#grafico-6`) y está declarado en `mkdocs.yml:33` y `docs/historia/index.md`, pero no junto al storytelling. El sitio publicado resuelve los enlaces; la fuente Markdown auditada no. Es discrepancia de ubicación, no ausencia del contenido, y no afecta al criterio `V6.documentation.diploma` ya satisfecho por `README.md`.

— polarity: neutral · confidence: high · related: [[#F-V6-001]] · criteria: V6.documentation.diploma

### F-V6-011 — estado.duckdb citado como diseño, coherente con su ausencia

`ARQUITECTURA_DATOS` §3 (L2210) incluye `estado.duckdb` («watermark + kpi_mes + benchmark_result») dentro del bloque «Diseño propuesto», y §6 (L2242) explica que `import duckdb` falla con `SIGILL` en esta CPU, de modo que la Fase 1 se implementa con pyarrow/pandas. E3 confirma que el archivo no existe y lo clasifica como diseño no implementado, no como contradicción. Queda consignado porque un lector que busque la ruta citada en el inventario de archivos no la halla; el nivel diploma no exige declaración de motor ni lockfile.

— polarity: neutral · confidence: high · related: [[#F-V6-002]] · criteria: V6.environment.diploma

### F-V6-012 — La versión inglesa afirma propagación de la semilla a todas las etapas

La versión española del §71.5 (L1560) matiza «solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas»; la versión inglesa (L1562) resume «The seed is declared and propagated to every stage». En el código, `PROYECTO_SEED` se inyecta en el entorno de todas las etapas (`run_all.py:22–23,40`) pero solo `scripts/03c_comparaciones.py:20,37` lo lee; `run_all.py:17–18` fija las semillas globales de `random` y `numpy` en el orquestador. La redacción inglesa describe el alcance de la propagación de forma más amplia que la española y que el código. El valor de la semilla, en cambio, coincide en ambas versiones y con el código (F-V6-003).

— polarity: negative · confidence: high · related: [[#F-V6-003]] · criteria: V6.determinism.diploma

### F-V6-013 — Jobs programados declarados fuera del checkout

Las secciones §64–§66 (L1461, L1469, L2324, L2389) citan timers y jobs de recolección y publicación. E3 observa en `~/.config/systemd/user/` los cinco timers `precio-{circuitos,calidad,salud,analisis,sitio}`, `precio-revolico` y `precio-push-progreso`, activos según `systemctl --user list-timers`, fuera del checkout; también hay unidades `precio-push-*`, en tensión con «ningún job de recolección hace `git push`» (L2317). Las rutas `~/Utilidades/Leyes/gaceta_catalog.json` (L145) y `~/Utilidades/HerramientasScraping/_clone_log.tsv` (L79) sí existen. Para `V6.entry_points.diploma` basta el entry point verificado en F-V6-004; la programación declarada no es inspeccionable desde el repositorio.

— polarity: neutral · confidence: medium · related: [[#F-V6-004]] · criteria: V6.entry_points.diploma


## §7 — v7-writing


# V7 — Writing and AI patterns (findings)

Corpus de 2.612 líneas, 10 bloques `# ARCHIVO:` unificados. Se describen la prosa y su densidad de patrones; no se emite juicio de autoría. La densidad es universal (sin calibración por nivel); el umbral de licenciatura se aplica solo a la declaración de IA, según lo pedido. Se separan tres registros: bitácora (§14–68 del informe), narrativa (storytelling) y referencia técnica (modelos, arquitectura, automatización). Las cotas `L…` se refieren a las líneas del documento auditado.

### F-V7-001 — Romero Don't 2: la negación fórmula «no X, sino Y» se concentra en el storytelling y se filtra al registro técnico

En el storytelling (L1789–1981) se cuentan 13 «no es», 1 «no es solo», 4 «sino», 2 «no solo» y 6 «ya no»; en el corpus completo, 24 «no es», 6 «sino», 5 «no solo» y 12 «ya no». Una parte hace trabajo: L1843 «El tipo de cambio oficial no es el que se usa en la calle: la referencia real es la tasa informal»; L1867 «La edad ya no explica el precio por sí sola» y L1903 «esa prima premium dejó de ser significativa» registran una revisión epistémica genuina; L2155–2160 («No se usa… No se imputan… No se afirma…») delimitan método. Otra parte es decorativa y se repetiría sin pérdida de información: L1797 «moverse no se decide por un precio: se decide por cuánto costará mañana», L1811 «la distancia no es el problema; la imprevisibilidad lo es», L1831 «no es una decisión simple. Es una decisión financiera», L1837 «la pregunta no es ¿Cuál es el precio?, sino ¿cuánto costará?», L1887 «El dato más fuerte ya no es una curva única, sino una división», L1923 «El precio no solo refleja costos: también refleja lo que la gente espera», L1941 «El mapa no es un adorno: es la vista desde la que se decide…», L1967 «el destino, no una promesa ya cumplida». El tic pasa al registro técnico en L2077 «Estas funciones no "descubren" nada: hacen que los valores sean comparables», L2188 «no es "comprar un motor más rápido", sino cambiar la complejidad», L2282 «La causa del abandono no es calidad, sino tres piezas ausentes» y L2410 «es un radar de novedades, no una serie histórica». Complican el efecto cuatro shudder quotes sobre términos llanos: «auto cubano» (L1885), «descubren» (L2077), «comprar un motor más rápido» (L2188) y «anomaly» (L152–153, L294–295).

— polarity: neutral · confidence: high · related: [[#F-V7-002]], [[#F-V7-006]]

### F-V7-002 — Romero Don't 3: triadas con tercer elemento de cola larga en la narrativa, con enumeraciones legítimas al lado

Las triadas y listas de cuatro con cola desproporcionada se concentran en L1789–1981. Casos de tercer elemento marcadamente más largo o abstracto: L1797 «el combustible cambia con la divisa, el ómnibus ya no llega como antes y el carro propio se volvió infraestructura doméstica»; L1811 «flotas envejecidas, frecuencias irregulares, largas colas y trayectos que se vuelven inciertos cuando escasea el combustible o cuando un vehículo sale del servicio para mantenimiento» (cuatro ítems, el último con subordinación); L1829 «llegar al trabajo, llevar a los niños a la escuela, trasladar mercancías o aprovechar una oportunidad de negocio sin depender de un horario ajeno»; L1859 «es conseguir la pieza, esperar la importación y aceptar que, mientras tanto, el vehículo se queda inmovilizado» (cola larga + Don't 2 en la misma oración); L1897 «con cada año, con cada kilómetro y con cada vez que aparece en un anuncio con la documentación incompleta»; L1949 «23.500 anuncios, historial mensual de precios, econometría, SQL, Tableau y Power BI»; L1951 «ingesta incremental, limpieza y features, análisis exploratorio, modelo econométrico con tests, benchmarks e infravalorados, salidas versionables»; L1975 «una familia, un negocio, una decisión de inversión y una pregunta que merece una respuesta con datos». En el registro técnico el mismo patrón aparece en L2190 «particionar, guardar un watermark, pre-agregar KPIs por mes y compactar archivos» y L2517 «`curl_cffi`…, **`patchright`** (navegador real con fingerprint de Chrome) y **FlareSolverr** (…) para páginas como Cybo que devuelven 403 o verificación de seguridad». Hay triadas equilibradas que sí sostienen ritmo y no caen bajo el tic: L1823 «el trayecto corto, el viaje largo y el servicio nocturno», L1843 «en USD, en EUR o en CUP», L1867 «de dónde viene el auto, en qué moneda se paga y en qué estado llega», L1941 «comprar, vender o invertir». Se excluyen del conteo las enumeraciones de datos —los ocho pasos de L875–882, los nueve bloques de L899–907, la tabla de requerimientos de L831–844, los KPIs y los inventarios de archivos—: son listas funcionales, no triadas retóricas.

— polarity: neutral · confidence: high · related: [[#F-V7-001]], [[#F-V7-003]]

### F-V7-003 — Romero Don't 4 / Don't 5: abstracciones y adjetivos sin ancla numérica, con aterrizaje desigual

Sustantivos-concepto: «infraestructura doméstica» (L1797, L1829), «ecosistema» (L1863), «inteligencia de mercado» (L1927), «observatorio del mercado automotor cubano» (L1967), más los títulos «La curva de valor» (L1895) y «Las cuatro fuerzas invisibles» (L1909). El aterrizaje es desigual: «infraestructura doméstica» se resuelve en la misma frase con «llegar al trabajo, llevar a los niños a la escuela…» (L1829); «Las cuatro fuerzas invisibles» se despliega de inmediato en divisa, reglas, luz y expectativas (L1913–1923); en cambio «inteligencia de mercado» (L1927) queda suspendida como etiqueta tras las cuatro capas. Adjetivos sin ancla directa: «márgenes estrechos», «frecuencias irregulares», «largas colas» (L1811), «más visible y cambia más rápido» (L1825), «parte común del paisaje urbano» (L1819), «red desigual» (L1857), «proporción incómoda» (L1883), «dato más fuerte» (L1887), «prueba sólida» (L2255). La cifra suele estar a un párrafo: L1815 da «781 millones» y «un 59 % menos», L1885 da «21.500 USD», «8,1 años», «30.400 km» y «50 marcas», L2255 da «1.014 autos» y «21.500 USD». Los metaconceptos frecuentes —`análisis` 39, `auditoría` 20, `trazabilidad` 7, `normalización` 6, `arquitectura` 4— tienen referente operativo definido en el propio documento; `significancia` (2) y `reproducción` (1) funcionan como rótulos de sección, no como trampas de abstracción.

— polarity: neutral · confidence: medium · related: [[#F-V7-002]], [[#F-V7-005]]

### F-V7-004 — Pinker: hedging-as-tic prácticamente ausente; metadiscurso escaso y funcional

El registro es declarativo: `relativamente`, `podría`, `presumiblemente` y `tal vez` tienen 0 apariciones en el corpus; `quizá` 2 y `algún` 2. La densidad de hedging-as-tic es baja en todas las secciones y el matiz epistémico que existe es sustantivo, no decorativo: L1867 «no encuentra una pendiente anual estadísticamente significativa», L2124 «no permite afirmar una tasa de depreciación anual», L2251 «Es un análisis de diseño, no una medición», L2271 «supuesto… patrones generales de long-form». Metadiscurso hay poco y ligado a la Orientación: L1879 «Esta sección responde a una pregunta concreta… No explica cómo se obtuvieron los datos; muestra el retrato que dejaron», L2073 «se dice qué se calculó, por qué esa forma y qué límite tiene con los datos actuales». Curse of knowledge parcial: el glosario de L1771 define TRMI, VSN-C, WAHA, MTProto, GQL, SHAP, MAE, KPI, OLS, UTM, E-E-A-T, CDN y long-form, pero llega después de que TRMI y VSN-C aparezcan sin expansión en el Resumen (L25–28) y Kruskal-Wallis y Welch operen sin glosa en el cuerpo (L30, L2134–2142).

— polarity: neutral · confidence: high · related: [[#F-V7-005]], [[#F-V7-007]]

### F-V7-005 — Winston / patrón de IA: plantilla bilingüe y aviso de IA repetido como apertura formulaica

La bitácora (L790–1497) es prosa de registro casi paralela: `Se + verbo` —`Se creó` 6, `Se añadió` 5, `Se documentó` 3, `Se amplió` 3— y 61 resúmenes `**EN.**` que duplican en inglés el párrafo español. Cada entrada sigue *acción → archivo → cifra → EN*; la longitud y la apertura son uniformes, aunque las cifras son concretas. En esta pasada se añade un patrón nuevo respecto de la pasada 1: la frase «El uso de IA en redacción, código y auditoría se declara en §69 del `INFORME_TECNICO.md`» (variantes: «El uso de herramientas de IA en la redacción y el análisis…») aparece diez veces como apertura de bloque —L1780, L1782, L1869, L2069, L2169, L2267, L2309, L2417, L2477 y L2524—. En el README, L1780 y L1782 son párrafos contiguos con redacción casi idéntica («se describe en §69» / «se declara en §69»). Es un opener formulaico más que una atribución por sección. Otros defectos estructurales menores: `## 6. Estado de implementación` se repite en L2377 y L2379, y el resumen VSN-C se duplica en español e inglés (L23–30 / L172–179), el ángulo repetido de Winston, mitigado por la traducción. Los títulos instructivos predominan; las etiquetas metafóricas del storytelling se abren con una frase de orientación (L1879, L1881, L1897) y los apoyos visuales son autocontenidos (L1989, L2013).

— polarity: neutral · confidence: high · related: [[#F-V7-004]], [[#F-V7-007]]

### F-V7-006 — Romero Don't 8: glosas de cierre que repiten lo que el ejemplo ya había mostrado

El storytelling remata cuatro secciones con una glosa explícita: L1891 «Encontramos un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar», L1927 «Cruzar estas cuatro capas convierte un catálogo de anuncios en inteligencia de mercado», L1955 «El diseño está listo para crecer igual que crezcan los datos» y L1973–1977 el cierre en bookquote «Empezamos hablando de esperar el ómnibus… ¿Cuánto cuesta realmente moverse en Cuba?». Glosas internas del mismo tipo: L1813 «esa fue la ecuación: esperar, adaptarse, llegar tarde», L1873 «Este proyecto nace para juntarlas», L1903 «la diferencia termina sintiéndose en la reventa». El dispositivo es convención de género y está documentado como CTA y gancho (L1417, L1451); en cambio, migrado al registro técnico —L2154 «(y por eso el análisis es honesto)», L2269 «inferencia, no medición» reiterando L2251, L2375 «Regla de oro», L2410 «Eso, escrito aquí, es parte de que el proyecto sea confiable en 2028»— funciona como subrayado después de una tabla o una medición que ya había hecho el trabajo.

— polarity: neutral · confidence: medium · related: [[#F-V7-001]], [[#F-V7-005]]

### F-V7-007 — Declaración de IA: umbral de licenciatura cubierto, con visibilidad local resuelta en esta pasada

El criterio `V9.ai_use_declaration.diploma` se lee: «Declaration of generative-AI use in research and writing recommended if any AI tools were used» —recomendada, no exigida—. §69 (L1503–1507) declara en español e inglés las herramientas (OpenCode/Claude Code con las skills `review`, `deep-research`, `technical-writing`), las fases (investigación, redacción, código, traducción), el protocolo de supervisión (cada cifra contrastada contra CSV versionados y pruebas automatizadas; huella en `reviews/`, `manifiesto_ejecucion.jsonl` y `VERSIONES.json`), un ejemplo verificable (R² citado como 0,277 y corregido a 0,274) y la ubicación de la auditoría (`reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` y 13 artefactos). Con eso cubre el umbral de licenciatura y también los tres campos que el umbral de master exige (herramientas, fases y supervisión); no identifica secciones con asistencia significativa, que es el requisito de doctorado. Respecto de la pasada 1 queda cerrada la observación de visibilidad: el storytelling lleva ahora el aviso local en L1869 y los anexos lo repiten en L2069, L2169, L2267, L2309, L2417, L2477 y L2524. Lo que queda es la reiteración formulaica descrita en F-V7-005 y la ausencia de atribución por sección, no una laguna de declaración. El hook para V9 se mantiene en términos descriptivos: el único bloque con densidad `high` es el storytelling y la declaración existe y es visible en el corpus.

— polarity: positive · confidence: high · related: [[#F-V7-005]], [[#F-V7-006]] · criteria: V9.ai_use_declaration.diploma

## Densidad de patrones de IA por sección

| Sección | Densidad | Notas |
|---|---|---|
| INFORME §1–12, Parte I (L23–164) | low | Enunciados breves y tablas; `análisis` y `verificación` con referente concreto; un «no principalmente del fingerprint» en L162. |
| INFORME §1–12, Parte II (L172–306) | low | Espejo traducido de la Parte I; misma baja densidad. |
| §13 Registro de altas (L310–788) | n/a | Tabla de datos (líneas de `git` y LFS), sin prosa que evaluar. |
| §14–33 Bitácora (L790–1048) | medium | Aperturas `Se + verbo`, resumen `**EN.**` sistemático, metaconceptos (`pipeline`, `clasificación`, `reanudación`); hedging 0. |
| §34–68 Bitácora (L1052–1497) | medium | Misma plantilla; se suman Don't 2 en L1480, listas de cola larga y «El detalle está en…». |
| §69–71 Declaración y estándares (L1503–1620) | medium | Zombie nouns (`significancia`, `validación`, `reproducción`, `declaraciones`) y bloques `**EN.**`; la declaración de IA es breve y factual. |
| README (L1631–1784) | low–medium | Listas y tablas limpias; Don't 2 en L1696; aviso de IA duplicado en párrafos contiguos (L1780/L1782). |
| Storytelling §1–9 (L1789–1981) | **high** | Don't 2 (13 «no es» + 6 «ya no» + 4 «sino»), Don't 8 (cuatro cierres con glosa), Don't 3 y Don't 4; adjetivos sin ancla; «En Cuba» 3 veces. **Hook para V9: `ai-pattern-density: high` vs. §69.** |
| Storytelling, apéndice visual (L1985–2064) | low | Cuadros y gráficos autocontenidos; nota metodológica sobria en L2049. |
| `MODELOS_Y_FUNCIONES.md` (L2067–2162) | medium | «Por qué está respaldado/a» como rótulo recurrente; Don't 2 en L2077 y L2154–2160; hedging 0. |
| `ARQUITECTURA_DATOS.md` (L2167–2242) | medium | Don't 2 en L2188; shudder quote; tablas de motores y fases bien ancladas. |
| `ALCANCE_Y_RETENCION.md` (L2247–2302) | medium | «análisis de diseño, no una medición» e «inferencia, no medición» reiterados; adjetivo «sólida» sin ancla en L2255. |
| `AUTOMATIZACION.md` (L2307–2410) | medium | Don't 2 en L2282 y L2410; «Regla de oro»; encabezado §6 duplicado (L2377/L2379). |
| `ESTRUCTURA_ESPACIO.md` + `mapas/README.md` (L2415–2517) | low | Lenguaje llano y cifras; un «quizá» en L2453 y una cola larga en L2517. |
| `Data/referencias.md` (L2522–2612) | low | Lista bibliográfica con marcadores `metadata incomplete`; sin prosa narrativa. |

**Hook para V9 (cross-reference):** el storytelling (L1789–1981) es el único bloque con `ai-pattern-density: high`. §69 declara IA en redacción, con herramientas, fases y protocolo de verificación, y esa declaración se hace visible dentro del propio storytelling (L1869) y de cada anexo. El cruce descriptivo queda reducido a dos observaciones: la densidad alta convive con una declaración suficiente para licenciatura, y el aviso local es una frase repetida diez veces y no una atribución por sección.


## §8 — v8-bibliography


# V8 — Integridad bibliográfica (pasada 2)

## Resumen

- Las 41 entradas son reales, atribuibles y están bien formateadas: 33 DOI, 4 identificadores arXiv (dos con DOI adicional) y 6 URL institucionales/repositorio; 0 papers fantasma, 0 duplicados, 0 entradas sin autores y 0 DOI malformados.
- Los 10 marcadores `(metadata incomplete)` están acotados al campo no confirmado y los 6 falsos negativos del flag `Citada` ([12], [19], [20], [23], [24], [25]) más los 5 flags perdidos en la copia del README ([4], [6], [31], [35], [37]) aparecen ya corregidos en los archivos vivos `Data/referencias.md` y `README.md`.
- El `.text.md` cacheado que se audita es una instantánea anterior a esas correcciones: conserva 9 marcadores `Citada: sí` y 5 marcas ausentes en el README; la corrección está en disco, no en el caché. Quedan tres residuales menores no bloqueantes ([18], [19], [41]).

## Alcance y método

Se audita el corpus cacheado indicado, en español, nivel diploma. La bibliografía canónica es el bloque `# ARCHIVO: Data/referencias.md` (líneas 2522–2612 del caché), con la copia resumida de `README.md` (líneas 1729–1765) y el catálogo §71.7 (líneas 1570–1614). Para comprobar las correcciones «en disco» se cotejaron además los archivos vivos `Data/referencias.md` (líneas 10–89) y `README.md` (líneas 97–137), ambos con fecha de modificación 28/11/2026 15:02, posteriores a la generación del caché.

Verificación externa ejecutada el 28/11/2026: Crossref REST (`api.crossref.org/works/<DOI>`), OpenAlex (`api.openalex.org/works/https://doi.org/<DOI>`, búsqueda por título y ficha por ID), API de arXiv (`export.arxiv.org/api/query?id_list=<id>`) y fetch directo de las seis URL. Para cada entrada se cotejaron título, autores, año/venue e identificador. El spot-check de contexto se limitó a la afirmación load-bearing con evidencia externa (C002) y a las menciones nominales de §71.6.

## Hallazgos

### F-V8-001 — Las 41 entradas verifican identidad, autores, año/venue e identificador

El bloque canónico declara, por ejemplo, `[9] Du, Z.; Yang, Z.; Zhang, Y.; Li, S.; Liu, Y.. *Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices: An Interpretable Hedonic Regression and Out-of-Sample Evaluation*. Advances in Economics, Management and Political Sciences (2026). https://doi.org/10.54254/2754-1169/2026.38524.` La consulta a `api.crossref.org/works/10.54254%2F2754-1169%2F2026.38524` devuelve ese título, el autor Du, el año 2026 y la misma revista. La verificación cubre los 33 DOI: los recientes `[10] … 10.1016/j.cie.2026.111964` (Kang/Fu, 2026, *Computers & Industrial Engineering*), `[11] … 10.63544/jbii.v5i6.110` (2026, *Journal of Business Insight and Innovation*) y `[26] … 10.14569/ijacsa.2026.0170845` (2026, IJACSA) resolvieron en Crossref o, en su defecto, en OpenAlex; `[27] … 10.54660/.jfmr.2023.4.1.529-538` es un DOI real con el punto inhabitual tras la barra, confirmado en OpenAlex (el subtítulo adicional que indexa OpenAlex es una diferencia de granularidad, no de atribución).

Los cuatro arXiv resolvieron con fechas coherentes con el documento (27/11/2026): `[18] arXiv:2403.03812` (06/03/2024, con DOI 10.1109/bigdata62323.2024.10825740 en IEEE BigData 2024), `[19] arXiv:1711.06970` (19/11/2017, con DOI 10.1007/978-3-030-03402-3_28), `[20] arXiv:2101.03788` (11/01/2021) y `[24] arXiv:2601.14311` (19/01/2026). Las seis URL son institucionales o de repositorio: `[12]`, `[39]`, `[40]` y `[41]` devuelven HTTP 200; `[6]` (`aisel.aisnet.org/…/icis2005`) devuelve 403 y `[31]` (`ir.library.carleton.ca/pub/15983`) no completa el fetch desde este entorno, pero ambos están confirmados en OpenAlex (W2166780536, Wolf/Muhanna 2005, *ICIS 2005 Proceedings*; W2188956700, Ritter 2004, RePEc). No hay duplicados de una misma obra con identificadores distintos, ni entradas sin autores, ni DOI con sintaxis malformada; el patrón `10\.\d{4,9}/.*` se cumple en los 33 casos.

— polarity: positive · confidence: high · related: [[#F-V8-002]]

### F-V8-002 — Los diez marcadores por campo son correctos y están circunscritos al campo deficiente

En los archivos vivos hay exactamente diez entradas con `(metadata incomplete)`, con paridad entre `Data/referencias.md` y `README.md`. Cotejo campo por campo: `[1]` «resumen indexado no sustantivo» — el `abstract_inverted_index` de OpenAlex contiene solo el índice de secciones; `[4]` «discrepancia de año entre fuentes» — Crossref da `published-print` 2018-06 y OpenAlex 2017; `[6]` «URL devuelve 403; identidad confirmada en OpenAlex» — 403 reproducible y ficha W2166780536; `[7]` «discrepancia de año entre fuentes» — Crossref da 2010-11 y OpenAlex 2009 (marca nueva, ausente en el caché); `[10]` «resumen no indexado» — `abstract_inverted_index` vacío; `[12]` «PDF no extraido» — el fetch redirige con 200 a `newyorkfed.org/medialibrary/media/research/epr/03v09n3/0309hult.pdf` y devuelve un PDF, pero el texto no se extrajo, así que la marca sigue siendo conservadora y defendible; `[31]` «URL devuelve 403» — el código exacto no es reproducible hoy (timeout/ECONNRESET), pero la identidad RePEc 2004 sí se confirma en OpenAlex, por lo que el sustantivo de la marca se sostiene; `[35]` «discrepancia de año» — Crossref da 2027-01, OpenAlex 2026; `[37]` «discrepancia de año» — Crossref da 2021-05-14, OpenAlex 2020; `[39]` «URL profunda no confirmada» — `gov.uk/…/department-for-transport` responde 200 y muestra el organismo, sin enlazar una serie estadística concreta.

Tres entradas declaran la misma circunstancia en prosa en lugar de con el marcador, y lo hacen con exactitud: `[2]` explica la versión SSRN 2010 frente a la publicación AER 2011 (Crossref confirma 2011-06-01), `[19]` declara «preprint 2017, publicación 2018» (OpenAlex 2018, Crossref `published` 2018-12-06) y `[38]` consigna «2015 en OpenAlex, 2016 en Crossref (published-print)» (Crossref confirma 2016-01). La disciplina de marcado cumple el umbral diploma: lo no confirmado se declara y no se rellena con metadatos inventados.

— polarity: positive · confidence: high · related: [[#F-V8-003]], [[#F-V8-004]]

### F-V8-003 — Los seis falsos negativos del flag `Citada` están corregidos en disco

La E2 de pasada 2 identificó seis falsos negativos: `[12]`, `[19]`, `[20]`, `[23]`, `[24]` y `[25]` figuraban como «Citada en el informe: no» pese a que §71.6 (línea 1566) los nombra: «Priestley [23], Hohensinner [24] y Wenger [25] son los antecedentes directos del diferenciador de procedencia y calidad, citados aquí como marco sin discusión de resultados; Hulten [12] y Akerlof [1] permanecen en el mapa sin entrar en este contraste», y más adelante «Madhusudhanan [18], Pal [19] y Arefin [20] aportan predictivas sobre precios de autos, citadas en el mapa sin discusión de resultados». En el caché auditado, las líneas 2555, 2569, 2571, 2577, 2579 y 2581 conservan el «no» y el bloque canónico solo registra 9 marcadores `sí`.

En los archivos vivos, las seis entradas dicen ahora `Citada en el informe: sí (§71.6/§71.7)` — `Data/referencias.md` líneas 32, 46, 48, 54, 56 y 58; `README.md` líneas 108, 115, 116, 119, 120 y 121 — y el total de marcadores `sí` sube de 9 a 15 en ambos archivos. La corrección respeta la convención declarada en la cabecera de `Data/referencias.md` («`Citada: sí/no` indica mención nominal en el informe»): las seis obras se nombran, aunque el propio §71.6 aclare que unas no entran en el contraste y otras se citan sin discusión de resultados. Corrección confirmada.

— polarity: positive · confidence: high · related: [[#F-V8-006]], [[#C046]]

### F-V8-004 — Los cinco flags perdidos en la copia del README están restablecidos

La E2 documentó que cinco marcas presentes en el bloque canónico faltaban en la copia resumida del README (E2-04). En el caché así consta: `[4]` (línea 1732), `[6]` (1734), `[31]` (1759), `[35]` (1763) y `[37]` (1765) terminan en «Citada en el informe: no.» sin la marca `(metadata incomplete)`. En el `README.md` vivo, esas mismas cinco entradas —líneas 100, 102, 127, 131 y 133— llevan ahora `**(metadata incomplete: discrepancia de año entre fuentes)**` en [4], `**(metadata incomplete: URL devuelve 403; identidad confirmada en OpenAlex)**` en [6] y [31], y `**(metadata incomplete: discrepancia de año entre fuentes)**` en [35] y [37], igual que en `Data/referencias.md` líneas 16, 20, 70, 78 y 82. La copia y el original tienen hoy las mismas diez marcas. Además, el flag de `[7]` señalado por E2-07 aparece ahora en ambos archivos (líneas 22 y 103), con lo que no queda ninguna marca canónica ausente en el README.

— polarity: positive · confidence: high · related: [[#F-V8-002]]

### F-V8-005 — El contexto de las citas load-bearing no presenta desajuste

El inventario E1 registra doce afirmaciones load-bearing; once se apoyan en evidencia interna del proyecto y solo C002 depende de literatura externa. El texto de §71.6 (línea 1566) dice: «Gegić y otros [14] predicen precios con aprendizaje automático sobre catálogos estructurados; aquí las variables se extraen de anuncios en lenguaje libre, así que el aporte es de procedencia y normalización, no de algoritmo. Muça, Bani y Alla [26] integran datos públicos albaneses por scraping; en este trabajo el énfasis está en la conversión con TRMI fechada y en auditar la procedencia. Du y otros [9] modelan depreciación no lineal y heterogeneidad de marca con evaluación fuera de muestra; este informe no estima una tasa anual y reporta la pérdida de muestra como hallazgo. Vidal Alejandro y otros [29] estudian el mercado informal de divisas en Cuba; aquí esa tasa es una convención de conversión fechada, no el objeto de estudio.»

Los títulos y fichas verificadas respaldan los cuatro usos: `[14]` Gegić et al. 2019, *Car Price Prediction using Machine Learning Techniques* (TEM Journal); `[26]` Muça et al. 2026, *A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning* (IJACSA); `[9]` Du et al. 2026, *Nonlinear Depreciation and Brand Heterogeneity…*; `[29]` Vidal Alejandro et al., *Using AI in the informal currency market: evidence from Cuba* (OpenAlex 2024, Crossref 2025). La mención de `[1]` como «asimetría de información (Akerlof [1])» en la línea 870 también es coherente con la obra de 1970. `[39]`, `[40]` y `[41]` comparecen solo como fuentes institucionales en §70 y no se les atribuye cifra cuantitativa, de modo que no hay mismatch de contexto.

— polarity: positive · confidence: high · related: [[#C002]]

### F-V8-006 — El caché auditado es una instantánea previa a las correcciones

El documento entregado para esta revisión (`corpus-diploma-2026-11-28-v2.text.md`) fue generado antes de que se aplicaran las correcciones verificadas en F-V8-003 y F-V8-004: su bloque canónico mantiene nueve marcadores `Citada: sí` frente a los quince de `Data/referencias.md`, y su copia del README carece de cinco marcas que hoy sí están presentes. No hay contradicción en los archivos vivos —ambos concuerdan línea por línea en los quince `sí` y las diez marcas—, pero un consumidor que lea solo el caché obtendrá el estado antiguo. Se registra la distinción para que el ensamblador atribuya las correcciones a los archivos vivos y no al `.text.md` cacheado.

— polarity: neutral · confidence: high · related: [[#F-V8-003]], [[#F-V8-004]]

### F-V8-007 — Tres residuales menores sin efecto sobre la integridad de las 41 entradas

`[18]` figura en disco como «Citada en el informe: sí (§71.7)», pero la mención sustantiva está en §71.6 («Madhusudhanan [18], Pal [19] y Arefin [20] aportan predictivas…»), área ya señalada por E2-06 y no corregida; el fondo del flag es correcto, solo el puntero de sección es impreciso. `[41] AEADE. Estadísticas de matriculaciones. https://www.aeade.net/.` responde 200, pero el sitio corresponde a Ecuador y §71.7 (línea 1612) no declara el país, a diferencia de `[40] ANFAC … español` (línea 1611); la entrada no se usa para ninguna cifra, así que no hay atribución cuantitativa en juego. En `[19]`, la nota del documento («preprint 2017, publicación 2018») coincide con OpenAlex (2018) y con `published` de Crossref (2018-12-06), aunque `published-print` de Crossref diga 2019: la discrepancia está declarada en sustancia, pero no ese último año impreso. Ninguno de los tres casos afecta a la existencia, atribución o formato de las entradas.

— polarity: neutral · confidence: medium · related: [[#F-V8-001]]

## Anexo A — Verificación de las 41 entradas

Estado `OK` = identidad, autores, año/venue e identificador confirmados en la fuente indicada el 28/11/2026. Las notas remiten a los hallazgos; `Citada` y los marcadores se leen de los archivos vivos.

| Ref. | Identificador | Fuente de verificación | Estado / nota |
|---|---|---|---|
| [1] | DOI 10.2307/1879431 | Crossref + OpenAlex | OK; flag de resumen correcto (F-V8-002) |
| [2] | DOI 10.1257/aer.101.4.1535 | OpenAlex + Crossref | OK; 2010 SSRN / 2011 AER declarado |
| [3] | DOI 10.1111/1756-2171.12045 | OpenAlex | OK |
| [4] | DOI 10.1287/mnsc.2016.2714 | OpenAlex + Crossref | OK; año 2017/2018 marcado (F-V8-002, F-V8-004) |
| [5] | DOI 10.1111/joie.12213 | OpenAlex | OK |
| [6] | URL AISeL icis2005-1273 | OpenAlex W2166780536 | OK vía OpenAlex; URL 403 marcada (F-V8-004) |
| [7] | DOI 10.1080/00036840802314556 | OpenAlex + Crossref | OK; año 2009/2010 marcado en disco (F-V8-002) |
| [8] | DOI 10.1016/j.physa.2011.03.007 | Crossref | OK |
| [9] | DOI 10.54254/2754-1169/2026.38524 | Crossref | OK; contexto verificado (F-V8-005) |
| [10] | DOI 10.1016/j.cie.2026.111964 | Crossref | OK; flag de resumen correcto (F-V8-002) |
| [11] | DOI 10.63544/jbii.v5i6.110 | OpenAlex | OK |
| [12] | URL newyorkfed.org/…/0309hult.pdf | HTTP 200 + OpenAlex W2164155028 | OK; flag de PDF correcto; `Citada: sí` corregida (F-V8-003) |
| [13] | DOI 10.1111/1540-6229.12320 | Crossref | OK |
| [14] | DOI 10.18421/tem81-16 | Crossref | OK; contexto verificado (F-V8-005) |
| [15] | DOI 10.22399/ijcesen.1070505 | Crossref | OK |
| [16] | DOI 10.1109/icesit53460.2021.9696839 | Crossref | OK |
| [17] | DOI 10.1007/978-3-031-01942-5_17 | Crossref | OK |
| [18] | arXiv:2403.03812 · DOI 10.1109/bigdata62323.2024.10825740 | arXiv API + Crossref | OK; puntero de sección impreciso (F-V8-007) |
| [19] | arXiv:1711.06970 · DOI 10.1007/978-3-030-03402-3_28 | arXiv API + Crossref + OpenAlex | OK; `Citada: sí` corregida; año impreso 2019 (F-V8-003, F-V8-007) |
| [20] | arXiv:2101.03788 | arXiv API | OK; `Citada: sí` corregida (F-V8-003) |
| [21] | DOI 10.17705/1cais.04724 | Crossref | OK |
| [22] | DOI 10.1177/20539517251381686 | OpenAlex | OK |
| [23] | DOI 10.1145/3592616 | OpenAlex | OK; `Citada: sí` corregida (F-V8-003) |
| [24] | arXiv:2601.14311 | arXiv API | OK; fecha 19/01/2026 coherente; `Citada: sí` corregida (F-V8-003) |
| [25] | DOI 10.56553/popets-2024-0024 | OpenAlex | OK; `Citada: sí` corregida (F-V8-003) |
| [26] | DOI 10.14569/ijacsa.2026.0170845 | OpenAlex | OK; contexto verificado (F-V8-005) |
| [27] | DOI 10.54660/.jfmr.2023.4.1.529-538 | OpenAlex | OK; DOI real, subtítulo adicional en el agregador |
| [28] | DOI 10.1017/aap.2023.42 | OpenAlex | OK |
| [29] | DOI 10.1080/00036846.2024.2416091 | Crossref | OK; contexto verificado (F-V8-005) |
| [30] | DOI 10.3390/su16229688 | OpenAlex | OK |
| [31] | URL ir.library.carleton.ca/pub/15983 | OpenAlex W2188956700 | OK vía OpenAlex; URL no accesible, marcada (F-V8-004) |
| [32] | DOI 10.22518/jour.rfc/2023.6a02 | OpenAlex | OK |
| [33] | DOI 10.1016/j.jtrangeo.2015.01.014 | OpenAlex | OK |
| [34] | DOI 10.1177/0739456x231163755 | OpenAlex | OK |
| [35] | DOI 10.1016/j.tranpol.2026.104491 | Crossref | OK; año 2026/2027 marcado (F-V8-002, F-V8-004) |
| [36] | DOI 10.2139/ssrn.3583836 | OpenAlex | OK |
| [37] | DOI 10.1111/jems.12428 | Crossref | OK; año 2020/2021 marcado (F-V8-002, F-V8-004) |
| [38] | DOI 10.1016/j.ijpe.2015.02.006 | Crossref | OK; 2015/2016 declarado en la entrada |
| [39] | URL gov.uk/…/department-for-transport | HTTP 200 | OK; flag de URL profunda correcto (F-V8-002) |
| [40] | URL anfac.com | HTTP 200 | OK |
| [41] | URL aeade.net | HTTP 200 | OK; país no declarado en §71.7 (F-V8-007) |


## §9 — v9-ethics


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



## §10 — Observaciones transversales

Los 24 criterios `V*.diploma` invocados quedan cubiertos: V2 (6), V4 (2), V5 (4), V6 (6) y V9 (6). V1, V3, V7 y V8 son dimensiones universales o de verificación sin fila `diploma`, así que ningún criterio de licenciatura queda incumplido.

### (a) Desfase de datos vivos
- F-V3-003/F-V2-005: «28 observaciones» sin marcador frente a 30 en `modelo_muestra.csv`; la conclusión sobre el umbral de 30 filas depende del literal.
- F-V3-004: R² 0,274/0,101 literales frente al 0,3191 vigente.
- F-V3-010: 2.174 filas y 10.384/979 en AUTOMATIZACION y ARQUITECTURA frente a 2.191 y 10.419/1.014 vigentes.
- F-V5-003/F-V8-006: seis flags `Citada` y cinco marcas en la copia cacheada; corregidos en disco.
- F-V3-011: cobertura parcial de marcadores frente a la afirmación de «no editar cifras a mano».

### (b) Divergencias reales pendientes
- F-V3-001: las 30 «infravaloradas` son sobreprecios (`descuento_pct` negativo, `nsmallest`).
- F-V3-002: «ningún coeficiente significativo» frente al Intercepto p=0,000; vale para los siete regresores.
- F-V3-005: número fijo del premium frente al bootstrap, sin aclarar que son cantidades distintas.
- F-V3-009: 1.006 candidatas frente a n=1479 del contraste, sin explicar poblaciones distintas.
- F-V3-012/013: 137/131 gasolineras y 12 vs 11+21 estaciones; 233 archivos ONEI frente a 221 + 12 índices.
- F-V1-002/003: siete dimensiones del objetivo sin mapeo; `desconocido` incluido en la hipótesis de tres tiers; README con §71.15 y §71.7 mal atribuido; seis apoyos a `apendice.md` fuera del corpus.
- F-V2-003: la ablación cambia especificación y muestra, sin aislar el efecto de `hp`.
- F-V6-007/008/009/012/013: `.venv`, paquete de auditoría diferido, `marcas_cuba.md`, `.bak`, `revolico-aviso.py`, skills, semilla EN y timers fuera del checkout.
- F-V7-005: aviso de IA repetido diez veces y encabezado duplicado; reiteración formulaica.

### (c) Ya corregido tras la instantánea
Flags `Citada` y `(metadata incomplete)` sincronizados, conteos de citas verificados, declaración de IA visible, licencia uniforme y autoría corregida.


## Apéndice B — Claims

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


## Apéndice C — Literatura

# Literature Map — verificación externa de las 41 referencias (pasada 2)

## Alcance y método

Encargo de la pasada 2: verificar las **41 referencias** del corpus
`corpus-diploma-2026-11-28-v2.text.md` y sus dos clases de flags —
`(metadata incomplete: …)` y `Citada: sí/no` — y marcar explícitamente lo que
no es verificable. A diferencia de la pasada 1 (0 consultas, coherencia interna),
aquí se ejecutaron **93 solicitudes externas**: Crossref REST, OpenAlex, API de
arXiv y fetch de las URLs, con fecha de consulta 28/11/2026.

Convenciones:

- `P0NN` ≡ referencia `[N]` del documento; se conserva la numeración original.
- «Verificada» significa **identidad bibliográfica confirmada** (título,
  autores, año/venue e identificador), no que el uso que el informe hace de la
  obra sea correcto. Eso se evalúa aparte, en los hallazgos.
- `degraded: true`: las consultas fueron de **verificación**, no de descubrimiento
  bibliográfico. V4/V5 deben tratar este mapa como un inventario auditado de la
  bibliografía del documento, no como un estado del arte fresco.
- Las citas se dan con su fuente; Crossref y OpenAlex difieren sistemáticamente
  porque el documento adoptó el año de OpenAlex.

## Clusters

Los clústeres y etiquetas se toman del catálogo del informe (§71.7), no de una
reclasificación nueva.

### Cluster 1 — Asimetría de información y mercado de usados (P001–P008)

**Query** (verificación): `Crossref/OpenAlex por DOI de las entradas [1]–[8]`.

#### P001 — The Market for "Lemons": Quality Uncertainty and the Market Mechanism
- Akerlof, G. A. · 1970 · The Quarterly Journal of Economics · DOI 10.2307/1879431 · L1 · citada: sí `[1]`.
- Fuentes: Crossref y OpenAlex, 28/11/2026. Citas: 15.367 (Crossref) / 32.776 (OpenAlex).
- Verificación: identidad y DOI OK. El `abstract_inverted_index` de OpenAlex contiene solo el índice de secciones («I. Introduction, 488. — II. The model with automobiles…»), de modo que el flag `metadata incomplete: resumen indexado no sustantivo; identidad y DOI verificados en OpenAlex` es **correcto y ajustado**. Flag `Citada: sí` confirmado (§17, §19, §71.6).

#### P002 — Asymmetric Information, Adverse Selection and Online Disclosure: The Case of eBay Motors
- Lewis, G. M. · 2011 · American Economic Review · DOI 10.1257/aer.101.4.1535 · L1 · citada: no `[2]`.
- Fuentes: Crossref (2011) y OpenAlex (2010, versión SSRN indexada). Citas: 222 / 343.
- Verificación: identidad OK; la discrepancia 2010/2011 que el propio registro explica queda **confirmada**. Flag `Citada: no` confirmado (0 menciones fuera del catálogo).

#### P003 — Adverse selection in the used-car market
- Peterson, J. R.; Schneider, H. S. · 2014 · The RAND Journal of Economics · DOI 10.1111/1756-2171.12045 · L1 · citada: no `[3]`.
- Fuentes: Crossref y OpenAlex. Citas: 22 / 35. Identidad OK; flag `no` confirmado.

#### P004 — Price Discontinuities in an Online Market for Used Cars
- Englmaier, F.; Schmöller, A.; Stowasser, T. · 2017 · Management Science · DOI 10.1287/mnsc.2016.2714 · L1 · citada: no `[4]`.
- Fuentes: Crossref (2018) y OpenAlex (2017). Citas: 35 / 50.
- Verificación: identidad OK; la `metadata incomplete: discrepancia de año entre fuentes` está **justificada**. Flag `no` confirmado. Esa marca existe en `Data/referencias.md` pero **falta en la copia del README** (E2-04).

#### P005 — Warranty, Seller Reputation, and Buyer Experience: Evidence From EBAY Used Car Auctions
- Che, X.; Katayama, H.; Lee, P.; Shi, N. · 2019 · The Journal of Industrial Economics · DOI 10.1111/joie.12213 · L1 · citada: no `[5]`.
- Fuentes: Crossref y OpenAlex. Citas: 8 / 13. Identidad OK; flag `no` confirmado.

#### P006 — Adverse Selection and Reputation Systems in Online Auctions: Evidence from eBay Motors
- Wolf, J. R.; Muhanna, W. A. · 2005 · ICIS 2005 Proceedings (AISeL) · URL AISeL · L2 · citada: no `[6]`.
- Fuentes: OpenAlex W2166780536 (28 citas, acceso abierto) + fetch de la URL.
- Verificación: el fetch directo devuelve **HTTP 403** («Just a moment…»), pero OpenAlex confirma título, autores, año y sede; el flag `metadata incomplete: URL devuelve 403; identidad confirmada en OpenAlex` es **correcto**. OpenAlex indexa el título con la errata «fom eBay Motors», que la entrada del documento no copia. Flag `no` confirmado. La marca falta en el README (E2-04).

#### P007 — A model of the used car market with lemons and leasing
- Sultan, A. · 2009 · Applied Economics · DOI 10.1080/00036840802314556 · L1 · citada: no `[7]`.
- Fuentes: Crossref (2010) y OpenAlex (2009). Citas: 7 / 11.
- Verificación: identidad OK, pero hay una **discrepancia de año no señalizada**: el documento consigna 2009 sin `metadata incomplete`, mientras Crossref da 2010 (E2-07). Flag `no` confirmado.

#### P008 — A Markovian model market—Akerlof's lemons and the asymmetry of information
- Tilles, P. F. C.; Ferreira, F. F.; Francisco, G.; Pereira, C. de B.; Sarti, F. M. · 2011 · Physica A · DOI 10.1016/j.physa.2011.03.007 · L1 · citada: no `[8]`.
- Fuentes: OpenAlex (Crossref devolvió 429 por límite de tasa). Citas: 9. Identidad OK; flag `no` confirmado.

### Cluster 2 — Modelos de precio, regresión y aprendizaje automático (P009–P020)

**Query** (verificación): `Crossref/OpenAlex/arXiv por DOI e identificadores de las entradas [9]–[20]`.

#### P009 — Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices
- Du, Z.; Yang, Z.; Zhang, Y.; Li, S.; Liu, Y. · 2026 · Advances in Economics, Management and Political Sciences · DOI 10.54254/2754-1169/2026.38524 · L1 · citada: sí `[9]`.
- Fuentes: Crossref y OpenAlex (resumen indexado). Citas: 0/0.
- Verificación: identidad OK; flag `sí` confirmado por §71.6. Contraste útil: el abstract de la obra acota sus resultados a una muestra de 1.000 anuncios chinos y declara que no establece efectos causales, coherente con que el informe la use como contraste de alcance y no como benchmark operativo.

#### P010 — The pricing of used electric vehicles via machine learning and hedonic price model
- Kang, W.; Fu, X. · 2026 · Computers & Industrial Engineering · DOI 10.1016/j.cie.2026.111964 · L1 · citada: no `[10]`.
- Fuentes: Crossref y OpenAlex (`abstract_inverted_index` vacío). Citas: 1 / 3.
- Verificación: identidad OK; el flag `metadata incomplete: resumen no indexado; campos bibliográficos verificados` es **correcto**. Flag `no` confirmado.

#### P011 — Depreciation Patterns in the UAE Used Car Market
- Miranda, A. M.; Alavi, A. B.; Gella, M. A. · 2026 · Journal of Business Insight and Innovation · DOI 10.63544/jbii.v5i6.110 · L1 · citada: no `[11]`.
- Fuentes: Crossref y OpenAlex. Citas: 0/0. Identidad OK; flag `no` confirmado.

#### P012 — Price Hedonics: A Critical Review
- Hulten, C. R. · 2003 · Federal Reserve Bank of New York Economic Policy Review · URL PDF · L2 · citada: **no (flag incorrecto)** `[12]`.
- Fuentes: fetch del PDF (HTTP 200, redirección a `newyorkfed.org/medialibrary/media/research/epr/03v09n3/0309hult.pdf`, 139.766 B) y OpenAlex W2164155028 (82 citas).
- Verificación: identidad OK; el flag `metadata incomplete: PDF no extraido` es conservador y sigue siendo defendible porque en esta pasada no se extrajo el texto. El flag `Citada: no` es **falso**: §71.6 nombra explícitamente «Hulten [12]» (E2-05).

#### P013 — Modeling unobserved heterogeneity in hedonic price models
- Francke, M.; Van de Minne, A. · 2020 · Real Estate Economics · DOI 10.1111/1540-6229.12320 · L1 · citada: no `[13]`.
- Fuentes: Crossref y OpenAlex. Citas: 31 / 43. Identidad OK; flag `no` confirmado.

#### P014 — Car Price Prediction using Machine Learning Techniques
- Gegić, E.; Isaković, B.; Keco, D.; Mašetić, Z.; Kevrić, J. · 2019 · TEM Journal · DOI 10.18421/tem81-16 · L1 · citada: sí `[14]`.
- Fuentes: Crossref y OpenAlex. Citas: 88 / 190. Identidad OK; flag `sí` confirmado por §71.6, donde se usa para distinguir procedencia/normalización de algoritmo.

#### P015 — Using Linear Regression For Used Car Price Prediction
- Mutİ, S.; Yıldız, K. · 2023 · International Journal of Computational and Experimental Science and Engineering · DOI 10.22399/ijcesen.1070505 · L1 · citada: no `[15]`.
- Fuentes: Crossref y OpenAlex. Citas: 25 / 41. Identidad OK; flag `no` confirmado.

#### P016 — Price Prediction of Used Cars Using Machine Learning
- Jin, C. · 2021 · IEEE ICESIT · DOI 10.1109/icesit53460.2021.9696839 · L1 · citada: no `[16]`.
- Fuentes: OpenAlex (Crossref 429). Citas: 42. Identidad OK; flag `no` confirmado.

#### P017 — Used Car Price Prediction with Pyspark
- Ahtesham, M.; Zulfiqar, J. · 2022 · Lecture Notes in Networks and Systems (Springer) · DOI 10.1007/978-3-031-01942-5_17 · L1 · citada: no `[17]`.
- Fuentes: Crossref y OpenAlex. Citas: 12 / 15. Identidad OK; flag `no` confirmado.

#### P018 — ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing
- Madhusudhanan, K.; Behrens, G.; Stubbemann, M.; Schmidt-Thieme, L. · 2024 · arXiv:2403.03812 / IEEE BigData 2024 · DOI 10.1109/bigdata62323.2024.10825740 · L2 · citada: sí `[18]`.
- Fuentes: API arXiv (publicado 06/03/2024) + Crossref (actas IEEE BigData 2024) + OpenAlex. **Citas: 13, coincidentes con las 13 declaradas en el documento.**
- Verificación: identidad OK en las dos versiones. El flag `sí` ya **no es circular**: §71.6 nombra a Madhusudhanan [18]; solo está mal la referencia de sección («§71.7»), porque la mención sustantiva es §71.6 (E2-06). La pasada 1 había marcado el conteo como no verificable; queda resuelto (E2-02).

#### P019 — How much is my car worth? A methodology for predicting used cars prices using Random Forest
- Pal, N.; Arora, P.; Sundararaman, D.; Kohli, P.; Palakurthy, S. S. · 2017 (preprint) / 2018 (publicación) · arXiv:1711.06970 / FICC · DOI 10.1007/978-3-030-03402-3_28 · L2 · citada: **no (flag incorrecto)** `[19]`.
- Fuentes: API arXiv (19/11/2017) + Crossref (2018, *Advances in Intelligent Systems and Computing*) + OpenAlex. **Citas: 96, coincidentes con las declaradas.**
- Verificación: identidad OK y discrepancia de año documentada confirmada. El flag `Citada: no` es **falso**: §71.6 nombra a «Pal [19]» (E2-05).

#### P020 — Second Hand Price Prediction for Tesla Vehicles
- Arefin, S. E. · 2021 · arXiv:2101.03788 · L2 · citada: **no (flag incorrecto)** `[20]`.
- Fuentes: API arXiv (11/01/2021) + OpenAlex (DOI arXiv 10.48550/arxiv.2101.03788). **Citas: 9, coincidentes con las declaradas.**
- Verificación: identidad OK; flag `Citada: no` **falso**: §71.6 nombra a «Arefin [20]» (E2-05).

### Cluster 3 — Ética, legalidad, procedencia y calidad de datos (P021–P028)

**Query** (verificación): `Crossref/OpenAlex por DOI de las entradas [21]–[28]`.

#### P021 — Legality and Ethics of Web Scraping
- Krotov, V.; Johnson, L.; Silva, L. · 2020 · Communications of the AIS · DOI 10.17705/1cais.04724 · L1 · citada: no `[21]`.
- Fuentes: Crossref y OpenAlex. Citas: 72 / 225. Identidad OK; flag `no` confirmado.

#### P022 — Web scraping for research: Legal, ethical, institutional, and scientific considerations
- Brown, M. A.; Gruen, A.; Maldoff, G.; Messing, S.; Sanderson, Z.; Zimmer, M. T. · 2025 · Big Data & Society · DOI 10.1177/20539517251381686 · L1 · citada: no `[22]`.
- Fuentes: Crossref y OpenAlex. Citas: 48 / 119. Identidad OK; flag `no` confirmado.

#### P023 — A Survey of Data Quality Requirements That Matter in ML Development Pipelines
- Priestley, M.; O'Donnell, F.; Simperl, E. P. B. · 2023 · Journal of Data and Information Quality · DOI 10.1145/3592616 · L1 · citada: **no (flag incorrecto)** `[23]`.
- Fuentes: Crossref y OpenAlex. Citas: 88 / 154.
- Verificación: identidad OK; flag `no` **falso**: §71.6 dice «Priestley [23] … son los antecedentes directos del diferenciador de procedencia y calidad» (E2-05).

#### P024 — Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs
- Hohensinner, R.; Mutlu, B.; Mendoza Estrada, I. G.; Vukovic, M.; Kopeinik, S.; Kern, R. · 2026 · arXiv:2601.14311 · L2 · citada: **no (flag incorrecto)** `[24]`.
- Fuentes: API arXiv (19/01/2026; comentario: «Manuscript submitted to ACM Computing Surveys (CSUR) on the 12th of December 2025»).
- Verificación: identidad OK; la condición de «manuscrito enviado», no verificable en la pasada 1, queda **confirmada** por el comentario de arXiv (E2-08). Flag `Citada: no` **falso**: §71.6 nombra a Hohensinner [24] (E2-05).

#### P025 — Data Isotopes for Data Provenance in DNNs
- Wenger, E.; Li, X.; Zhao, B. Y.; Shmatikov, V. · 2024 · Proceedings on Privacy Enhancing Technologies · DOI 10.56553/popets-2024-0024 · L1 · citada: **no (flag incorrecto)** `[25]`.
- Fuentes: OpenAlex (Crossref 429). Citas: 24.
- Verificación: identidad OK; flag `no` **falso**: §71.6 nombra a Wenger [25] (E2-05).

#### P026 — A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning
- Muça, M.; Bani, K.; Alla, A. · 2026 · International Journal of Advanced Computer Science and Applications · DOI 10.14569/ijacsa.2026.0170845 · L1 · citada: sí `[26]`.
- Fuentes: Crossref y OpenAlex. Citas: 0/0. Identidad OK; flag `sí` confirmado por §71.6.

#### P027 — The Ethics of Web Scraping In Research: A Review
- Essien, I. A.; Adebayo, A. O.; Afuwape, A. A.; Eboseremen, B. O.; Oladega, F.; Soneye, O. M. · 2023 · Journal of Frontiers in Multidisciplinary Research · DOI 10.54660/.jfmr.2023.4.1.529-538 · L1 · citada: no `[27]`.
- Fuentes: Crossref y OpenAlex. Citas: 5 / 23.
- Verificación: identidad OK; el DOI real (punto tras la barra incluido) queda confirmado. OpenAlex registra un subtítulo adicional («: Investigating the Boundaries…») ausente en la entrada del documento; observación de granularidad, no error de atribución. Flag `no` confirmado.

#### P028 — The Legality and Ethics of Web Scraping in Archaeology
- Paige, J. · 2024 · Advances in Archaeological Practice · DOI 10.1017/aap.2023.42 · L1 · citada: no `[28]`.
- Fuentes: Crossref y OpenAlex. Citas: 3 / 8. Identidad OK; flag `no` confirmado.

### Cluster 4 — Cuba: divisas informales, contexto y fuentes institucionales (P029–P035, P039–P041)

**Query** (verificación): `Crossref/OpenAlex por DOI de [29]–[35] y fetch/búsqueda de [39]–[41]`.

Nota: el catálogo asigna P039–P041 a este cluster aunque son fuentes británica, española y ecuatoriana; la etiqueta es del documento (E2-09).

#### P029 — Using AI in the informal currency market: evidence from Cuba
- Vidal Alejandro, P.; Muñiz-Cuza, C. E.; Calas Torres, A. · 2024 · Applied Economics · DOI 10.1080/00036846.2024.2416091 · L1 · citada: sí `[29]`.
- Fuentes: Crossref y OpenAlex. Citas: 1/1. Identidad OK; flag `sí` confirmado por §71.6.

#### P030 — Electromobility and Energy Transition in Cuba
- Castro Fernández, M.; Vilaragut Llanes, M.; Hernández, J. C. · 2024 · Sustainability · DOI 10.3390/su16229688 · L1 · citada: no `[30]`.
- Fuentes: Crossref y OpenAlex. Citas: 2 / 4. Identidad OK; flag `no` confirmado.

#### P031 — Cuba's Underground Economy
- Ritter, A. R. M. · 2004 · RePEc (Carleton Economic Papers) · URL ir.library.carleton.ca/pub/15983 · L2 · citada: no `[31]`.
- Fuentes: OpenAlex W2188956700 (20 citas) + fetch de la URL.
- Verificación: el fetch desde este entorno falla por error de transporte/ECONNRESET y en la pasada 1 por 403; OpenAlex confirma título, autor, año y sede RePEc. El flag `metadata incomplete: URL devuelve 403; identidad confirmada en OpenAlex` es correcto **en lo sustantivo**, aunque el código de error exacto no es reproducible hoy. Flag `no` confirmado. La marca falta en el README (E2-04).

#### P032 — Currency exchange in post-ordenamiento Cuba
- Ávila Castellanos, D. D. · 2024 · Revista Foro Cubano · DOI 10.22518/jour.rfc/2023.6a02 · L1 · citada: no `[32]`.
- Fuentes: Crossref y OpenAlex. Citas: 1 / 2. Identidad OK; flag `no` confirmado.

#### P033 — The geography of car ownership in Mexico City
- Guerra, E. · 2015 · Journal of Transport Geography · DOI 10.1016/j.jtrangeo.2015.01.014 · L1 · citada: no `[33]`.
- Fuentes: Crossref y OpenAlex. Citas: 73 / 113. Identidad OK; flag `no` confirmado.

#### P034 — Transitions into and out of Car Ownership among Low-Income Households in the United States
- Klein, N. J.; Basu, R.; Smart, M. J. · 2023 · Journal of Planning Education and Research · DOI 10.1177/0739456x231163755 · L1 · citada: no `[34]`.
- Fuentes: Crossref y OpenAlex. Citas: 13 / 27. Identidad OK; flag `no` confirmado.

#### P035 — Auto insurance affordability and the gap in car ownership
- Srisan, T.; Ong, P. M.; Bills, T. S. · 2026 · Transport Policy · DOI 10.1016/j.tranpol.2026.104491 · L1 · citada: no `[35]`.
- Fuentes: Crossref (enero 2027) y OpenAlex (2026). Citas: 0/0.
- Verificación: identidad OK; `metadata incomplete: discrepancia de año entre fuentes` **justificada**. Flag `no` confirmado. La marca falta en el README (E2-04).

#### P039 — Vehicle statistics (GOV.UK)
- Department for Transport / DVLA · s. f. · GOV.UK · L2 · citada: sí `[39]`.
- Fuentes: fetch de `gov.uk/government/organisations/department-for-transport` (HTTP 200, título «Department for Transport - GOV.UK»).
- Verificación: el organismo existe; el flag `metadata incomplete: URL profunda no confirmada` es **correcto** porque no se enlaza ninguna serie estadística concreta. Flag `sí` confirmado (§70 y §71.7). Contenido estadístico atribuido: **no verificable desde la entrada**.

#### P040 — Informes del sector automotriz español
- ANFAC · s. f. · anfac.com · L2 · citada: sí `[40]`.
- Fuentes: fetch de `anfac.com/` (HTTP 200; Asociación Española de Fabricantes de Automóviles y Camiones; portal con «Notas de matriculación», «Informe Anual» y cifras de 2025).
- Verificación: organismo y tipo de documentación confirmados; no se enlaza informe concreto, así que **no es verificable qué cifra se atribuye**. Flag `sí` confirmado (§70).

#### P041 — Estadísticas de matriculaciones
- AEADE · s. f. · aeade.net · L2 · citada: sí `[41]`.
- Fuentes: fetch de `aeade.net/` (HTTP 200; «AEADE - Asociación de Empresas Automotrices del Ecuador»).
- Verificación: el sitio existe, pero corresponde a **Ecuador**, no a España; el informe no declara el país, aunque la entrada inmediatamente anterior ([40] ANFAC) sí se rotula «español». No se enlaza serie concreta: **contenido no verificable**. Flag `sí` confirmado (§70).

### Cluster 5 — Señales de precio en marketplaces (P036–P038)

**Query** (verificación): `Crossref/OpenAlex por DOI de las entradas [36]–[38]`.

#### P036 — Reducing Interference Bias in Online Marketplace Pricing Experiments
- Holtz, D.; Lobel, R.; Liskovich, I.; Aral, S. · 2020 · SSRN Electronic Journal · DOI 10.2139/ssrn.3583836 · L1 · citada: no `[36]`.
- Fuentes: Crossref y OpenAlex (sin resumen). Citas: 9 / 59. Identidad OK; flag `no` confirmado.

#### P037 — Product Selection in Online Marketplaces
- Etro, F. · 2020 · Journal of Economics & Management Strategy · DOI 10.1111/jems.12428 · L1 · citada: no `[37]`.
- Fuentes: Crossref (mayo 2021) y OpenAlex (2020). Citas: 40 / 106.
- Verificación: identidad OK; `metadata incomplete: discrepancia de año entre fuentes` **justificada**. Flag `no` confirmado. La marca falta en el README (E2-04).

#### P038 — Market prices of remanufactured, used and new items: Evidence from eBay
- Quariguasi Frota Neto, J.; Bloemhof-Ruwaard, J. M.; Corbett, C. J. · 2015 (OpenAlex) / 2016 (Crossref) · International Journal of Production Economics · DOI 10.1016/j.ijpe.2015.02.006 · L2 · citada: no `[38]`.
- Fuentes: Crossref y OpenAlex (`abstract_inverted_index` vacío). Citas: 107 / 136.
- Verificación: identidad OK; la nota del documento («Resumen no indexado en OpenAlex; discrepancia de año … 2015 en OpenAlex, 2016 en Crossref (published-print)») es **exacta**. Flag `no` confirmado.

## Recency distribution

Las dos columnas coinciden porque el mapa se construye sobre la bibliografía del documento; las consultas externas solo la verificaron.

| Year | In map | In document bibliography |
|---|---:|---:|
| 2026 | 6 | 6 |
| 2025 | 1 | 1 |
| 2024 | 6 | 6 |
| 2023 | 4 | 4 |
| 2022 | 1 | 1 |
| ≤2021 | 23 | 23 |

Nota: en `≤2021` se contabilizan las tres entradas sin fecha ([39]–[41]) y [38], con año discrepante documentado (2015/2016).

## Venue distribution

Recuento excluyente por tipo de sede; [18] y [19] tienen preprint arXiv y publicación con DOI, y se cuentan en el grupo DOI.

| Venue / tipo | Count in map |
|---|---:|
| Revistas y actas académicas con DOI | 33 |
| arXiv sin otra sede ([20], [24]) | 2 |
| Actas sin DOI estructurado ([6]) | 1 |
| PDF institucional ([12]) | 1 |
| Working paper / repositorio ([31]) | 1 |
| Sitios institucionales sin documento concreto ([39]–[41]) | 3 |

## Verificación de las 41 referencias y sus flags

Leyenda: **OK** = identidad verificada en la fuente indicada; **OK\*** = identidad verificada por vía alternativa porque la URL falla; **no verif.** = el campo afirmado no puede confirmarse con la entrada.

| Ref | Identidad | Flag `metadata incomplete` | Flag `Citada` | Copia README | Estado global |
|---|---|---|---|---|---|
| [1] | OK Crossref+OpenAlex | OK (resumen = índice de secciones) | OK (sí, §17/§19/§71.6) | con flag | verificada |
| [2] | OK Crossref+OpenAlex | — (discrepancia 2010/2011 declarada en el texto) | OK (no) | sin flag | verificada |
| [3] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [4] | OK Crossref+OpenAlex | OK (2017/2018) | OK (no) | **sin flag** | verificada; deriva E2-04 |
| [5] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [6] | OK\* OpenAlex W2166780536 | OK (403 reproducible) | OK (no) | **sin flag** | verificada; deriva E2-04 |
| [7] | OK Crossref+OpenAlex | **ausente** (2009/2010) | OK (no) | sin flag | verificada; flag faltante E2-07 |
| [8] | OK OpenAlex | — | OK (no) | sin flag | verificada |
| [9] | OK Crossref+OpenAlex | — | OK (sí, §71.6) | sin flag | verificada |
| [10] | OK Crossref+OpenAlex | OK (resumen vacío) | OK (no) | con flag | verificada |
| [11] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [12] | OK fetch+OpenAlex | OK (PDF 200, texto no extraído) | **falso** (§71.6 nombra Hulten) | con flag | identificada; flag `Citada` incorrecto |
| [13] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [14] | OK Crossref+OpenAlex | — | OK (sí, §71.6) | sin flag | verificada |
| [15] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [16] | OK OpenAlex | — | OK (no) | sin flag | verificada |
| [17] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [18] | OK arXiv+Crossref+OpenAlex | — (13 citas confirmadas) | OK en el fondo (sí, §71.6; cita §71.7 mal puesta) | sin flag | verificada |
| [19] | OK arXiv+Crossref+OpenAlex | — (96 citas confirmadas; 2017/2018 declarado) | **falso** (§71.6 nombra Pal) | sin flag | identificada; flag `Citada` incorrecto |
| [20] | OK arXiv+OpenAlex | — (9 citas confirmadas) | **falso** (§71.6 nombra Arefin) | sin flag | identificada; flag `Citada` incorrecto |
| [21] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [22] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [23] | OK Crossref+OpenAlex | — | **falso** (§71.6 nombra Priestley) | sin flag | identificada; flag `Citada` incorrecto |
| [24] | OK arXiv (comentario CSUR confirmado) | — | **falso** (§71.6 nombra Hohensinner) | sin flag | identificada; flag `Citada` incorrecto |
| [25] | OK OpenAlex | — | **falso** (§71.6 nombra Wenger) | sin flag | identificada; flag `Citada` incorrecto |
| [26] | OK Crossref+OpenAlex | — | OK (sí, §71.6) | sin flag | verificada |
| [27] | OK Crossref+OpenAlex | — (subtítulo adicional en OpenAlex) | OK (no) | sin flag | verificada |
| [28] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [29] | OK Crossref+OpenAlex | — | OK (sí, §71.6) | sin flag | verificada |
| [30] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [31] | OK\* OpenAlex W2188956700 | OK (URL inaccesible desde este entorno) | OK (no) | **sin flag** | verificada; deriva E2-04 |
| [32] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [33] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [34] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [35] | OK Crossref+OpenAlex | OK (2026/2027) | OK (no) | **sin flag** | verificada; deriva E2-04 |
| [36] | OK Crossref+OpenAlex | — | OK (no) | sin flag | verificada |
| [37] | OK Crossref+OpenAlex | OK (2020/2021) | OK (no) | **sin flag** | verificada; deriva E2-04 |
| [38] | OK Crossref+OpenAlex | — (nota 2015/2016 y resumen vacío, exacta) | OK (no) | sin flag | verificada |
| [39] | OK HTTP 200 (organismo) | OK (sin URL profunda) | OK (sí, §70/§71.7) | con flag | organismo verif.; contenido no verif. |
| [40] | OK HTTP 200 (organismo) | — (sin informe concreto) | OK (sí, §70) | sin flag | organismo verif.; contenido no verif. |
| [41] | OK HTTP 200 (organismo, **Ecuador**) | — (sin serie concreta) | OK (sí, §70) | sin flag | organismo verif.; contenido no verif. |

### Hallazgos

- **E2-01 — 41/41 identificaciones bibliográficas confirmadas.** 33 DOI, 4 identificadores arXiv (dos con DOI de publicación adicional) y 6 URL institucionales/repositorio; 35 entradas verificadas por DOI/arXiv/agregadores, 2 por vía alternativa ante URL bloqueada ([6], [31]) y 4 por PDF o portal institucional ([12], [39]–[41]); 0 papers fantasma y 0 DOI inventados. Crossref aplicó límite de tasa (429) en [8], [9], [13], [16] y [25], cubiertos íntegramente por OpenAlex.
- **E2-02 — Los tres conteos de citas quedan verificados.** [18] = 13, [19] = 96 y [20] = 9 coinciden con OpenAlex al 28/11/2026. Esto revierte el hallazgo E2-05 de la pasada 1, que los había marcado como no verificables y contradictorios con el mapa de origen; la contradicción era con el mapa antiguo, no con los agregadores actuales.
- **E2-03 — Los 9 marcadores `metadata incomplete` de `Data/referencias.md` ([1], [4], [6], [10], [12], [31], [35], [37], [39]) están bien aplicados y acotados al campo deficiente.** En [1] el índice de resumen contiene solo el índice de secciones; en [10] y [38] el índice está vacío; en [4], [35] y [37] las discrepancias de año son reales; en [6]/[31] el acceso está bloqueado; en [12] el PDF responde 200 pero no se extrajo texto; en [39] solo se da la homepage del organismo.
- **E2-04 — Deriva nueva en la copia del README.** 5 entradas ([4], [6], [31], [35], [37]) tienen `metadata incomplete` en `Data/referencias.md` pero no en el bloque `README.md` del mismo corpus: 36/41 entradas idénticas, frente a 41/41 en la pasada 1. El lector del README ve estas cinco como referencias sin salvedad.
- **E2-05 — Seis falsos negativos en el flag `Citada`.** [12], [19], [20], [23], [24] y [25] figuran como «Citada en el informe: no» y, sin embargo, §71.6 los nombra con su número. En la pasada 1 solo se detectaban cuatro ([12], [23], [24], [25]); la versión v2 del corpus amplió §71.6 e incorporó también a [19] y [20]. Los 35 restantes son correctos.
- **E2-06 — [18] deja de ser un flag circular.** En esta versión §71.6 nombra a Madhusudhanan [18], así que el flag «sí» tiene sustento fuera del catálogo; la referencia de sección declarada («§71.7») sigue siendo imprecisa.
- **E2-07 — Discrepancia de año no señalizada en [7].** OpenAlex da 2009, Crossref 2010 y el documento adopta 2009 sin nota, mientras [2], [4], [35], [37] y [38] sí documentan sus discrepancias. El criterio de transparencia aplicado en esas cinco entradas no se aplicó aquí.
- **E2-08 — «Manuscrito enviado a ACM Computing Surveys» en [24] verificado.** El comentario de arXiv:2601.14311 registra el envío el 12/12/2025. La pasada 1 lo había marcado como no verificable.
- **E2-09 — Fuentes institucionales sin anclaje y mal agrupadas.** [39] (Reino Unido), [40] (España) y [41] (Ecuador) figuran en el clúster «Cuba: divisas informales». Los tres portales responden y la existencia de los organismos está confirmada, pero ninguna entrada enlaza un informe, serie o fecha concretos; AEADE, además, es ecuatoriana y aparece justo después de ANFAC «español», lo que puede sugerir una adscripción incorrecta. El contenido estadístico atribuido en §70 no es verificable desde las entradas.
- **E2-10 — Acceso bloqueado, no identidad dudosa.** [6] devuelve 403 (Cloudflare) y [31] falla por error de transporte desde este entorno; en ambos casos OpenAlex confirma la obra. No procede rebajarlos a no verificados, pero el lector que siga el enlace puede encontrar una barrera.
- **E2-11 — Cobertura de búsqueda.** No se ejecutaron consultas de descubrimiento (`WebSearch`): el encargo era verificar, no ampliar. Por eso no se pueden aplicar los criterios de «top-5 por citas no citada», «obra fundacional ausente» u «obra reciente en la misma sede».

## No verificable desde el corpus ni desde las fuentes consultadas

- El contenido concreto que §70 atribuye a [39] GOV.UK, [40] ANFAC y [41] AEADE: ninguna de las tres entradas enlaza un documento, serie, cifra o fecha específicos; solo la homepage del organismo.
- La afirmación de que los metadatos «se verificaron en vivo con OpenAlex/Crossref» **el 27/11/2026**: no hay respuestas de API ni logs conservados en el corpus. Sí se verificaron hoy (28/11/2026) con las mismas fuentes, pero eso no acredita la fecha declarada.
- El código de error exacto de [31] («403»): hoy se reproduce como error de transporte/ECONNRESET, no como 403; la inaccesibilidad es verificable, el código específico no.
- La razón por la que seis obras se denominan «las más próximas» (§Documentación del README): no se declara criterio de selección y la lista mezcla obras con flag «no» ([12]) y excluye a otras con flag «sí»; no es contrastable.
- La afirmación del README de que «la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo» se atribuye a §71.7, que es solo el catálogo de 41 filas y no contiene esa afirmación.
- La condición de «camera ready» de [19] y el carácter «oficial» atribuido a las fuentes institucionales en el sentido de que respalden cifras del informe: solo se verifica la existencia del portal.

## Likely missing important works

No se identifican obras ausentes. Las 41 entradas reproducen el mapa de origen declarado (`reviews/informe-tecnico-2026-11-27.e2-literature.md`) y las consultas se usaron exclusivamente para verificarlas. Sin búsquedas de descubrimiento, los tres criterios del skill (top-5 por citas no citada, obra fundacional ausente, obra de los últimos 18 meses en la misma sede) quedan **no verificables**. La única laguna visible es de granularidad, no de títulos: [39]–[41] apuntan a portales y no a documentos concretos.

## Hypothesis checks (from plan)

El plan aprobado (`reviews/corpus-diploma-2026-11-28-v2.plan.md`) no declara hipótesis. Se consignan, sin veredicto de calidad, cuatro comprobaciones derivadas del encargo:

- **HC1 — «Las 41 referencias son reales y atribuibles».** Confirmada: 41/41 con identidad verificada (35 por agregadores o arXiv, 2 por vía alternativa ante URL bloqueada, 4 por PDF o portal institucional).
- **HC2 — «Los flags `metadata incomplete` están bien aplicados».** Confirmada para los 9 flags presentes en `Data/referencias.md`; refutada como criterio uniforme por [7] (discrepancia de año sin marcar) y por la copia del README, que omite 5 de esos 9.
- **HC3 — «`Citada: sí/no` equivale a mención nominal en el informe».** Parcial: 35/41 correctos; 6 falsos negativos ([12], [19], [20], [23], [24], [25]) por desincronización con la §71.6 vigente en el corpus v2.
- **HC4 — «Los conteos de citas declarados son verificables».** Confirmada para [18], [19] y [20] contra OpenAlex al 28/11/2026.

## Sources used

- WebFetch queries: 4 (Crossref [1], OpenAlex [9], ANFAC, Carleton).
- Solicitudes HTTP/API vía Code Mode: 89 — Crossref 38, OpenAlex 40, API arXiv 5, páginas de aterrizaje 6.
- Semantic Scholar API hits: 0.
- OpenAlex API hits: 41 (35 por DOI, 6 por búsqueda por título/URL).
- Límite de tasa: Crossref devolvió 429 en 5 consultas; cubiertas por OpenAlex.
- Fuentes locales leídas: corpus cacheado v2 (bloques `INFORME_TECNICO.md`, `README.md` y `Data/referencias.md`), `reviews/corpus-diploma-2026-11-28-v2.plan.md` y `reviews/corpus-diploma-2026-11-28.e2-literature.md` (comparación con la pasada 1).
- Cotejo automatizado: 41/41 entradas comparadas texto a texto entre README y `referencias.md`; conteo de menciones nominales en el cuerpo del informe excluyendo el catálogo §71.7 y §70.


## Apéndice D — Artefactos

# Artifact Inventory

Corpus auditado: 10 bloques `# ARCHIVO:` unificados en `.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md` (2.612 líneas). Todas las comprobaciones de existencia se hicieron sobre el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba`. Las referencias `L…` son del texto cacheado.

## Resumen

- La mayoría de los artefactos centrales citados están presentes y son verificables: 19 SQLite, 82 + 52 chunks, 12 anuarios ONEI, 21 CSV/TXT, 6 HTML de gráficos, panel, sitio MkDocs, APK y `LICENSE` (MIT + CC BY 4.0).
- Los huecos reales son `marcas_cuba.md` (L1279), `Auxiliares/.venv` (L90), `revolico-aviso.py`/`.timer` (L977), `itencel.sqlite.bak-20261123` (L1405), el paquete de auditoría diferido `snapshots/`/`LATEST.json`/`DICCIONARIO.md`/`LIMITACIONES.md`/`lfs_push_ledger.jsonl` (L2351, L2370, L2373) y las cinco skills de redacción (L1377).
- A diferencia de la pasada anterior, los KPIs congelados ya coinciden con los CSV vigentes (`kpis.csv` = 2.191 / 1.500 / 691; `baselines.csv` = 18.257,48 y 16.666,23); queda una discrepancia menor: §71.3/§71.4 citan 28 observaciones del modelo completo frente a las 30 de `modelo_muestra.csv` y del propio §59.

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba.git
- **Clone status**: success (checkout local sobre `origin/main`, historial completo)
- **Languages**: Python 40.610 LOC / 131 archivos; Markdown 44.170 LOC / 206; HTML 33.659 LOC / 108; CSV 80.364 líneas / 47; Shell 189 LOC / 12 (conteo sobre archivos versionados; algunos nombres con espacios escapan a `wc`)
- **Commits**: 203
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com>
- **First commit**: 2026-11-17
- **Last commit**: 2026-11-28
- **Default branch**: `main` (existen además `chunked-db`, `chunked-db-v2`, `publicable`, `respaldo-pre-merge-20261119`; §54 declara la rama huérfana para chunks)

### Structure

```tree
.
├── README.md, requirements.txt, mkdocs.yml, LICENSE, INFORME_TECNICO.md/.pdf
├── Data/
│   ├── Revolico/                 # revolico.sqlite, pipeline.sqlite, chunks/, pipeline_chunks/, partes/, snapshots/
│   ├── catalogos_concesionarios/ # 11 concesionarios + 8 marketplaces (19 SQLite)
│   ├── analisis_rentabilidad/    # config.py, scripts/, data/compacto/, outputs/{tables,charts}/, 8 .md
│   ├── fuentes-oficiales/ONEI/   # 12 anuarios 2014–2025 (PDF/RAR/Excel), series_oficiales.csv
│   ├── repos-autos-referencias/  # referencias_autos.sqlite, ENCUESTAS_Y_ENTREVISTAS.md
│   ├── mapas/, apklis/, combustible/, integraciones/, auditoria/, _state/, _estado/
│   └── *.md                      # AUTOMATIZACION, ESTRUCTURA_ESPACIO, referencias, auditorías
├── Auxiliares/
│   ├── herramientas/             # scrapers, db_chunks.py, dashboard, mkdocs, tests, integraciones/
│   ├── .venv-py/                 # entorno en uso (885 MB, no versionado)
│   └── Repositorios Referencias/ # clones (606 MB, no versionados)
├── docs/                         # fuentes MkDocs + historia/apendice.md + gráficos + dashboard
├── site/                         # generado, ignorado por Git
├── Hombros/, Anexos/, Copias/    # corpus y referencias (Copias ignorado)
└── reviews/                      # auditorías, planes y artefactos E1–E3 / V1–V9
```

### Entry points

| Path | LOC | Args documented | Notes |
|---|---|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 63 | yes | Comando único y semilla `SEED = 20261127` (L1533, L1560) |
| `Data/analisis_rentabilidad/scripts/01_ingest.py` | 409 | no | Ingesta y reconstrucción desde chunks (L1060, L1363) |
| `Data/analisis_rentabilidad/scripts/04_stats.py` | 137 | no | OLS, VIF, Kruskal-Wallis, ablación `hp` (L2109–2126) |
| `Auxiliares/herramientas/db_chunks.py` | 147 | yes | `split\|verify\|assemble` (L1363, L1560, L1710–1711) |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | yes | `--solo-si-cambia`; panel de 107 KB (L2339) |
| `Auxiliares/herramientas/actualizar_numeros.py` | 192 | yes | Marcadores `<!-- kpi:* -->`, `--check` (L2343) |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 242 | yes | Copia el panel a `docs/` (L1433–1435) |
| `Auxiliares/herramientas/validar_calidad.py` / `salud.py` | 64 / 98 | no | Cuarentena y `SALUD.md` (L2361, L2386–2387) |
| `Data/_state/run_step.sh` | 68 | yes | `flock` + `timeout` + estado atómico (L2347, L2384) |

### Tests

- Files: `Auxiliares/herramientas/test_dashboard.py`, `test_parquet_compacto.py`, `test_modelo.py`, `test_smoke_pipeline.py`
- Total LOC: 327 (92 + 83 + 84 + 68)
- Framework: scripts (sin `pytest.ini` ni `conftest.py`)
- Tests cover (named): panel autocontenido, Parquet compacto, modelo econométrico, smoke del pipeline; `probar_actualizar_numeros.py` y `scripts/03b_baselines.py` son verificaciones adicionales (L1560, L2343)

### Documentation

| File | LOC |
|---|---|
| README.md | 152 |
| INFORME_TECNICO.md | 1.617 |
| LICENSE | 14 |
| docs/ (.md) | ~1.100 |
| Data/analisis_rentabilidad/ (.md) | ~1.000 |
| Data/ (.md sueltos) | ~1.200 |
| reviews/ | ~30.000 (auditorías previas y planes) |

`LICENSE` existe y declara MIT para código y CC BY 4.0 para datos derivados y documentación, con exclusión expresa de fuentes de terceros; coincide con §71.5 (L1560), §71.8 (L1618–1620) y README (L1780). El expediente `informe-tecnico-2026-11-27-iter3` tiene 15 ficheros; el subconjunto informe + forense + E1/E2 + V1–V9 suma exactamente 13, coherente con la afirmación de L1505.

### Environment

- requirements.txt: present, 12 dependencias fijadas a serie menor (L1560)
- pyproject.toml: absent
- environment.yml: absent
- Dockerfile: absent
- LICENSE: present, 14 líneas (MIT + CC BY 4.0)
- Other: `mkdocs.yml` (48 líneas), `.gitattributes` (LFS para SQLite y `.bin`), `.gitignore` (excluye `outputs/` —L45—, `site/` —L50—, `Data/_estado/` —L69—, `Data/Revolico/*.sqlite`, `Copias/`); `Auxiliares/.venv-py/` presente (885 MB); `Auxiliares/.venv` **ausente** (§67, L1487, declara retirado el entorno antiguo). `estado.duckdb` inexistente: §66 (L1479) y §6 de `ARQUITECTURA_DATOS` (L2242) atribuyen el bloqueo a `SIGILL`.

### Heavy artifacts in repo

| Path | Size | Type |
|---|---|---|
| `Data/Revolico/revolico.sqlite` | 847 MB | sqlite, no versionado; reconstruible desde chunks |
| `Data/Revolico/pipeline.sqlite` | 786 MB | sqlite, no versionado |
| `Data/Revolico/partes/` | 759 MB | copia partida anterior, no versionada |
| `Data/Revolico/chunks/` | ~811 MB | 82 × `.bin` de 10 MiB + `MANIFEST.json` |
| `Data/Revolico/pipeline_chunks/` | ~518 MB | 52 × `.bin` + `MANIFEST.json` |
| `Data/catalogos_concesionarios/` | 309 MB | 19 SQLite (11 concesionarios + 8 marketplaces) |
| `Data/analisis_rentabilidad/data/compacto/` | 28 MB | Parquet zstd + `MANIFEST.json` (849 MB → 27,5 MB declarados) |
| `Data/repos-autos-referencias/referencias_autos.sqlite` | 3,3 MB | sqlite con 25 tablas |
| `Data/apklis/` | 34 MB | APK + decompilado |
| `Data/dashboard.html` / `docs/dashboard.html` | 108 KB c/u | HTML autocontenido (doc: 107 KB, L2339) |
| `Data/mapas/mapa_ofline.html` | 4,7 MB | HTML con Plotly embebido |
| `INFORME_TECNICO.pdf` | 984 KB | PDF |

## Datasets

| Name | Source | ID | Publicly accessible | Notes |
|---|---|---|---|---|
| Revolico | scraping propio | `Data/Revolico/revolico.sqlite` | no | 10.419 anuncios / 1.014 autos según `MANIFEST.json`; 82 chunks verificados (L1361) |
| Marketplaces (8 sitios) | Autocubana, iTENCEL, etc. | `Data/catalogos_concesionarios/marketplaces/*.sqlite` | unknown | 8 BDs; 2.232 anuncios citados (L1635), 2.191 limpios en `kpis.csv` |
| Concesionarios (11) | sitios oficiales | `Data/catalogos_concesionarios/*.sqlite` | unknown | 11 BDs, 256 vehículos (L119–134) |
| ONEI 2014–2025 | ONEI | `Data/fuentes-oficiales/ONEI/` | yes | 12 anuarios, 233 archivos, `series_oficiales.csv`, 12 `INDICE.md` por año |
| TRMI elTOQUE | elTOQUE | `Anexos/Investigacion Cambios/trmi_USD.csv` | unknown | 112 KB; convención fija 930 CUP/USD en `config.py` (L938, L1696) |
| Parquet compacto / `price_history` | propio | `Data/analisis_rentabilidad/data/compacto/` | unknown | 716 precios declarados (L2178–2180); snapshots semanales pendientes |
| Referencias externas | repos de terceros | `Data/repos-autos-referencias/referencias_autos.sqlite` | unknown | 25 tablas; encuesta de 33 respuestas y 68 entrevistas (L1303–1305) |
| Mapa unificado | OSM, Kargalaya, webs | `Data/mapas/mapa_elementos.sqlite` | unknown | 131 gasolineras, 12 carga, 25 concesionarios, 22 talleres (L1213) |
| Circuitos eléctricos | Telegram público + APK | `Data/mapas/circuitos_estado.sqlite`, `Data/mapas/circuitos/` | unknown | 3 JSON de geometría; 40 mensajes / 35 circuitos (L1443) |
| Combustible | CIMEX / elToque / precios publicados | `Data/combustible/precios_combustible.sqlite` | unknown | 18 observaciones (20/08–18/11/2026), L1193 |
| Telegram | vista pública `t.me/s/` | `Data/integraciones/telegram/` | unknown | 119 canales, 54 anuncios; `telegram.sqlite` es puntero LFS de 135.168 B, no reconstruido (L996) |
| APK Circuitos Habana | APK de terceros | `Data/apklis/circuitos_habana.apk` | unknown | 2.473 puntos, 244 circuitos, 166 polígonos extraídos (L1443) |

## Tables

### Cuadro 1 — KPIs del mercado
- **Section**: `PRESENTACION_STORYTELLING.md`, «Anexo: cuadros y gráficos» (L1985)
- **Lines**: 1989–2003 (encabezado L1989; filas 1991–2003)
- **Columns**: Métrica, Valor
- **Rows**: 11
- **Claims supported** (preliminary): 2.191 anuncios limpios, 1.500 locales, 691 importación, mediana 21.500 USD; respaldo `outputs/tables/kpis.csv` (idéntico al texto vigente)

### Cuadro 2 — Mercado local e importación
- **Section**: ídem (L2005)
- **Lines**: 2007–2011
- **Columns**: Canal, Tipo, Anuncios, Mediana USD, Media USD
- **Rows**: 3
- **Claims supported** (preliminary): mediana importación 26.000 USD vs local usado 21.500 USD (`kpis_canal.csv`, coincide)

### Cuadro 3 — Pasajeros transportados (ONEI, millones)
- **Section**: ídem (L2013)
- **Lines**: 2015–2024
- **Columns**: Año, Total, En ómnibus
- **Rows**: 8 (2014–2025)
- **Claims supported** (preliminary): 781,1 M en 2025, −59 % frente a 2019 (`series_oficiales.csv`)

### Cuadro 4 — Seguridad vial (ONEI)
- **Section**: ídem (L2026)
- **Lines**: 2028–2034
- **Columns**: Año, Accidentes, Fallecidos, Lesionados
- **Rows**: 5 (2021–2025)
- **Claims supported** (preliminary): 7.552 accidentes y 751 fallecidos en 2025 (`series_oficiales.csv`)

### Cuadro 5 — Modelo de depreciación (coeficientes vigentes)
- **Section**: ídem (L2036)
- **Lines**: 2038–2047
- **Columns**: Término, Coeficiente, p_valor
- **Rows**: 8
- **Claims supported** (preliminary): «Ningún coeficiente resulta estadísticamente significativo» (`modelo_depreciacion.csv`, `modelo_resumen.txt`; coeficientes y p-valores coinciden)

### Tablas sin numerar citadas en el corpus

| § / archivo | Líneas | Contenido |
|---|---|---|
| `INFORME_TECNICO` §2 / §9 | 49–59, 121–135 | fases y 11 tiendas con filas |
| `INFORME_TECNICO` §7 / §13 | 105–111, 316–782 | búsquedas y registro de altas (centenares de filas) |
| `INFORME_TECNICO` §17 / §18 | 831–844, 852–865 | guía metodológica y auditoría de procedencia |
| `INFORME_TECNICO` §29 / §41–§42 | 1000–1007, 1188–1213 | backfill Telegram, gasolineras y capas del mapa |
| `INFORME_TECNICO` §71.1 / §71.7 | 1525–1534, 1570–1612 | baselines y mapa de 41 referencias |
| `ARQUITECTURA_DATOS` §2 / §4 | 2194–2203, 2223–2230 | 7 motores y 6 fases de migración |
| `AUTOMATIZACION` §2 / §6b | 2321–2335, 2399–2405 | 11 jobs y ancho de banda |
| `ALCANCE_Y_RETENCION` §2 | 2273–2280 | 6 hitos de retención |
| `Data/mapas/README` | 2488–2493 | capas y colores del mapa |

Backing CSV/TXT: 21 archivos en `Data/analisis_rentabilidad/outputs/tables/`; los citados por nombre existen (`kpis.csv`, `kpis_canal.csv`, `baselines.csv`, `modelo_muestra.csv`, `comparaciones.csv`, `modelo_resumen.txt`, `modelo_depreciacion.csv`, `rechazos.csv`, `descartes_marketplaces.csv`, `importacion_por_marca.csv`, `benchmark_result.csv`). Sin embargo `outputs/` está ignorado por Git (`.gitignore:45`). A diferencia de la pasada anterior, los valores vigentes **ya coinciden** con el texto: `kpis.csv` = 2.191/1.500/691, `baselines.csv` = 18.257,48 y 16.666,23 USD, `modelo_muestra.csv` = 591 (R² 0,1012) y 30 (R² 0,3191), `comparaciones.csv` H = 45,881, `anomalias.csv` = 93 filas, `infravalorados.csv` = 30, `benchmark_result.csv` = 115 grupos. Única divergencia local: §71.3 (L1544) y §71.4 (L1554) citan 28 observaciones para el modelo completo, mientras `modelo_muestra.csv` y §59/§71.1/§71.2 citan 30.

## Figures

### Gráfico 1 — Distribución de precios
- **Section**: Storytelling, «Gráficos» (L2053)
- **Rendered in document**: no — solo enlace a `outputs/charts/01_precios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): distribución de precios (§3)

### Gráfico 2 — Distribución por año
- **Section**: ídem (L2054)
- **Rendered in document**: no — enlace a `outputs/charts/02_anios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): composición por año

### Gráfico 3 — Top marcas
- **Section**: ídem (L2055)
- **Rendered in document**: no — enlace a `outputs/charts/03_marcas.html`
- **Type**: bar chart HTML/Plotly
- **Claims supported** (preliminary): 50 marcas distintas

### Gráfico 4 — Precio por tier
- **Section**: ídem (L2056)
- **Rendered in document**: no — enlace a `outputs/charts/04_tiers.html`
- **Type**: box plot HTML/Plotly
- **Claims supported** (preliminary): Kruskal-Wallis por `brand_tier` (L2136)

### Gráfico 5 — Precio vs km
- **Section**: ídem (L2057)
- **Rendered in document**: no — enlace a `outputs/charts/05_km_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): dispersión precio/kilometraje

### Gráfico 6 — Precio vs antigüedad
- **Section**: ídem (L2058)
- **Rendered in document**: no — enlace a `outputs/charts/06_edad_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): curva de valor / depreciación

Los 6 HTML existen en `Data/analisis_rentabilidad/outputs/charts/` (12–52 KB), en `docs/graficos/` y en `site/graficos/`; el corpus los anuncia como «apoyos» (L1987) pero no los incrusta. El panel autocontenido vigente es `Data/dashboard.html` (108 KB), copiado a `docs/dashboard.html` (L1435, L2339). El apéndice visual referido como `apendice.md` (L1817, L1871, L1889, L1905) existe como `docs/historia/apendice.md` (102 líneas, con anclas `#cuadro-1`…`#grafico-6`), no junto al storytelling de `Data/analisis_rentabilidad/`.

## Missing artifacts

### Lista de marcas con evidencia
- **Mentioned in document**: §48 (L1279): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`».
- **Found in repo**: no
- **Observation**: no existe `marcas_cuba.md` en ningún directorio del checkout. La segmentación premium/no premium sí está en el cuerpo (L1276–1277) y en `config.py` (tiers `premium`/`medio`/`económico`), pero el archivo de respaldo con evidencia y conteos citado está ausente.

### Entorno Python antiguo
- **Mentioned in document**: §6 (L90, L97): «Se creó `Auxiliares/.venv` con patchright 1.64.4, PyPasser 1.1.0…».
- **Found in repo**: no
- **Observation**: solo permanece `Auxiliares/.venv-py/` (885 MB, el que usan los comandos vigentes de L1652–1654 y L1560). El §67 (L1487) declara retirado «el entorno de Python antiguo e inservible (1,7 GB)», de modo que la ruta citada en infraestructura describe un estado superado. Nota: `Data/mapas/README.md` (L2500–2501) todavía muestra comandos con `.venv/bin/python`.

### Aviso periódico de Revolico
- **Mentioned in document**: §27 (L977): «`revolico-aviso.timer` avisa cada 10 minutos mediante `revolico-aviso.py`…».
- **Found in repo**: no
- **Observation**: no hay `revolico-aviso.py` en el checkout ni unidad `revolico-aviso.*` en `~/.config/systemd/user/` (los timers activos son los cinco `precio-*` más `precio-revolico` y `precio-push-progreso`). Sí existe `Auxiliares/herramientas/aviso_revolico.py` (8 KB) y `Data/Revolico/progreso.md` (L978), generado ahora por esa ruta. El nombre con guion citado no es inspeccionable.

### Copia de seguridad de iTENCEL
- **Mentioned in document**: §58 (L1405): «se hizo copia de seguridad de `itencel.sqlite` antes de escribir (`itencel.sqlite.bak-20261123`)».
- **Found in repo**: no
- **Observation**: la BD `Data/catalogos_concesionarios/marketplaces/itencel.sqlite` existe (54 MB) y registra 961 anuncios, pero el `.bak-20261123` no. El §67 (L1487) consigna que la copia de seguridad se quitó en la optimización de espacio. El hecho queda documentado, pero el artefacto ya no es verificable.

### Paquete de auditoría a dos años (diferido)
- **Mentioned in document**: `AUTOMATIZACION` §3 (L2351), §5 (L2370, L2373): «LFS con ledger `_state/lfs_push_ledger.jsonl`…», «Un snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`…», «`DICCIONARIO.md` y `LIMITACIONES.md`…».
- **Found in repo**: no
- **Observation**: no existen `Data/analisis_rentabilidad/snapshots/`, `LATEST.json`, `DICCIONARIO.md`, `LIMITACIONES.md` ni `Data/_state/lfs_push_ledger.jsonl`. El propio §6 (L2391) declara el ledger y la unificación de chunks como pendientes, pero §5 los presenta como ya guardados. Lo que sí existe es `Data/_state/watermarks.json`, `Data/_estado/alertas.jsonl`, `Data/_estado/salud.json`, los manifiestos de chunks y `Data/auditoria/SALUD.md`.

### Apéndice visual en la ruta del storytelling
- **Mentioned in document**: `PRESENTACION_STORYTELLING.md` (L1817): «*Apoyo: [Cuadro 3](apendice.md#cuadro-3).*» (ídem L1871, L1889, L1905, L1925, L1943).
- **Found in repo**: sí, en otra ruta
- **Observation**: el enlace relativo `apendice.md` no resuelve desde `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, porque allí no hay tal archivo. El apéndice sí existe como `docs/historia/apendice.md` (102 líneas, anclas `#apoyos`, `#cuadro-1`…`#cuadro-5`, `#grafico-1`…`#grafico-6`) y está declarado en `mkdocs.yml:33` y en `docs/historia/index.md`. Es una discrepancia de ubicación, no una ausencia: el sitio publicado resuelve los enlaces; la fuente Markdown auditada no.

### Skills de redacción declaradas
- **Mentioned in document**: §55 (L1377): «Las skills `technical-writing`, `readme-writing`, `diataxis-docs`, `marketing-copy` y `pptx` quedaron instaladas y activas…».
- **Found in repo**: no
- **Observation**: no aparecen en `~/Utilidades/ai-skills/skills/` (solo `distill`, `ingest`, `pull`, `review`, `sota`) ni en `~/.config/opencode/skills/` o `~/.claude/skills/`. El resultado de su uso (README, storytelling, sitio MkDocs, apéndice) sí está en disco; las propias skills no son artefactos verificables en este checkout.

### Estado DuckDB (diseño, no implementado)
- **Mentioned in document**: `ARQUITECTURA_DATOS` §3 (L2210): «`estado.duckdb` # watermark + kpi_mes + benchmark_result», dentro del bloque «Diseño propuesto».
- **Found in repo**: no
- **Observation**: el propio documento lo enmarca como diseño de las fases 2–3 (L2227–2228) y §6 (L2242) explica que `import duckdb` falla con `SIGILL` en esta CPU, por lo que la Fase 1 se hace con pyarrow/pandas. Su ausencia es coherente con el texto y no constituye una contradicción, pero cualquier lector que busque el archivo citado no lo encuentra.

### Unidades systemd (fuera del checkout)
- **Mentioned in document**: §64–§66 (L1461, L1469, L2324, L2389).
- **Found in repo**: no aplica; fuera del checkout
- **Observation**: en `~/.config/systemd/user/` están los cinco timers `precio-{circuitos,calidad,salud,analisis,sitio}`, `precio-revolico` y `precio-push-progreso`, activos según `systemctl --user list-timers`; también hay unidades `precio-push-*`, en tensión con «ningún job de recolección hace `git push`» (L2317). No hay `revolico-aviso.timer`. Las rutas `~/Utilidades/Leyes/gaceta_catalog.json` (L145) y `~/Utilidades/HerramientasScraping/_clone_log.tsv` (L79) sí existen.

## Code-to-document mapping (when discernible)

| Document component | Repo location |
|---|---|
| Informe técnico (10 bloques) | `INFORME_TECNICO.md`, `INFORME_TECNICO.pdf` |
| README / quickstart | `README.md`, `requirements.txt`, `LICENSE` |
| Esquema y pipeline de Revolico | `Auxiliares/herramientas/scrape_revolico_pipeline.py`, `limpiar_revolico.py`, `db_chunks.py` |
| Chunks y reconstrucción | `Data/Revolico/chunks/MANIFEST.json`, `pipeline_chunks/MANIFEST.json` |
| Análisis, KPIs y modelos | `Data/analisis_rentabilidad/scripts/*.py`, `outputs/tables/`, `MODELOS_Y_FUNCIONES.md` |
| Storytelling y cuadros/gráficos | `PRESENTACION_STORYTELLING.md`, `docs/historia/apendice.md`, `outputs/charts/01…06_*.html` |
| Panel autocontenido y sitio | `Data/dashboard.html`, `docs/dashboard.html`, `mkdocs.yml`, `site/` |
| Marcadores KPI | `Auxiliares/herramientas/actualizar_numeros.py`, `outputs/tables/kpis.csv` |
| ONEI y series oficiales | `Data/fuentes-oficiales/ONEI/`, `series_oficiales.csv`, `ANALISIS_DATO.md` |
| Mapa, talleres y circuitos | `Data/mapas/mapa_elementos.sqlite`, `mapa_ofline.html`, `circuitos_estado.sqlite` |
| APK de Circuitos Habana | `Data/apklis/circuitos_habana.apk`, `analisis_circuitos_habana.md` |
| Referencias numeradas (41) | `Data/referencias.md`, `reviews/informe-tecnico-2026-11-27.e2-literature.md` |
| Auditoría de fuentes y novedades | `Data/auditoria-fuentes-2026-11-23.md`, `Data/auditoria-fuentes-contenido.md`, `Data/novedades-fuentes-2026-11-23.md` |
| Lista de marcas con evidencia | not located (`marcas_cuba.md` ausente) |
| Copia de seguridad de iTENCEL | not located (`.bak-20261123` ausente) |
| DICCIONARIO / LIMITACIONES / LATEST | not located (diseño pendiente, L2370–2373) |
| Skills de redacción | not located (L1377) |
