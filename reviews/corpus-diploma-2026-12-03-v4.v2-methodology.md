---
type: audit-artifact
phase: v2-methodology
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T19:45:13Z
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-12-03-v4/corpus-diploma-2026-12-03-v4.text.md
language: es
level: diploma
---

# V2 — Methodology (findings)

### F-V2-001 — Evaluación in-sample; contraste entre baseline y modelo sin métrica común

El §71.4 (línea 1561) declara el alcance exploratorio: «no hay partición de entrenamiento/prueba, validación cruzada ni evaluación fuera de muestra, y las cifras se calculan sobre los propios anuncios que se describen» ([[#C010]]). Las métricas publicadas se calculan sobre universos de observación distintos: las bases se estiman con MAE sobre n = 1.506 anuncios de usados locales ([[#C018]]; INFORME §71.1, líneas 1533–1534), mientras el modelo principal sin `hp` alcanza R² = 0,102 sobre n = 593 ([[#C005]]; MODELOS §3.1, línea 2184) y el completo con `hp` llega a R² = 0,319 sobre n = 30 ([[#C006]]). No se publica el MAE del modelo propio ni una métrica común que concrete el contraste con la línea base, por lo que la predicción ingenua queda sin contraste formal frente al modelo. MODELOS §4 (línea 2216) declara: «No se afirma causalidad: el modelo es de asociación sobre un corte transversal». El criterio `V2.baselines` para `level=diploma` se lee: «≥1 baseline; may be trivial (random / mean predictor / simplest model)» — el mínimo se cumple con la mediana global ingenua — y el criterio `V2.reproducibility_protocol` para `level=diploma` se lee: «Protocol describable (datasets, splits, metrics named)» — los datasets y las métricas quedan nombrados, pero los splits no existen por diseño.

— polarity: negative · confidence: high · related: [[#C005]], [[#C006]], [[#C010]], [[#C018]] · criteria: V2.baselines.diploma, V2.reproducibility_protocol.diploma

### F-V2-002 — Pruebas estadísticas y remuestreo sobre el diseño declarado no pareado

La §71.3 (línea 1550) declara: «No hay diseño pareado: los anuncios son observaciones independientes, por lo que no se aplican Wilcoxon de pares ni t de diferencias; se usan Kruskal-Wallis y Welch para grupos independientes». La metodología reporta el contraste no paramétrico (Kruskal-Wallis, H = 46,782, p = 0,00000, n = 1.248; [[#C002]]), el intervalo bootstrap de la diferencia de medianas premium−económico (10.000–29.500 USD, 2.000 réplicas; [[#C003]]) y el Welch con varianzas desiguales ejecutado sobre los locales con precio (t = 0,81, p = 0,42713; [[#C004]]), más el OLS con p-valores y prueba F y el VIF ([[#C005]], [[#C006]], [[#C007]]). MODELOS §3.1 (línea 2182) distingue el intervalo bootstrap (diferencia de medianas no ajustada) del coeficiente log-lineal ajustado. El criterio `V2.statistical_tests` para `level=diploma` se lee: «Recommended for paired comparisons; not required. Reporting std-dev across trials suffices.»; el documento supera ese mínimo al reportar pruebas y remuestreo para el diseño declarado, sin aplicar corrección por comparaciones múltiples, exigible en niveles superiores.

— polarity: positive · confidence: high · related: [[#C001]], [[#C002]], [[#C003]], [[#C004]], [[#C006]], [[#C007]] · criteria: V2.statistical_tests.diploma

### F-V2-003 — Tamaño muestral del modelo completo y ausencia de análisis de potencia

El modelo completo (con `hp`) se estima sobre n = 30 observaciones de 1.018 candidatas ([[#C006]]) y ninguno de sus siete regresores alcanza p < 0,05 ([[#C007]]). La §71.3 (línea 1550) fija la unidad de tamaño: «El tamaño se mide en anuncios (1.018 candidatas de 8 marketplaces), no en ensayos experimentales». El criterio `V2.sample_size` para `level=diploma` se lee: «≥10 independent trials per configuration; ≥5 datasets/instances»; con la unidad declarada en anuncios el conteo bruto supera el mínimo de instancias frente a las 8 marketplaces, pero el modelo completo queda reducido a 30 observaciones completas con siete regresores y pocos grados de libertad, y no se registra análisis de potencia para la conclusión de no significancia ([[#C005]], [[#C006]], [[#C009]]).

— polarity: neutral · confidence: medium · related: [[#C005]], [[#C006]], [[#C007]], [[#C009]] · criteria: V2.sample_size.diploma
