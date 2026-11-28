---
type: audit-artifact
phase: v1-structure
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T15:07:33-04:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
---

# V1 — Structure (findings)

### F-V1-001 — VSN-C completo, H1 falsable con contraste y cuatro contribuciones enumeradas

El bloque `INFORME_TECNICO.md` abre con dos resúmenes etiquetados: «## Resumen (VSN-C)» (L23) y «## Abstract (VSN-C)» (L172), cada uno con las cuatro casas «Visión / Pasos / Novedad / Contribuciones» (L25–L28) y «Vision / Steps / News / Contributions» (L174–L177). La Visión enuncia el problema —«en Cuba, quien busca un auto usado decide con precios pedidos dispersos, sin series históricas y con una tasa informal que cambia cada día» (L25)—, los Pasos enumeran ocho marketplaces, la normalización con TRMI fechada, la estadística descriptiva, el modelo hedónico y los benchmarks (L26), y la Novedad declara que «la procedencia y la normalización se tratan como objeto de auditoría; la pérdida de muestra por variables ausentes se reporta como hallazgo y no se oculta» (L27). Las cifras —8 marketplaces, 13 artefactos— se replican en el resumen inglés (L175, L177).

La proposición «los precios de los tres tiers de marca en el mercado local provienen de la misma distribución» aparece bajo el rótulo «Hipótesis falsable (H1)» (L30) y su espejo «Falsifiable hypothesis (H1)» (L179), con test y resultado declarados: «Se usa Kruskal-Wallis; se rechaza con p < 0,001 en la corrida vigente» (L30). La enunciación acota además el alcance —«Es un contraste no ajustado: antigüedad y kilometraje se examinan por separado en el modelo hedónico» (L30); «This is an unadjusted contrast: age and mileage are examined separately in the hedonic model» (L179)— y el estadístico H = 45,881 se reporta en §71.3 (L1544). La sección «## Contribuciones» (L32–L37) enumera cuatro entregables con rótulos en negrita —«Base compacta reproducible», «Panel interactivo», «Pipeline desatendido», «Expediente de auditoría»— y es el único apartado del corpus titulado con ese rótulo; los mismos cuatro se condensan en la viñeta «Contributions» del abstract (L28, L177).

