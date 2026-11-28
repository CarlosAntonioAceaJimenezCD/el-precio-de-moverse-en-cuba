---
type: audit-artifact
phase: v6-reproducibility
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T15:06:31-04:00
audited_document: .playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md
language: es
level: diploma
---

# V6 — Reproducibilidad (nivel diploma)

## Resumen (3 líneas)

- Los cinco criterios `V6.*.diploma` consultados quedan cubiertos: README con quickstart, `requirements.txt` con 12 dependencias fijadas a serie menor, semilla `SEED = 20261127` declarada en el documento y en el código, entry point `run_all.py` con comando único, y datasets nombrados con fuente y licencia.
- Se registran seis hallazgos positivos y siete negativos/neutros; las lagunas se concentran en artefactos citados que no están en el checkout (`Auxiliares/.venv`, paquete de auditoría diferido, `marcas_cuba.md`, `.bak` de iTENCEL, `revolico-aviso.py`, skills de redacción) y en dos desajustes de redacción.
- Ninguna laguna rompe el umbral diploma —que no exige pinning completo, flag determinista, lockfile, tests ni versiones congeladas—; las contradicciones son internas entre secciones del documento o entre documento y disco.

## Hallazgos

### F-V6-001 — README nombra el proyecto y documenta cómo ejecutar el experimento principal

`README.md` (152 líneas) abre con «# El precio de moverse en Cuba» y declara el repositorio en `README.md:5`. La sección «Quickstart» (`README.md:15–33`, reproducida en el corpus cacheado L1647–1665) contiene el comando `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py` y el resultado esperado de la corrida. El criterio `V6.documentation.diploma` se lee: «README naming the project + how to run the main experiment»; ambos elementos están presentes y el segundo es ejecutable desde la raíz del proyecto.

