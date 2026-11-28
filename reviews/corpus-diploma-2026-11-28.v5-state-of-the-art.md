---
type: audit-artifact
phase: v5-state-of-the-art
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T23:45:00-05:00
audited_document: .playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
level: diploma
---

# V5 — Estado del arte (nivel diploma)

Unidad auditada: el corpus cacheado de 10 archivos (2.584 líneas). Mapa de entrada: `reviews/corpus-diploma-2026-11-28.e2-literature.md`, con `degraded: true` y 0 consultas. Se aplican solo las filas `diploma` de `level-criteria.md` V5: clúster principal de 10–25 obras, ≥30 % de citas de los últimos cinco años, una fuente por afirmación load-bearing y las tres obras más citadas del clúster. Los recuentos describen el inventario del documento, no un cotejo bibliográfico externo.

### F-V5-001 — Mapa de entrada degradado: cobertura y recencia medidas sobre el inventario interno

El mapa E2 declara `degraded: true` con 0 consultas frente al objetivo `Standard` de 25 (frontmatter, líneas 1–13; §Alcance y método, líneas 29–40). Las 41 entradas se construyeron desde la bibliografía del propio documento y el apartado «Likely missing important works» (líneas 749–759) deja la cobertura externa como «no verificable». Los recuentos de esta pasada se aplican, por tanto, a las 41 obras que el documento declara, sin incorporaciones de búsqueda nueva ni lectura de texto completo. El criterio `V5.coverage_breadth.diploma` se lee en `level-criteria.md` línea 118: «The main cluster of work surrounding the thesis topic is covered (10–25 papers)».

— polarity: neutral · confidence: high · related: [] · criteria: V5.coverage_breadth.diploma

### F-V5-002 — Clúster principal completo en inventario: 12 de 12 obras, 41 en la bibliografía

El clúster principal del tema en el mapa E2 es «Modelos de precio, regresión y aprendizaje automático» (P009–P020, 12 obras; §Clusters, líneas 152–155). Las entradas [9]–[20] (§71.14, líneas 1578–1589) cubren 12 de 12, y la bibliografía del documento suma 41 (§70, línea 1506; README §Documentación, línea 1716). El rango del criterio `V5.coverage_breadth.diploma` es de 10 a 25 obras: el inventario del clúster principal (12) cae dentro de la banda y el de la bibliografía (41) la supera. La novedad declarada se sitúa en §18 (líneas 843–862) y en §71.6 (línea 1558).

