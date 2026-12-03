---
type: audit-artifact
phase: e3-artifacts
slug: corpus-diploma-2026-12-02-v3
generated_at: 2026-12-02T23:34:00Z
repo_url: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba
repo_clone_status: success
language: es
---

# Artifact Inventory

Inventario E3 del corpus `corpus-diploma-2026-12-02-v3`. Las líneas citadas son las del **documento auditado** (`corpus-diploma-2026-12-02-v3.text.md`, 2.668 líneas), no las del archivo original; cuando se aporta también la ruta original, sus números pueden diferir. No hay paginación explícita en el Markdown: `p. s/n` significa «página no especificada». No se inventan IDs de afirmación; los `Cnnn` en *Claims supported* proceden del extractor E1 existente y son preliminares.

No se clonó nada nuevo: el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba` se inspeccionó sin alterar código ni datos fuente. No se modificaron artefactos fuente; `db_chunks verify` es de solo lectura y `test_smoke_pipeline` solo compila/lee (salvo cachés `__pycache__` ignoradas).

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba
- **Clone status**: success (checkout local existente; no se realizó un clonado nuevo; HEAD `1e17e7e691f19e4b356951b08a8c063fb744ca95`)
- **Languages**: Python: **40.959 LOC** en archivos `.py` versionados (incluye código vendorizado bajo `Auxiliares/herramientas/integraciones/`); Python propio fuera de esa integración vendorizada: **11.306 LOC**; pipeline `Data/analisis_rentabilidad`: **1.038 LOC**. Markdown: **48.835 LOC** versionados (incluye `docs/` generados y copias). HTML: **76.373 LOC** versionados. Otros lenguajes versionados: Shell **336**, SQL **48**, JavaScript **799**, JAVA **1.240**. Conteos obtenidos con `git ls-files`; no se cuentan datos binarios ni `.venv*`, `.playground`, `site`, cachés ni archivos no versionados. No se afirma que el conteo total de Markdown sea código ejecutable.
- **Commits**: 299
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com> (único autor; sin segundo correo; no se infiere un correo personal)
- **First commit**: 2026-11-17
- **Last commit**: 2026-12-02
- **Default branch**: main
- **Git LFS**: activo; `.gitattributes` marca `*.sqlite`, `*.sqlite-wal`, `*.sqlite-shm`, `Data/Revolico/chunks/*.bin` y `Data/Revolico/pipeline_chunks/*.bin`. `git lfs ls-files` devuelve **157** objetos. La BD viva `revolico.sqlite` y `pipeline.sqlite`, sus copias parciales, `outputs/` y `site/` no son versionados por `.gitignore`, aunque puedan existir en disco.

### Structure

```tree
El precio de moverse en Cuba/
├── Anexos/                         # investigación cambios/combustible
├── Auxiliares/
│   ├── .venv-py/                   # entorno local ignorado
│   ├── cache/                      # caché ignorada
│   ├── herramientas/               # scrapers, pipeline, tests, integraciones
│   └── Repositorios Referencias/   # repos externos ignorados
├── Copias/                         # referencias excluidas y no versionadas
├── Data/
│   ├── analisis_rentabilidad/      # config, scripts, SQL, Parquet, outputs, docs
│   ├── catalogos_concesionarios/   # 11 concesionarios + 8 marketplaces
│   ├── fuentes-oficiales/ONEI/     # 12 anuarios y series
│   ├── integraciones/              # Telegram/WhatsApp
│   ├── mapas/                      # SQLite, CSV, HTML offline
│   ├── Revolico/                   # BD viva, chunks LFS, pipeline_chunks
│   └── referencias.md              # 44 referencias
├── docs/                           # MkDocs generado y versionado
├── Hombros/                        # corpus documental externo
├── reviews/                        # auditorías y expedientes
├── site/                           # salida MkDocs ignorada
├── .gitattributes / .gitignore
├── INFORME_TECNICO.md / .pdf
├── LICENSE / README.md / requirements.txt / mkdocs.yml
└── remote origin → repo_url
```

### Entry points

Solo se citan puntos de entrada relevantes; el repositorio contiene muchos scrapers adicionales. `Args documented` significa documentación de CLI en docstring, ayuda `argparse`, README o informe; no implica cobertura semántica de cada flag. `main.py`, `__main__.py`, `run.py`, `experiment*.py`, `Makefile` y `justfile` propios no se detectan en el núcleo; el único `cli.py` detectado es vendorizado (`Auxiliares/herramientas/integraciones/telegram/telegraphite/cli.py`). `scripts/run_all.py` es el punto documentado para el análisis.

| Path | LOC | Args documented | Notes |
|---|---:|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 63 | no CLI; `PROYECTO_SEED` interno | Orquestador. `SEED=20261127`, setea `random`/`numpy`, ejecuta `01_ingest`, `02_clean`, `03_eda`, `03b_baselines`, `03c_comparaciones`, `04_stats`, `05_benchmark`, luego `actualizar_numeros.py`, `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py`, `generar_artefactos_repro.py`. Comando documentado `Auxiliares/.venv-py/bin/python .../run_all.py`. |
| `Data/analisis_rentabilidad/scripts/01_ingest.py` | 409 | no CLI | Ingesta Revolico + concesionarios + marketplaces; reconstruye `revolico.sqlite` desde `REVOLICO_CHUNKS` si falta; escribe `listings_raw.parquet` y `descartes_marketplaces.csv`. |
| `Data/analisis_rentabilidad/scripts/02_clean.py` | 57 | no CLI | Limpieza, derivadas y deduplicación; escribe `listings_clean.parquet` y `rechazos.csv`. |
| `Data/analisis_rentabilidad/scripts/03_eda.py` | 80 | no CLI | KPIs, `kpis.csv`, `kpis_canal.csv`, seis Plotly HTML; `main()`. |
| `Data/analisis_rentabilidad/scripts/03b_baselines.py` | 44 | no CLI | Líneas base mediana global/mediana por marca y MAE; `baselines.csv`. |
| `Data/analisis_rentabilidad/scripts/03c_comparaciones.py` | 67 | no CLI; `PROYECTO_SEED` env | Kruskal-Wallis, bootstrap 2.000 réplicas, Welch; `comparaciones.csv`, `tests.csv`; semilla default `20261127`. |
| `Data/analisis_rentabilidad/scripts/04_stats.py` | 141 | no CLI | OLS log-precio principal/completo, VIF, KW; `modelo_muestra`, `modelo_depreciacion`, `vif`, `tests`, `modelo_resumen`. |
| `Data/analisis_rentabilidad/scripts/05_benchmark.py` | 67 | no CLI | Benchmarks `n≥2`, infravalorados, importación, gap usado/nuevo; `benchmark*.csv`, `infravalorados.csv`, etc. |
| `Data/analisis_rentabilidad/config.py` | 110 | no CLI | Rutas, fuentes, `CURRENT_YEAR=2026`, `YEAR_MIN/YEAR_MAX`, umbrales, tiers, aliases, `FX`, `FX_NOTE`, chunks; TRMI 930 CUP/USD, EUR 1000/930, MLC 845,35/930, USD 1. |
| `Auxiliares/herramientas/scrape_revolico_pipeline.py` | 610 | sí (`Uso`, `--max-pages`, `--downloaders`, `--processors`, `--batch-size`, `--max-en-vuelo`, `--skip-unchanged`, `--solo-colas`, `--solo-descubrimiento`, `--descubrir`, etc.) | Tres etapas concurrentes con colas persistentes; `pipeline.sqlite`; commit cada `--batch-size` (default 25); snapshot `Data/Revolico/snapshots/ultimo.json`. |
| `Auxiliares/herramientas/scrape_revolico.py` | 308 | sí (`--max-page`, `--workers`, `--no-pages`) | Scraper incremental Revolico; sesiones curl_cffi; `revolico.sqlite`. |
| `Auxiliares/herramientas/scrape_marketplaces.py` | 497 | sí (`--sites`, `--delay`, `--workers`, `--revolico`) | Ocho marketplaces; BDs separadas; recupera precios/títulos; `descartes_marketplaces.csv`. |
| `Auxiliares/herramientas/scrape_concesionarios.py` | 411 | sí (`--shops`, `--delay`) | Scraper de concesionarios; adaptadores por dominio; render Playwright opcional. |
| `Auxiliares/herramientas/limpiar_revolico.py` | no contado aquí | no CLI documentado en esta tabla | Clasificación `clasificar`, `clasificar_enlace`, `EXCLUDE_IDS`, temporal `FECHA_MINIMA`, reconstrucción `autos`/`revision`, sin borrar originales. |
| `Auxiliares/herramientas/db_chunks.py` | 147 | sí (`split|verify|assemble`, `source`, `dest`, `mb`, `manifest`, `target`, `--force`) | `split`, `verify`, `assemble`; SHA-256 y verificación antes de escribir; no sobrescribe sin `--force`. |
| `Auxiliares/herramientas/exportar_parquet_compacto.py` | 137 | sí (`--db`, `--salida`, `--tablas`) | Exporta todas las tablas/columnas a Parquet particionado `year/month`, Zstandard, `MANIFEST.json` SHA-256; excluye contacto. |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | sí (`--solo-si-cambia`, `--salida`) | Panel autocontenido `Data/dashboard.html`, vanilla JS+SVG, sin CDN. |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 261 | no CLI documentado | Genera `docs/`, copia gráficos y panel, actualiza navegación. |
| `Auxiliares/herramientas/actualizar_numeros.py` | no contado aquí | `--check` documentado | Actualiza marcadores `<!-- kpi:clave -->` desde CSV/BD; prueba `probar_actualizar_numeros.py`. |
| `Auxiliares/herramientas/actualizar_informe.py` | no contado aquí | sí (`--inicializar`, `--regenerar`) | Registro de altas `<!-- REGISTRO_ALTAS -->` y regeneración PDF. |
| `Auxiliares/herramientas/test_smoke_pipeline.py` | 68 | sí (comando en docstring) | Prueba de humo; compila 8 scripts de `Data/analisis_rentabilidad/scripts/` + `actualizar_numeros` (9 en total), exige 7 artefactos, lee 5 CSV, verifica comando único/semilla. **Ejecutada aquí: 4 pruebas superadas.** |
| `Auxiliares/herramientas/test_dashboard.py` | 92 | no CLI | Panel. |
| `Auxiliares/herramientas/test_modelo.py` | 84 | no CLI | Esquema/coherencia `modelo_muestra.csv`. |
| `Auxiliares/herramientas/test_parquet_compacto.py` | 83 | no CLI | Parquet compacto. |
| `Data/_state/run_step.sh` | no contado aquí | shell `run_step.sh <job> <comando>` documentado | `flock`, timeout, estado atómico, heartbeat; wrappers `job_*.sh`. No `Makefile` ni `justfile`. |

### Tests

- **Files**: `Auxiliares/herramientas/test_apoyos_storytelling.py` (57 LOC); `test_backpresion.py` (113); `test_backpressure_descubrimiento.py` (69); `test_dashboard.py` (92); `test_modelo.py` (84); `test_parquet_compacto.py` (83); `test_smoke_pipeline.py` (68); `probar_actualizar_numeros.py` (74); `test_descubrimiento_activo.sh` (42); `test_publicar_seguro.sh` (46).
- **Total LOC**: **728**. Desglose: 566 LOC en siete `test_*.py` + 74 LOC en `probar_actualizar_numeros.py` + 88 LOC en dos pruebas shell. `probar_actualizar_numeros.py` no sigue el prefijo `test_`, pero el informe §AUTOMATIZACION §6c la cita como prueba. No se cuenta `test_scrapers_manual.py` ni tests vendorizados bajo `Copias/` ni integraciones externas.
- **Framework**: **scripts**. No hay `pytest.ini`, `conftest.py`, directorio `tests/`, `unittest` ni `pytest` en `requirements.txt`. Hay funciones `test_*` y `assert`, pero los archivos se ejecutan directamente con `main()`; las shell se ejecutan con `bash`. No se detecta configuración de CI dentro del repo. No se afirma que `pytest` no pueda recolectarlos.
- **Tests cover (named)**: `apoyos_storytelling`, `backpresion`, `backpressure_descubrimiento`, `descubrimiento_activo`, `dashboard`, `modelo`, `parquet_compacto`, `publicar_seguro`, `smoke_pipeline`, `actualizar_numeros`. La prueba de humo cubre compilación, artefactos, CSV y comando único/semilla; `test_parquet_compacto.py` está en `Auxiliares/herramientas/`, no necesariamente bajo `scripts/`.
- **Verificación realizada**: `Auxiliares/.venv-py/bin/python Auxiliares/herramientas/test_smoke_pipeline.py` → `4 pruebas superadas`. `python Auxiliares/herramientas/db_chunks.py verify Data/Revolico/chunks/MANIFEST.json` → `verificación: OK (82 chunks)`. No se ejecutó toda la suite ni se afirma cobertura total.

### Documentation

| File | LOC |
|---|---:|
| `README.md` | 155 |
| `INFORME_TECNICO.md` | 1.620 |
| `docs/` (Markdown generado/versionado) | 2.651 |
| `Auxiliares/herramientas/README.md` | 68 |
| `INFORME_TECNICO.pdf` | no LOC (PDF; ~1,03 MB) |
| `Data/referencias.md` | referencias numeradas 44; no se reutiliza el conteo de LOC anterior porque cambia el snapshot |
| `Data/analisis_rentabilidad/MODELOS_Y_FUNCIONES.md`, `DICCIONARIO.md`, `LIMITACIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `README.md`, `NECESIDADES.md` | presentes; LOC no agregado aquí |

Además, `reviews/informe-tecnico-2026-11-27-iter3.*` contiene el narrativo + `forensic.md` + 13 artefactos de fase = **15 archivos** según `git ls-files`. La sección §69 del informe auditado lo llama «expediente de auditoría con 15 artefactos». `reviews/corpus-diploma-2026-12-02-v3.e1-claims.md` existe para esta iteración y se usó solo para marcar `Cnnn` preliminares. `Data/estructura_github.md` documenta el inventario versionado histórico (1.288 archivos, 157 LFS, etc.), pero no sustituye el conteo actual.

### Environment

- **requirements.txt**: presente; **14 líneas**, **12 dependencias** + 2 comentarios. No es un lockfile: usa `~=` serie menor. Dependencias: `pandas~=2.2.0`, `numpy~=1.26.0`, `plotly~=5.18.0`, `statsmodels~=0.14.0`, `scipy~=1.11.0`, `beautifulsoup4~=4.12.0`, `curl_cffi~=0.7.0`, `tenacity~=8.2.0`, `trafilatura~=1.6.0`, `pyarrow~=14.0.0`, `mkdocs~=1.6.0`, `mkdocs-material~=9.5.0`.
- **pyproject.toml**: absent.
- **environment.yml**: absent.
- **Dockerfile**: absent. FlareSolverr 3.5.2 en `http://127.0.0.1:8191/` y Chromium del sistema se declaran como servicios externos; no hay contenedor versionado para reproducir el scraping completo. `DuckDB` no está en `requirements.txt`; el informe declara bloqueo `SIGILL` en esta CPU.
- **Other**: `README` declara Python 3.10+; `Data/analisis_rentabilidad/VERSIONES.json` registra Python `3.14`. Entorno local observado `Auxiliares/.venv-py`, Python `3.14.10`, no versionado. **Observación de reproducibilidad**: `requirements.txt` fija `statsmodels~=0.14.0` y `pyarrow~=14.0.0`, pero el entorno observado tiene `statsmodels 0.15.0` y `pyarrow 26.0.1`; además `pandas 3.1.1`, `numpy 2.5.5`, `scipy 1.18.1`. `VERSIONES.json` no sustituye un lockfile completo. `mkdocs.yml`, `.gitattributes`, Git LFS, `Data/_state/run_step.sh` y `Data/_state/job_*.sh`/`precio-*.service|timer` documentados están presentes según scope; las unidades systemd no se afirma que estén versionadas dentro de este repo.
- **Secrets**: no se inventarían ni se verifican secretos; el informe declara no publicar teléfonos/`contact_info`/`seller_name` y no usar credenciales privadas. `TELEGRAM_API_ID`/`TELEGRAM_API_HASH` se mencionan vacíos. No se abrió `.env`.
- **Determinism**: `SEED=20261127`, `PROYECTO_SEED`, `random.seed`, `np.random.seed`; solo `03c_comparaciones.py` consume `PROYECTO_SEED`, las demás etapas se declaran deterministas. `kaleido`, `nbformat`, `nbconvert`, `geopandas`, `shapely`, `folium`, `geopy`, `mapclassify`, `pyproj` se mencionan instalados en notas, pero no forman parte de `requirements.txt`. No se afirma que estén en el entorno actual ni que se usen en el pipeline vigente.

### Heavy artifacts in repo

Tamaños medidos en disco en este checkout; `git lfs` indica objeto LFS. `Outputs`/chunks/copias parciales no deben confundirse con archivos fuente. Los `*.sqlite` no públicos/privados se distinguen de su origen público.

| Path | Size | Type |
|---|---:|---|
| `Data/Revolico/revolico.sqlite` | 927.465.472 B (~885 MiB) | SQLite viva; **no versionada**, ignorada; reconstruible desde `chunks`; `anuncios=10.694`, `autos=1.289` verificados |
| `Data/Revolico/pipeline.sqlite` | 1.010.130.944 B (~963 MiB) | SQLite de colas; **no versionada**, ignorada; `pipeline_chunks` sí tiene chunks LFS |
| `Data/Revolico/chunks/` | ~811 MiB; 82 `.bin` + `MANIFEST.json` + README | copia particionada de Revolico; **Git LFS**; `chunk_size=10.485.760`; `chunk_count=82`; `source_size=849.465.344` en el manifiesto del snapshot; `verify` OK; la BD viva actual es mayor |
| `Data/Revolico/pipeline_chunks/` | ~518 MiB; 52 `.bin` + `MANIFEST.json` | colas particionadas; **Git LFS** |
| `Data/Revolico/partes/` | ~885 MiB | copia parcial 16 MiB; ignorada; no sustituye `chunks/` |
| `Data/Revolico/revolico_parts_*/` | ~16 MiB por parte; directorios temporales ignorados | copia parcial; no versionada |
| `Data/catalogos_concesionarios/bdc_one.sqlite` | 73.326.592 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/changan.sqlite` | 57.491.456 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/marketplaces/autocubana.sqlite` | 56.188.928 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/marketplaces/itencel.sqlite` | 56.115.200 B | SQLite; **Git LFS** |
| `Data/catalogos_concesionarios/marketplaces/timbirichi.sqlite` | 26.034.176 B | SQLite; **Git LFS** |
| `Data/fuentes-oficiales/ONEI/Anuario_Estadistico_2020/PDF/AEC 2020.pdf` | 28.320.989 B | PDF anuario; no LFS según `.gitattributes` |
| `Data/analisis_rentabilidad/data/compacto/anuncios/year=2026/month=11/parte-000.parquet` | 24.641.179 B | Parquet Zstandard; **versionado** |
| `Data/apklis/donde_hay_luz.apk` | 22.783.741 B | APK; **versionado**, no usado por el pipeline de precios |
| `Data/analisis_rentabilidad/data/listings_raw.parquet` | ~2,28 MB | Parquet; **versionado**; 3.389 filas × 28 |
| `Data/analisis_rentabilidad/data/listings_clean.parquet` | 1.245.583 B | Parquet; **versionado**; 2.218 filas × 34 verificadas |
| `Data/analisis_rentabilidad/data/compacto/` | ~29 MB; 9 Parquet + `MANIFEST.json`; 10 archivos total | copia compacta Revolico; **versionado**; conteos verificados |
| `INFORME_TECNICO.pdf` | 1.027.579 B | PDF; **versionado** |
| `Data/dashboard.html` | 109.986 B | HTML autocontenido; **versionado** |
| `docs/dashboard.html` | 109.986 B | copia MkDocs del panel; **versionado** |

