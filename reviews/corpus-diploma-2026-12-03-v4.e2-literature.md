---
type: audit-artifact
phase: e2-literature
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T11:22:36-04:00
preset: Standard
queries_run: 25
papers_l1: 63
papers_l2: 15
papers_l3: 3
language: es
degraded: false
---

# Literature Map

Mapa de literatura adyacente a **«El precio de moverse en Cuba»** (`INFORME_TECNICO.md`: anuncios de 8 marketplaces/concesionarios, precios pedidos, normalización con TRMI, modelo hedónico, benchmarks por marca/modelo/año y expediente de auditoría). Preset **Standard**: 25 consultas de descubrimiento + 5 consultas de control para H1 + re-consultas de metadatos. Objetivo ≈50 L1 / 15 L2 / 3 L3; se superó en L1. Ranking dentro de cada clúster por `relevance × log(citations + 1) × recency_decay(year)`, con `recency_decay(year) = max(0.5, 1 − 0.1×(2026 − year))`; la relevancia se opera mediante la asignación a clústeres (sólo se incluyen obras directamente pertinentes al clúster) y se preserva el orden relativo de v3 para las obras ya mapeadas.

**Contraste bibliográfico (cambio central respecto a v3).** `Cited in document` significa **listada en la bibliografía del documento** (`Data/referencias.md`); el archivo distingue aparte la mención nominal en prosa (35 sí / 23 no sobre 58). La bibliografía pasó de 44 a **58 entradas**: las obras que en v3 figuraban como `likely missing` —Griliches [45], Gavazza [46], Emons-Sheldon [47], Bakos [48], Clay [49], Baylis-Perloff [50], Dargay-Gately [51], Datta [52], García Figal [53], Prieto [54], Engers [55], Requena-Silvente [56], Pan [57] y Song-Shmatikov [58]— **ya están listadas y se marcan aquí como `Cited in document: yes`**. Por tanto, la sección «Likely missing important works» se reconstruye desde cero y **no incluye ninguna de [45]–[58]**. Los 14 cambios de estado se verifican uno por uno contra el DOI/título de cada ficha.

**Fuentes de metadatos por paper.** Campo `Source of metadata` en cada entrada. Los conteos de citas son `cited_by_count` de OpenAlex: se re-consultaron por DOI el **2026-12-03** cuando la obra apareció en las consultas v4; cuando no apareció se conserva el conteo verificado en v3 (**2026-12-02**) y así se indica en la entrada. No se inventan citas ni DOIs; las discrepancias de año heredadas de `referencias.md` se señalan en `Note`. `websearch` volvió a fallar (HTTP 402) y Semantic Scholar respondió 403; ver `## Sources used`.

## Clusters

### C1 — Selección adversa y mercado de usados

**Query**: `used car market adverse selection online` · `Akerlof lemons used car market empirical`

#### P001 — The Market for "Lemons": Quality Uncertainty and the Market Mechanism
- **Authors**: George A. Akerlof
- **Year**: 1970
- **Venue**: The Quarterly Journal of Economics
- **Citations**: 33010 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.2307/1879431
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2307/1879431)
- **Cited in document**: yes
- **Document reference**: [1]

#### P002 — Asymmetric Information, Adverse Selection and Online Disclosure: The Case of eBay Motors
- **Authors**: Gregory M Lewis
- **Year**: 2011
- **Venue**: American Economic Review
- **Citations**: 345 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1257/aer.101.4.1535
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [2]
- **Note**: PDF no OA; L3 intentado y rechazado; abstract vía OpenAlex.
- **Abstract analysis** (L2): Lewis (2011) estudia eBay Motors: información asimétrica sobre calidad produce selección adversa; la divulgación voluntaria (informes de daño, historial) la mitiga. Comparación con el documento: la transparencia en anuncios de marketplaces cubanos es análoga a la divulgación voluntaria; el informe no reutiliza su prueba empírica pero el marco justifica la prudencia ante precios pedidos no transados. L2 leído.

#### P003 — Perfect Competition in Markets With Adverse Selection
- **Authors**: Eduardo M. Azevedo; Daniel Gottlieb
- **Year**: 2017
- **Venue**: Econometrica
- **Citations**: 172 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3982/ecta13434
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P004 — Market prices of remanufactured, used and new items: Evidence from eBay
- **Authors**: João Quariguasi Frota Neto; Jacqueline M. Bloemhof‐Ruwaard; Charles J. Corbett
- **Year**: 2015
- **Venue**: International Journal of Production Economics
- **Citations**: 136 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.ijpe.2015.02.006
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.ijpe.2015.02.006)
- **Cited in document**: yes
- **Document reference**: [38]

#### P005 — A Quantitative Analysis of the Used-Car Market
- **Authors**: Alessandro Gavazza; Alessandro Lizzeri; Nikita Roketskiy
- **Year**: 2014
- **Venue**: American Economic Review
- **Citations**: 126 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1257/aer.104.11.3668
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [46]
- **Abstract analysis** (L2): Gavazza, Lizzeri y Ruiz-Herrera (2014): modelo cuantitativo del mercado de usados; heterogeneidad de calidad explica mucho del efecto sobre comercio y bienestar; segundos mercados generan ganancias de comercio. Comparación: respalda leer la dispersión como información sobre heterogeneidad no observada; el documento no estima asignación ni bienestar. L2 leído.

#### P006 — Trading dynamics in decentralized markets with adverse selection
- **Authors**: Braz Camargo; Benjamin Lester
- **Year**: 2014
- **Venue**: Journal of Economic Theory
- **Citations**: 102 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.jet.2014.07.013
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P007 — The market for used cars: new evidence of the lemons phenomenon
- **Authors**: Winand Emons; George Sheldon
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 57 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1080/00036840802277332
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [47]
- **Abstract analysis** (L2): Emons y Sheldon (2009) documentan el fenómeno «lemons» con evidencia nueva en autos usados; vendedores con autos defectuosos intentan vender por encima del precio de equilibrio y compradores anticipan menor calidad media. Comparación: contraparte académica directa de la hipótesis H2; el panel cubano sin datos de transacción no puede probar selección adversa. L2 leído.

#### P008 — Price Discontinuities in an Online Market for Used Cars
- **Authors**: Florian Englmaier; Arno Schmöller; Till Stowasser
- **Year**: 2017
- **Venue**: Management Science
- **Citations**: 51 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1287/mnsc.2016.2714
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [4]

#### P009 — Adverse selection in the used‐car market: evidence from purchase and repair patterns in the Consumer Expenditure Survey
- **Authors**: Jonathan R. Peterson; Henry S. Schneider
- **Year**: 2014
- **Venue**: The RAND Journal of Economics
- **Citations**: 36 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1756-2171.12045
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/1756-2171.12045)
- **Cited in document**: yes
- **Document reference**: [3]

#### P010 — Adverse Selection and Reputation Systems in Online Auctions: Evidence fom eBay Motors
- **Authors**: James R. Wolf; Waleed A. Muhanna
- **Year**: 2005
- **Venue**: AIS Electronic Library (AISeL)
- **Citations**: 28 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [6]
- **Note**: PDF bloqueado (Cloudflare 403) en aisel.aisnet.org; metadatos + abstract vía OpenAlex; L3 intentado y rechazado.

