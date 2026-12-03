---
type: audit-artifact
phase: v1-structure
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T19:30:39Z
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-12-03-v4/corpus-diploma-2026-12-03-v4.text.md
language: es
---

# V1 — Structure (findings)

### F-V1-001 — Andamiaje macroestructural positivo: VSN-C, hipótesis falsable y contribuciones enumeradas

El documento sostiene un andamiaje macroestructural ordenado en torno al patrón VSN-C. El Resumen de la Parte I se titula «Resumen (VSN-C: visión, pasos, novedad, contribuciones)» (§25, líneas 25–32) y el Abstract de la Parte II «Abstract (VSN-C: vision, steps, news, contributions)» (§174, líneas 174–181); ambas secciones enumeran Vision, Steps, News y Contributions como viñetas etiquetadas con el mismo orden y contenido (líneas 27–30 y 176–179). La hipótesis central se enunció como falsable — «**Hipótesis falsable (H1):**» (línea 32) y «**Falsifiable hypothesis (H1):**» (línea 181) — y se operacionalizó con Kruskal-Wallis, con el rechazo asociado a p < 0,001. La sección «Contribuciones» (§34, líneas 34–39) enumera cuatro ítems con verbos activos en el encabezado («Base compacta reproducible», «Panel interactivo», «Pipeline desatendido», «Expediente de auditoría»).

La observación es de polaridad positiva: el esquema macro — visión, pasos, novedad, contribución, hipótesis falsable — se presenta explícito en las dos lenguas y sin ambigüedad en las viñetas VSN-C.

Observaciones de arquitectura interna: la hipótesis aparece solo en el Resumen/Abstract (§25–32 y §174–181) y no se formaliza como par H0/H1 en otra sección del cuerpo; el objetivo (§41, líneas 41–45) se expresa como una sola prosa («Su objetivo actual es realizar un análisis del mercado automotor cubano…») sin objetivos específicos numerados ni mapeo explícito objetivo↔capítulo, y la contribución se ubica antes del primer capítulo numerado (§34–39 preceden a «## 1. Objetivo», §41).

— polarity: positive · confidence: high · related: 

### F-V1-002 — Referencias y numeración residuales en el storytelling y el apéndice visual

La transición del corpus v3 al v4 dejó registro de correcciones aplicadas: las ocurrencias de «pendiente de descripción» pasaron a 0, la fila suelta de la tabla de §71.1 fue retirada y la ancla duplicada `cuadro-2` quedó única (línea 1945); el corpus v4 tampoco contiene `\ref{}`, `Tabla ??`/`Figure ??`/`Figura ??`, ni `[?]` en contexto de cita.

Quedan observaciones de integridad transversal: la secuencia de las admoniciones del storytelling no es correlativa — «Cuadro 3 — ver datos» (línea 1854) precede a «Cuadro 1 — ver datos» (línea 1923), y «Cuadro 5 — ver datos» (línea 1987) precede a «Cuadro 4 — ver datos» (línea 2044); el Anexo «Anexo: cuadros y gráficos» (§2098, líneas 2098–2113) enlaza a destinos como `02-seccion.md#cuadro-1`, `01-seccion.md#cuadro-3`, `06-seccion.md#cuadro-4`, `04-seccion.md#cuadro-5`, `03-seccion.md#grafico-1`, `04-seccion.md#grafico-5`, además de `../dashboard.html` y `../graficos/index.md`, que no existen en el corpus único.

— polarity: negative · confidence: high · related: [[#F-V1-001]]

### F-V1-003 — Frontmatter incompleto: falta dedicatoria, agradecimientos y firma de tutor; se declara nivel master

La portada (§10–17) registra metadatos de proyecto, autor, fecha, estado y idioma, pero no incluye dedicatoria, agradecimientos ni dictamen o calificación del tutor. La firma final del cuerpo (§69–71.8, cierre en §71.8, líneas 1640–1649) corresponde a «**Firma / Signature:** Carlos Antonio Acea Jimenez», del autor, sobre la declaración de IA; no consta firma de tutor o asesor. §71 se titula «Cumplimiento de estándares de nivel master / Master-level standards» (§1527) y no incluye apartado «Diploma» ni «Trabajo de Diploma». La versión del corpus en curso incorporó una línea de «Índice / Contents (ruta rápida)» (§19, línea 19) que atenúa la ausencia de índice formal, aunque sin sustituir un índice completo.

— polarity: negative · confidence: high · related: [[#F-V1-002]]