`Data/analisis_rentabilidad/outputs/tables/*.csv`, `outputs/charts/*.html`, `outputs/manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json` existen en este checkout tras generación pero **`outputs/` está gitignored**. `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl` y `VERSIONES.json` sí están versionados separadamente. `docs/graficos/` y `docs/referencia/kpis.md` son copias versionadas generadas. No se trata `outputs/` como artefacto fuente.

## Datasets

No hay clave pública OpenML/UCI/Kaggle/HF para los datos propios: son `custom`. Se verificaron los artefactos **locales** y sus conteos; no se afirma que la copia local sea idéntica a una actualización remota. Se intentaron consultas en vivo a fuentes públicas (`webfetch`/`websearch`); **no fue posible verificar acceso en vivo en este entorno** (`Transport error`, timeout o HTTP 402). Por tanto `publicly_accessible` no se marca `yes` sobre una comprobación en vivo no realizada; `local` indica presencia en disco; `versioned` indica `git ls-files`.

| Name | Source | ID | Publicly accessible | Notes |
|---|---|---|---|---|
| Revolico (anuncios/autos) | `https://www.revolico.com`; snapshot local; URL por anuncio en `url` | custom `Data/Revolico/revolico.sqlite` | unknown (fuente web pública declarada; acceso en vivo falló; `local=yes`, `versioned`: chunks LFS, no BD única) | `anuncios=10.694`, `autos=1.289`, `revision=19.193`, `imagenes=24.778`, `telefonos=12.915`, `price_history=716`. Original no versionado pero reconstruible. Contacto/seller no publicar. |
| Revolico chunks | `Data/Revolico/chunks/MANIFEST.json` + `chunks/*.bin`; `Auxiliares/herramientas/db_chunks.py` | custom `chunks`; source SHA-256 en manifiesto | unknown en vivo; `local=yes`; `versioned=yes` LFS | 82 fragmentos; `chunk_size=10.485.760`; `source_size=849.465.344`; `source_sha256=d76f0d9a01e04e46349d3cd7f2527be841bc6f76c8409493c59f584246fce423`; `verify` OK. Manifiesto describe snapshot, no necesariamente BD viva de 927.465.472 B. |
| 8 marketplaces | sitios públicos + `Data/catalogos_concesionarios/marketplaces/*.sqlite`; ingesta en `01_ingest.py` | custom SQLite por tienda | unknown en vivo; `local=yes`; `versioned=yes` LFS | `apululu`, `autocubana`, `carroscom`, `cogetucarro`, `cubisima`, `itencel`, `timbirichi`, `ventacuba`. Conteos independientes actuales: 33, 667, 15, 200, 155, 961, 170, 31 = **2.272**. Los conteos del informe en §51/§58/§59 y `kpis` pueden corresponder a otra corrida. Tabla `anuncios` + `comentarios` + `vendedores`. |
| 11 concesionarios | sitios públicos + `Data/catalogos_concesionarios/*.sqlite` | custom SQLite por tienda | unknown en vivo; `local=yes`; `versioned=yes` LFS | `agn_motors`, `atr_export`, `bdc_one`, `changan`, `chinautos_cuba`, `connectingcuba`, `dongfeng_cuba`, `envision_autos`, `finauto`, `mcv_commercial`, `subasta_cubana`. Tabla `vehiculos`. Conteos actuales suman **256**. |
| ONEI anuarios estadísticos | `http://www.onei.gob.cu/cuba`; `Data/fuentes-oficiales/ONEI/` | `Anuario_Estadistico_AAAA`, `INDICE.md` por año, `series_oficiales.csv` | unknown en vivo; `local=yes`; `versioned=yes`; `public-source=oficial declarada` | **12 anuarios 2014–2025**; **221 documentos + 12 índices = 233** materiales documentales; 111 PDF + 7 RAR + 103 Excel extraídos según informe. Capítulo 13 transporte; **no hay parque automotor ni matriculaciones**. `ANALISIS_DATO.md`, `README.md`, `series_oficiales.csv`, `INDICE` SHA-256. |
| TRMI elTOQUE | `Anexos/Investigacion Cambios/trmi_USD.csv`; `config.FX_NOTE`; fuente declarada `https://www.dolar-app.com/cu`; referencia [44] no trae URL | custom `trmi_USD.csv`; `FX` interna | unknown en vivo; `local=yes`; `versioned=yes` | **2.144 filas** USD; rango local **2021-01-01 → 2026-11-17**; `Mediana` disponible. Serie diaria **referencia histórica**, no insumo del modelo actual: `FX` fija **930 CUP/USD del 18/11/2026**; EUR 1000/930; MLC 845,35/930; USD 1. `trmi_diario_todas_las_monedas.*`, JSON, XLSX también presentes en `Anexos`, no son el `trmi_USD.csv` usado como referencia. |
| Gaceta Oficial / Decreto 163/2026 | Gaceta Oficial No. 65 Ordinaria, 04/08/2026, vigente 11/08/2026; `Data/investigacion-mercado-automotor-cuba.md`; `Data/referencias.md` [42] | `Decreto 163/2026`; Gaceta 65/2026 | unknown en vivo; `local=narrative-copy`; no se declara URL oficial estable; `versioned=narrative` | Referencia normativa, no dataset empírico. Deroga 119/2024; resoluciones citadas 104,17,52,171–175,102,312 derogada por 340. No se encontró PDF/edición primaria de Gaceta 65 dentro del repo. Corpus completo de gacetas no inventariado; índice `~/Utilidades/Leyes/gaceta_catalog.json` **fuera del repo** y verificado en disco externo. |
| `listings_clean.parquet` | derivado por `01_ingest.py` + `02_clean.py` de Revolico + 8 marketplaces + 11 concesionarios | `Data/analisis_rentabilidad/data/listings_clean.parquet` | `local=yes`; `versioned=yes`; no es fuente pública independiente | **2.218 filas × 34** verificadas; 34 campos listados en `DICCIONARIO`; `listings_raw` previo 3.389×28. `kpis.csv` confirma 2.218, 1.527 local, 691 importación, 1.506 usados locales, 21 nuevos, 50 marcas. `modelo_muestra` 1.018 candidatas. `listings_clean` alimenta todas las salidas. |
| `data/compacto/` | `exportar_parquet_compacto.py` desde `revolico.sqlite`; `MANIFEST.json` SHA-256 | `Data/analisis_rentabilidad/data/compacto/` | `local=yes`; `versioned=yes`; no es fuente pública independiente | **10.694 anuncios / 1.289 autos**; 19.193 revision; 24.778 imágenes; 12.915 teléfonos; 716 price_history; 9 Parquet + manifest; particiones `year/month`; Zstandard; contacto excluido. Conteos verificados con `pyarrow`. |
| Banco Central de Cuba | `https://api.bc.gob.cu/v1/tasas-de-cambio/activas` | API BCC | no local; **no usado**; acceso no verificado | Fuente oficial de contraste nombrada §18/§52; `FX` nunca usa tasa oficial para precios. No se cuenta como dataset incorporado. |
| Resolución 14 (salarios) | norma citada en §19/§20 | `Resolución 14` | no artifact local detectado; acceso no verificado | Nombrada como fuente salarial, pero no hay CSV/HTML/PDF propio ni salarios ingestados; asequibilidad precio/salario queda marco, no resultado medido. No estaba en `declared_datasets`, pero se registra como fuente central no consolidada. |
| Fuentes externas referenciadas | `Hombros/`, `Copias/`, `Auxiliares/Repositorios Referencias/`, `Data/referencias.md`, `Data/repos-autos-referencias/` | custom | `local` parcial; no todas publicables; acceso original no verificado | `Hombros` (PDF/HTML/repos), `Copias` y repos auxiliares son referencias ignoradas por Git, no artefactos reproducibles del núcleo. `referencias_autos.sqlite` 25 tablas/3.958 anuncios etc. no forma parte del panel `listings_clean`. No se usan como datos silenciosamente. |

