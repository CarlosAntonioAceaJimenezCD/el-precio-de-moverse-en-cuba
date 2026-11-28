---
type: audit-artifact
phase: v7-writing
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T15:13:00-04:00
audited_document: .playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

# V7 — Writing and AI patterns (findings)

Corpus de 2.612 líneas, 10 bloques `# ARCHIVO:` unificados. Se describen la prosa y su densidad de patrones; no se emite juicio de autoría. La densidad es universal (sin calibración por nivel); el umbral de licenciatura se aplica solo a la declaración de IA, según lo pedido. Se separan tres registros: bitácora (§14–68 del informe), narrativa (storytelling) y referencia técnica (modelos, arquitectura, automatización). Las cotas `L…` se refieren a las líneas del documento auditado.

### F-V7-001 — Romero Don't 2: la negación fórmula «no X, sino Y» se concentra en el storytelling y se filtra al registro técnico

En el storytelling (L1789–1981) se cuentan 13 «no es», 1 «no es solo», 4 «sino», 2 «no solo» y 6 «ya no»; en el corpus completo, 24 «no es», 6 «sino», 5 «no solo» y 12 «ya no». Una parte hace trabajo: L1843 «El tipo de cambio oficial no es el que se usa en la calle: la referencia real es la tasa informal»; L1867 «La edad ya no explica el precio por sí sola» y L1903 «esa prima premium dejó de ser significativa» registran una revisión epistémica genuina; L2155–2160 («No se usa… No se imputan… No se afirma…») delimitan método. Otra parte es decorativa y se repetiría sin pérdida de información: L1797 «moverse no se decide por un precio: se decide por cuánto costará mañana», L1811 «la distancia no es el problema; la imprevisibilidad lo es», L1831 «no es una decisión simple. Es una decisión financiera», L1837 «la pregunta no es ¿Cuál es el precio?, sino ¿cuánto costará?», L1887 «El dato más fuerte ya no es una curva única, sino una división», L1923 «El precio no solo refleja costos: también refleja lo que la gente espera», L1941 «El mapa no es un adorno: es la vista desde la que se decide…», L1967 «el destino, no una promesa ya cumplida». El tic pasa al registro técnico en L2077 «Estas funciones no "descubren" nada: hacen que los valores sean comparables», L2188 «no es "comprar un motor más rápido", sino cambiar la complejidad», L2282 «La causa del abandono no es calidad, sino tres piezas ausentes» y L2410 «es un radar de novedades, no una serie histórica». Complican el efecto cuatro shudder quotes sobre términos llanos: «auto cubano» (L1885), «descubren» (L2077), «comprar un motor más rápido» (L2188) y «anomaly» (L152–153, L294–295).