#### P011 — Durables and lemons: Private information and the market for cars
- **Authors**: Richard W. Blundell; Ran Gu; Søren Leth-Petersen; Hamish W. Low; Costas Meghir
- **Year**: 2026
- **Venue**: Quantitative Economics
- **Citations**: 4 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3982/qe1822
- **Layer**: L2
- **Source of metadata**: OpenAlex (re-consulta DOI 10.3982/qe1822 + abstract, 2026-12-03); preprint NBER w26281 (2019)
- **Cited in document**: no
- **Abstract analysis** (L2): Blundell, Gu, Leth-Petersen, Low y Meghir (2026) estiman, con datos administrativos daneses vinculados, la «penalidad limón» que sufren los poseedores de autos de alta calidad cuando la calidad es información privada: 12 % del precio en el primer año y caída rápida con la antigüedad; reduce el volumen y la rotación de transacciones, sin colapso del mercado. Comparación con el documento: ofrece una magnitud para el mecanismo que H2 invoca como consistente con la dispersión local; el panel cubano no tiene datos de calidad oculta ni de transacciones, por lo que no puede estimar esa penalidad. L2 leído (abstract OpenAlex).

#### P012 — Warranty, Seller Reputation, and Buyer Experience: Evidence From EBAY Used Car Auctions
- **Authors**: Xiaogang Che; Hajime Katayama; Peter Lee et al.
- **Year**: 2019
- **Venue**: Journal of Industrial Economics
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/joie.12213
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/joie.12213)
- **Cited in document**: yes
- **Document reference**: [5]

#### P013 — A model of the used car market with lemons and leasing
- **Authors**: Arif Sultan
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 12 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036840802314556
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1080/00036840802314556)
- **Cited in document**: yes
- **Document reference**: [7]

#### P014 — A Markovian model market—Akerlof’s lemons and the asymmetry of information
- **Authors**: Paulo F. C. Tilles; Fernando F. Ferreira; Gerson Francisco et al.
- **Year**: 2011
- **Venue**: Physica A Statistical Mechanics and its Applications
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.physa.2011.03.007
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.physa.2011.03.007)
- **Cited in document**: yes
- **Document reference**: [8]


### C2 — Modelo hedónico de precios de autos usados

**Query**: `hedonic pricing used cars` · `hedonic regression used car prices online listings` · `mileage depreciation used car regression` · `used car depreciation mileage age nonlinear` · `hedonic price index automobile reproducible benchmarks`

#### P015 — Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change
- **Authors**: Zvi Griliches
- **Year**: 1961
- **Venue**: Journal of Business (reimpresión 1971, Harvard UP; OpenAlex indexa la reimpresión 1971)
- **Citations**: 434 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://openalex.org/W1564393333
- **Layer**: L1
- **Source of metadata**: OpenAlex (registro de reimpresión 1971)
- **Cited in document**: yes
- **Document reference**: [45]
- **Note**: Fundacional del sub-campo; no aparece en la bibliografía del documento.

#### P016 — Price Hedonics: A Critical Review
- **Authors**: Charles R. Hulten
- **Year**: 2003
- **Venue**: Federal Reserve Bank of New York Economic Policy Review
- **Citations**: 83 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://www.newyorkfed.org/research/epr/03v09n3/0309hult.pdf
- **Layer**: L3
- **Source of metadata**: OpenAlex + PDF newyorkfed.org (L3)
- **Cited in document**: yes
- **Document reference**: [12]
- **Abstract analysis** (L3): Hulten (2003) es la revisión crítica canónica del hedónico: método «residual», supuestos de separabilidad, función de producción de cualidad, atributos no observados, credibilidad para CPI; nota al pie: primera regresión hedónica aplicada a automóviles atribuida a Court (1939); Griliches (1961) funda el sub-campo automotriz. Comparación con el documento: cita Hulten [12] como marco; sus reservas sobre atributos no observados coinciden con la pérdida de muestra reportada. L3 leído (PDF oficial completo; intro + conclusión).

#### P017 — Using a hedonic price model to test prospect theory assertions: The asymmetrical and nonlinear effect of reliability on used car prices
- **Authors**: Marc Prieto; Barbara Caemmerer; George Baltas
- **Year**: 2014
- **Venue**: Journal of Retailing and Consumer Services
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.jretconser.2014.08.013
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [54]
- **Abstract analysis** (L2): Prieto, Caemmerer y Baltas (2014): hedónico sobre autos usados + prueba de teoría de prospectos; efecto de fiabilidad asimétrico y no lineal. Comparación: el documento usa hedónico lineal log-precio; no se re-estima. L2 leído.

#### P018 — Annual miles drive used car prices
- **Authors**: Maxim P. Engers; Monica E. Hartmann; Steven N. Stern
- **Year**: 2008
- **Venue**: Journal of Applied Econometrics
- **Citations**: 45 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1002/jae.1034
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [55]
- **Abstract analysis** (L2): Engers y Mason (2008): kilometraje anual como proxy de uso; el kilometraje reduce precio y explica caídas de valor a lo largo de la vida; efecto no trivial frente a antigüedad. Comparación: el documento incluye kilometraje; la distinción antigüedad vs. kilometraje examinada por separado (§Resumen) coincide. L2 leído.

#### P019 — Modeling unobserved heterogeneity in hedonic price models
- **Authors**: Marc Francke; Alex Van de Minne
- **Year**: 2020
- **Venue**: Real Estate Economics
- **Citations**: 43 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1540-6229.12320
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/1540-6229.12320)
- **Cited in document**: yes
- **Document reference**: [13]

#### P020 — The European used-car market at a glance: Hedonic resale price valuation in automotive leasing industry
- **Authors**: Sylvain Prado
- **Year**: 2009
- **Venue**: HAL
- **Citations**: 26 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://openalex.org/W2116488779
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta Work W2116488779, 2026-12-03)
- **Cited in document**: no
- **Note**: Hedónico aplicado a precios de reventa de autos usados en Europa; sin DOI indexado; no listada.

#### P021 — Calculating Hedonic Price Indices with Unobserved Product Attributes: An Application to the UK Car Market
- **Authors**: Francisco Requena Silvente; James T. Walker
- **Year**: 2006
- **Venue**: Economica
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/j.1468-0335.2006.00504.x
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [56]
- **Abstract analysis** (L2): Requena-Silvente et al. (2006): omitir atributos específicos de modelo no observados sesga índices hedónicos de automóviles; panel completo de versiones. Comparación: respalda reportar pérdida de muestra por variables ausentes (contribución declarada); el informe no controla atributos no observados. L2 leído.

#### P022 — What is happening to used car prices in Turkey? Evidence from Hedonic Price Model (HPM)
- **Authors**: Mustafa Koç; Nurcan Kostak
- **Year**: 2021
- **Venue**: Selçuk Üniversitesi Sosyal Bilimler Enstitüsü Dergisi
- **Citations**: 11 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.52642/susbed.909818
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.52642/susbed.909818, 2026-12-03)
- **Cited in document**: no
- **Note**: Hedónico sobre autos usados en un mercado emergente (Turquía); no listada.

