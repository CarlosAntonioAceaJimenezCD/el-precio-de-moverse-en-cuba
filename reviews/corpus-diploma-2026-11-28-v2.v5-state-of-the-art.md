---
type: audit-artifact
phase: v5-state-of-the-art
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T23:55:00-05:00
audited_document: .playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

# V5 — Estado del arte (nivel diploma, pasada 2)

Unidad auditada: el corpus cacheado de 10 archivos (2.612 líneas). Mapa de entrada: `reviews/corpus-diploma-2026-11-28-v2.e2-literature.md`, con 93 solicitudes externas de **verificación**, `degraded: true` y 0 consultas de descubrimiento. Se aplican solo las filas `diploma` de `level-criteria.md` V5: clúster principal de 10–25 obras, ≥30 % de citas de los últimos cinco años, una fuente por afirmación load-bearing y las tres obras más citadas del clúster. Los recuentos del corpus se contrastan con el archivo vivo `Data/referencias.md` allí donde el encargo lo pide.

### F-V5-001 — Mapa de entrada verificado en su identidad, sin búsqueda de descubrimiento

El frontmatter del mapa E2 registra `queries_run: 93`, `papers_l1: 41`, `papers_l2: 10` y `degraded: true` (líneas 1–15), y el §Alcance y método precisa que Crossref, OpenAlex, la API de arXiv y los fetch se usaron para verificar las 41 referencias y sus flags, no para ampliar la bibliografía (líneas 19–38). El apartado «Likely missing important works» declara que, sin consultas de descubrimiento, los tres criterios del skill —top-5 por citas no citada, obra fundacional ausente y obra reciente en la misma sede— quedan no verificables (E2-11, línea 341; §Likely missing, línea 354). El criterio `V5.coverage_breadth.diploma` se lee en `level-criteria.md` línea 118: «The main cluster of work surrounding the thesis topic is covered (10–25 papers)»; los recuentos siguientes se aplican al inventario del documento y a las verificaciones ejecutadas, no a un estado del arte fresco.

— polarity: neutral · confidence: high · related: [] · criteria: V5.coverage_breadth.diploma

### F-V5-002 — Los seis falsos negativos del flag `Citada` están corregidos en `Data/referencias.md`

E2-05 identificó seis falsos negativos —[12], [19], [20], [23], [24] y [25]— que figuraban como «Citada en el informe: no» pese a que §71.6 las nombra con su número (E2-05, línea 335; filas de verificación, líneas 298, 305–306, 309–311). En el archivo vivo `Data/referencias.md` las seis entradas hoy consignan «Citada en el informe: sí (§71.6/§71.7)» en las líneas 32 ([12] Hulten), 46 ([19] Pal), 48 ([20] Arefin), 54 ([23] Priestley), 56 ([24] Hohensinner) y 58 ([25] Wenger). La convención declarada en la cabecera del propio archivo es «`Citada: sí/no` indica mención nominal en el informe» (línea 8), y la corrección es coherente con el texto de §71.6 (corpus, línea 1566). El recuento de entradas con flag «sí» pasa de 9 a 15 de 41: [1], [9], [12], [14], [18], [19], [20], [23], [24], [25], [26], [29], [39], [40] y [41]. Bajo `V5.citation_weight.diploma` («Load-bearing claims must cite at least one source per claim», `level-criteria.md` línea 136), la desincronización que reducía el peso de esas seis obras queda resuelta en el archivo de referencias.

