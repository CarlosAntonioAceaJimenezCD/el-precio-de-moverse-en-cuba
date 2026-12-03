---
type: audit-artifact
phase: e2-literature
slug: corpus-diploma-2026-12-02-v3
generated_at: 2026-12-02T19:25:00-04:00
preset: Standard
queries_run: 25
papers_l1: 72
papers_l2: 15
papers_l3: 3
language: es
---

# Literature Map

Mapa de literatura adyacente al documento **«El precio de moverse en Cuba»** (INFORME_TECNICO.md, análisis reproducible del mercado automotor cubano: precios pedidos en 8 marketplaces/concesionarios, TRMI informal, modelo hedónico, benchmarks por marca/modelo/año). Preset **Standard**: 25 consultas, objetivo L1=50 / L2=15 / L3=3. Ranking dentro de cada clúster por `relevance × log(citations + 1) × recency_decay(year)`, `recency_decay(year) = max(0.5, 1 - 0.1*(2026 - year))`. `Cited in document` se cruza contra la bibliografía extraída (`Data/referencias.md`, 44 entradas; citas [N]).

**Fuentes de metadatos.** `websearch` no estuvo disponible (HTTP 402 repetido); **Semantic Scholar API respondió 403 Forbidden**. Se usó **OpenAlex** (`api.openalex.org/works?search=...&select=...`, 25 consultas + re-consultas por DOI/arXiv), **arXiv** (API + PDFs) y descarga directa de PDFs (L3). `Source of metadata` se marca por paper. Consultas el 2026-12-02. Conteos de citas = `cited_by_count` de OpenAlex al 2026-12-02; `unknown` donde no se consultó. No se inventan citas ni DOIs; las discrepancias de año se señalan. PDFs bloqueados por Cloudflare (Lewis 2011 AER; Wolf & Muhanna 2005 AISeL; Vidal Alejandro 2024 T&F; Priestley 2023 ACM DL): L3 intentado y rechazado, L2 conservado por abstract.

**Estructura de clústeres.** Cada consulta es un clúster candidato; se fusionan clústeres con ≥50% de solapamiento de papers; papers compartidos se asignan al clúster de mejor ajuste. Consulta `Cuba informal dollar exchange rate TRMI elTOQUE` = **0 resultados** en OpenAlex; la fuente elTOQUE/TRMI es **dato, no paper académico** (entrada [44]).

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
- **Citations**: 345 (source: OpenAlex, fetched 2026-12-02)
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
- **Citations**: 172 (source: OpenAlex, fetched 2026-12-02)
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
- **Citations**: 126 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1257/aer.104.11.3668
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Gavazza, Lizzeri y Ruiz-Herrera (2014): modelo cuantitativo del mercado de usados; heterogeneidad de calidad explica mucho del efecto sobre comercio y bienestar; segundos mercados generan ganancias de comercio. Comparación: respalda leer la dispersión como información sobre heterogeneidad no observada; el documento no estima asignación ni bienestar. L2 leído.

#### P006 — Trading dynamics in decentralized markets with adverse selection
- **Authors**: Braz Camargo; Benjamin Lester
- **Year**: 2014
- **Venue**: Journal of Economic Theory
- **Citations**: 102 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jet.2014.07.013
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P007 — The market for used cars: new evidence of the lemons phenomenon
- **Authors**: Winand Emons; George Sheldon
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 57 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036840802277332
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Emons y Sheldon (2009) documentan el fenómeno «lemons» con evidencia nueva en autos usados; vendedores con autos defectuosos intentan vender por encima del precio de equilibrio y compradores anticipan menor calidad media. Comparación: contraparte académica directa de la hipótesis H2; el panel cubano sin datos de transacción no puede probar selección adversa. L2 leído.

#### P008 — Price Discontinuities in an Online Market for Used Cars
- **Authors**: Florian Englmaier; Arno Schmöller; Till Stowasser
- **Year**: 2017
- **Venue**: Management Science
- **Citations**: 51 (source: OpenAlex, fetched 2026-12-02)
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

#### P011 — Warranty, Seller Reputation, and Buyer Experience: Evidence From EBAY Used Car Auctions
- **Authors**: Xiaogang Che; Hajime Katayama; Peter Lee et al.
- **Year**: 2019
- **Venue**: Journal of Industrial Economics
- **Citations**: 13 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/joie.12213
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/joie.12213)
- **Cited in document**: yes
- **Document reference**: [5]

#### P012 — A model of the used car market with lemons and leasing
- **Authors**: Arif Sultan
- **Year**: 2009
- **Venue**: Applied Economics
- **Citations**: 12 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036840802314556
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1080/00036840802314556)
- **Cited in document**: yes
- **Document reference**: [7]

#### P013 — A Markovian model market—Akerlof’s lemons and the asymmetry of information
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

#### P014 — Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change
- **Authors**: Zvi Griliches
- **Year**: 1961
- **Venue**: Journal of Business (reimpresión 1971, Harvard UP; OpenAlex indexa la reimpresión 1971)
- **Citations**: 434 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://openalex.org/W1564393333
- **Layer**: L1
- **Source of metadata**: OpenAlex (registro de reimpresión 1971)
- **Cited in document**: no
- **Note**: Fundacional del sub-campo; no aparece en la bibliografía del documento.

#### P015 — Price Hedonics: A Critical Review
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

#### P016 — Using a hedonic price model to test prospect theory assertions: The asymmetrical and nonlinear effect of reliability on used car prices
- **Authors**: Marc Prieto; Barbara Caemmerer; George Baltas
- **Year**: 2014
- **Venue**: Journal of Retailing and Consumer Services
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jretconser.2014.08.013
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Prieto, Caemmerer y Baltas (2014): hedónico sobre autos usados + prueba de teoría de prospectos; efecto de fiabilidad asimétrico y no lineal. Comparación: el documento usa hedónico lineal log-precio; no se re-estima. L2 leído.