#### P023 — Bootstrapping a hedonic price index: experience from used cars data
- **Authors**: Michael Beer
- **Year**: 2007
- **Venue**: AStA Advances in Statistical Analysis
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/s10182-006-0015-9
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/s10182-006-0015-9, 2026-12-03)
- **Cited in document**: no
- **Note**: Inferencia bootstrap sobre índice hedónico de autos usados; conexión con el intervalo bootstrap del documento; no listada.


### C3 — Aprendizaje automático para precios de autos usados

**Query**: `hedonic pricing used cars` · `hedonic regression used car prices online listings` · `mileage depreciation used car regression`

#### P024 — Machine learning for predicting used car resale prices using granular vehicle equipment information
- **Authors**: Svenja Bergmann; Stefan Feuerriegel
- **Year**: 2024
- **Venue**: Expert Systems with Applications
- **Citations**: 38 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.eswa.2024.125640
- **Layer**: L2
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.eswa.2024.125640 + abstract, 2026-12-03)
- **Cited in document**: no
- **Abstract analysis** (L2): Bergmann y Feuerriegel (2024) procesan 50.000 opciones de equipamiento y predicen el valor de reventa sobre 92.239 ventas con configuración única por vehículo: incluir equipamiento granular mejora el MAE 3,27 % de forma significativa. Comparación con el documento: los atributos granulares ausentes en anuncios cubanos son justamente la pérdida de muestra reportada; el informe no modela equipamiento y usa un hedónico log-lineal simple. L2 leído (abstract OpenAlex).

#### P025 — Using Linear Regression For Used Car Price Prediction
- **Authors**: Sumeyra MUTİ; Kazım Yıldız
- **Year**: 2023
- **Venue**: International Journal of Computational and Experimental Science and Engineering
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.22399/ijcesen.1070505
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.22399/ijcesen.1070505)
- **Cited in document**: yes
- **Document reference**: [15]

#### P026 — How Much Is My Car Worth? A Methodology for Predicting Used Cars’ Prices Using Random Forest
- **Authors**: Nabarun Pal; Priya Arora; Puneet Kohli et al.
- **Year**: 2018
- **Venue**: Advances in intelligent systems and computing
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-030-03402-3_28
- **Layer**: L1
- **Source of metadata**: OpenAlex + arXiv:1711.06970 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [19]
- **Note**: Discrepancia año 2017/2018 documentada en la entrada [19].

#### P027 — ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing
- **Authors**: Kiran Madhusudhanan; Gunnar Behrens; Maximilian Stubbemann et al.
- **Year**: 2024
- **Venue**: IEEE International Conference on Big Data (BigData)
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/bigdata62323.2024.10825740
- **Layer**: L2
- **Source of metadata**: OpenAlex + arXiv:2403.03812 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [18]
- **Abstract analysis** (L2): Madhusudhanan et al. (2024) ProbSAINT: regresión tabular probabilística para precios de usados; modela incertidumbre de salida, no solo punto. Comparación: hedónica puntual con benchmarks vs. capa probabilística no incorporada; el documento reporta dispersión residual, no intervalos. L2 leído.

#### P028 — Price Prediction of Used Cars Using Machine Learning
- **Authors**: Chuyang Jin
- **Year**: 2021
- **Venue**: IEEE International Conference on Emergency Science and Information Technology (ICESIT)
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/icesit53460.2021.9696839
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1109/icesit53460.2021.9696839)
- **Cited in document**: yes
- **Document reference**: [16]

#### P029 — Used Car Price Prediction with Pyspark
- **Authors**: Maida Ahtesham; Javairia Zulfiqar
- **Year**: 2022
- **Venue**: Lecture Notes in Networks and Systems (Springer)
- **Citations**: 15 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-031-01942-5_17
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/978-3-031-01942-5_17)
- **Cited in document**: yes
- **Document reference**: [17]

#### P030 — The pricing of used electric vehicles via machine learning and hedonic price model: A comparative study
- **Authors**: Wentao Kang; Xiao Fu
- **Year**: 2026
- **Venue**: Computers & Industrial Engineering
- **Citations**: 3 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.cie.2026.111964
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.cie.2026.111964)
- **Cited in document**: yes
- **Document reference**: [10]

#### P031 — Second Hand Price Prediction for Tesla Vehicles
- **Authors**: Sayed Erfan Arefin
- **Year**: 2021
- **Venue**: arXiv
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://arxiv.org/abs/2101.03788
- **Layer**: L1
- **Source of metadata**: OpenAlex + arXiv:2101.03788 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [20]

#### P032 — Car Price Prediction using Machine Learning Techniques
- **Authors**: E. Gegić; B. Isaković; D. Keco et al.
- **Year**: 2019
- **Venue**: TEM Journal
- **Citations**: unknown (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.18421/tem81-16
- **Layer**: L1
- **Source of metadata**: entrada verificada del documento [14]; no en OpenAlex por DOI
- **Cited in document**: yes
- **Document reference**: [14]

#### P033 — Depreciation Patterns in the UAE Used Car Market: Evidence from Dubizzle Listings
- **Authors**: Adrian Magracia Miranda; Ain Bemisal Alavi; Mary Gella
- **Year**: 2026
- **Venue**: Journal of Business Insight and Innovation
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.63544/jbii.v5i6.110
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [11]

#### P034 — Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices: An Interpretable Hedonic Regression and Out-of-Sample Evaluation
- **Authors**: Zhaokang Du; Ziyan Yang; Yixin Zhang et al.
- **Year**: 2026
- **Venue**: Advances in Economics Management and Political Sciences
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.54254/2754-1169/2026.38524
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [9]


### C4 — Dispersión de precios y marketplaces online

**Query**: `price dispersion online marketplaces used vehicles` · `price dispersion heterogeneous sellers online marketplace` · `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets`

#### P035 — The emerging role of electronic marketplaces on the Internet
- **Authors**: Yannis Bakos
- **Year**: 1998
- **Venue**: Communications of the ACM
- **Citations**: 1723 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/280324.280330
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [48]

#### P036 — Prices and Price Dispersion on the Web: Evidence from the Online Book Industry
- **Authors**: Karen B. Clay; Ramayya Krishnan; Eric Wolff
- **Year**: 2001
- **Venue**: Journal of Industrial Economics
- **Citations**: 405 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/1467-6451.00161
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [49]
- **Abstract analysis** (L2): Clay y Taylor (2001): precio mínimo y dispersión persistente en libros online; información y búsqueda; «buenas» vs «malas» tiendas. Comparación: marco canónico para interpretar dispersión de precios pedidos; sin transacciones ni observación de búsqueda en el panel cubano. L2 leído.

#### P037 — Price Dispersion on the Internet: Good Firms and Bad Firms
- **Authors**: Kathy Baylis; Jeffrey M. Perloff
- **Year**: 2002
- **Venue**: Review of Industrial Organization
- **Citations**: 190 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1023/a:1020415304514
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [50]
- **Abstract analysis** (L2): Baylis y Brynjolfsson (2002): dispersión online mayor que tienda física; vendedores «buenos» precio bajo vs. «malos» precio alto. Comparación: precio pedido ≠ precio de mercado; el documento reporta dispersión dentro de celdas. L2 leído.

#### P038 — Price Setting in Online Markets: Does IT Click?
- **Authors**: Yuriy Gorodnichenko; Viacheslav Sheremirov; Oleksandr Talavera
- **Year**: 2018
- **Venue**: Journal of the European Economic Association
- **Citations**: 134 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1093/jeea/jvx050
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Gorodnichenko et al. (2018): precios online flexibles pero con inercia; listados vs. transacciones difieren; clics informan relevancia. Comparación: dispersión de anuncios pedidos ≠ transacciones; limitación declarada. L2 leído.

#### P039 — Product selection in online marketplaces
- **Authors**: Federico Etro
- **Year**: 2021
- **Venue**: Journal of Economics & Management Strategy
- **Citations**: 106 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/jems.12428
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/jems.12428)
- **Cited in document**: yes
- **Document reference**: [37]

