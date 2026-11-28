---
type: audit-forensic
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T23:00:00-05:00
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
  plan: corpus-diploma-2026-11-28.plan.md
  e1: corpus-diploma-2026-11-28.e1-claims.md
  e2: corpus-diploma-2026-11-28.e2-literature.md
  e3: corpus-diploma-2026-11-28.e3-artifacts.md
  v1: corpus-diploma-2026-11-28.v1-structure.md
  v2: corpus-diploma-2026-11-28.v2-methodology.md
  v3: corpus-diploma-2026-11-28.v3-results-evidence.md
  v4: corpus-diploma-2026-11-28.v4-novelty.md
  v5: corpus-diploma-2026-11-28.v5-state-of-the-art.md
  v6: corpus-diploma-2026-11-28.v6-reproducibility.md
  v7: corpus-diploma-2026-11-28.v7-writing.md
  v8: corpus-diploma-2026-11-28.v8-bibliography.md
  v9: corpus-diploma-2026-11-28.v9-ethics.md
  forensic: corpus-diploma-2026-11-28.forensic.md
previous_iterations: [reviews/corpus-total-2026-11-28.md]
---
# Auditoría forense — Nivel licenciatura

## §0 — Resumen del documento

Corpus de diez bloques: informe técnico, README, storytelling, modelos, arquitectura, alcance, automatización, estructura de espacio, mapas y referencias. Nivel `diploma`, preset `Standard`, español. El informe Declara resumen VSN-C bilingüe, hipótesis H1 falsable y cuatro contribuciones. Las cifras canónicas se regeneran desde CSV vigentes y el diferenciador se formula en §71.6 contra cuatro obras próximas. El repositorio público, nueve conjuntos de datos, 41 referencias, 13 artefactos de auditoría, cinco cuadros, seis gráficos, panel de ~107 KB y archivo LICENSE se documentan a lo largo del corpus. La pasada ejecutó E1–E3 y V1–V9 con cotejo directo contra los CSV regenerados el 28/11; V8 verificó las 41 entradas contra Crossref, OpenAlex y arXiv; V5 trabajó con mapa `degraded: true`. Respecto de la pasada `master` previa se recalibran los criterios y se re-ejecutan las nueve dimensiones.


## §1 — v1-structure


# V1 — Structure (findings)

### F-V1-001 — VSN-C completo e H1 falsable con contraste y cifras en ambos resúmenes

El bloque `INFORME_TECNICO.md` abre con «## Resumen (VSN-C)» (L23) y «## Abstract (VSN-C)» (L165), cada uno con las cuatro etiquetas «Visión / Pasos / Novedad / Contribuciones» y «Vision / Steps / News / Contributions» (L25–L28, L167–L170). La Visión nombra el problema —«precios pedidos dispersos, sin series históricas y con una tasa informal que cambia cada día» (L25)—, los Pasos enumeran los ocho marketplaces, la normalización con TRMI fechada, la estadística descriptiva, el modelo hedónico y los benchmarks (L26), y las Contribuciones listan cuatro entregables en una sola viñeta: «base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 13 artefactos» (L28). La Novedad declara que «la procedencia y la normalización se tratan como objeto de auditoría» (L27). El resumen con cifras —8 marketplaces, 13 artefactos— se replica en inglés (L168–L170).

La hipótesis aparece en los dos resúmenes como «**Hipótesis falsable (H1):** «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución, controlando por antigüedad y kilometraje»» (L30) y su espejo «Falsifiable hypothesis (H1)» (L172), con el contraste declarado: «Se contrasta con Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente» (L30). El resultado se reitera con cifras en §3.3 (H = 44,313; p = 0,00000, L2118–L2122) y en §71.3 con un intervalo bootstrap de 10.000 a 29.500 USD sobre 2.000 réplicas (L1537). Es la única formulación de hipótesis falsable del corpus. La condición «controlando por antigüedad y kilometraje» se opera en la especificación hedónica de §3.1 (L2096–L2108), no en el Kruskal-Wallis de §3.3, que compara los precios por `brand_tier` sin covariables (L2120). Las contribuciones no tienen sección propia titulada «Contribuciones» en los diez bloques: §71.1–§71.6 (L1516–L1558) se rotula «Cumplimiento de estándares de nivel master». Los siete ejes del objetivo de §1 (L34) se reparten entre el marco analítico de §20 (L888–L906), los resultados de §§22–23, §34, §59–60 y §71.1–71.6, sin una tabla que los mapee a secciones.

— polarity: positive · confidence: high · related: []

### F-V1-002 — Índice de diez archivos sin tabla agregada; frontmatter sin dedicatoria ni dictamen de tutor

El encabezado del corpus declara «Revisado como un único documento. Cada bloque indica su archivo de origen» (L1–L3) y contiene diez bloques `# ARCHIVO:` (L8, L1619, L1777, L2053, L2151, L2229, L2287, L2393, L2451, L2496). No hay una tabla de contenidos agregada: el único índice es el apartado «## Documentación» del README (L1714–L1764), que reparte las nueve rutas restantes entre tres viñetas —cinco en «Arquitectura y evolución» (L1760), `INFORME_TECNICO.md`, `Data/referencias.md` y `MODELOS_Y_FUNCIONES.md` en «Referencia» (L1761), `PRESENTACION_STORYTELLING.md` en «Explicación» (L1763)— y añade doce rutas ajenas al corpus (`DATA/CRUDO_POR_CATEGORIA/INDICE.md`, `Data/fuentes-oficiales/ONEI/README.md`, `Data/analisis_rentabilidad/README.md`, `Data/Revolico/chunks/README.md`, `Data/auditoria-fuentes-2026-11-23.md`, entre otras). Ningún bloque del corpus queda sin entrada en ese índice.

Los diez bloques empiezan directamente con un encabezado (L10, L1621, L1779, L2055, L2153, L2231, L2289, L2395, L2453, L2498): ninguno trae frontmatter YAML, dedicatoria, agradecimientos ni dictamen de tutor. El cierre del informe registra «**Firma / Signature:** responsable del proyecto / project owner» (L1613), una firma atribuida al propio rol. §71.15 «Declaraciones» (L1560–L1564) contiene ausencia de sujetos humanos, conflicto de intereses y doble uso, pero no opinión de tutor. La licencia se consigna de dos maneras: §71.5 afirma «No se ha declarado todavía una licencia de datos o código» (L1552) y §71.15 que «la licencia queda pendiente de declaración» (L1562), mientras el README consigna «Licencia: código MIT y datos derivados CC BY 4.0» (L1768).

— polarity: neutral · confidence: high · related: []

### F-V1-003 — Referencias cruzadas: la serie § resuelve bajo umbral diploma; siete anclas Markdown sin destino y §71.15 antes que §71.14

La dimensión V1 es universal, no calibrada por nivel (`evaluator-1-structure.md`, líneas 13–14); el nivel `diploma` se define como «undergraduate final-year thesis (Trabajo de Diploma, BSc thesis)» (`level-criteria.md`, línea 12). Bajo ese umbral, la serie de referencias `§N` del corpus resuelve: la nota de actualización de L56 remite a «§34» y «§59–§60» —presentes en L1045, L1406 y L1416—, §45 remite a «§59» (L1243), §69 y §71.15 remiten a «§71.5» (L1498, L1562), la tabla de §71.14 remite a «§71.6» (L1609), el README remite a «§71.14 del informe» y «§69 del informe técnico» (L1758, L1768, L1770), y `Data/referencias.md` remite a «§71.6 y §71.14» (L2521, L2531, L2555, L2561). No aparecen marcadores `??`, `Tabla ??`, `Figura ??` ni `\ref{}` pendientes.

El storytelling contiene once enlaces internos `](#…)` (L1787, L1791, L1805, L1857 ×2, L1875 ×2, L1891 ×2, L1911, L1929). Solo cuatro tienen destino en el texto auditado: `#apoyos` contra `<a id="apoyos"></a>` (L1791, L1969), `#cuadro-1-kpis-del-mercado` contra «### Cuadro 1. KPIs del mercado» (L1857, L1975) y `#cuadro-2-mercado-local-e-importación` contra «### Cuadro 2. Mercado local e importación» (L1857, L1911, L1991). Los siete restantes carecen de destino: «[Empieza por el principio](#1-el-punto-de-partida-moverse-en-cuba)» (L1787) apunta a un título ausente, pues §1 se llama «Por qué moverse en Cuba cuesta más de lo que parece» (L1795) y el rótulo anterior se documenta como «El H2 «El punto de partida: moverse en Cuba» era una etiqueta de índice, no un beneficio» (L2241); `#cuadro-3-pasajeros-transportados` (L1805), `#cuadro-4-seguridad-vial` (L1929) y `#cuadro-5-modelo-de-depreciación` (L1891) usan prefijos más cortos que los encabezados «### Cuadro 3. Pasajeros transportados (ONEI, millones)» (L1999), «### Cuadro 4. Seguridad vial (ONEI)» (L2012) y «### Cuadro 5. Modelo de depreciación (coeficientes vigentes)» (L2022); `#gráfico-1-distribución-de-precios` y `#gráfico-2-distribución-por-año` (L1875) y `#gráfico-5-precio-vs-km` (L1891) remiten a un apartado único «### Gráficos» (L2037) cuyas seis entradas son enlaces a HTML (L2039–L2044), sin encabezados numerados. `Auxiliares/herramientas/generar_sitio_mkdocs.py:24-28,62-63` inyecta `<a id="cuadro-N">` y `<a id="grafico-N">` en la página generada, pero no contempla el anclaje de apertura: seis de las siete resoluciones dependen de un paso de compilación ajeno al corpus y la de L1787 queda sin destino también en el sitio.

La numeración presenta tres desajustes. La nota de L163 —«la numeración de secciones se reinicia en esta parte; las referencias cruzadas se interpretan dentro de cada parte»— convive con las notas de L56 y L198, que remiten a la secuencia continua posterior a §13 (L303, L1045, L1406). §71.15 «Declaraciones» (L1560) precede a §71.14 «Obras del mapa literario citadas en el cuerpo» (L1566), con §71.7–§71.13 ausentes, aunque el README declara «INFORME_TECNICO.md (secciones 1–71.15)» (L1761). `Data/AUTOMATIZACION.md` repite «## 6. Estado de implementación» en L2355 y L2357. El índice bibliográfico también diverge: §70 habla de «41 referencias» (L1506), el README de «Referencias y trabajos cercanos (41)» (L1716) y `Data/referencias.md` enumera [1]–[41] (L2505–L2584), pero la tabla de §71.14 contiene 38 filas, [1]–[38] (L1568–L1607); en el README las entradas [1]–[39] aparecen truncadas a 156–157 caracteres (L1717–L1755), como «American Economic Review (2011 (el registro » (L1718) frente a la forma completa de L2507.

— polarity: negative · confidence: high · related: []

## Resumen

- VSN-C completo e H1 falsable con contraste y cifras en los dos resúmenes; las contribuciones quedan como viñeta de cuatro entregables y sin sección propia.
- El README indexa los diez bloques del corpus, pero ninguno trae frontmatter, dedicatoria, agradecimientos ni dictamen de tutor, y la licencia se declara de dos maneras distintas.
- Bajo el umbral diploma la serie § resuelve y no hay marcadores `??`, pero siete anclas del storytelling carecen de destino, §71.15 antecede a §71.14 y el índice bibliográfico oscila entre 41 y 38 entradas.


## §2 — v2-methodology


# V2 — Methodology (findings)

### F-V2-001 — Tres bases de comparación, una de ellas trivial, por encima del mínimo de licenciatura

La §71.1 (L1516–L1527) enumera «Mediana global ( ingenua )» (MAE 18.188,34 USD sobre 1.462 anuncios), «Mediana por marca» (MAE 16.603,28 USD sobre 1.462 anuncios) y «Egyptian-Used-Cars» como «Referencia de ingeniería del campo: 23.500 anuncios y series mensuales», además del modelo principal propio. Las dos medianas se calculan sobre datos propios y se publican en `outputs/tables/baselines.csv` mediante `scripts/03b_baselines.py`. El espejo inglés de §71.3 (L1539) consigna que «an operationalised SOTA baseline is still missing», de modo que la referencia egipcia queda como contraste cualitativo. El criterio `V2.baselines` para `level=diploma` se lee: «≥1 baseline; may be trivial (random / mean predictor / simplest model).» El mínimo de nivel se satisface con holgura: hay al menos una base trivial y dos más con métrica o contraste declarado. Como observación separada, los MAE citados (18.188,34 y 16.603,28 sobre 1.462) difieren de los de `baselines.csv` (18.166,45 y 16.584,64 sobre 1.465), y la propia §71 se titula «Cumplimiento de estándares de nivel master» aunque la calibración aplicada aquí es `diploma`.