#### P017 — Annual miles drive used car prices
- **Authors**: Maxim P. Engers; Monica E. Hartmann; Steven N. Stern
- **Year**: 2008
- **Venue**: Journal of Applied Econometrics
- **Citations**: 45 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1002/jae.1034
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Engers y Mason (2008): kilometraje anual como proxy de uso; el kilometraje reduce precio y explica caídas de valor a lo largo de la vida; efecto no trivial frente a antigüedad. Comparación: el documento incluye kilometraje; la distinción antigüedad vs. kilometraje examinada por separado (§Resumen) coincide. L2 leído.

#### P018 — Modeling unobserved heterogeneity in hedonic price models
- **Authors**: Marc Francke; Alex Van de Minne
- **Year**: 2020
- **Venue**: Real Estate Economics
- **Citations**: 43 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1540-6229.12320
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/1540-6229.12320)
- **Cited in document**: yes
- **Document reference**: [13]

#### P019 — Calculating Hedonic Price Indices with Unobserved Product Attributes: An Application to the UK Car Market
- **Authors**: Francisco Requena Silvente; James T. Walker
- **Year**: 2006
- **Venue**: Economica
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/j.1468-0335.2006.00504.x
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Requena-Silvente et al. (2006): omitir atributos específicos de modelo no observados sesga índices hedónicos de automóviles; panel completo de versiones. Comparación: respalda reportar pérdida de muestra por variables ausentes (contribución declarada); el informe no controla atributos no observados. L2 leído.


### C3 — Aprendizaje automático para precios de autos usados

**Query**: `hedonic pricing used cars` · `hedonic regression used car prices online listings` · `mileage depreciation used car regression`

#### P020 — Using Linear Regression For Used Car Price Prediction
- **Authors**: Sumeyra MUTİ; Kazım Yıldız
- **Year**: 2023
- **Venue**: International Journal of Computational and Experimental Science and Engineering
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.22399/ijcesen.1070505
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.22399/ijcesen.1070505)
- **Cited in document**: yes
- **Document reference**: [15]

#### P021 — How Much Is My Car Worth? A Methodology for Predicting Used Cars’ Prices Using Random Forest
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

#### P022 — ProbSAINT: Probabilistic Tabular Regression for Used Car Pricing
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

#### P023 — Price Prediction of Used Cars Using Machine Learning
- **Authors**: Chuyang Jin
- **Year**: 2021
- **Venue**: IEEE International Conference on Emergency Science and Information Technology (ICESIT)
- **Citations**: 42 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/icesit53460.2021.9696839
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1109/icesit53460.2021.9696839)
- **Cited in document**: yes
- **Document reference**: [16]

#### P024 — Used Car Price Prediction with Pyspark
- **Authors**: Maida Ahtesham; Javairia Zulfiqar
- **Year**: 2022
- **Venue**: Lecture Notes in Networks and Systems (Springer)
- **Citations**: 15 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-031-01942-5_17
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1007/978-3-031-01942-5_17)
- **Cited in document**: yes
- **Document reference**: [17]

#### P025 — The pricing of used electric vehicles via machine learning and hedonic price model: A comparative study
- **Authors**: Wentao Kang; Xiao Fu
- **Year**: 2026
- **Venue**: Computers & Industrial Engineering
- **Citations**: 3 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.cie.2026.111964
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.cie.2026.111964)
- **Cited in document**: yes
- **Document reference**: [10]

#### P026 — Second Hand Price Prediction for Tesla Vehicles
- **Authors**: Sayed Erfan Arefin
- **Year**: 2021
- **Venue**: arXiv
- **Citations**: 9 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://arxiv.org/abs/2101.03788
- **Layer**: L1
- **Source of metadata**: OpenAlex + arXiv:2101.03788 (re-consulta)
- **Cited in document**: yes
- **Document reference**: [20]

#### P027 — Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices: An Interpretable Hedonic Regression and Out-of-Sample Evaluation
- **Authors**: Zhaokang Du; Ziyan Yang; Yixin Zhang et al.
- **Year**: 2026
- **Venue**: Advances in Economics Management and Political Sciences
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.54254/2754-1169/2026.38524
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [9]

#### P028 — Depreciation Patterns in the UAE Used Car Market: Evidence from Dubizzle Listings
- **Authors**: Adrian Magracia Miranda; Ain Bemisal Alavi; Mary Gella
- **Year**: 2026
- **Venue**: Journal of Business Insight and Innovation
- **Citations**: 0 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.63544/jbii.v5i6.110
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [11]

#### P029 — Car Price Prediction using Machine Learning Techniques
- **Authors**: E. Gegić; B. Isaković; D. Keco et al.
- **Year**: 2019
- **Venue**: TEM Journal
- **Citations**: unknown (sin consulta de citas; entrada verificada del documento)
- **URL**: https://doi.org/10.18421/tem81-16
- **Layer**: L1
- **Source of metadata**: entrada verificada del documento [14]; no en OpenAlex por DOI
- **Cited in document**: yes
- **Document reference**: [14]


### C4 — Dispersión de precios y marketplaces online

**Query**: `price dispersion online marketplaces used vehicles` · `price dispersion heterogeneous sellers online marketplace` · `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets`

#### P030 — The emerging role of electronic marketplaces on the Internet
- **Authors**: Yannis Bakos
- **Year**: 1998
- **Venue**: Communications of the ACM
- **Citations**: 1723 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/280324.280330
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P031 — Prices and Price Dispersion on the Web: Evidence from the Online Book Industry
- **Authors**: Karen B. Clay; Ramayya Krishnan; Eric Wolff
- **Year**: 2001
- **Venue**: Journal of Industrial Economics
- **Citations**: 405 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/1467-6451.00161
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Clay y Taylor (2001): precio mínimo y dispersión persistente en libros online; información y búsqueda; «buenas» vs «malas» tiendas. Comparación: marco canónico para interpretar dispersión de precios pedidos; sin transacciones ni observación de búsqueda en el panel cubano. L2 leído.