— polarity: positive · confidence: high · related: [[#F-V6-004]] · criteria: V6.documentation.diploma

### F-V6-002 — requirements.txt presente con 12 dependencias fijadas a serie menor

`requirements.txt` (14 líneas; 12 dependencias activas, de `pandas~=2.2.0` a `mkdocs-material~=9.5.0`) existe en la raíz. Su propia cabecera declara «Fijadas a versiones menores (criterio de reproducibilidad de nivel master)». El §71.5 (L1560) afirma «Las dependencias están fijadas a serie menor en `requirements.txt`», coherente con el archivo. `pyproject.toml`, `environment.yml` y `Dockerfile` están ausentes (E3 §Environment), pero el criterio `V6.environment.diploma` exige únicamente «Dependencies file present … even if loosely versioned»: el archivo satisface el nivel y lo supera en granularidad.

— polarity: positive · confidence: high · related: [[#F-V6-007]] · criteria: V6.environment.diploma

### F-V6-003 — Semilla SEED = 20261127 declarada en el documento y en el código, sin divergencia de valor

El §71.5 (L1560) y `AUTOMATIZACION` (L2335) declaran «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga por la variable de entorno `PROYECTO_SEED`». `Data/analisis_rentabilidad/scripts/run_all.py:16–23` contiene exactamente `SEED = 20261127`, `random.seed(SEED)`, `np.random.seed(SEED)` y `ENTORNO["PROYECTO_SEED"] = str(SEED)`; `scripts/03c_comparaciones.py:20,37` lee `os.environ.get("PROYECTO_SEED", "20261127")` para el bootstrap. El criterio `V6.determinism.diploma` pide «Seeds mentioned in document; presence in code optional», de modo que la mención documental basta y la coincidencia con el código refuerza el claim. El alcance de esa propagación se matiza en F-V6-012.

— polarity: positive · confidence: high · related: [[#F-V6-012]] · criteria: V6.determinism.diploma

### F-V6-004 — Entry point único identificable y comando de reproducción documentado

`Data/analisis_rentabilidad/scripts/run_all.py` (63 líneas) orquesta siete etapas (`STEPS`, L28–36) y encadena actualización de marcadores, panel, Parquet compacto y artefactos (L51–59). El quickstart de `README.md:20–23` y el §71.5 (L1560) lo designan como «Comando único: `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`». El criterio `V6.entry_points.diploma` exige «At least one entry-point script identifiable from documentation or filename»; el documento declara además puntos de entrada con argumentos en L1560 (`generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --tablas ...`, `db_chunks.py split|verify|assemble`, `generar_sitio_mkdocs.py`).

— polarity: positive · confidence: high · related: [[#F-V6-001]], [[#F-V6-013]] · criteria: V6.entry_points.diploma

### F-V6-005 — Datasets nombrados con fuente, rutas verificables y licencia declarada

La tabla «Fuentes de datos» de `README.md:54–64` nombra los 8 marketplaces (Autocubana, iTENCEL, Cogetucarro, Cubisima, Timbirichi, Carros.com, Apululu, VentaCuba), los concesionarios, Revolico, las referencias externas y las fuentes oficiales (ONEI, Gaceta Oficial 65/2026, BCC, elTOQUE). E3 §Datasets inventaría 12 entradas con su ruta de acceso. En disco se verifican `Data/analisis_rentabilidad/outputs/tables/kpis.csv`, `.../baselines.csv`, `Data/Revolico/chunks/MANIFEST.json`, `Data/Revolico/pipeline_chunks/MANIFEST.json`, `Data/fuentes-oficiales/ONEI/series_oficiales.csv` y `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`. `LICENSE` (14 líneas) declara MIT para código y CC BY 4.0 para datos derivados, en acuerdo con `README.md:148` y §71.8 (L1618). El criterio `V6.data_availability.diploma` —«Datasets named with source»— queda cubierto. Nota operativa: `outputs/` está excluido en `.gitignore:45`; los CSV se generan en la corrida y no se versionan, pero existen en el checkout auditado.

— polarity: positive · confidence: high · related: [[#F-V6-008]] · criteria: V6.data_availability.diploma

### F-V6-006 — Pruebas presentes aunque el nivel diploma no las exige

E3 §Tests inventaría cuatro ficheros (`Auxiliares/herramientas/test_dashboard.py`, `test_parquet_compacto.py`, `test_modelo.py`, `test_smoke_pipeline.py`; 327 LOC) y el §71.5 (L1560) cita la prueba de humo `python3 Auxiliares/herramientas/test_smoke_pipeline.py`, verificada en disco. El criterio `V6.tests.diploma` dice «Tests not required», por lo que su presencia es un exceso respecto al nivel y no un requisito pendiente. No hay `pytest.ini` ni `conftest.py` (E3), detalle sin efecto en este nivel.

— polarity: positive · confidence: high · related: [[#F-V6-005]] · criteria: V6.tests.diploma

### F-V6-007 — La ruta Auxiliares/.venv citada en infraestructura describe un entorno retirado

El §6 (L90, L97) afirma «Se creó `Auxiliares/.venv` con patchright 1.64.4, PyPasser 1.1.0, Scrapling 0.5.1…». E3 §Environment registra `Auxiliares/.venv` ausente y solo `Auxiliares/.venv-py/` (885 MB); el §67 (L1487) declara retirado «el entorno de Python antiguo e inservible (1,7 GB)». El quickstart vigente (`README.md:20–22`, L1652–1654) usa `.venv-py`, coherente con el disco. La divergencia se limita a la sección de infraestructura histórica: quien siga L90 no encuentra la ruta, y `Data/mapas/README.md` (L2500–2501) todavía muestra comandos con `.venv/bin/python`. El criterio `V6.environment.diploma` sigue satisfecho por `requirements.txt` (F-V6-002).

— polarity: negative · confidence: high · related: [[#F-V6-002]] · criteria: V6.environment.diploma

### F-V6-008 — Paquete de auditoría a dos años presentado como guardado, ausente en el checkout

`AUTOMATIZACION` §5 (L2370, L2373) describe «Un snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`» y «`DICCIONARIO.md` y `LIMITACIONES.md`»; §3 (L2351) menciona el ledger `_state/lfs_push_ledger.jsonl`. E3 §Missing artifacts y la comprobación en disco confirman que no existen `Data/analisis_rentabilidad/snapshots/`, `LATEST.json`, `DICCIONARIO.md`, `LIMITACIONES.md` ni `Data/_state/lfs_push_ledger.jsonl`; el propio §6 (L2391) declara el ledger y la unificación de chunks como pendientes. Sí existen `Data/_state/watermarks.json`, `Data/_estado/alertas.jsonl`, `Data/_estado/salud.json` y los manifiestos de chunks. Para `V6.data_availability.diploma` el nivel solo exige datasets nombrados con fuente, así que la ausencia no rompe el criterio; introduce una contradicción interna entre §5 (hecho) y §6 (pendiente) sobre la disponibilidad de versiones congeladas.

— polarity: negative · confidence: high · related: [[#F-V6-005]] · criteria: V6.data_availability.diploma

### F-V6-009 — Artefactos de apoyo citados que no resuelven a un archivo inspeccionable

§48 (L1279): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`»; el archivo no existe (comprobado en disco) y la segmentación premium/no premium está en el cuerpo (L1276–1277) y en `config.py`. §58 (L1405): «se hizo copia de seguridad de `itencel.sqlite` antes de escribir (`itencel.sqlite.bak-20261123`)»; la BD existe (54 MB, 961 anuncios) pero no el `.bak`, retirado según §67 (L1487). §27 (L977): «`revolico-aviso.timer` avisa cada 10 minutos mediante `revolico-aviso.py`»; ni el script con guion ni la unidad están presentes (existe `Auxiliares/herramientas/aviso_revolico.py`). §55 (L1377) declara instaladas las skills `technical-writing`, `readme-writing`, `diataxis-docs`, `marketing-copy` y `pptx`, no localizables en los directorios de skills. Ninguno es necesario para `V6.entry_points.diploma` —ya cubierto en F-V6-004—, pero los cuatro son nombres citados en el documento sin contraparte verificable en el checkout.

— polarity: negative · confidence: medium · related: [[#F-V6-004]] · criteria: V6.entry_points.diploma

### F-V6-010 — Enlace relativo apendice.md no resuelve desde el Markdown auditado

`PRESENTACION_STORYTELLING.md` (L1817, L1871, L1889, L1905, L1925, L1943) usa referencias del tipo «*[Cuadro 3](apendice.md#cuadro-3)*». E3 §Missing artifacts verifica que el apéndice existe como `docs/historia/apendice.md` (102 líneas, anclas `#cuadro-1`…`#cuadro-5` y `#grafico-1`…`#grafico-6`) y está declarado en `mkdocs.yml:33` y `docs/historia/index.md`, pero no junto al storytelling. El sitio publicado resuelve los enlaces; la fuente Markdown auditada no. Es discrepancia de ubicación, no ausencia del contenido, y no afecta al criterio `V6.documentation.diploma` ya satisfecho por `README.md`.

— polarity: neutral · confidence: high · related: [[#F-V6-001]] · criteria: V6.documentation.diploma

### F-V6-011 — estado.duckdb citado como diseño, coherente con su ausencia

`ARQUITECTURA_DATOS` §3 (L2210) incluye `estado.duckdb` («watermark + kpi_mes + benchmark_result») dentro del bloque «Diseño propuesto», y §6 (L2242) explica que `import duckdb` falla con `SIGILL` en esta CPU, de modo que la Fase 1 se implementa con pyarrow/pandas. E3 confirma que el archivo no existe y lo clasifica como diseño no implementado, no como contradicción. Queda consignado porque un lector que busque la ruta citada en el inventario de archivos no la halla; el nivel diploma no exige declaración de motor ni lockfile.

— polarity: neutral · confidence: high · related: [[#F-V6-002]] · criteria: V6.environment.diploma

### F-V6-012 — La versión inglesa afirma propagación de la semilla a todas las etapas

La versión española del §71.5 (L1560) matiza «solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas»; la versión inglesa (L1562) resume «The seed is declared and propagated to every stage». En el código, `PROYECTO_SEED` se inyecta en el entorno de todas las etapas (`run_all.py:22–23,40`) pero solo `scripts/03c_comparaciones.py:20,37` lo lee; `run_all.py:17–18` fija las semillas globales de `random` y `numpy` en el orquestador. La redacción inglesa describe el alcance de la propagación de forma más amplia que la española y que el código. El valor de la semilla, en cambio, coincide en ambas versiones y con el código (F-V6-003).

— polarity: negative · confidence: high · related: [[#F-V6-003]] · criteria: V6.determinism.diploma

### F-V6-013 — Jobs programados declarados fuera del checkout

Las secciones §64–§66 (L1461, L1469, L2324, L2389) citan timers y jobs de recolección y publicación. E3 observa en `~/.config/systemd/user/` los cinco timers `precio-{circuitos,calidad,salud,analisis,sitio}`, `precio-revolico` y `precio-push-progreso`, activos según `systemctl --user list-timers`, fuera del checkout; también hay unidades `precio-push-*`, en tensión con «ningún job de recolección hace `git push`» (L2317). Las rutas `~/Utilidades/Leyes/gaceta_catalog.json` (L145) y `~/Utilidades/HerramientasScraping/_clone_log.tsv` (L79) sí existen. Para `V6.entry_points.diploma` basta el entry point verificado en F-V6-004; la programación declarada no es inspeccionable desde el repositorio.

— polarity: neutral · confidence: medium · related: [[#F-V6-004]] · criteria: V6.entry_points.diploma