— polarity: positive · confidence: high · related: [[#C059]], [[#C031]], [[#C062]] · criteria: V2.baselines.diploma

### F-V2-002 — Ablación explícita del término `hp`: más de lo que exige el nivel

La §71.2 (L1529–L1533) nombra como ablación la retirada de `hp` y declara que «la muestra pasa de 28 a 584 observaciones de 981 candidatas y el R² baja de 0,274 a 0,101», con la salvedad de que «el cambio de especificación y el cambio de muestra se informan juntos». `outputs/tables/modelo_muestra.csv` registra los dos ajustes (`completo,993,28,0.2744,0.4114`; `principal,993,586,0.1008,0.0`). El criterio `V2.ablations` para `level=diploma` se lee: «Implicit ablations acceptable (e.g., comparing two configurations of own system).» La documentación no solo cumple mediante comparación implícita entre configuraciones propias, sino que etiqueta la ablación y cuantifica su efecto. Como matiz, la retirada del término coincide con un cambio de muestra, por lo que el contraste informado no separa el efecto del componente del efecto de la selección de anuncios con kilometraje declarado; el propio párrafo atribuye a esa selección el signo positivo de antigüedad.

— polarity: positive · confidence: high · related: [[#C060]], [[#C008]], [[#F-V2-007]] · criteria: V2.ablations.diploma

### F-V2-003 — Pruebas estadísticas y diseño no pareado declarado por encima del mínimo recomendado

La §71.3 (L1535–L1539) declara: «No hay diseño pareado: los anuncios son observaciones independientes, por lo que no se aplican Wilcoxon de pares ni t de diferencias; se usan Kruskal-Wallis y Welch para grupos independientes», e informa un intervalo bootstrap de 2.000 réplicas. La §3.4 (L2124–L2128) precisa que Welch está «codificado, no ejecutado en la corrida actual» porque `is_new` no varía en el subconjunto del modelo; §3.1 y §3.2 aportan p-valores y VIF. El criterio `V2.statistical_tests` para `level=diploma` se lee: «Recommended for paired comparisons; not required. Reporting std-dev across trials suffices.» El documento no solo satisface el mínimo: declara la ausencia de diseño pareado, emplea pruebas para grupos independientes y añade remuestreo e intervalos; la desviación estándar por ensayo no se reporta porque la unidad observacional es el anuncio, no el ensayo.

— polarity: positive · confidence: high · related: [[#C062]], [[#C007]], [[#F-V2-004]] · criteria: V2.statistical_tests.diploma

### F-V2-004 — H1 enuncia control por antigüedad y kilometraje sin contraste ajustado que lo sostenga

El enunciado de H1 (L30 y L172) afirma que «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución, controlando por antigüedad y kilometraje» y que «Se contrasta con Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente». La §3.3 (L2118–L2122) describe el estadístico como alternativa no paramétrica a ANOVA aplicada «a los precios por `brand_tier` (grupos con más de 5 observaciones)», sin covariables, y la fila de `outputs/tables/tests.csv` registra solo «Kruskal-Wallis precio por tier». La evidencia multivariable publicada (`modelo_depreciacion.csv`) da `car_age` con p=0,1504 y `np.log1p(mileage_km)` con p=0,4711, sin significancia. El criterio `V2.statistical_tests` para `level=diploma` se lee: «Recommended for paired comparisons; not required. Reporting std-dev across trials suffices.» La elección del test no pareado es coherente con el diseño declarado; la cláusula «controlando por antigüedad y kilometraje» permanece, sin embargo, sin un contraste ajustado en las tablas citadas, y el valor H=44,313 del texto difiere del H=43,964 de `tests.csv`.

— polarity: negative · confidence: high · related: [[#C001]], [[#C007]], [[#C062]], [[#F-V2-003]] · criteria: V2.statistical_tests.diploma

### F-V2-005 — Intervalo bootstrap positivo y coeficiente premium no significativo sin reconciliación

La §71.3 (L1537) reporta «un intervalo bootstrap de la diferencia de medianas premium−económico de 10.000 a 29.500 USD (`comparaciones.csv`, 2.000 réplicas)», rango que no cruza cero. En paralelo, §3.1 (L2108) informa que en el modelo completo «ningún coeficiente alcanza significancia (el p_valor más bajo es 0,0941)» y el Cuadro 5 da `C(brand_tier)[T.premium]` con coeficiente 0,1146 y p=0,875, confirmado en `modelo_depreciacion.csv` (p=0,8753). El corpus no explicita que ambas cifras estiman cantidades distintas —diferencia de medianas no ajustada sobre 1.462 anuncios frente a coeficiente log-lineal ajustado sobre 28 observaciones—. El criterio `V2.statistical_tests` para `level=diploma` se lee: «Recommended for paired comparisons; not required. Reporting std-dev across trials suffices.» La técnica de remuestreo está presente y supera el mínimo; la convivencia de ambas conclusiones queda como observación de coherencia entre secciones.

— polarity: neutral · confidence: high · related: [[#C006]], [[#C061]], [[#F-V2-004]] · criteria: V2.statistical_tests.diploma

### F-V2-006 — Unidad de muestra reconvertida a anuncios, con ocho fuentes y 28 casos completos

La §71.3 (L1537) fija la unidad: «El tamaño se mide en anuncios (981 candidatas de 8 marketplaces), no en ensayos experimentales». La §59 (L1408) reporta 2.174 anuncios limpios, 1.462 usados locales, 974 autos únicos y 50 marcas; §3.1 (L2108) documenta 28 observaciones completas para el modelo hedónico y 586 para el principal. El criterio `V2.sample_size` para `level=diploma` se lee: «≥10 independent trials per configuration; ≥5 datasets/instances.» Bajo la unidad declarada, las ocho fuentes superan las cinco instancias y el número de anuncios por configuración (28 en el ajuste más restringido) supera los diez; la reconversión de «ensayos» a «anuncios» está explicitada en la propia sección. La asimetría entre 28, 586 y 1.462 observaciones se registra como característica del diseño observacional, no como ensayos repetidos.

— polarity: positive · confidence: high · related: [[#C008]], [[#C009]], [[#F-V2-002]] · criteria: V2.sample_size.diploma

### F-V2-007 — Tres recuentos de candidatas para la misma magnitud y un modelo por debajo de su propio umbral

La §71.1 (L1524–L1525) y §71.2 (L1531) usan «981 candidatas» y «584 observaciones»; §59 (L1410), §60 (L1418) y §3.1 (L2108–L2110) usan «993 candidatas» y «586 observaciones»; `modelo_muestra.csv` registra `995` candidatas y `587` observaciones con R² 0,1005. En paralelo, §3.1 (L2099) declara: «Solo se incluye un término si hay más de 30 observaciones no nulas, y el modelo exige más de 30 filas», mientras el modelo completo se reporta con 28 observaciones. El criterio `V2.sample_size` para `level=diploma` se lee: «≥10 independent trials per configuration; ≥5 datasets/instances.» El umbral numérico de nivel se cumple, pero la información de tamaño no es consistente entre las secciones que declaran los estándares y los CSV citados, y el ajuste más restringido queda por debajo de la regla de 30 filas declarada en el propio documento.

— polarity: neutral · confidence: high · related: [[#C008]], [[#C081]], [[#F-V2-006]] · criteria: V2.sample_size.diploma

### F-V2-008 — Subsección dedicada que cubre las cuatro categorías de amenaza a la validez

La §71.4 (L1541–L1548) dedica un apartado explícito a amenazas externas («solo La Habana y anuncios en línea; los precios son pedidos, no transaccionados»), de constructo («kilometraje y potencia faltan en la mayoría de los anuncios; la condición se infiere del texto»), internas («no hay asignación aleatoria; la ablación es observacional») y de conclusión estadística («el modelo completo usa 28 observaciones y ningún coeficiente alcanza p < 0,05»). El criterio `V2.threats_to_validity` para `level=diploma` se lee: «Implicit threats acknowledged in discussion.» El documento excede el mínimo: las amenazas están reconocidas en una subsección nominal y enumeradas en las cuatro categorías reservadas a niveles superiores, sin mitigaciones formales ni declaración de replicabilidad. El apartado reformula límites ya presentes en §18–§19 (L855, L860, L884) y en §4 del inventario de modelos (L2140–L2144), lo que refuerza su coherencia con el resto del informe.

— polarity: positive · confidence: high · related: [[#C013]], [[#C015]], [[#F-V2-009]] · criteria: V2.threats_to_validity.diploma

### F-V2-009 — La convención de conversión TRMI fija no aparece entre las amenazas declaradas

La §71.4 (L1543–L1546) describe las amenazas de constructo en términos de kilometraje, potencia y condición inferida del texto. La conversión monetaria se rige, en cambio, por una convención explícita: §23 (L931) y la tabla de funciones (L2067) fijan la TRMI informal de elTOQUE del 18/11/2026 en 930 CUP/USD, 1.000 CUP/EUR y 845,35 CUP/MLC, y declaran que la serie diaria es referencia histórica, no insumo del modelo. Ninguna de las cuatro viñetas de §71.4 menciona esa fijación ni su efecto sobre la comparabilidad de precios anunciados en periodos distintos. El criterio `V2.threats_to_validity` para `level=diploma` se lee: «Implicit threats acknowledged in discussion.» El reconocimiento implícito exigido está presente; la observación se limita a una convención metodológica declarada en otras secciones y ausente del apartado de amenazas.

— polarity: neutral · confidence: medium · related: [[#C010]], [[#F-V2-008]] · criteria: V2.threats_to_validity.diploma

### F-V2-010 — Protocolo reproducible descrito con semilla, comando único, datos y métricas

La §71.5 (L1550–L1554) consigna la semilla `SEED = 20261127` declarada en `run_all.py`, el comando único `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`, cuatro puntos de entrada con argumentos, dependencias «fijadas a serie menor en `requirements.txt`», la prueba de humo `python3 Auxiliares/herramientas/test_smoke_pipeline.py`, el repositorio público y las bases crudas reconstruibles desde `chunks/MANIFEST.json`. Los conjuntos y las medidas quedan nombrados en §59 (L1408: anuncios limpios, locales, importación, mediana, kilometraje, marcas, grupos, anomalías) y en §3 (L2057–L2087). El criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named)». Los tres elementos están identificables y anclados a archivos del repositorio; la semilla, el manifiesto y la prueba de humo exceden el mínimo del nivel, que no exige fijación de commit ni versión de datos.

— polarity: positive · confidence: high · related: [[#C063]], [[#C067]], [[#F-V2-011]] · criteria: V2.reproducibility_protocol.diploma

### F-V2-011 — Declaraciones de reproducción internamente dispares en semilla, licencia y contraste con CSV

La §71.5 (L1552) afirma que la semilla «se propaga a cada etapa por la variable de entorno `PROYECTO_SEED`», mientras `AUTOMATIZACION.md` (L2313) matiza que «solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas». La misma sección declara «No se ha declarado todavía una licencia de datos o código», frente al README (L1768) que consigna «Licencia: código MIT y datos derivados CC BY 4.0», y §71.15 (L1562–L1564) repite que la licencia queda pendiente. La declaración de uso de IA (§69, L1498) afirma que «Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas», mientras persisten las discrepancias de recuento y de H documentadas en [[#F-V2-004]] y [[#F-V2-007]]. El criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named)». El protocolo es describible; las tres declaraciones citadas no son mutuamente consistentes dentro del corpus.

— polarity: neutral · confidence: high · related: [[#C063]], [[#C082]], [[#C084]], [[#F-V2-010]] · criteria: V2.reproducibility_protocol.diploma


## §3 — v3-results-evidence


# V3 — Resultados frente a evidencia

Se revisaron los claims de tipo `result` y los `methodological` con contenido numérico del inventario E1 (C001–C091); los claims puramente definitorios y de contextualización bibliográfica (C092–C121) no portan evidencia numérica y quedan fuera de este corte. Criterio de lectura: **desfase del capturador** designa la diferencia entre los marcadores congelados en el texto (corrida del 27/11/2026) y los CSV regenerados el 28/11/2026 a las 11:32, con el mismo signo y sin cambio de conclusión; **divergencia real** designa sobreafirmación, contradicción interna o evidencia que no sostiene lo que el texto le atribuye, con independencia de la fecha de regeneración.

## Desfase del capturador

### F-V3-001 — Desfase del capturador: KPIs 2.174/1.483/1.462/28.201,06 frente a kpis.csv 2.177/1.486/1.465/28.201,68

El claim «**Resultado esperado:** 2.174 anuncios limpios (1.483 locales + 691 de importación), mediana local 21.000 USD» aparece en `README.md` L1653 y se repite en §59 L1408, en el storytelling L1853 y L1871, en el Cuadro 1 L1979–1980 y en `AUTOMATIZACION.md` L2364. La evidencia citada, `outputs/tables/kpis.csv` (regenerado el 28/11/2026 a las 11:32), registra `anuncios_totales=2177.0`, `anuncios_locales=1486.0`, `anuncios_usados_locales=1465.0` y `precio_medio_usd=28201.68`, frente a los marcadores congelados `<!-- kpi:anuncios_totales -->2.174`, `1.483`, `1.462` y `28.201,06`. La propia L1408 declara «corrida vigente del 27/11/2026; los valores se actualizan solos en `outputs/tables/kpis.csv`», de modo que la diferencia de tres anuncios, tres locales, tres usados y 0,62 USD en la media es desfase del capturador, no sobreestimación del fenómeno. Coinciden exactamente con el CSV la mediana 21.000 USD, el kilometraje 32.569, la antigüedad 8,1, las 50 marcas, el año mediano 2020 y los 691 de importación (`kpis_canal.csv`). La cifra de anomalías queda desfasada del mismo modo: el texto da 89 en L1408, L1855 y L2134, mientras `anomalias.csv` tiene 90 filas de datos; `infravalorados.csv` (30) y `benchmark.csv` (114) sí coinciden con el texto.

— polarity: neutral · confidence: high · related: [[#C009]], [[#C068]], [[#C079]]

### F-V3-002 — Desfase del capturador: H = 44,313 en el texto frente a 43,964 en tests.csv y comparaciones.csv

§71.3 L1537 afirma «El contraste central se cuantifica con H = 44,313 y un intervalo bootstrap de la diferencia de medianas premium−económico de 10.000 a 29.500 USD», y §3.3 L2120 registra «Resultado vigente: H = <!-- kpi:kw_h -->44,313 p = <!-- kpi:kw_p -->0,00000». `tests.csv` contiene una única fila, `Kruskal-Wallis precio por tier,43.964,0.0`, y `comparaciones.csv` registra `precio por tier de marca,1465,43.964,0.0,10000.0,29500.0,...`. La diferencia 44,313 frente a 43,964 y n = 1.462 frente a 1.465 reproduce el patrón de +3 anuncios de [[#F-V3-001]]; el rechazo de H1 con p < 0,001 se mantiene en ambas versiones. El intervalo [10.000, 29.500] y las 2.000 réplicas sí coinciden con `comparaciones.csv`. La tensión no resuelta entre ese intervalo y el coeficiente premium del OLS se trata en [[#F-V3-008]].

— polarity: neutral · confidence: high · related: [[#C001]], [[#C007]], [[#C061]], [[#F-V3-001]], [[#F-V3-008]]

### F-V3-003 — Desfase del capturador: MAE 18.188,34/16.603,28 sobre 1.462 frente a baselines.csv 18.166,45/16.584,64 sobre 1.465

§71.1 L1520–1521 cita «MAE 18.188,34 USD sobre 1.462 anuncios» para la mediana global ingenua y «MAE 16.603,28 USD sobre 1.462 anuncios» para la mediana por marca; la versión EN L1527 repite ambos valores. `outputs/tables/baselines.csv` da `mediana_global,1465,18166.45` y `mediana_por_marca,1465,16584.64`. Las diferencias son 21,89 USD y 18,64 USD (≈0,12 % y ≈0,11 %) y tres observaciones: el mismo desfase de [[#F-V3-001]] y [[#F-V3-002]], sin cambio de conclusión. `ARQUITECTURA_DATOS.md` L2172 califica estas líneas base como predictivas y no experimentales, registro que no se contradice con el CSV.

— polarity: neutral · confidence: high · related: [[#C059]], [[#F-V3-001]]

### F-V3-004 — Desfase del capturador: modelo_muestra.csv registra 995 candidatas/587 observaciones y R² 0,1005 frente a 993/586 y 0,101 del texto

§59 y §60 L1410 y L2110, y `MODELOS_Y_FUNCIONES.md` L2108, fijan «28 observaciones completas de 993 candidatas (R² = 0,274; p del F = 0,411)» y, para el modelo principal, «586 observaciones de 993 candidatas (R² = 0,101)»; L2035 repite 586. `outputs/tables/modelo_muestra.csv` registra `principal,995,587,0.1005,0.0` y `completo,995,28,0.2744,0.4114`, y `modelo_resumen.txt` confirma «No. Observations: 28» y `R-squared: 0.274`. El modelo completo coincide en los tres soportes (28 y 0,274/0,2744); en el principal, la diferencia 993→995, 586→587 y 0,101→0,1005 es desfase del capturador. La tercera pareja, 981/584 de §71.1–71.2 (L1524, L1531), no deriva de esta regeneración y se examina en [[#F-V3-006]].

— polarity: neutral · confidence: high · related: [[#C008]], [[#C060]], [[#F-V3-006]]

## Divergencias reales

### F-V3-005 — H1 «controlando por antigüedad y kilometraje» — contraste citado sin covariables

El claim «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución, controlando por antigüedad y kilometraje. Se contrasta con Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente» aparece en L30 (ES) y L172 (EN). La evidencia que el propio claim designa para el contraste es `tests.csv`, cuya única fila es «Kruskal-Wallis precio por tier,43.964,0.0», y la descripción de §3.3 (L2118–2122), que aplica el test a `brand_tier` sobre precios sin estratificar ni ajustar por `car_age` ni por `mileage_km`. La cláusula «controlando por antigüedad y kilometraje» excede lo que ese contraste demuestra: Kruskal-Wallis compara grupos independientes y no admite covariables. El rechazo con p < 0,001 sí está respaldado por `tests.csv`; el ajuste declarado, no. `modelo_depreciacion.csv` trata `car_age` (p = 0,1504) y `np.log1p(mileage_km)` (p = 0,4711) en una especificación OLS separada, no introducida en este test.

— polarity: negative · confidence: high · related: [[#C001]], [[#C007]], [[#F-V3-002]]

### F-V3-006 — Tres tamaños muestrales para el modelo principal dentro del propio corpus

§71.1 L1524–1525 habla de «981 candidatas de 8 marketplaces» y §71.2 L1531 de «la muestra pasa de 28 a 584 observaciones de 981 candidatas»; §59/§60 L1410 y L2110, y `MODELOS_Y_FUNCIONES.md` L2108, dan 993/586; `modelo_muestra.csv` da 995/587. A diferencia de los pares 993→995 y 586→587, que se explican por la regeneración de CSV [[#F-V3-004]], el par 981/584 no aparece en ningún CSV ni en ninguna otra sección del corpus y no está marcado como corrida histórica: es una inconsistencia interna entre secciones del mismo documento. La misma magnitud —número de candidatas y de observaciones del modelo principal— se reporta con tres denominadores distintos en la retirada del término `hp`.

— polarity: negative · confidence: high · related: [[#C008]], [[#C060]], [[#F-V3-004]]

### F-V3-007 — «El modelo exige más de 30 filas» frente al modelo completo de 28 observaciones

`MODELOS_Y_FUNCIONES.md` L2099 declara: «Solo se incluye un término si hay más de 30 observaciones no nulas, y el modelo exige más de 30 filas». El mismo archivo en L2108 y §59 L1410 presentan como válido el modelo completo con «28 observaciones completas», cifra confirmada por `modelo_muestra.csv` (`completo,995,28,0.2744,0.4114`) y por `modelo_resumen.txt` («No. Observations: 28»). El requisito declarado y la especificación que se reporta se contradicen en dos líneas del corpus; ninguna de las tres piezas de evidencia registra una excepción al umbral ni una justificación de por qué el modelo con 28 filas se mantiene como resultado vigente.

— polarity: negative · confidence: high · related: [[#C081]], [[#C058]], [[#F-V3-004]]

### F-V3-008 — Intervalo bootstrap premium−económico sin cruzar cero frente al coeficiente premium p = 0,8753

§71.3 L1537 cita «un intervalo bootstrap de la diferencia de medianas premium−económico de 10.000 a 29.500 USD (`comparaciones.csv`, 2.000 réplicas)», valores que coinciden con `comparaciones.csv` (`ic_bajo=10000.0`, `ic_alto=29500.0`, 2.000 réplicas). El Cuadro 5 (L2024–2035) y `modelo_depreciacion.csv` registran para `C(brand_tier)[T.premium]` un coeficiente 0,1146 con p = 0,8753 e intervalo [−1,39, 1,6193]. Ambas piezas son internas, vigentes y numéricamente correctas, pero el corpus no las reconcilia: el bootstrap de medianas excluye cero y separa premium de económico, mientras el OLS ajustado no distingue ambos tiers y §59 L1410 y L2108 afirman que «la prima premium dejó de afirmarse como cifra». La diferencia de base —medianas sin ajustar frente a coeficiente log-lineal ajustado— no se enuncia en ninguno de los tres pasajes, de modo que la afirmación de no significancia convive con un contraste que sí produce una separación.

— polarity: negative · confidence: high · related: [[#C006]], [[#C061]], [[#C079]], [[#F-V3-002]]

### F-V3-009 — «Cada cifra se contrastó contra los CSV versionados» — verificación documentada solo para el R²

§69 L1498 (y su versión EN L1500) declara «Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas; la huella queda en `reviews/`» y ofrece como único ejemplo verificable «la revisión detectó un R² citado como 0,277 que el CSV daba como 0,274 y se corrigió con marcadores»; esa corrección se confirma en `modelo_muestra.csv`, `modelo_resumen.txt` y los marcadores `<!-- kpi:modelo_r2_completo -->` (L1410, L2108, L2110). El resto de cifras introducidas con marcadores —H, MAE, tamaños de muestra, media de anuncios— conserva los valores de la corrida del 27/11/2026 aunque la propia L1408 anote que «los valores se actualizan solos en `outputs/tables/kpis.csv`». El alcance literal de «cada cifra» no se demuestra con la huella disponible: el caso del R² acredita el procedimiento para esa magnitud, no para el conjunto. Las diferencias restantes son desfase del capturador [[#F-V3-001]], [[#F-V3-002]], [[#F-V3-003]], [[#F-V3-004]]; lo que aquí se registra es el desajuste entre la afirmación de cobertura total y la cobertura efectivamente documentada.

— polarity: neutral · confidence: medium · related: [[#C084]], [[#C004]], [[#F-V3-001]], [[#F-V3-002]], [[#F-V3-003]]

### F-V3-010 — Capítulo 13 del ONEI: «permite incorporar parque automotor, matriculaciones» frente a «No hay series»

§53 L1346 afirma que el capítulo 13 (Transporte y Seguridad Vial) «permite incorporar parque automotor, matriculaciones y accidentes con series oficiales 2014–2025, hoy ausentes del análisis». §56 L1380, que cita el mismo `series_oficiales.csv`, concluye «No hay series de parque automotor ni de matriculaciones, por lo que esa laguna signalada en `NECESIDADES.md` no se resuelve con los anuarios; la corrección quedó registrada». `Data/fuentes-oficiales/ONEI/series_oficiales.csv` contiene dos series, `pasajeros_millones` (2014–2025, con secundario de ómnibus) y `accidentes` (2021–2025, con secundario de fallecidos), y ninguna de parque ni de matriculaciones: la evidencia citada sostiene la segunda afirmación y contradice directamente la primera. Los Cuadros 3 y 4 (L1999–2020) respaldan únicamente pasajeros y seguridad vial, verificados en [[#F-V3-020]].

— polarity: negative · confidence: high · related: [[#C012]], [[#C049]], [[#F-V3-020]]

### F-V3-011 — Overpass: «no hay datos geográficos útiles» frente a 137 gasolineras devueltas

§36 L1114 sostiene «Overpass/OSM fue consultado dos veces; no devuelve `shop=car`, `shop=car_repair` ni `charging_station` etiquetados en Cuba, así que no hay datos geográficos útiles de ahí». §41 L1183 documenta «Overpass/OSM devolvió 137 gasolineras en La Habana con coordenadas, marca, dirección y tipos de combustible» y L1185 la creación de `Data/mapas/gasolineras.csv` con 137 filas. Las etiquetas ausentes en L1114 (talleres y puntos de carga) no son las mismas que L1183 sí devuelve (gasolineras), pero el texto no formula esa salvedad y niega utilidad a una fuente de la que él mismo extrajo 137 puntos georreferenciados. El inventario de artefactos (E3) confirma la existencia de `Data/mapas/mapa_elementos.sqlite`, con 131 gasolineras en el «estado final» de L1206; esa última cifra se presenta explícitamente como estado final, no como corrección silenciosa de las 137.

— polarity: negative · confidence: medium · related: [[#C033]], [[#C038]], [[#C040]]

### F-V3-012 — Ancho de banda: 5–10/50–90 MB por mes frente a ~2–3/~56–100 MB

§65 L1462 estima «5–10 MB/mes si no hay cambios y 50–90 MB/mes con novedades» para el conjunto de cinco timers `precio-*`. `AUTOMATIZACION.md` §6b L2382, en la fila «**Total estimado**» de la tabla de ancho de banda de los jobs, da «**~2–3 MB/mes**» y «**~56–100 MB/mes**». Las dos estimaciones se refieren al mismo agregado de jobs, difieren en ambos extremos —el escenario sin novedades baja a menos de la mitad y el de novedades sube— y el corpus no registra un cambio de medición ni una fecha que las separe. La comparación «antes/después» que el documento usa como respaldo no queda fijada a un único valor.

— polarity: negative · confidence: high · related: [[#C064]], [[#C071]]

### F-V3-013 — Semilla: «se propaga a cada etapa» frente a «solo la consume 03c_comparaciones.py»

§71.5 L1552 declara «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga a cada etapa por la variable de entorno `PROYECTO_SEED`; antes se declaraba sin efecto». `AUTOMATIZACION.md` L2313 reproduce la declaración y añade «solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas». La afirmación de propagación a cada etapa y la de consumo exclusivo por un solo script son incompatibles tal como están redactadas; la segunda restringe el efecto observable de la semilla al mismo contraste bootstrap que produce el intervalo de [[#F-V3-008]].

— polarity: negative · confidence: high · related: [[#C063]], [[#C061]], [[#F-V3-008]]

### F-V3-014 — Panel: seis gráficos Plotly copiados y enlazados frente a un único HTML de 107 KB

§61 L1428 describe el panel vigente: «los seis gráficos Plotly se copian a `docs/graficos/` y se enlazan desde el apéndice». `AUTOMATIZACION.md` L2317 describe «un único `Data/dashboard.html`» de «107 KB sin peticiones externas» y sitúa los 6 HTML de Plotly (168 KB) más ~4,5 MB de JavaScript remoto en la versión anterior; §71.5 L1552 resume «El panel vigente es `Data/dashboard.html`». El inventario de artefactos (E3) confirma 109.887 B en `Data/dashboard.html` y `docs/dashboard.html`, y la existencia de los seis HTML en `outputs/charts/` y `docs/graficos/`: los gráficos siguen presentes como apoyos del apéndice, pero la caracterización de L1428 los trata como parte de la dependencia del panel, en tensión con la afirmación de autocontención de L2317 y L1552.

— polarity: negative · confidence: medium · related: [[#C003]], [[#C054]], [[#C065]]

### F-V3-015 — Licencia: «pendiente de declaración» frente a MIT/CC BY 4.0

§71.5 L1552 («No se ha declarado todavía una licencia de datos o código») y su versión EN L1564 («a license is still pending») conviven con `README.md` L1768: «Licencia: código MIT y datos derivados CC BY 4.0; las fuentes de terceros se rigen por sus propias condiciones». El inventario de artefactos (E3) registra un archivo `LICENSE` en la raíz del repositorio, de modo que la declaración del README tiene respaldo material. La afirmación de que no hay licencia declarada no distingue entre licencia del proyecto y régimen de fuentes de terceros, y aparece en dos secciones del mismo bloque final sin esa salvedad.

— polarity: negative · confidence: high · related: [[#C082]]

### F-V3-016 — Prima premium de +21 % en §44 sin la retractación que sí recibe la depreciación

§44 L1235 enumera «las primas premium de +21 %, los descuentos del −22 % para tier medio, 30 infravalorados, 66 anomalías» y matiza solo la primera magnitud de la lista: «la depreciación de −5,43 % anual obtenida en la primera corrida (p < 0,001; §34), cifra que la corrida vigente ya no sostiene, junto con las primas premium de +21 %». La construcción deja sin retractación explícita la prima de +21 %, que queda dentro del grupo de hallazgos presentados. §34 L1085, marcado como primera corrida, da «primas de +21 % para premium y −22 % para tier medio frente al desconocido». La evidencia vigente (`modelo_depreciacion.csv`, `C(brand_tier)[T.premium] = 0,1146`, p = 0,8753; L1410 y L2029–2035) no sostiene esa prima, y §59 L1410 lo declara. El lector que sigue el hilo narrativo encuentra, por tanto, la cifra de +21 % todavía vigente en L1235, con la salvedad aplicada solo a la pendiente anual.

— polarity: negative · confidence: medium · related: [[#C006]], [[#C005]], [[#C076]], [[#F-V3-008]]

## Evidencia que sí sostiene el claim

### F-V3-017 — Corrección del R² a 0,274: ejemplo de claim con evidencia verificable y marcadores

El pasaje de §69 L1498 sobre la corrección del R² —«0,277 que el CSV daba como 0,274 y se corrigió con marcadores»— se sostiene en tres piezas independientes: `modelo_muestra.csv` (`completo,995,28,0.2744,0.4114`), `modelo_resumen.txt` (`R-squared: 0.274`, `No. Observations: 28`) y los marcadores `<!-- kpi:modelo_r2_completo -->` en L1410, L2108 y L2110. Es el único caso del corpus en que una discrepancia detectada se documenta con su valor previo, su valor corregido y su localización en el CSV, sin sobreestimar la precisión: 0,274 en el texto frente a 0,2744 en el CSV y en el resumen.

— polarity: positive · confidence: high · related: [[#C004]], [[#C084]], [[#F-V3-009]]

### F-V3-018 — Depreciación y prima no significativas: afirmación acotada a la evidencia del modelo completo

§59 L1410 («el modelo actual no encuentra una pendiente anual significativa tras corregir el kilometraje, y la prima premium dejó de afirmarse como cifra») y `MODELOS_Y_FUNCIONES.md` L2108 («no permite afirmar una tasa de depreciación anual ni una prima premium con esta muestra transversal») usan lenguaje de no detección, no de efecto cero. `modelo_depreciacion.csv` respalda esa formulación: `car_age` con coeficiente −0,0632, p = 0,1504 e intervalo [−0,1514, 0,0250]; premium con coeficiente 0,1146 y p = 0,8753; `hp` con p = 0,1403; y el p mínimo del modelo es 0,0941 en `C(brand_tier)[T.medio]`. El storytelling L1855 mantiene el mismo registro («la depreciación ya no se presenta como una cifra única»). La tensión con el intervalo bootstrap se registra en [[#F-V3-008]], pero no invalida el uso cauteloso de los coeficientes.

— polarity: positive · confidence: high · related: [[#C005]], [[#C006]], [[#C079]], [[#F-V3-008]]

### F-V3-019 — VIF 1,12–1,40: coincide con vif.csv y sostiene la interpretación de los coeficientes

§60 L1418 y `MODELOS_Y_FUNCIONES.md` L2116 afirman «VIF 1,12–1,40» y «Valores cercanos a 1 (los actuales van de 1,12 a 1,40) indican que los regresores no se explican entre sí». `outputs/tables/vif.csv` contiene cinco filas —`hp,1.12`, `price_usd,1.16`, `condition_score,1.14`, `car_age,1.38`, `mileage_km,1.4`— que reproducen exactamente el mínimo y el máximo citados. La conclusión de que la falta de significancia «no se atribuye a colinealidad» queda dentro de lo que ese CSV permite afirmar; el rango se mantiene estable frente a la regeneración de tablas del 28/11.

— polarity: positive · confidence: high · related: [[#C058]], [[#C081]]

### F-V3-020 — Cuadros 3 y 4: series del ONEI verificadas contra series_oficiales.csv

Los Cuadros 3 y 4 (L1999–2020) y §56 L1380 citan «781,1 M en 2025», «324,0 M en ómnibus», «7.552 accidentes y 751 fallecidos en 2025» y «9,9 fallecidos por cada 100 accidentes en 2025». `Data/fuentes-oficiales/ONEI/series_oficiales.csv` registra `pasajeros_millones,2025,781.088,324.0` y `accidentes,2025,7552,751`; 751/7.552 = 9,94 % y 781,088 frente a 1.899,922 en 2019 supone −58,9 %, coherente con el «−59 % entre 2019 y 2025» de L1380 y L2237. Las cifras y su redondeo están dentro de lo que la evidencia citada sostiene; la contradicción sobre el parque automotor se registra por separado en [[#F-V3-010]].

— polarity: positive · confidence: high · related: [[#C012]], [[#C076]], [[#F-V3-010]]


## §4 — v4-novelty


# V4 — Novedad (calibrada por nivel)

## Resumen

- Se verifican los dos claims etiquetados `novelty` de E1 (C002, C003) contra el inventario de 41 entradas de E2 y los bloques del documento cacheado.
- El diferenciador de C002 está nombrado en tres puntos y contrastado brevemente con cuatro obras próximas en §71.6; el alcance es local y no hay reclamo de método nuevo.
- C003 enuncia entregables sin reclamo de precedencia; E2 no registra obra que los reivindique como aporte propio y el mapa está degradado (0 consultas).

### F-V4-001 — Novedad de procedencia y normalización sostenida y contrastada con cuatro obras próximas

El claim C002 reza «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (§Resumen ES, línea 27; §Abstract EN, línea 169: «News: provenance and normalisation are treated as an audit object; sample loss from missing variables is reported as a finding»). El diferenciador se nombra además en README línea 1758: «el diferenciador declarado es de procedencia y normalización sobre datos cubanos, no de método». El párrafo comparativo está en §71.6 (línea 1558), con cuatro contrastes de una frase cada uno contra los trabajos más cercanos del mapa: [P014] Gegić, E.; Isaković, B.; Keco, D.; Mašetić, Z.; Kevrić, J. (2019), *Car Price Prediction using Machine Learning Techniques*, TEM Journal (DOI 10.18421/tem81-16), « predicen precios con aprendizaje automático sobre catálogos estructurados; aquí las variables se extraen de anuncios en lenguaje libre, así que el aporte es de procedencia y normalización, no de algoritmo»; [P026] Muça, M.; Bani, K.; Alla, A. (2026), *A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning*, IJACSA (DOI 10.14569/ijacsa.2026.0170845), « integran datos públicos albaneses por scraping; en este trabajo el énfasis está en la conversión con TRMI fechada y en auditar la procedencia»; [P009] Du, Z.; Yang, Z.; Zhang, Y.; Li, S.; Liu, Y. (2026), *Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices*, Advances in Economics, Management and Political Sciences (DOI 10.54254/2754-1169/2026.38524), « modelan depreciación no lineal y heterogeneidad de marca con evaluación fuera de muestra; este informe no estima una tasa anual y reporta la pérdida de muestra como hallazgo»; y [P029] Vidal Alejandro, P.; Muñiz-Cuza, C. E.; Calas Torres, A. (2024), *Using AI in the informal currency market: evidence from Cuba*, Applied Economics (DOI 10.1080/00036846.2024.2416091), « estudian el mercado informal de divisas en Cuba; aquí esa tasa es una convención de conversión fechada, no el objeto de estudio».

Los cuatro están citados y contrastados, no solo listados: E2 registra `Cited in document: yes` para los cuatro (P009/P014/P026/P029) y el cotejo local los localiza en §71.14 (líneas 1578, 1583, 1595, 1598), en la lista del README (1725, 1730, 1742, 1745) y en §71.6 (1558). El criterio `V4.differentiation_from_prior_art.diploma` se lee: «Differentiator named at least once in the document, even informally»; aquí aparece tres veces. El criterio `V4.prior_art_engagement.diploma` pide «Closest prior works cited and briefly contrasted»: los cuatro vecinos más próximos reciben un contraste explícito en un solo párrafo. El criterio `V4.scope_of_novelty_claim.diploma` admite «Local novelty acceptable ("first integration of X+Y in this context", "first application to Z")»; la declaración se autolimita a datos cubanos, anuncios en lenguaje libre y TRMI fechada, y descarta novedad algorítmica («no de algoritmo», «no de método»), de modo que no aparece solapamiento ni sobreclamación frente al inventario de E2. La cabecera de E2 marca `degraded: true` con 0 consultas, por lo que la confirmación queda acotada a las 41 referencias del documento y no equivale a una búsqueda externa fresca.

— polarity: positive · confidence: high · related: [[#C002]], [[#P009]], [[#P014]], [[#P026]], [[#P029]] · criteria: V4.differentiation_from_prior_art.diploma, V4.scope_of_novelty_claim.diploma, V4.prior_art_engagement.diploma

### F-V4-002 — Contribuciones (C003): inventario de entregables sin reclamo de precedencia

El claim C003 «**Contribuciones:** base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 13 artefactos» aparece en §Resumen (línea 28), §Abstract (línea 170: «Contributions: a reproducible compact database, a self-contained interactive dashboard, a timer-driven pipeline and an audit trail with 13 artifacts»), §69 (1498) y README (1768). El inventario de E2 no contiene ninguna entrada que reivindique esos cuatro artefactos como aporte propio; el vecino temático más cercano, [P026] Muça, Bani y Alla (2026), se contrasta en §71.6 por la conversión con TRMI fechada y la auditoría de procedencia, no por el panel, los timers ni los 13 artefactos. El enunciado no emplea «primero», «novedoso» ni «método nuevo»: bajo `V4.scope_of_novelty_claim.diploma` se trata de un alcance local y descriptivo, sin originalidad contradicha por el mapa.

La descripción del panel diverge entre §61 (línea 1428, `Data/dashboard.html` más seis gráficos Plotly) y `AUTOMATIZACION.md` (2317, un único archivo de 107 KB), tensión ya registrada en las notas de C003 y sin incidencia en el juicio de novedad: el diferenciador del documento se declara en C002 y se contrasta en §71.6, mientras C003 enumera verificaciones internas de los entregables. Bajo `V4.differentiation_from_prior_art.diploma`, el diferenciador queda nombrado en el documento mediante C002; bajo `V4.prior_art_engagement.diploma`, los cuatro trabajos próximos están citados y brevemente contrastados en el mismo párrafo, sin que el nivel diploma exija contraste adicional para cada artefacto.

— polarity: neutral · confidence: high · related: [[#C003]], [[#C002]], [[#F-V4-001]], [[#P026]] · criteria: V4.scope_of_novelty_claim.diploma, V4.differentiation_from_prior_art.diploma


## §5 — v5-state-of-the-art


# V5 — Estado del arte (nivel diploma)

Unidad auditada: el corpus cacheado de 10 archivos (2.584 líneas). Mapa de entrada: `reviews/corpus-diploma-2026-11-28.e2-literature.md`, con `degraded: true` y 0 consultas. Se aplican solo las filas `diploma` de `level-criteria.md` V5: clúster principal de 10–25 obras, ≥30 % de citas de los últimos cinco años, una fuente por afirmación load-bearing y las tres obras más citadas del clúster. Los recuentos describen el inventario del documento, no un cotejo bibliográfico externo.

### F-V5-001 — Mapa de entrada degradado: cobertura y recencia medidas sobre el inventario interno

El mapa E2 declara `degraded: true` con 0 consultas frente al objetivo `Standard` de 25 (frontmatter, líneas 1–13; §Alcance y método, líneas 29–40). Las 41 entradas se construyeron desde la bibliografía del propio documento y el apartado «Likely missing important works» (líneas 749–759) deja la cobertura externa como «no verificable». Los recuentos de esta pasada se aplican, por tanto, a las 41 obras que el documento declara, sin incorporaciones de búsqueda nueva ni lectura de texto completo. El criterio `V5.coverage_breadth.diploma` se lee en `level-criteria.md` línea 118: «The main cluster of work surrounding the thesis topic is covered (10–25 papers)».

— polarity: neutral · confidence: high · related: [] · criteria: V5.coverage_breadth.diploma

### F-V5-002 — Clúster principal completo en inventario: 12 de 12 obras, 41 en la bibliografía

El clúster principal del tema en el mapa E2 es «Modelos de precio, regresión y aprendizaje automático» (P009–P020, 12 obras; §Clusters, líneas 152–155). Las entradas [9]–[20] (§71.14, líneas 1578–1589) cubren 12 de 12, y la bibliografía del documento suma 41 (§70, línea 1506; README §Documentación, línea 1716). El rango del criterio `V5.coverage_breadth.diploma` es de 10 a 25 obras: el inventario del clúster principal (12) cae dentro de la banda y el de la bibliografía (41) la supera. La novedad declarada se sitúa en §18 (líneas 843–862) y en §71.6 (línea 1558).

— polarity: positive · confidence: high · related: [[#P009]], [[#P020]] · criteria: V5.coverage_breadth.diploma

### F-V5-003 — Cobertura efectiva en el cuerpo: 2 de 12 obras del clúster principal, 8 de 41 en total

El peso en el cuerpo es menor que el inventario: solo 8 de 41 entradas tienen mención nominal fuera del catálogo §71.14 ([1], [9], [14], [26], [29], [39], [40], [41]; E2 §Verificación de coherencia de las 41 referencias, líneas 638–680), de modo que 33 de 41 (80,5 %) figuran únicamente en el catálogo o en una tabla que las enumera. En el clúster principal, 2 de 12 sostienen argumento: [9] y [14] en §71.6 (línea 1558). La tercera marca positiva, [18], es circular según E2-03 (líneas 697–701): «Madhusudhanan» aparece solo en el catálogo que clasifica a las 41 obras. El contraste entre 12 de 12 en bibliografía y 2 de 12 en cuerpo mide la cobertura efectiva frente al umbral de 10–25 obras de `V5.coverage_breadth.diploma`.

— polarity: negative · confidence: medium · related: [[#C002]], [[#P018]] · criteria: V5.coverage_breadth.diploma

### F-V5-004 — Recencia: 18 de 41 referencias (43,9 %) de 2022–2026, por encima del 30 % de diploma

La distribución de años del E2 (§Recency distribution, líneas 599–614) registra 6 entradas de 2026, 1 de 2025, 6 de 2024, 4 de 2023 y 1 de 2022: 18 de 41 (43,9 %) en los últimos cinco años si la ventana se cuenta de 2022 a 2026. Incluyendo las dos entradas de 2021 ([16] y [20]) el cómputo es 20 de 41 (48,8 %). Ambas cifras superan el «At least 30% of citations from the last 5 years» de `V5.recency.diploma` (`level-criteria.md`, línea 127). Entre las obras con mención nominal en el cuerpo, 3 de 5 fechadas son de 2022 o posteriores ([9] 2026, [26] 2026, [29] 2024; §71.6, línea 1558); las otras dos son [1] (1970) y [14] (2019).

— polarity: positive · confidence: high · related: [[#P009]], [[#P026]], [[#P029]] · criteria: V5.recency.diploma

### F-V5-005 — Una fuente por afirmación load-bearing en el posicionamiento de §71.6

El §71.6 (líneas 1556–1558) contiene cuatro afirmaciones de posicionamiento, cada una con una fuente nominal: Gegić y otros [14] para la predicción sobre catálogos estructurados, Muça, Bani y Alla [26] para la integración de datos públicos por scraping, Du y otros [9] para la depreciación no lineal y la heterogeneidad de marca, y Vidal Alejandro y otros [29] para el mercado informal de divisas. C002 (E1, líneas 34–44) registra esas cuatro obras como evidencia externa de la afirmación load-bearing sobre la novedad. El marco teórico nombra a Akerlof [1] en §19 (línea 870). El criterio `V5.citation_weight.diploma` (`level-criteria.md`, línea 136) se lee: «Load-bearing claims must cite at least one source per claim»; en esos puntos hay una fuente por afirmación, con el autor nominal en el texto en §71.6.

— polarity: positive · confidence: high · related: [[#C002]] · criteria: V5.citation_weight.diploma

### F-V5-006 — Peso decorativo en 33 de 41 entradas y criterio no declarado para «los más próximos»

Nueve entradas del clúster principal ([10], [11], [12], [13], [15], [16], [17], [19] y [20]) figuran en §71.14 (líneas 1579–1589) sin mención nominal en el cuerpo. La lista de «los más próximos» del README (línea 1716) nombra [1], [9], [12], [14], [26] y [29]; [12] tiene flag «Citada: no» en el corpus (E2, línea 651), mientras [18], con flag «sí», queda fuera, sin que se declare la regla de selección (E2-08, líneas 726–729). En los archivos vivos del 28/11 [12] pasa a ser nombrado en §71.6 (E2-04, líneas 702–706); esa diferencia es posterior al cacheo y queda fuera de la unidad auditada, que es el corpus.

— polarity: negative · confidence: medium · related: [[#P012]], [[#P018]] · criteria: V5.citation_weight.diploma

### F-V5-007 — Top-3 por citas declaradas: presentes en bibliografía, sin verificación externa y sin peso en el cuerpo

Los únicos conteos de citas declarados entre las 41 entradas son [19] Pal 2017 (96), [18] Madhusudhanan 2024 (13) y [20] Arefin 2021 (9), las tres del clúster principal (E2, líneas 271–315). E2-05 (líneas 707–712) los marca como no verificables y contradictorios con el mapa de origen, que los registraba `unknown` (Semantic Scholar 403). Las tres obras están presentes en la bibliografía, pero ninguna sostiene una afirmación en el cuerpo: [19] y [20] tienen flag «no» y [18] es el flag circular de E2-03. El apartado «Likely missing important works» (líneas 749–759) no identifica títulos ausentes respecto del mapa de origen y declara la cobertura externa no verificable. Bajo `V5.missing_important_work.diploma` («Tolerable to miss minor recent works; the top-3 most-cited of the cluster expected», línea 145), el cotejo de ausencias queda sin resolver con la evidencia disponible.

— polarity: neutral · confidence: low · related: [[#P018]], [[#P019]], [[#P020]] · criteria: V5.missing_important_work.diploma

### F-V5-008 — Clústeres vecinos presentes en inventario pero casi ausentes del cuerpo; no exigibles en diploma

Los clústeres adyacentes están representados en inventario y casi ausentes del argumento: Cluster 1 (asimetría de información, P001–P008) tiene 1 de 8 menciones ([1], en §19 línea 870); Cluster 3 (ética, legalidad y procedencia, P021–P028) 1 de 8 ([26], en §71.6); Cluster 5 (señales de precio en marketplaces, P036–P038) 0 de 3. El criterio `V5.coverage_breadth.diploma` se limita al clúster principal de 10–25 obras y no exige cobertura de clústeres adyacentes ni de frontera, de modo que esta distribución se registra como descriptiva y no como incumplimiento del nivel auditado.

— polarity: neutral · confidence: high · related: [[#P001]], [[#P026]], [[#P036]] · criteria: V5.coverage_breadth.diploma


## §6 — v6-reproducibility


# V6 — Reproducibilidad

Alcance: se evaluaron los 10 bloques `# ARCHIVO:` del corpus unificado (L1–2584) contra **únicamente las filas `diploma`** de `level-criteria.md`: `V6.documentation.diploma`, `V6.environment.diploma`, `V6.determinism.diploma`, `V6.entry_points.diploma` y `V6.data_availability.diploma`. Se leyó íntegramente `reviews/corpus-diploma-2026-11-28.e3-artifacts.md` y se contrastaron las rutas citadas con el checkout `/home/thony70807/Proyectos/El precio de moverse en Cuba`. Las referencias `L…` son del texto cacheado. No se aplican los criterios `master`, `phd` ni `paper` (p. ej. pin.patch, lockfile, consistencia semilla código↔documento, url/licencia de datos, `V6.tests`, que a nivel diploma no se exige).

## Hallazgos

### F-V6-001 — README nombra el proyecto y declara cómo ejecutar el experimento principal

El bloque `README.md` (L1619–1774) abre con «# El precio de moverse en Cuba» (L1621) y ubica el repositorio en `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba` (L1625). La sección «Quickstart» (L1635–1653) da tres comandos ejecutables desde la carpeta del proyecto: `python3 -m venv Auxiliares/.venv-py` (L1640), `Auxiliares/.venv-py/bin/pip install -r requirements.txt` (L1641) y `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py` (L1642), seguidos de las etapas esperadas `INGESTA`, `LIMPIEZA`, `EDA`, `STATS` y `BENCHMARK` (L1645) y de las tres salidas que se actualizan (L1647–1651). El criterio `V6.documentation.diploma` se lee: «README naming the project + how to run the main experiment»; ambos elementos están presentes en el bloque auditado. `E3 §Documentation` registra `README.md` con ~116 líneas y verificado en disco. La mención a `Auxiliares/.venv` de §6 (L90, L232) pertenece a otro bloque y `E3 §Missing artifacts` la marca como retirada; la instrucción de ejecución del README emplea `.venv-py`, que `E3 §Environment` confirma presente.

— polarity: positive · confidence: high · related: [[#C021]] · criteria: V6.documentation.diploma

### F-V6-002 — Archivo de dependencias presente e invocado en la secuencia de instalación

El Quickstart instala explícitamente desde `requirements.txt` (L1641) y la «Estructura» lo lista en la raíz junto a `README.md` e `INFORME_TECNICO.md` (L1659). El §71.5 añade: «Las dependencias están fijadas a serie menor en `requirements.txt`» (L1552). `E3 §Environment` confirma `requirements.txt` presente (356 B, 12 dependencias activas con operador `~=`) y `E3 §Code-to-document mapping` empareja «README / quickstart» con `README.md` y `requirements.txt`. El criterio `V6.environment.diploma` exige «Dependencies file present (requirements.txt / pyproject.toml / environment.yml) even if loosely versioned»; el archivo existe y el documento declara su uso, sin que se requiera aquí lockfile, `pyproject.toml` ni fijado completo.

— polarity: positive · confidence: high · related: [[#C021]] · criteria: V6.environment.diploma

### F-V6-003 — Semilla mencionada en el documento en dos bloques distintos

El §71.5 «Protocolo, semillas y reproducción» declara: «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga a cada etapa por la variable de entorno `PROYECTO_SEED`; antes se declaraba sin efecto» (L1550–1552), y su versión en inglés afirma «The seed is declared and propagated to every stage» (L1554). `Data/AUTOMATIZACION.md` la repite: «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga por la variable `PROYECTO_SEED`; solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas» (L2313). El criterio `V6.determinism.diploma` pide solo «Seeds mentioned in document; presence in code optional»; la semilla aparece con valor numérico y nombre de variable en dos bloques del corpus. La expresión «se propaga a cada etapa» (L1552) y «solo el bootstrap … la consume» (L2313) difieren en alcance, y el término «semillas» en L1366 designa las URLs semilla de los marketplaces, no la semilla aleatoria; ninguna de las dos cosas afecta al requisito diploma de mención documental.

— polarity: positive · confidence: high · related: [[#C063]] · criteria: V6.determinism.diploma

### F-V6-004 — Punto de entrada identifiable desde el README y desde el §71.5

El tercer comando del Quickstart invoca `Data/analisis_rentabilidad/scripts/run_all.py` (L1642) y el §71.5 lo nombra como «Comando único: `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`» (L1552), añadiendo otros puntos de entrada: `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --tablas ...`, `db_chunks.py split|verify|assemble` y `generar_sitio_mkdocs.py` (L1552). El README también documenta `db_chunks.py verify` y `assemble` (L1695–1700) y las tres invocaciones de `generar_sitio_mkdocs.py` / `mkdocs build` / `mkdocs serve` (L1706–1710). `E3 §Entry points` inventaría nueve scripts con sus argumentos. El criterio `V6.entry_points.diploma` exige «At least one entry-point script identifiable from documentation or filename»; `run_all.py` cumple por documento y por nombre de archivo.

— polarity: positive · confidence: high · related: [[#C030]] · criteria: V6.entry_points.diploma

### F-V6-005 — Conjuntos de datos nombrados con su fuente en la tabla «Fuentes de datos»

La sección «Fuentes de datos» del README (L1674–1684) nombra cinco grupos con su procedencia: «Marketplaces | Autocubana, iTENCEL, Cogetucarro, Cubisima, Timbirichi, Carros.com, Apululu, VentaCuba | 2.232 anuncios» (L1678), «Concesionarios | BDC One, Dongfeng, Changan, Chinautos, MCV, Finauto, ATR Export y otros | 256 vehículos» (L1679), Revolico («`autos` (tabla canónica)», L1680), «Referencias externas | Repos ICD, AutosxCuba, Mercado-automotriz y otros» (L1681) y «Oficiales | ONEI, Gaceta Oficial 65/2026, BCC, elTOQUE» (L1682), con la TRMI de elTOQUE fechada el 18/11/2026 (L1684). El corpus añade las rutas de los anuarios «los 12 anuarios del ONEI (2014–2025)» (L1632, L1664) y la reconstrucción de las SQLite desde `Data/Revolico/chunks/MANIFEST.json` (L1692, L1695–1699). `E3 §Datasets` recoge nueve conjuntos con columna «Source» (Revolico, 8 marketplaces, 11 concesionarios, ONEI 2014–2025, TRMI elTOQUE, Parquet compacto, referencias externas, mapa unificado y circuitos). El criterio `V6.data_availability.diploma` se limita a «Datasets named with source»; la tabla L1676–1682 nombra conjuntos y fuentes, sin que se exijan aquí URL, versión pinneada ni licencia.

— polarity: positive · confidence: high · related: [[#C049]], [[#C051]] · criteria: V6.data_availability.diploma

## Resumen

- Cinco hallazgos positivos, uno por cada fila `diploma` aplicada: README con ejecución, `requirements.txt`, semilla en el documento, `run_all.py` como punto de entrada y datasets con fuente.
- Ningún hallazgo negativo dentro de este alcance: las ausencias registradas en `E3 §Missing artifacts` (`Auxiliares/.venv`, `marcas_cuba.md`, `revolico-aviso.py`, `.bak-20261123`, paquete `DICCIONARIO`/`LIMITACIONES`/`LATEST.json`) corresponden a criterios de nivel superior o a otras dimensiones, no a los cinco requisitos diploma.
- Los únicos matices observados son internos al corpus —`.venv` retirado frente a `.venv-py` vigente (L90/L232 vs L1640) y alcance distinto de la propagación de la semilla (L1552 vs L2313)— y no alteran el cumplimiento del nivel diploma.


## §7 — v7-writing


# V7 — Writing and AI patterns (findings)

Corpus: 10 bloques `# ARCHIVO:` unificados, 2.584 líneas (referencias `L…`). Se describe la prosa y su densidad de patrones; no se emite juicio de autoría. La dimensión de densidad es universal (sin calibración por nivel); el umbral de licenciatura se aplica solo a la declaración de IA, según lo pedido. Se distingue el registro de bitácora (§14–68 del informe), el registro narrativo (storytelling) y el registro de referencia técnica (modelos, arquitectura, automatización).

### F-V7-001 — Romero Don't 2: la negación fórmula «no X, sino Y» se concentra en el storytelling

En el bloque del storytelling (L1777–2052) hay 14 «no es», 4 «sino», 2 «no solo» y 6 «ya no»; en el corpus completo, 25 «no es» y 5 «no solo». Una parte hace trabajo real: L1831 «el tipo de cambio oficial no es el que se usa en la calle: la referencia real es la tasa informal», L1855 y L1873 usan «ya no» para registrar una revisión epistemica genuina (la prima premium y la curva única dejaron de sostenerse). Otra parte es decorativa y se repetiría sin pérdida de información: L1799 «la distancia no es el problema; la imprevisibilidad lo es», L1819 «no es una decisión simple. Es una decisión financiera», L1873 «el dato más fuerte ya no es una curva única, sino una división», L1906 «la energía no es un dato menor: es parte del costo de propiedad», L1927 «El mapa no es un adorno: es la vista desde la que se decide…», L1953 «es el destino, no una promesa ya cumplida». El tic se derrama al registro técnico: L2061 «no "descubren" nada: hacen que los valores sean comparables», L2170 «no es "comprar un motor más rápido", sino cambiar la complejidad», L2262 «la causa del abandono no es calidad, sino tres piezas ausentes», L2384 «es un radar de novedades, no una serie histórica». La lista de prohibiciones de L2140–2144 («No se usa… No se imputan… No se afirma…») sí es delimitación metodológica, no relleno.

— polarity: descriptivo (fricción con la claridad en el registro académico) · confidence: high · related: [[#F-V7-002]], [[#F-V7-005]]

### F-V7-002 — Romero Don't 8: el cierre repite la tesis que el ejemplo ya había mostrado

El storytelling remata cuatro secciones con una glosa explícita: L1877 «Encontramos un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar», L1913 «Cruzar estas cuatro capas convierte un catálogo de anuncios en inteligencia de mercado», L1941 «El diseño está listo para crecer igual que crezcan los datos» y L1959–1963 el bookquote «Empezamos hablando de esperar el ómnibus… ¿Cuánto cuesta realmente moverse en Cuba?». Hay glosas internas del mismo tipo en L1801 («esa fue la ecuación: esperar, adaptarse, llegar tarde»), L1859 («Este proyecto nace para juntarlas»), L1887 («un BMW viejo y un Lada viejo… no cuentan la misma historia») y L1889 («la diferencia termina sintiéndose en la reventa»). El dispositivo es deliberado —§59 (L1410) y §63 (L1444) lo documentan como CTA de retorno y gancho—, por lo que en el storytelling es convención de género; en cambio, migrado al registro técnico (L2138 «y por eso el análisis es honesto», L2262, L2384) funciona como subrayado redundante después de una tabla o una medición ya presentada.

— polarity: descriptivo · confidence: high · related: [[#F-V7-001]], [[#F-V7-007]]

### F-V7-003 — Romero Don't 3: triadas con tercer elemento de cola larga

Apariciones medibles, no dominantes. L1799: «flotas envejecidas, frecuencias irregulares, largas colas y trayectos que se vuelven inciertos cuando escasea el combustible o cuando un vehículo sale del servicio para mantenimiento». L1817: «llegar al trabajo, llevar a los niños a la escuela, trasladar mercancías o aprovechar una oportunidad de negocio sin depender de un horario ajeno». L1845: cuatro distribuidores seguidos de la cláusula «aunque no siempre con direcciones públicas verificables». L1851 encadena oficios y remata con «frente a una moneda que se mueve todos los días». En el registro técnico, L2491: «curl_cffi…, patchright… y FlareSolverr (…) para páginas como Cybo que devuelven 403 o verificación de seguridad»; L2427–2431 y L1937 muestran la misma cola. No se cuentan aquí las enumeraciones legítimas de datos: los siete requerimientos de L839, los nueve bloques de L890–900, las tablas de KPIs y las listas de archivos, que son inventarios y no triadas retóricas.

— polarity: descriptivo · confidence: medium-high · related: [[#F-V7-004]]

### F-V7-004 — Romero Don't 4 / Don't 5: adjetivos sin ancla y abstracciones con aterrizaje desigual

Adjetivos sin ancla numérica: «Datos reales del mercado» (L1783), «márgenes estrechos», «largas colas» (L1799), «proporción incómoda» (L1869), «más visible y cambia más rápido» (L1813), «red desigual» (L1845), «dato más fuerte» (L1873), «parte común del paisaje urbano» (L1807), «prueba sólida» (L2237). El contraste está a un párrafo de distancia: L1803 da «781 millones» y «un 59 % menos», L1853 da «974 autos», «2.174 anuncios» y «21.000 USD»; cuando el adjetivo va acompañado de esas cifras no es un tic. En abstracción (Don't 4), «infraestructura doméstica» (L1785, L1817), «ecosistema» (L1851) e «inteligencia de mercado» (L1913) operan como sustantivos-concepto; los dos primeros se aterrizan de inmediato con ejemplos (llegar al trabajo, taxi, triciclos), pero «inteligencia de mercado» queda suspendida. La etiqueta «Las cuatro fuerzas invisibles» (L1895) es abstracta en el título, pero L1899–1909 la resuelve en divisa, reglas, luz y expectativas. En los documentos técnicos, «análisis» (49 apariciones), «auditoría» (16), «arquitectura» (10), «trazabilidad» (7) y «normalización» (6) son metaconceptos con referente operativo definido; no se trata como trampa de abstracción.

— polarity: descriptivo · confidence: medium · related: [[#F-V7-003]], [[#F-V7-005]]

### F-V7-005 — Pinker/Winston: metaconceptos y aperturas formulaicas en la bitácora §14–68

La bitácora del informe (L783–1490) es prosa de registro casi completamente paralela: 54 aperturas «Se + verbo» en el corpus («Se creó» 7, «Se añadió» 5, «Se documentó» 3, «Se actualizó» 2…) y 61 resúmenes `**EN.**` que duplican en inglés el párrafo español. Cada entrada sigue el patrón *acción → archivo → cifra → EN*. El efecto no es necesariamente opaco —las cifras son concretas—, pero la uniformidad de longitud y de apertura es alta y la repetición bilingüe duplica la carga de lectura. En `MODELOS_Y_FUNCIONES.md` el rótulo «Por qué está respaldado/a» se repite 5 veces como cabecera y en todas las filas de las tablas de L2063–2087; es una estructura didáctica legítima, aunque formulaica. Metadiscurso hay poco y el que hay es funcional: L1865 «Esta sección responde a una pregunta concreta… No explica cómo se obtuvieron los datos; muestra el retrato que dejaron». Shudder quotes escasos y con carga técnica: «anomaly» (L287), «auto cubano» (L1871), «descubren» (L2061), «comprar un motor más rápido» (L2170). Curse of knowledge parcial: el glosario de L1759 define TRMI, KPI, OLS, UTM, E-E-A-T, CDN y long-form, pero llega después de que TRMI y VSN-C aparezcan sin expansión en L23–30; MAE y KW tampoco se expansionan en su primer uso (L1520, L2120).

— polarity: descriptivo · confidence: high · related: [[#F-V7-001]], [[#F-V7-006]]

### F-V7-006 — Winston: títulos instructivos en su mayoría; dos excepciones y un encabezado duplicado

Los títulos del informe y de los documentos de referencia son instructivos («Preparación determinista (sin inferencia)», «Ruta de migración por fases», «Dónde está el espacio»). En el storytelling, «Lo que encontramos» (L1863), «La curva de valor» (L1881), «Las cuatro fuerzas invisibles» (L1895) y «El espejo egipcio» (L1933) son etiquetas metafóricas, pero cada una se abre con una frase de orientación (L1865, L1883, L1897, L1935), así que no quedan vacías. Las frases de apertura de sección y los cierres están presentes de forma sistemática. Los apoyos visuales son autocontenidos («Cuadro 1. KPIs del mercado», L1975) y el texto solo deja referencias discretas, decisión documentada en L1410. Las listas se usan para enumeraciones, contribuciones y alternativas; la tabla de L303–782 es un registro de altas, no prosa, y se excluye del cálculo de densidad. Defecto estructural menor: `## 6. Estado de implementación` aparece dos veces seguidas en L2355 y L2357 de `AUTOMATIZACION.md`. El resumen VSN-C se duplica en español e inglés (L23–30 / L165–172) con los mismos cuatro ítems: es el ángulo repetido de Winston, mitigado por la traducción.

— polarity: descriptivo · confidence: medium-high · related: [[#F-V7-005]]

### F-V7-007 — Declaración de IA: umbral de licenciatura satisfecho, con dos mejoras de visibilidad

Con umbral de licenciatura (declaración *recomendada* si hubo IA), el corpus cumple. §69 (L1496–1500) declara en español e inglés las herramientas (OpenCode/Claude Code con `review`, `deep-research`, `technical-writing`), los usos (investigación, redacción, código, traducción), un ejemplo verificable de contraste (R² 0,277 → 0,274) y la huella en `reviews/` con 13 artefactos. El README refiere la declaración dos veces en párrafos contiguos, con redacción casi idéntica (L1768 «se describe en §69», L1770 «se declara en §69»): redundancia menor. Dos observaciones: (1) el storytelling, que es la sección con `ai-pattern-density: high`, no lleva aviso local ni enlace a §69; un lector que abra solo ese archivo no ve la atribución, y ahí es donde el cross-reference de V9 tendría más sentido; (2) nota colateral fuera del alcance estricto de V7: §71.15 (L1562) y L1552 dicen que la licencia está pendiente, mientras L1768 declara MIT / CC BY 4.0 y el inventario `e3-artifacts.md` registra `LICENSE` en el repositorio. La declaración de IA en sí es suficiente para el nivel; lo que falta es coherencia entre declaraciones y visibilidad local.

— polarity: positivo (umbral cubierto) con observaciones de coherencia · confidence: high · related: [[#F-V7-002]]

## Densidad de patrones de IA por sección

| Sección | Densidad | Notas |
|---|---|---|
| INFORME §1–12, Parte I (L32–158) | low | Enunciados breves y tablas; «análisis» y «verificación» con referente concreto; un «no principalmente del fingerprint» en L155. |
| INFORME §1–12, Parte II (L174–299) | low | Espejo traducido de la Parte I; misma baja densidad. |
| §13 Registro de altas (L303–782) | n/a | Tabla de datos (líneas de `git`), sin prosa que evaluar. |
| §14–33 Bitácora (L783–1041) | medium | Aperturas «Se + verbo», resumen `**EN.**` sistemático, metaconceptos (`pipeline`, `clasificación`, `reanudación`); cero hedging-as-tic. |
| §34–68 Bitácora (L1045–1490) | medium | Misma plantilla; se suman Don't 2 (L1480) y enumeraciones de cola larga; alta repetición de «El detalle está en…». |
| §69–71 Declaración y estándares (L1496–1564) | medium | Zombie nouns (`significancia`, `validación`, `reproducción`, `posicionamiento`, `declaraciones`) y bloques `**EN.**`; la declaración de IA es breve y factual. |
| README (L1621–1772) | low–medium | Listas y tablas limpias; Don't 2 en L1684 («Nunca se usa la tasa oficial»); declaración de IA duplicada en L1768/L1770. |
| Storytelling §1–9 (L1795–1965) | **high** | Don't 2 (14 «no es» + 6 «ya no»), Don't 8 (cuatro cierres con glosa), Don't 3 y Don't 4; adjetivos sin ancla; «En Cuba,» tres veces y «en los últimos años» dos. **Hook para V9: `ai-pattern-density: high` cruzar con §69.** |
| Storytelling, apéndice visual (L1971–2045) | low | Cuadros y gráficos autocontenidos; una nota metodológica sobria en L2035. |
| `MODELOS_Y_FUNCIONES.md` (L2055–2146) | medium | «Por qué está respaldado/a» como rótulo recurrente; Don't 2 en L2061 y L2085–2086; sin hedging-as-tic. |
| `ARQUITECTURA_DATOS.md` (L2153–2224) | medium | Don't 2 en L2170 y L2172; shudder quote; tablas de motores y fases bien ancladas. |
| `ALCANCE_Y_RETENCION.md` (L2231–2282) | medium | «Es un análisis de diseño, no una medición» y «inferencia, no medición» reiterados; adjetivo «sólida» sin ancla en L2237. |
| `AUTOMATIZACION.md` (L2289–2388) | medium | Don't 2 en L2291 y L2384; «Regla de oro»; encabezado §6 duplicado (L2355/L2357). |
| `ESTRUCTURA_ESPACIO.md` + `mapas/README.md` (L2395–2492) | low | Lenguaje llano y cifras; un «quizá» en L2429 y una cola larga en L2491. |
| `Data/referencias.md` (L2498–2584) | low | Lista bibliográfica con marcadores `metadata incomplete`; sin patrones de prosa narrativa. |

**Hook para V9 (cross-reference):** el único bloque con densidad `high` es el storytelling (L1795–1965), y §69 declara IA en redacción con huella en `reviews/`. La declaración satisface el umbral de licenciatura, así que el cruce debe ser descriptivo —densidad de patrones + declaración existente— y señalar únicamente la ausencia de aviso local en el propio storytelling y la redundancia del README, no una suposición de autoría.


## §8 — v8-bibliography


# V8 — Integridad bibliográfica

## Resumen

- Las 41 entradas del bloque canónico `Data/referencias.md` (líneas 2496–2584 del caché) son reales y atribuibles: 33 DOI, 4 identificadores arXiv (dos con DOI adicional) y 6 URL institucionales/repositorio verificados; 0 papers fantasma y 0 DOI inventados.
- Los cuatro marcadores `(metadata incomplete)` presentes ([1], [10], [12], [39]) son correctos y están acotados al campo no confirmado; la única afirmación load-bearing con fuente externa (C002) cita [14], [26], [9] y [29], todos con título/resumen coherentes con el uso que se hace de ellos en §71.6.
- Se registran tres discrepancias de año no señalizadas ([4], [35], [37]), dos URL que devuelven 403 al fetch directo ([6], [31]) aunque la obra existe en OpenAlex, y un truncamiento de identificadores en el bloque `README.md` del caché que no debe interpretarse como DOI inventado.

## Alcance y método

Se audita el documento cacheado indicado, español, nivel diploma. La bibliografía canonizada es el bloque `# ARCHIVO: Data/referencias.md` (líneas 2496–2584), con el duplicado resumido en `README.md` (líneas 1716–1757) y el catálogo §71.14 (líneas 1566–1609). Verificación externa del 28/11/2026: Crossref REST (`api.crossref.org/works/<DOI>`), OpenAlex (`api.openalex.org/works/https://doi.org/<DOI>` y búsqueda por título), páginas de aterrizaje de arXiv (`arxiv.org/abs/<id>`) y fetch directo de las URL. Para cada entrada se cotejaron título, autores, año, venue e identificador; se hizo spot-check de contexto de las citas load-bearing identificadas en E1.

## Hallazgos

### F-V8-001 — Las 41 entradas son reales, atribuibles y están bien formateadas; ningún DOI inventado

El bloque canónico declara, por ejemplo, `[9] Du, Z.; Yang, Z.; Zhang, Y.; Li, S.; Liu, Y.. *Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices: An Interpretable Hedonic Regression and Out-of-Sample Evaluation*. Advances in Economics, Management and Political Sciences (2026). https://doi.org/10.54254/2754-1169/2026.38524.` La consulta a `https://api.crossref.org/works/10.54254%2F2754-1169%2F2026.38524` devuelve exactamente ese título, autores (Zhaokang Du, Ziyan Yang, Yixin Zhang…), año 2026 y venue; OpenAlex coincide. Lo mismo ocurre con los otros 32 DOI registrados, incluidos los de publicación reciente que podrían sospecharse: `[10] … https://doi.org/10.1016/j.cie.2026.111964` (Crossref y OpenAlex: Kang/Fu, 2026, *Computers & Industrial Engineering*), `[11] … https://doi.org/10.63544/jbii.v5i6.110` (Miranda/Alavi/Gella, 2026, *Journal of Business Insight and Innovation*) y `[22] … https://doi.org/10.1177/20539517251381686` (Brown et al., 2025, *Big Data & Society*).

Dos entradas no figuran en Crossref pero sí en OpenAlex con el DOI exacto: `[26] … https://doi.org/10.14569/ijacsa.2026.0170845` (Muça, Bani y Alla, 2026, IJACSA) y `[27] … https://doi.org/10.54660/.jfmr.2023.4.1.529-538` (Essien et al., 2023, *Journal of Frontiers in Multidisciplinary Research*); en el segundo caso el punto tras la barra es inhabitual pero el DOI es un registro real, no una invención. Los cuatro arXiv citados resolvieron: `[18] … arXiv:2403.03812` (enviado 06/03/2024, *IEEE BigData 2024 - Industry & Government Track*), `[19] … arXiv:1711.06970` (19/11/2017, FICC Camera Ready), `[20] … arXiv:2101.03788` (11/01/2021) y `[24] … arXiv:2601.14311` (19/01/2026, *Tracing the Data Trail*). El prefijo `2601` de [24] es anterior a la fecha del documento (27/11/2026), por lo que no hay anacronismo. No se detectaron duplicados de una misma obra con identificadores distintos ni entradas sin autores.

— polarity: positivo · confidence: alta.

### F-V8-002 — Los marcadores `(metadata incomplete)` son correctos y están acotados al campo no confirmado

`[1] … **(metadata incomplete: resumen indexado no sustantivo; identidad y DOI verificados en OpenAlex)**`: Crossref confirma George A. Akerlof, QJE 84(3), 1970, DOI 10.2307/1879431; el `abstract_inverted_index` de OpenAlex contiene solo el índice de secciones («I. Introduction, 488. — II. The model with automobiles as an example, 489. — III. Examples and applications, 492. — IV. Counteracting institutions, 499. — V. Conclusion, 500.»), de modo que el flag describe con precisión el único campo deficiente y no descalifica la obra. `[10] … **(metadata incomplete: resumen no indexado; campos bibliográficos verificados)**`: OpenAlex devuelve `abstract_inverted_index` vacío; los campos bibliográficos están confirmados. `[12] … https://newyorkfed.org/research/epr/03v09n3/0309hult.pdf. **(metadata incomplete: PDF no extraido)**`: el fetch redirige con HTTP 200 a `https://www.newyorkfed.org/medialibrary/media/research/epr/03v09n3/0309hult.pdf` y OpenAlex registra a Charles R. Hulten, 2003, *Federal Reserve Bank of New York Economic Policy Review*; el flag es conservador y sigue siendo defendible porque no se extrajo el texto. `[39] … **(metadata incomplete: URL profunda no confirmada)**`: `https://www.gov.uk/government/organisations/department-for-transport` responde 200 y muestra el organismo, pero la entrada es de nivel institucional y no declara una página de estadística concreta; el flag es adecuado. La disciplina de marcado cumple el umbral diploma: lo no verificado se declara, sin rellenarlo con metadatos inventados.

— polarity: positivo · confidence: alta.

### F-V8-003 — Tres discrepancias de año entre agregadores no quedan señalizadas en [4], [35] y [37]

`[4] Englmaier, F.; Schmöller, A.; Stowasser, T.. *Price Discontinuities in an Online Market for Used Cars*. Management Science (2017). https://doi.org/10.1287/mnsc.2016.2714.` Crossref registra `published`/`published-print` 2018 (vol. 64) mientras OpenAlex registra 2017; verosímilmente publicación online 2017 y número impreso 2018, pero el documento no lo aclara, a diferencia de [2] y [38], que sí documentan sus discrepancias. `[37] Etro, F.. *Product Selection in Online Marketplaces*. Journal of Economics & Management Strategy (2020). https://doi.org/10.1111/jems.12428.` Crossref da 2021, OpenAlex 2020. `[35] Srisan, T.; Ong, P. M.; Bills, T. S.. *Auto insurance affordability and the gap in car ownership: An analysis of transportation burden*. Transport Policy (2026). https://doi.org/10.1016/j.tranpol.2026.104491.` Crossref da `published`/`published-print` enero 2027 (vol. 190); OpenAlex da 2026. En los tres casos el DOI resolver correctamente y la identidad bibliográfica coincide, por lo que no hay DOI inventado; la observación se limita a la convención de año, que el documento toma sistemáticamente de OpenAlex sin declarar la divergencia. Si se mantiene el criterio de transparencia aplicado en [2] y [38], correspondería añadir una nota equivalente o un `(metadata incomplete: año según agregador)`.

— polarity: observación (no bloqueante) · confidence: alta.

### F-V8-004 — Las URL de [6] y [31] devuelven 403 al fetch directo, pero las obras están confirmadas en OpenAlex

`[6] Wolf, J. R.; Muhanna, W. A.. *Adverse Selection and Reputation Systems in Online Auctions: Evidence from eBay Motors*. ICIS 2005 Proceedings (AIS Electronic Library) (2005). http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005.` El fetch directo a esa URL devuelve HTTP 403 desde este entorno. Sin embargo, `https://api.openalex.org/works?search=Adverse%20Selection%20and%20Reputation%20Systems%20in%20Online%20Auctions%20Evidence%20from%20eBay%20Motors` devuelve W2166780536 con exactamente ese `landing_page_url`, autores James R. Wolf y Waleed A. Muhanna, año 2005, fuente *ICIS 2005 Proceedings* (AISeL), acceso abierto verde con texto completo y 28 citas. En OpenAlex el título aparece con una errata de indexación («Evidence fom eBay Motors»), ausente en la entrada del documento, que por lo tanto no copia el error.

`[31] Ritter, A. R. M.. *Cuba's Underground Economy*. RePEc (Carleton Economic Papers) (2004). https://ir.library.carleton.ca/pub/15983.` El fetch redirige a `https://carleton.scholaris.ca/home`, que responde 403. La búsqueda en OpenAlex devuelve «Cuba's Underground Economy», 2004, Archibald R. M. Ritter, fuente *RePEc: Research Papers in Economics*, sin DOI asignado. Conclusión: no son papers fantasma; la obra y sus metadatos están verificados, pero el lector que siga el enlace desde la bibliografía puede encontrar una barrera de acceso. Dado que el umbral diploma exige `(metadata incomplete)` solo cuando no se verifica, y aquí la identidad sí se verificó por fuente alternativa, no se exige marcador; se registra la salvedad de accesibilidad.

— polarity: observación (no bloqueante) · confidence: alta para la identidad, media para la accesibilidad humana.

### F-V8-005 — La correspondencia afirmación↔fuente se sostiene en las afirmaciones load-bearing con evidencia externa

El inventario E1 registra 15 afirmaciones load-bearing; 14 se apoyan en evidencia interna del proyecto (CSV, artefactos y secciones del informe), lo cual es apropiado para resultados propios y no exige fuente bibliográfica. La excepción es C002 («la novedad declarada es de procedencia y normalización, no de algoritmo»), cuyo texto literal en §71.6 (línea 1558) dice: «Gegić y otros [14] predicen precios con aprendizaje automático sobre catálogos estructurados; aquí las variables se extraen de anuncios en lenguaje libre, así que el aporte es de procedencia y normalización, no de algoritmo. Muça, Bani y Alla [26] integran datos públicos albaneses por scraping; en este trabajo el énfasis está en la conversión con TRMI fechada y en auditar la procedencia. Du y otros [9] modelan depreciación no lineal y heterogeneidad de marca con evaluación fuera de muestra; este informe no estima una tasa anual y reporta la pérdida de muestra como hallazgo. Vidal Alejandro y otros [29] estudian el mercado informal de divisas en Cuba; aquí esa tasa es una convención de conversión fechada, no el objeto de estudio.»

Los títulos y resúmenes verificados respaldan los cuatro usos: [14] Gegić et al. 2019, *Car Price Prediction using Machine Learning Techniques* (TEM Journal); [26] Muça et al. 2026, *A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning* (IJACSA); [9] Du et al. 2026, *Nonlinear Depreciation and Brand Heterogeneity… An Interpretable Hedonic Regression and Out-of-Sample Evaluation*; [29] Vidal Alejandro et al. 2024, *Using AI in the informal currency market: evidence from Cuba*. Tampoco hay desajuste en `[1] Akerlof [1]` (línea 870: «asimetría de información (Akerlof [1]), selección adversa, riesgo moral»): la obra de 1970 trata exactamente la asimetría de información y el mercado de usados. Las fuentes [39], [40] y [41] comparecen solo como fuentes institucionales en §70; no se les atribuye ninguna cifra cuantitativa, de modo que no hay mismatch de contexto. El umbral «afirmaciones load-bearing citan al menos una fuente» se cumple para la única afirmación load-bearing que depende de literatura externa.

— polarity: positivo · confidence: alta · related: [[#C002]]

### F-V8-006 — El truncamiento de identificadores en el bloque `README.md` del caché es un artefacto de extracción, no un DOI inventado

En el documento cacheado, la lista resumida de líneas 1717–1757 aparece cortada a mitad de campo: `[1] Akerlof, G. A.. … https://doi.org/10` (1717), `[4] … https://doi.org/10.` (1720), `[18] … arXiv:2403.038` (1734), `[30] … https://doi.org/` (1746) y numerosas entradas terminan en mitad del título. Estas cadenas truncadas no resuelven y, leídas aisladamente, parecerían DOI malformados. Sin embargo, el bloque canónico `Data/referencias.md` del mismo caché sí contiene los identificadores completos (líneas 2505–2584), y el archivo vivo `README.md` línea 97 reproduce `[1] … https://doi.org/10.2307/1879431` íntegro. Se concluye que el truncamiento proviene de la generación del `.text.md` cacheado y no del documento auditado. Registro la salvedad para que el ensamblador no cite esas cadenas parciales como evidencia de DOI inventado: el cotejo de integridad se realizó contra el bloque canónico completo.

— polarity: observación (aclaración metodológica) · confidence: alta.

## Anexo A — Verificación de las 41 entradas

Estado `OK` = identidad, autores, año/venue e identificador confirmados en la fuente indicada. Las notas remiten a los hallazgos anteriores.

| Ref. | Identificador | Fuente de verificación | Estado / nota |
|---|---|---|---|
| [1] | DOI 10.2307/1879431 | Crossref + OpenAlex | OK; flag de resumen correcto (F-V8-002) |
| [2] | DOI 10.1257/aer.101.4.1535 | Crossref + OpenAlex | OK; 2010 SSRN / 2011 AER ya declarado |
| [3] | DOI 10.1111/1756-2171.12045 | Crossref + OpenAlex | OK |
| [4] | DOI 10.1287/mnsc.2016.2714 | Crossref + OpenAlex | OK; año 2017/2018 (F-V8-003) |
| [5] | DOI 10.1111/joie.12213 | Crossref + OpenAlex | OK |
| [6] | URL AISeL icis2005-1273 | OpenAlex W2166780536 | OK vía OpenAlex; URL 403 (F-V8-004) |
| [7] | DOI 10.1080/00036840802314556 | Crossref + OpenAlex | OK |
| [8] | DOI 10.1016/j.physa.2011.03.007 | Crossref + OpenAlex | OK |
| [9] | DOI 10.54254/2754-1169/2026.38524 | Crossref + OpenAlex | OK; contexto verificado (F-V8-005) |
| [10] | DOI 10.1016/j.cie.2026.111964 | Crossref + OpenAlex | OK; flag de resumen correcto (F-V8-002) |
| [11] | DOI 10.63544/jbii.v5i6.110 | Crossref + OpenAlex | OK |
| [12] | URL newyorkfed.org/…/0309hult.pdf | HTTP 200 + OpenAlex | OK; flag de PDF correcto (F-V8-002) |
| [13] | DOI 10.1111/1540-6229.12320 | Crossref + OpenAlex | OK |
| [14] | DOI 10.18421/tem81-16 | Crossref + OpenAlex | OK; contexto verificado (F-V8-005) |
| [15] | DOI 10.22399/ijcesen.1070505 | Crossref + OpenAlex | OK |
| [16] | DOI 10.1109/icesit53460.2021.9696839 | Crossref + OpenAlex | OK |
| [17] | DOI 10.1007/978-3-031-01942-5_17 | Crossref + OpenAlex | OK |
| [18] | arXiv:2403.03812 · DOI 10.1109/bigdata62323.2024.10825740 | arXiv + Crossref + OpenAlex | OK |
| [19] | arXiv:1711.06970 · DOI 10.1007/978-3-030-03402-3_28 | arXiv + Crossref + OpenAlex | OK; 2017/2018 ya declarado |
| [20] | arXiv:2101.03788 | arXiv | OK |
| [21] | DOI 10.17705/1cais.04724 | Crossref + OpenAlex | OK |
| [22] | DOI 10.1177/20539517251381686 | Crossref + OpenAlex | OK |
| [23] | DOI 10.1145/3592616 | Crossref + OpenAlex | OK |
| [24] | arXiv:2601.14311 | arXiv | OK; fecha 19/01/2026 coherente |
| [25] | DOI 10.56553/popets-2024-0024 | Crossref + OpenAlex | OK |
| [26] | DOI 10.14569/ijacsa.2026.0170845 | OpenAlex | OK; sin registro Crossref; contexto verificado (F-V8-005) |
| [27] | DOI 10.54660/.jfmr.2023.4.1.529-538 | OpenAlex | OK; sin registro Crossref; DOI real |
| [28] | DOI 10.1017/aap.2023.42 | Crossref + OpenAlex | OK |
| [29] | DOI 10.1080/00036846.2024.2416091 | Crossref + OpenAlex | OK; contexto verificado (F-V8-005) |
| [30] | DOI 10.3390/su16229688 | Crossref + OpenAlex | OK |
| [31] | URL ir.library.carleton.ca/pub/15983 | OpenAlex (RePEc) | OK vía OpenAlex; URL 403 (F-V8-004) |
| [32] | DOI 10.22518/jour.rfc/2023.6a02 | Crossref + OpenAlex | OK |
| [33] | DOI 10.1016/j.jtrangeo.2015.01.014 | Crossref + OpenAlex | OK |
| [34] | DOI 10.1177/0739456x231163755 | Crossref + OpenAlex | OK |
| [35] | DOI 10.1016/j.tranpol.2026.104491 | Crossref + OpenAlex | OK; año 2026/2027 (F-V8-003) |
| [36] | DOI 10.2139/ssrn.3583836 | Crossref + OpenAlex | OK |
| [37] | DOI 10.1111/jems.12428 | Crossref + OpenAlex | OK; año 2020/2021 (F-V8-003) |
| [38] | DOI 10.1016/j.ijpe.2015.02.006 | Crossref + OpenAlex | OK; 2015/2016 ya declarado |
| [39] | URL gov.uk/…/department-for-transport | HTTP 200 | OK; flag de URL profunda correcto (F-V8-002) |
| [40] | URL anfac.com | HTTP 200 | OK |
| [41] | URL aeade.net | HTTP 200 | OK |


## §9 — v9-ethics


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



## §10 — Observaciones transversales

Lista A — pendientes en los archivos vivos frente al umbral `diploma`:

- F-V1-003: siete anclas Markdown del storytelling sin destino.
- F-V3-002: H=44,313 en §71.3 vs 43,964 en MODELOS y `tests.csv`.
- F-V2-007/F-V3-007: regla «más de 30 filas» vs modelo completo de 28 observaciones.
- F-V3-008: IC bootstrap [10.000, 29.500] sin reconciliar con premium p=0,8753.
- F-V3-009: «cada cifra se contrastó contra CSV» sin huella documental para H, MAE y tamaños.
- F-V3-010: §53 ONEI con parque/matriculaciones vs §56 sin esas series.
- F-V3-011: §36 Overpass sin datos útiles vs §41 con 137 gasolineras.
- F-V3-012: ancho de banda 5–10/50–90 vs ~2–3/~56–100 MB/mes.
- F-V3-013/F-V2-011: semilla «se propaga a cada etapa» vs «solo el bootstrap la consume».
- F-V3-014: seis gráficos Plotly en §61 vs único dashboard de 107 KB.
- F-V5-006/007: 33 de 41 entradas decorativas; [18], [19], [20] sin peso.
- F-V8-003: discrepancias de año en [4], [35], [37].
- F-V8-004: URL 403 en [6] y [31] con identidad confirmada.
- F-V9-004: Parquet «para analizar y publicar» con 12.546 teléfonos sin retirada declarada.
- F-V1-002: sin frontmatter, dedicatoria, agradecimientos ni dictamen (criterio universal, no diploma).

Lista B — corregido respecto del caché: H1 no ajustada, sección Contribuciones, KPIs/MAE/tamaños sincronizados, TRMI como amenaza, licencia MIT/CC BY, tabla de 41 filas, [23]–[25] y [12] en §71.6, anomalías 90, declaración de IA en ocho bloques, DOI completos, consentimiento y glosario ampliado.


## Apéndice B — Claims

# Claim Inventory

## Summary

- Total: 121
- Load-bearing: 15 · Supporting: 76 · Contextual: 30
- By type: result 70 · methodological 32 · novelty 2 · contextual 32 · definitional 10 · citation-grounded 33

> Convención: los números de línea son absolutos dentro del documento cacheado (10 archivos concatenados, 2.584 líneas). `⚠️ CONTRADICCIÓN` marca choques entre archivos del corpus; `⚠️ CONTRA CSV` marca choques verificados contra `Data/analisis_rentabilidad/outputs/tables/` (CSV regenerados el 28/11/2026). `ᵛ` marca cifras de corridas históricas superadas. Los tipos se cuentan por etiqueta, por lo que una afirmación puede aportar más de un tipo.

## Load-bearing claims

### C001 — H1: los tres tiers provienen de la misma distribución (y se rechaza)

- **File**: `INFORME_TECNICO.md` (ES §Resumen línea 30; EN §Abstract línea 172); `README.md` línea 1716
- **Lines**: 30, 172, 1716
- **Types**: result, methodological
- **Excerpt**: «**Hipótesis falsable (H1):** «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución, controlando por antigüedad y kilometraje». Se contrasta con Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente.»
- **Restated**: El Kruskal-Wallis sobre precios por tier rechaza la igualdad de distribución con p < 0,001 en la corrida vigente.
- **Internal evidence cited**: §60 (1418), §71.3 (1537), `MODELOS_Y_FUNCIONES.md` §3.3 (2118–2122), `tests.csv`, `comparaciones.csv`
- **External evidence cited**: —
- **Notes**: ⚠️ **CONTRADICCIÓN metodológica**: el enunciado dice «controlando por antigüedad y kilometraje», pero `tests.csv` registra solo «Kruskal-Wallis precio por tier» (43.964, p=0,0), un contraste no ajustado; §3.3 describe el test sin covariables. ⚠️ **CONTRA CSV**: el texto da H=44,313 y n=1.462; `tests.csv` da H=43.964 y `comparaciones.csv` da n=1.465. El rechazo en sí se mantiene.

### C002 — La novedad declarada es de procedencia y normalización, no de algoritmo

- **File**: `INFORME_TECNICO.md` (ES §Resumen línea 27; EN §Abstract línea 169); `README.md` línea 1758
- **Lines**: 27, 169, 1558, 1758
- **Types**: novelty, methodological
- **Excerpt**: «**Novedad:** la procedencia y la normalización se tratan como objeto de auditoría; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta.»
- **Restated**: El aporte original declarado es la auditoría de procedencia/normalización y el reporte de pérdida de muestra, no un método nuevo de predicción.
- **Internal evidence cited**: §71.6 (1558), §69 (1498), `MODELOS_Y_FUNCIONES.md` §4 (2138–2144)
- **External evidence cited**: [14], [26], [9], [29] (contraste en §71.6)
- **Novelty signals**: «Novedad» (27, 169); «el aporte es de procedencia y normalización, no de algoritmo» (1558); «el diferenciador declarado» (1758)
- **Notes**: Afirmación de posicionamiento; falsifiable por cotejo con los trabajos citados, no por CSV.

### C003 — Cuatro contribuciones: base compacta, panel autocontenido, timers y 13 artefactos

- **File**: `INFORME_TECNICO.md` (ES §Resumen línea 28; EN §Abstract línea 170); `README.md` línea 1768
- **Lines**: 28, 170, 1428, 2317
- **Types**: result, novelty
- **Excerpt**: «**Contribuciones:** base compacta reproducible, panel interactivo autocontenido, pipeline con timers y un expediente de auditoría con 13 artefactos.»
- **Restated**: El proyecto entrega cuatro artefactos verificables: base compacta, panel sin dependencias externas, pipeline con timers y expediente de 13 artefactos.
- **Internal evidence cited**: §69 (1498), §61 (1428), `ARQUITECTURA_DATOS.md` §0 (2157–2166), `AUTOMATIZACION.md` §2 (2317)
- **External evidence cited**: —
- **Notes**: ⚠️ **CONTRADICCIÓN entre archivos**: `AUTOMATIZACION.md` 2317 describe un único `Data/dashboard.html` de 107 KB sin peticiones externas; `INFORME_TECNICO.md` 1428 describe el panel vigente como `Data/dashboard.html` más seis gráficos Plotly copiados y enlazados.

### C004 — El R² citado como 0,277 se corrigió a 0,274 contra el CSV

- **File**: `INFORME_TECNICO.md` §69 (1498, 1500)
- **Lines**: 1498, 1500
- **Types**: methodological, result
- **Excerpt**: «Un ejemplo del contraste: la revisión detectó un R² citado como 0,277 que el CSV daba como 0,274 y se corrigió con marcadores.»
- **Restated**: El valor correcto del R² del modelo completo es 0,2744, según `modelo_muestra.csv` y `modelo_resumen.txt`.
- **Internal evidence cited**: `modelo_muestra.csv` (`completo,r2=0.2744`), §59 (1410), `MODELOS_Y_FUNCIONES.md` 2108
- **External evidence cited**: —
- **Notes**: Coherente con el CSV y con los marcadores `<!-- kpi:modelo_r2_completo -->` (1410, 2108, 2110).

### C005 — La corrida vigente no sostiene una tasa de depreciación anual significativa

- **File**: `INFORME_TECNICO.md` §59 (1410), §60 (1418), §71.2 (1533); `MODELOS_Y_FUNCIONES.md` 2108–2110; `PRESENTACION_STORYTELLING.md` 1855
- **Lines**: 1410, 1418, 1533, 1855, 2108, 2110
- **Types**: result
- **Excerpt**: «La depreciación se reformuló con honestidad: el modelo actual no encuentra una pendiente anual significativa tras corregir el kilometraje, y la prima premium dejó de afirmarse como cifra.»
- **Restated**: En el modelo completo, `car_age` tiene coeficiente −0,0632 con p=0,1504, por lo que no se puede afirmar depreciación anual.
- **Internal evidence cited**: `modelo_depreciacion.csv`, `modelo_muestra.csv`, Cuadro 5 (2026–2035), §71.4 (1546)
- **External evidence cited**: —
- **Notes**: Contrasta con el −5,43 % anual p<0,001 de la primera corrida (1085) y con §45 (1243), marcados como históricos. ᵛ

### C006 — La prima premium dejó de ser significativa

- **File**: `INFORME_TECNICO.md` §59 (1410), §60 (1418); `PRESENTACION_STORYTELLING.md` 1889, 2029; `MODELOS_Y_FUNCIONES.md` 2108
- **Lines**: 1410, 1418, 1889, 2029, 2108
- **Types**: result
- **Excerpt**: «En una primera lectura parecía que la marca funcionaba como un **seguro de valor**; con los datos corregidos, esa prima premium dejó de ser significativa y ya no podemos ponerle un número fijo.»
- **Restated**: El coeficiente premium del modelo completo es 0,1146 con p=0,8753, por lo que la prima no es significativa.
- **Internal evidence cited**: `modelo_depreciacion.csv` (`T.premium,0.1146,0.8753`), Cuadro 5 (2029, 2035)
- **External evidence cited**: —
- **Notes**: ⚠️ **CONTRADICCIÓN histórica parcialmente señalizada**: §34 (1085) y §44 (1235) repiten «primas de +21 % para premium»; §44 advierte sobre la depreciación pero no sobre la prima. Ver C061 para la tensión con el IC bootstrap.

### C007 — Los tiers no provienen de la misma distribución de precios

- **File**: `INFORME_TECNICO.md` §60 (1418), §71.3 (1537); `MODELOS_Y_FUNCIONES.md` §3.3 (2120–2122)
- **Lines**: 1418, 1537, 2120, 2122
- **Types**: result
- **Excerpt**: «Resultado vigente: H = <!-- kpi:kw_h -->44,313 p = <!-- kpi:kw_p -->0,00000»
- **Restated**: El Kruskal-Wallis rechaza la igualdad de distribución entre tiers con H=44,313 y p<0,001.
- **Internal evidence cited**: `tests.csv`, `comparaciones.csv` (`ic_bajo=10000`, `ic_alto=29500`, 2.000 réplicas)
- **External evidence cited**: —
- **Notes**: ⚠️ **CONTRA CSV**: `tests.csv` da H=43.964 (p=0,0) y `comparaciones.csv` da n=1.465, frente a H=44,313 y n=1.462 del texto. El IC bootstrap se reporta solo en §71.3.

### C008 — Tamaño muestral de los modelos: candidatas, completas y principales

- **File**: `INFORME_TECNICO.md` §59 (1410), §60 (1418), §71.1–71.2 (1524, 1525, 1531); `MODELOS_Y_FUNCIONES.md` 2108–2110; `PRESENTACION_STORYTELLING.md` 2035
- **Lines**: 1410, 1418, 1524, 1525, 1531, 2035, 2108, 2110
- **Types**: result, methodological
- **Excerpt**: «dispone de **<!-- kpi:modelo_n_completo -->28 observaciones completas** de <!-- kpi:modelo_candidatas -->993 candidatas (R² = <!-- kpi:modelo_r2_completo -->0,274; p del F = <!-- kpi:modelo_pf_completo -->0,411)»
- **Restated**: El modelo completo usa 28 observaciones y el principal 586, sobre un conjunto de candidatas declarado en 993.
- **Internal evidence cited**: `modelo_muestra.csv` (`principal,995,587,0.1005,0.0`; `completo,995,28,0.2744,0.4114`)
- **External evidence cited**: —
- **Notes**: ⚠️ **CONTRA CSV y entre secciones**: tres valores distintos para la misma magnitud — §71 (981 candidatas / 584 observaciones), §59-§60 (993 / 586, R² 0,101) y `modelo_muestra.csv` (995 / 587, R² 0,1005). El modelo completo (28) coincide en todos.

### C009 — KPIs vigentes del mercado

- **File**: `README.md` 1623, 1653; `PRESENTACION_STORYTELLING.md` 1781, 1853, 1871, 1979–1989; `INFORME_TECNICO.md` §59 (1408)
- **Lines**: 1408, 1623, 1653, 1781, 1853, 1871, 1979, 1989
- **Types**: result
- **Excerpt**: «**Resultado esperado:** <!-- kpi:anuncios_totales -->2.174 anuncios limpios (<!-- kpi:anuncios_locales -->1.483 locales + <!-- kpi:anuncios_importacion -->691 de importación), mediana local <!-- kpi:precio_mediano_usd -->21.000 USD.»
- **Restated**: La corrida vigente produce 2.174 anuncios limpios (1.483 locales + 691 de importación), 974 autos únicos, mediana 21.000 USD y 50 marcas.
- **Internal evidence cited**: `kpis.csv`, `kpis_canal.csv`, `benchmark_result.csv`, `anomalias.csv`
- **External evidence cited**: —
- **Notes**: ⚠️ **CONTRA CSV**: `kpis.csv` da 2.174→**2.177** anuncios, 1.483→**1.486** locales, 1.462→**1.465** usados locales y media 28.201,06→**28.201,68** USD. Coinciden mediana (21.000), km (32.569), antigüedad (8,1), marcas (50), año mediano (2020) e importación (691). ⚠️ Ambigüedad de alcance: 2.232 anuncios de marketplaces en el README frente a 2.174/2.177 limpios.

### C010 — Conversión monetaria con TRMI informal fija de 930 CUP/USD

- **File**: `README.md` 1684; `MODELOS_Y_FUNCIONES.md` 2067; `INFORME_TECNICO.md` §23 (931), §52 (1326); `PRESENTACION_STORYTELLING.md` 1900
- **Lines**: 931, 1326, 1684, 1900, 2067
- **Types**: methodological, definitional
- **Excerpt**: «La conversión usa la **TRMI informal de elTOQUE (18/11/2026): 930 CUP/USD, 1.000 CUP/EUR y 845,35 CUP/MLC**. Nunca se usa la tasa oficial para los precios del mercado.»
- **Restated**: Todos los precios se convierten con la TRMI fechada 930/1.000/845,35, excluyendo la tasa oficial.
- **Internal evidence cited**: `config.py` (931, 1326, 2067), `AUTOMATIZACION.md` 2305
- **External evidence cited**: elTOQUE; BCC como referencia oficial no usada
- **Notes**: Coherente entre archivos; la serie diaria `trmi_USD.csv` queda declarada como referencia histórica. ᵛ

### C011 — Marco normativo vigente: 312/2026 derogada por 340/2026

- **File**: `INFORME_TECNICO.md` §4 (76), §12 (154), §20 (895), §52 (1332); `README.md` 1770; `PRESENTACION_STORYTELLING.md` 1903
- **Lines**: 76, 154, 895, 1332, 1770, 1903
- **Types**: contextual, citation-grounded
- **Excerpt**: «**Hallazgo normativo crítico:** la **Resolución 312/2026 de la Aduana General fue derogada por la Resolución 340/2026**. Se actualizaron las referencias […] para conservar la trazabilidad sin citar 312 como norma vigente.»
- **Restated**: La resolución aduanera vigente es la 340/2026, no la 312/2026, dentro del Decreto 163/2026.
- **Internal evidence cited**: §4 (Gaceta 65/2026, 17 empresas), §52 (1332)
- **External evidence cited**: Gaceta Oficial No. 65 Ordinaria (04/08/2026)
- **Notes**: ⚠️ **CONTRADICCIÓN interna no corregida**: §20 (895) sigue listando «104/17/52/171-175/**312**/102 de 2026» como marco vigente.

### C012 — Los anuarios del ONEI no contienen parque automotor ni matriculaciones

- **File**: `INFORME_TECNICO.md` §53 (1346), §56 (1380); `PRESENTACION_STORYTELLING.md` 1803, Cuadro 3/4 (1999–2020)
- **Lines**: 1346, 1380, 1803, 1999, 2020
- **Types**: result
- **Excerpt**: «**No hay series de parque automotor ni de matriculaciones**, por lo que esa laguna signalada en `NECESIDADES.md` no se resuelve con los anuarios; la corrección quedó registrada.»
- **Restated**: Los 12 anuarios descargados no permiten incorporar parque ni matriculaciones; solo pasajeros y seguridad vial.
- **Internal evidence cited**: `series_oficiales.csv`, Cuadro 3 (781,1 M pasajeros 2025; 324,0 M en ómnibus), Cuadro 4 (751 fallecidos / 7.552 accidentes)
- **External evidence cited**: ONEI Anuario Estadístico 2014–2025
- **Notes**: ⚠️ **CONTRADICCIÓN directa**: §53 (1346) afirma que el capítulo 13 «permite incorporar parque automotor, matriculaciones y accidentes», exactamente lo que §56 (1380) niega.

### C013 — Precios pedidos, no transaccionados; validez externa limitada a La Habana

- **File**: `INFORME_TECNICO.md` §18 (855, 860), §19 (884), §71.4 (1543–1546)
- **Lines**: 855, 860, 884, 1543, 1546
- **Types**: definitional, methodological
- **Excerpt**: «**Externa:** solo La Habana y anuncios en línea; los precios son pedidos, no transaccionados.»
- **Restated**: Las cifras describen anuncios habaneros de venta, no operaciones cerradas, y no se generalizan.
- **Internal evidence cited**: §18 tabla de procedencia (845–858), §71.4
- **External evidence cited**: —
- **Notes**: Salvedad central de validez; coherente con `MODELOS_Y_FUNCIONES.md` 2140–2144.

### C014 — La retención es inferencia de diseño, no medición

- **File**: `INFORME_TECNICO.md` §63 (1446); `ALCANCE_Y_RETENCION.md` 2233, 2249–2262
- **Lines**: 1446, 2233, 2249, 2262
- **Types**: methodological
- **Excerpt**: «La estimación de retención […] es **inferencia de diseño, no medición**: de cada 100 visitantes, ~58 leerían el primer párrafo, ~16 llegarían al cierre y ~5 volverían con intención de consulta.»
- **Restated**: El proyecto no tiene analytics: 58/16/5 y la proyección 22–25/18–22 son supuestos, no observaciones.
- **Internal evidence cited**: `ALCANCE_Y_RETENCION.md` §2 (2253–2260)
- **External evidence cited**: —
- **Notes**: Declaración de honestidad; impide usar esas cifras como resultado empírico.

### C015 — Encuesta y entrevistas son contexto, no datos experimentales

- **File**: `INFORME_TECNICO.md` §50 (1298), §71.15 (1562–1564); `PRESENTACION_STORYTELLING.md` 1909; `README.md` 1770
- **Lines**: 1298, 1562, 1564, 1770, 1909
- **Types**: methodological, definitional
- **Excerpt**: «No se reclutaron sujetos humanos: la encuesta de 33 respuestas y las entrevistas se tratan como documentación de contexto, no como datos experimentales; no se requirió un procedimiento de anonimización ejecutado.»
- **Restated**: Las 33 respuestas y 68 entrevistas se usan como contexto agregado; los nombres del grupo AutosxCuba no se publican.
- **Internal evidence cited**: §50 (33 respuestas, 30+30+8 entrevistas), `README.md` 1770
- **External evidence cited**: —
- **Notes**: ⚠️ **Discrepancia numérica explicada**: 1298 dice «17 de 18–25 prefieren eléctrico» y 1909 dice «14 de 28 interesados»; §51 (1314) documenta el cambio de filtro (`interes=1`, 29→28).

## Supporting claims (76)

### C016 — 17 empresas autorizadas y precios de referencia en EUR

- **File**: `INFORME_TECNICO.md` §4 (ES 76, EN 218)
- **Lines**: 76, 218
- **Types**: result, citation-grounded
- **Excerpt**: «Se documentaron **17 empresas autorizadas** a importar y comercializar vehículos […] (BDC One 14.849–31.478 EUR; Dongfeng desde 21.900 EUR; Finauto desde 15.500 EUR; ATR Export con 46 modelos)»
- **Restated**: El marco regulatorio documenta 17 importadores autorizados y cuatro referencias de precio en EUR.
- **Notes**: Coherente con 154 y con el storytelling (1903, «17 empresas autorizadas»).

### C017 — 409 resultados, 400 únicos y 35 sitios inventariados

- **File**: `INFORME_TECNICO.md` §5 (80, 222)
- **Lines**: 80, 222
- **Types**: result
- **Excerpt**: «Se consolidaron **409 resultados, 400 únicos**. Se inventariaron **35 sitios** de compraventa»
- **Restated**: La fase de descubrimiento consolidó 409 resultados (400 únicos) e inventarió 35 sitios.
- **Notes**: Cifras ES/EN coincidentes.

### C018 — 40 sitios verificados y marketplaces con sección activa

- **File**: `INFORME_TECNICO.md` §5 (82, 224), §12 (153)
- **Lines**: 82, 153, 224
- **Types**: result
- **Excerpt**: «Se verificaron **40 sitios/URLs**. Marketplaces con sección activa: Autocubana (667 vehículos), iTENCEL (951), VentaCuba (801 carros/camionetas), Timbirichi (281 carros), Revolico (112 enlaces en la primera página), Cogetucarro (5.225 anuncios), Cubisima (155 fichas)»
- **Restated**: Se verificaron 40 URLs y se identificaron marketplaces con inventario real.
- **Notes**: ⚠️ **CONTRADICCIÓN de conteo**: el README (1623, 1678) habla de «8 marketplaces»; aquí se enumeran nueve contando Revolico, tratado después como fuente separada. ⚠️ Autocubana 667 y Timbirichi 281 (17/11) superan los 566 y 170 de 1156 (18/11).

### C019 — 14 organismos con competencia sobre el mercado

- **File**: `INFORME_TECNICO.md` §5 (84, 226)
- **Lines**: 84, 226
- **Types**: result
- **Excerpt**: «Se documentaron **14 organismos** con competencia sobre el mercado: Consejo de Ministros/Estado, MINCEX, MINCIN, MITRANS, CEMA, MFP, ONAT, Aduana General, BCC, MININT, MINJUS, MEP, MINREX y MINSAP.»
- **Restated**: El corpus documenta 14 organismos estatales con competencia normativa.

### C020 — 61 repositorios clonados, 92 proyectos CAPTCHA, 9 seleccionados

- **File**: `INFORME_TECNICO.md` §6 (88, 230)
- **Lines**: 88, 230
- **Types**: result
- **Excerpt**: «Se clonaron **61 repositorios** en `Auxiliares/Repositorios` con `--depth 1` (2,2 GB, 61 entradas `OK`) […] Se clasificaron **92 proyectos** de CAPTCHA […] y se seleccionaron 9.»
- **Restated**: La infraestructura incluye 61 clones y una clasificación de 92 proyectos anti-CAPTCHA de los que 9 se adoptaron.
- **Notes**: Coherente con 1368 («33 repositorios auxiliares, 7 cubanos»), subconjunto posterior.

### C021 — Versiones fijadas del entorno de scraping

- **File**: `INFORME_TECNICO.md` §6 (90, 232)
- **Lines**: 90, 232
- **Types**: result
- **Excerpt**: «Se creó `Auxiliares/.venv` con patchright 1.64.4, PyPasser 1.1.0, Scrapling 0.5.1, ddddocr 1.6.1, playwright 1.65.2, curl_cffi 0.17.0 […] onnxruntime 1.32.0, ddgs 9.16.1 y tenacity 9.2.1.»
- **Restated**: El entorno declara once dependencias con versiones concretas y usa Chromium del sistema más FlareSolverr 3.5.2.
- **Notes**: ⚠️ 1370 añade un segundo entorno `Auxiliares/.venv-py`; el README (1640) usa `.venv-py`, no `.venv`.

### C022 — Tres búsquedas de corpus con regla de parada a los 10 páginas

- **File**: `INFORME_TECNICO.md` §7 tabla (98–102, EN 240–244)
- **Lines**: 98, 102, 240, 244
- **Types**: result, methodological
- **Excerpt**: «| `mercado automovilistico trabajos investigativos` | 112 | 1.086 | 11 | página 19 |»
- **Restated**: Las tres búsquedas produjeron 1.086, 226 y 230 resultados, con 11, 2 y 10 trabajos útiles.
- **Notes**: §12 (156) atribuye a esta regla no haber consumido resultados repetidos.

### C023 — Descargas del corpus: 93/17, 23/10 y 78/36

- **File**: `INFORME_TECNICO.md` §7 (104, EN 246)
- **Lines**: 104, 246
- **Types**: result
- **Excerpt**: «descarga inicial **93 OK / 17 fallos**, rentabilidad **23 OK / 10 fallos**, calidad/precio **78 OK / 36 fallos**»
- **Restated**: Las tres campañas registraron 93, 23 y 78 aciertos, con 17, 10 y 36 fallos.

### C024 — Esquema SQLite por tienda con 30 campos estructurados

- **File**: `INFORME_TECNICO.md` §8 (108, 250); §20 (902)
- **Lines**: 108, 250, 902
- **Types**: definitional
- **Excerpt**: «una tabla `vehiculos`: identificación (`url`, `shop`, `title`, `status`, `scraped_at`), metadatos y 30 campos estructurados […] además de campos sin normalizar»
- **Restated**: Cada tienda usa una base SQLite con tabla `vehiculos` de 30 campos estructurados más campos crudos.

### C025 — 11 bases preparadas y 256 filas en la fase 6

- **File**: `INFORME_TECNICO.md` §9 tabla (112–126, EN 254–268)
- **Lines**: 112, 126, 254, 268
- **Types**: result
- **Excerpt**: «Se prepararon 11 bases y se obtuvieron **256 filas**»
- **Restated**: La captura inicial rindió 256 filas en 11 bases; Chinautos (70), AGN Motors (60), Dongfeng (45) y Finauto (45) concentran el volumen.
- **Notes**: Coincide con README (1623, 1679). ⚠️ La tabla da 109 filas con precio de 256; la frase «mejor densidad: […] Chinautos Cuba» (128) incluye a Chinautos con 0 precios.

### C026 — Exclusiones técnicas de carrosw, LlamaCuba y SASA/DIVEP

- **File**: `INFORME_TECNICO.md` §9 (128, EN 270)
- **Lines**: 128, 270
- **Types**: result
- **Excerpt**: «Excluidas por bloqueo técnico: carrosw (HTTP 403 con Bot Verification), LlamaCuba (timeout) y SASA/DIVEP (sin catálogo).»
- **Restated**: Tres fuentes quedaron fuera por bloqueo o ausencia de catálogo, sin fabricar contenido.
- **Notes**: Coherente con 147 y README 1772.

### C027 — Git LFS 3.8.1 y retención del esquema de partes

- **File**: `INFORME_TECNICO.md` §30 (1006–1012)
- **Lines**: 1006, 1012
- **Types**: methodological
- **Excerpt**: «Se instaló **Git LFS 3.8.1** y se activó en el repositorio. `.gitattributes` marca `*.sqlite`, `*.sqlite-wal` y `*.sqlite-shm` con `filter=lfs diff=lfs merge=lfs -text`»
- **Restated**: Los SQLite se gestionan con LFS 3.8.1, manteniendo el esquema de partes como respaldo auditable.
- **Notes**: La cuota LFS se advierte como riesgo (1010).

### C028 — Rango temporal Revolico y limpieza de 9.957 anuncios

- **File**: `INFORME_TECNICO.md` §31 (1016–1020)
- **Lines**: 1016, 1020
- **Types**: result
- **Excerpt**: «La limpieza general sobre 9.957 anuncios conservó **548 autos** y registró 9.409 exclusiones (9.316 no vehículo 4+ ruedas, 93 sin datos necesarios).»
- **Restated**: Sobre 9.957 anuncios se conservaron 548 autos; 9.409 exclusiones se registraron, ninguna por fecha.
- **Notes**: Aritmética consistente (9.316+93=9.409; 9.957−9.409=548). ᵛ

### C029 — 119 canales de Telegram y 54 anuncios en la BD compartida

- **File**: `INFORME_TECNICO.md` §29 (992–1002)
- **Lines**: 992, 1002
- **Types**: result
- **Excerpt**: «Objetivo de 100 canales de referencia superado (119). El descubrimiento usa 26 búsquedas en tgden.com y valida cada usuario con `t.me/s/`»
- **Restated**: La BD contiene 119 canales (4 con contexto automotriz) y 54 anuncios marcados `es_auto`.
- **Notes**: Coherente con 981 («152 mensajes, 54 anuncios»).

### C030 — Primera ejecución del pipeline de rentabilidad

- **File**: `INFORME_TECNICO.md` §34 tabla (1072–1085)
- **Lines**: 1072, 1085
- **Types**: result
- **Excerpt**: «| Filas ingeridas | 972 (716 Revolico + 256 concesionarios) | […] | Precio mediano usado | 24.000 USD | […] | Anomalías | 17 |»
- **Restated**: La primera corrida ingirió 972 filas, conservó 499 limpias (497 usados) y estimó −5,43 % anual con 328 observaciones OLS.
- **Notes**: ᵛ Corrida fundacional superada por §59; 24.000 USD y 32 marcas frente a 21.000 USD y 50 marcas vigentes.

### C031 — Brecha frente a Egipto: 23.500 anuncios

- **File**: `INFORME_TECNICO.md` §34 (1089), §71.1 (1522); `PRESENTACION_STORYTELLING.md` 1935
- **Lines**: 1089, 1522, 1935
- **Types**: result, contextual
- **Excerpt**: «Egipto tiene 23.500 anuncios, historial mensual de precios, HP y kilometraje estructurados, ANOVA/OLS/VIF, Tableau y Power BI.»
- **Restated**: El baseline egipcio supera al proyecto en volumen (23.500 frente a 2.174/2.177), historial mensual y variables estructuradas.
- **Notes**: Cifra repetida de forma consistente en tres archivos.

### C032 — La app Circuitos Habana hace scraping del canal público de Telegram

- **File**: `INFORME_TECNICO.md` §35 (1097–1103)
- **Lines**: 1097, 1103
- **Types**: result, citation-grounded
- **Excerpt**: «La app **no usa una API privada**: hace scraping del canal público de Telegram `https://t.me/s/EmpresaElectricaDeLaHabana` con Jsoup y User-Agent de Chrome.»
- **Restated**: El APK descompilado revela paginación `?before=<message_id>`, hasta 16 páginas/300 mensajes/8 días y filtrado por palabras clave.
- **Notes**: Coherente con 1436 y storytelling 1906.

### C033 — Docker no arranca sin root y Overpass no devuelve talleres en Cuba

- **File**: `INFORME_TECNICO.md` §36 (1113–1114)
- **Lines**: 1113, 1114
- **Types**: result
- **Excerpt**: «Overpass/OSM fue consultado dos veces; no devuelve `shop=car`, `shop=car_repair` ni `charging_station` etiquetados en Cuba, así que no hay datos geográficos útiles de ahí.»
- **Restated**: En la primera consulta OSM/Overpass no aportó talleres ni cargadores etiquetados en Cuba.
- **Notes**: ⚠️ **CONTRADICCIÓN aparente con 1183**: allí Overpass devuelve «137 gasolineras». Son etiquetas distintas, pero 1114 dice «no hay datos geográficos útiles» sin salvedad.

### C034 — Coordenadas de concesionarios extraídas de mapas incrustados

- **File**: `INFORME_TECNICO.md` §36 (1115)
- **Lines**: 1115
- **Types**: result
- **Excerpt**: «BDC One: 23.1155203,-82.3596368 y 23.0992805,-82.3050631; Dongfeng: 23.1250339,-82.4227564»
- **Restated**: Se obtuvieron tres pares de coordenadas desde los sitios de BDC One y Dongfeng, más una dirección geocodificada.
- **Notes**: Coincide con storytelling 1919.

### C035 — Infraestructura EV: 11 estaciones solares y 21 de CIMEX+MITRANS

- **File**: `INFORME_TECNICO.md` §36 (1117); `PRESENTACION_STORYTELLING.md` 1923
- **Lines**: 1117, 1923
- **Types**: result
- **Excerpt**: «Dongfeng/NWI 11 estaciones solares (2026), CIMEX+MITRANS 21 estaciones (2025), primera estación rápida en Santa Clara (08/2026), conectores CCS2»
- **Restated**: Las fuentes documentan 32 estaciones de carga anunciadas (11+21) con conectores CCS2 mayoritarios.
- **Notes**: Difieren de las 12 referencias geolocalizadas (1185); el corpus no declara si son conjuntos distintos.

### C036 — Optimización de descargas: sesiones TLS por hilo y 6 workers

- **File**: `INFORME_TECNICO.md` §37 (1129–1131)
- **Lines**: 1129, 1131
- **Types**: methodological, result
- **Excerpt**: «`scrape_revolico.py` ahora usa una **sesión curl_cffi por hilo** (`threading.local`) con impersonación Chrome […] El servicio `revolico-revisar.service` pasó de 8 descargadores/4 procesadores a **20/8**»
- **Restated**: La optimización elevó los anuncios de 10.117 a 10.149 y los autos de 716 a 814 en minutos.
- **Notes**: ⚠️ **CONTRADICCIÓN con la conclusión §12 (155)**: «El scraping sostenible depende del ritmo, la sesión y la reanudación, **no principalmente del fingerprint TLS**», mientras aquí y en 2491 la impersonación de Chrome es la vía anti-403.

### C037 — 2.121 anuncios tras ampliar los límites de marketplaces

- **File**: `INFORME_TECNICO.md` §39 (1156–1157)
- **Lines**: 1156, 1157
- **Types**: result
- **Excerpt**: «Cogetucarro de 200 → **5.008**, Autocubana y Timbirichi a 40 páginas […] Autocubana pasó de 400 a **566** y Timbirichi de 110 a **170**, totalizando **2.121 anuncios**.»
- **Restated**: Tras ampliar límites, los marketplaces alcanzaron 2.121 anuncios, con 12 descargadores/8 procesadores en Revolico.
- **Notes**: ⚠️ Ver C018: 566 y 170 son inferiores a 667 y 281 de 82 (fechado un día antes).

### C038 — 137 gasolineras OSM, 12 referencias de carga y 18 precios de combustible

- **File**: `INFORME_TECNICO.md` §41 (1183–1187)
- **Lines**: 1183, 1187
- **Types**: result
- **Excerpt**: «**Overpass/OSM devolvió 137 gasolineras en La Habana** con coordenadas […] Se crearon `Data/mapas/gasolineras.csv` (137) y `Data/mapas/estaciones_carga.csv` (12)»
- **Restated**: La primera versión del mapa registró 137 gasolineras, 12 referencias de carga y 18 observaciones de precio (20/08–18/11/2026).
- **Notes**: ⚠️ **CONTRADICCIÓN con 1206**, que da 131 gasolineras como «estado final». ᵛ

### C039 — Suspensión de venta en CUP y liberalización del combustible

- **File**: `INFORME_TECNICO.md` §41 (1189), §43 (1218–1224); `PRESENTACION_STORYTELLING.md` 1835–1837
- **Lines**: 1189, 1835, 1837
- **Types**: result, citation-grounded
- **Excerpt**: «desde 07/02/2026 la venta oficial en CUP está suspendida y el combustible se vende en USD vía Ticket; desde mayo cada importador fija su precio. La B94 informal pasó de 3.500–5.000 CUP (ago) a 7.000–8.000 CUP (sep 2026).»
- **Restated**: Desde el 7/02/2026 CIMEX suspendió la venta en CUP; desde el 15/05/2026 cada importador fija 1,80–2,60 USD/L y la B94 informal cotiza 7.000–8.000 CUP/L.
- **External evidence cited**: Cubadebate, Directorio Cubano, CubaTrámite (Circular 03/2026), D-Cuba
- **Notes**: Coherente entre §41 y §43; el storytelling precisa que no hubo resolución numerada nueva.

### C040 — Mapa unificado: 131 gasolineras, 12 cargas, 25 concesionarios, 22 talleres

- **File**: `INFORME_TECNICO.md` §42 (1197–1208); `Data/mapas/README.md` 2457–2467
- **Lines**: 1197, 1206, 1208, 2457, 2467
- **Types**: result
- **Excerpt**: «Estado final: **131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords) y 22 talleres (todos con coords)**.»
- **Restated**: `mapa_elementos.sqlite` es la fuente única con 131 gasolineras, 12 cargas, 25 concesionarios y 22 talleres, con colores negro/verde/azul/rojo.
- **Notes**: ⚠️ Ver C038 (137 gasolineras). El README de mapas no repite conteos, solo colores y símbolos.

### C041 — Premium frente a no premium: listas declaradas

- **File**: `INFORME_TECNICO.md` §48 (1269–1272); `PRESENTACION_STORYTELLING.md` 1885
- **Lines**: 1269, 1272, 1885
- **Types**: definitional
- **Excerpt**: «**Premium:** Mercedes-Benz, BMW, Audi, Lexus, Volvo, Porsche, Land Rover, Jaguar, Cadillac, Infiniti y Acura.»
- **Restated**: La narrativa usa dos grupos (11 premium frente al resto) mientras el modelo conserva tres niveles.
- **Notes**: La lista no premium de 1885 omite marcas añadidas en 1312 (BAIC, Opel, Volga, GAC…): posible desactualización menor.

### C042 — 648 repositorios reducidos a 36 relevantes

- **File**: `INFORME_TECNICO.md` §49 (1280–1286)
- **Lines**: 1280, 1286
- **Types**: result
- **Excerpt**: «usando 31 consultas en español e inglés […] Tras deduplicar se obtuvieron **648 repos**, de los que se depuraron **36 con relación directa o instrumental**»
- **Restated**: La búsqueda produjo 648 repos únicos, de los que 36 se consideraron relevantes.
- **Notes**: Coherente con 1292 (36 → 7 dedicados a autos).

### C043 — Consolidación de 25 tablas y 3.958 anuncios de referencia

- **File**: `INFORME_TECNICO.md` §50 (1292–1298); `README.md` 1681
- **Lines**: 1292, 1296, 1298, 1681
- **Types**: result
- **Excerpt**: «Se compararon 233 archivos de datos por hash y 76 CSV por contenido ordenado […] De los 3.958 anuncios, **369 ya estaban en nuestra base** y 3.589 son nuevos»
- **Restated**: `referencias_autos.sqlite` contiene 25 tablas no duplicadas, con 3.958 anuncios de los que 369 ya existían en el proyecto.
- **Notes**: Coherente con README 1630 (25 tablas).

### C044 — Encuesta de 33 personas y 16 de 18 rechazan pagar más de 4.000 USD

- **File**: `INFORME_TECNICO.md` §50 (1298); `PRESENTACION_STORYTELLING.md` 1909
- **Lines**: 1298, 1909
- **Types**: result
- **Excerpt**: «la encuesta con datos reales fue un Google Forms de 32 preguntas aplicado a 33 personas de 4 segmentos en un barrio de La Habana (17 de 18–25 prefieren eléctrico, pero 16 de 18 no pagarían más de 4.000 USD por uno)»
- **Restated**: La encuesta tiene 33 respuestas; 16 de 18 del segmento relevante no pagarían más de 4.000 USD por un eléctrico.
- **Notes**: Ver C015 para la discrepancia 17 vs 14.

### C045 — Deduplicación de `autos`: 814 filas → 744 únicos

- **File**: `INFORME_TECNICO.md` §51 (1308)
- **Lines**: 1308
- **Types**: result
- **Excerpt**: «La tabla se reconstruyó desde `anuncios` (fuente canónica): 814 filas con 748 IDs únicos → **744 autos únicos**. Se excluyeron 4 anuncios que no son autos»
- **Restated**: La tabla `autos` quedó en 744 filas únicas tras excluir cuatro IDs y crear `idx_autos_id`.
- **Notes**: Aritmética consistente (748−4=744). Cifra intermedia; la vigente es 974 (§59). ᵛ

### C046 — Reparación de `parse_price` y `parse_number`

- **File**: `INFORME_TECNICO.md` §51 (1310–1311); `MODELOS_Y_FUNCIONES.md` 2065–2066
- **Lines**: 1310, 1311, 2065, 2066
- **Types**: methodological, result
- **Excerpt**: «`parse_price` ahora interpreta separadores de miles (973 anuncios recuperados: 872 de iTENCEL, 99 de Cubisima, 2 de VentaCuba)»
- **Restated**: La normalización recuperó 973 anuncios y corrigió «80,000 km» de 80 a 80.000 km, cambiando la mediana a 32.569.
- **Notes**: Coherente con `kpis.csv` (`km_medianos=32569`).

### C047 — Canal local frente a importación

- **File**: `INFORME_TECNICO.md` §51 (1310), §58 (1400); `kpis_canal.csv`
- **Lines**: 1310, 1400
- **Types**: result, definitional
- **Excerpt**: «Se incorporó la columna `canal`: **1.301 anuncios locales y 672 de importación** (iTENCEL) […] La mediana local quedó en 21.000 USD.»
- **Restated**: El análisis separa local e importación; la corrida vigente contabiliza 1.483 locales y 691 de importación.
- **Notes**: ⚠️ 1.301/672 (2.653) superan los 2.014 limpios de §58: capa previa a deduplicación sin explicitar. ⚠️ **CONTRA CSV**: `kpis_canal.csv` da 1.486 locales y 1.465 usados locales, frente a 1.483 y 1.462 del texto.

### C048 — 25 fuentes adicionales y hallazgo de la resolución derogada

- **File**: `INFORME_TECNICO.md` §52 (1322–1334)
- **Lines**: 1322, 1326, 1332, 1334
- **Types**: result
- **Excerpt**: «El resultado está en `Data/fuentes-adicionales-2026-11-20.md`: **25 fuentes** verificadas»
- **Restated**: Se verificaron 25 fuentes adicionales; la API del BCC es referencia oficial no usada en la conversión y la 312/2026 quedó derogada.
- **Notes**: Coherente con C010 y C011.

### C049 — Descarga íntegra de los 12 anuarios del ONEI

- **File**: `INFORME_TECNICO.md` §53 (1342–1348); `README.md` 1632
- **Lines**: 1342, 1348, 1632
- **Types**: result
- **Excerpt**: «se descargaron **todos los documentos enlazados**: 111 PDF, 7 RAR y 103 archivos Excel extraídos, unos 311 MB en total.»
- **Restated**: Se descargaron los 117 enlaces de documento de 12 anuarios (111 PDF + 7 RAR + 103 Excel extraídos) con SHA-256.
- **Notes**: ⚠️ 111+7+103=221, frente a «12 anuarios, 233 archivos» del README: diferencia de 12 sin explicar.

### C050 — 82 chunks de 10 MB con manifiesto SHA-256

- **File**: `INFORME_TECNICO.md` §54 (1354–1360); `README.md` 1692
- **Lines**: 1354, 1360, 1692
- **Types**: result, methodological
- **Excerpt**: «`Data/Revolico/revolico.sqlite` (849.465.344 bytes) se dividió en **82 chunks de 10 MB** […] La verificación de los 82 chunks dio OK.»
- **Restated**: La base de 849.465.344 bytes se divide en 82 fragmentos verificables y reconstruibles desde `MANIFEST.json`.
- **Notes**: Coherente con 2160 (849 MB) y 2412 (810 MB ≈ 849 Mi bytes).

### C051 — Auditoría de 15 fuentes web con 14 HTTP 200

- **File**: `INFORME_TECNICO.md` §55 (1366–1374)
- **Lines**: 1366, 1374
- **Types**: result
- **Excerpt**: «Se consultaron **15 fuentes web** (8 marketplaces, 7 fuentes oficiales y complementarias): 14 respondieron HTTP 200 y elTOQUE no respondió desde este entorno.»
- **Restated**: La auditoría cubrió 15 fuentes, con 14 respuestas HTTP 200 y una fallida (elTOQUE).
- **Notes**: Coherente con README 1772.

### C052 — Corrección de un `NameError` en `01_ingest.py`

- **File**: `INFORME_TECNICO.md` §55 (1372)
- **Lines**: 1372
- **Types**: methodological
- **Excerpt**: «La verificación del código detectó un `NameError` en `scripts/01_ingest.py` (`cfg` usado antes de importarse); se corrigió y se revalidó la importación»
- **Restated**: El bug de orden de importación fue corregido y `parse_price`/`parse_number` reverificadas.

### C053 — Reclasificación de URLs: 7 fuentes sin novedades, iTENCEL con 10

- **File**: `INFORME_TECNICO.md` §57 (1390–1392)
- **Lines**: 1390, 1392
- **Types**: result
- **Excerpt**: «Resultado: 7 fuentes sin enlaces nuevos; **iTENCEL mostró 10 anuncios nuevos** […] tras descartar una página de agrupación falsa.»
- **Restated**: La comparación de URL normalizadas detectó 10 anuncios nuevos solo en iTENCEL, sin modificar las bases hasta §58.
- **Notes**: Coherente con §58 (951→961).

### C054 — Sitio MkDocs con build estricto

- **File**: `INFORME_TECNICO.md` §61 (1426–1430)
- **Lines**: 1426, 1430
- **Types**: result
- **Excerpt**: «`mkdocs build --strict` termina sin errores ni enlaces rotos.»
- **Restated**: El sitio compila en modo estricto con navegación Diátaxis y sin enlaces rotos.
- **Notes**: ⚠️ Ver C003: la descripción del panel difiere de `AUTOMATIZACION.md` 2317.

### C055 — Factibilidad del timelapse eléctrico

- **File**: `INFORME_TECNICO.md` §62 (1436)
- **Lines**: 1436
- **Types**: result
- **Excerpt**: «Del APK se extrajeron 2.473 puntos, 244 circuitos y 166 polígonos de zonas […] en su primera corrida real capturó 40 mensajes […] 35 circuitos sin luz, 23 mixtos y 2 con luz»
- **Restated**: El canal público responde HTTP 200 y la primera corrida produjo 60 registros de estado de circuitos.
- **Notes**: 35+23+2=60, coherente con «40 mensajes» tras deduplicación.

### C056 — Reducción del repositorio de 20 GB a 10 GB

- **File**: `INFORME_TECNICO.md` §67 (1480–1482); `ESTRUCTURA_ESPACIO.md` 2406
- **Lines**: 1480, 2406
- **Types**: result
- **Excerpt**: «El repositorio pasó de 20 GB a 10 GB.»
- **Restated**: Tras la limpieza autorizada, el árbol local pasó de 20 GB a 10 GB, con leyes y herramientas mudadas a `~/Utilidades`.
- **Notes**: Coherente con el mapa de espacio («Proyecto (10 GB)»).

### C057 — Peso en GitHub y mapa de espacio

- **File**: `INFORME_TECNICO.md` §68 (1488); `ESTRUCTURA_ESPACIO.md` 2399–2401
- **Lines**: 1488, 2399, 2401
- **Types**: result
- **Excerpt**: «La API de GitHub reporta **205.002 KB (0,20 GB)** para el historial normal; […] En local, esa copia ocupa 3,3 GB con 174 archivos.»
- **Restated**: La API informa 0,20 GB de historial Git y 3,3 GB locales de objetos LFS, sin exponer el consumo remoto.

### C058 — VIF entre 1,12 y 1,40

- **File**: `INFORME_TECNICO.md` §60 (1418); `MODELOS_Y_FUNCIONES.md` 2116; `vif.csv`
- **Lines**: 1418, 2116
- **Types**: result
- **Excerpt**: «VIF <!-- kpi:vif_min -->1,12–<!-- kpi:vif_max -->1,40»
- **Restated**: Los factores de inflación de varianza oscilan entre 1,12 y 1,40.
- **Notes**: Coincide con `vif.csv` (mín 1,12 en `hp`, máx 1,40 en `mileage_km`).

### C059 — Líneas base predictivas: MAE 18.188,34 y 16.603,28 USD

- **File**: `INFORME_TECNICO.md` §71.1 (1520–1521, 1527); `baselines.csv`
- **Lines**: 1520, 1521, 1527
- **Types**: result
- **Excerpt**: «| Mediana global ( ingenua ) | […] | MAE <!-- kpi:mae_mediana_global -->18.188,34 USD sobre <!-- kpi:n_mediana_global -->1.462 anuncios |»
- **Restated**: La mediana global tiene MAE 18.188,34 USD y la mediana por marca 16.603,28 USD sobre 1.462 anuncios.
- **Notes**: ⚠️ **CONTRA CSV**: `baselines.csv` da **18.166,45** y **16.584,64** USD sobre **1.465** anuncios. `ARQUITECTURA_DATOS.md` 2172 las califica como predictivas, no experimentales.

### C060 — Ablación del término `hp`

- **File**: `INFORME_TECNICO.md` §71.2 (1531–1533); `MODELOS_Y_FUNCIONES.md` 2110; `modelo_muestra.csv`
- **Lines**: 1531, 1533, 2110
- **Types**: result, methodological
- **Excerpt**: «al retirarlo, la muestra pasa de 28 a 584 observaciones de 981 candidatas y el R² baja de 0,274 a 0,101.»
- **Restated**: Retirar `hp` aumenta la muestra de 28 a 586 y reduce el R² de 0,2744 a 0,1008.
- **Notes**: ⚠️ **CONTRA CSV**: 584/981 frente a 587/995 y 0,1005 en `modelo_muestra.csv`; ver C008.

### C061 — Intervalo bootstrap de la diferencia premium−económico

- **File**: `INFORME_TECNICO.md` §71.3 (1537); `comparaciones.csv`
- **Lines**: 1537
- **Types**: result
- **Excerpt**: «un intervalo bootstrap de la diferencia de medianas premium−económico de <!-- kpi:ci_bajo -->10.000 a <!-- kpi:ci_alto -->29.500 USD (`comparaciones.csv`, 2.000 réplicas)»
- **Restated**: El IC bootstrap de la diferencia de medianas premium−económico va de 10.000 a 29.500 USD con 2.000 réplicas.
- **Notes**: ⚠️ **CONTRA CSV**: `comparaciones.csv` da n=1.465 y estadístico 43.964, frente a H=44,313 del texto. ⚠️ **Tensión con C006**: el IC no cruza cero mientras el coeficiente premium del OLS es p=0,8753; el corpus no reconcilia ambos resultados.

### C062 — Sin diseño pareado: Kruskal-Wallis y Welch

- **File**: `INFORME_TECNICO.md` §71.3 (1537–1539); `MODELOS_Y_FUNCIONES.md` §3.4 (2124–2128)
- **Lines**: 1537, 2124, 2128
- **Types**: methodological
- **Excerpt**: «No hay diseño pareado: los anuncios son observaciones independientes, por lo que no se aplican Wilcoxon de pares ni t de diferencias; se usan Kruskal-Wallis y Welch para grupos independientes.»
- **Restated**: Los tests son de grupos independientes; Welch está codificado pero no se ejecuta en la corrida actual.

### C063 — Semilla `SEED = 20261127` declarada y propagada

- **File**: `INFORME_TECNICO.md` §71.5 (1552); `AUTOMATIZACION.md` 2313
- **Lines**: 1552, 2313
- **Types**: methodological
- **Excerpt**: «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga a cada etapa por la variable de entorno `PROYECTO_SEED`; antes se declaraba sin efecto.»
- **Restated**: La semilla se declara y propaga a todas las etapas del pipeline.
- **Notes**: ⚠️ **CONTRADICCIÓN entre archivos**: 2313 afirma que «solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas».

### C064 — Estimación de ancho de banda de los timers

- **File**: `INFORME_TECNICO.md` §65 (1462–1464); `AUTOMATIZACION.md` 2377–2384
- **Lines**: 1462, 2377, 2382
- **Types**: result
- **Excerpt**: «Estimación de red: **5–10 MB/mes** si no hay cambios y **50–90 MB/mes** con novedades.»
- **Restated**: El consumo mensual estimado es 5–10 MB sin cambios y 50–90 MB con novedades.
- **Notes**: ⚠️ **CONTRADICCIÓN directa**: 2382 da «**~2–3 MB/mes**» y «**~56–100 MB/mes**» para el mismo conjunto de jobs.

### C065 — Panel de 107 KB sin peticiones externas

- **File**: `AUTOMATIZACION.md` 2317
- **Lines**: 2317
- **Types**: result, methodological
- **Excerpt**: «antes hacían falta los 6 HTML de Plotly (168 KB) más ~4,5 MB de JavaScript remoto por visita […] ahora un solo archivo de **107 KB** sin peticiones externas funciona por `file://` y en 3G.»
- **Restated**: El panel consume 107 KB y cero peticiones externas, frente a ~4,7 MB de la versión anterior.
- **Notes**: ⚠️ Ver C003 y C054: 1428 sigue describiendo seis gráficos Plotly copiados al sitio.

### C066 — DuckDB desinstalado pero bloquea por `SIGILL`

- **File**: `INFORME_TECNICO.md` §34 (1068), §66 (1472); `ARQUITECTURA_DATOS.md` 2178, 2224; `ESTRUCTURA_ESPACIO.md` 2429
- **Lines**: 1068, 1472, 2178, 2224, 2429
- **Types**: result
- **Excerpt**: «`duckdb` se desinstaló porque produce `Illegal instruction` en esta CPU; se usa Parquet + Pandas en su lugar.»
- **Restated**: DuckDB no es usable en esta CPU y la fase 1 se implementa con pyarrow/pandas.
- **Notes**: ⚠️ **CONTRADICCIÓN aparente**: 1068 dice «se desinstaló», pero 2429 lo cuenta entre las bibliotecas del entorno en uso que ocupan 66 MB.

### C067 — Formato Parquet compacto: 849 MB → 27,5 MB

- **File**: `ARQUITECTURA_DATOS.md` 2157–2166
- **Lines**: 2157, 2160, 2166
- **Types**: result, methodological
- **Excerpt**: «Medición real: **849 MB → 27,5 MB** (10.379 anuncios, 974 autos, 23.697 imágenes, 14.512 revisiones, 12.538 teléfonos y 716 precios), con las mismas filas, columnas y valores»
- **Restated**: La exportación Parquet reduce la base de 849 MB a 27,5 MB sin pérdida de filas ni columnas.
- **Notes**: Coherente con README 1630 y con 1131 (10.149 en corrida anterior).

### C068 — Validación de calidad: 2.174 filas limpias, 0 inválidos

- **File**: `AUTOMATIZACION.md` 2364
- **Lines**: 2364
- **Types**: result
- **Excerpt**: «Corrida vigente: 2.174 filas limpias, 0 inválidos; la corrida de 2.014 filas quedó registrada como estado anterior.»
- **Restated**: `validar_calidad.py` no encontró filas inválidas en la corrida de 2.174 registros.
- **Notes**: ⚠️ **CONTRA CSV**: `kpis.csv` da 2.177 filas; ver C009.

### C069 — Reglas de particionamiento y watermark

- **File**: `ARQUITECTURA_DATOS.md` 2185, 2196–2201
- **Lines**: 2185, 2196, 2199, 2201
- **Types**: methodological
- **Excerpt**: «El watermark se actualiza en la misma transacción que el KPI. Si la corrida muere, el watermark no avanza.»
- **Restated**: El diseño prevé escrituras solo del delta con watermark transaccional y umbrales de higiene (100 MB por partición, <2.000 archivos).
- **Notes**: Diseño propuesto (fase 2), no implementación verificada; 2224 lo declara «Fase 0–1 de diseño».

### C070 — Cuarentena antes que borrado y dead-man's switch

- **File**: `AUTOMATIZACION.md` 2339, 2365–2367
- **Lines**: 2339, 2365
- **Types**: methodological
- **Excerpt**: «Los registros inválidos van a **cuarentena** (`Data/_cuarentena/<fecha>/`), nunca se borran. Si el ratio de rechazo > 10 % el job falla; entre 5 y 10 % solo avisa.»
- **Restated**: Los datos inválidos se aíslan, nunca se eliminan, y `SALUD.md` marca periodos perdidos.
- **Notes**: Coherente con 1462 (`salud.py` distingue `SIN DATOS` de `STALE`).

### C071 — Timers activos y Linger=yes

- **File**: `INFORME_TECNICO.md` §65 (1462–1464); `AUTOMATIZACION.md` 2360–2369
- **Lines**: 1462, 2360, 2367, 2369
- **Types**: result
- **Excerpt**: «Se activaron cinco timers `precio-*` (circuitos, calidad, salud, análisis y sitio) con `Linger=yes`, envoltorio `run_step.sh` con `flock` y estado atómico»
- **Restated**: Cinco timers están habilitados con `Linger=yes`, `flock` y estados atómicos; `push-final` fue detenido tras 8 reinicios.
- **Notes**: Coherente con 1454 y 1470.

### C072 — Revolico cada 10 minutos y corrección de enlaces `pending`

- **File**: `INFORME_TECNICO.md` §66 (1470–1472); `ARQUITECTURA_DATOS.md` 2222
- **Lines**: 1470, 1472, 2222
- **Types**: result, methodological
- **Excerpt**: «El primer debug reveló que 3.351 enlaces `es_auto_candidato=0` quedaban `pending` para siempre: se marcan `rechazado` y se excluyen del conteo de salida»
- **Restated**: El job marca como rechazados los 3.351 enlaces no-auto atascados y guarda lote, snapshot y partes al recibir `SIGTERM`.
- **Notes**: Coherente con 1131.

### C073 — Evolución del conteo de anuncios y autos de Revolico

- **File**: `INFORME_TECNICO.md` §15 (800), §16 (816), §24 (942), §37 (1131); `README.md` 1630
- **Lines**: 800, 816, 942, 1131, 1630
- **Types**: result
- **Excerpt**: «El scraper había ampliado la BD de 3.682 a **6.332 anuncios** (520,6 MB) antes de detenerse»
- **Restated**: La BD pasó de 3.682 a 6.332, luego 6.334, 10.149 y finalmente 10.379 anuncios, con autos de 304 a 974.
- **Notes**: Secuencia histórica consistente; cada cifra está fechada. ᵛ

### C074 — Umbral de 4.000 anuncios sin revisar

- **File**: `INFORME_TECNICO.md` §27 (970–973)
- **Lines**: 970, 973
- **Types**: result
- **Excerpt**: «cuando `anuncios WHERE pagina_revisada=0` llega a **4.000** (configurable con `REVISAR_UMBRAL`), el aviso lanza `revolico-revisar.service`»
- **Restated**: El aviso de cada 10 minutos dispara el drenado de colas al alcanzar 4.000 anuncios sin revisar.
- **Notes**: Estado entonces: 3.623 sin revisar, bajo el umbral. ᵛ

### C075 — Supuesto de anuncio activo y de catálogo disponible

- **File**: `INFORME_TECNICO.md` §23 (932), §25 (950)
- **Lines**: 932, 950
- **Types**: methodological
- **Excerpt**: «todos los registros tienen `status=PUBLISHED` y página verificada en la captura, por lo que se asume que son comprables; no se comprueba disponibilidad en tiempo real.»
- **Restated**: Los anuncios se tratan como comprables por su estado `PUBLISHED`; los catálogos se suponen disponibles y publicados el día de captura.

### C076 — Cuatro fuerzas invisibles: divisa, reglas, luz, expectativas

- **File**: `PRESENTACION_STORYTELLING.md` 1895–1909; `INFORME_TECNICO.md` §51 (1314)
- **Lines**: 1895, 1909, 1314
- **Types**: result, contextual
- **Excerpt**: «Debajo hay cuatro corrientes que mueven el precio: […] La divisa […] Las reglas […] La luz […] Las expectativas»
- **Restated**: El relato organiza la explicación del precio en cuatro capas verificables en el corpus.
- **Notes**: Cuarta fuerza añadida en §51 tras la reconciliación de la encuesta.

### C077 — Cobertura de campos derivados en el análisis inicial

- **File**: `INFORME_TECNICO.md` §22 (923), §24 (940)
- **Lines**: 923, 940
- **Types**: result
- **Excerpt**: «Cobertura de campos derivados: marca 68,4 %, año 63,5 %, km 6,2 % (heurísticos, extraídos solo de título/descripción).»
- **Restated**: El análisis inicial sobre 323 autos cubría 68,4 % de marca, 63,5 % de año y 6,2 % de kilómetro.
- **Notes**: ᵛ Base del posterior reporte de pérdida de muestra como hallazgo (C002).

### C078 — Los JSON de Revolico no traen año, km, marca ni modelo estructurados

- **File**: `INFORME_TECNICO.md` §24 (940–942)
- **Lines**: 940, 942
- **Types**: result
- **Excerpt**: «**No hay claves estructuradas de año, kilometraje, marca, modelo, combustible ni transmisión**: por eso `anio_est`, `marca_est` y `km_est` se derivan con regex del texto visible»
- **Restated**: Los 6.334 anuncios solo traen estructurados precio, moneda, estado, fecha y geografía; el resto se infiere por regex.
- **Notes**: Coherente con C077 y con 2068.

### C079 — Oportunidades infravaloradas y anomalías vigentes

- **File**: `INFORME_TECNICO.md` §59 (1408); `PRESENTACION_STORYTELLING.md` 1855, 1873; `MODELOS_Y_FUNCIONES.md` 2134; `infravalorados.csv`, `anomalias.csv`
- **Lines**: 1408, 1855, 1873, 2134
- **Types**: result
- **Excerpt**: «<!-- kpi:grupos_benchmark -->114 grupos comparables y <!-- kpi:anomalias -->89 anomalías»
- **Restated**: La corrida vigente identifica 30 infravalorados y 89 anomalías entre precio y kilometraje.
- **Notes**: ⚠️ **CONTRA CSV**: `anomalias.csv` tiene **90** filas de datos (frente a 89); `infravalorados.csv` tiene 30 y `benchmark.csv` 114, coherentes. ⚠️ **CONTRADICCIÓN histórica**: 1235 dice «30 infravalorados, **66 anomalías**». ᵛ

### C080 — Reglas de anomalía y descuento por comparable

- **File**: `MODELOS_Y_FUNCIONES.md` 2084–2087, 2132–2136
- **Lines**: 2084, 2087, 2132, 2136
- **Types**: definitional, methodological
- **Excerpt**: «`km_anormal`: `km_per_year > 40.000` o `< 500`. […] `precio_atipico`: precio por debajo del percentil 1 o por encima del percentil 99.»
- **Restated**: Las anomalías se señalan con umbrales de km/año y percentiles 1/99, sin eliminar filas del análisis principal.
- **Notes**: Coherente con la definición de infravalorados (`descuento_pct`, grupos ≥2 anuncios). En `anomalias.csv` aparecen filas con `mileage_km=0` marcadas como anormales, lo que mezcla missing con extremo.

### C081 — Requisitos de significancia del OLS

- **File**: `MODELOS_Y_FUNCIONES.md` 2099, 2108
- **Lines**: 2099, 2108
- **Types**: methodological
- **Excerpt**: «Solo se incluye un término si hay más de 30 observaciones no nulas, y el modelo exige más de 30 filas.»
- **Restated**: El modelo exige más de 30 filas para estimarse.
- **Notes**: ⚠️ **CONTRADICCIÓN interna**: el modelo completo se reporta con **28 observaciones** (2108 y `modelo_muestra.csv`), por debajo del umbral declarado.

### C082 — Licencia declarada frente a licencia pendiente

- **File**: `README.md` 1768; `INFORME_TECNICO.md` §71.5 (1552), §71.15 (1564)
- **Lines**: 1552, 1564, 1768
- **Types**: definitional
- **Excerpt**: «Licencia: código MIT y datos derivados CC BY 4.0; las fuentes de terceros se rigen por sus propias condiciones.»
- **Restated**: El README declara licencia MIT/CC BY 4.0.
- **Notes**: ⚠️ **CONTRADICCIÓN directa**: 1552 dice «No se ha declarado todavía una licencia de datos o código» y 1564 repite «la licencia queda pendiente de declaración».

### C083 — Criterio de premium en la narrativa frente a los tres tiers del modelo

- **File**: `INFORME_TECNICO.md` §48 (1272); `MODELOS_Y_FUNCIONES.md` 2072
- **Lines**: 1272, 2072
- **Types**: definitional
- **Excerpt**: «El modelo econométrico conserva sus tres niveles (`premium`, `medio`, `económico`); la narrativa usa solo dos grupos para ser legible.»
- **Restated**: La narrativa colapsa tres tiers en dos grupos sin alterar el modelo.
- **Notes**: Coherente con `modelo_depreciacion.csv`, que conserva tres dummies.

### C084 — Declaración de uso de IA con rastro en `reviews/`

- **File**: `INFORME_TECNICO.md` §69 (1498–1500); `README.md` 1770
- **Lines**: 1498, 1500, 1770
- **Types**: methodological
- **Excerpt**: «Las herramientas de IA […] se usaron en investigación, redacción, código y traducción. Cada cifra se contrastó contra los CSV versionados y las pruebas automatizadas»
- **Restated**: El uso de IA está declarado y las cifras se cotejaron contra CSV con registro en `reviews/`.
- **Notes**: ⚠️ **CONTRADICCIÓN material con el propio expediente**: el R² se corrigió (C004), pero 981/584 (C008) y H=44,313 (C007) siguen sin coincidir con los CSV actuales.

### C085 — Referencias verificadas frente a referencias incompletas

- **File**: `INFORME_TECNICO.md` §70 (1506–1508); `Data/referencias.md` 2500–2584; `README.md` 1755–1757
- **Lines**: 1506, 2500, 2505, 2527, 2580, 1755
- **Types**: citation-grounded
- **Excerpt**: «Referencias citadas y verificadas externamente durante la auditoría: Akerlof (1970) […] UK Department for Transport / DVLA […] ANFAC […] AEADE.»
- **Restated**: Solo cuatro fuentes se presentan como verificadas; las demás llevan `(metadata incomplete)`.
- **Notes**: ⚠️ **CONTRADICCIÓN interna**: `referencias.md` 2527 marca Hulten [12] como incompleta y 2580 a DfT/DVLA [39] como incompleta, mientras §70 afirma que DVLA está verificada; `README.md` 1716 incluye [12] entre «los más próximos».

### C086 — Eficiencia comparada de fuentes: Telegram MTProto > Facebook GQL > Selenium

- **File**: `INFORME_TECNICO.md` §15 (796–798)
- **Lines**: 796, 798
- **Types**: methodological, result
- **Excerpt**: «la ruta más eficiente es Telegram MTProto (`telethon`, ya integrado): sin navegador, con cursor incremental […] Le sigue Facebook GQL […] más rápido que Selenium. Para grupos de WhatsApp no existe API pública personal»
- **Restated**: Telegram MTProto es la vía más eficiente, Facebook GQL la segunda y Selenium el último recurso; WhatsApp requiere WAHA auto-hospedado.
- **Notes**: ⚠️ **CONTRADICCIÓN operativa**: §28 (979) implementó `scraper_telegram_publico.py` precisamente por falta de credenciales MTProto (`TELEGRAM_API_ID`/`HASH` vacías); la ruta «más eficiente» no era usable en ese momento.

### C087 — Pipeline de tres colas con commit cada 25 procesados

- **File**: `INFORME_TECNICO.md` §16 (808–818)
- **Lines**: 808, 812, 816, 818
- **Types**: methodological, result
- **Excerpt**: «separa el trabajo en tres etapas simultáneas con colas persistentes en `Data/Revolico/pipeline.sqlite` […] Cada **25 anuncios procesados** […] se hace un commit por lotes»
- **Restated**: El pipeline descubre, descarga y procesa en tres colas persistentes con commits cada 25 anuncios.
- **Notes**: Prueba con 1 página: 119 enlaces, 7 lotes, BD de 6.332 a 6.334 anuncios y de 304 a 317 autos. ᵛ

### C088 — Causa raíz del retraso en la clasificación

- **File**: `INFORME_TECNICO.md` §26 (957–966)
- **Lines**: 957, 966
- **Types**: result, methodological
- **Excerpt**: «Se identificó la causa del retraso en la clasificación: el timer ejecutaba `actualizar_revolico.py`, que solo corre el scraper y divide la BD, sin escribir nunca `autos`/`revision`.»
- **Restated**: El timer incorrecto explicaba por qué no se clasificaban anuncios; se sustituyó por `scrape_revolico_pipeline.py`.
- **Notes**: Prueba: 120 enlaces, 63 descartados tempranamente, 185 candidatos, autos 323→326.

### C089 — Sincronización de Revolico cada 10 minutos en partes de 16 MiB con hash

- **File**: `INFORME_TECNICO.md` §14 (785–792)
- **Lines**: 785, 792
- **Types**: methodological, result
- **Excerpt**: «Cada 10 minutos un timer de systemd ejecuta `Auxiliares/herramientas/actualizar_revolico.py`: corre el scraper incremental, divide la BD en partes de 16 MiB […] y actualiza esta fila.»
- **Restated**: La BD se versiona en partes de 16 MiB y se reconstruye verificando hash.
- **Notes**: ⚠️ Tensión con §54 (1354), que la divide en 82 chunks de 10 MB, y con 800, donde el timer estava detenido. Con scheme dual declarado (1006, «se conserva como respaldo»). ᵛ

### C090 — Renombre del repositorio en GitHub

- **File**: `INFORME_TECNICO.md` §40 (1167–1176)
- **Lines**: 1167, 1176
- **Types**: result
- **Excerpt**: «Con `gh repo rename` se cambió el nombre del repositorio remoto: antes: `CarlosAntonioAceaJimenezCD/autodecide-habana`; ahora: `CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba`.»
- **Restated**: El repositorio remoto pasó a llamarse `el-precio-de-moverse-en-cuba` y `gh` actualizó el remoto local.
- **Notes**: Coincide con la URL declarada en README 1625 y 1552. La carpeta local se mantiene con el nombre antiguo.

### C091 — Correcciones de `salud.py` y del capturador de circuitos

- **File**: `INFORME_TECNICO.md` §65 (1462); `AUTOMATIZACION.md` 2366
- **Lines**: 1462, 2366
- **Types**: result, methodological
- **Excerpt**: «`salud.py` ahora distingue `SIN DATOS` de `STALE` (antes generaba 10 alertas falsas) y el capturador escribe el ETag solo después del `commit` en SQLite (antes un 304 podía saltarse mensajes si una corrida moría a mitad de paginación).»
- **Restated**: Dos fallos latentes corregidos: 10 alertas falsas y pérdida de mensajes por ETag prematuro.
- **Notes**: Coherente con el capturador con ETag/Last-Modified de 2366 y con la advertencia de 2388 sobre la ventana de ~8 días.

## Contextual claims (30)

### C092 — Akerlof [1] y la asimetría de información

- **File**: `INFORME_TECNICO.md` §71.14 (1570); `Data/referencias.md` 2505
- **Lines**: 1570, 2505
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [1] | Asimetría de informaci | Akerlof (1970) | The Market for "Lemons": Quality Uncertainty and the Market Mech |»
- **Notes**: DOI 10.2307/1879431 verificado en OpenAlex; resumen indexado marcado incompleto.

### C093 — Lewis [2] sobre eBay Motors

- **File**: `INFORME_TECNICO.md` 1571; `Data/referencias.md` 2507
- **Lines**: 1571, 2507
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [2] | Asimetría de informaci | Lewis (2011) | Asymmetric Information, Adverse Selection and Online Disclosure: |»
- **Notes**: `Citada en el informe: no`.

### C094 — Peterson [3], selección adversa y patrones de reparación

- **File**: `INFORME_TECNICO.md` 1572; `Data/referencias.md` 2509
- **Lines**: 1572, 2509
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [3] | Asimetría de informaci | Peterson (2014) | Adverse selection in the used-car market: evidence from purchase |»

### C095 — Englmaier [4] sobre discontinuidades de precio

- **File**: `INFORME_TECNICO.md` 1573; `Data/referencias.md` 2511
- **Lines**: 1573, 2511
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [4] | Asimetría de informaci | Englmaier (2017) | Price Discontinuities in an Online Market for Used Cars |»

### C096 — Che [5], garantía y reputación del vendedor

- **File**: `INFORME_TECNICO.md` 1574; `Data/referencias.md` 2513
- **Lines**: 1574, 2513
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [5] | Asimetría de informaci | Che (2019) | Warranty, Seller Reputation, and Buyer Experience: Evidence From |»

### C097 — Wolf [6] y sistemas de reputación en subastas

- **File**: `INFORME_TECNICO.md` 1575; `Data/referencias.md` 2515
- **Lines**: 1575, 2515
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [6] | Asimetría de informaci | Wolf (2005) | Adverse Selection and Reputation Systems in Online Auctions: Evi |»

### C098 — Sultan [7], modelo con limones y arrendamiento

- **File**: `INFORME_TECNICO.md` 1576; `Data/referencias.md` 2517
- **Lines**: 1576, 2517
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [7] | Asimetría de informaci | Sultan (2009) | A model of the used car market with lemons and leasing |»

### C099 — Tilles [8], modelo markoviano de asimetría

- **File**: `INFORME_TECNICO.md` 1577; `Data/referencias.md` 2519
- **Lines**: 1577, 2519
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [8] | Asimetría de informaci | Tilles (2011) | A Markovian model market—Akerlof's lemons and the asymmetry of i |»

### C100 — Du [9], depreciación no lineal y heterogeneidad de marca

- **File**: `INFORME_TECNICO.md` 1558, 1578; `Data/referencias.md` 2521
- **Lines**: 1558, 1578, 2521
- **Types**: contextual, citation-grounded
- **Excerpt**: «Du y otros [9] modelan depreciación no lineal y heterogeneidad de marca con evaluación fuera de muestra; este informe no estima una tasa anual y reporta la pérdida de muestra como hallazgo.»
- **Notes**: Citada en §71.6 y §71.14.

### C101 — Kang [10] y los VE usados

- **File**: `INFORME_TECNICO.md` 1579; `Data/referencias.md` 2523
- **Lines**: 1579, 2523
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [10] | Modelos de precio, reg | Kang (2026) | The pricing of used electric vehicles via machine learning and h |»
- **Notes**: `(metadata incomplete: resumen no indexado)`.

### C102 — Miranda [11], depreciación en Emiratos

- **File**: `INFORME_TECNICO.md` 1580; `Data/referencias.md` 2525
- **Lines**: 1580, 2525
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [11] | Modelos de precio, reg | Miranda (2026) | Depreciation Patterns in the UAE Used Car Market: Evidence from |»

### C103 — Hulten [12], revisión crítica de precios hedónicos

- **File**: `INFORME_TECNICO.md` 1581; `Data/referencias.md` 2527
- **Lines**: 1581, 2527
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [12] | Modelos de precio, reg | Hulten (2003) | Price Hedonics: A Critical Review |»
- **Notes**: Ver C085: marcada incompleta en `referencias.md` pero incluida entre «los más próximos» en el README.

### C104 — Francke [13], heterogeneidad no observada

- **File**: `INFORME_TECNICO.md` 1582; `Data/referencias.md` 2529
- **Lines**: 1582, 2529
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [13] | Modelos de precio, reg | Francke (2020) | Modeling unobserved heterogeneity in hedonic price models |»

### C105 — Gegić [14], predicción con aprendizaje automático

- **File**: `INFORME_TECNICO.md` 1558, 1583; `Data/referencias.md` 2531
- **Lines**: 1558, 1583, 2531
- **Types**: contextual, citation-grounded
- **Excerpt**: «Gegić y otros [14] predicen precios con aprendizaje automático sobre catálogos estructurados; aquí las variables se extraen de anuncios en lenguaje libre, así que el aporte es de procedencia y normalización, no de algoritmo.»

### C106 — Mutİ [15] y Jin [16], regresión y ML sobre precios usados

- **File**: `INFORME_TECNICO.md` 1584–1585; `Data/referencias.md` 2533, 2535
- **Lines**: 1584, 1585, 2533, 2535
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [15] | Modelos de precio, reg | Mutİ (2023) | Using Linear Regression For Used Car Price Prediction |»
- **Notes**: `Citada en el informe: no` en ambos casos.

### C107 — Ahtesham [17] y Madhusudhanan [18]

- **File**: `INFORME_TECNICO.md` 1586–1587; `Data/referencias.md` 2537, 2539
- **Lines**: 1586, 1587, 2537, 2539
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [18] | Modelos de precio, reg | Madhusudhanan (2024) | ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing |»
- **Notes**: [18] verificada con 13 citas en OpenAlex y versión IEEE BigData 2024 (2539).

### C108 — Pal [19] y Arefin [20], Random Forest y Tesla

- **File**: `INFORME_TECNICO.md` 1588–1589; `Data/referencias.md` 2541, 2543
- **Lines**: 1588, 1589, 2541, 2543
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [20] | Modelos de precio, reg | Arefin (2021) | Second Hand Price Prediction for Tesla Vehicles |»
- **Notes**: [19] registra discrepancia de año: preprint 2017, publicación 2018.

### C109 — Krotov [21] y Brown [22], legalidad y ética del scraping

- **File**: `INFORME_TECNICO.md` 1590–1591; `Data/referencias.md` 2545, 2547
- **Lines**: 1590, 1591, 2545, 2547
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [21] | Ética, legalidad, proc | Krotov (2020) | Legality and Ethics of Web Scraping |»
- **Notes**: Ninguna marcada como citada en el informe.

### C110 — Priestley [23], Hohensinner [24] y Wenger [25]

- **File**: `INFORME_TECNICO.md` 1592–1594; `Data/referencias.md` 2549, 2551, 2553
- **Lines**: 1592, 1594, 2549, 2553
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [24] | Ética, legalidad, proc | Hohensinner (2026) | Tracing the Data Trail: A Survey of Data Provenance, Transparenc |»
- **Notes**: [24] es manuscrito enviado a ACM Computing Surveys.

### C111 — Muça [26], integración de datos públicos albaneses

- **File**: `INFORME_TECNICO.md` 1558, 1595; `Data/referencias.md` 2555
- **Lines**: 1558, 1595, 2555
- **Types**: contextual, citation-grounded
- **Excerpt**: «Muça, Bani y Alla [26] integran datos públicos albaneses por scraping; en este trabajo el énfasis está en la conversión con TRMI fechada y en auditar la procedencia.»

### C112 — Essien [27] y Paige [28], ética del scraping

- **File**: `INFORME_TECNICO.md` 1596–1597; `Data/referencias.md` 2557, 2559
- **Lines**: 1596, 1597, 2557, 2559
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [27] | Ética, legalidad, proc | Essien (2023) | The Ethics of Web Scraping In Research: A Review |»

### C113 — Vidal Alejandro [29], mercado informal de divisas en Cuba

- **File**: `INFORME_TECNICO.md` 1558, 1598; `Data/referencias.md` 2561
- **Lines**: 1558, 1598, 2561
- **Types**: contextual, citation-grounded
- **Excerpt**: «Vidal Alejandro y otros [29] estudian el mercado informal de divisas en Cuba; aquí esa tasa es una convención de conversión fechada, no el objeto de estudio.»

### C114 — Castro Fernández [30] y Ritter [31], contexto cubano

- **File**: `INFORME_TECNICO.md` 1599–1600; `Data/referencias.md` 2563, 2565
- **Lines**: 1599, 1600, 2563, 2565
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [30] | Cuba: divisas informal | Castro Fernández (2024) | Electromobility and Energy Transition in Cuba |»

### C115 — Ávila Castellanos [32], espera institucional por dólares

- **File**: `INFORME_TECNICO.md` 1601; `Data/referencias.md` 2567
- **Lines**: 1601, 2567
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [32] | Cuba: divisas informal | Ávila Castellanos (2024) | Currency exchange in post-ordenamiento Cuba: An exploration of i |»

### C116 — Guerra [33], Klein [34] y Srisan [35], propiedad y asequibilidad

- **File**: `INFORME_TECNICO.md` 1602–1604; `Data/referencias.md` 2569, 2571, 2573
- **Lines**: 1602, 1604, 2569, 2573
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [33] | Cuba: divisas informal | Guerra (2015) | The geography of car ownership in Mexico City: a joint model of |»
- **Notes**: Agrupadas en el clúster «Cuba: divisas informal» pese a tratar México, EE. UU. y seguros; clasificación discutible.

### C117 — Holtz [36], Etro [37] y Quariguasi [38], señales en marketplaces

- **File**: `INFORME_TECNICO.md` 1605–1607; `Data/referencias.md` 2575, 2577, 2579
- **Lines**: 1605, 1607, 2575, 2579
- **Types**: contextual, citation-grounded
- **Excerpt**: «| [36] | Señales de precio en m | Holtz (2020) | Reducing Interference Bias in Online Marketplace Pricing Experim |»
- **Notes**: [38] registra discrepancia de año (2015 en OpenAlex, 2016 en Crossref).

### C118 — DfT/DVLA [39], ANFAC [40] y AEADE [41] como fuentes institucionales

- **File**: `INFORME_TECNICO.md` 1608, 847, 851–852; `Data/referencias.md` 2580–2584
- **Lines**: 847, 851, 1608, 2580, 2584
- **Types**: contextual, citation-grounded
- **Excerpt**: «Los trabajos [1], [9], [14], [26] y [29] se discuten además en §71.6; el resto se registra aquí con su marcador numérico y se enlaza a `Data/referencias.md`.»
- **Notes**: 847 da la URL profunda de DVLA y la fecha 23/09/2026, contradiciendo parcialmente el flag de 2580.

### C119 — Clasificación de calidad por antigüedad según el estudio PUCE

- **File**: `INFORME_TECNICO.md` §17 (826), §19 (882)
- **Lines**: 826, 882
- **Types**: contextual, citation-grounded
- **Excerpt**: «Asimetría de información (Akerlof); clasificación de calidad por antigüedad (≤5 años alta, >5 años con defectos); encuesta a 130 comerciantes»
- **Notes**: Regla declarada como marco, no validada en la muestra cubana; 1887 la matiza.

### C120 — Marco genérico de ocho pasos adaptado a La Habana

- **File**: `INFORME_TECNICO.md` §19 (866–884), §20 (890)
- **Lines**: 866, 890, 884
- **Types**: methodological, contextual
- **Excerpt**: «Marco general (8 pasos, derivado de los trabajos revisados) […] Adaptación a Cuba / La Habana»
- **Notes**: ⚠️ §20 (895) aún lista la Resolución 312/2026 como vigente; ver C011.

### C121 — Definición de TRMI y glosario del README

- **File**: `README.md` 1759; `INFORME_TECNICO.md` §71.5 (1552)
- **Lines**: 1759, 1552
- **Types**: definitional
- **Excerpt**: «**Términos:** TRMI (tasa de cambio informal), KPI (indicador), OLS (mínimos cuadrados ordinarios), UTM (parámetros de seguimiento), E-E-A-T […] CDN […] long-form (texto extenso).»
- **Notes**: Definiciones operativas para C010 y C014.

## Contradicciones detectadas (resumen descriptivo)

| # | Afirmación A | Afirmación B / CSV | Archivos y líneas |
|---|---|---|---|
| 1 | H1 «controlando por antigüedad y kilometraje» | Kruskal-Wallis no ajustado, sin covariables | `INFORME_TECNICO.md` 30, 172 vs 2118–2122; `tests.csv` |
| 2 | H = 44,313; n = 1.462 | H = 43,964; n = 1.465 | `INFORME_TECNICO.md` 1418, 1537 vs `tests.csv`, `comparaciones.csv` |
| 3 | «981 candidatas», «584 observaciones», R² 0,101 | 993/586 en el texto; 995/587 y R² 0,1005 en el CSV | `INFORME_TECNICO.md` 1524, 1525, 1531 vs 1410, 1418, 2110; `modelo_muestra.csv` |
| 4 | 2.174 anuncios / 1.483 locales / 1.462 usados / media 28.201,06 | 2.177 / 1.486 / 1.465 / 28.201,68 | `README.md` 1653, `PRESENTACION_STORYTELLING.md` 1979–1997, `AUTOMATIZACION.md` 2364 vs `kpis.csv`, `kpis_canal.csv` |
| 5 | MAE 18.188,34 y 16.603,28 sobre 1.462 | 18.166,45 y 16.584,64 sobre 1.465 | `INFORME_TECNICO.md` 1520–1521 vs `baselines.csv` |
| 6 | 89 anomalías | 90 filas en `anomalias.csv`; 66 en la corrida intermedia | `INFORME_TECNICO.md` 1408, 1855, 2134 vs 1235; `anomalias.csv` |
| 7 | 312/2026 en el marco normativo | 312 derogada por 340 | `INFORME_TECNICO.md` 895 vs 1332, 154; `README.md` 1770 |
| 8 | Capítulo 13 ONEI «permite incorporar parque automotor, matriculaciones» | «No hay series de parque automotor ni de matriculaciones» | `INFORME_TECNICO.md` 1346 vs 1380 |
| 9 | Overpass «no hay datos geográficos útiles» | Overpass devuelve 137 gasolineras | `INFORME_TECNICO.md` 1114 vs 1183 |
| 10 | 137 gasolineras en el mapa | 131 gasolineras como «estado final» | `INFORME_TECNICO.md` 1185 vs 1206 |
| 11 | +21 % premium vigente | Prima premium no significativa (p=0,8753) | `INFORME_TECNICO.md` 1085, 1235 vs 1410, 2029; `modelo_depreciacion.csv` |
| 12 | IC bootstrap 10.000–29.500 USD | Coeficiente premium p=0,8753; no reconciliados | `INFORME_TECNICO.md` 1537 vs 2029; `comparaciones.csv` vs `modelo_depreciacion.csv` |
| 13 | «El modelo exige más de 30 filas» | Modelo completo con 28 observaciones | `MODELOS_Y_FUNCIONES.md` 2099 vs 2108; `modelo_muestra.csv` |
| 14 | Semilla «se propaga a cada etapa» | «Solo la consume `03c_comparaciones.py`» | `INFORME_TECNICO.md` 1552 vs `AUTOMATIZACION.md` 2313 |
| 15 | Red 5–10 / 50–90 MB por mes | Red ~2–3 / ~56–100 MB por mes | `INFORME_TECNICO.md` 1462 vs `AUTOMATIZACION.md` 2382 |
| 16 | Panel con seis gráficos Plotly | Panel único de 107 KB sin externos | `INFORME_TECNICO.md` 1428 vs `AUTOMATIZACION.md` 2317 |
| 17 | DuckDB «se desinstaló» | DuckDB ocupa 66 MB en el entorno en uso | `INFORME_TECNICO.md` 1068 vs `ESTRUCTURA_ESPACIO.md` 2429 |
| 18 | «No se ha declarado todavía una licencia» | «Licencia: código MIT y datos CC BY 4.0» | `INFORME_TECNICO.md` 1552, 1564 vs `README.md` 1768 |
| 19 | DVLA verificada externamente | `[39] (metadata incomplete: URL profunda no confirmada)` | `INFORME_TECNICO.md` 1506–1508, 847 vs `Data/referencias.md` 2580 |
| 20 | «Cada cifra se contrastó contra los CSV» | 981/584 y H=44,313 persisten en §71 | `INFORME_TECNICO.md` 1498 vs 1524, 1531, 1537 |
| 21 | 8 marketplaces / 2.232 anuncios | nueve marketplaces enumerados / 2.174 limpios | `README.md` 1623, 1678 vs `INFORME_TECNICO.md` 82, 153; `kpis.csv` |
| 22 | 17 de 18–25 prefieren eléctrico | 14 de 28 interesados | `INFORME_TECNICO.md` 1298 vs `PRESENTACION_STORYTELLING.md` 1909 (explicado por 1314) |
| 23 | Autocubana 667 / Timbirichi 281 (17/11) | 566 / 170 (18/11) | `INFORME_TECNICO.md` 82 vs 1156 |
| 24 | «El scraping no depende principalmente del fingerprint TLS» | Impersonación Chrome como vía anti-403 | `INFORME_TECNICO.md` 155 vs 1129, 2491 |
| 25 | 111 PDF + 7 RAR + 103 Excel = 221 | «12 anuarios, 233 archivos» | `INFORME_TECNICO.md` 1342 vs `README.md` 1632 |
| 26 | «La ruta más eficiente es Telegram MTProto» | Sin credenciales MTProto: se usa la vista pública | `INFORME_TECNICO.md` 796 vs 979 |
| 27 | Timer de 10 minutos activo con partes de 16 MiB | Timer detenido; esquema alternativo de 82 chunks de 10 MB | `INFORME_TECNICO.md` 785, 800 vs 1354 |

Cobertura completa: se inventariaron los 10 archivos concatenados (2.584 líneas). Sin truncamiento.




## Apéndice C — Literatura

# Literature Map — verificación de coherencia de las 41 referencias

## Alcance y método

Este artefacto cubre el encargo específico de la pasada diploma: verificar la
coherencia de las 41 referencias entre `README.md` (sección «Documentación»)
y `Data/referencias.md` dentro del documento auditado
`.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md`
(10 archivos, bloques `README.md` en §1619–1776 y `Data/referencias.md` en
§2496–2584). Como control adicional se cotejaron los archivos vivos
(`README.md`, `Data/referencias.md`, `INFORME_TECNICO.md`, ambos a 28/11/2026
11:30–11:32) y el mapa de origen declarado
(`reviews/informe-tecnico-2026-11-27.e2-literature.md`).

Convenciones:

- `P0NN` ≡ referencia `[N]` del documento; la numeración es la misma para
  preservar la trazabilidad con `Data/referencias.md`.
- No se ejecutaron búsquedas externas: el encargo es de coherencia interna, no
  de actualización bibliográfica. Por eso toda afirmación de verificación
  externa (OpenAlex/Crossref, conteos de citas, Indexación de resúmenes,
  fechas de publicación) se marca **no verificable desde el corpus** salvo
  que el propio corpus contenga la evidencia.
- `degraded: true`: 0 consultas frente al objetivo `Standard` de 25; V4/V5
  deben tratar el mapa como un inventario del documento, no como una búsqueda
  bibliográfica fresca.

## Clusters

Los clústeres y sus etiquetas se toman del catálogo del informe (§71.14 en el
corpus, §71.7 en los archivos vivos), no de una reclasificación nueva.

### Cluster 1 — Asimetría de información y mercado de usados (P001–P008)

**Query**: derivada del mapa de origen; no ejecutada en esta pasada
(`used car market asymmetric information adverse selection`).

#### P001 — The Market for "Lemons": Quality Uncertainty and the Market Mechanism
- **Authors**: Akerlof, G. A.
- **Year**: 1970
- **Venue**: The Quarterly Journal of Economics
- **Citations**: unknown (sin conteo declarado)
- **URL**: https://doi.org/10.2307/1879431
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [1]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`; la nota
  «identidad y DOI verificados en OpenAlex» es **no verificable desde el corpus**.
- **Coherencia**: entrada idéntica en ambos archivos del corpus; flag «sí»
  confirmado por menciones nominales en §17, §19 y §70. Marca
  `metadata incomplete` (resumen indexado no sustantivo) no verificable.

#### P002 — Asymmetric Information, Adverse Selection and Online Disclosure: The Case of eBay Motors
- **Authors**: Lewis, G. M.
- **Year**: 2011 (el propio registro explica la versión SSRN de 2010)
- **Venue**: American Economic Review
- **Citations**: unknown
- **URL**: https://doi.org/10.1257/aer.101.4.1535
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [2]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado (0 menciones nominales en el
  informe del corpus). La discrepancia 2010/2011 es **no verificable**.

#### P003 — Adverse selection in the used-car market: evidence from purchase and repair patterns in the Consumer Expenditure Survey
- **Authors**: Peterson, J. R.; Schneider, H. S.
- **Year**: 2014
- **Venue**: The RAND Journal of Economics
- **Citations**: unknown
- **URL**: https://doi.org/10.1111/1756-2171.12045
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [3]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P004 — Price Discontinuities in an Online Market for Used Cars
- **Authors**: Englmaier, F.; Schmöller, A.; Stowasser, T.
- **Year**: 2017
- **Venue**: Management Science
- **Citations**: unknown
- **URL**: https://doi.org/10.1287/mnsc.2016.2714
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [4]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P005 — Warranty, Seller Reputation, and Buyer Experience: Evidence From EBAY Used Car Auctions
- **Authors**: Che, X.; Katayama, H.; Lee, P.; Shi, N.
- **Year**: 2019
- **Venue**: The Journal of Industrial Economics
- **Citations**: unknown
- **URL**: https://doi.org/10.1111/joie.12213
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [5]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P006 — Adverse Selection and Reputation Systems in Online Auctions: Evidence from eBay Motors
- **Authors**: Wolf, J. R.; Muhanna, W. A.
- **Year**: 2005
- **Venue**: ICIS 2005 Proceedings (AIS Electronic Library)
- **Citations**: unknown
- **URL**: http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [6]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P007 — A model of the used car market with lemons and leasing
- **Authors**: Sultan, A.
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: unknown
- **URL**: https://doi.org/10.1080/00036840802314556
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [7]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P008 — A Markovian model market—Akerlof's lemons and the asymmetry of information
- **Authors**: Tilles, P. F. C.; Ferreira, F. F.; Francisco, G.; Pereira, C. de B.; Sarti, F. M.
- **Year**: 2011
- **Venue**: Physica A: Statistical Mechanics and its Applications
- **Citations**: unknown
- **URL**: https://doi.org/10.1016/j.physa.2011.03.007
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [8]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

### Cluster 2 — Modelos de precio, regresión y aprendizaje automático (P009–P020)

**Query**: derivada del mapa de origen; no ejecutada en esta pasada
(`hedonic used car price model machine learning`).

#### P009 — Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices
- **Authors**: Du, Z.; Yang, Z.; Zhang, Y.; Li, S.; Liu, Y.
- **Year**: 2026
- **Venue**: Advances in Economics, Management and Political Sciences
- **Citations**: unknown
- **URL**: https://doi.org/10.54254/2754-1169/2026.38524
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [9]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica en el corpus; flag «sí» confirmado por §71.6.
  Deriva en archivos vivos: `referencias.md` mantiene §71.14, inexistente,
  frente a §71.7 del README actualizado (hallazgo E2-02).

#### P010 — The pricing of used electric vehicles via machine learning and hedonic price model
- **Authors**: Kang, W.; Fu, X.
- **Year**: 2026
- **Venue**: Computers & Industrial Engineering
- **Citations**: unknown
- **URL**: https://doi.org/10.1016/j.cie.2026.111964
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [10]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado. `metadata incomplete`
  (resumen no indexado) no verificable desde el corpus.

#### P011 — Depreciation Patterns in the UAE Used Car Market: Evidence from Dubizzle Listings
- **Authors**: Miranda, A. M.; Alavi, A. B.; Gella, M. A.
- **Year**: 2026
- **Venue**: Journal of Business Insight and Innovation
- **Citations**: unknown
- **URL**: https://doi.org/10.63544/jbii.v5i6.110
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [11]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P012 — Price Hedonics: A Critical Review
- **Authors**: Hulten, C. R.
- **Year**: 2003
- **Venue**: Federal Reserve Bank of New York Economic Policy Review
- **Citations**: unknown
- **URL**: https://newyorkfed.org/research/epr/03v09n3/0309hult.pdf
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [12]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; en el corpus el flag «no» es correcto (0 menciones).
  En los archivos vivos §71.6 sí lo menciona: flag desactualizado (E2-04).
  `metadata incomplete` (PDF no extraído) no verificable.

#### P013 — Modeling unobserved heterogeneity in hedonic price models
- **Authors**: Francke, M.; Van de Minne, A.
- **Year**: 2020
- **Venue**: Real Estate Economics
- **Citations**: unknown
- **URL**: https://doi.org/10.1111/1540-6229.12320
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [13]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P014 — Car Price Prediction using Machine Learning Techniques
- **Authors**: Gegić, E.; Isaković, B.; Keco, D.; Mašetić, Z.; Kevrić, J.
- **Year**: 2019
- **Venue**: TEM Journal
- **Citations**: unknown
- **URL**: https://doi.org/10.18421/tem81-16
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [14]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica en el corpus; flag «sí» confirmado por §71.6.
  Deriva viva en la referencia cruzada (E2-02).

#### P015 — Using Linear Regression For Used Car Price Prediction
- **Authors**: Mutİ, S.; Yıldız, K.
- **Year**: 2023
- **Venue**: International Journal of Computational and Experimental Science and Engineering
- **Citations**: unknown
- **URL**: https://doi.org/10.22399/ijcesen.1070505
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [15]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P016 — Price Prediction of Used Cars Using Machine Learning
- **Authors**: Jin, C.
- **Year**: 2021
- **Venue**: IEEE ICESIT 2021
- **Citations**: unknown
- **URL**: https://doi.org/10.1109/icesit53460.2021.9696839
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [16]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P017 — Used Car Price Prediction with Pyspark
- **Authors**: Ahtesham, M.; Zulfiqar, J.
- **Year**: 2022
- **Venue**: Lecture Notes in Networks and Systems (Springer)
- **Citations**: unknown
- **URL**: https://doi.org/10.1007/978-3-031-01942-5_17
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [17]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P018 — ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing
- **Authors**: Madhusudhanan, K.; Behrens, G.; Stubbemann, M.; Schmidt-Thieme, L.
- **Year**: 2024
- **Venue**: arXiv:2403.03812; IEEE BigData 2024, Industry & Government Track
- **Citations**: 13 declaradas en `referencias.md` (supuestamente OpenAlex,
  27/11/2026) — **no verificable** y en contradicción con el mapa de origen,
  que registra `unknown` y `'Semantic Scholar devolvió 403'`.
- **URL**: https://arxiv.org/abs/2403.03812 · https://doi.org/10.1109/bigdata62323.2024.10825740
- **Layer**: L1 en esta pasada (el mapa de origen la había leído en L3)
- **Cited in document**: yes (flag)
- **Document reference**: [18]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`; contraste
  con `reviews/informe-tecnico-2026-11-27.e2-literature.md` P018.
- **Coherencia**: idéntica en el corpus, pero el flag «sí» es circular: la
  única aparición de «Madhusudhanan» en el informe es el catálogo que lista
  las 41 entradas (E2-03). Deriva viva en la referencia cruzada (E2-02).

#### P019 — How much is my car worth? A methodology for predicting used cars prices using Random Forest
- **Authors**: Pal, N.; Arora, P.; Sundararaman, D.; Kohli, P.; Palakurthy, S. S.
- **Year**: 2017 (preprint); 2018 (publicación, según la propia nota)
- **Venue**: arXiv:1711.06970 (FICC, Camera Ready)
- **Citations**: 96 declaradas en `referencias.md` — **no verificable**; el
  mapa de origen registra `unknown` (Semantic Scholar 403).
- **URL**: https://arxiv.org/abs/1711.06970 · https://doi.org/10.1007/978-3-030-03402-3_28
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [19]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`; contraste
  con P019 del mapa de origen.
- **Coherencia**: idéntica; flag «no» confirmado. Discrepancia de año
  declarada, no verificable desde el corpus.

#### P020 — Second Hand Price Prediction for Tesla Vehicles
- **Authors**: Arefin, S. E.
- **Year**: 2021
- **Venue**: arXiv:2101.03788
- **Citations**: 9 declaradas en `referencias.md` — **no verificable**; el mapa
  de origen registra `unknown` (Semantic Scholar 403).
- **URL**: https://arxiv.org/abs/2101.03788
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [20]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`; contraste
  con P020 del mapa de origen.
- **Coherencia**: idéntica; flag «no» confirmado.

### Cluster 3 — Ética, legalidad, procedencia y calidad de datos (P021–P028)

**Query**: derivada del mapa de origen; no ejecutada en esta pasada
(`web scraping research ethics data provenance quality`).

#### P021 — Legality and Ethics of Web Scraping
- **Authors**: Krotov, V.; Johnson, L.; Silva, L.
- **Year**: 2020
- **Venue**: Communications of the Association for Information Systems
- **Citations**: unknown
- **URL**: https://doi.org/10.17705/1cais.04724
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [21]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P022 — Web scraping for research: Legal, ethical, institutional, and scientific considerations
- **Authors**: Brown, M. A.; Gruen, A.; Maldoff, G.; Messing, S.; Sanderson, Z.; Zimmer, M. T.
- **Year**: 2025
- **Venue**: Big Data & Society
- **Citations**: unknown
- **URL**: https://doi.org/10.1177/20539517251381686
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [22]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P023 — A Survey of Data Quality Requirements That Matter in ML Development Pipelines
- **Authors**: Priestley, M.; O'Donnell, F.; Simperl, E. P. B.
- **Year**: 2023
- **Venue**: Journal of Data and Information Quality
- **Citations**: unknown
- **URL**: https://doi.org/10.1145/3592616
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [23]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» correcto en el corpus, desactualizado en
  los archivos vivos (§71.6 ampliado) — E2-04.

#### P024 — Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs
- **Authors**: Hohensinner, R.; Mutlu, B.; Mendoza Estrada, I. G.; Vukovic, M.; Kopeinik, S.; Kern, R.
- **Year**: 2026
- **Venue**: arXiv:2601.14311 (manuscrito enviado a ACM Computing Surveys)
- **Citations**: unknown
- **URL**: https://arxiv.org/abs/2601.14311
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [24]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» correcto en el corpus, desactualizado en
  vivo (E2-04). La condición de «enviado» es no verificable.

#### P025 — Data Isotopes for Data Provenance in DNNs
- **Authors**: Wenger, E.; Li, X.; Zhao, B. Y.; Shmatikov, V.
- **Year**: 2024
- **Venue**: Proceedings on Privacy Enhancing Technologies
- **Citations**: unknown
- **URL**: https://doi.org/10.56553/popets-2024-0024
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [25]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» correcto en el corpus, desactualizado en
  vivo (E2-04).

#### P026 — A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning
- **Authors**: Muça, M.; Bani, K.; Alla, A.
- **Year**: 2026
- **Venue**: International Journal of Advanced Computer Science and Applications
- **Citations**: unknown
- **URL**: https://doi.org/10.14569/ijacsa.2026.0170845
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [26]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica en el corpus; flag «sí» confirmado por §71.6.
  Deriva viva en la referencia cruzada (E2-02).

#### P027 — The Ethics of Web Scraping In Research: A Review
- **Authors**: Essien, I. A.; Adebayo, A. O.; Afuwape, A. A.; Eboseremen, B. O.; Oladega, F.; Soneye, O. M.
- **Year**: 2023
- **Venue**: Journal of Frontiers in Multidisciplinary Research
- **Citations**: unknown
- **URL**: https://doi.org/10.54660/.jfmr.2023.4.1.529-538
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [27]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P028 — The Legality and Ethics of Web Scraping in Archaeology
- **Authors**: Paige, J.
- **Year**: 2024
- **Venue**: Advances in Archaeological Practice
- **Citations**: unknown
- **URL**: https://doi.org/10.1017/aap.2023.42
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [28]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

### Cluster 4 — Cuba: divisas informales, contexto y fuentes institucionales (P029–P035, P039–P041)

**Query**: derivada del mapa de origen; no ejecutada en esta pasada
(`Cuba informal currency market used car ownership`).

Nota de cluster: el catálogo del informe asigna P039–P041 a este cluster,
aunque son fuentes británica y españolas; la etiqueta es del documento, no una
reclasificación de este mapa (hallazgo E2-07).

#### P029 — Using AI in the informal currency market: evidence from Cuba
- **Authors**: Vidal Alejandro, P.; Muñiz-Cuza, C. E.; Calas Torres, A.
- **Year**: 2024
- **Venue**: Applied Economics
- **Citations**: unknown
- **URL**: https://doi.org/10.1080/00036846.2024.2416091
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [29]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica en el corpus; flag «sí» confirmado por §71.6.
  Deriva viva en la referencia cruzada (E2-02).

#### P030 — Electromobility and Energy Transition in Cuba
- **Authors**: Castro Fernández, M.; Vilaragut Llanes, M.; Hernández, J. C.
- **Year**: 2024
- **Venue**: Sustainability
- **Citations**: unknown
- **URL**: https://doi.org/10.3390/su16229688
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [30]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P031 — Cuba's Underground Economy
- **Authors**: Ritter, A. R. M.
- **Year**: 2004
- **Venue**: RePEc (Carleton Economic Papers)
- **Citations**: unknown
- **URL**: https://ir.library.carleton.ca/pub/15983
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [31]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P032 — Currency exchange in post-ordenamiento Cuba: An exploration of institutional waiting for dollar purchases
- **Authors**: Ávila Castellanos, D. D.
- **Year**: 2024
- **Venue**: Revista Foro Cubano
- **Citations**: unknown
- **URL**: https://doi.org/10.22518/jour.rfc/2023.6a02
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [32]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P033 — The geography of car ownership in Mexico City
- **Authors**: Guerra, E.
- **Year**: 2015
- **Venue**: Journal of Transport Geography
- **Citations**: unknown
- **URL**: https://doi.org/10.1016/j.jtrangeo.2015.01.014
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [33]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P034 — Transitions into and out of Car Ownership among Low-Income Households in the United States
- **Authors**: Klein, N. J.; Basu, R.; Smart, M. J.
- **Year**: 2023
- **Venue**: Journal of Planning Education and Research
- **Citations**: unknown
- **URL**: https://doi.org/10.1177/0739456x231163755
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [34]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P035 — Auto insurance affordability and the gap in car ownership: An analysis of transportation burden
- **Authors**: Srisan, T.; Ong, P. M.; Bills, T. S.
- **Year**: 2026
- **Venue**: Transport Policy
- **Citations**: unknown
- **URL**: https://doi.org/10.1016/j.tranpol.2026.104491
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [35]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P039 — Vehicle statistics (GOV.UK)
- **Authors**: Department for Transport / DVLA
- **Year**: s.f.
- **Venue**: GOV.UK (sitio institucional)
- **Citations**: unknown
- **URL**: https://www.gov.uk/government/organisations/department-for-transport
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [39]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica en el corpus; flag «sí» confirmado por §18 y §70.
  `metadata incomplete` (URL profunda no confirmada) es verificable en el
  sentido de que solo se da la página del organismo; el contenido estadístico
  citado no es verificable desde el corpus (E2-07).

#### P040 — Informes del sector automotriz español
- **Authors**: ANFAC
- **Year**: s.f.
- **Venue**: anfac.com (sitio institucional)
- **Citations**: unknown
- **URL**: https://anfac.com/
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [40]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «sí» confirmado por §17/§18/§70. Ningún
  informe concreto se enlaza: no verificable (E2-07).

#### P041 — Estadísticas de matriculaciones
- **Authors**: AEADE
- **Year**: s.f.
- **Venue**: aeade.net (sitio institucional)
- **Citations**: unknown
- **URL**: https://www.aeade.net/
- **Layer**: L1
- **Cited in document**: yes
- **Document reference**: [41]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «sí» confirmado por §18/§70. Ninguna serie
  concreta se enlaza: no verificable (E2-07).

### Cluster 5 — Señales de precio en marketplaces (P036–P038)

**Query**: derivada del mapa de origen; no ejecutada en esta pasada
(`online marketplace pricing experiments product selection`).

#### P036 — Reducing Interference Bias in Online Marketplace Pricing Experiments
- **Authors**: Holtz, D.; Lobel, R.; Liskovich, I.; Aral, S.
- **Year**: 2020
- **Venue**: SSRN Electronic Journal
- **Citations**: unknown
- **URL**: https://doi.org/10.2139/ssrn.3583836
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [36]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P037 — Product Selection in Online Marketplaces
- **Authors**: Etro, F.
- **Year**: 2020
- **Venue**: Journal of Economics & Management Strategy
- **Citations**: unknown
- **URL**: https://doi.org/10.1111/jems.12428
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [37]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado.

#### P038 — Market prices of remanufactured, used and new items: Evidence from eBay
- **Authors**: Quariguasi Frota Neto, J.; Bloemhof-Ruwaard, J. M.; Corbett, C. J.
- **Year**: 2015 en OpenAlex / 2016 published-print en Crossref (según la nota)
- **Venue**: International Journal of Production Economics
- **Citations**: unknown
- **URL**: https://doi.org/10.1016/j.ijpe.2015.02.006
- **Layer**: L1
- **Cited in document**: no
- **Document reference**: [38]
- **source_of_metadata**: corpus `README.md`/`Data/referencias.md`.
- **Coherencia**: idéntica; flag «no» confirmado. Discrepancia de año y
  «resumen no indexado en OpenAlex» son no verificables desde el corpus.

## Recency distribution

Las dos columnas coinciden porque el mapa se construye exclusivamente desde la
bibliografía del documento; no hay incorporaciones externas en esta pasada.

| Year | In map | In document bibliography |
|---|---:|---:|
| 2026 | 6 | 6 |
| 2025 | 1 | 1 |
| 2024 | 6 | 6 |
| 2023 | 4 | 4 |
| 2022 | 1 | 1 |
| ≤2021 | 23 | 23 |

Nota: en `≤2021` se contabilizan las 3 entradas sin fecha ([39]–[41]) y [38],
cuyo año se declara discrepante (2015/2016).

## Venue distribution

Recuento excluyente por tipo de sede; [18] y [19] tienen preprint arXiv y
publicación con DOI, y se cuentan en el grupo DOI.

| Venue / tipo | Count in map |
|---|---:|
| Revistas y actas académicas con DOI | 33 |
| arXiv sin otra sede ([20], [24]) | 2 |
| Actas sin DOI estructurado ([6]) | 1 |
| PDF institucional ([12]) | 1 |
| Working paper / repositorio ([31]) | 1 |
| Sitios institucionales sin documento concreto ([39]–[41]) | 3 |

## Verificación de coherencia de las 41 referencias

Leyenda: «ídem» = la entrada del README (sin el guion de lista) es
carácter-por-carácter igual a la entrada de `Data/referencias.md` en el corpus;
«flag ok» = el estado `Citada: sí/no` coincide con las menciones nominales
reales en el cuerpo del informe del corpus, excluido el catálogo que enumera
las 41; «deriva» = diferencia entre los archivos vivos a 28/11/2026 11:30–11:32.

| Ref | Texto README ↔ referencias (corpus) | Archivos vivos | Flag `Citada` vs cuerpo (corpus) | Metadatos externos |
|---|---|---|---|---|
| [1] | ídem | sin deriva | flag ok (sí: §17, §19, §70) | `metadata incomplete` (resumen) no verificable |
| [2] | ídem | sin deriva | flag ok (no: 0 menciones) | año 2011/SSRN 2010 no verificable |
| [3] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [4] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [5] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [6] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [7] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [8] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [9] | ídem | **deriva**: README §71.7, referencias §71.14 | flag ok (sí: §71.6) | sin conteo declarado |
| [10] | ídem | sin deriva | flag ok (no) | `metadata incomplete` (resumen) no verificable |
| [11] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [12] | ídem | sin deriva | flag ok (no en el corpus) | `metadata incomplete` (PDF no extraído) no verificable |
| [13] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [14] | ídem | **deriva**: README §71.7, referencias §71.14 | flag ok (sí: §71.6) | sin conteo declarado |
| [15] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [16] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [17] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [18] | ídem | **deriva**: README §71.7, referencias §71.14 | **flag circular**: «sí» solo por el catálogo | 13 citas declaradas: no verificable, contradice mapa de origen |
| [19] | ídem | sin deriva | flag ok (no) | 96 citas declaradas: no verificable, contradice mapa de origen |
| [20] | ídem | sin deriva | flag ok (no) | 9 citas declaradas: no verificable, contradice mapa de origen |
| [21] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [22] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [23] | ídem | sin deriva | flag ok (no en el corpus) | sin conteo declarado |
| [24] | ídem | sin deriva | flag ok (no en el corpus) | condición de «enviado» no verificable |
| [25] | ídem | sin deriva | flag ok (no en el corpus) | sin conteo declarado |
| [26] | ídem | **deriva**: README §71.7, referencias §71.14 | flag ok (sí: §71.6) | sin conteo declarado |
| [27] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [28] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [29] | ídem | **deriva**: README §71.7, referencias §71.14 | flag ok (sí: §71.6) | sin conteo declarado |
| [30] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [31] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [32] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [33] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [34] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [35] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [36] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [37] | ídem | sin deriva | flag ok (no) | sin conteo declarado |
| [38] | ídem | sin deriva | flag ok (no) | año 2015/2016 y resumen no indexado: no verificables |
| [39] | ídem | sin deriva (ambos §70 y §71.7) | flag ok (sí: §18, §70) | `metadata incomplete`: solo URL de organismo, sin documento |
| [40] | ídem | sin deriva | flag ok (sí: §17, §18, §70) | sin informe concreto enlazado: no verificable |
| [41] | ídem | sin deriva | flag ok (sí: §18, §70) | sin serie concreta enlazada: no verificable |

### Hallazgos de coherencia

- **E2-01 — Coherencia textual plena en el corpus.** 41/41 entradas son
  idénticas entre `README.md` y `Data/referencias.md`; la numeración va de 1 a
  41 sin huecos ni duplicados, y las dos declaraciones de conteo del README
  («trabajos cercanos (41)» y «41 entradas») coinciden con el recuento real.
  Las referencias cruzadas a §71.14 son internamente válidas en el corpus
  porque esa sección existe en la versión cacheada del informe.
- **E2-02 — Deriva parcial en los archivos vivos.** `INFORME_TECNICO.md` y
  `README.md` (28/11/2026 11:32) renombraron §71.14 → §71.7 y §71.15 → §71.8,
  pero `Data/referencias.md` (11:30) quedó a mitad de camino: [39] ya dice
  §71.7, mientras [9], [14], [18], [26] y [29] siguen apuntando a §71.14, que
  ya no existe. Son las cinco únicas diferencias texto a texto entre el
  README vivo y `referencias.md`; la fecha de generación declarada («27/11/2026»)
  no refleja la edición parcial del 28/11.
- **E2-03 — Flag `Citada: sí` circular en [18].** Excluido el catálogo que
  enumera las 41 obras (§71.14/§71.7), «Madhusudhanan» no aparece en ningún
  otro punto del informe; el flag «sí (§71.14)» se apoya en la misma tabla que
  clasifica a las 41 como «citadas en el cuerpo», de modo que no discrimina.
  Los otros ocho flags «sí» sí tienen mención nominal fuera del catálogo.
- **E2-04 — Flags desactualizados en los archivos vivos.** La versión actual
  de §71.6 amplió el posicionamiento y nombra a Hulten [12], Priestley [23],
  Hohensinner [24] y Wenger [25]; `referencias.md` mantiene «Citada: no» para
  los cuatro. En el corpus esos cuatro flags eran correctos, así que se trata
  de desincronización posterior al cacheo, no de un error del documento auditado.
- **E2-05 — Conteos de citas no verificables y contradictorios.** [18] (13),
  [19] (96) y [20] (9) afirman conteos «verificados en OpenAlex el 27/11/2026»,
  pero el mapa de origen declarado en la cabecera de `referencias.md` los
  registra como `unknown` (arXiv no expone conteo; Semantic Scholar 403) y su
  nota final dice explícitamente que esos tres conteos no son verificables.
  No hay respuestas de API conservadas en el corpus.
- **E2-06 — Referencia cruzada no sustentiva en el README.** La línea «Alcance
  de la novedad» remite a §71.14 para sostener que «la última pasada no hizo
  búsqueda bibliográfica nueva ni lectura de texto completo». §71.14 es solo
  el catálogo de 41 filas y esa afirmación no aparece en él ni en ningún otro
  punto del informe (búsqueda literal de «búsqueda bibliográfica» y «texto
  completo» en el corpus: 0 coincidencias fuera del README).
- **E2-07 — Fuentes institucionales sin anclaje verificable.** [39]–[41] están
  clasificadas en el cluster «Cuba: divisas informales» aunque [39] es del
  Department for Transport/DVLA del Reino Unido y [40]/[41] son españolas.
  Además, se enlazan portales genéricos, sin informe, serie ni fecha concretos;
  [39] lleva la marca `metadata incomplete: URL profunda no confirmada`. Las
  menciones nominales en §17/§18/§70 verifican que se citan, pero no verifican
  el contenido estadístico atribuido.
- **E2-08 — Criterio de «más próximos» no declarado.** El README destaca [1],
  [9], [12], [14], [26] y [29]; [12] figura con flag «no» y [18] con flag
  «sí» queda fuera. No se declara la regla de selección, por lo que la lista no
  es contrastable con los flags del propio `referencias.md`.

## No verificable desde el corpus

- La afirmación de cabecera «los metadatos se verificaron en vivo con
  OpenAlex/Crossref»: no hay respuestas de API, snapshots ni logs en los 10
  archivos; solo la aserción y el nombre del artefacto de origen.
- Conteos de citas de [18], [19] y [20] (13/96/9): además de no verificables,
  contradicen el mapa de origen (hallazgo E2-05).
- Estados de indexación de resúmenes declarados en [1], [10] y [38], y la
  frase «PDF no extraído» de [12].
- Discrepancias de año en [2] (2010/2011), [19] (2017/2018) y [38]
  (2015/2016): se declaran pero no se documentan con registros cruzados.
- La condición de «manuscrito enviado a ACM Computing Surveys» en [24].
- El contenido concreto de las fuentes institucionales [39]–[41] (hallazgo E2-07).
- El criterio por el que seis obras se denominan «las más próximas» (E2-08).
- La procedencia de la afirmación sobre «no hizo búsqueda bibliográfica nueva
  ni lectura de texto completo»: el README la atribuye a una sección que no la
  contiene (E2-06).

## Likely missing important works

No se identifican obras ausentes respecto del mapa de origen: `referencias.md`
declara haberse generado desde
`reviews/informe-tecnico-2026-11-27.e2-literature.md`, y las 41 entradas
reproducen sus 41 registros. Como no se ejecutaron consultas externas, no es
posible aplicar los criterios de «top-5 por citas no citada», «obra fundacional
ausente» u «obra de los últimos 18 meses en la misma sede»: la cobertura
externa queda **no verificable**. La única laguna visible dentro del corpus es
de granularidad, no de títulos: [39]–[41] apuntan a portales y no a documentos
concretos.

## Hypothesis checks (from plan)

El plan aprobado (`reviews/corpus-diploma-2026-11-28.plan.md`) no declara
hipótesis; no hay `hypotheses_planned` que contrastar. Se consignan, sin
emisión de veredicto de calidad, tres comprobaciones derivadas del encargo:

- **HC1 — «Las 41 referencias del README reproducen `Data/referencias.md`.»**
  Confirmada en el corpus (41/41, E2-01); refutada en los archivos vivos para
  cinco entradas por deriva de la referencia cruzada (E2-02).
- **HC2 — «`Citada: sí/no` equivale a mención nominal en el informe.»**
  Confirmada para 40 de 41 entradas en el corpus; [18] depende de una tabla
  que enumera a todas las obras (E2-03). En los archivos vivos aparecen
  además cuatro falsos negativos por actualización tardía del informe (E2-04).
- **HC3 — «Los metadatos externos declarados son verificables desde el corpus.»**
  No resoluble: el corpus no conserva evidencia de las consultas y uno de los
  tres conteos de citas contradice la fuente declarada (E2-05).

## Sources used

- WebSearch queries: 0 (fuera del encargo; sin búsqueda bibliográfica nueva)
- WebFetch URLs: 0
- Semantic Scholar API hits: 0 (el mapa de origen registró 403 en su día)
- OpenAlex API hits: 0 (sin consultas en esta pasada)
- Fuentes locales leídas: corpus cacheado (10 bloques, 41 entradas por archivo),
  `README.md`, `Data/referencias.md`, `INFORME_TECNICO.md` (§70, §71.1–71.8),
  `reviews/corpus-diploma-2026-11-28.plan.md` y
  `reviews/informe-tecnico-2026-11-27.e2-literature.md` (P001, P018–P020 y nota
  final de confianza). Cotejo automatizado texto a texto de las 41 entradas y
  búsqueda de menciones nominales con delimitadores de palabra, excluido el
  catálogo §71.14/§71.7.


## Apéndice D — Artefactos

# Artifact Inventory

Corpus auditado: 10 bloques `# ARCHIVO:` unificados en `.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md` (2.584 líneas). Todas las comprobaciones de existencia se hicieron sobre el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba`. Las referencias `L…` son del texto cacheado.

## Resumen

- La mayoría de los artefactos centrales citados están presentes y son verificables: bases, chunks, scripts, CSV, ONEI, mapas, APK, sitio MkDocs, panel y 5 cuadros + 6 gráficos.
- Los huecos reales son `Data/analisis_rentabilidad/marcas_cuba.md` (L1272), `Auxiliares/.venv` (L90), `revolico-aviso.py` (L970), la copia `itencel.sqlite.bak-20261123` (L1398) y el paquete de auditoría diferido `DICCIONARIO.md` / `LIMITACIONES.md` / `LATEST.json` / `snapshots/` / `lfs_push_ledger.jsonl` (L2329, L2348–2351).
- Hay dos juegos de manifiestos: los de `outputs/` (ignorados, 86–116 B, marcadores) y los de `Data/analisis_rentabilidad/` (versionados, completos); el texto fija 2.174 anuncios mientras `kpis.csv` ya registra 2.177 (L1408, L1653).

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba.git
- **Clone status**: success (checkout local sobre `origin/main`, historial completo)
- **Languages**: Python ~40.610 LOC / 131 archivos versionados (incluye integraciones y repos auxiliares); Markdown ~38.000 LOC / 191; HTML ~21.000 LOC / 108; CSV ~58.965 líneas / 47; Shell 189 LOC / 12 (conteo aproximado: algunos nombres con espacios escapan a `wc`)
- **Commits**: 200
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com>
- **First commit**: 2026-11-17
- **Last commit**: 2026-11-28
- **Default branch**: `main` (existen además `chunked-db`, `chunked-db-v2`, `publicable`, `respaldo-pre-merge-20261119`; §54 declara la rama huérfana para chunks)

### Structure

```tree
.
├── README.md, requirements.txt, mkdocs.yml, LICENSE, INFORME_TECNICO.md/.pdf
├── Data/
│   ├── Revolico/            # revolico.sqlite, pipeline.sqlite, chunks/, pipeline_chunks/, partes/, snapshots/
│   ├── analisis_rentabilidad/
│   │   ├── scripts/         # 01…05 + 03b/03c + run_all.py
│   │   ├── data/            # listings_clean.parquet, compacto/MANIFEST.json
│   │   └── outputs/         # tables/ (21 CSV/TXT), charts/ (6 HTML), manifiestos (ignorados)
│   ├── catalogos_concesionarios/, CRUDO_POR_CATEGORIA/, repos-autos-referencias/
│   ├── fuentes-oficiales/ONEI/ (12 anuarios), mapas/, apklis/, combustible/, analisis/ (legado)
│   ├── _state/, _estado/, auditoria/, dashboard.html
│   └── AUTOMATIZACION.md, ESTRUCTURA_ESPACIO.md, referencias.md
├── Auxiliares/
│   ├── herramientas/        # scrapers, db_chunks.py, dashboard, mkdocs, tests
│   ├── .venv-py/            # entorno en uso (no versionado)
│   └── Repositorios Referencias/  # clones (no versionados)
├── docs/                    # fuentes MkDocs + gráficos + dashboard.html
├── site/                    # generado, ignorado por Git
├── Hombros/, Anexos/, Copias/ (Copias ignorado), reviews/
└── .gitignore, .gitattributes, .playground/ (caché de auditoría)
```

### Entry points

| Path | LOC | Args documented | Notes |
|---|---|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 63 | yes | Comando único y semilla `SEED` (L1552) |
| `Data/analisis_rentabilidad/scripts/01_ingest.py` | 409 | no | Ingesta y reconstrucción desde chunks (L1356) |
| `Data/analisis_rentabilidad/scripts/04_stats.py` | 137 | no | OLS, VIF, Kruskal-Wallis, ablación `hp` (L2093–2120) |
| `Auxiliares/herramientas/db_chunks.py` | 147 | yes | `split\|verify\|assemble` (L1356, L1698–1699) |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | yes | `--solo-si-cambia`; panel de 107 KB (L2317) |
| `Auxiliares/herramientas/actualizar_numeros.py` | 192 | yes | Marcadores `<!-- kpi:* -->`, `--check` (L2321) |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 242 | yes | Copia el panel a `docs/` (L1428) |
| `Auxiliares/herramientas/validar_calidad.py` / `salud.py` | 64 / 98 | no | Cuarentena y `SALUD.md` (L2364–2365) |
| `Data/_state/run_step.sh` | 68 | yes | `flock` + `timeout` + estado atómico (L2325) |

### Tests

- Files: `Auxiliares/herramientas/test_dashboard.py`, `test_parquet_compacto.py`, `test_modelo.py`, `test_smoke_pipeline.py`
- Total LOC: 327
- Framework: scripts (sin `pytest.ini` ni `conftest.py`)
- Tests cover (named): panel autocontenido, Parquet compacto, modelo econométrico, smoke del pipeline; `probar_actualizar_numeros.py` y `scripts/03b_baselines.py` son verificaciones adicionales

### Documentation

| File | LOC |
|---|---|
| README.md | ~116 |
| INFORME_TECNICO.md | ~2.600 |
| docs/ (.md) | ~2.600 |
| Data/analisis_rentabilidad/ (.md) | ~1.000 |
| reviews/ | ~28.500 (auditorías previas y planes) |

### Environment

- requirements.txt: present, 356 B (dependencias fijadas a serie menor, L1552)
- pyproject.toml: absent
- environment.yml: absent
- Dockerfile: absent
- Other: `mkdocs.yml` (1.700 B), `.gitattributes` (LFS para SQLite y `.bin`), `.gitignore` (excluye `outputs/`, `site/`, `Data/_estado/`, `Data/Revolico/*.sqlite`, `Copias/`), `Auxiliares/.venv-py/` presente; `Auxiliares/.venv` **ausente** (el §67 declara retirado el entorno antiguo). `estado.duckdb` inexistente por `SIGILL` (L2224).

### Heavy artifacts in repo

| Path | Size | Type |
|---|---|---|
| `Data/Revolico/revolico.sqlite` | 881.975.296 B (~841 MiB) | sqlite, no versionado; reconstruible desde chunks |
| `Data/Revolico/pipeline.sqlite` | 803.872.768 B (~766 MiB) | sqlite, no versionado |
| `Data/Revolico/partes/` | 795.373.568 B | copia partida anterior, no versionada |
| `Data/Revolico/chunks/` | ~811 MB | 82 × `.bin` de 10 MiB + `MANIFEST.json` |
| `Data/Revolico/pipeline_chunks/` | ~518 MB | 52 × `.bin` + `MANIFEST.json` |
| `Data/analisis_rentabilidad/data/compacto/` | ~27,5 MB declarados | Parquet zstd + `MANIFEST.json` |
| `Data/repos-autos-referencias/referencias_autos.sqlite` | 3,4 MB | sqlite con 25 tablas |
| `Data/apklis/` | 35,6 MB | 3 APK + decompilado |
| `Data/dashboard.html` / `docs/dashboard.html` | 109.887 B c/u | html autocontenido (doc: 107 KB, L2317) |
| `Data/mapas/mapa_ofline.html` | 4,86 MB | html con Plotly embebido |
| `INFORME_TECNICO.pdf` | 1.005.331 B | pdf |

## Datasets

| Name | Source | ID | Publicly accessible | Notes |
|---|---|---|---|---|
| Revolico | scraping propio | `Data/Revolico/revolico.sqlite` | unknown | 10.379 anuncios / 974 autos (L1630); 82 chunks verificados |
| Marketplaces (8 sitios) | Autocubana, iTENCEL, etc. | `Data/catalogos_concesionarios/marketplaces/*.sqlite` | unknown | 2.232 anuncios citados; `kpis.csv` vigente: 2.177 limpios |
| Concesionarios (11) | sitios oficiales | `Data/catalogos_concesionarios/` | unknown | 256 vehículos (L1679) |
| ONEI 2014–2025 | ONEI | `Data/fuentes-oficiales/ONEI/` | yes | 12 anuarios, `series_oficiales.csv`, `ANALISIS_DATO.md` |
| TRMI elTOQUE | elTOQUE | `Anexos/Investigacion Cambios/trmi_USD.csv` | unknown | 111 KB; convención fija 930 CUP/USD en `config.py` |
| `price_history` / Parquet compacto | propio | `Data/analisis_rentabilidad/data/compacto/` | unknown | 716 precios según L2160 |
| Referencias externas | repos de terceros | `Data/repos-autos-referencias/referencias_autos.sqlite` | unknown | 25 tablas; encuesta de 33 respuestas y 68 entrevistas |
| Mapa unificado | OSM, Kargalaya, webs | `Data/mapas/mapa_elementos.sqlite` | unknown | 131 gasolineras, 12 carga, 25 concesionarios, 22 talleres |
| Circuitos eléctricos | Telegram público + APK | `Data/mapas/circuitos_estado.sqlite`, `Data/mapas/circuitos/` | unknown | 3 JSON de geometría; 40 mensajes / 35 circuitos en primera corrida |

## Tables

### Cuadro 1 — KPIs del mercado
- **Section**: `PRESENTACION_STORYTELLING.md`, «Anexo: cuadros y gráficos» (L1971)
- **Lines**: 1975–1990
- **Columns**: Métrica, Valor
- **Rows**: 11
- **Claims supported** (preliminary): 2.174 anuncios, 1.483 locales, 691 importación, mediana 21.000 USD (respaldo `outputs/tables/kpis.csv`, 285 B)

### Cuadro 2 — Mercado local e importación
- **Section**: ídem (L1991)
- **Lines**: 1993–1998
- **Columns**: Canal, Tipo, Anuncios, Mediana USD, Media USD
- **Rows**: 3
- **Claims supported** (preliminary): mediana importación 26.000 USD vs local usado 21.000 USD (`kpis_canal.csv`)

### Cuadro 3 — Pasajeros transportados (ONEI, millones)
- **Section**: ídem (L1999)
- **Lines**: 2001–2010
- **Columns**: Año, Total, En ómnibus
- **Rows**: 8 (2014–2025)
- **Claims supported** (preliminary): 781,1 M en 2025, −59 % frente a 2019 (`series_oficiales.csv`)

### Cuadro 4 — Seguridad vial (ONEI)
- **Section**: ídem (L2012)
- **Lines**: 2014–2020
- **Columns**: Año, Accidentes, Fallecidos, Lesionados
- **Rows**: 5 (2021–2025)
- **Claims supported** (preliminary): 7.552 accidentes y 751 fallecidos en 2025 (`series_oficiales.csv`)

### Cuadro 5 — Modelo de depreciación (coeficientes vigentes)
- **Section**: ídem (L2022)
- **Lines**: 2024–2035
- **Columns**: Término, Coeficiente, p_valor
- **Rows**: 8
- **Claims supported** (preliminary): «Ningún coeficiente resulta estadísticamente significativo» (`modelo_depreciacion.csv`, `modelo_resumen.txt`)

### Tablas sin numerar citadas en el corpus

| § / archivo | Líneas | Contenido |
|---|---|---|
| `INFORME_TECNICO` §2 / §9 | 42–52, 114–127 | fases y 11 tiendas con filas |
| `INFORME_TECNICO` §7 / §13 | 98–103, 309–782 | búsquedas y registro de altas (centenares de filas) |
| `INFORME_TECNICO` §14 / §34 / §71.1 | 789–792, 1072–1083, 1518–1526 | sincronía, línea base egipcia, baselines |
| `ARQUITECTURA_DATOS` §2 / §4 | 2176–2185, 2205–2212 | 7 motores y 6 fases de migración |
| `AUTOMATIZACION` §2 / §6b | 2299–2311, 2377–2384 | 11 jobs y ancho de banda |
| `ALCANCE_Y_RETENCION` §2 | 2253–2260 | 6 hitos de retención |
| `Data/mapas/README` | 2462–2488 | capas y scripts del mapa |

Backing CSV/TXT: 21 archivos en `Data/analisis_rentabilidad/outputs/tables/`; los citados por nombre existen en disco (`kpis.csv`, `kpis_canal.csv`, `baselines.csv`, `modelo_muestra.csv`, `comparaciones.csv`, `modelo_resumen.txt`, `modelo_depreciacion.csv`, `rechazos.csv`, `descartes_marketplaces.csv`, `importacion_por_marca.csv`, `benchmark_result.csv`). Sin embargo `outputs/` está ignorado por Git (`.gitignore:45`). Los valores vigentes ya no coinciden con el texto congelado: `kpis.csv` = 2.177 anuncios / 1.486 locales / 1.465 usados, `baselines.csv` = MAE 18.166,45 y 16.584,64 USD, `comparaciones.csv` H = 43,964.

## Figures

### Gráfico 1 — Distribución de precios
- **Section**: Storytelling, «Gráficos» (L2039)
- **Rendered in document**: no — solo enlace a `outputs/charts/01_precios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): distribución de precios (§3)

### Gráfico 2 — Distribución por año
- **Section**: ídem (L2040)
- **Rendered in document**: no — enlace a `outputs/charts/02_anios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): composición por año

### Gráfico 3 — Top marcas
- **Section**: ídem (L2041)
- **Rendered in document**: no — enlace a `outputs/charts/03_marcas.html`
- **Type**: bar chart HTML/Plotly
- **Claims supported** (preliminary): 50 marcas distintas

### Gráfico 4 — Precio por tier
- **Section**: ídem (L2042)
- **Rendered in document**: no — enlace a `outputs/charts/04_tiers.html`
- **Type**: box plot HTML/Plotly
- **Claims supported** (preliminary): Kruskal-Wallis por `brand_tier` (L1418)

### Gráfico 5 — Precio vs km
- **Section**: ídem (L2043)
- **Rendered in document**: no — enlace a `outputs/charts/05_km_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): dispersión precio/kilometraje

### Gráfico 6 — Precio vs antigüedad
- **Section**: ídem (L2044)
- **Rendered in document**: no — enlace a `outputs/charts/06_edad_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): curva de valor / depreciación

Los 6 HTML existen en `Data/analisis_rentabilidad/outputs/charts/` (8,2–52 KB), en `docs/graficos/` y en `site/graficos/`; el corpus los anuncia como «apoyos» (L1973) pero no los incrusta. El panel autocontenido vigente es `Data/dashboard.html` (109.887 B), copiado a `docs/dashboard.html` (L1428, L2317).

## Missing artifacts

### Lista de marcas con evidencia
- **Mentioned in document**: §48 (L1272): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`».
- **Found in repo**: no
- **Observation**: no existe `marcas_cuba.md` en ningún directorio del checkout. La segmentación premium/no premium sí está en el cuerpo del informe (L1269–1272) y las marcas y tiers en `config.py`, pero el archivo de respaldo con evidencia y conteos citado está ausente.

### Entorno Python antiguo
- **Mentioned in document**: §6 (L90, L232): «Se creó `Auxiliares/.venv` con patchright 1.64.4…».
- **Found in repo**: no
- **Observation**: solo permanece `Auxiliares/.venv-py/` (el que usan los comandos vigentes). El §67 (L1480) declara retirado «el entorno de Python antiguo e inservible (1,7 GB)», por lo que la ruta citada en las secciones de infraestructura describe un estado superado.

### Aviso periódico de Revolico
- **Mentioned in document**: §27 (L970): «`revolico-aviso.timer` avisa cada 10 minutos mediante `revolico-aviso.py`…».
- **Found in repo**: no
- **Observation**: no hay `revolico-aviso.py` en el checkout ni unidad `revolico-aviso.*` en `~/.config/systemd/user/`. Sí están `revolico-revisar`/`precio-revolico` y `Data/Revolico/progreso.md` (L971), generado ahora por `reporte_progreso.py`.

### Copia de seguridad de iTENCEL
- **Mentioned in document**: §58 (L1398): «se hizo copia de seguridad de `itencel.sqlite` antes de escribir (`itencel.sqlite.bak-20261123`)».
- **Found in repo**: no
- **Observation**: la BD `Data/catalogos_concesionarios/marketplaces/itencel.sqlite` existe, pero el `.bak-20261123` no; el §67 (L1480) registra que la copia se quitó en la optimización de espacio. El hecho «se hizo copia» queda documentado, pero el artefacto ya no es inspeccionable.

### Paquete de auditoría a dos años (diferido)
- **Mentioned in document**: `AUTOMATIZACION` §5 (L2348–2351): «Un snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`… `DICCIONARIO.md` y `LIMITACIONES.md`… `_state/lfs_push_ledger.jsonl`».
- **Found in repo**: no
- **Observation**: no existen `Data/analisis_rentabilidad/snapshots/`, `LATEST.json`, `DICCIONARIO.md`, `LIMITACIONES.md` ni `Data/_state/lfs_push_ledger.jsonl`. El propio §6 (L2369) declara el ledger pendiente, pero el §5 los presenta como ya guardados. Lo que sí existe es `Data/_state/watermarks.json` (736 B, con hashes y marcas de tiempo), los manifiestos de chunks y `Data/auditoria/SALUD.md`.

### Manifiestos duplicados con distinto contenido
- **Mentioned in document**: §5 (L2345–2347): `manifiesto_ejecucion.jsonl`, `VERSIONES.json`, `benchmark_result.csv`.
- **Found in repo**: sí, en dos ubicaciones
- **Observation**: `Data/analisis_rentabilidad/outputs/` contiene versiones de 86–116 B (sin commit, SHA de scripts ni métricas de calidad; ignoradas por Git), mientras `Data/analisis_rentabilidad/` contiene `VERSIONES.json` (1.033 B, con commit, `config_sha256` y hashes de fuentes) y `manifiesto_ejecucion.jsonl` (2.010 B, con SHA por salida) versionados. `benchmark_result.csv` solo existe en `outputs/` y es un marcador de una fila. Un lector que siga las rutas del documento encuentra primero las copias incompletas.

### Skills de redacción declaradas
- **Mentioned in document**: §55 (L1370): «Las skills `technical-writing`, `readme-writing`, `diataxis-docs`, `marketing-copy` y `pptx` quedaron instaladas y activas».
- **Found in repo**: no
- **Observation**: no aparecen en `~/Utilidades/ai-skills/skills/` (solo `distill`, `ingest`, `pull`, `review`, `sota`) ni en los directorios de skills de OpenCode. El resultado de su uso (README, storytelling, sitio) sí está en disco; las propias skills no son artefactos verificables en este checkout.

### Expediente de auditoría previo («13 artefactos»)
- **Mentioned in document**: §69 (L1498–1500): «El registro de la tercera pasada está en `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` y sus 13 artefactos».
- **Found in repo**: sí (recuento superior)
- **Observation**: ambos archivos existen (43.363 B y 208.807 B) y hay 15 ficheros `.md` con el prefijo `informe-tecnico-2026-11-27-iter3` (informe, forense, plan, E1–E3 y V1–V9). El subconjunto informe + forense + E1/E2 + V1–V9 suma 13; el plan y E3 elevan el total a 15.

### Unidades systemd (fuera del checkout)
- **Mentioned in document**: §65–§66 (L1462, L1470, L2302, L2367).
- **Found in repo**: no aplica; fuera del checkout
- **Observation**: en `~/.config/systemd/user/` están los cinco timers `precio-{circuitos,calidad,salud,analisis,sitio}` y `precio-revolico`, activos según `systemctl --user list-timers`; también hay unidades `precio-push-*`, en tensión con «ningún job de recolección hace `git push`» (L2295). No hay `revolico-aviso.timer`.

## Code-to-document mapping (when discernible)

| Document component | Repo location |
|---|---|
| Informe técnico (10 bloques) | `INFORME_TECNICO.md`, `INFORME_TECNICO.pdf` |
| README / quickstart | `README.md`, `requirements.txt` |
| Esquema y pipeline de Revolico | `Auxiliares/herramientas/scrape_revolico_pipeline.py`, `limpiar_revolico.py`, `db_chunks.py` |
| Chunks y reconstrucción | `Data/Revolico/chunks/MANIFEST.json`, `pipeline_chunks/MANIFEST.json` |
| Análisis, KPIs y modelos | `Data/analisis_rentabilidad/scripts/*.py`, `outputs/tables/`, `MODELOS_Y_FUNCIONES.md` |
| Storytelling y cuadros/gráficos | `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `outputs/charts/01…06_*.html` |
| Panel autocontenido y sitio | `Data/dashboard.html`, `docs/dashboard.html`, `mkdocs.yml`, `site/` |
| Marcadores KPI | `Auxiliares/herramientas/actualizar_numeros.py`, `outputs/tables/kpis.csv` |
| ONEI y series oficiales | `Data/fuentes-oficiales/ONEI/`, `series_oficiales.csv`, `ANALISIS_DATO.md` |
| Mapa, talleres y circuitos | `Data/mapas/mapa_elementos.sqlite`, `mapa_ofline.html`, `circuitos_estado.sqlite` |
| APK de Circuitos Habana | `Data/apklis/circuitos_habana.apk`, `analisis_circuitos_habana.md` |
| Referencias numeradas (41) | `Data/referencias.md`, `reviews/informe-tecnico-2026-11-27.e2-literature.md` |
| Auditoría de fuentes y novedades | `Data/auditoria-fuentes-2026-11-23.md`, `Data/novedades-fuentes-2026-11-23.md` |
| Lista de marcas con evidencia | not located (`marcas_cuba.md` ausente) |
| Copia de seguridad de iTENCEL | not located (`.bak-20261123` ausente) |
| DICCIONARIO / LIMITACIONES / LATEST | not located (diseño pendiente, L2348–2351) |
