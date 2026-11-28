---
type: audit-artifact
phase: e3-artifacts
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T12:15:00-05:00
repo_url: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba.git
repo_clone_status: success
language: es
---

# Artifact Inventory

Corpus auditado: 10 bloques `# ARCHIVO:` unificados en `.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md` (2.584 líneas). Todas las comprobaciones de existencia se hicieron sobre el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba`. Las referencias `L…` son del texto cacheado.

## Resumen

- La mayoría de los artefactos centrales citados están presentes y son verificables: bases, chunks, scripts, CSV, ONEI, mapas, APK, sitio MkDocs, panel y 5 cuadros + 6 gráficos.
- Los huecos reales son `Data/analisis_rentabilidad/marcas_cuba.md` (L1272), `Auxiliares/.venv` (L90), `revolico-aviso.py` (L970), la copia `itencel.sqlite.bak-20261123` (L1398) y el paquete de auditoría diferido `DICCIONARIO.md` / `LIMITACIONES.md` / `LATEST.json` / `snapshots/` / `lfs_push_ledger.jsonl` (L2329, L2348–2351).
- Hay dos juegos de manifiestos: los de `outputs/` (ignorados, 86–116 B, marcadores) y los de `Data/analisis_rentabilidad/` (versionados, completos); el texto fija 2.174 anuncios mientras `kpis.csv` ya registra 2.177 (L1408, L1653).

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba.git
- **Clone status**: success (checkout local sobre `origin/main`, historial completo)
- **Languages**: Python ~40.610 LOC / 131 archivos versionados (incluye integraciones y repos auxiliares); Markdown ~38.000 LOC / 191; HTML ~21.000 LOC / 108; CSV ~58.965 líneas / 47; Shell 189 LOC / 12 (conteo aproximado: algunos nombres con espacios escapan a `wc`)
- **Commits**: 200
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com>
- **First commit**: 2026-11-17
- **Last commit**: 2026-11-28
- **Default branch**: `main` (existen además `chunked-db`, `chunked-db-v2`, `publicable`, `respaldo-pre-merge-20261119`; §54 declara la rama huérfana para chunks)

### Structure

```tree
.
├── README.md, requirements.txt, mkdocs.yml, LICENSE, INFORME_TECNICO.md/.pdf
├── Data/
│   ├── Revolico/            # revolico.sqlite, pipeline.sqlite, chunks/, pipeline_chunks/, partes/, snapshots/
│   ├── analisis_rentabilidad/
│   │   ├── scripts/         # 01…05 + 03b/03c + run_all.py
│   │   ├── data/            # listings_clean.parquet, compacto/MANIFEST.json
│   │   └── outputs/         # tables/ (21 CSV/TXT), charts/ (6 HTML), manifiestos (ignorados)
│   ├── catalogos_concesionarios/, CRUDO_POR_CATEGORIA/, repos-autos-referencias/
│   ├── fuentes-oficiales/ONEI/ (12 anuarios), mapas/, apklis/, combustible/, analisis/ (legado)
│   ├── _state/, _estado/, auditoria/, dashboard.html
│   └── AUTOMATIZACION.md, ESTRUCTURA_ESPACIO.md, referencias.md
├── Auxiliares/
│   ├── herramientas/        # scrapers, db_chunks.py, dashboard, mkdocs, tests
│   ├── .venv-py/            # entorno en uso (no versionado)
│   └── Repositorios Referencias/  # clones (no versionados)
├── docs/                    # fuentes MkDocs + gráficos + dashboard.html
├── site/                    # generado, ignorado por Git
├── Hombros/, Anexos/, Copias/ (Copias ignorado), reviews/
└── .gitignore, .gitattributes, .playground/ (caché de auditoría)
```

### Entry points

| Path | LOC | Args documented | Notes |
|---|---|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 63 | yes | Comando único y semilla `SEED` (L1552) |
| `Data/analisis_rentabilidad/scripts/01_ingest.py` | 409 | no | Ingesta y reconstrucción desde chunks (L1356) |
| `Data/analisis_rentabilidad/scripts/04_stats.py` | 137 | no | OLS, VIF, Kruskal-Wallis, ablación `hp` (L2093–2120) |
| `Auxiliares/herramientas/db_chunks.py` | 147 | yes | `split\|verify\|assemble` (L1356, L1698–1699) |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | yes | `--solo-si-cambia`; panel de 107 KB (L2317) |
| `Auxiliares/herramientas/actualizar_numeros.py` | 192 | yes | Marcadores `<!-- kpi:* -->`, `--check` (L2321) |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 242 | yes | Copia el panel a `docs/` (L1428) |
| `Auxiliares/herramientas/validar_calidad.py` / `salud.py` | 64 / 98 | no | Cuarentena y `SALUD.md` (L2364–2365) |
| `Data/_state/run_step.sh` | 68 | yes | `flock` + `timeout` + estado atómico (L2325) |

### Tests

- Files: `Auxiliares/herramientas/test_dashboard.py`, `test_parquet_compacto.py`, `test_modelo.py`, `test_smoke_pipeline.py`
- Total LOC: 327
- Framework: scripts (sin `pytest.ini` ni `conftest.py`)
- Tests cover (named): panel autocontenido, Parquet compacto, modelo econométrico, smoke del pipeline; `probar_actualizar_numeros.py` y `scripts/03b_baselines.py` son verificaciones adicionales

### Documentation

| File | LOC |
|---|---|
| README.md | ~116 |
| INFORME_TECNICO.md | ~2.600 |
| docs/ (.md) | ~2.600 |
| Data/analisis_rentabilidad/ (.md) | ~1.000 |
| reviews/ | ~28.500 (auditorías previas y planes) |

### Environment

- requirements.txt: present, 356 B (dependencias fijadas a serie menor, L1552)
- pyproject.toml: absent
- environment.yml: absent
- Dockerfile: absent
- Other: `mkdocs.yml` (1.700 B), `.gitattributes` (LFS para SQLite y `.bin`), `.gitignore` (excluye `outputs/`, `site/`, `Data/_estado/`, `Data/Revolico/*.sqlite`, `Copias/`), `Auxiliares/.venv-py/` presente; `Auxiliares/.venv` **ausente** (el §67 declara retirado el entorno antiguo). `estado.duckdb` inexistente por `SIGILL` (L2224).

### Heavy artifacts in repo

| Path | Size | Type |
|---|---|---|
| `Data/Revolico/revolico.sqlite` | 881.975.296 B (~841 MiB) | sqlite, no versionado; reconstruible desde chunks |
| `Data/Revolico/pipeline.sqlite` | 803.872.768 B (~766 MiB) | sqlite, no versionado |
| `Data/Revolico/partes/` | 795.373.568 B | copia partida anterior, no versionada |
| `Data/Revolico/chunks/` | ~811 MB | 82 × `.bin` de 10 MiB + `MANIFEST.json` |
| `Data/Revolico/pipeline_chunks/` | ~518 MB | 52 × `.bin` + `MANIFEST.json` |
| `Data/analisis_rentabilidad/data/compacto/` | ~27,5 MB declarados | Parquet zstd + `MANIFEST.json` |
| `Data/repos-autos-referencias/referencias_autos.sqlite` | 3,4 MB | sqlite con 25 tablas |
| `Data/apklis/` | 35,6 MB | 3 APK + decompilado |
| `Data/dashboard.html` / `docs/dashboard.html` | 109.887 B c/u | html autocontenido (doc: 107 KB, L2317) |
| `Data/mapas/mapa_ofline.html` | 4,86 MB | html con Plotly embebido |
| `INFORME_TECNICO.pdf` | 1.005.331 B | pdf |

## Datasets

| Name | Source | ID | Publicly accessible | Notes |
|---|---|---|---|---|
| Revolico | scraping propio | `Data/Revolico/revolico.sqlite` | unknown | 10.379 anuncios / 974 autos (L1630); 82 chunks verificados |
| Marketplaces (8 sitios) | Autocubana, iTENCEL, etc. | `Data/catalogos_concesionarios/marketplaces/*.sqlite` | unknown | 2.232 anuncios citados; `kpis.csv` vigente: 2.177 limpios |
| Concesionarios (11) | sitios oficiales | `Data/catalogos_concesionarios/` | unknown | 256 vehículos (L1679) |
| ONEI 2014–2025 | ONEI | `Data/fuentes-oficiales/ONEI/` | yes | 12 anuarios, `series_oficiales.csv`, `ANALISIS_DATO.md` |
| TRMI elTOQUE | elTOQUE | `Anexos/Investigacion Cambios/trmi_USD.csv` | unknown | 111 KB; convención fija 930 CUP/USD en `config.py` |
| `price_history` / Parquet compacto | propio | `Data/analisis_rentabilidad/data/compacto/` | unknown | 716 precios según L2160 |
| Referencias externas | repos de terceros | `Data/repos-autos-referencias/referencias_autos.sqlite` | unknown | 25 tablas; encuesta de 33 respuestas y 68 entrevistas |
| Mapa unificado | OSM, Kargalaya, webs | `Data/mapas/mapa_elementos.sqlite` | unknown | 131 gasolineras, 12 carga, 25 concesionarios, 22 talleres |
| Circuitos eléctricos | Telegram público + APK | `Data/mapas/circuitos_estado.sqlite`, `Data/mapas/circuitos/` | unknown | 3 JSON de geometría; 40 mensajes / 35 circuitos en primera corrida |

## Tables

### Cuadro 1 — KPIs del mercado
- **Section**: `PRESENTACION_STORYTELLING.md`, «Anexo: cuadros y gráficos» (L1971)
- **Lines**: 1975–1990
- **Columns**: Métrica, Valor
- **Rows**: 11
- **Claims supported** (preliminary): 2.174 anuncios, 1.483 locales, 691 importación, mediana 21.000 USD (respaldo `outputs/tables/kpis.csv`, 285 B)

### Cuadro 2 — Mercado local e importación
- **Section**: ídem (L1991)
- **Lines**: 1993–1998
- **Columns**: Canal, Tipo, Anuncios, Mediana USD, Media USD
- **Rows**: 3
- **Claims supported** (preliminary): mediana importación 26.000 USD vs local usado 21.000 USD (`kpis_canal.csv`)

### Cuadro 3 — Pasajeros transportados (ONEI, millones)
- **Section**: ídem (L1999)
- **Lines**: 2001–2010
- **Columns**: Año, Total, En ómnibus
- **Rows**: 8 (2014–2025)
- **Claims supported** (preliminary): 781,1 M en 2025, −59 % frente a 2019 (`series_oficiales.csv`)

### Cuadro 4 — Seguridad vial (ONEI)
- **Section**: ídem (L2012)
- **Lines**: 2014–2020
- **Columns**: Año, Accidentes, Fallecidos, Lesionados
- **Rows**: 5 (2021–2025)
- **Claims supported** (preliminary): 7.552 accidentes y 751 fallecidos en 2025 (`series_oficiales.csv`)

### Cuadro 5 — Modelo de depreciación (coeficientes vigentes)
- **Section**: ídem (L2022)
- **Lines**: 2024–2035
- **Columns**: Término, Coeficiente, p_valor
- **Rows**: 8
- **Claims supported** (preliminary): «Ningún coeficiente resulta estadísticamente significativo» (`modelo_depreciacion.csv`, `modelo_resumen.txt`)

### Tablas sin numerar citadas en el corpus

| § / archivo | Líneas | Contenido |
|---|---|---|
| `INFORME_TECNICO` §2 / §9 | 42–52, 114–127 | fases y 11 tiendas con filas |
| `INFORME_TECNICO` §7 / §13 | 98–103, 309–782 | búsquedas y registro de altas (centenares de filas) |
| `INFORME_TECNICO` §14 / §34 / §71.1 | 789–792, 1072–1083, 1518–1526 | sincronía, línea base egipcia, baselines |
| `ARQUITECTURA_DATOS` §2 / §4 | 2176–2185, 2205–2212 | 7 motores y 6 fases de migración |
| `AUTOMATIZACION` §2 / §6b | 2299–2311, 2377–2384 | 11 jobs y ancho de banda |
| `ALCANCE_Y_RETENCION` §2 | 2253–2260 | 6 hitos de retención |
| `Data/mapas/README` | 2462–2488 | capas y scripts del mapa |

Backing CSV/TXT: 21 archivos en `Data/analisis_rentabilidad/outputs/tables/`; los citados por nombre existen en disco (`kpis.csv`, `kpis_canal.csv`, `baselines.csv`, `modelo_muestra.csv`, `comparaciones.csv`, `modelo_resumen.txt`, `modelo_depreciacion.csv`, `rechazos.csv`, `descartes_marketplaces.csv`, `importacion_por_marca.csv`, `benchmark_result.csv`). Sin embargo `outputs/` está ignorado por Git (`.gitignore:45`). Los valores vigentes ya no coinciden con el texto congelado: `kpis.csv` = 2.177 anuncios / 1.486 locales / 1.465 usados, `baselines.csv` = MAE 18.166,45 y 16.584,64 USD, `comparaciones.csv` H = 43,964.

## Figures

### Gráfico 1 — Distribución de precios
- **Section**: Storytelling, «Gráficos» (L2039)
- **Rendered in document**: no — solo enlace a `outputs/charts/01_precios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): distribución de precios (§3)

### Gráfico 2 — Distribución por año
- **Section**: ídem (L2040)
- **Rendered in document**: no — enlace a `outputs/charts/02_anios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): composición por año

### Gráfico 3 — Top marcas
- **Section**: ídem (L2041)
- **Rendered in document**: no — enlace a `outputs/charts/03_marcas.html`
- **Type**: bar chart HTML/Plotly
- **Claims supported** (preliminary): 50 marcas distintas

### Gráfico 4 — Precio por tier
- **Section**: ídem (L2042)
- **Rendered in document**: no — enlace a `outputs/charts/04_tiers.html`
- **Type**: box plot HTML/Plotly
- **Claims supported** (preliminary): Kruskal-Wallis por `brand_tier` (L1418)

### Gráfico 5 — Precio vs km
- **Section**: ídem (L2043)
- **Rendered in document**: no — enlace a `outputs/charts/05_km_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): dispersión precio/kilometraje

### Gráfico 6 — Precio vs antigüedad
- **Section**: ídem (L2044)
- **Rendered in document**: no — enlace a `outputs/charts/06_edad_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): curva de valor / depreciación

Los 6 HTML existen en `Data/analisis_rentabilidad/outputs/charts/` (8,2–52 KB), en `docs/graficos/` y en `site/graficos/`; el corpus los anuncia como «apoyos» (L1973) pero no los incrusta. El panel autocontenido vigente es `Data/dashboard.html` (109.887 B), copiado a `docs/dashboard.html` (L1428, L2317).

## Missing artifacts

### Lista de marcas con evidencia
- **Mentioned in document**: §48 (L1272): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`».
- **Found in repo**: no
- **Observation**: no existe `marcas_cuba.md` en ningún directorio del checkout. La segmentación premium/no premium sí está en el cuerpo del informe (L1269–1272) y las marcas y tiers en `config.py`, pero el archivo de respaldo con evidencia y conteos citado está ausente.

### Entorno Python antiguo
- **Mentioned in document**: §6 (L90, L232): «Se creó `Auxiliares/.venv` con patchright 1.64.4…».
- **Found in repo**: no
- **Observation**: solo permanece `Auxiliares/.venv-py/` (el que usan los comandos vigentes). El §67 (L1480) declara retirado «el entorno de Python antiguo e inservible (1,7 GB)», por lo que la ruta citada en las secciones de infraestructura describe un estado superado.

### Aviso periódico de Revolico
- **Mentioned in document**: §27 (L970): «`revolico-aviso.timer` avisa cada 10 minutos mediante `revolico-aviso.py`…».
- **Found in repo**: no
- **Observation**: no hay `revolico-aviso.py` en el checkout ni unidad `revolico-aviso.*` en `~/.config/systemd/user/`. Sí están `revolico-revisar`/`precio-revolico` y `Data/Revolico/progreso.md` (L971), generado ahora por `reporte_progreso.py`.

### Copia de seguridad de iTENCEL
- **Mentioned in document**: §58 (L1398): «se hizo copia de seguridad de `itencel.sqlite` antes de escribir (`itencel.sqlite.bak-20261123`)».
- **Found in repo**: no
- **Observation**: la BD `Data/catalogos_concesionarios/marketplaces/itencel.sqlite` existe, pero el `.bak-20261123` no; el §67 (L1480) registra que la copia se quitó en la optimización de espacio. El hecho «se hizo copia» queda documentado, pero el artefacto ya no es inspeccionable.

### Paquete de auditoría a dos años (diferido)
- **Mentioned in document**: `AUTOMATIZACION` §5 (L2348–2351): «Un snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`… `DICCIONARIO.md` y `LIMITACIONES.md`… `_state/lfs_push_ledger.jsonl`».
- **Found in repo**: no
- **Observation**: no existen `Data/analisis_rentabilidad/snapshots/`, `LATEST.json`, `DICCIONARIO.md`, `LIMITACIONES.md` ni `Data/_state/lfs_push_ledger.jsonl`. El propio §6 (L2369) declara el ledger pendiente, pero el §5 los presenta como ya guardados. Lo que sí existe es `Data/_state/watermarks.json` (736 B, con hashes y marcas de tiempo), los manifiestos de chunks y `Data/auditoria/SALUD.md`.

### Manifiestos duplicados con distinto contenido
- **Mentioned in document**: §5 (L2345–2347): `manifiesto_ejecucion.jsonl`, `VERSIONES.json`, `benchmark_result.csv`.
- **Found in repo**: sí, en dos ubicaciones
- **Observation**: `Data/analisis_rentabilidad/outputs/` contiene versiones de 86–116 B (sin commit, SHA de scripts ni métricas de calidad; ignoradas por Git), mientras `Data/analisis_rentabilidad/` contiene `VERSIONES.json` (1.033 B, con commit, `config_sha256` y hashes de fuentes) y `manifiesto_ejecucion.jsonl` (2.010 B, con SHA por salida) versionados. `benchmark_result.csv` solo existe en `outputs/` y es un marcador de una fila. Un lector que siga las rutas del documento encuentra primero las copias incompletas.

### Skills de redacción declaradas
- **Mentioned in document**: §55 (L1370): «Las skills `technical-writing`, `readme-writing`, `diataxis-docs`, `marketing-copy` y `pptx` quedaron instaladas y activas».
- **Found in repo**: no
- **Observation**: no aparecen en `~/Utilidades/ai-skills/skills/` (solo `distill`, `ingest`, `pull`, `review`, `sota`) ni en los directorios de skills de OpenCode. El resultado de su uso (README, storytelling, sitio) sí está en disco; las propias skills no son artefactos verificables en este checkout.

### Expediente de auditoría previo («13 artefactos»)
- **Mentioned in document**: §69 (L1498–1500): «El registro de la tercera pasada está en `reviews/informe-tecnico-2026-11-27-iter3.{md,forensic.md}` y sus 13 artefactos».
- **Found in repo**: sí (recuento superior)
- **Observation**: ambos archivos existen (43.363 B y 208.807 B) y hay 15 ficheros `.md` con el prefijo `informe-tecnico-2026-11-27-iter3` (informe, forense, plan, E1–E3 y V1–V9). El subconjunto informe + forense + E1/E2 + V1–V9 suma 13; el plan y E3 elevan el total a 15.

### Unidades systemd (fuera del checkout)
- **Mentioned in document**: §65–§66 (L1462, L1470, L2302, L2367).
- **Found in repo**: no aplica; fuera del checkout
- **Observation**: en `~/.config/systemd/user/` están los cinco timers `precio-{circuitos,calidad,salud,analisis,sitio}` y `precio-revolico`, activos según `systemctl --user list-timers`; también hay unidades `precio-push-*`, en tensión con «ningún job de recolección hace `git push`» (L2295). No hay `revolico-aviso.timer`.

## Code-to-document mapping (when discernible)

| Document component | Repo location |
|---|---|
| Informe técnico (10 bloques) | `INFORME_TECNICO.md`, `INFORME_TECNICO.pdf` |
| README / quickstart | `README.md`, `requirements.txt` |
| Esquema y pipeline de Revolico | `Auxiliares/herramientas/scrape_revolico_pipeline.py`, `limpiar_revolico.py`, `db_chunks.py` |
| Chunks y reconstrucción | `Data/Revolico/chunks/MANIFEST.json`, `pipeline_chunks/MANIFEST.json` |
| Análisis, KPIs y modelos | `Data/analisis_rentabilidad/scripts/*.py`, `outputs/tables/`, `MODELOS_Y_FUNCIONES.md` |
| Storytelling y cuadros/gráficos | `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `outputs/charts/01…06_*.html` |
| Panel autocontenido y sitio | `Data/dashboard.html`, `docs/dashboard.html`, `mkdocs.yml`, `site/` |
| Marcadores KPI | `Auxiliares/herramientas/actualizar_numeros.py`, `outputs/tables/kpis.csv` |
| ONEI y series oficiales | `Data/fuentes-oficiales/ONEI/`, `series_oficiales.csv`, `ANALISIS_DATO.md` |
| Mapa, talleres y circuitos | `Data/mapas/mapa_elementos.sqlite`, `mapa_ofline.html`, `circuitos_estado.sqlite` |
| APK de Circuitos Habana | `Data/apklis/circuitos_habana.apk`, `analisis_circuitos_habana.md` |
| Referencias numeradas (41) | `Data/referencias.md`, `reviews/informe-tecnico-2026-11-27.e2-literature.md` |
| Auditoría de fuentes y novedades | `Data/auditoria-fuentes-2026-11-23.md`, `Data/novedades-fuentes-2026-11-23.md` |
| Lista de marcas con evidencia | not located (`marcas_cuba.md` ausente) |
| Copia de seguridad de iTENCEL | not located (`.bak-20261123` ausente) |
| DICCIONARIO / LIMITACIONES / LATEST | not located (diseño pendiente, L2348–2351) |