— polarity: neutral · confidence: high · related: [[#F-V7-002]], [[#F-V7-006]]

### F-V7-002 — Romero Don't 3: triadas con tercer elemento de cola larga en la narrativa, con enumeraciones legítimas al lado

Las triadas y listas de cuatro con cola desproporcionada se concentran en L1789–1981. Casos de tercer elemento marcadamente más largo o abstracto: L1797 «el combustible cambia con la divisa, el ómnibus ya no llega como antes y el carro propio se volvió infraestructura doméstica»; L1811 «flotas envejecidas, frecuencias irregulares, largas colas y trayectos que se vuelven inciertos cuando escasea el combustible o cuando un vehículo sale del servicio para mantenimiento» (cuatro ítems, el último con subordinación); L1829 «llegar al trabajo, llevar a los niños a la escuela, trasladar mercancías o aprovechar una oportunidad de negocio sin depender de un horario ajeno»; L1859 «es conseguir la pieza, esperar la importación y aceptar que, mientras tanto, el vehículo se queda inmovilizado» (cola larga + Don't 2 en la misma oración); L1897 «con cada año, con cada kilómetro y con cada vez que aparece en un anuncio con la documentación incompleta»; L1949 «23.500 anuncios, historial mensual de precios, econometría, SQL, Tableau y Power BI»; L1951 «ingesta incremental, limpieza y features, análisis exploratorio, modelo econométrico con tests, benchmarks e infravalorados, salidas versionables»; L1975 «una familia, un negocio, una decisión de inversión y una pregunta que merece una respuesta con datos». En el registro técnico el mismo patrón aparece en L2190 «particionar, guardar un watermark, pre-agregar KPIs por mes y compactar archivos» y L2517 «`curl_cffi`…, **`patchright`** (navegador real con fingerprint de Chrome) y **FlareSolverr** (…) para páginas como Cybo que devuelven 403 o verificación de seguridad». Hay triadas equilibradas que sí sostienen ritmo y no caen bajo el tic: L1823 «el trayecto corto, el viaje largo y el servicio nocturno», L1843 «en USD, en EUR o en CUP», L1867 «de dónde viene el auto, en qué moneda se paga y en qué estado llega», L1941 «comprar, vender o invertir». Se excluyen del conteo las enumeraciones de datos —los ocho pasos de L875–882, los nueve bloques de L899–907, la tabla de requerimientos de L831–844, los KPIs y los inventarios de archivos—: son listas funcionales, no triadas retóricas.

— polarity: neutral · confidence: high · related: [[#F-V7-001]], [[#F-V7-003]]

### F-V7-003 — Romero Don't 4 / Don't 5: abstracciones y adjetivos sin ancla numérica, con aterrizaje desigual

Sustantivos-concepto: «infraestructura doméstica» (L1797, L1829), «ecosistema» (L1863), «inteligencia de mercado» (L1927), «observatorio del mercado automotor cubano» (L1967), más los títulos «La curva de valor» (L1895) y «Las cuatro fuerzas invisibles» (L1909). El aterrizaje es desigual: «infraestructura doméstica» se resuelve en la misma frase con «llegar al trabajo, llevar a los niños a la escuela…» (L1829); «Las cuatro fuerzas invisibles» se despliega de inmediato en divisa, reglas, luz y expectativas (L1913–1923); en cambio «inteligencia de mercado» (L1927) queda suspendida como etiqueta tras las cuatro capas. Adjetivos sin ancla directa: «márgenes estrechos», «frecuencias irregulares», «largas colas» (L1811), «más visible y cambia más rápido» (L1825), «parte común del paisaje urbano» (L1819), «red desigual» (L1857), «proporción incómoda» (L1883), «dato más fuerte» (L1887), «prueba sólida» (L2255). La cifra suele estar a un párrafo: L1815 da «781 millones» y «un 59 % menos», L1885 da «21.500 USD», «8,1 años», «30.400 km» y «50 marcas», L2255 da «1.014 autos» y «21.500 USD». Los metaconceptos frecuentes —`análisis` 39, `auditoría` 20, `trazabilidad` 7, `normalización` 6, `arquitectura` 4— tienen referente operativo definido en el propio documento; `significancia` (2) y `reproducción` (1) funcionan como rótulos de sección, no como trampas de abstracción.

— polarity: neutral · confidence: medium · related: [[#F-V7-002]], [[#F-V7-005]]

### F-V7-004 — Pinker: hedging-as-tic prácticamente ausente; metadiscurso escaso y funcional

El registro es declarativo: `relativamente`, `podría`, `presumiblemente` y `tal vez` tienen 0 apariciones en el corpus; `quizá` 2 y `algún` 2. La densidad de hedging-as-tic es baja en todas las secciones y el matiz epistémico que existe es sustantivo, no decorativo: L1867 «no encuentra una pendiente anual estadísticamente significativa», L2124 «no permite afirmar una tasa de depreciación anual», L2251 «Es un análisis de diseño, no una medición», L2271 «supuesto… patrones generales de long-form». Metadiscurso hay poco y ligado a la Orientación: L1879 «Esta sección responde a una pregunta concreta… No explica cómo se obtuvieron los datos; muestra el retrato que dejaron», L2073 «se dice qué se calculó, por qué esa forma y qué límite tiene con los datos actuales». Curse of knowledge parcial: el glosario de L1771 define TRMI, VSN-C, WAHA, MTProto, GQL, SHAP, MAE, KPI, OLS, UTM, E-E-A-T, CDN y long-form, pero llega después de que TRMI y VSN-C aparezcan sin expansión en el Resumen (L25–28) y Kruskal-Wallis y Welch operen sin glosa en el cuerpo (L30, L2134–2142).

— polarity: neutral · confidence: high · related: [[#F-V7-005]], [[#F-V7-007]]

### F-V7-005 — Winston / patrón de IA: plantilla bilingüe y aviso de IA repetido como apertura formulaica

La bitácora (L790–1497) es prosa de registro casi paralela: `Se + verbo` —`Se creó` 6, `Se añadió` 5, `Se documentó` 3, `Se amplió` 3— y 61 resúmenes `**EN.**` que duplican en inglés el párrafo español. Cada entrada sigue *acción → archivo → cifra → EN*; la longitud y la apertura son uniformes, aunque las cifras son concretas. En esta pasada se añade un patrón nuevo respecto de la pasada 1: la frase «El uso de IA en redacción, código y auditoría se declara en §69 del `INFORME_TECNICO.md`» (variantes: «El uso de herramientas de IA en la redacción y el análisis…») aparece diez veces como apertura de bloque —L1780, L1782, L1869, L2069, L2169, L2267, L2309, L2417, L2477 y L2524—. En el README, L1780 y L1782 son párrafos contiguos con redacción casi idéntica («se describe en §69» / «se declara en §69»). Es un opener formulaico más que una atribución por sección. Otros defectos estructurales menores: `## 6. Estado de implementación` se repite en L2377 y L2379, y el resumen VSN-C se duplica en español e inglés (L23–30 / L172–179), el ángulo repetido de Winston, mitigado por la traducción. Los títulos instructivos predominan; las etiquetas metafóricas del storytelling se abren con una frase de orientación (L1879, L1881, L1897) y los apoyos visuales son autocontenidos (L1989, L2013).

— polarity: neutral · confidence: high · related: [[#F-V7-004]], [[#F-V7-007]]

### F-V7-006 — Romero Don't 8: glosas de cierre que repiten lo que el ejemplo ya había mostrado

El storytelling remata cuatro secciones con una glosa explícita: L1891 «Encontramos un mercado pequeño, sí, pero con suficiente estructura para dejar de improvisar», L1927 «Cruzar estas cuatro capas convierte un catálogo de anuncios en inteligencia de mercado», L1955 «El diseño está listo para crecer igual que crezcan los datos» y L1973–1977 el cierre en bookquote «Empezamos hablando de esperar el ómnibus… ¿Cuánto cuesta realmente moverse en Cuba?». Glosas internas del mismo tipo: L1813 «esa fue la ecuación: esperar, adaptarse, llegar tarde», L1873 «Este proyecto nace para juntarlas», L1903 «la diferencia termina sintiéndose en la reventa». El dispositivo es convención de género y está documentado como CTA y gancho (L1417, L1451); en cambio, migrado al registro técnico —L2154 «(y por eso el análisis es honesto)», L2269 «inferencia, no medición» reiterando L2251, L2375 «Regla de oro», L2410 «Eso, escrito aquí, es parte de que el proyecto sea confiable en 2028»— funciona como subrayado después de una tabla o una medición que ya había hecho el trabajo.

— polarity: neutral · confidence: medium · related: [[#F-V7-001]], [[#F-V7-005]]

### F-V7-007 — Declaración de IA: umbral de licenciatura cubierto, con visibilidad local resuelta en esta pasada

El criterio `V9.ai_use_declaration.diploma` se lee: «Declaration of generative-AI use in research and writing recommended if any AI tools were used» —recomendada, no exigida—. §69 (L1503–1507) declara en español e inglés las herramientas (OpenCode/Claude Code con las skills `review`, `deep-research`, `technical-writing`), las fases (investigación, redacción, código, traducción), el protocolo de supervisión (cada cifra contrastada contra CSV versionados y pruebas automatizadas; huella en `reviews/`, `manifiesto_ejecucion.jsonl` y `VERSIONES.json`), un ejemplo verificable (R² citado como 0,277 y corregido a 0,274) y la ubicación de la auditoría (`reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` y 13 artefactos). Con eso cubre el umbral de licenciatura y también los tres campos que el umbral de master exige (herramientas, fases y supervisión); no identifica secciones con asistencia significativa, que es el requisito de doctorado. Respecto de la pasada 1 queda cerrada la observación de visibilidad: el storytelling lleva ahora el aviso local en L1869 y los anexos lo repiten en L2069, L2169, L2267, L2309, L2417, L2477 y L2524. Lo que queda es la reiteración formulaica descrita en F-V7-005 y la ausencia de atribución por sección, no una laguna de declaración. El hook para V9 se mantiene en términos descriptivos: el único bloque con densidad `high` es el storytelling y la declaración existe y es visible en el corpus.

— polarity: positive · confidence: high · related: [[#F-V7-005]], [[#F-V7-006]] · criteria: V9.ai_use_declaration.diploma

## Densidad de patrones de IA por sección

| Sección | Densidad | Notas |
|---|---|---|
| INFORME §1–12, Parte I (L23–164) | low | Enunciados breves y tablas; `análisis` y `verificación` con referente concreto; un «no principalmente del fingerprint» en L162. |
| INFORME §1–12, Parte II (L172–306) | low | Espejo traducido de la Parte I; misma baja densidad. |
| §13 Registro de altas (L310–788) | n/a | Tabla de datos (líneas de `git` y LFS), sin prosa que evaluar. |
| §14–33 Bitácora (L790–1048) | medium | Aperturas `Se + verbo`, resumen `**EN.**` sistemático, metaconceptos (`pipeline`, `clasificación`, `reanudación`); hedging 0. |
| §34–68 Bitácora (L1052–1497) | medium | Misma plantilla; se suman Don't 2 en L1480, listas de cola larga y «El detalle está en…». |
| §69–71 Declaración y estándares (L1503–1620) | medium | Zombie nouns (`significancia`, `validación`, `reproducción`, `declaraciones`) y bloques `**EN.**`; la declaración de IA es breve y factual. |
| README (L1631–1784) | low–medium | Listas y tablas limpias; Don't 2 en L1696; aviso de IA duplicado en párrafos contiguos (L1780/L1782). |
| Storytelling §1–9 (L1789–1981) | **high** | Don't 2 (13 «no es» + 6 «ya no» + 4 «sino»), Don't 8 (cuatro cierres con glosa), Don't 3 y Don't 4; adjetivos sin ancla; «En Cuba» 3 veces. **Hook para V9: `ai-pattern-density: high` vs. §69.** |
| Storytelling, apéndice visual (L1985–2064) | low | Cuadros y gráficos autocontenidos; nota metodológica sobria en L2049. |
| `MODELOS_Y_FUNCIONES.md` (L2067–2162) | medium | «Por qué está respaldado/a» como rótulo recurrente; Don't 2 en L2077 y L2154–2160; hedging 0. |
| `ARQUITECTURA_DATOS.md` (L2167–2242) | medium | Don't 2 en L2188; shudder quote; tablas de motores y fases bien ancladas. |
| `ALCANCE_Y_RETENCION.md` (L2247–2302) | medium | «análisis de diseño, no una medición» e «inferencia, no medición» reiterados; adjetivo «sólida» sin ancla en L2255. |
| `AUTOMATIZACION.md` (L2307–2410) | medium | Don't 2 en L2282 y L2410; «Regla de oro»; encabezado §6 duplicado (L2377/L2379). |
| `ESTRUCTURA_ESPACIO.md` + `mapas/README.md` (L2415–2517) | low | Lenguaje llano y cifras; un «quizá» en L2453 y una cola larga en L2517. |
| `Data/referencias.md` (L2522–2612) | low | Lista bibliográfica con marcadores `metadata incomplete`; sin prosa narrativa. |

**Hook para V9 (cross-reference):** el storytelling (L1789–1981) es el único bloque con `ai-pattern-density: high`. §69 declara IA en redacción, con herramientas, fases y protocolo de verificación, y esa declaración se hace visible dentro del propio storytelling (L1869) y de cada anexo. El cruce descriptivo queda reducido a dos observaciones: la densidad alta convive con una declaración suficiente para licenciatura, y el aviso local es una frase repetida diez veces y no una atribución por sección.
