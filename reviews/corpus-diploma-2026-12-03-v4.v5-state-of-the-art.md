---
type: audit-artifact
phase: v5-state-of-the-art
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T17:12:00-04:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-12-03-v4/corpus-diploma-2026-12-03-v4.text.md
language: es
---

# V5 — State of the Art (findings)

Evaluador V5 del pipeline `/review`. Calibración contra `level=diploma` a partir de las subsecciones V5 de `level-criteria.md` (cobertura, recencia, peso de citación y works faltantes). El mapa de literatura es **E2** (`reviews/corpus-diploma-2026-12-03-v4.e2-literature.md`): preset Standard, 25 consultas, **81 papers** (L1=63, L2=15, L3=3) organizados en **10 clústeres C1–C10**, con ranking `relevance × log(citations + 1) × recency_decay(year)`. La bibliografía del documento es `Data/referencias.md`: **58 entradas [1]–[58]**, con **35 citadas en prosa / 23 sólo listadas** (recuento vigente) y **12 fichas con `metadata incomplete`** (1, 4, 6, 7, 10, 12, 31, 34, 35, 37, 38 y 39). La revisión v4 incorporó las obras que la v3 dejó como `likely missing` —Griliches [45], Gavazza [46], Emons-Sheldon [47], Bakos [48], Clay [49], Baylis-Perloff [50], Dargay-Gately [51], Datta [52], García Figal [53], Prieto [54], Engers [55], Requena-Silvente [56], Pan [57] y Song-Shmatikov [58]— más las fuentes institucionales [42]–[44]; el §70 y el §71.7 las presentan como «marco o contraste», y el diferenciador declarado sigue siendo la aplicación a datos cubanos y la trazabilidad, no un método nuevo.

## Convenciones operativas de este análisis

- **Cobertura por clúster**: `cited_listed` = la obra figura en `Data/referencias.md`; `cited_prose` = mención nominal en el cuerpo (§17, §19, §59, §70, §71.6, §71.7).
- **Peso de citación** (criterio `V5.citation_weight.diploma`): load-bearing = párrafo propio o ≥2 referencias narrativas que sostienen una afirmación; decorativa = registrada en `§70`/`§71.7` «sin discusión de resultados».
- **Actualidad** (criterio `V5.recency.diploma`): ≥30% de citas de los últimos 5 años (publicación ≥2021; fecha de referencia 2026-12-03).

### F-V5-001 — Cobertura del clúster principal: las obras [45]–[58] cerraron los huecos

Con la incorporación de las **14 obras** que la revisión v3 dejó como `likely missing` —Griliches [45], Gavazza [46], Emons-Sheldon [47], Bakos [48], Clay [49], Baylis-Perloff [50], Dargay-Gately [51], Datta [52], García Figal [53], Prieto [54], Engers [55], Requena-Silvente [56], Pan [57] y Song-Shmatikov [58]— junto a las fuentes institucionales [42] (Decreto 163/2026), [43] (ONEI) y [44] (TRMI), la bibliografía pasa de **44 a 58 entradas** y el mapa E2 registra `Cited in document: yes` para las absorbidas. El documento las articula en el §70 y el §71.7 como **«marco o contraste»**, y el §71.6 declara que el diferenciador sigue siendo la aplicación a datos cubanos y la trazabilidad, no un método nuevo.

El cómputo por clúster del mapa E2 (total en el mapa, **n=81**) arroja **C1 11/14 (79 %)**, **C2 6/9 (67 %)**, **C3 10/10 (100 %)**, **C4 5/8 (63 %)**, **C6 4/7 (57 %)**, **C7 4/6 (67 %)**, **C8 6/12 (50 %)**, **C9 4/7 (57 %)**, **C10 1/3 (33 %)** y **C5 1/4 (25 %)**. Contra el criterio `V5.coverage_breadth` para `level=diploma` —«el clúster principal de trabajo alrededor del tema se cubre (10–25 papers)»— la cobertura global del núcleo se sostiene con la ampliación.

— polarity: positive · confidence: high · related: [[#P015]], [[#P035]], [[#P036]], [[#P037]], [[#P055]] · criteria: V5.coverage_breadth.diploma

### F-V5-002 — Recencia de la bibliografía: literatura reciente por encima del umbral

Sobre las **58 fichas** de `Data/referencias.md`, la fracción de obras con publicación **≥2021** (criterio `V5.recency` para `level=diploma`: **≥30 %** de los últimos 5 años, fecha de referencia 2026-12-03) queda por encima del umbral. La revisión v3 calculó **22/44 ≈ 50 %** sobre la biblioteca previa; la ampliación a la v4 mantiene la zona alta de la distribución, aunque la mayoría de las incorporaciones [45]–[58] aportan clásicos (Griliches 1961, Bakos 1998, Clay 2001, Dargay-Gately 1999, Engers 2008, Requena-Silvente 2006, Song-Shmatikov 2019, Prieto 2014, Gavazza 2014, Emons-Sheldon 2009, Baylis-Perloff 2002, Datta 2017) junto a **García Figal [53] (arXiv:2503.03858, 2025)** y a las institucionales [42]–[44] (2026).

En la ventana de **preprints de los últimos 18 meses**, la representación se concentra en **Hohensinner [24] (arXiv:2601.14311, 2026)**; el preprint de García Figal [53] corresponde a un tema distinto (divisas informales). La exigencia de seguimiento de los últimos 18 meses figura en `V5.recency.phd`, por lo que la calibración del diploma queda cubierta, aunque la cobertura de preprints recientes sobre el core de precios de autos usados resulta escasa.

— polarity: positive · confidence: high · related: [[#P052]], [[#P066]] · criteria: V5.recency.diploma

### F-V5-003 — Obras importantes ausentes: clásicos de dispersión y marketplace pendientes

El mapa E2 mantiene una lista `likely missing` de obras con alta citación y relevancia para afirmaciones portantes que la v4 no absorbió. Entre las más cargadas figuran **SPADE (P063; 337 citas; clúster C8)**, **Khder (P074; 528 citas; clúster C9)**, **Azevedo-Gottlieb (P003; 172 citas; clúster C1)** y **Gorodnichenko (P038; 134 citas; clúster C4)**. La afirmación portante del documento sobre la dispersión de precios pedidos frente a los transaccionados (H2; §71.4: «los precios son pedidos, no transaccionados») se sostiene ahora con los marcos absorbidos **Bakos [48], Clay [49] y Baylis-Perloff [50]**, pero la contraparte empírica que modela la brecha entre listados y transacciones permanece fuera de la bibliografía.

Con el criterio `V5.missing_important_work` para `level=diploma` («las top-3 más citadas del clúster»), las omisiones señaladas superan el tolerable en los clústeres C1, C4, C8 y C9.

— polarity: negative · confidence: medium · related: [[#P003]], [[#P038]], [[#P063]], [[#P074]] · criteria: V5.missing_important_work.diploma