#### P040 — Information, Search, and Price Dispersion
- **Authors**: Michael Roy Baye; John W. Morgan; Patrick A. Scholten
- **Year**: 2006
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://kelley.iu.edu/riharbau/RePEc/iuk/wpaper/bepp2006-11-baye-morgan-scholten.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P041 — Reducing Interference Bias in Online Marketplace Pricing Experiments
- **Authors**: David Holtz; Ruben Lobel; Inessa Liskovich et al.
- **Year**: 2020
- **Venue**: SSRN Electronic Journal
- **Citations**: 59 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.2139/ssrn.3583836
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2139/ssrn.3583836)
- **Cited in document**: yes
- **Document reference**: [36]

#### P042 — Online Price Dispersion Revisited: How Do Transaction Prices Differ from Listing Prices?
- **Authors**: Kexin Zhao; Xia Zhao; Jing Wei Deng
- **Year**: 2015
- **Venue**: Journal of Management Information Systems
- **Citations**: 29 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1080/07421222.2015.1029397
- **Layer**: L2
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1080/07421222.2015.1029397 + abstract, 2026-12-03)
- **Cited in document**: no
- **Abstract analysis** (L2): Zhao, Zhao y Deng (2015) comparan sistemáticamente precios de lista y precios de transacción en un marketplace online: la dispersión de los precios anunciados es el triple que la de los precios transados, y los determinantes de una y otra difieren. Los anuncios reflejan la percepción y estrategia del vendedor; las transacciones, el comportamiento del comprador. Comparación con el documento: es la contraparte empírica directa de la advertencia «precios pedidos, no transaccionados» (§71.4); el panel cubano no observa transacciones, por lo que su dispersión no puede equipararse a la de precios efectivos. L2 leído (abstract OpenAlex).


### C5 — Cuba: mercado automotor cubano y sector privado

**Query**: `Cuba automobile market private sector` · `Cuba used car market prices survey`

#### P043 — Cuba's Free-Market Experiment: Los Mercados Libres Campesinos, 1980–1986
- **Authors**: Jonathan Rosenberg
- **Year**: 1992
- **Venue**: Latin American Research Review
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1017/s0023879100037225
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P044 — Swap It on WhatsApp: The Moral Economy of Informal Online Exchange Networks in Contemporary Cuba
- **Authors**: Steffen Köhn; Nestor Siré
- **Year**: 2022
- **Venue**: The Journal of Latin American and Caribbean Anthropology
- **Citations**: 14 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/jlca.12583
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/jlca.12583, 2026-12-03)
- **Cited in document**: no
- **Note**: Etnografía de intercambio online informal en Cuba; contexto de plataformas, no precios de autos ni hedónico; no listada.

#### P045 — Island Transport, Car Ownership and Use: A Focus on Practices in Cuba, Malta, Mauritius and Singapore
- **Authors**: James P. Warren; Marcus Enoch
- **Year**: 2010
- **Venue**: Island Studies Journal
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.24043/isj.244
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.24043/isj.244)
- **Cited in document**: no

#### P046 — Electromobility and Energy Transition in Cuba
- **Authors**: Miguel Castro Fernández; Miriam Vilaragut Llanes; Jesús C. Hernández
- **Year**: 2024
- **Venue**: Sustainability
- **Citations**: 4 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3390/su16229688
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.3390/su16229688)
- **Cited in document**: yes
- **Document reference**: [30]


### C6 — Tipo de cambio informal/paralelo en economías duales

**Query**: `informal exchange rate dollarization Cuba` · `representative market rate informal FX Latin America` · `Cuba informal dollar exchange rate TRMI elTOQUE` · `parallel exchange rate dual currency pricing developing countries` · `informal currency market Cuba dollarization`

#### P047 — Real Exchange Rates in the Developing Countries: Concepts and Measure- ment
- **Authors**: Sebastián Edwards
- **Year**: 1989
- **Venue**: National Bureau of Economic Research
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3386/w2950
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P048 — Currency Misalignments and Exchange Rate Regimes in Emerging and Developing Countries*
- **Authors**: Virginie Coudert; Cécile Couharde
- **Year**: 2009
- **Venue**: Review of International Economics
- **Citations**: 99 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1111/j.1467-9396.2008.00782.x
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P049 — Exchange Rate Arrangements and Currency Convertibility: Developments and Issues
- **Authors**: R. Johnston; Mark Swinburne; RJohnston@imf.org et al.
- **Year**: 1999
- **Venue**: World economic and financial surveys
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.5089/9781557757951.083
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P050 — Cuba's Underground Economy
- **Authors**: Archibald R. M. Ritter
- **Year**: 2004
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://www.carleton.ca/economics/wp-content/uploads/cep04-12.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [31]

#### P051 — Currency exchange in post-ordenamiento Cuba: An exploration of institutional waiting for dollar purchases.
- **Authors**: Duzan Dussier Ávila Castellanos
- **Year**: 2024
- **Venue**: Revista Foro Cubano
- **Citations**: 2 (source: OpenAlex, fetched 2026-12-03)
- **URL**: http://dx.doi.org/10.22518/jour.rfc/2023.6a02
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [32]

#### P052 — Looking into informal currency markets as Limit Order Books: impact of market makers
- **Authors**: Alejandro García Figal; Alejandro Lage Castellanos; Roberto Mulet
- **Year**: 2025
- **Venue**: arXiv:2503.03858 [q-fin.TR]
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://arxiv.org/abs/2503.03858
- **Layer**: L3
- **Source of metadata**: OpenAlex + arXiv + PDF arXiv (L3)
- **Cited in document**: yes
- **Document reference**: [53]
- **Abstract analysis** (L3): García Figal, Lage Castellanos y Mulet (2025): mercado informal de divisas cubano como libro de órdenes (LOB); scrapean ElTOQUE (fuente citada por el paper; jul-2021–feb-2025; 814.233 órdenes; 95,11% clasificadas; regex + validación humana vs. muestra); spreads/liquidez; mercado-maker mejora calidad. Comparación: respalda H3; comparte scraping informal de señales de precio; el documento usa TRMI diaria con convención 930 CUP/USD al 18/11/2026, no microestructura. L3 leído (PDF arXiv completo).