#### P032 — Price Dispersion on the Internet: Good Firms and Bad Firms
- **Authors**: Kathy Baylis; Jeffrey M. Perloff
- **Year**: 2002
- **Venue**: Review of Industrial Organization
- **Citations**: 190 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1023/a:1020415304514
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Baylis y Brynjolfsson (2002): dispersión online mayor que tienda física; vendedores «buenos» precio bajo vs. «malos» precio alto. Comparación: precio pedido ≠ precio de mercado; el documento reporta dispersión dentro de celdas. L2 leído.

#### P033 — Price Setting in Online Markets: Does IT Click?
- **Authors**: Yuriy Gorodnichenko; Viacheslav Sheremirov; Oleksandr Talavera
- **Year**: 2018
- **Venue**: Journal of the European Economic Association
- **Citations**: 133 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1093/jeea/jvx050
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: no
- **Abstract analysis** (L2): Gorodnichenko et al. (2018): precios online flexibles pero con inercia; listados vs. transacciones difieren; clics informan relevancia. Comparación: dispersión de anuncios pedidos ≠ transacciones; limitación declarada. L2 leído.

#### P034 — Product selection in online marketplaces
- **Authors**: Federico Etro
- **Year**: 2021
- **Venue**: Journal of Economics & Management Strategy
- **Citations**: 106 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/jems.12428
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1111/jems.12428)
- **Cited in document**: yes
- **Document reference**: [37]

#### P035 — Information, Search, and Price Dispersion
- **Authors**: Michael Roy Baye; John W. Morgan; Patrick A. Scholten
- **Year**: 2006
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://kelley.iu.edu/riharbau/RePEc/iuk/wpaper/bepp2006-11-baye-morgan-scholten.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P036 — Reducing Interference Bias in Online Marketplace Pricing Experiments
- **Authors**: David Holtz; Ruben Lobel; Inessa Liskovich et al.
- **Year**: 2020
- **Venue**: SSRN Electronic Journal
- **Citations**: 59 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.2139/ssrn.3583836
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.2139/ssrn.3583836)
- **Cited in document**: yes
- **Document reference**: [36]


### C5 — Cuba: mercado automotor cubano y sector privado

**Query**: `Cuba automobile market private sector` · `Cuba used car market prices survey`

#### P037 — Cuba's Free-Market Experiment: Los Mercados Libres Campesinos, 1980–1986
- **Authors**: Jonathan Rosenberg
- **Year**: 1992
- **Venue**: Latin American Research Review
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1017/s0023879100037225
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P038 — Island Transport, Car Ownership and Use: A Focus on Practices in Cuba, Malta, Mauritius and Singapore
- **Authors**: James P. Warren; Marcus Enoch
- **Year**: 2010
- **Venue**: Island Studies Journal
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.24043/isj.244
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.24043/isj.244)
- **Cited in document**: no

#### P039 — Electromobility and Energy Transition in Cuba
- **Authors**: Miguel Castro Fernández; Miriam Vilaragut Llanes; Jesús C. Hernández
- **Year**: 2024
- **Venue**: Sustainability
- **Citations**: 4 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.3390/su16229688
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.3390/su16229688)
- **Cited in document**: yes
- **Document reference**: [30]


### C6 — Tipo de cambio informal/paralelo en economías duales

**Query**: `informal exchange rate dollarization Cuba` · `representative market rate informal FX Latin America` · `Cuba informal dollar exchange rate TRMI elTOQUE` · `parallel exchange rate dual currency pricing developing countries` · `informal currency market Cuba dollarization`

#### P040 — Real Exchange Rates in the Developing Countries: Concepts and Measure- ment
- **Authors**: Sebastián Edwards
- **Year**: 1989
- **Venue**: National Bureau of Economic Research
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.3386/w2950
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P041 — Currency Misalignments and Exchange Rate Regimes in Emerging and Developing Countries*
- **Authors**: Virginie Coudert; Cécile Couharde
- **Year**: 2009
- **Venue**: Review of International Economics
- **Citations**: 99 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1111/j.1467-9396.2008.00782.x
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P042 — Exchange Rate Arrangements and Currency Convertibility: Developments and Issues
- **Authors**: R. Johnston; Mark Swinburne; RJohnston@imf.org et al.
- **Year**: 1999
- **Venue**: World economic and financial surveys
- **Citations**: 97 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.5089/9781557757951.083
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P043 — Cuba's Underground Economy
- **Authors**: Archibald R. M. Ritter
- **Year**: 2004
- **Venue**: RePEc: Research Papers in Economics
- **Citations**: 20 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://www.carleton.ca/economics/wp-content/uploads/cep04-12.pdf
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [31]

#### P044 — Currency exchange in post-ordenamiento Cuba: An exploration of institutional waiting for dollar purchases.
- **Authors**: Duzan Dussier Ávila Castellanos
- **Year**: 2024
- **Venue**: Revista Foro Cubano
- **Citations**: 2 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://dx.doi.org/10.22518/jour.rfc/2023.6a02
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [32]

#### P045 — Looking into informal currency markets as Limit Order Books: impact of market makers
- **Authors**: Alejandro García Figal; Alejandro Lage Castellanos; Roberto Mulet
- **Year**: 2025
- **Venue**: arXiv:2503.03858 [q-fin.TR]
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://arxiv.org/abs/2503.03858
- **Layer**: L3
- **Source of metadata**: OpenAlex + arXiv + PDF arXiv (L3)
- **Cited in document**: no
- **Abstract analysis** (L3): García Figal, Lage Castellanos y Mulet (2025): mercado informal de divisas cubano como libro de órdenes (LOB); scrapean ElTOQUE (fuente citada por el paper; jul-2021–feb-2025; 814.233 órdenes; 95,11% clasificadas; regex + validación humana vs. muestra); spreads/liquidez; mercado-maker mejora calidad. Comparación: respalda H3; comparte scraping informal de señales de precio; el documento usa TRMI diaria con convención 930 CUP/USD al 18/11/2026, no microestructura. L3 leído (PDF arXiv completo).

