---
type: audit-artifact
phase: v2-methodology
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T23:30:00-05:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
level: diploma
---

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
