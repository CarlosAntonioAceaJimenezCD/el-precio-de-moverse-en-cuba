---
type: audit-artifact
phase: v3-results-evidence
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T19:55:14Z
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-12-03-v4/corpus-diploma-2026-12-03-v4.text.md
language: es
---

# V3 — Results & Evidence (findings)

### F-V3-001 — El contraste R² del modelo completo se lee como ablación con muestras distintas

El claim C006 sostiene que el modelo completo (con `hp`) frente al modelo principal sin ese término «dispone de 30 observaciones completas de 1.018 candidatas (R² = 0,319; p del F = 0,228)». La evidencia citada — §71.2 (líneas 1544) y §3.1 (líneas 2173–2184) — describe la ablación del término `hp`: al retirarlo, la muestra pasa de 30 a 593 observaciones y el R² baja de 0,319 a 0,102, y el propio §71.2 registra que «el cambio de especificación y el cambio de muestra se informan juntos». El lenguaje del claim y la tabla de ablación presentan esa caída del R² (0,319 → 0,102) como el efecto del término `hp` sobre el modelo. La evidencia disponible no respalda esa atribución de forma aislada: los dos ajustes se calcularon sobre muestras distintas (30 observaciones en el modelo completo; 593 en el principal), de modo que el contraste de R² queda entrelazado con la restricción de muestra. El claim puede sostenerse como descripción de ambas especificaciones, pero la lectura de la ablación excede lo que la evidencia citada respalda.

— polarity: negative · confidence: high · related: [[#C005]], [[#C006]]

### F-V3-002 — El recuento de gasolineras diverge entre la fuente OSM (§41) y el estado final del mapa (§42)

Los claims C047 y C049 reportan recuentos distintos del mismo fenómeno. §41 (líneas 1123, 1192–1194) afirma que Overpass/OSM «devolvió 137 gasolineras en La Habana» y que esas 137 se cargan en `Data/mapas/gasolineras.csv` y en la capa del mapa offline; §42 (línea 1215) declara un estado final de «131 gasolineras, 12 estaciones de carga, 25 concesionarios (17 con coords) y 22 talleres (todos con coords)». Ambos números aparecen respaldados por artefactos propios (CSV de gasolineras, mapa offline, `mapa_elementos.sqlite`), pero la evidencia registrada en las dos secciones no incluye una reconciliación cruzada explícita entre la fuente (137) y el estado final (131). El inventario de artefactos (E3) vincula las cifras a `Data/mapas/gasolineras.csv` y al mapa generado, de modo que la discrepancia queda abierta dentro del corpus: la lectura del claim C047 (fuente) y la del claim C049 (estado final) no se resuelven en la evidencia presentada.

— polarity: negative · confidence: high · related: [[#C047]], [[#C049]]

### F-V3-003 — El rechazo H1 se formula como «p < 0,001» frente al valor tabulado «p = 0,00000»

El claim C001 afirma que H1 «se rechaza con p < 0,001 en la corrida vigente», con eco en §34 (línea 1094) y §59. La evidencia citada para respaldarlo — §71.3 (líneas 1550) y §60 (línea 1427) — tabula H = 46,782, p = 0,00000 sobre n = 1.248 (`comparaciones.csv`; tres tiers reales, `desconocido` excluido) y el intervalo bootstrap de la diferencia de medianas premium−económico de 10.000 a 29.500 USD con 2.000 réplicas (claim C003). El bound «p < 0,001» es consistente en magnitud con el valor tabulado (0,00000), pero no coincide con la forma reportada por la evidencia tabulada, y el claim deja pendiente la verificación de que la «corrida vigente» citada corresponde al mismo conjunto de anuncios que el n = 1.248 del contraste (§71.3).

— polarity: negative · confidence: medium · related: [[#C001]], [[#C002]], [[#C003]]