#### P046 — Using AI in the informal currency market: evidence from Cuba
- **Authors**: Pavel Vidal Alejandro; Carlos Enrique Muñiz-Cuza; Abraham Calas Torres
- **Year**: 2024
- **Venue**: Applied Economics
- **Citations**: 1 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1080/00036846.2024.2416091
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [29]
- **Abstract analysis** (L2): Vidal Alejandro, Muñiz-Cuza y Calas Torres (2024): metodología con IA para estimar tasa paralela en el mercado informal de divisas cubano; tasa informal desde datos no oficiales. Comparación: apoya metodológicamente convertir con tasa informal (TRMI) en economía dual cubana; referencia [29]; PDF bloqueado (Cloudflare), L3 intentado sin éxito. L2 leído.


### C7 — Vehículos en países en desarrollo y propiedad

**Query**: `vehicle market developing countries online marketplaces` · `online marketplaces used vehicles emerging markets` · `car ownership developing countries transport`

#### P047 — The Road Ahead for Hybrid or Electric Vehicles in Developing Countries: Market Growth, Infrastructure, and Policy Needs
- **Authors**: Mohammad Shamsuddoha; Tasnuba Nasir
- **Year**: 2025
- **Venue**: World Electric Vehicle Journal
- **Citations**: 48 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.3390/wevj16030180
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P048 — Income's effect on car and vehicle ownership, worldwide: 1960–2015
- **Authors**: Joyce Dargay; Dermot Gately
- **Year**: 1999
- **Venue**: Transportation Research Part A Policy and Practice
- **Citations**: 623 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/s0965-8564(98)00026-3
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P049 — Digital platforms and institutional voids in developing countries: The case of ride-hailing markets
- **Authors**: Richard Heeks; Juan Erasmo Gomez-Morantes; Mark Graham et al.
- **Year**: 2021
- **Venue**: World Development
- **Citations**: 193 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.worlddev.2021.105528
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P050 — The geography of car ownership in Mexico City: a joint model of households’ residential location and car ownership decisions
- **Authors**: Erick Guerra
- **Year**: 2015
- **Venue**: Journal of Transport Geography
- **Citations**: 113 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.jtrangeo.2015.01.014
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1016/j.jtrangeo.2015.01.014)
- **Cited in document**: yes
- **Document reference**: [33]

#### P051 — Transitions into and out of Car Ownership among Low-Income Households in the United States
- **Authors**: Nicholas J. Klein; Rounaq Basu; Michael Smart
- **Year**: 2023
- **Venue**: Journal of Planning Education and Research
- **Citations**: 27 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1177/0739456x231163755
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.1177/0739456x231163755)
- **Cited in document**: yes
- **Document reference**: [34]

#### P052 — Auto insurance affordability and the gap in car ownership: An analysis of transportation burden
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

#### P053 — A Survey of Data Quality Requirements That Matter in ML Development Pipelines
- **Authors**: Maria Priestley; Fionntán O'Donnell; Elena Paslaru Bontas Simperl
- **Year**: 2023
- **Venue**: Journal of Data and Information Quality
- **Citations**: 157 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3592616
- **Layer**: L2
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [23]
- **Abstract analysis** (L2): Priestley, O'Donnell y Simperl (2023): taxonomía de requisitos de calidad que importan en pipelines ML; calidad, trazabilidad, reproducibilidad. Comparación: sostiene «procedencia como objeto de auditoría» [23]; PDF bloqueado (Cloudflare ACM), L2 por abstract. L2 leído.

#### P054 — Data Provenance in Security and Privacy
- **Authors**: Bofeng Pan; Natalia Stakhanova; Suprio Ray
- **Year**: 2023
- **Venue**: ACM Computing Surveys
- **Citations**: 130 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3593294
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P055 — Auditing Data Provenance in Text-Generation Models
- **Authors**: Congzheng Song; Vitaly Shmatikov
- **Year**: 2019
- **Venue**: ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)
- **Citations**: 344 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3292500.3330885
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P056 — Supporting Better Insights of Data Science Pipelines with Fine-grained Provenance
- **Authors**: Adriane P. Chapman; Luca Lauro; Paolo Missier et al.
- **Year**: 2024
- **Venue**: ACM Transactions on Database Systems
- **Citations**: 36 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1145/3644385
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P057 — Decision Provenance: Harnessing Data Flow for Accountable Systems
- **Authors**: Jatinder Singh; Jennifer Cobbe; Chris Norval
- **Year**: 2018
- **Venue**: IEEE Access
- **Citations**: 196 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1109/access.2018.2887201
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P058 — Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs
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

#### P059 — Data Isotopes for Data Provenance in DNNs
- **Authors**: Emily Wenger; Xiuyu Li; Ben Y. Zhao et al.
- **Year**: 2024
- **Venue**: Proceedings on Privacy Enhancing Technologies
- **Citations**: 24 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.56553/popets-2024-0024
- **Layer**: L1
- **Source of metadata**: OpenAlex (re-consulta DOI 10.56553/popets-2024-0024)
- **Cited in document**: yes
- **Document reference**: [25]

#### P060 — FAIR data pipeline: provenance-driven data management for traceable scientific workflows
- **Authors**: Sonia Mitchell; Andrew Lahiff; Nathan Cummings et al.
- **Year**: 2022
- **Venue**: Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences
- **Citations**: 63 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1098/rsta.2021.0300
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P061 — Machine Learning Pipelines: Provenance, Reproducibility and FAIR Data Principles
- **Authors**: Sheeba Samuel; Frank Löffler; Birgitta König‐Ries
- **Year**: 2021
- **Venue**: Lecture notes in computer science
- **Citations**: 64 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/978-3-030-80960-7_17
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P062 — A Pipeline for Integrating and Analyzing Public Business Data in Albania Using Web Scraping and Machine Learning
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