## Tables

**Convención de líneas**: líneas del documento auditado. `p. s/n` = página no especificada. La fuente numerada es `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, bloque `# ARCHIVO`. Solo hay **cinco `Cuadro N`** numerados. No se detecta `Tabla N`, `Table N`, `Figure N` ni `Figura N` numerado en el documento; no se asignan números nuevos a tablas no numeradas. `Cuadro 2` aparece dos veces en la misma fuente (§2 y §5) y con el mismo `id="cuadro-2"`; la versión generada en `docs/` los separa en páginas distintas. Las tablas Markdown no numeradas (fases, conteos, referencias, matrices, etc.) no son artefactos externos separados.

### Table 1 — Indicadores del mercado (KPIs)

*Nota: número interno `Cuadro 1`; título verbatim `Indicadores del mercado (KPIs)`; apéndice lo llama `Cuadro 1. KPIs del mercado`.*

- **Section**: `PRESENTACION_STORYTELLING` §2 «La alternativa personal», apéndice «Anexo: cuadros y gráficos» (p. s/n)
- **Lines**: 1888–1906 (corpus); fuente `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md` l. 96–114
- **Columns**: Métrica, Valor
- **Rows**: 11
- **Claims supported** (preliminary): C004, C005, C006, C010, C034, C078
- **Artifact**: `Data/analisis_rentabilidad/outputs/tables/kpis.csv`, `docs/referencia/kpis.md`, `actualizar_numeros.py`; `kpis.csv` verificado. Valores: anuncios 2.218; locales 1.527; importación 691; usados locales 1.506; nuevos locales 21; marcas 50; precio medio local 28.149,96 USD; mediana local 21.400 USD; año mediano 2020; km mediano 30.000; antigüedad 8,1. **Rendered in document**: yes (tabla indentada dentro `??? info`, apéndice enlazado).

