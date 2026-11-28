---
type: audit-artifact
phase: e2-literature
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T12:14:05-04:00
preset: Standard
queries_run: 0
papers_l1: 41
papers_l2: 0
papers_l3: 0
language: es
degraded: true
---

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
