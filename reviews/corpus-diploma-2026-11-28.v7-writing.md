---
type: audit-artifact
phase: v7-writing
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T23:10:00-05:00
audited_document: .playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
level: diploma
---

# V7 — Writing and AI patterns (findings)

Corpus: 10 bloques `# ARCHIVO:` unificados, 2.584 líneas (referencias `L…`). Se describe la prosa y su densidad de patrones; no se emite juicio de autoría. La dimensión de densidad es universal (sin calibración por nivel); el umbral de licenciatura se aplica solo a la declaración de IA, según lo pedido. Se distingue el registro de bitácora (§14–68 del informe), el registro narrativo (storytelling) y el registro de referencia técnica (modelos, arquitectura, automatización).

### F-V7-001 — Romero Don't 2: la negación fórmula «no X, sino Y» se concentra en el storytelling

En el bloque del storytelling (L1777–2052) hay 14 «no es», 4 «sino», 2 «no solo» y 6 «ya no»; en el corpus completo, 25 «no es» y 5 «no solo». Una parte hace trabajo real: L1831 «el tipo de cambio oficial no es el que se usa en la calle: la referencia real es la tasa informal», L1855 y L1873 usan «ya no» para registrar una revisión epistemica genuina (la prima premium y la curva única dejaron de sostenerse). Otra parte es decorativa y se repetiría sin pérdida de información: L1799 «la distancia no es el problema; la imprevisibilidad lo es», L1819 «no es una decisión simple. Es una decisión financiera», L1873 «el dato más fuerte ya no es una curva única, sino una división», L1906 «la energía no es un dato menor: es parte del costo de propiedad», L1927 «El mapa no es un adorno: es la vista desde la que se decide…», L1953 «es el destino, no una promesa ya cumplida». El tic se derrama al registro técnico: L2061 «no "descubren" nada: hacen que los valores sean comparables», L2170 «no es "comprar un motor más rápido", sino cambiar la complejidad», L2262 «la causa del abandono no es calidad, sino tres piezas ausentes», L2384 «es un radar de novedades, no una serie histórica». La lista de prohibiciones de L2140–2144 («No se usa… No se imputan… No se afirma…») sí es delimitación metodológica, no relleno.