### Table 2 — Mercado local e importación

*Nota: número interno `Cuadro 2`; apéndice lo llama `Cuadro 2. Local e importación`.*

- **Section**: `PRESENTACION_STORYTELLING` §2, repetido en §5; apéndice (p. s/n)
- **Lines**: 1908–1920; repetido 1993–2005; fuente l. 116–126 y l. 201–211
- **Columns**: Canal, Tipo, Anuncios, Mediana USD, Media USD
- **Rows**: 3
- **Claims supported** (preliminary): C006, C010, C021, C078
- **Artifact**: `outputs/tables/kpis_canal.csv`; `docs/historia/02-seccion.md`, `docs/historia/05-seccion.md`. **Rendered in document**: yes (dos apariciones). `Cuadro 2` se reutiliza en §5 y comparte id en fuente no generada.
- **Content**: Importación / Usado 691 / 26.000 / 27.046,22; Local / Nuevo 21 / 24.623,66 / 24.729,59; Local / Usado 1.506 / 21.400 / 28.149,96. `precio_medio_usd` del Cuadro 1 es media usada local, no media global.

### Table 3 — Pasajeros transportados (ONEI, millones)

*Nota: número interno `Cuadro 3`; apéndice lo llama `Cuadro 3. Pasajeros del ONEI`.*

