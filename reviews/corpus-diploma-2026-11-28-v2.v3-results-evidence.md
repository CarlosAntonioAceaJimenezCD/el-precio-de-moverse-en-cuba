---
type: audit-artifact
phase: v3-results-evidence
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T23:58:00-05:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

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
