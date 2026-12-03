---
type: audit-artifact
phase: e3-artifacts
slug: corpus-diploma-2026-12-03-v4
generated_at: 2026-12-03T19:17:30Z
repo_url: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba
repo_clone_status: success (checkout local existente)
language: es
---

# Artifact Inventory

Inventario E3 del corpus `corpus-diploma-2026-12-03-v4` (corpus total; diez documentos versionados: `INFORME_TECNICO.md`, `README.md`, `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, `MODELOS_Y_FUNCIONES.md`, `ARQUITECTURA_DATOS.md`, `ALCANCE_Y_RETENCION.md`, `Data/AUTOMATIZACION.md`, `Data/ESTRUCTURA_ESPACIO.md`, `Data/referencias.md` y el bloque de mapas/panel declarado). Las citas a secciones se numeran con el esquema propio del documento auditado; no hay paginación explícita en el Markdown: `p. s/n` significa «página no especificada». No se inventan IDs de afirmación; los `Cnnn` en *Claims supported* proceden del extractor E1 existente y son preliminares.

No se clonó nada nuevo: el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba` se inspeccionó sin alterar código ni datos fuente. No se modificaron artefactos fuente; `db_chunks verify` es de solo lectura y `test_smoke_pipeline` solo compila/lee (salvo cachés `__pycache__` ignoradas).

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba
- **Clone status**: success (checkout local existente; HEAD `806dac4fb299c20255f17161e3d07589253ec509`)
- **Languages**: Python: **41.086 LOC** en archivos `.py` versionados (135 archivos; incluye código vendorizado bajo `Auxiliares/herramientas/integraciones/`); Python propio fuera de esa integración vendorizada: **~11.3k LOC**; pipeline `Data/analisis_rentabilidad`: **~1.04k LOC**. Markdown: **56.681 LOC** versionados (242 archivos; incluye `docs/` generados y copias y `reviews/`). HTML: **76.373 LOC** versionados. Otros lenguajes versionados: Shell **341**, SQL **48**, JavaScript **799**, JAVA **1.240**. Conteos obtenidos con `git ls-files`; no se cuentan datos binarios ni `.venv*`, `.playground`, `site`, cachés ni archivos no versionados. No se afirma que el conteo total de Markdown sea código ejecutable.
- **Commits**: 310 (en HEAD; el informe de la pasada anterior registraba 299 en `1e17e7e691f19e4b356951b08a8c063fb744ca95`)
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com> (único autor; sin segundo correo; no se infiere un correo personal)
- **First commit**: 2026-11-17
- **Last commit**: 2026-12-03 (HEAD `806dac4`, «cerrar B/C: glosario, captions, marcas_cuba, gaceta65, Resolucion 14, PYTHONHASHSEED, lockfile, snapshot semanal, mkdocs --strict»)
- **Default branch**: main
- **Git LFS**: activo; `.gitattributes` marca `*.sqlite`, `*.sqlite-wal`, `*.sqlite-shm`, `Data/Revolico/chunks/*.bin` y `Data/Revolico/pipeline_chunks/*.bin`. `git lfs ls-files` devuelve **157** objetos. `db_chunks verify Data/Revolico/chunks/MANIFEST.json` → `verificación: OK (82 chunks)`.

## Structure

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
│   └── referencias.md              # 58 referencias
├── docs/                           # MkDocs generado y versionado
├── Hombros/                        # corpus documental externo
├── reviews/                        # auditorías y expedientes
├── site/                           # salida MkDocs ignorada
├── .gitattributes / .gitignore
├── INFORME_TECNICO.md / .pdf
├── LICENSE / README.md / requirements.txt / mkdocs.yml
└── remote origin → repo_url
```

## Entry points

Solo se citan puntos de entrada relevantes; el repositorio contiene muchos scrapers adicionales. `Args documented` significa documentación de CLI en docstring, ayuda `argparse`, README o informe; no implica cobertura semántica de cada flag. `main.py`, `__main__.py`, `run.py`, `experiment*.py`, `Makefile` y `justfile` propios no se detectan en el núcleo; el único `cli.py` detectado es vendorizado (`Auxiliares/herramientas/integraciones/telegram/telegraphite/cli.py`).

| Path | LOC | Args documented | Notes |
|---|---:|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 65 | no CLI; `PROYECTO_SEED` interno | Orquestador. `SEED=20261127`, setea `random`/`numpy`, ejecuta `01_ingest`, `02_clean`, `03_eda`, `03b_baselines`, `03c_comparaciones`, `04_stats`, `05_benchmark`, luego `actualizar_numeros.py`, `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py`, `generar_artefactos_repro.py`. Fija `PYTHONHASHSEED=20261127` para los subprocess. Comando documentado `Auxiliares/.venv-py/bin/python .../run_all.py`. |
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
| `Auxiliares/herramientas/limpiar_revolico.py` | 214 | no CLI documentado en esta tabla | Clasificación `clasificar`, `clasificar_enlace`, `EXCLUDE_IDS`, temporal `FECHA_MINIMA`, reconstrucción `autos`/`revision`; sin borrar originales. |
| `Auxiliares/herramientas/db_chunks.py` | 147 | sí (`split`, `verify`, `assemble`, `source`, `dest`, `mb`, `manifest`, `target`, `--force`) | Subcomandos argparse: `split ORIGEN DESTINO_CHUNKS [MB]`, `assemble MANIFEST.json DESTINO [--force]`, `verify MANIFEST.json`; SHA-256 y verificación antes de escribir; no sobrescribe sin `--force`. |
| `Auxiliares/herramientas/exportar_parquet_compacto.py` | 146 | sí (`--db`, `--salida`, `--tablas`) | Exporta las tablas pedidas a Parquet particionado `year/month`, Zstandard, `MANIFEST.json` SHA-256; excluye la tabla `telefonos` y las columnas `contact_info`/`seller_name` (F-V9-007). |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | sí (`--solo-si-cambia`, `--salida`) | Panel autocontenido `Data/dashboard.html`, vanilla JS+SVG, sin CDN; recomputa solo si cambia. |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 261 | no CLI documentado | Genera `docs/`, copia gráficos y panel, actualiza navegación; `mkdocs build --strict` validado. |
| `Auxiliares/herramientas/actualizar_numeros.py` | 192 | sí (`--check`) | Actualiza marcadores `<!-- kpi:clave -->` desde CSV/BD; prueba `probar_actualizar_numeros.py`. |
| `Auxiliares/herramientas/generar_artefactos_repro.py` | 133 | no CLI | Genera `VERSIONES.json` (python real del entorno, `pip freeze`, commit, fuentes) y alimenta manifiesto/watermarks. |
| `Auxiliares/herramientas/snapshot_semanal.py` | 72 | no CLI (uso: `python snapshot_semanal.py`) | **Nuevo en v4** (commit `806dac4`). Escribe `Data/snapshots/YYYY-Www/SNAPSHOT.json` + `Data/snapshots/LATEST.json`; inmutable (no sobrescribe); guarda huellas SHA-256 de la copia compacta, KPIs, tests, watermarks y referencias; el snapshot Parquet íntegro sigue pendiente. |
| `Auxiliares/herramientas/actualizar_informe.py` | 416 | sí (`--inicializar`, `--regenerar`) | Registro de altas `<!-- REGISTRO_ALTAS -->` y regeneración PDF. |
| `Auxiliares/herramientas/test_smoke_pipeline.py` | 69 | sí (comando en docstring) | Prueba de humo; compila los scripts de `Data/analisis_rentabilidad/scripts/` + `actualizar_numeros` (9 en total), exige artefactos, lee CSV, verifica comando único/semilla. **Ejecutada aquí: 4 pruebas superadas.** |
| `Auxiliares/herramientas/test_dashboard.py` | 92 | no CLI | Panel. |
| `Auxiliares/herramientas/test_modelo.py` | 84 | no CLI | Esquema/coherencia `modelo_muestra.csv`. |
| `Auxiliares/herramientas/test_parquet_compacto.py` | 95 | no CLI | Parquet compacto; ahora verifica la exclusión de contacto. |
| `Data/_state/run_step.sh` | no contado aquí | shell `run_step.sh <job> <comando>` | `flock`, timeout, estado atómico, heartbeat; wrappers `job_*.sh`. No `Makefile` ni `justfile`. |

## Versioned artifacts

Expediente vigente del audit: `reviews/informe-tecnico-2026-11-27-iter3.*` — **15 archivos** según `git ls-files` (narrativo `iter3.md`, `forensic.md`, plan, E1, E2, E3, V1, V2, V3, V4, V5, V6, V7, V8, V9 = 15). La sección §69 del `INFORME_TECNICO.md` lo llama «expediente de auditoría con 15 artefactos». Iteración posterior del mismo expediente: `reviews/informe-tecnico-2026-11-28-iter4.*`, mismo formato de 15 artefactos.

- **Nuevos artefactos versionados por las Fases B/C del v4**: `Data/analisis_rentabilidad/GLOSARIO.md` (glosario de términos), `Data/analisis_rentabilidad/marcas_cuba.md` (tabla de marcas por tier generada desde `config.py`; antes reportado como *missing artifact* en la pasada anterior), `Data/analisis_rentabilidad/requirements.lock.json` (lockfile del entorno real), `Data/snapshots/LATEST.json`, `Data/snapshots/2026-W49/SNAPSHOT.json`, `Auxiliares/herramientas/snapshot_semanal.py`.
- **Artefactos de pipeline versionados**: `Data/analisis_rentabilidad/VERSIONES.json`, `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`, `Data/_state/watermarks.json`, `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`, `Data/analisis_rentabilidad/data/compacto/**` (Parquet).

**Estado del expediente**: con la generación de `marcas_cuba.md` desde `config.py` (Fase B, commit `806dac4`), el *missing artifact* señalado en la pasada anterior queda **resuelto**: el archivo existe versionado y la remisión «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`» queda con soporte material. El resto de huecos declarados en la pasada anterior (snapshot semanal Parquet íntegro, corpus completo de gacetas, Resolución 14 como fuente consolidada) permanecen abiertos o pendientes según su estado declarado.

## Reproducibility & state files

- `Data/analisis_rentabilidad/VERSIONES.json`: `generado_utc` `2026-12-03T14:53:21.488503+00:00`; `commit` `0fe0df6168db1101cc2651799c039dcce01c3ab9`; `commit_resultados` `1e17e7e` + nota («Commit con el estado de datos y códigos que produjo las cifras vigentes (27/11/2026)…»); `python` `3.14.10`; `dependencias` (61 paquetes con versiones concretas); `config_sha256` `e688acdff4a87852fb6d5a894eed1bda65f4ba654614f7acc8476c149b11b514`; `fuentes` con sha256/bytes.
- Coherencia verificada: `Data/_state/watermarks.json` repite los sha256 de `listings_clean`, `revolico_chunks`, `kpis` y `benchmark` presentes en `VERSIONES.json` ✓; `manifiesto_ejecucion.jsonl` (1 línea: `fecha 2026-11-28`, `commit`, `python`, `comando`, `scripts_sha256`, `entradas`, `salidas`) coincide con los mismos sha256 en `VERSIONES.json` (kpis/benchmark/listings_clean) ✓. `requirements.lock.json` congela el entorno real y coincide con la lista de dependencias de `VERSIONES.json` (versiones concretas; `requirements.txt` usa series menores `~=`).
- `Data/analisis_rentabilidad/outputs/VERSIONES.json` y `outputs/manifiesto_ejecucion.jsonl`: copias locales (no versionadas, `outputs/` gitignored) con formato previo (`fecha 2026-11-28`, `commit 6c6aa6c`, `python "3.14"`, `config_hash "verificado en MANIFEST.json"`; manifiesto: `{"fecha":"2026-11-28","comando":"run_all.py","salida":"outputs/tables","estado":"ok"}`). No son fuente.
- `Data/_state/watermarks.json`: 4 entradas (`listings_clean`, `revolico_chunks`, `kpis`, `benchmark`) con `sha256`, `bytes`, `actualizado_utc`.
- `Data/snapshots/`: `LATEST.json` → `Data/snapshots/2026-W49/SNAPSHOT.json`; `SNAPSHOT.json` (semana `2026-W49`, `generado_utc 2026-12-03T15:01:31`, tipo «huellas + punteros (no copia Parquet completa)», fuentes: compacto_manifiesto/kpis/tests/watermarks/referencias; nota: «El snapshot Parquet inmutable completo sigue pendiente; ver Data/AUTOMATIZACION.md §5.»).

## Privacy & compacto

- `Auxiliares/herramientas/exportar_parquet_compacto.py` (F-V9-007, commit `1d75744`): la tabla `telefonos` **no se exporta** a la copia compacta publicada; vive solo en `revolico.sqlite` privado. Columnas excluidas: `contact_info`, `seller_name` (tablas `anuncios` y `autos`).
- `Data/analisis_rentabilidad/data/compacto/MANIFEST.json`: tablas `anuncios` (10.694 filas/exportadas, 2 particiones), `autos` (1.289, 2), `revision` (19.193, 2), `price_history` (716, 1), `imagenes` (24.778, 1); sin tabla `telefonos`.
- Commit `1d75744` («F-V9-007: excluir datos de contacto de la copia compacta versionada») eliminó del versionado `Data/analisis_rentabilidad/data/compacto/telefonos/year=sin_fecha/month=sin_fecha/parte-000.parquet`.
- Commits previos que tocaron `telefonos`/`contact_info` permanecen en la historia (`git log -S` recupera los caminos); no se detectó reescritura de historial (`filter-repo`/BFG) ni purgado que elimine esas entradas.

## Space & chunks

- Espacio del checkout: `du -sh .` ≈ **6.2 GB** (excluyendo `.git`); `.git` ≈ **4.6 GB**.
- `Data/Revolico/`: ≈ **4.0 GB**. `revolico.sqlite` 927,465,472 B (~885 MiB; `anuncios=10.694`, `autos=1.289`), `pipeline.sqlite` 1,010,130,944 B (~963 MiB), `chunks/` ≈ **811 MB** (82 `.bin` + `MANIFEST.json` + `README`; `chunk_size=10.485.760`, `chunk_count=82`, `source_size=849.465.344`), `pipeline_chunks/` ≈ **518 MB** (52 `.bin` + `MANIFEST.json`).
- Git LFS: 157 objetos; decisión de conservación (commit `59138a5`): conservar el snapshot verificado de 82 chunks; no regenerar mientras la extracción esté detenida; si se reanuda, publicar snapshot nuevo.

## Comparison with v3

- **Commits**: 299 → **310**; primer commit `2026-11-17` (sin cambio); último commit `2026-12-02` → `2026-12-03` (HEAD `806dac4`); único autor.
- **Lenguajes**: Python 134 → **135** archivos (41,014 → **41,086 LOC**); Markdown 224 → **242** archivos (48,735 → **56,681 LOC**; crece por Fases B/D: glosario, captions, docs, referencias 44→58).
- **Artefactos versionados nuevos**: `GLOSARIO.md`, `marcas_cuba.md`, `requirements.lock.json`, `Data/snapshots/{LATEST.json,2026-W49/SNAPSHOT.json}`, `Auxiliares/herramientas/snapshot_semanal.py`; `mkdocs build --strict` OK; `marcas_cuba.md` deja de ser *missing*.
- **Fase E**: contacto (`telefonos`, `contact_info`, `seller_name`) excluido de la copia compacta versionada (commit `1d75744`, F-V9-007); 13 carpetas `Data/Revolico/revolico_parts_*` borradas (92 archivos versionados, commit `8b3db12`).
- **Fase B/C**: glosario, captions, `marcas_cuba.md`, `gaceta65`, Resolución 14, `PYTHONHASHSEED`, lockfile, snapshot semanal, `mkdocs build --strict` OK.
- **Fase D**: referencias 44 → 58 ([45]–[58]); citas en prosa 21 → 35.
- **Fase A**: correcciones numéricas (KW `n=1.248`, Welch, `hp=76`/`mileage_km=593`, siete regresores, umbral 30, anomalías p1–99, infravalorados).
- **Estado de huecos**: el *missing artifact* de `marcas_cuba.md` queda resuelto; el snapshot semanal Parquet íntegro queda pendiente; el corpus completo de gacetas y la Resolución 14 como fuente consolidada permanecen como quedan declarados.