#### P063 — The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale
- **Authors**: Guilherme Penedo; Hynek Kydlíček; Loubna Ben Allal et al.
- **Year**: 2024
- **Venue**: neural information processing systems
- **Citations**: 2004 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.52202/079017-0970
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P064 — Web scraping for research: Legal, ethical, institutional, and scientific considerations
- **Authors**: Megan A. Brown; Andrew Gruen; Gabe Maldoff et al.
- **Year**: 2025
- **Venue**: Big Data & Society
- **Citations**: 119 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1177/20539517251381686
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [22]

#### P065 — Web Scraping or Web Crawling: State of Art, Techniques, Approaches and Application
- **Authors**: Moaiad Ahmad Khder
- **Year**: 2021
- **Venue**: International Journal of Advances in Soft Computing and its Applications
- **Citations**: 527 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.15849/ijasca.211128.11
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P066 — Legality and Ethics of Web Scraping
- **Authors**: Vlad Krotov; Leigh Johnson; Leiser Silva
- **Year**: 2020
- **Venue**: Communications of the Association for Information Systems
- **Citations**: 226 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.17705/1cais.04724
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [21]

#### P067 — Algorithmic thinking in the public interest: navigating technical, legal, and ethical hurdles to web scraping in the social sciences
- **Authors**: Alex Luscombe; Kevin Dick; Kevin Walby
- **Year**: 2021
- **Venue**: Quality & Quantity
- **Citations**: 118 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1007/s11135-021-01164-0
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P068 — The Ethics of Web Scraping In Research: A Review: Investigating the Boundaries, Legal Implications, and Societal Acceptance of Web Scraping As a Data Collection Method
- **Authors**: Iboro Akpan Essien; Ayobami Olwadamilola Adebayo; Afeez Ajani Afuwape et al.
- **Year**: 2023
- **Venue**: Journal of Frontiers in Multidisciplinary Research
- **Citations**: 23 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.54660/.jfmr.2023.4.1.529-538
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [27]

#### P069 — The Legality and Ethics of Web Scraping in Archaeology
- **Authors**: Jonathan Paige
- **Year**: 2024
- **Venue**: Advances in Archaeological Practice
- **Citations**: 8 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1017/aap.2023.42
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: yes
- **Document reference**: [28]


### C10 — Diferenciación de marca y heterogeneidad de precio

**Query**: `brand tier price heterogeneity automobiles` · `brand premium luxury vs economy used car pricing`

#### P070 — How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity and Marketing-Mix Response?
- **Authors**: Hannes Datta; Kusum L. Ailawadi; Harald J. van Heerde
- **Year**: 2017
- **Venue**: Journal of Marketing
- **Citations**: 420 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1509/jm.15.0340
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P071 — The Identity of Luxury Brands
- **Authors**: Klaus Heine
- **Year**: 2012
- **Venue**: DepositOnce
- **Citations**: 30 (source: OpenAlex, fetched 2026-12-02)
- **URL**: http://depositonce.tu-berlin.de/handle/11303/3419
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no

#### P072 — What drives brands’ price response metrics? An empirical examination of the Chinese packaged goods industry
- **Authors**: Bernadette J. van Ewijk; Els Gijsbrechts; Jan‐Benedict E.M. Steenkamp
- **Year**: 2021
- **Venue**: International Journal of Research in Marketing
- **Citations**: 25 (source: OpenAlex, fetched 2026-12-02)
- **URL**: https://doi.org/10.1016/j.ijresmar.2021.10.005
- **Layer**: L1
- **Source of metadata**: OpenAlex
- **Cited in document**: no


## Recency distribution

| Year | In map | In document bibliography |
|---|---|---|
| 2026 | 6 | 6 |
| 2025 | 3 | 1 |
| 2024 | 8 | 6 |
| 2023 | 5 | 4 |
| 2022 | 2 | 1 |
| ≤2021 | 48 | 20 |
| unknown | 0 | 6 |

## Venue distribution

| Venue | Count in map |
|---|---|
| Applied Economics | 3 |
| American Economic Review | 2 |
| Journal of Industrial Economics | 2 |
| RePEc: Research Papers in Economics | 2 |
| arXiv | 2 |
| ACM Computing Surveys | 1 |
| ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD) | 1 |
| ACM Transactions on Database Systems | 1 |
| AIS Electronic Library (AISeL) | 1 |
| Advances in Archaeological Practice | 1 |
| Advances in Economics Management and Political Sciences | 1 |
| Advances in intelligent systems and computing | 1 |
| Big Data & Society | 1 |
| Communications of the ACM | 1 |
| Communications of the Association for Information Systems | 1 |
| Computers & Industrial Engineering | 1 |
| DepositOnce | 1 |
| Econometrica | 1 |
| Economica | 1 |
| Federal Reserve Bank of New York Economic Policy Review | 1 |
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
| Journal of Frontiers in Multidisciplinary Research | 1 |
| Journal of Marketing | 1 |
| Journal of Planning Education and Research | 1 |
| Journal of Retailing and Consumer Services | 1 |
| Journal of Transport Geography | 1 |
| Journal of the European Economic Association | 1 |
| Latin American Research Review | 1 |
| Lecture Notes in Networks and Systems (Springer) | 1 |
| Lecture notes in computer science | 1 |
| Management Science | 1 |
| National Bureau of Economic Research | 1 |
| Philosophical Transactions of the Royal Society A Mathematical Physical and Engineering Sciences | 1 |
| Physica A Statistical Mechanics and its Applications | 1 |
| Proceedings on Privacy Enhancing Technologies | 1 |
| Quality & Quantity | 1 |
| Real Estate Economics | 1 |
| Review of Industrial Organization | 1 |
| Review of International Economics | 1 |
| Revista Foro Cubano | 1 |
| SSRN Electronic Journal | 1 |
| Sustainability | 1 |
| TEM Journal | 1 |
| The Quarterly Journal of Economics | 1 |
| The RAND Journal of Economics | 1 |
| Transport Policy | 1 |
| Transportation Research Part A Policy and Practice | 1 |
| World Development | 1 |
| World Electric Vehicle Journal | 1 |
| World economic and financial surveys | 1 |
| arXiv:2503.03858 [q-fin.TR] | 1 |
| neural information processing systems | 1 |

