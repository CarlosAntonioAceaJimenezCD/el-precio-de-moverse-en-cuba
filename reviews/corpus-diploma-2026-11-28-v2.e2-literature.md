---
type: audit-artifact
phase: e2-literature
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T14:54:50-05:00
preset: Standard
queries_run: 93
papers_l1: 41
papers_l2: 10
papers_l3: 0
language: es
level: diploma
scope: verificación externa de las 41 referencias y sus flags
degraded: true
---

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