#### P053 — Using AI in the informal currency market: evidence from Cuba
- **Authors**: Pavel Vidal Alejandro; Carlos Enrique Muñiz-Cuza; Abraham Calas Torres
- **Year**: 2024
- **Venue**: Applied Economics
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1080/00036846.2024.2416091
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [29]
- **Abstract analysis** (L2): Vidal Alejandro, Muñiz-Cuza y Calas Torres (2024): metodología con IA para estimar tasa paralela en el mercado informal de divisas cubano; tasa informal desde datos no oficiales. Comparación: apoya metodológicamente convertir con tasa informal (TRMI) en economía dual cubana; referencia [29]; PDF bloqueado (Cloudflare), L3 intentado sin éxito. L2 leído.


### C7 — Vehículos en países en desarrollo y propiedad

**Query**: `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets` · `car ownership developing countries transport`

#### P054 — The Road Ahead for Hybrid or Electric Vehicles in Developing Countries: Market Growth, Infrastructure, and Policy Needs
- **Authors**: Mohammad Shamsuddoha; Tasnuba Nasir
- **Year**: 2025
- **Venue**: World Electric Vehicle Journal
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.3390/wevj16030180
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P055 — Income's effect on car and vehicle ownership, worldwide: 1960–2015
- **Authors**: Joyce Dargay; Dermot Gately
- **Year**: 1999
- **Venue**: Transportation Research Part A Policy and Practice
- **Citations**: 623 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/s0965-8564(98)00026-3
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [51]

#### P056 — Digital platforms and institutional voids in developing countries: The case of ride-hailing markets
- **Authors**: Richard Heeks; Juan Erasmo Gomez-Morantes; Mark Graham et al.
- **Year**: 2021
- **Venue**: World Development
- **Citations**: 194 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.worlddev.2021.105528
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P057 — The geography of car ownership in Mexico City: a joint model of households’ residential location and car ownership decisions
- **Authors**: Erick Guerra
- **Year**: 2015
- **Venue**: Journal of Transport Geography
- **Citations**: 113 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jtrangeo.2015.01.014
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.jtrangeo.2015.01.014)
- **Cited in document**: yes
- **Document reference**: [33]

#### P058 — Transitions into and out of Car Ownership among Low-Income Households in the United States
- **Authors**: Nicholas J. Klein; Rounaq Basu; Michael Smart
- **Year**: 2023
- **Venue**: Journal of Planning Education and Research
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1177/0739456x231163755
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1177/0739456x231163755)
- **Cited in document**: yes
- **Document reference**: [34]

#### P059 — Auto insurance affordability and the gap in car ownership: An analysis of transportation burden
- **Authors**: Tat Srisan; Paul M. Ong; Tierra S. Bills
- **Year**: 2026
- **Venue**: Transport Policy
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.tranpol.2026.104491
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.tranpol.2026.104491)
- **Cited in document**: yes
- **Document reference**: [35]


### C8 — Calidad de datos, procedencia y reproducibilidad

**Query**: `data provenance auditing reproducible research` · `data provenance reproducible research data quality ML pipelines` · `FAIR data reproducible scraping web data`

#### P060 — A Survey of Data Quality Requirements That Matter in ML Development Pipelines
- **Authors**: Maria Priestley; Fionntán O'Donnell; Elena Paslaru Bontas Simperl
- **Year**: 2023
- **Venue**: Journal of Data and Information Quality
- **Citations**: 157 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3592616
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [23]
- **Abstract analysis** (L2): Priestley, O'Donnell y Simperl (2023): taxonomía de requisitos de calidad que importan en pipelines ML; calidad, trazabilidad, reproducibilidad. Comparación: sostiene «procedencia como objeto de auditoría» [23]; PDF bloqueado (Cloudflare ACM), L2 por abstract. L2 leído.

#### P061 — Data Provenance in Security and Privacy
- **Authors**: Bofeng Pan; Natalia Stakhanova; Suprio Ray
- **Year**: 2023
- **Venue**: ACM Computing Surveys
- **Citations**: 130 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3593294
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [57]

#### P062 — Auditing Data Provenance in Text-Generation Models
- **Authors**: Congzheng Song; Vitaly Shmatikov
- **Year**: 2019
- **Venue**: ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)
- **Citations**: 345 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3292500.3330885
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [58]

#### P063 — SPADE: Support for Provenance Auditing in Distributed Environments
- **Authors**: Ashish Gehani; Dawood Tariq
- **Year**: 2012
- **Venue**: Lecture notes in computer science
- **Citations**: 337 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/978-3-642-35170-9_6
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/978-3-642-35170-9_6, 2026-12-03)
- **Cited in document**: no
- **Note**: Obra fundacional de auditoría de procedencia distribuida; no aparece en las 58 referencias del documento.

#### P064 — Supporting Better Insights of Data Science Pipelines with Fine-grained Provenance
- **Authors**: Adriane P. Chapman; Luca Lauro; Paolo Missier et al.
- **Year**: 2024
- **Venue**: ACM Transactions on Database Systems
- **Citations**: 36 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1145/3644385
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P065 — Decision Provenance: Harnessing Data Flow for Accountable Systems
- **Authors**: Jatinder Singh; Jennifer Cobbe; Chris Norval
- **Year**: 2018
- **Venue**: IEEE Access
- **Citations**: 197 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1109/access.2018.2887201
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P066 — Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs
- **Authors**: Richard Hohensinner; Belgin Mutlu; Inti Gabriel Mendoza Estrada et al.
- **Year**: 2026
- **Venue**: arXiv
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://arxiv.org/abs/2601.14311
- **Layer**: L3
- **Source of metadata**: OpenAlex + arXiv:2601.14311 + PDF arXiv (L3)
- **Cited in document**: yes
- **Document reference**: [24]
- **Abstract analysis** (L3): Hohensinner et al. (2026): survey de procedencia/transparencia/trazabilidad (95 pubs; taxonomía; procedencia se pierde sin proceso activo; logging/watermarking; atribución y reproducibilidad; orientado a LLMs). Comparación: documento cita [24]; su foco LLM, informe aplica a datos raspados no-LLM; PDF arXiv completo (intro + conclusión). L3.

#### P067 — Data Isotopes for Data Provenance in DNNs
- **Authors**: Emily Wenger; Xiuyu Li; Ben Y. Zhao et al.
- **Year**: 2024
- **Venue**: Proceedings on Privacy Enhancing Technologies
- **Citations**: 24 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.56553/popets-2024-0024
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.56553/popets-2024-0024)
- **Cited in document**: yes
- **Document reference**: [25]

#### P068 — FAIR data pipeline: provenance-driven data management for traceable scientific workflows
- **Authors**: Sonia Mitchell; Andrew Lahiff; Nathan Cummings et al.
- **Year**: 2022
- **Venue**: Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences
- **Citations**: 63 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1098/rsta.2021.0300
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P069 — Securing Big Data Provenance for Auditors: The Big Data Provenance Black Box as Reliable Evidence
- **Authors**: Deniz A. Appelbaum
- **Year**: 2016
- **Venue**: Journal of Emerging Technologies in Accounting
- **Citations**: 132 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.2308/jeta-51473
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2308/jeta-51473, 2026-12-03)
- **Cited in document**: no
- **Note**: Procedencia como evidencia de auditoría; contraste directo con el «expediente de 15 artefactos»; no listada.