- **Section**: `PRESENTACION_STORYTELLING` §1; apéndice (p. s/n)
- **Lines**: 1819–1834; fuente l. 27–42
- **Columns**: Año, Total, En ómnibus
- **Rows**: 8
- **Claims supported** (preliminary): C048
- **Artifact**: `Data/fuentes-oficiales/ONEI/Anuario_Estadistico_2025/`, `series_oficiales.csv`, `ANALISIS_DATO.md`; `docs/historia/01-seccion.md`. **Rendered in document**: yes. Fuente ONEI; no proviene de `listings_clean`.
- **Content**: 2014 1.855,8/1.037,4; 2019 1.899,9/1.102,2; 2020 1.118,7/622,8; 2021 749,5/502,2; 2022 1.010,6/557,9; 2023 1.006,4/479,0; 2024 880,9/357,5; 2025 781,1/324,0. En 2025 -59 % vs 2019 y ómnibus -71 %.

### Table 4 — Seguridad vial (ONEI)

*Nota: número interno `Cuadro 4`; apéndice lo llama `Cuadro 4. Seguridad vial`.*

- **Section**: `PRESENTACION_STORYTELLING` §6; apéndice (p. s/n)
- **Lines**: 2021–2035; fuente l. 229–241
- **Columns**: Año, Accidentes, Fallecidos, Lesionados
- **Rows**: 5
- **Claims supported** (preliminary): C048
- **Artifact**: `Data/fuentes-oficiales/ONEI/Anuario_Estadistico_2025/`, `series_oficiales.csv`, `ANALISIS_DATO.md`; `docs/historia/06-seccion.md`. **Rendered in document**: yes. No es una variable del modelo hedónico.
- **Content**: 2021 8.373/590/5.858; 2022 9.848/705/7.542; 2023 8.557/729/6.938; 2024 7.511/636/6.617; 2025 7.552/751/6.729.

### Table 5 — Modelo de depreciación (coeficientes vigentes)

*Nota: número interno `Cuadro 5`; apéndice lo llama `Cuadro 5. Modelo de depreciación`.*

- **Section**: `PRESENTACION_STORYTELLING` §4; apéndice (p. s/n)
- **Lines**: 1952–1969; fuente l. 160–177
- **Columns**: Término, Coeficiente, p_valor
- **Rows**: 8
- **Claims supported** (preliminary): C002, C003, C014, C038, C045, C054
- **Artifact**: `outputs/tables/modelo_depreciacion.csv`, `modelo_muestra.csv`, `modelo_resumen.txt`, `vif.csv`, `MODELOS_Y_FUNCIONES.md`; `docs/historia/04-seccion.md`. **Rendered in document**: yes. Etiquetas renderizadas simplificadas; CSV completo incluye `intervalo_bajo`, `intervalo_alto`, nombres completos `C(brand_tier)[T.*]`, `np.log1p(mileage_km)`. **No es el modelo principal** sin `hp`.
- **Content**: Intercepto 11,5480 p=0,000; Económico -1,0725 p=0,141; Medio -0,7637 p=0,198; Premium 0,6197 p=0,396; Antigüedad -0,0819 p=0,073; log(km) -0,0462 p=0,335; Potencia -0,0007 p=0,717; Condición -0,0392 p=0,730. Ninguno significativo. Nota verbatim: «Es parte de la historia: el mercado no admite una curva única.» `modelo_muestra`: completo 1.018 candidatas/30 obs/R²0,3191/pF0,2281; principal sin `hp` 1.018/593/0,1016/pF0,0.
- **Caveat**: no interpretar como tasa anual de depreciación. La pendiente positiva del modelo principal no se usa como depreciación; la histórica -5,43 % p<0,001 de §34/§44 pertenece a primera corrida y no es sostenida vigente.

**Nota sobre `Cuadro` vs `Table`:** el esquema pedido `Table N` se usa como contenedor; el marcador verbatim del documento es `Cuadro N`. No se renumera el apéndice. `Panel interactivo`, `Gráficos 1 y 2`, `Gráfico 5`, `Galería`, `kpis.csv`, `modelo_muestra.csv`, `outputs/tables/*`, `outputs/charts/*`, `DICCIONARIO`, `LIMITACIONES` y `MODELOS_Y_FUNCIONES` no son `Cuadro N` adicionales. `outputs/` está gitignored pero se regenera; `docs/` contiene copias versionadas.

## Figures

**Convención**: `Rendered in document` se refiere al documento auditado `PRESENTACION_STORYTELLING.md`, no a `docs/`. En el auditado, los gráficos se **enlazan** como HTML Plotly; no hay imagen/gráfico embebido renderizado inline. `docs/graficos/` y `outputs/charts/` sí contienen los HTML. No se detecta `Figura N`, `Figure N` ni `Gráfico N` en el `INFORME_TECNICO.md`; los números `Gráfico 1–6` pertenecen al storytelling/apéndice. `Caption verbatim` proviene de la referencia en el documento; para `Gráfico 3`, `4`, `6`, que no tienen referencia individual numerada en el texto auditado, se usa el título verbatim de `docs/graficos/index.md`. `outputs/` no versionado pero generado en este checkout; `docs/graficos/` versionado.

### Figure 1 — Distribución de precios