— polarity: positive · confidence: high · related: [[#P009]], [[#P020]] · criteria: V5.coverage_breadth.diploma

### F-V5-003 — Cobertura efectiva en el cuerpo: 2 de 12 obras del clúster principal, 8 de 41 en total

El peso en el cuerpo es menor que el inventario: solo 8 de 41 entradas tienen mención nominal fuera del catálogo §71.14 ([1], [9], [14], [26], [29], [39], [40], [41]; E2 §Verificación de coherencia de las 41 referencias, líneas 638–680), de modo que 33 de 41 (80,5 %) figuran únicamente en el catálogo o en una tabla que las enumera. En el clúster principal, 2 de 12 sostienen argumento: [9] y [14] en §71.6 (línea 1558). La tercera marca positiva, [18], es circular según E2-03 (líneas 697–701): «Madhusudhanan» aparece solo en el catálogo que clasifica a las 41 obras. El contraste entre 12 de 12 en bibliografía y 2 de 12 en cuerpo mide la cobertura efectiva frente al umbral de 10–25 obras de `V5.coverage_breadth.diploma`.

— polarity: negative · confidence: medium · related: [[#C002]], [[#P018]] · criteria: V5.coverage_breadth.diploma

### F-V5-004 — Recencia: 18 de 41 referencias (43,9 %) de 2022–2026, por encima del 30 % de diploma

La distribución de años del E2 (§Recency distribution, líneas 599–614) registra 6 entradas de 2026, 1 de 2025, 6 de 2024, 4 de 2023 y 1 de 2022: 18 de 41 (43,9 %) en los últimos cinco años si la ventana se cuenta de 2022 a 2026. Incluyendo las dos entradas de 2021 ([16] y [20]) el cómputo es 20 de 41 (48,8 %). Ambas cifras superan el «At least 30% of citations from the last 5 years» de `V5.recency.diploma` (`level-criteria.md`, línea 127). Entre las obras con mención nominal en el cuerpo, 3 de 5 fechadas son de 2022 o posteriores ([9] 2026, [26] 2026, [29] 2024; §71.6, línea 1558); las otras dos son [1] (1970) y [14] (2019).

— polarity: positive · confidence: high · related: [[#P009]], [[#P026]], [[#P029]] · criteria: V5.recency.diploma

### F-V5-005 — Una fuente por afirmación load-bearing en el posicionamiento de §71.6

El §71.6 (líneas 1556–1558) contiene cuatro afirmaciones de posicionamiento, cada una con una fuente nominal: Gegić y otros [14] para la predicción sobre catálogos estructurados, Muça, Bani y Alla [26] para la integración de datos públicos por scraping, Du y otros [9] para la depreciación no lineal y la heterogeneidad de marca, y Vidal Alejandro y otros [29] para el mercado informal de divisas. C002 (E1, líneas 34–44) registra esas cuatro obras como evidencia externa de la afirmación load-bearing sobre la novedad. El marco teórico nombra a Akerlof [1] en §19 (línea 870). El criterio `V5.citation_weight.diploma` (`level-criteria.md`, línea 136) se lee: «Load-bearing claims must cite at least one source per claim»; en esos puntos hay una fuente por afirmación, con el autor nominal en el texto en §71.6.

— polarity: positive · confidence: high · related: [[#C002]] · criteria: V5.citation_weight.diploma

### F-V5-006 — Peso decorativo en 33 de 41 entradas y criterio no declarado para «los más próximos»

Nueve entradas del clúster principal ([10], [11], [12], [13], [15], [16], [17], [19] y [20]) figuran en §71.14 (líneas 1579–1589) sin mención nominal en el cuerpo. La lista de «los más próximos» del README (línea 1716) nombra [1], [9], [12], [14], [26] y [29]; [12] tiene flag «Citada: no» en el corpus (E2, línea 651), mientras [18], con flag «sí», queda fuera, sin que se declare la regla de selección (E2-08, líneas 726–729). En los archivos vivos del 28/11 [12] pasa a ser nombrado en §71.6 (E2-04, líneas 702–706); esa diferencia es posterior al cacheo y queda fuera de la unidad auditada, que es el corpus.

— polarity: negative · confidence: medium · related: [[#P012]], [[#P018]] · criteria: V5.citation_weight.diploma

### F-V5-007 — Top-3 por citas declaradas: presentes en bibliografía, sin verificación externa y sin peso en el cuerpo

Los únicos conteos de citas declarados entre las 41 entradas son [19] Pal 2017 (96), [18] Madhusudhanan 2024 (13) y [20] Arefin 2021 (9), las tres del clúster principal (E2, líneas 271–315). E2-05 (líneas 707–712) los marca como no verificables y contradictorios con el mapa de origen, que los registraba `unknown` (Semantic Scholar 403). Las tres obras están presentes en la bibliografía, pero ninguna sostiene una afirmación en el cuerpo: [19] y [20] tienen flag «no» y [18] es el flag circular de E2-03. El apartado «Likely missing important works» (líneas 749–759) no identifica títulos ausentes respecto del mapa de origen y declara la cobertura externa no verificable. Bajo `V5.missing_important_work.diploma` («Tolerable to miss minor recent works; the top-3 most-cited of the cluster expected», línea 145), el cotejo de ausencias queda sin resolver con la evidencia disponible.

— polarity: neutral · confidence: low · related: [[#P018]], [[#P019]], [[#P020]] · criteria: V5.missing_important_work.diploma

### F-V5-008 — Clústeres vecinos presentes en inventario pero casi ausentes del cuerpo; no exigibles en diploma

Los clústeres adyacentes están representados en inventario y casi ausentes del argumento: Cluster 1 (asimetría de información, P001–P008) tiene 1 de 8 menciones ([1], en §19 línea 870); Cluster 3 (ética, legalidad y procedencia, P021–P028) 1 de 8 ([26], en §71.6); Cluster 5 (señales de precio en marketplaces, P036–P038) 0 de 3. El criterio `V5.coverage_breadth.diploma` se limita al clúster principal de 10–25 obras y no exige cobertura de clústeres adyacentes ni de frontera, de modo que esta distribución se registra como descriptiva y no como incumplimiento del nivel auditado.

— polarity: neutral · confidence: high · related: [[#P001]], [[#P026]], [[#P036]] · criteria: V5.coverage_breadth.diploma
