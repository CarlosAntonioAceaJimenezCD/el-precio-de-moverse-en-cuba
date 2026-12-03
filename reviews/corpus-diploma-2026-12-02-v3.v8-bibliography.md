---
type: audit-artifact
phase: v8-bibliography
slug: corpus-diploma-2026-12-02-v3
generated_at: 2026-12-03T00:00:00Z
audited_document: corpus total (10 archivos)
language: es
bibliography_entries_total: 44
verified: 43
unverified: 1
---

# V8 — Verificación bibliográfica (evaluador V8)

Bibliografía auditada: `Data/referencias.md`, 44 entradas numeradas [1]–[44] (bloque `# ARCHIVO: Data/referencias.md` del corpus). Verificación contra OpenAlex (`https://api.openalex.org/works/https://doi.org/<doi>`, `https://api.openalex.org/works?search=<title>`), Crossref (`https://api.crossref.org/works/<doi>`), arXiv (`https://arxiv.org/abs/<id>`), resolvedores DOI (`https://doi.org/<doi>`), páginas de editoriales, GOV.UK, ANFAC, ONEI, Gaceta Oficial y artefactos locales del repo. `websearch` respondió HTTP 402 en todas las consultas (caveat del entorno); Semantic Scholar no se usó (403 documentado); se aplicó el orden arXiv → DOI → OpenAlex → Crossref → página del venido/editorial. Cada DOI de entradas [1]–[38] (salvo [6],[12],[20],[24],[31] sin DOI propio; [18],[19] con arXiv+DOI; ver notas) resolvió en OpenAlex con título/autoría/año coincidentes. Ninguna entrada retirada (`is_retracted=false`).

Sobre formato, el documento aplica la convención `[N] Autores.. *Título*. Venue (año). URL. Citada en el informe: sí/no.` con flags `**(metadata incomplete: ...)**` en [1],[4],[6],[7],[10],[12],[31],[35],[37],[39] (conteo de 10 en §70/`referencias.md`); la copia embebida en `§Documentación` (`- [N] ...`) y el bloque `# ARCHIVO: Data/referencias.md` del corpus son idénticas a `Data/referencias.md`.

## Hallazgos

### F-V8-001 — [41] AEADE: URL apunta a AEADE Ecuador, no soporta «estadísticas de matriculaciones»

Entrada verbatim: «[41] AEADE. Estadísticas de matriculaciones. https://www.aeade.net/. Citada en el informe: sí (§70).» Intentos de verificación: `GET https://www.aeade.net/` → HTTP 200; `<title>AEADE - Asociación de Empresas Automotrices del Ecuador`; menú Estadísticas → `https://www.aeade.net/anuario/` → HTTP 200 `<title>Anuarios | AEADE - Asociación de Empresas Automotrices del Ecuador`; `GET https://www.aeade.net/matriculaciones/` → HTTP 404; sin mención de «matriculaciones» en las páginas obtenidas. No hay registro en OpenAlex de un AEADE con estadísticas de matriculaciones bajo este dominio. El propio corpus se contradice: en `INFORME_TECNICO.md` (§9/§Fase 2, tabla de fuentes) consta «AEADE (Ecuador) | Gremial | Verificado en vivo: aeade.net, anuarios y boletines de ventas | Fuente declarada por el estudio PUCE de vehículos usados», mientras §70 afirma «AEADE [41], estadísticas de matriculaciones (sitio oficial)» y §71.7 la clasifica bajo «Cuba: divisas informales», y la entrada no lleva flag `metadata incomplete`. Contexto de citación: §70 cita [41] como «AEADE [41], estadísticas de matriculaciones (sitio oficial)» junto a [39] UK Department for Transport/DVLA y [40] ANFAC español; no hay otra mención de [41] en el cuerpo. El sitio verificado es la asociación ecuatoriana, cuyos datos verificados son «anuarios y boletines de ventas», no matriculaciones. Marca `verified: no` para la entrada.

— polarity: negative · confidence: high