- **Section**: `PRESENTACION_STORYTELLING` §3; apéndice «Gráficos 1 y 2»; `Anexo: cuadros y gráficos` (p. s/n)
- **Lines**: 1934–1936; apéndice 2087; fuente l. 142–144
- **Rendered in document**: no (enlace `outputs/charts/01_precios.html`, no imagen inline); **artifact on disk**: `outputs/charts/01_precios.html`, `docs/graficos/01_precios.html`, fuente `03_eda.py`, `listings_clean.parquet`
- **Type**: histogram (`px.histogram`, 40 bins; `used`, `price_usd`; título interno `Distribucion de precios USD`)
- **Caption verbatim**: «Gráfico 1. Distribución de precios»; contenedor «Gráficos 1 y 2 — ver distribución»; apéndice «Gráficos 1 y 2»; apéndice `docs`: «Gráficos 1 y 2»
- **Claims supported** (preliminary): C006, C010

### Figure 2 — Distribución por año

- **Section**: `PRESENTACION_STORYTELLING` §3; apéndice (p. s/n)
- **Lines**: 1934–1936; apéndice 2086; fuente l. 142–144
- **Rendered in document**: no (enlace `outputs/charts/02_anios.html`, no imagen inline); **artifact on disk**: `outputs/charts/02_anios.html`, `docs/graficos/02_anios.html`, fuente `03_eda.py`
- **Type**: histogram (`px.histogram`, 30 bins; `used.year`; título interno `Distribucion por anio`)
- **Caption verbatim**: «Gráfico 2. Distribución por año»; contenedor «Gráficos 1 y 2 — ver distribución»; apéndice `docs`: «Distribución por año»
- **Claims supported** (preliminary): C006

### Figure 3 — Top marcas

- **Section**: `PRESENTACION_STORYTELLING` §Anexo; sin referencia individual numerada en el cuerpo auditado (p. s/n)
- **Lines**: no línea individual; mención global `Los seis gráficos completos...` 2090; apéndice docs `docs/graficos/index.md`
- **Rendered in document**: no; **artifact on disk**: `outputs/charts/03_marcas.html`, `docs/graficos/03_marcas.html`, fuente `03_eda.py`
- **Type**: bar chart (`px.bar`; top 15 marcas por número de anuncios; `used.brand`)
- **Caption verbatim**: «Top marcas» (`docs/graficos/index.md`; título interno `03_eda.py`); no hay leyenda verbatim `Gráfico 3` en el documento auditado
- **Claims supported** (preliminary): no claim numerado obvio; apoya segmentación por marca sin sustituir evidencia tabular.

### Figure 4 — Precio por tier

- **Section**: `PRESENTACION_STORYTELLING` §Anexo; sin referencia individual numerada en el cuerpo auditado (p. s/n)
- **Lines**: no línea individual; mención global `Los seis gráficos completos...` 2090; apéndice docs `docs/graficos/index.md`
- **Rendered in document**: no; **artifact on disk**: `outputs/charts/04_tiers.html`, `docs/graficos/04_tiers.html`, fuente `03_eda.py`
- **Type**: box plot (`px.box`; `brand_tier`, `price_usd`, `used`)
- **Caption verbatim**: «Precio por tier» (`docs/graficos/index.md`; título interno `03_eda.py`); no hay leyenda verbatim `Gráfico 4` en el documento auditado
- **Claims supported** (preliminary): C001, C012, C044 (tiers + Kruskal-Wallis); no implica significancia individual de dummies OLS.

### Figure 5 — Precio vs km

- **Section**: `PRESENTACION_STORYTELLING` §4; apéndice `Gráfico 5` (p. s/n)
- **Lines**: 1971–1973; apéndice 2087; fuente l. 179–181
- **Rendered in document**: no (enlace `outputs/charts/05_km_precio.html`, no imagen inline); **artifact on disk**: `outputs/charts/05_km_precio.html`, `docs/graficos/05_km_precio.html`, fuente `03_eda.py`
- **Type**: scatter plot (`px.scatter`; `mileage_km` vs `price_usd`, `color=brand_tier`, muestra `mileage_km.dropna`; no trendline en este gráfico)
- **Caption verbatim**: «Gráfico 5 — ver precio vs km»; enlace «Gráfico 5. Precio vs km»; apéndice `docs`: «Gráfico 5»
- **Claims supported** (preliminary): C010, C040, C045

### Figure 6 — Precio vs antigüedad

- **Section**: `PRESENTACION_STORYTELLING` §Anexo; sin referencia individual numerada en el cuerpo auditado (p. s/n)
- **Lines**: no línea individual; mención global `Los seis gráficos completos...` 2090; apéndice docs `docs/graficos/index.md`
- **Rendered in document**: no; **artifact on disk**: `outputs/charts/06_edad_precio.html`, `docs/graficos/06_edad_precio.html`, fuente `03_eda.py`
- **Type**: scatter plot with OLS trendline (`px.scatter(..., trendline="ols")`; `car_age` vs `price_usd`, `used.dropna(subset=["car_age"])`)
- **Caption verbatim**: «Precio vs antigüedad» (`docs/graficos/index.md`; título interno `03_eda.py` `Precio vs antiguedad`); no hay leyenda verbatim `Gráfico 6` en el documento auditado
- **Claims supported** (preliminary): C002, C035, C040; no convierte el gráfico en inferencia causal ni rescata pendiente anual significativa.

**Panel interactivo no numerado**: `Data/dashboard.html`, `docs/dashboard.html`, `generar_dashboard.py`; apéndice `Panel interactivo`; no es `Figura 7`. `docs/graficos/index.md` lista exactamente seis HTML. `Cuadro`s y `Gráfico`s de corridas históricas (§34, §44, §45) no crean artefactos adicionales si reutilizan los mismos outputs; los valores históricos no se toman como vigentes.

## Missing artifacts

No se encontraron artefactos ausentes para las entradas explícitamente declaradas en el `declared_datasets`, siempre considerando `outputs/` como regenerable y no como artefacto fuente. Los accesos públicos en vivo no se pudieron verificar, como se detalla en **Datasets**. Sí se registran los siguientes huecos/condiciones.

### Archivo `Data/analisis_rentabilidad/marcas_cuba.md`