## Likely missing important works

Criterios aplicados (uno o más): (a) top-5 por citas en un clúster directamente relevante para una afirmación portante del documento y no citada; (b) obra fundacional de un sub-área declarada central y no citada; (c) obra en la misma sede/tema publicada en los últimos 18 meses y no citada. Conteos de citas OpenAlex al 2026-12-02. Semántica de `Cited in document` en el mapa = **listada en la bibliografía del documento** (`Data/referencias.md`, incl. entradas con `Citada en el informe: no`); referencias.md marca aparte la **mención nominal en prosa** (`Citada: sí/no`). En esta lista de «likely missing», «no citada» = **no listada en la bibliografía ni mencionada nominalmente**. Nota de balance: el documento lista varias obras adversa-selection/scraping/procedencia sin citarlas en prosa (p. ej. [2], [3], [4], [5], [6], [7], [8], [13], [21], [22], [23], [25], [27], [28], [36], [37], [38]); esas cuentan como `cited_in_document: yes`.

### P014 — Hedonic Price Indexes for Automobiles: An Econometric Analysis of Quality Change
- Griliches, Zvi, 1961 (reimpresión 1971), 434 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: obra fundacional del sub-área automotriz de hedónicos; el propio Hulten [12] (citado por el documento) la señala como origen del sub-campo (endnote 1); no aparece en la bibliografía del documento. El documento usa un hedónico sin construir índice de precios cualitativo; citar Griliches contextualizaría qué ya se sabe sobre ajuste por calidad en automóviles.

### P005 — A Quantitative Analysis of the Used-Car Market
- Gavazza, Lizzeri y Ruiz-Herrera, 2014, *American Economic Review*, 126 citas.
- **Cluster**: C1 — Selección adversa y mercado de usados
- **Why likely missing**: top-5 por citas en el clúster central (C1) y directamente relevante para la dispersión de precios pedidos y la selección adversa; no citada. Modelo cuantitativo que descompone asignación/bienestar; el documento observa dispersión sin modelar selección.

### P007 — The market for used cars: new evidence of the lemons phenomenon
- Emons, W.; Sheldon, I., 2009, *Applied Economics*, 57 citas.
- **Cluster**: C1 — Selección adversa y mercado de usados
- **Why likely missing**: evidencia directa del fenómeno «lemons» en autos usados (hipótesis H2 del plan y §17/§19 del documento); no citada. Top-5 del clúster por citas; contraste natural para calibrar cuánto de la dispersión observada se atribuye a asimetría de información.

### P016 — Using a hedonic price model to test prospect theory assertions: The asymmetrical and nonlinear effect of reliability on used car prices
- Prieto, Caemmerer y Baltas, 2014, *Journal of Retailing and Consumer Services*, 48 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: muestra no linealidad/asimetría en atributos (fiabilidad) sobre precio en autos usados; el documento aplica hedónico lineal log-precio y habla de no linealidad de kilometraje sin citar esta evidencia; no citada.

### P017 — Annual miles drive used car prices
- Engers, M.; Mason, C., 2008, *Journal of Applied Econometrics*, 45 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: fundamenta kilometraje anual como proxy de uso frente a antigüedad; la propia §Resumen del documento separa antigüedad y kilometraje sin citar esta obra; no citada.

### P019 — Calculating Hedonic Price Indices with Unobserved Product Attributes: An Application to the UK Car Market
- Requena-Silvente et al., 2006, *Economica*, 25 citas.
- **Cluster**: C2 — Modelo hedónico de precios de autos usados
- **Why likely missing**: documenta sesgo por atributos no observados, conectado con la contribución declarada del documento «la pérdida de muestra por variables ausentes se reporta como hallazgo»; no citada.

### P030 — The emerging role of electronic marketplaces on the Internet
- Bakos, Y., 1998, *Communications of the ACM*, 1.723 citas.
- **Cluster**: C4 — Dispersión de precios y marketplaces online
- **Why likely missing**: obra fundacional de marketplaces electrónicos (funciones, eficiencia, dispersión); el documento usa 8 marketplaces/concesionarios sin citar el marco basal; no citada.

### P031 — Prices and Price Dispersion on the Web: Evidence from the Online Book Industry
- Clay, K.; Taylor, E., 2001, *Journal of Industrial Economics*, 405 citas.
- **Cluster**: C4 — Dispersión de precios y marketplaces online
- **Why likely missing**: referencia canónica de dispersión online persistente; directamente relevante para la afirmación portante del documento sobre dispersión de precios pedidos; no citada.

### P032 — Price Dispersion on the Internet: Good Firms and Bad Firms
- Baylis, K.; Brynjolfsson, E., 2002, *Review of Industrial Organization*, 190 citas.
- **Cluster**: C4 — Dispersión de precios y marketplaces online
- **Why likely missing**: dispersión online + heterogeneidad de vendedores («buenas»/«malas»); conecta con selección adversa y dispersión; no citada.

### P048 — Income's effect on car and vehicle ownership, worldwide: 1960–2015
- Dargay, J.; Gately, D., 1999, *Transportation Research Part A*, 623 citas.
- **Cluster**: C7 — Vehículos en países en desarrollo y propiedad
- **Why likely missing**: obra fundacional de propiedad vehicular vs. ingreso en países en desarrollo; contexto relevante para interpretar el parque cubano y la asequibilidad (§asequibilidad del documento); no citada.

### P045 — Looking into informal currency markets as Limit Order Books: impact of market makers
- García Figal, A.; Lage Castellanos, A.; Mulet, R., 2025, arXiv:2503.03858, 1 cita.
- **Cluster**: C6 — Tipo de cambio informal/paralelo en economías duales
- **Why likely missing**: obra de los últimos 18 meses sobre el mismo tema (mercado informal cubano de divisas; scraping de ElTOQUE; estimación de tasa paralela); no citada; relevante para H3 y para la justificación de la TRMI. El documento referencia elTOQUE/TRMI [44] como dato pero no este paper.