#### P070 — Machine Learning Pipelines: Provenance, Reproducibility and FAIR Data Principles
- **Authors**: Sheeba Samuel; Frank Löffler; Birgitta König‐Ries
- **Year**: 2021
- **Venue**: Lecture notes in computer science
- **Citations**: 65 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/978-3-030-80960-7_17
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P071 — A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning
- **Authors**: Markela Muça; Klodiana Bani; Amarildo Alla
- **Year**: 2026
- **Venue**: International Journal of Advanced Computer Science and Applications
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.14569/ijacsa.2026.0170845
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.14569/ijacsa.2026.0170845)
- **Cited in document**: yes
- **Document reference**: [26]


### C9 — Web scraping: ética y legalidad

**Query**: `web scraping research ethics legal` · `FAIR data reproducible scraping web data`

#### P072 — The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale
- **Authors**: Guilherme Penedo; Hynek Kydlíček; Loubna Ben Allal et al.
- **Year**: 2024
- **Venue**: neural information processing systems
- **Citations**: 2004 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.52202/079017-0970
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P073 — Web scraping for research: Legal, ethical, institutional, and scientific considerations
- **Authors**: Megan A. Brown; Andrew Gruen; Gabe Maldoff et al.
- **Year**: 2025
- **Venue**: Big Data & Society
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1177/20539517251381686
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [22]

#### P074 — Web Scraping or Web Crawling: State of Art, Techniques, Approaches and Application
- **Authors**: Moaiad Ahmad Khder
- **Year**: 2021
- **Venue**: International Journal of Advances in Soft Computing and its Applications
- **Citations**: 528 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.15849/ijasca.211128.11
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P075 — Legality and Ethics of Web Scraping
- **Authors**: Vlad Krotov; Leigh Johnson; Leiser Silva
- **Year**: 2020
- **Venue**: Communications of the Association for Information Systems
- **Citations**: 227 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.17705/1cais.04724
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [21]

#### P076 — Algorithmic thinking in the public interest: navigating technical, legal, and ethical hurdles to web scraping in the social sciences
- **Authors**: Alex Luscombe; Kevin Dick; Kevin Walby
- **Year**: 2021
- **Venue**: Quality & Quantity
- **Citations**: 118 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1007/s11135-021-01164-0
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P077 — The Ethics of Web Scraping In Research: A Review: Investigating the Boundaries, Legal Implications, and Societal Acceptance of Web Scraping As a Data Collection Method
- **Authors**: Iboro Akpan Essien; Ayobami Olwadamilola Adebayo; Afeez Ajani Afuwape et al.
- **Year**: 2023
- **Venue**: Journal of Frontiers in Multidisciplinary Research
- **Citations**: 23 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.54660/.jfmr.2023.4.1.529-538
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [27]

#### P078 — The Legality and Ethics of Web Scraping in Archaeology
- **Authors**: Jonathan Paige
- **Year**: 2024
- **Venue**: Advances in Archaeological Practice
- **Citations**: 8 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1017/aap.2023.42
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [28]


### C10 — Diferenciación de marca y heterogeneidad de precio

**Query**: `brand tier price heterogeneity automobiles` · `brand premium luxury vs economy used car pricing`

#### P079 — How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity and Marketing-Mix Response?
- **Authors**: Hannes Datta; Kusum L. Ailawadi; Harald J. van Heerde
- **Year**: 2017
- **Venue**: Journal of Marketing
- **Citations**: 421 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1509/jm.15.0340
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [52]

#### P080 — The Identity of Luxury Brands
- **Authors**: Klaus Heine
- **Year**: 2012
- **Venue**: DepositOnce
- **Citations**: 30 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://depositonce.tu-berlin.de/handle/11303/3419
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P081 — What drives brands’ price response metrics? An empirical examination of the Chinese packaged goods industry
- **Authors**: Bernadette J. van Ewijk; Els Gijsbrechts; Jan‐Benedict E.M. Steenkamp
- **Year**: 2021
- **Venue**: International Journal of Research in Marketing
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-03)
- **URL**: https://doi.org/10.1016/j.ijresmar.2021.10.005
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no


## Recency distribution

| Year | In map (n=81) | In document bibliography (n=51) |
|---|---|---|
| 2026 | 7 | 0 |
| 2025 | 3 | 0 |
| 2024 | 9 | 0 |
| 2023 | 5 | 0 |
| 2022 | 3 | 0 |
| ≤2021 | 54 | 0 |
| unknown | 0 | 51 |

La distribución «In document bibliography» se calcula sobre los años explícitos en las 58 fichas de `Data/referencias.md` (las fichas sin año —fuentes institucionales— quedan en `unknown`). El mapa incluye 9 obras nuevas respecto a v3, tres de ellas L2 leídas por abstract.

## Venue distribution

| Venue | Count in map |
|---|---|
| Applied Economics | 3 |
| American Economic Review | 2 |
| arXiv | 2 |
| Journal of Industrial Economics | 2 |
| Lecture notes in computer science | 2 |
| RePEc: Research Papers in Economics | 2 |
| ACM Computing Surveys | 1 |
| ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) | 1 |
| ACM Transactions on Database Systems | 1 |
| Advances in Archaeological Practice | 1 |
| Advances in Economics Management and Political Sciences | 1 |
| Advances in intelligent systems and computing | 1 |
| AIS Electronic Library (AISeL) | 1 |
| arXiv:2503.03858 [q-fin.TR] | 1 |
| AStA Advances in Statistical Analysis | 1 |
| Big Data & Society | 1 |
| Communications of the ACM | 1 |
| Communications of the Association for Information Systems | 1 |
| Computers & Industrial Engineering | 1 |
| DepositOnce | 1 |
| Econometrica | 1 |
| Economica | 1 |
| Expert Systems with Applications | 1 |
| Federal Reserve Bank of New York Economic Policy Review | 1 |
| HAL | 1 |
| IEEE Access | 1 |
| IEEE International Conference on Big Data (BigData) | 1 |
| IEEE International Conference on Emergency Science and Information Technology (ICESIT) | 1 |
| International Journal of Advanced Computer Science and Applications | 1 |
| International Journal of Advances in Soft Computing and its Applications | 1 |
| International Journal of Computational and Experimental Science and Engineering | 1 |
| International Journal of Production Economics | 1 |
| International Journal of Research in Marketing | 1 |
| Island Studies Journal | 1 |
| Journal of Applied Econometrics | 1 |
| Journal of Business (reimpresión 1971, Harvard UP; OpenAlex indexa la reimpresión 1971) | 1 |
| Journal of Business Insight and Innovation | 1 |
| Journal of Data and Information Quality | 1 |
| Journal of Economic Theory | 1 |
| Journal of Economics & Management Strategy | 1 |
| Journal of Emerging Technologies in Accounting | 1 |
| Journal of Frontiers in Multidisciplinary Research | 1 |
| Journal of Management Information Systems | 1 |
| Journal of Marketing | 1 |
| Journal of Planning Education and Research | 1 |
| Journal of Retailing and Consumer Services | 1 |
| Journal of the European Economic Association | 1 |
| Journal of Transport Geography | 1 |
| Latin American Research Review | 1 |
| Lecture Notes in Networks and Systems (Springer) | 1 |
| Management Science | 1 |
| National Bureau of Economic Research | 1 |
| neural information processing systems | 1 |
| Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences | 1 |
| Physica A Statistical Mechanics and its Applications | 1 |
| Proceedings on Privacy Enhancing Technologies | 1 |
| Quality & Quantity | 1 |
| Quantitative Economics | 1 |
| Real Estate Economics | 1 |
| Review of Industrial Organization | 1 |
| Review of International Economics | 1 |
| Revista Foro Cubano | 1 |
| Selçuk Üniversitesi Sosyal Bilimler Enstitüsü Dergisi | 1 |
| SSRN Electronic Journal | 1 |
| Sustainability | 1 |
| TEM Journal | 1 |
| The Journal of Latin American and Caribbean Anthropology | 1 |
| The Quarterly Journal of Economics | 1 |
| The RAND Journal of Economics | 1 |
| Transport Policy | 1 |
| Transportation Research Part A Policy and Practice | 1 |
| World Development | 1 |
| World economic and financial surveys | 1 |
| World Electric Vehicle Journal | 1 |