- **Mentioned in document**: `INFORME_TECNICO.md` §48 (corpus l. 1279; fuente `INFORME_TECNICO.md`): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`.»
- **Found in repo**: no
- **Observation**: No existe el archivo en el checkout ni en archivos versionados; tampoco aparece con `find`. La sección afirma lista completa con evidencia y conteos, mientras la salida disponible cercana es `outputs/tables/por_marca.csv` y la segmentación premium/no-premium se define en `config.py`. Esto deja sin respaldo material una referencia central de §48. `outputs/` siendo regenerable no resuelve por sí solo que el documento apunte a `marcas_cuba.md`. No se prescribe un artefacto sustituto.

### Corpus completo de Gaceta Oficial dentro del repo

- **Mentioned in document**: `INFORME_TECNICO.md` §10 (corpus l. 145): «`~/Utilidades/Leyes/gaceta_catalog.json` es el índice de referencia; el corpus completo de gacetas no se registra entrada por entrada en este informe, solo se citan las normas anteriores.» También §4/§52/§70 nombran Decreto 163/2026, Gaceta 65/2026 y resoluciones; `Data/referencias.md` [42] no trae URL.
- **Found in repo**: no
- **Observation**: No hay `Anexos/Leyes`, ni copia primaria de Gaceta Oficial No. 65 Ordinaria ni corpus completo versionado en el repositorio. `Data/investigacion-mercado-automotor-cuba.md` contiene una síntesis verificada, no el PDF/texto oficial original; no se declara URL estable en [42]. El índice `gaceta_catalog.json` existe en `/home/thony70807/Utilidades/Leyes/`, **fuera de `repo_path`**, y la sección §67 dice que las leyes se mudaron a `~/Utilidades/Leyes`. El informe mismo admite que el corpus completo no está registrado. Acceso en vivo no verificado.

### Fuente primaria / texto oficial de Decreto 163/2026 dentro del repo

- **Mentioned in document**: §4 corpus l. 83; §10 l. 141; `README` [42]: «Sin URL: la Gaceta se consultó en edición oficial descargada en `Data/investigacion-mercado-automotor-cuba.md`.»
- **Found in repo**: no (no se encontró edición primaria Gaceta 65/2026; sí hay copia narrativa local)
- **Observation**: La afirmación normativa tiene soporte textual interno, pero no un artefacto PDF/HTML de la norma en el árbol. El archivo señalado `Data/investigacion-mercado-automotor-cuba.md` existe y menciona `Gaceta Oficial / Decreto 163/2026`, pero no es la edición oficial original. No se hace una verificación legal externa en vivo. `Data/referencias.md` [42] señala «Sin URL».

### Resolución 14 (salarios) sin artefacto local consolidado

- **Mentioned in document**: `INFORME_TECNICO.md` §19/§20; §19 corpus referencia `salarios de la Resolución 14`, y §20 `salarios Resolución 14`.
- **Found in repo**: no
- **Observation**: Se nombra como fuente salarial, pero no hay salarios, texto normativo, URL o tabla propia en `Data/analisis_rentabilidad`. El pipeline no implementa asequibilidad ni rentabilidad; C071/C072 indican marco no medido. `Data/referencias.md` no la lista entre las 44 referencias numeradas. No se prescribe fuente.

### Snapshot semanal inmutable pendiente

- **Mentioned in document**: `Data/AUTOMATIZACION.md` §5 corpus l. 2395: «**Pendiente:** snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`; 104 semanas ≈ 2 años. Hoy la copia versionada es `data/compacto/` y su refresco es manual (`Auxiliares/herramientas/exportar_parquet_compacto.py`).»
- **Found in repo**: no (`Data/analisis_rentabilidad/snapshots/YYYY-Www/` no existe; `LATEST.json` no existe)
- **Observation**: Declarado **PENDING**, no hueco accidental ni `outputs/` gitignored. `data/compacto/` está versionado pero su refresco es manual; `Data/Revolico/snapshots/ultimo.json` es otro snapshot (Revolico, no serie semanal analítica) y existe. `price_history` tiene solo 716 lecturas y no suple 6–12 meses. No se marca `outputs/` como hueco.

### No aplica / no se marca como ausente

- **`outputs/` CSVs gitignored**: `Data/analisis_rentabilidad/outputs/tables/*`, `outputs/charts/*`, `outputs/manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json`; `.gitignore` `outputs/`; `README` y `DICCIONARIO` declaran derivados regenerables con `run_all.py`. **No se trata como artefacto fuente ni como missing artifact**, exactamente por la instrucción E3. Presentes localmente en este checkout; no versionados. `test_smoke_pipeline` exige algunos outputs antes de poder pasar, por lo que en un checkout limpio primero hay que regenerar.
- **`site/`**: salida MkDocs ignorada, no hueco. `docs/` versionado + `mkdocs build`. `mkdocs build --strict` según informe, no re-ejecutado aquí.
- **Copias/knowledge bases/prompts/modelos no listados**: no se encontró base de conocimiento, pesos de modelo, prompt persistente ni clave pública OpenML/UCI/Kaggle/HF **requerido por el informe**. `Copias/`, `Hombros`, `Auxiliares/Repositorios Referencias`, `Copias` externas no son artefactos del núcleo ni están versionados. `reviews/` sí contiene expedientes/prompts de auditoría previos, no knowledge base del análisis automotor. `Data/repos-autos-referencias/referencias_autos.sqlite`, cuando se cite, existe separadamente y no alimenta `listings_clean`.
- **Gráficos no renderizados inline**: `Rendered in document=no` no equivale a artefacto ausente; los HTML en disco existen. No se exige `Figura N`.
- **`Cuadro 2` duplicado**: no artefacto ausente; id repetido en fuente no generada, separado en `docs/`. No se inventa `Cuadro 6`.
- **`test_parquet_compacto.py`**: existe como `Auxiliares/herramientas/test_parquet_compacto.py`, no necesariamente `Data/analisis_rentabilidad/scripts/test_parquet_compacto.py`. No se marca ausente si el informe no da ruta completa.

## Code-to-document mapping (when discernible)

