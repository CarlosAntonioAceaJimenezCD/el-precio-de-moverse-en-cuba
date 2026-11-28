---
type: audit-artifact
phase: v8-bibliography
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T12:35:48-04:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
bibliography_entries_total: 41
verified: 41
unverified: 0
---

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