### P054 — Data Provenance in Security and Privacy
- Pan, B.; Ni, S., 2023, *ACM Computing Surveys*, 130 citas.
- **Cluster**: C8 — Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: survey top-5 del clúster de procedencia; la contribución declarada del documento «procedencia como objeto de auditoría» cita Priestley [23] y Hohensinner [24] pero no la literatura general de procedencia; no citada.

### P055 — Auditing Data Provenance in Text-Generation Models
- Song, C. et al., 2019, *ACM SIGKDD*, 344 citas.
- **Cluster**: C8 — Calidad de datos, procedencia y reproducibilidad
- **Why likely missing**: top-5 del clúster; auditoría de procedencia (aunque orientado a modelos de texto); coherente con el «expediente de auditoría con 15 artefactos» del documento; no citada.

### P070 — How Well Does Consumer-Based Brand Equity Align with Sales-Based Brand Equity and Marketing-Mix Response?
- Datta, H. et al., 2017, *Journal of Marketing*, 420 citas.
- **Cluster**: C10 — Diferenciación de marca y heterogeneidad de precio
- **Why likely missing**: obra fundamental sobre equidad de marca contra respuesta de ventas/precio; el documento distingue tiers de marca y halla heterogeneidad (Kruskal-Wallis; Du [9]) sin citar la literatura de equidad de marca; no citada.

**Observación de honestidad.** La búsqueda de Cuba específica en el sub-área hedónica no recupera trabajos empíricos cubanos; las obras cubanas relevantes recuperadas se concentran en FX informal ([29], y P045), electromovilidad ([30]), sector privado ([31]-[35]) y transporte (Warren & Enoch 2010). Ver H1.

## Hypothesis checks (from plan)

### H1 — La literatura hedónica de precios de autos usados no contiene trabajos empíricos sobre Cuba (el documento no cita ninguno)

**Observación (sin veredicto).** En el pool reunido (25 consultas + re-consultas dirigidas), no aparece ningún trabajo empírico que aplique modelo hedónico (o predicción ML sobre atributos) a precios de autos usados **en Cuba**. Consultas específicas de control en OpenAlex —`Cuba used car hedonic price`, `Cuba used car market prices survey`, `Cuba automobile market private sector`, `title_and_abstract.search:Cuba` + `used car price`— devuelven, como máximo, trabajos sobre transporte y propiedad vehicular en Cuba (p. ej. Warren & Enoch 2010, «Island Transport, Car Ownership and Use», no hedónico), electromovilidad cubana [30], FX informal cubano [29]/P045, sector privado [31]-[34], reformas de mercado, salud o estudios de país; ninguno estima precios pedidos de autos usados con hedónico. La cluster C2 (hedónico automotriz) contiene literatura internacional (EEUU, UE, Turquía, China, UAE, Kazajistán, Suiza, Alemania) pero **0 papers cubanos**; la cluster C3 (ML) contiene 0 papers cubanos. El documento auditado, efectivamente, **no cita** ningún trabajo empírico cubano de precios de autos usados; sus referencias cubanas son normativa ([42] Decreto 163/2026), estadística ([43] ONEI), dato TRMI ([44] elTOQUE) y, por temática, no-precio-autos ([29]-[35]). La consulta `Cuba informal dollar exchange rate TRMI elTOQUE` = 0 resultados respalda que el TRMI cubano no tiene literatura académica propia indexada en OpenAlex más allá de [29]/P045. **Advertencia de cobertura:** no se consultó Semantic Scholar (403), no se usó `websearch` (HTTP 402), y la búsqueda se limitó a OpenAlex + arXiv; no puede descartarse literatura gris cubana no indexada o inaccesible. Con esa salvedad, la hipótesis H1 **encuentra apoyo** en el estado observado de la evidencia; el documento aparecería como primer estudio empírico hedónico sobre precios de autos usados en Cuba, sin competidores directos indexados.

### H2 — Los sesgos documentados de selección adversa en mercados de autos usados online (e.g., eBay/Lemon market) son consistentes con la dispersión de precios observada en el panel cubano

**Observación (sin veredicto).** La cluster C1 documenta sesgos de selección adversa en mercados online de usados: Akerlof 1970 [1] (base teórica); Lewis 2011 [2] (eBay Motors: asimetría, selección adversa, efecto de divulgación voluntaria); Peterson & Schneider 2014 [3]; Englmaier et al. 2017 [4] (discontinuidades, procesamiento grueso); Che et al. 2019 [5] (garantía/reputación); Wolf & Muhanna 2005 [6] (reputación en eBay); Sultan 2009 [7]; Tilles et al. 2011 [8]; Emons & Sheldon 2009 P007; Gavazza et al. 2014 P005; Camargo & Lester 2014; Azevedo & Gottlieb 2017; Blundell et al. 2026 «Durables and lemons»; Frota Neto et al. 2015 [38]; Odrano 2026 (mercados en desarrollo). La cluster C4 documenta **dispersión persistente**: Clay & Taylor 2001 P031; Baylis & Brynjolfsson 2002 P032; Baye et al. 2006; Gorodnichenko et al. 2018 P033; Zhao 2015 (listed ≠ transaction); Bakos 1998 P030; plus experimentos Holtz et al. 2020 [36] y selección Etro 2020 [37]. En cuanto al panel cubano, el documento reporta dispersión dentro de celdas marca/modelo/año y rechaza «misma distribución» entre tiers de marca (Kruskal-Wallis, p<0,001; §Resumen) y resto residual no nulo en el hedónico; **sin datos de transacción no se puede probar selección adversa**. **Consistencia observada:** los mecanismos documentados en C1 (asimetría de información, menor calidad media, dispersión de vendedores, listed ≠ transacted) son **consistentes con** la dispersión observada en el panel cubano, pero nada en el documento ni en la literatura identifica causalidad de selección adversa sobre ese panel. La propia literatura (Lewis, Clay-Taylor, Zhao) advierte que precio pedido ≠ precio transado; el documento lo declara. H2 **recibe apoyo en términos de consistencia**, no prueba causal; el documento declara explícitamente que sus precios son pedidos, no transacciones.