| Document component | Repo location |
|---|---|
| `listings_raw` / `listings_clean` / `rechazos` / `descartes_marketplaces`; precio+moneda+TRMI; features; dedup; no imputar | `Data/analisis_rentabilidad/scripts/01_ingest.py`, `02_clean.py`, `config.py`, `data/listings_raw.parquet`, `data/listings_clean.parquet`, `outputs/tables/rechazos.csv`, `descartes_marketplaces.csv`, `DICCIONARIO.md`, `MODELOS_Y_FUNCIONES.md` |
| Pipeline §34 orquestado, `run_all`, `SEED=20261127`, comando único §71.5 | `Data/analisis_rentabilidad/scripts/run_all.py`, `03b_baselines.py`, `03c_comparaciones.py`, `Auxiliares/herramientas/actualizar_numeros.py`, `test_smoke_pipeline.py`, `requirements.txt`, `VERSIONES.json` |
| H1 Kruskal-Wallis tres tiers, `desconocido` excluido, bootstrap, Welch, no pareado | `Data/analisis_rentabilidad/scripts/04_stats.py`, `03c_comparaciones.py`, `outputs/tables/tests.csv`, `comparaciones.csv`, `MODELOS_Y_FUNCIONES.md` §3.3–3.4, §71.3 `INFORME_TECNICO.md` |
| Hedónico log-lineal OLS, modelo principal sin `hp` vs completo, VIF, no causalidad, no premium/depreciación significativa | `scripts/04_stats.py`, `outputs/tables/modelo_depreciacion.csv`, `modelo_muestra.csv`, `modelo_resumen.txt`, `vif.csv`, `Cuadro 5`, `MODELOS_Y_FUNCIONES.md` §3.1–3.2, §71.2–71.4 |
| Benchmarks `n≥2`, infravalorados, anomalías, gap usado/nuevo, importación; no causal | `scripts/05_benchmark.py`, `scripts/03c_comparaciones.py`, `outputs/tables/benchmark.csv`, `benchmark_result.csv`, `infravalorados.csv`, `anomalias.csv`, `gap_usado_nuevo.csv`, `importacion_por_marca.csv`, `MODELOS_Y_FUNCIONES.md` §2–3.5 |
| Baselines mediana global / por marca; MAE; no operational SOTA | `scripts/03b_baselines.py`, `outputs/tables/baselines.csv`, §71.1 `INFORME_TECNICO.md` |
| KPIs `Cuadro 1`, canal `Cuadro 2`, marker KPIs `<!-- kpi:... -->`, `kpis.csv`, `kpis_canal.csv` | `scripts/03_eda.py`, `Auxiliares/herramientas/actualizar_numeros.py`, `PRESENTACION_STORYTELLING.md`, `docs/referencia/kpis.md`, `outputs/tables/kpis.csv`, `kpis_canal.csv` |
| Revolico scraping/cleaning/pipeline temporal/dedup/`autos`/`revision`, JSON no estructurado, no inventar km/HP | `Auxiliares/herramientas/scrape_revolico.py`, `scrape_revolico_pipeline.py`, `limpiar_revolico.py`, `scrape_revolico.py`, `Data/Revolico/`, `snapshots/ultimo.json`, `estado.json`, `.backfill_completo` |
| `Data/Revolico/chunks`, 82×10 MB, SHA-256, Git LFS, reconstrucción; `pipeline_chunks` | `Auxiliares/herramientas/db_chunks.py`, `Data/Revolico/chunks/MANIFEST.json`, `chunks/README.md`, `Data/Revolico/pipeline_chunks/MANIFEST.json`, `.gitattributes`, `Auxiliares/herramientas/reconstruir_revolico.py` |
| 8 marketplaces + 11 concesionarios, esquemas, local/importación, no re-mezclar `source_type`/`canal`, descartes | `Auxiliares/herramientas/scrape_marketplaces.py`, `scrape_concesionarios.py`, `Data/catalogos_concesionarios/`, `outputs/tables/descartes_marketplaces.csv`, `kpis_canal.csv`, `importacion_por_marca.csv`, `Data/analisis_rentabilidad/README.md` |
| `data/compacto`, todas tablas/columnas, partición `year/month`, SHA, contacto excluido, manifest | `Auxiliares/herramientas/exportar_parquet_compacto.py`, `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`, `ARQUITECTURA_DATOS.md` §0, `test_parquet_compacto.py`, `data/compacto/...` |
| `MANIFEST`, `VERSIONES`, manifiesto por corrida, `generar_artefactos_repro.py` | `Data/analisis_rentabilidad/VERSIONES.json`, `manifiesto_ejecucion.jsonl`, `outputs/VERSIONES.json`, `outputs/manifiesto_ejecucion.jsonl`, `Auxiliares/herramientas/generar_artefactos_repro.py`, `Data/Revolico/chunks/MANIFEST.json`, `pipeline_chunks/MANIFEST.json`, `data/compacto/MANIFEST.json` |
| TRMI `trmi_USD.csv`, serie diaria referencia, 930 fijo, no tasa oficial BCC | `Anexos/Investigacion Cambios/trmi_USD.csv`, `trmi_diario_todas_las_monedas.*`, `Data/analisis_rentabilidad/config.py` `FX`, `FX_NOTE`, `DICCIONARIO.md`, `MODELOS_Y_FUNCIONES.md`, `Data/referencias.md` [44] |
| ONEI anuarios, capítulo 13, seguridad vial, no parque/matriculaciones; series + índices SHA | `Data/fuentes-oficiales/ONEI/`, `Anuario_Estadistico_AAAA`, `INDICE.md`, `series_oficiales.csv`, `ANALISIS_DATO.md`, `README.md`, `Cuadro 3`, `Cuadro 4`, `LIMITACIONES.md` |
| Decreto 163/2026, Gaceta 65/2026, resoluciones, 312→340, no URL raw, referencia [42], `gaceta_catalog` externo | `Data/investigacion-mercado-automotor-cuba.md`, `Data/verificacion-marketplaces-tiendas-organismos-2026-11-16.md`, `Data/referencias.md` [42], `README.md`, `INFORME_TECNICO.md` §4/§10/§52; `~/Utilidades/Leyes/gaceta_catalog.json` fuera repo |
| `Resolución 14` salarios; asequibilidad no medida | no artefacto local; marco en §19/§20/§71; no `listings_clean` feature salario |
| Storytelling §59–§60, `Cuadro` 1–5 + `Gráfico`1–6, `kpi`, `KPI`, docs; honestidad histórica | `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `03_eda.py`, `04_stats.py`, `actualizar_numeros.py`, `generar_sitio_mkdocs.py`, `docs/historia/*`, `docs/graficos/*`, `outputs/charts/*` |
| `Cuadro`/`Gráfico` source artifacts `modelo_muestra`, `kpis`, `kpis_canal`, `modelo_depreciacion`, `series_oficiales`, `fuente ONEI` | `outputs/tables/*`, `Data/fuentes-oficiales/ONEI/*`, `docs/...`, `tests.csv`, `vif.csv`, `tests`, `comparaciones.csv` |
| Panel interactivo autocontenido, mapa, KPIs, sin CDN, `Data/dashboard.html`, copia `docs`, antes/after sizes | `Auxiliares/herramientas/generar_dashboard.py`, `Data/dashboard.html`, `docs/dashboard.html`, `test_dashboard.py`, `Data/AUTOMATIZACION.md` §6b, `docs/graficos/` |
| `Data/AUTOMATIZACION.md` tres carriles, timers, `run_step.sh`, `flock`, atómico, watermarks, `SALUD`, `outputs` regenerable, snapshots pending, LFS ledger, no push recolector | `Data/AUTOMATIZACION.md`, `Data/_state/run_step.sh`, `Data/_state/job_*.sh`, `Data/_state/watermarks.json`, `Data/_estado/*`, `Data/auditoria/SALUD.md`, `Auxiliares/herramientas/salud.py`, `validar_calidad.py`, `sincronizar_github.py`, `db_chunks.py`, `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`, `VERSIONES.json` |
| `Data/ESTRUCTURA_ESPACIO.md`, `DICCIONARIO`, `LIMITACIONES`, `ALCANCE`, `ARQUITECTURA` | `Data/ESTRUCTURA_ESPACIO.md`, `Data/analisis_rentabilidad/DICCIONARIO.md`, `LIMITACIONES.md`, `ALCANCE_Y_RETENCION.md`, `ARQUITECTURA_DATOS.md`, `docs/fuentes/estructura.md`, `docs/guias/arquitectura_datos.md`, `docs/guias/alcance.md` |
| ONEI `fuentes-oficiales` vs nombres antiguos `fuentes_oficiales` / `outputs` históricos | `Data/fuentes-oficiales/ONEI` actual; no se infiere que `Data/fuentes_oficiales` sea fuente actual; outputs históricos en corpus no equivalen a tracked files |
| MkDocs Diátaxis, strict, generado | `mkdocs.yml`, `Auxiliares/herramientas/generar_sitio_mkdocs.py`, `docs/`, `site/` ignorado, `README` |
| Expediente 15 artefactos, revisión previa, `reviews`, `manifiesto`, `forensic`, AI-use declaration | `reviews/informe-tecnico-2026-11-27-iter3.*`, `reviews/corpus-diploma-2026-12-02-v3.e1-claims.md`, `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`, `VERSIONES.json`, `INFORME_TECNICO.md` §69–§70 |
| Otras fuentes no usadas en panel / no empaquetadas | `Hombros/`, `Copias/`, `Auxiliares/Repositorios Referencias/`, `Data/repos-autos-referencias/referencias_autos.sqlite`, `Data/mapas/`, `Data/combustible/`, `Data/apklis/`, `Data/integraciones/`, `Data/analisis/`, `Data/Revolico/pipeline.sqlite`, no se mezclan silenciosamente |

**Nota E3**: `outputs/` CSVs gitignored, regenerables; no se marcan como hueco. `snapshots/YYYY-Www/` semanal se declara **PENDING** en `Data/AUTOMATIZACION.md` §5. No se afirma que artefactos históricos no numerados, salidas ignoradas o fuentes externas no reproducibles estén versionados. `Claims supported` son preliminares y no sustituyen la evaluación E1/E4.