— polarity: positive · confidence: high · related: [[#F-V1-002]]

### F-V1-002 — Firma a nombre del autor, sin dictamen de tutor ni mapeo de objetivos

El corpus declara diez bloques `# ARCHIVO:` (L8, L1631, L1789, L2067, L2167, L2247, L2307, L2415, L2475, L2522) bajo el encabezado «Revisado como un único documento. Cada bloque indica su archivo de origen» (L1–L3). Ninguno abre con frontmatter YAML ni contiene dedicatoria, agradecimientos u opinión de tutor. El cierre del informe registra «**Firma / Signature:** Carlos Antonio Acea Jimenez.» (L1625), nombre que coincide con el «Autor / Author» de L13 y con «**Última actualización / Last update:** 27/11/2026» (L1626). §71.8 «Declaraciones» (L1616–L1620) consigna consentimiento informado, ausencia de conflicto de intereses, doble uso y licencia MIT para código y CC BY 4.0 para datos derivados, sin dictamen de tutor.

El objetivo de §1 enumera siete dimensiones —«caracterizar estructura, precios, oferta, segmentos, tendencias, asequibilidad y condiciones de rentabilidad» (L41)— sin tabla ni ancla que las mapee a secciones: el marco analítico de §20 (L895–L913) y los resultados de §§22–23, §34, §59–§60 y §71.1–§71.8 no llevan rótulos que las identifiquen como desarrollo de cada dimensión. La sección «Contribuciones» existe solo en la Parte I; la Parte II pasa del «Abstract (VSN-C)» (L172–L177) a «## 1. Objective» (L181) sin apartado propio. La hipótesis enuncia «los tres tiers de marca» (L30, L179), mientras §71.3 reporta que «El contraste incluye la categoría `desconocido` (248 anuncios)» (L1544).

— polarity: neutral · confidence: high · related: [[#F-V1-001]], [[#F-V1-003]]

### F-V1-003 — Serie § resuelta; seis apoyos sin destino y un §71.7 sin el contenido citado

La dimensión V1 es universal, no calibrada por nivel (`evaluator-1-structure.md`, líneas 13–14); el corpus se audita con `level=diploma`. No aparecen marcadores `??`, `Tabla ??`, `Figura ??` ni `\ref{}`. La serie `§N` resuelve contra encabezados existentes: la nota de L63 remite a «§34» (L1052) y «§59–§60» (L1413, L1423), L1121 a «§41» (L1187), L1353 a «§56» (L1385), L1614 a «§17/§19» (L827, L871), «§70» (L1511) y «§71.6» (L1564), y las nueve menciones a «§69» de los bloques y de `Data/referencias.md` remiten a L1503. El recuento bibliográfico coincide en cuatro puntos: «41 referencias» en §70 (L1513), [1]–[41] en la tabla de §71.7 (L1572–L1612), «Referencias y trabajos cercanos (41)» en el README (L1728) y `[1]`–`[41]` en `Data/referencias.md` (L2533–L2612).

Dos anclas no corresponden a su contenido. El README atribuye a «§71.7 del informe» (L1770) la afirmación «la última pasada no hizo búsqueda bibliográfica nueva ni lectura de texto completo»; §71.7 (L1568–L1614) es una tabla de 41 obras y esa frase no figura en él, mientras el diferenciador «de procedencia y normalización, no de algoritmo» que el README adelanta en la misma línea se formula en §71.6 (L1566). El README declara además `INFORME_TECNICO.md (secciones 1–71.15)` (L1773), pero la numeración de §71 se detiene en 71.8 «Declaraciones» (L1616): no existen 71.9–71.15. La nota de L170 —«la numeración de secciones se reinicia en esta parte; las referencias cruzadas se interpretan dentro de cada parte»— convive con la secuencia continua §13–§71 (L310–L1521) a la que apuntan todas las referencias citadas.

En el storytelling, «[Empieza por el principio](#1-por-qué-moverse-en-cuba-cuesta-más-de-lo-que-parece)» (L1799) coincide con «## 1. Por qué moverse en Cuba cuesta más de lo que parece» (L1807), y «[apéndice visual](#apoyos)» (L1803) con `<a id="apoyos"></a>` (L1983). Las seis líneas «*Apoyo: …*» (L1817, L1871, L1889, L1905, L1925, L1943) contienen nueve enlaces a `apendice.md` —ocho anclas distintas: `cuadro-1` a `cuadro-5`, `grafico-1`, `grafico-2` y `grafico-5`— sin destino entre los diez bloques: los cuadros 1–5 y los gráficos 1–6 están insertos en el propio archivo (L1989–L2058), y `apendice.md` solo existe fuera del texto auditado, en `docs/historia/apendice.md`, reescrito por `Auxiliares/herramientas/generar_sitio_mkdocs.py:24-28,50,59`.

— polarity: negative · confidence: high · related: [[#F-V1-002]]

## Resumen

- VSN-C completo en español e inglés, H1 falsable con Kruskal-Wallis y p < 0,001, y cuatro contribuciones enumeradas en su sección propia.
- La firma nombra al autor declarado, pero ningún bloque trae frontmatter, dedicatoria, agradecimientos ni dictamen de tutor, y las siete dimensiones del objetivo quedan sin mapeo a secciones.
- La serie § resuelve y no hay marcadores `??`, pero seis líneas de apoyo apuntan a un `apendice.md` ajeno al corpus, el README cita un §71.7 que no contiene lo atribuido y declara secciones hasta 71.15 cuando el informe termina en 71.8.
