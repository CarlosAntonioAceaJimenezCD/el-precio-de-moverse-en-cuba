---
type: audit-artifact
phase: v8-bibliography
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T15:35:00-05:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
bibliography_entries_total: 41
verified: 41
unverified: 0
---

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