— polarity: positive · confidence: high · related: [[#P012]], [[#P019]], [[#P020]], [[#P023]], [[#P024]], [[#P025]] · criteria: V5.citation_weight.diploma

### F-V5-003 — Deriva residual: el corpus cacheado y la copia del README conservan el flag «no» en esas seis entradas

La corrección verificada en F-V5-002 no alcanza a la unidad cacheada ni a la copia del README: en el bloque `README.md` del corpus, [12], [19], [20], [23], [24] y [25] siguen con «Citada en el informe: no» (líneas 1740, 1747, 1748, 1751, 1752 y 1753), y lo mismo ocurre en el bloque `Data/referencias.md` congelado el 27/11/2026 (líneas 2555, 2569, 2571, 2577, 2579 y 2581). E2-04 ya había registrado una deriva análoga en cinco marcadores `metadata incomplete` entre el archivo vivo y la copia del README (línea 334). C046 del inventario E1 (líneas 460–467) describe todavía el choque como vigente sobre la base del corpus, de modo que la contradicción operacionalizada allí refleja el estado cacheado, no el del archivo corregido. La sección §71.7 sigue siendo el catálogo de 41 filas (corpus, líneas 1568–1614), así que la referencia «§71.6/§71.7» añadida a las seis entradas es imprecisa en su segundo término, del mismo modo que E2-06 la señala para [18] (línea 336).

— polarity: neutral · confidence: high · related: [[#C046]], [[#F-V5-002]] · criteria: V5.citation_weight.diploma

### F-V5-004 — Clúster principal completo en inventario: 12 de 12 obras, dentro de la banda de diploma

El clúster «Modelos de precio, regresión y aprendizaje automático» reúne P009–P020, 12 obras (E2 §Clusters, líneas 86–88), y las entradas [9]–[20] del catálogo §71.7 las cubren íntegramente (corpus, líneas 1580–1591). La bibliografía del documento suma 41 referencias (§70, línea 1513; README, línea 1728) y el mapa E2 confirma la identidad bibliográfica de 41 de 41 (E2-01, línea 331). El rango de `V5.coverage_breadth.diploma` es de 10 a 25 obras: el inventario del clúster principal (12) cae dentro de la banda, mientras el total de la bibliografía (41) la supera por incorporación de clústeres vecinos. La novedad declarada se sitúa en §71.6 (corpus, línea 1566) y en el README (línea 1770).

— polarity: positive · confidence: high · related: [[#P009]], [[#P020]] · criteria: V5.coverage_breadth.diploma

### F-V5-005 — Una fuente por afirmación load-bearing en §71.6, con siete obras en papel argumental

La ampliación de §71.6 vigente en el corpus v2 nombra doce obras: [23], [24] y [25] como «los antecedentes directos del diferenciador de procedencia y calidad»; [14], [26], [9] y [29] en cuatro contrastes explícitos (predicción sobre catálogos estructurados, integración de datos albaneses por scraping, depreciación no lineal y mercado informal de divisas); [18], [19] y [20] «citadas en el mapa sin discusión de resultados»; y [12] y [1] «en el mapa sin entrar en este contraste» (corpus, línea 1566). C002 (E1, líneas 37–47) registra [14], [26], [9] y [29] como evidencia externa de la afirmación load-bearing sobre la novedad. El criterio `V5.citation_weight.diploma` («Load-bearing claims must cite at least one source per claim») queda satisfecho en esos puntos: siete obras sostienen el argumento del diferenciador y cada afirmación de contraste lleva una fuente nominal. Las cinco restantes tienen peso decorativo o están nominalmente excluidas del contraste, sin que el nivel diploma imponga una calibración más fina.

— polarity: positive · confidence: high · related: [[#C002]], [[#P023]], [[#P024]], [[#P025]] · criteria: V5.citation_weight.diploma

### F-V5-006 — Recencia: 18 de 41 referencias (43,9 %) de 2022–2026, por encima del 30 % de diploma

La distribución de años del E2 (líneas 253–265) registra 6 entradas de 2026, 1 de 2025, 6 de 2024, 4 de 2023 y 1 de 2022: 18 de 41 (43,9 %) en la ventana 2022–2026. Incluyendo las dos entradas de 2021 ([16] y [20]) el cómputo es 20 de 41 (48,8 %); el grupo `≤2021` incluye además tres fuentes sin fecha ([39]–[41]) y [38] con año discrepante documentado. Ambas cifras superan el «At least 30% of citations from the last 5 years» de `V5.recency.diploma` (`level-criteria.md` línea 127). Entre las obras con papel argumental en §71.6, tres de siete son de 2022 o posteriores ([9] y [26] de 2026, [29] de 2024), acompañadas de [1] (1970), [14] (2019), [23] (2023) y [25] (2024).

— polarity: positive · confidence: high · related: [[#P009]], [[#P026]], [[#P029]] · criteria: V5.recency.diploma

### F-V5-007 — Top-3 por citas: presentes y verificadas, con peso decorativo en el cuerpo

Los únicos conteos de citas declarados entre las 41 entradas son [19] Pal 2017 (96), [18] Madhusudhanan 2024 (13) y [20] Arefin 2021 (9), las tres del clúster principal. E2-02 (línea 332) los confirma contra OpenAlex al 28/11/2026 y revierte el hallazgo de la pasada 1 que los marcaba como no verificables. Las tres están en la bibliografía y, tras F-V5-002, las tres tienen flag «sí»; sin embargo §71.6 las agrupa como «citadas en el mapa sin discusión de resultados» (corpus, línea 1566). El criterio `V5.missing_important_work.diploma` («the top-3 most-cited of the cluster expected», `level-criteria.md` línea 145) se satisface en presencia y en verificabilidad de los conteos; la ausencia de discusión de resultados no es un incumplimiento de la fila diploma de `V5.citation_weight`.

— polarity: positive · confidence: high · related: [[#P018]], [[#P019]], [[#P020]] · criteria: V5.missing_important_work.diploma

### F-V5-008 — Cobertura efectiva por clúster: 6 de 12 en el principal y 0 de 3 en señales de precio

Con la corrección de los seis flags, las 15 menciones nominales se reparten así: Cluster 1 (asimetría de información, P001–P008) 1 de 8, [1]; Cluster 2 (modelos de precio, P009–P020) 6 de 12, [9], [12], [14], [18], [19] y [20]; Cluster 3 (ética, legalidad y procedencia, P021–P028) 4 de 8, [23]–[26]; Cluster 4 (Cuba y fuentes institucionales, P029–P035 y P039–P041) 4 de 11, [29], [39], [40] y [41]; Cluster 5 (señales de precio en marketplaces, P036–P038) 0 de 3 (E2 §Clusters, líneas 45–251; corpus §71.6 y §70). Las 26 entradas restantes (63,4 %) figuran solo en el catálogo §71.7 o en la tabla de referencias. El criterio `V5.coverage_breadth.diploma` exige el clúster principal de 10–25 obras y no impone cobertura de clústeres adyacentes ni de frontera, por lo que esta distribución se registra como descriptiva y no como incumplimiento del nivel auditado.

— polarity: neutral · confidence: high · related: [[#P001]], [[#P026]], [[#P036]] · criteria: V5.coverage_breadth.diploma

### F-V5-009 — Sin obras ausentes identificadas; los criterios de descubrimiento quedan no verificables

El mapa E2 no identifica títulos ausentes: las 41 entradas reproducen el mapa de origen (`reviews/informe-tecnico-2026-11-27.e2-literature.md`) y las 93 solicitudes se emplearon en verificarlas (E2 §Likely missing, línea 354; E2-11, línea 341). La única laguna visible es de granularidad, no de títulos: [39] GOV.UK, [40] ANFAC y [41] AEADE apuntan a portales y no a documentos o series concretas, y el contenido estadístico atribuido en §70 no es verificable desde las entradas (E2-09, línea 339). Bajo `V5.missing_important_work.diploma` no se emite hallazgo de ausencia: el cotejo de «obra fundacional ausente», «top-5 por citas no citada» y «obra de los últimos 18 meses en la misma sede» no se ejecutó en este encargo.

— polarity: neutral · confidence: medium · related: [[#P039]], [[#P040]], [[#P041]] · criteria: V5.missing_important_work.diploma