### F-V8-002 — [19] Orden de autoría inconsistente entre arXiv y versión publicada

Entrada verbatim: «[19] Pal, N.; Arora, P.; Sundararaman, D.; Kohli, P.; Palakurthy, S. S.. *How much is my car worth? A methodology for predicting used cars prices using Random Forest*. arXiv:1711.06970 (FICC, Camera Ready) (2017). https://arxiv.org/abs/1711.06970 · https://doi.org/10.1007/978-3-030-03402-3_28...». Verificación: arXiv:1711.06970 (`citation_author`) orden = Pal, Nabarun; Arora, Priya; **Sundararaman, Dhanasekar; Kohli, Puneet**; Palakurthy, Sai Sumanth (2017-11-19) — coincide con la entrada. La versión publicada citada por DOI 10.1007/978-3-030-03402-3_28 (`https://link.springer.com/chapter/10.1007/978-3-030-03402-3_28`, HTTP 200; OpenAlex; Crossref) tiene orden **Pal; Arora; Kohli, Puneet; Sundararaman, Dhanasekar**; Palakurthy (2018-12-06, FICC 2018). El orden reclamado en la entrada corresponde al preprint arXiv, no a la versión publicada que la misma entrada cita. Ninguna autoría está incompleta; el desajuste es de orden. El título verificado en la versión publicada es «How Much Is My Car Worth?...» (mayúsculas); venue verificado «Advances in Intelligent Systems and Computing». La entrada no señala el desajuste de orden; sí documenta la discrepancia de año (preprint 2017 / publicación 2018).

— polarity: negative · confidence: high

### F-V8-003 — [19] Recuento de citas verificado desactualizado («96 citas verificadas en OpenAlex»)

