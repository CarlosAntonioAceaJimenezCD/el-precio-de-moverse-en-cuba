---
type: audit-artifact
phase: v3-results-evidence
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T12:26:43-04:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
---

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