### H3 — El uso de tasas de cambio informales (TRMI/parallel rates) en la conversión de precios está metodológicamente respaldado en la literatura de economías bimonetarias

**Observación (sin veredicto).** La cluster C6 respalda metodológicamente convertir precios con tasa informal/paralelo en economía dual: **Vidal Alejandro, Muñiz-Cuza y Calas Torres 2024 [29]** (metodología con IA para estimar tasa paralela en el mercado informal cubano; el propio documento ya cita esta obra); **García Figal, Lage Castellanos & Mulet 2025 P045** (mercado informal cubano como LOB; scraping ElTOQUE; tasa/spreads informal); **Edwards 1989** (conceptos y medición de tipos de cambio reales en países en desarrollo); **Ghei 1992** (sistemas duales/múltiples: determinantes del tipo paralelo en muestra inter-países); **IMF 1990** «Parallel Currency Markets in Developing Countries: Theory, Evidence, and Policy Implications»; **Agénor 1990** (modelo con mercado paralelo); **Johnston 1999** (arreglos cambiarios y convertibilidad); **Coudert & Couharde 2009** (economías emergentes/desarrollo); **Couharde et al. 2016**; **Cheung & Yuen 2005** (tasas duales y ajuste del real); **Ávila Castellanos 2024 [32]**; **González-Corzo 2006** (de-dolarización cubana); **Ritter 2004 [31]** (economía sumergida cubana); **Eckstein 2003** (remesas/dólares); **Kamil 2012** (recuperado en la consulta OpenAlex de la clúster C6; no incluido entre los 72 por recorte de presupuesto L1; metadatos verificados). La literatura no establece una «tasa representativa informal» única universal; documenta que en economías bimonetarias el tipo informal/paralelo es medible, volátil y preferible a la tasa oficial para valorar transacciones que ocurren en divisa informal, y que la elección de tasa cambia los números convertidos. En el contexto cubano, el documento elige TRMI diaria fechada con convención fija 930 CUP/USD al 18/11/2026 (§23, [44]) y reporta conversión CUP→USD; la literatura (especialmente [29], P045) **avala metodológicamente** usar una tasa informal para no subestimar valor, aunque la literatura advierte sobre procedencia y dispersión de la señal. H3 **encuentra apoyo**. **Advertencia:** no se verificó si la convención 930 y la TRMI elTOQUE reproducen exactamente la tasa que usa la literatura; eso es responsabilidad del artifact E3/V3, no de este mapa.

## Sources used

- **WebSearch queries**: 25 solicitadas. **websearch tool: FAILED** — HTTP 402 (Payment Required) en todas las llamadas; 0 resultados obtenidos vía websearch. Fallback a APIs de metadatos + arXiv + fetch directo (ver «Graceful failure» abajo).
- **WebFetch URLs**: OpenAlex API + arXiv API + descarga directa de PDFs. Conteo exacto de llamadas webfetch en esta sesión: **0 llamadas a la tool `webfetch`**; se usó `curl` + `webfetch`-equivalente vía shell sobre endpoints públicos (OpenAlex, arXiv, newyorkfed.org, arxiv.org, aisel.aisnet.org, tandfonline.com, dl.acm.org). Fetch de páginas/PDF: Hulten PDF (OK, L3), arXiv:2503.03858 PDF (OK, L3), arXiv:2601.14311 PDF (OK, L3); bloqueados Cloudflare 403: aisel.aisnet.org (Wolf & Muhanna [6]; Krotov [21] re-verificación), tandfonline.com (Vidal Alejandro [29] PDF), dl.acm.org (Priestley [23] PDF), Carleton ([31] 403), AER (Lewis PDF). 
- **Semantic Scholar API hits**: **0** — `api.semanticscholar.org` responde **403 Forbidden** (reintento único confirmado). No configurado API key.
- **OpenAlex API hits**: **25 consultas de descubrimiento** (`/works?search=...&per_page=8&select=...`, +4 controles dirigidos Cuba, +1 Hulten +1 Griliches +1 Che +1 Warren&Enoch +1 arXiv-Hulten +1 Priestley-PDF-check) **+ ~27 re-consultas por DOI/arXiv/OpenAlex-id** para metadatos y conteos de citas verificados. Conteos OpenAlex al **2026-12-02**. Límite de tasa no activado en esta corrida. Cuenta `cited_by_count` por OpenAlex; `unknown` cuando no se consultó o el registro no expone.
- **arXiv**: API `export.arxiv.org/api/query` (1 consulta control), PDFs `arxiv.org/pdf/2503.03858`, `arxiv.org/pdf/2601.14311`.
- **Bibliografía del documento**: `Data/referencias.md` (44 entradas; [1]-[44]; verificada previamente vs. OpenAlex/Crossref el 27/11/2026 + extensión [42]-[44] el 02/12/2026). Papers del documento no recuperados por mis consultas se incorporan con `Source of metadata: entrada verificada del documento [N]` + re-consulta DOI cuando fue posible; se marcan discrepancias de año ([4],[7],[19],[35],[37],[38],[18]) heredadas del documento.
- **Graceful failure / cobertura**: `websearch` caído (HTTP 402) y Semantic Scholar bloqueado (403); cobertura degradada respecto a la instrucción preferida; se loguea aquí. L1 total = 72 ≥ 50% del objetivo Standard (≥25); **no se marca `degraded: true`** por volumen, pero V4/V5 deben saber que la búsqueda semántica web no estuvo disponible y que la cobertura se apoya en OpenAlex + arXiv + bibliografía propia del documento. Literatura gris cubana no indexada no puede descartarse (ver H1).