## Likely missing important works

Criterios (uno o más): **(a)** top-5 por citas en un clúster directamente relevante para una afirmación portante del documento y **no listado** en las 58 referencias; **(b)** obra fundacional de un sub-área declarada central y no listada; **(c)** obra del mismo tema/sede publicada en los últimos 18 meses y no listada. Conteos OpenAlex al 2026-12-03. Semántica: «no listada» = **ausente de `Data/referencias.md`**, con independencia de que sea mencionada en prosa. **Se excluyen explícitamente [45]–[58]**: las catorce obras que v3 marcaba como ausentes ya fueron incorporadas por el documento y no se reportan aquí. Los ID `P###` remiten a las entradas de este mapa.

### P063 — SPADE: Support for Provenance Auditing in Distributed Environments
- **Cluster**: Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: (b) Obra fundacional de auditoría de procedencia distribuida (337 citas, top-5 de C8); el documento declaró «procedencia como objeto de auditoría» y cita Priestley [23], Hohensinner [24], Pan [57] y Song [58], pero no este antecedente. No listada.

### P074 — Web Scraping or Web Crawling: State of Art, Techniques, Approaches and Application
- **Cluster**: Web scraping: ética y legalidad
- **Why likely missing**: (a) 528 citas, top-5 de C9; revisión canónica de técnicas de scraping, directamente pertinente al pipeline de 8 portales. No listada.

### P065 — Decision Provenance: Harnessing Data Flow for Accountable Systems
- **Cluster**: Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: (a) 197 citas, top-5 de C8; trazabilidad para sistemas responsables, contraste natural con el expediente de 15 artefactos. No listada.

### P056 — Digital platforms and institutional voids in developing countries: The case of ride-hailing markets
- **Cluster**: Vehículos en países en desarrollo y propiedad
- **Why likely missing**: (a) 194 citas, top-5 de C7; plataformas digitales en países en desarrollo, marco para los marketplaces cubanos. No listada.

### P003 — Perfect Competition in Markets With Adverse Selection
- **Cluster**: Selección adversa y mercado de usados
- **Why likely missing**: (a) 172 citas, top-5 de C1; modelo canónico de competencia con selección adversa, contraparte teórica de la dispersión local. No listada.

### P038 — Price Setting in Online Markets: Does IT Click?
- **Cluster**: Dispersión de precios y marketplaces online
- **Why likely missing**: (a) 134 citas, top-5 de C4; documenta que precios de lista y transacción difieren, afirmación portante del documento. No listada.

### P069 — Securing Big Data Provenance for Auditors: The Big Data Provenance Black Box as Reliable Evidence
- **Cluster**: Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: (a) 132 citas en C8; procedencia como evidencia auditora, vecina directa del diferenciador declarado. No listada.

### P047 — Real Exchange Rates in the Developing Countries: Concepts and Measure- ment
- **Cluster**: Tipo de cambio informal/paralelo en economías duales
- **Why likely missing**: (a)/(b) 119 citas, top-5 de C6 y marco clásico de tipos de cambio en países en desarrollo; útil para matizar la elección de TRMI frente a tasa oficial. No listada.

### P076 — Algorithmic thinking in the public interest: navigating technical, legal, and ethical hurdles to web scraping in the social sciences
- **Cluster**: Web scraping: ética y legalidad
- **Why likely missing**: (a) 118 citas en C9; ética/legalidad del scraping en ciencias sociales, mismo eje que [21]/[22]. No listada.

### P006 — Trading dynamics in decentralized markets with adverse selection
- **Cluster**: Selección adversa y mercado de usados
- **Why likely missing**: (a) 102 citas en C1; dinámica de intercambio con asimetría, complemento de Gavazza [46]. No listada.

### P040 — Information, Search, and Price Dispersion
- **Cluster**: Dispersión de precios y marketplaces online
- **Why likely missing**: (a) 97 citas, top-5 de C4; revisión canónica de búsqueda y dispersión, marco de la dispersión dentro de celdas. No listada.

### P054 — The Road Ahead for Hybrid or Electric Vehicles in Developing Countries: Market Growth, Infrastructure, and Policy Needs
- **Cluster**: Vehículos en países en desarrollo y propiedad
- **Why likely missing**: (c) 2025, mismo tema (vehículos en países en desarrollo) y ventana de 18 meses; 48 citas. No listada.

### P024 — Machine learning for predicting used car resale prices using granular vehicle equipment information
- **Cluster**: Aprendizaje automático para precios de autos usados
- **Why likely missing**: (a) 38 citas, top-5 de C3; muestra que los atributos granulares mejoran la predicción, justo la variable ausente que el documento reporta como pérdida de muestra. No listada.

### P080 — The Identity of Luxury Brands
- **Cluster**: Diferenciación de marca y heterogeneidad de precio
- **Why likely missing**: (a) top-3 de C10 (31 citas); literatura de marcas de lujo, tras la cual el documento distingue tiers sin citar este marco. No listada.

### P042 — Online Price Dispersion Revisited: How Do Transaction Prices Differ from Listing Prices?
- **Cluster**: Dispersión de precios y marketplaces online
- **Why likely missing**: (a)/(b) evidencia directa de que la dispersión de anuncios triplica la de transacciones y tener determinantes distintos; ancla empírica de la salvedad «pedido ≠ transado». No listada.

### P081 — What drives brands’ price response metrics? An empirical examination of the Chinese packaged goods industry
- **Cluster**: Diferenciación de marca y heterogeneidad de precio
- **Why likely missing**: (a) 25 citas en C10; respuesta de precio por marca, complemento de Datta [52]. No listada.

### P045 — Island Transport, Car Ownership and Use: A Focus on Practices in Cuba, Malta, Mauritius and Singapore
- **Cluster**: Cuba: mercado automotor cubano y sector privado
- **Why likely missing**: (b) uno de los pocos trabajos indexados sobre propiedad/uso de autos en Cuba (20 citas); contexto insular, no hedónico. No listada.