Entrada verbatim: «...96 citas verificadas en OpenAlex; discrepancia de año documentada: preprint 2017, publicación 2018.» Verificación en vivo hoy: OpenAlex `cited_by_count=97` para 10.1007/978-3-030-03402-3_28; Crossref `is-referenced-by-count` no es la métrica citada. El recuento varía con el tiempo; la cifra 96 no coincide con el valor actual. La entrada no lleva flag `metadata incomplete` sobre este campo (no está en la lista de 10 de §70). Relacionado: [[#F-V8-002]].

— polarity: negative · confidence: medium

### F-V8-004 — Discrepancias de año verificadas; varias ya con flag, una sin flag ([4],[7],[34],[35],[37],[38])

- [4] Englmaier et al. reclamado **2017**; OpenAlex `publication_year=2017`, Crossref `published-print=2018-06`, `created=2016` (DOI 10.1287/mnsc.2016.2714, Management Science vol. 63 n.º 6). Flag `metadata incomplete: discrepancia de año entre fuentes` presente. Discrepancia confirmada; fuentes precisas: online 2017 / print 2018-06.
- [7] Sultan reclamado **2009**; OpenAlex `2009-07-02`, Crossref `created=2009-07-02` pero `published-print=2010-11` (Applied Economics vol. 42 n.º 28, 10.1080/00036840802314556). Flag presente. Discrepancia confirmada.
- [34] Klein, Basu & Smart reclamado **2023**; OpenAlex `publication_date=2023-05-03`, `publication_year=2023`, Crossref `published-print=2024-12` (10.1177/0739456x231163755). **Sin flag `metadata incomplete`.** Discrepancia no registrada en la entrada. Autoría verificada en Crossref incluye «Michael **J.** Smart» (la entrada «Smart, M. J.» es correcta; OpenAlex simplifica a «Michael Smart»); «Basu, R.» = Rounaq Basu.
- [35] Srisan, Ong & Bills reclamado **2026**; OpenAlex `2026-10-17`, `publication_year=2026`, Crossref `published-print=2027-01`, `created=2026-10-17`, `publication_year` OpenAlex 2026 (10.1016/j.tranpol.2026.104491, Transport Policy). Flag presente. Discrepancia confirmada: online 2026 / print 2027-01 vs reclamado 2026.
- [37] Etro reclamado **2020**; OpenAlex `2021-05-14`, `publication_year=2021`, Crossref `published-print=2021-08`, `created=2021-05-14` (10.1111/jems.12428, J. Econ. Manag. Strategy vol. 30 n.º 3). Flag presente. Discrepancia confirmada.
- [38] Quariguasi Frota Neto et al. reclamado **2015**; OpenAlex `2015-02-17`, Crossref `published-print=2016-01` (10.1016/j.ijpe.2015.02.006, IJPE vol. 171). Nota inline presente («2015 en OpenAlex, 2016 en Crossref (published-print)») pero sin flag formal `metadata incomplete`. Nota confirmada en vivo. No hay flag `metadata incomplete`; §70 no incluye [38] entre los 10. La nota verbatim en [38] ya documenta la discrepancia. Nota adicional: «Resumen no indexado en OpenAlex» confirmado (sin abstract).

Caso relacionado sin discrepancia nueva: [19] documenta preprint 2017/publicación 2018 (confirmado; ver [[#F-V8-002]]); [2] documenta SSRN 2010/AER 2011 inline en el campo de año (confirmado: OpenAlex `2011-06-01` AER + DOI SSRN de la versión 2010); [18] documenta arXiv 2024 + IEEE BigData 2024 (confirmado).

— polarity: negative · confidence: high

### F-V8-005 — [31] Flag de URL desactualizado; estado real cambió (403 → 200 redirigido; PDF muerto); identidad sigue verificada

Entrada verbatim: «[31] Ritter, A. R. M.. *Cuba's Underground Economy*. RePEc (Carleton Economic Papers) (2004). https://ir.library.carleton.ca/pub/15983. Citada en el informe: no. **(metadata incomplete: URL devuelve 403; identidad confirmada en OpenAlex)**». Intentos: `GET https://ir.library.carleton.ca/pub/15983` → **HTTP 200** redirigido a `https://carleton.scholaris.ca/home` (página genérica; el paper no aparece en la página obtenida); PDF `https://www.carleton.ca/economics/wp-content/uploads/cep04-12.pdf` (URL que reporta OpenAlex) → **HTTP 404** tanto http como https; `GET https://carleton.scholaris.ca/search/simple?q=ritter+underground+economy` → sin hits en el HTML obtenido. No es 403 hoy. Identidad verificada vía OpenAlex (sin DOI): título «Cuba's Underground Economy», autor «Archibald R. M. Ritter» (claim «Ritter, A. R. M.»), 2004, RePEc Carleton Economic Papers (CEP04-12), abstract presente en OpenAlex; `open_access` URL listada muerto. No es ghost paper; el flag «URL devuelve 403» no coincide con el estado actual. La claim «identidad confirmada en OpenAlex» se sostiene.

— polarity: negative · confidence: medium

### F-V8-006 — [12] Flag «PDF no extraido» no se sostiene en verificación en vivo

Entrada verbatim: «[12] Hulten, C. R.. *Price Hedonics: A Critical Review*. Federal Reserve Bank of New York Economic Policy Review (2003). https://newyorkfed.org/research/epr/03v09n3/0309hult.pdf. **(metadata incomplete: PDF no extraido)**. Citada en el informe: sí (Resumen, §70, §71.6 y §71.7).» Intentos: `GET https://newyorkfed.org/research/epr/03v09n3/0309hult.pdf` → **HTTP 200** redirigido a `https://www.newyorkfed.org/medialibrary/media/research/epr/03v09n3/0309hult.pdf`; `pdftotext` extrae texto: «Charles R. Hulten / Price Hedonics: A Critical Review» + §1 Introduction + cuerpo. La URL sin `www` funciona. URL con `www` también HTTP 200. Identidad: Charles R. Hulten, FRBNY Economic Policy Review, vol. 9 n.º 3 (marzo 2003). Contenido: revisión crítica de la técnica de hedónicos de precios, relevante para la cita H1/§Resumen «revisión hedónica de Hulten [12]». No hay DOI en la entrada; no es ghost. El flag refleja el estado del pipeline interno, no una metadata no confirmable externamente; en verificación en vivo el PDF sí se obtiene y extrae. Nota de formato relacionada: [[#F-V8-011]].

— polarity: neutral · confidence: high

### F-V8-007 — [6] Flag 403 confirmado; errata en título de la fuente; identidad verificada

Entrada verbatim: «[6] Wolf, J. R.; Muhanna, W. A.. *Adverse Selection and Reputation Systems in Online Auctions: Evidence from eBay Motors*. ICIS 2005 Proceedings (AIS Electronic Library) (2005). http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005. Citada en el informe: no. **(metadata incomplete: URL devuelve 403; identidad confirmada en OpenAlex)**». Intentos: `GET http://aisel.aisnet.org/cgi/viewcontent.cgi?article=1273&context=icis2005` → HTTP 403 (redirigido a https, aún 403). OpenAlex (sin DOI): título «Adverse Selection and Reputation Systems in Online Auctions: Evidence **fom** eBay Motors» — errata «fom» en la fuente; la entrada escribe «from». Autoría «James R. Wolf; Waleed A. Muhanna» (claim «Wolf, J. R.; Muhanna, W. A.»); 2005; AIS Electronic Library; `landing_page_url` idéntica; `open_access_url` idéntica. Contenido abstract en OpenAlex verifica la tesis (asimetría de información + sistemas de reputación en eBay Motors; reputación reduce pero no elimina la selección adversa). La entrada reproduce «from» (correcto pese a la errata de la fuente). Flag 403 confirmado.

— polarity: neutral · confidence: high

### F-V8-008 — [43] URL ONEI: funciona solo en http; https falla por certificado expirado; capítulo 13 verificado externamente

Entrada verbatim: «[43] Oficina Nacional de Estadísticas e Informática (ONEI). *Anuario Estadístico de Cuba 2025, capítulo 13*. http://www.onei.gob.cu/cuba. Citada en el informe: sí (§52).» Intentos: `GET http://www.onei.gob.cu/cuba` → **HTTP 200** (canónico `http://www.onei.gob.cu/cuba`; página Drupal con enlaces `/anuario-estadistico-de-cuba-2025`); `GET https://www.onei.gob.cu/...` → fallo TLS (certificado expirado); `GET http://www.onei.gob.cu/anuario-estadistico-de-cuba-2025` → HTTP 200; capítulo 13 `/sites/default/files/publicaciones/2026-10/13-transporte-y-seguridad-vial_aec2025.pdf` → HTTP 200, PDF 816.168 bytes, `pdftotext` verifica «Transporte y Seguridad Vial / Edición 2026 / ANUARIO ESTADÍSTICO DE CUBA 2025 / CAPÍTULO 13 TRANSPORTE Y SEGURIDAD VIAL» + cuadros; término «automotor» presente. Nombre verificado ONEI = «Oficina Nacional de Estadística e Información» (claim dice «Oficina Nacional de Estadísticas e Informática (ONEI)»; el sitio verificado usa «Oficina Nacional de Estadística e Información»). No es ghost paper. La URL reclamada usa `http` (no `https`); con `http` funciona. Contexto §52: «ONEI [43], Anuario Estadístico 2025, capítulo 13...» verificado. Nota: la ficha no lleva flag `metadata incomplete`; §70 no incluye [43]; la afirmación §52 «serie oficial más reciente de transporte y parque automotor» es coincidente con el contenido del capítulo verificado (no reproducible palabra por palabra «parque automotor»; «automotor» sí). La copia embebida en §Documentación y el bloque ARCHIVO son idénticas.

— polarity: neutral · confidence: high

### F-V8-009 — [42] Decreto 163/2026: no verificable externamente (Gaceta 403); verificado contra edición oficial descargada local; no es ghost paper

Entrada verbatim: «[42] República de Cuba. *Decreto 163/2026*. Gaceta Oficial No. 65 Ordinaria (04/08/2026), vigente desde el 11/08/2026; regula la importación y comercialización de vehículos y deroga el Decreto 119/2024. Sin URL: la Gaceta se consultó en edición oficial descargada en `Data/investigacion-mercado-automotor-cuba.md`. Citada en el informe: sí (§4).» Intentos externos: `GET https://www.gacetaoficial.gob.cu` → **HTTP 403**; sin acceso público a la gaceta en línea. Evidencia local verificada: `Data/investigacion-mercado-automotor-cuba.md` contiene «Publicación: Gaceta Oficial No. 65 Ordinaria de 2026 (4 de agosto de 2026); vigente a partir del 11 de agosto de 2026. Deroga el Decreto 119 de 2024.» + §3 «Régimen normativo y arancelario (Decreto 163/2026...)» + «17 empresas autorizadas...» + fuentes declarando «Gaceta Oficial / Decreto 163/2026». Coincidencia exacta con la entrada (número, fecha, vigencia, derogación, materia). En §4 el corpus añade resoluciones 104/2026 (MINCEX), 17/2026 (MINCIN), 52/2026 (MITRANS), 171–175/2026 (MFP), 312/2026 derogada por 340/2026 (Aduana), 102/2026 (BCC); §52 menciona «Gaceta Oficial No. 65/2026 (paquete Decreto 163 y Resoluciones 171–175)». Contexto §4: «Decreto 163/2026 [42] (Gaceta Oficial No. 65 Ordinaria, 04/08/2026, vigente desde el 11/08/2026), que deroga el Decreto 119/2024.» match. **No es ghost paper**; `Sin URL` honesto; verificación externa no completable por 403; verificado contra fuente oficial local. `verified: yes` con reserva documentada. (Fase D añadió [42] sin inventar URL.)

— polarity: neutral · confidence: medium

### F-V8-010 — [44] elTOQUE TRMI: sin URL; artefactos locales verificados; no es ghost paper

Entrada verbatim: «[44] elTOQUE. *Tasa Representativa del Mercado Informal (TRMI)*. Sin URL: la serie diaria se conserva en `Anexos/Investigacion Cambios/trmi_USD.csv` y la convención fija de 930 CUP/USD del 18/11/2026 vive en `Data/analisis_rentabilidad/config.py`. Citada en el informe: sí (§23).» Verificación local: `Anexos/Investigacion Cambios/trmi_USD.csv` existe (2.145 líneas; serie USD 2021-01-01→2026-11-17; última observación 2026-11-17 con `Mediana=920, Mediana-Compra=915, Mediana-Venta=930`); `Data/analisis_rentabilidad/config.py` línea 22-26: comentario «Tipo de cambio INFORMAL (TRMI elTOQUE), 18/11/2026 00:52. Fuente: https://www.dolar-app.com/cu (atribuye a API Tasas de elTOQUE).»; `FX = {"USD": 1.0, "CUP": 1 / 930.0, ...}` + `FX_NOTE = "TRMI elTOQUE 18/11/2026: USD 930 CUP | EUR 1000 CUP | MLC 845.35 CUP"`; `Anexos/Investigacion Cambios/README.md`: «Histórico de tasas de cambio informales (elTOQUE / Cubanomic)». Contexto §23 match: TRMI elTOQUE diaria histórica + convención fija 930 del 18/11/2026 en `config.py`. El «18/11/2026» del comentario interno no contradice la metadata de la entrada. **No es ghost paper**; `Sin URL` honesto; serie diaria atribuida a elTOQUE (vía API Tasas de elTOQUE por `dolar-app.com`); no se verificó externamente la página de elTOQUE por falta de URL. (Fase D añadió [44] sin inventar URL.)

— polarity: neutral · confidence: high

### F-V8-011 — Inconsistencias de formato en `Data/referencias.md`

Convención aparente `[N] Autores.. *Título*. Venue (año). URL. Citada en el informe: sí/no.` + flags; desviaciones observadas:

1. **Punto doble `..` tras la lista de autores**: 38 ocurrencias `..`. Aparece sistemáticamente en [1]–[38] (p. ej. «Akerlof, G. A.. *The Market...», «Hulten, C. R..», «Etro, F..», «Guerra, E..», «Pereira, C. de B.; Sarti, F. M..»); las entradas institucionales [39]–[44] usan punto simple. No es error de metadata sino inconsistencia tipográfica vs convención.
2. **[38] sin línea en blanco antes de [39]**: `[38] ...2015-02-006...` seguido inmediatamente de `[39]` en la misma separación que el resto usa; todas las demás entradas están separadas por línea vacía. Confirmado en `Data/referencias.md` líneas 86–87.
3. **Orden del flag `metadata incomplete`**: en [12] el flag va **antes** de `Citada en el informe` (`**(metadata incomplete: PDF no extraido)**. Citada en el informe: sí...`); en [1],[4],[6],[7],[10],[31],[35],[37],[39] va **después**. 
4. **[38] información fuera de convención**: tras `Citada en el informe: no.` se añade «Resumen no indexado en OpenAlex; discrepancia de año documentada...» sin envolverla en `**(metadata incomplete...)**`; no se incluye en el conteo de 10 de §70. Ver [[#F-V8-004]].
5. **[18],[19],[20] recuentos de citas tras `Citada`**: «13 citas verificadas en OpenAlex el 27/11/2026», «96 citas verificadas en OpenAlex; discrepancia...», «9 citas verificadas en OpenAlex el 27/11/2026.»; no forman parte de los flags `metadata incomplete`. [19] desactualizado (ver [[#F-V8-003]]).
6. **[2] paréntesis dentro del campo de año**: «American Economic Review (2011 (el registro OpenAlex indexa la versión SSRN de 2010; la publicación AER es de 2011)).»; la nota de dos versiones va dentro del paréntesis de venue/año; discrepancia confirmada (ver [[#F-V8-004]]). 
7. **Cabecera vs campo**: `referencias.md` cabecera dice «`Citada: sí/no` indica mención nominal en el informe» pero el campo real es `Citada en el informe: sí/no`.
8. **Copia embebida truncada (in-documento, no en `referencias.md`)**: `§71.7` mapa literario trunca títulos a ~50 caracteres sin `...`, corta palabras («Asimetría de informaci», «Modelos de precio, reg», «Ética, legalidad, proc», «Cuba: divisas informal»); y mal-clasifica categorías. Categoría de [33] Guerra (Ciudad de México), [34] Klein (EE. UU.), [35] Srisan (EE. UU.), [36]/[37]/[38] marketplace, [39] UK Department for Transport/DVLA, [40] ANFAC (España), [41] AEADE bajo «Cuba: divisas informales»; [30]–[32] Cuba bajo «Cuba: divisas informal»; [42]–[44] Cuba institucional bajo «Cuba: divisas informales». Relacionado [[#F-V8-001]].
9. **[12] orden interno**: `**(metadata incomplete...)**. Citada...` ya listado en (3). 

Formato verificado consistente: DOIs `10.\d{4,9}/...`; arXiv `YYMM.NNNNN`; URLs http/https; entradas sin autoría individual son institucionales [39]–[44] (no «missing author»); sin entrada sin autor ni título.

— polarity: negative · confidence: high

### F-V8-012 — [24] Variantes de apellido/given; «manuscrito enviado» no verificable

Entrada verbatim: «[24] Hohensinner, R.; Mutlu, B.; Mendoza Estrada, I. G.; Vukovic, M.; Kopeinik, S.; Kern, R.. *Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs*. arXiv:2601.14311 (manuscrito enviado a ACM Computing Surveys) (2026). https://arxiv.org/abs/2601.14311...». Verificación arXiv + OpenAlex: arXiv:2601.14311 **HTTP 200** (`citation_date=2026/01/19`); título exacto; autoría «Richard Hohensinner; Belgin Mutlu; **Inti Gabriel Mendoza Estrada**; **Matej Vuković**; Simone Kopeinik; Roman Kern»; OpenAlex type `preprint`, venue arXiv. La entrada dice «Mendoza Estrada, I. G.» (surname splitting vs arXiv `Estrada, Inti Gabriel Mendoza`; coincide con OpenAlex «Inti Gabriel Mendoza Estrada»); dice «Vukovic» vs verificado «Vuković» (diacrítico); ID y fecha consistentes. arXiv ID 2601.14311 = enero 2026; entrada (2026); generada 02/12/2026; no es ID «más nuevo que la fecha de envío». No se verifica externamente «manuscrito enviado a ACM Computing Surveys» (sin DOI de revista; venue verificado arXiv). No es ghost paper. Contexto §Resumen/§71.6 procedencia/trazabilidad [24] + «siguiendo a Priestley [23]... Hohensinner [24]» match; abstract verificado habla de data provenance/transparency/traceability in LLMs.

— polarity: neutral · confidence: medium

### F-V8-013 — [14] «Keco» vs verificado «Кеčo»/«Keco»

Entrada verbatim: «[14] Gegić, E.; Isaković, B.; Keco, D.; Mašetić, Z.; Kevrić, J.. *Car Price Prediction using Machine Learning Techniques*. TEM Journal (2019). https://doi.org/10.18421/tem81-16...». Verificación DOI + OpenAlex + página editorial (`https://doi.org/10.18421/tem81-16` HTTP 200): autor «Dino **Кеčo**» en OpenAlex (Cyrillic **К** + **č** + **o**); página editorial «Keco»; título/orden/venue/2019 correctos; `is_retracted=false`. La entrada translitera a latín «Keco»; no es error de autoría sino variante de transliteración/nombre. «Mašetić» verificado. Contexto §34/§71.6 (predicción de precios con ML sobre catálogos estructurados; antecedentes [14]) match con abstract verificado (Bosnia y Herzegovina, ANN/SVM/Random Forest).

— polarity: neutral · confidence: medium

### F-V8-014 — [39] Flag «URL profunda no confirmada»; org URL verificada; URLs profundas de vehicle statistics existen

Entrada verbatim: «[39] Department for Transport / DVLA. Vehicle statistics. GOV.UK. https://www.gov.uk/government/organisations/department-for-transport. **(metadata incomplete: URL profunda no confirmada)**. Citada en el informe: sí (§70 y §71.7).» Intentos: `GET https://www.gov.uk/government/organisations/department-for-transport` → HTTP 200; `GET https://www.gov.uk/government/collections/vehicles-statistics` → HTTP 200; `GET https://www.gov.uk/government/statistical-data-sets/vehicle-licensing-statistics-data-tables` → HTTP 200. La org URL verificada resuelve; no hay URL profunda de «Vehicle statistics» reclamada en la entrada (solo la org), pero URLs profundas reales de estadísticas de vehículos existen bajo DfT/DVLA. En §71.9/§Documentación, `Department for Transport / DVLA (s.f.)`. Contexto §70 «UK Department for Transport / DVLA [39], estadísticas de vehículos (GOV.UK)» + §71.7 match. Flag confirmado; información adicional. Ver [[#F-V8-011]] (mal-clasificación §71.7 bajo «Cuba»).

— polarity: neutral · confidence: high

### F-V8-015 — [40] ANFAC verificado; [41] contraste

[40] verbatim: «ANFAC. Informes del sector automotriz español. https://anfac.com/. Citada en el informe: sí (§70).» `GET https://anfac.com/` → HTTP 200; contenido verificado incluye «Informe Anual», «Informe ANFAC-Ideauto-Parque-de-Vehiculos-Espan...», «informe2025/»; ANFAC = asociación automotriz española. Contexto §70 «ANFAC [40], informes del sector automotriz español (sitio oficial)» match. Sin DOI; sin flag; no ghost. Comparar [[#F-V8-001]]: ANFAC es español (correcto), AEADE reclamado como matriculaciones pero verificado como Ecuador.

— polarity: neutral · confidence: high

### F-V8-016 — Positivo: sin ghost papers, sin autores faltantes, sin arXiv/DOI sospechosos, sin duplicados; contexto de citación verificado

44/44 entradas tienen título y autoría (individual o institucional). Todo DOI con forma `10.\d{4,9}/...` resuelve en OpenAlex/Crossref al paper reclamado (título/autoría/año). Todo arXiv ID reclamado resuelve en arXiv y coincide (arXiv:2403.03812 [18], arXiv:1711.06970 [19], arXiv:2101.03788 [20], arXiv:2601.14311 [24]); ningún prefijo imposible; ninguno «más nuevo que la fecha de envío». Ninguna entrada `is_retracted`. No hay paper fantasma (título genérico, sin autor, sin fuente verificable). No hay dos entradas para el mismo paper dentro de `referencias.md` (una entrada con dos IDs del mismo paper no es duplicado: [18] arXiv+IEEE; [19] arXiv+Springer). No hay `metadata incomplete` no contemplado; conteo 10 coincide. Bibliografía triplicada (`Data/referencias.md`, `§Documentación`, `# ARCHIVO`) con copias idénticas (diff normalizado = 0; solo prefijo `- ` en §Documentación).

Spot-checks de **contexto de citación** (claim en texto vs contenido verificado título+abstract):

- **H1 hedónico [12][9]** (§Resumen líneas 30/179): «revisión hedónica de Hulten [12]» — Hulten *Price Hedonics: A Critical Review* PDF verificado (revisión crítica de hedónicos); «heterogeneidad de marca que modelan Du y otros [9]» — Du et al. 2026 *Nonlinear Depreciation and Brand Heterogeneity in Chinese Used-Car Listing Prices* abstract verificado (hedónico OLS; heterogeneidad de marca lujo; no linealidad edad-precio). Citas de marco, no afirman que [12]/[9] prueben Kruskal-Wallis sobre datos cubanos. Match.
- **Procedencia [23][24]** (§Resumen): «calidad de datos [23]» Priestley *A Survey of Data Quality Requirements That Matter in ML Development Pipelines* verificado; «trazabilidad [24]» Hohensinner *Tracing the Data Trail: A Survey of Data Provenance, Transparency and Traceability in LLMs* verificado. Match. (+[25] Wenger data provenance §71.6.)
- **Ley cubana [42]**: ver [[#F-V8-009]]; claim §4 match con edición oficial local.
- **ONEI [43]**: ver [[#F-V8-008]]; capítulo 13 verificado.
- **TRMI elTOQUE [44]**: ver [[#F-V8-010]]; §23 + `config.py` 930 + `trmi_USD.csv` verificados.
- **[21][22] scraping legal/ethics** (§71.8): Krotov *Legality and Ethics of Web Scraping* verificado (revisión de literatura legal + ética); Brown *Web scraping for research: Legal, ethical, institutional, and scientific considerations* verificado; match con «exclusión de datos de contacto en línea con criterios de ética y legalidad». 
- **[39][40][41] estadísticas de vehículos**: [39]/[40] match; **[41] no** → [[#F-V8-001]].
- **Depreciación [9][11]** (§59): Du 2026 + Miranda 2026 *Depreciation Patterns in the UAE Used Car Market...* abstracts verificados (depreciación no lineal, pendiente, corrección por km); claim del corpus «no encuentra pendiente anual significativa tras corregir kilometraje» es sobre los datos del propio informe, no contradice a [9]/[11]. Match. ([9] cita también §Resumen H1 + §71.6/§71.7.)
- **[14][18][19][20][26][29] §71.6** y **[1] §17/§19/§70**, **[34]**, etc.: contenidos verificados coinciden.

— polarity: positive · confidence: high