— polarity: descriptivo (fricción con la claridad en el registro académico) · confidence: high · related: [[#F-V7-002]], [[#F-V7-005]]

### F-V7-002 — Romero Don't 8: el cierre repite la tesis que el ejemplo ya había mostrado

El storytelling remata cuatro secciones con una glosa explícita: L1877 «Encontramos un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar», L1913 «Cruzar estas cuatro capas convierte un catálogo de anuncios en inteligencia de mercado», L1941 «El diseño está listo para crecer igual que crezcan los datos» y L1959–1963 el bookquote «Empezamos hablando de esperar el ómnibus… ¿Cuánto cuesta realmente moverse en Cuba?». Hay glosas internas del mismo tipo en L1801 («esa fue la ecuación: esperar, adaptarse, llegar tarde»), L1859 («Este proyecto nace para juntarlas»), L1887 («un BMW viejo y un Lada viejo… no cuentan la misma historia») y L1889 («la diferencia termina sintiéndose en la reventa»). El dispositivo es deliberado —§59 (L1410) y §63 (L1444) lo documentan como CTA de retorno y gancho—, por lo que en el storytelling es convención de género; en cambio, migrado al registro técnico (L2138 «y por eso el análisis es honesto», L2262, L2384) funciona como subrayado redundante después de una tabla o una medición ya presentada.

— polarity: descriptivo · confidence: high · related: [[#F-V7-001]], [[#F-V7-007]]

### F-V7-003 — Romero Don't 3: triadas con tercer elemento de cola larga

Apariciones medibles, no dominantes. L1799: «flotas envejecidas, frecuencias irregulares, largas colas y trayectos que se vuelven inciertos cuando escasea el combustible o cuando un vehículo sale del servicio para mantenimiento». L1817: «llegar al trabajo, llevar a los niños a la escuela, trasladar mercancías o aprovechar una oportunidad de negocio sin depender de un horario ajeno». L1845: cuatro distribuidores seguidos de la cláusula «aunque no siempre con direcciones públicas verificables». L1851 encadena oficios y remata con «frente a una moneda que se mueve todos los días». En el registro técnico, L2491: «curl_cffi…, patchright… y FlareSolverr (…) para páginas como Cybo que devuelven 403 o verificación de seguridad»; L2427–2431 y L1937 muestran la misma cola. No se cuentan aquí las enumeraciones legítimas de datos: los siete requerimientos de L839, los nueve bloques de L890–900, las tablas de KPIs y las listas de archivos, que son inventarios y no triadas retóricas.

— polarity: descriptivo · confidence: medium-high · related: [[#F-V7-004]]

### F-V7-004 — Romero Don't 4 / Don't 5: adjetivos sin ancla y abstracciones con aterrizaje desigual

Adjetivos sin ancla numérica: «Datos reales del mercado» (L1783), «márgenes estrechos», «largas colas» (L1799), «proporción incómoda» (L1869), «más visible y cambia más rápido» (L1813), «red desigual» (L1845), «dato más fuerte» (L1873), «parte común del paisaje urbano» (L1807), «prueba sólida» (L2237). El contraste está a un párrafo de distancia: L1803 da «781 millones» y «un 59 % menos», L1853 da «974 autos», «2.174 anuncios» y «21.000 USD»; cuando el adjetivo va acompañado de esas cifras no es un tic. En abstracción (Don't 4), «infraestructura doméstica» (L1785, L1817), «ecosistema» (L1851) e «inteligencia de mercado» (L1913) operan como sustantivos-concepto; los dos primeros se aterrizan de inmediato con ejemplos (llegar al trabajo, taxi, triciclos), pero «inteligencia de mercado» queda suspendida. La etiqueta «Las cuatro fuerzas invisibles» (L1895) es abstracta en el título, pero L1899–1909 la resuelve en divisa, reglas, luz y expectativas. En los documentos técnicos, «análisis» (49 apariciones), «auditoría» (16), «arquitectura» (10), «trazabilidad» (7) y «normalización» (6) son metaconceptos con referente operativo definido; no se trata como trampa de abstracción.

— polarity: descriptivo · confidence: medium · related: [[#F-V7-003]], [[#F-V7-005]]

### F-V7-005 — Pinker/Winston: metaconceptos y aperturas formulaicas en la bitácora §14–68

La bitácora del informe (L783–1490) es prosa de registro casi completamente paralela: 54 aperturas «Se + verbo» en el corpus («Se creó» 7, «Se añadió» 5, «Se documentó» 3, «Se actualizó» 2…) y 61 resúmenes `**EN.**` que duplican en inglés el párrafo español. Cada entrada sigue el patrón *acción → archivo → cifra → EN*. El efecto no es necesariamente opaco —las cifras son concretas—, pero la uniformidad de longitud y de apertura es alta y la repetición bilingüe duplica la carga de lectura. En `MODELOS_Y_FUNCIONES.md` el rótulo «Por qué está respaldado/a» se repite 5 veces como cabecera y en todas las filas de las tablas de L2063–2087; es una estructura didáctica legítima, aunque formulaica. Metadiscurso hay poco y el que hay es funcional: L1865 «Esta sección responde a una pregunta concreta… No explica cómo se obtuvieron los datos; muestra el retrato que dejaron». Shudder quotes escasos y con carga técnica: «anomaly» (L287), «auto cubano» (L1871), «descubren» (L2061), «comprar un motor más rápido» (L2170). Curse of knowledge parcial: el glosario de L1759 define TRMI, KPI, OLS, UTM, E-E-A-T, CDN y long-form, pero llega después de que TRMI y VSN-C aparezcan sin expansión en L23–30; MAE y KW tampoco se expansionan en su primer uso (L1520, L2120).

— polarity: descriptivo · confidence: high · related: [[#F-V7-001]], [[#F-V7-006]]

### F-V7-006 — Winston: títulos instructivos en su mayoría; dos excepciones y un encabezado duplicado

Los títulos del informe y de los documentos de referencia son instructivos («Preparación determinista (sin inferencia)», «Ruta de migración por fases», «Dónde está el espacio»). En el storytelling, «Lo que encontramos» (L1863), «La curva de valor» (L1881), «Las cuatro fuerzas invisibles» (L1895) y «El espejo egipcio» (L1933) son etiquetas metafóricas, pero cada una se abre con una frase de orientación (L1865, L1883, L1897, L1935), así que no quedan vacías. Las frases de apertura de sección y los cierres están presentes de forma sistemática. Los apoyos visuales son autocontenidos («Cuadro 1. KPIs del mercado», L1975) y el texto solo deja referencias discretas, decisión documentada en L1410. Las listas se usan para enumeraciones, contribuciones y alternativas; la tabla de L303–782 es un registro de altas, no prosa, y se excluye del cálculo de densidad. Defecto estructural menor: `## 6. Estado de implementación` aparece dos veces seguidas en L2355 y L2357 de `AUTOMATIZACION.md`. El resumen VSN-C se duplica en español e inglés (L23–30 / L165–172) con los mismos cuatro ítems: es el ángulo repetido de Winston, mitigado por la traducción.

— polarity: descriptivo · confidence: medium-high · related: [[#F-V7-005]]

### F-V7-007 — Declaración de IA: umbral de licenciatura satisfecho, con dos mejoras de visibilidad

Con umbral de licenciatura (declaración *recomendada* si hubo IA), el corpus cumple. §69 (L1496–1500) declara en español e inglés las herramientas (OpenCode/Claude Code con `review`, `deep-research`, `technical-writing`), los usos (investigación, redacción, código, traducción), un ejemplo verificable de contraste (R² 0,277 → 0,274) y la huella en `reviews/` con 13 artefactos. El README refiere la declaración dos veces en párrafos contiguos, con redacción casi idéntica (L1768 «se describe en §69», L1770 «se declara en §69»): redundancia menor. Dos observaciones: (1) el storytelling, que es la sección con `ai-pattern-density: high`, no lleva aviso local ni enlace a §69; un lector que abra solo ese archivo no ve la atribución, y ahí es donde el cross-reference de V9 tendría más sentido; (2) nota colateral fuera del alcance estricto de V7: §71.15 (L1562) y L1552 dicen que la licencia está pendiente, mientras L1768 declara MIT / CC BY 4.0 y el inventario `e3-artifacts.md` registra `LICENSE` en el repositorio. La declaración de IA en sí es suficiente para el nivel; lo que falta es coherencia entre declaraciones y visibilidad local.

— polarity: positivo (umbral cubierto) con observaciones de coherencia · confidence: high · related: [[#F-V7-002]]

## Densidad de patrones de IA por sección

| Sección | Densidad | Notas |
|---|---|---|
| INFORME §1–12, Parte I (L32–158) | low | Enunciados breves y tablas; «análisis» y «verificación» con referente concreto; un «no principalmente del fingerprint» en L155. |
| INFORME §1–12, Parte II (L174–299) | low | Espejo traducido de la Parte I; misma baja densidad. |
| §13 Registro de altas (L303–782) | n/a | Tabla de datos (líneas de `git`), sin prosa que evaluar. |
| §14–33 Bitácora (L783–1041) | medium | Aperturas «Se + verbo», resumen `**EN.**` sistemático, metaconceptos (`pipeline`, `clasificación`, `reanudación`); cero hedging-as-tic. |
| §34–68 Bitácora (L1045–1490) | medium | Misma plantilla; se suman Don't 2 (L1480) y enumeraciones de cola larga; alta repetición de «El detalle está en…». |
| §69–71 Declaración y estándares (L1496–1564) | medium | Zombie nouns (`significancia`, `validación`, `reproducción`, `posicionamiento`, `declaraciones`) y bloques `**EN.**`; la declaración de IA es breve y factual. |
| README (L1621–1772) | low–medium | Listas y tablas limpias; Don't 2 en L1684 («Nunca se usa la tasa oficial»); declaración de IA duplicada en L1768/L1770. |
| Storytelling §1–9 (L1795–1965) | **high** | Don't 2 (14 «no es» + 6 «ya no»), Don't 8 (cuatro cierres con glosa), Don't 3 y Don't 4; adjetivos sin ancla; «En Cuba,» tres veces y «en los últimos años» dos. **Hook para V9: `ai-pattern-density: high` cruzar con §69.** |
| Storytelling, apéndice visual (L1971–2045) | low | Cuadros y gráficos autocontenidos; una nota metodológica sobria en L2035. |
| `MODELOS_Y_FUNCIONES.md` (L2055–2146) | medium | «Por qué está respaldado/a» como rótulo recurrente; Don't 2 en L2061 y L2085–2086; sin hedging-as-tic. |
| `ARQUITECTURA_DATOS.md` (L2153–2224) | medium | Don't 2 en L2170 y L2172; shudder quote; tablas de motores y fases bien ancladas. |
| `ALCANCE_Y_RETENCION.md` (L2231–2282) | medium | «Es un análisis de diseño, no una medición» y «inferencia, no medición» reiterados; adjetivo «sólida» sin ancla en L2237. |
| `AUTOMATIZACION.md` (L2289–2388) | medium | Don't 2 en L2291 y L2384; «Regla de oro»; encabezado §6 duplicado (L2355/L2357). |
| `ESTRUCTURA_ESPACIO.md` + `mapas/README.md` (L2395–2492) | low | Lenguaje llano y cifras; un «quizá» en L2429 y una cola larga en L2491. |
| `Data/referencias.md` (L2498–2584) | low | Lista bibliográfica con marcadores `metadata incomplete`; sin patrones de prosa narrativa. |

**Hook para V9 (cross-reference):** el único bloque con densidad `high` es el storytelling (L1795–1965), y §69 declara IA en redacción con huella en `reviews/`. La declaración satisface el umbral de licenciatura, así que el cruce debe ser descriptivo —densidad de patrones + declaración existente— y señalar únicamente la ausencia de aviso local en el propio storytelling y la redundancia del README, no una suposición de autoría.