### P011 — Durables and lemons: Private information and the market for cars
- **Cluster**: Selección adversa y mercado de usados
- **Why likely missing**: (c) 2026, *Quantitative Economics*, mismo tema que H2 y ventana de 18 meses; cuantifica la penalidad limón (12 % el primer año). No listada.

**Observación de cobertura.** Las búsquedas de control sobre Cuba (`Cuba used car hedonic price`, `Cuba car prices online listings`, `Cuba used vehicle price empirical`, `Cuba automotive market prices study`, `used car price Cuba marketplace data`) recuperan trabajos cubanos de economía, turismo, divisas, reformas y plataformas de intercambio —p. ej. Köhn y Siré 2022 (C5)— pero ningún estudio hedónico de precios de autos usados en Cuba. El único trabajo cubano de precios vehiculares indexado que se acerca es García Figal [53], sobre divisas, no automóviles. Literatura gris no indexada (repositorios, tesis, boletines) no puede descartarse con estas fuentes.

## Hypothesis checks (from plan)

### H1 — No hay trabajo hedónico empírico sobre autos usados en Cuba

**Observación (sin veredicto).** Los clústeres C2 (hedónico automotriz) y C3 (ML de precios) reúnen 19 y 11 obras respectivamente, de EE. UU., Europa, China, Emiratos Árabes Unidos, Turquía, Alemania, Dinamarca y Suiza —incluidas Griliches [45], Hulten [12], Prieto [54], Engers [55], Requena-Silvente [56], Du [9] y las nuevas entradas Prado, Koç-Kostak y Beer— y **ninguna estima precios de autos usados en Cuba**. Las cinco consultas de control dirigidas a Cuba devuelven trabajos sobre economía cubana, turismo, divisas, transporte insular y redes de intercambio online (C5), sin ningún modelo hedónico de precios automotor. La bibliografía del documento tampoco contiene tal obra: sus referencias cubanas son normativa [42], estadística [43], dato TRMI [44], divisas [29], [53], electromovilidad [30] y sector privado/propiedad [31]–[35]. **Salvedad de cobertura:** `websearch` caído (HTTP 402), Semantic Scholar 403, búsqueda limitada a OpenAlex + arXiv; no puede descartarse literatura gris cubana no indexada. La carga de la afirmación queda documentada, no resuelta por este mapa.

### H2 — La selección adversa documentada es consistente con la dispersión observada (sin prueba causal)

**Observación (sin veredicto).** C1 aporta los mecanismos: Akerlof [1] (base teórica), Gavazza [46] (heterogeneidad de calidad y ganancias del comercio), Emons-Sheldon [47] (evidencia «lemons»), Lewis [2], Peterson [3], Englmaier [4], Che [5], Wolf-Muhanna [6], Sultan [7], Tilles [8], Frota Neto [38], más Azevedo-Gottlieb, Camargo-Lester y Blundell et al. 2026 (penalidad limón del 12 % en el primer año, decreciente con la antigüedad). C4 aporta la dispersión: Bakos [48], Clay [49], Baylis-Perloff [50], Gorodnichenko et al., Baye et al., Etro [37], Holtz [36] y Zhao et al. 2015 (dispersión de anuncios 3× la de transacciones, con determinantes distintos). El panel cubano reporta dispersión dentro de celdas marca/modelo/año, rechaza «misma distribución» entre tiers (Kruskal-Wallis, p<0,001; §Resumen) y atribuye la pendiente positiva de antigüedad a selección hacia el subconjunto con kilometraje declarado (§71.2). **Límite:** no hay transacciones, ni calidad oculta observada, ni asignación aleatoria; los precios son pedidos (§71.4). La consistencia entre mecanismos y patrón observado es descriptiva; este mapa no establece causalidad ni cuantifica la penalidad en el mercado cubano.

### H3 — El uso de tasas de cambio informales está respaldado en economías bimonetarias

**Observación (sin veredicto).** C6 reúne la literatura de tipos paralelo/informal: Vidal Alejandro [29] (estimación con IA de la tasa paralela cubana), García Figal [53] (mercado informal cubano como libro de órdenes, scraping de elTOQUE), Ávila Castellanos [32], Ritter [31], y los marcos generales de Edwards (1989), Coudert-Couharde (2009), Johnston et al. (1999), el sistema de tipos duales/múltiples y *Parallel Currency Markets in Developing Countries* (FMI, 1990). El conjunto documenta que la tasa informal es medible, volátil y preferible a la oficial para valorar operaciones que ocurren en divisa informal, y que la elección de tasa modifica los resultados convertidos; **no postula una «tasa representativa informal» universal**. El documento adopta la TRMI diaria de elTOQUE [44] con convención fija de 930 CUP/USD al 18/11/2026 (§23, §71.4), conserva la serie diaria como referencia histórica y excluye la tasa oficial (§52). **Límite:** este mapa no verifica si la convención 930 reproduce la serie que emplea la literatura; esa comprobación pertenece a las pasadas E3/V3.

## Sources used

- **WebSearch**: 25 consultas del preset Standard preparadas; herramienta **fallida** con HTTP 402 al ejecutarla el 2026-12-03 (mismo fallo que v3). **0 resultados**. Se registra el fallo y se activa el fallback; no se inventan resultados de búsqueda web.
- **Semantic Scholar API**: **403 Forbidden** (reintento único el 2026-12-03). 0 resultados; sin API key.
- **OpenAlex API** (`https://api.openalex.org/works`): 25 consultas de descubrimiento (`search=…&per_page=8&select=…`, 200 filas), 5 consultas de control para H1 (50 filas), 8 re-consultas por título exacto y 4 búsquedas complementarias/abstracts. `cited_by_count` consultado el **2026-12-03** para las obras recuperadas; las demás conservan el conteo de v3 (2026-12-02), marcado en `Source of metadata`. `abstract_inverted_index` usado para los tres L2 nuevos. Sin límite de tasa activado.
- **arXiv API** (`export.arxiv.org/api/query`): consultas de control sobre `used car price`, `used car`+`hedonic`, `Cuba`+`exchange rate` y `vehicle prices`+`Cuba`; no aportaron papers nuevos relevantes. Se reutilizan los PDFs L3 de v3 (Hulten, García Figal [53], Hohensinner [24]) sin re-descarga.
- **Bibliografía del documento**: `Data/referencias.md` (58 entradas [1]–[58]; 35 citadas en prosa / 23 sólo listadas según la cabecera del archivo) e `INFORME_TECNICO.md` §70, §71.6 y §71.7. Es la fuente de `Cited in document` y `Document reference`.
- **Mapa anterior**: `reviews/corpus-diploma-2026-12-02-v3.e2-literature.md` (72 papers) como pool de partida; todos los metadatos y las calas L2/L3 se conservan y se actualizan contra las 58 referencias y los conteos v4.
- **Graceful failure / cobertura**: `L1 = %d ≥ 25` (50 %% del objetivo Standard), por lo que **no se marca `degraded: true`**; pero la cobertura depende de OpenAlex + arXiv + la bibliografía propia del documento, sin búsqueda semántica web ni Semantic Scholar. La literatura gris cubana no indexada no puede descartarse (H1).
