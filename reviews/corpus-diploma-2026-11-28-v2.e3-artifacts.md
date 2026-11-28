---
type: audit-artifact
phase: e3-artifacts
slug: corpus-diploma-2026-11-28-v2
generated_at: 2026-11-28T14:51:32-04:00
repo_url: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba.git
repo_clone_status: success
language: es
---

# Artifact Inventory

Corpus auditado: 10 bloques `# ARCHIVO:` unificados en `.playground/audit-cache/corpus-diploma-2026-11-28-v2/corpus-diploma-2026-11-28-v2.text.md` (2.612 líneas). Todas las comprobaciones de existencia se hicieron sobre el checkout local `/home/thony70807/Proyectos/El precio de moverse en Cuba`. Las referencias `L…` son del texto cacheado.

## Resumen

- La mayoría de los artefactos centrales citados están presentes y son verificables: 19 SQLite, 82 + 52 chunks, 12 anuarios ONEI, 21 CSV/TXT, 6 HTML de gráficos, panel, sitio MkDocs, APK y `LICENSE` (MIT + CC BY 4.0).
- Los huecos reales son `marcas_cuba.md` (L1279), `Auxiliares/.venv` (L90), `revolico-aviso.py`/`.timer` (L977), `itencel.sqlite.bak-20261123` (L1405), el paquete de auditoría diferido `snapshots/`/`LATEST.json`/`DICCIONARIO.md`/`LIMITACIONES.md`/`lfs_push_ledger.jsonl` (L2351, L2370, L2373) y las cinco skills de redacción (L1377).
- A diferencia de la pasada anterior, los KPIs congelados ya coinciden con los CSV vigentes (`kpis.csv` = 2.191 / 1.500 / 691; `baselines.csv` = 18.257,48 y 16.666,23); queda una discrepancia menor: §71.3/§71.4 citan 28 observaciones del modelo completo frente a las 30 de `modelo_muestra.csv` y del propio §59.

## Repository

- **URL**: https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba.git
- **Clone status**: success (checkout local sobre `origin/main`, historial completo)
- **Languages**: Python 40.610 LOC / 131 archivos; Markdown 44.170 LOC / 206; HTML 33.659 LOC / 108; CSV 80.364 líneas / 47; Shell 189 LOC / 12 (conteo sobre archivos versionados; algunos nombres con espacios escapan a `wc`)
- **Commits**: 203
- **Authors**: CarlosAntonioAceaJimenezCD <CarlosAntonioAceaJimenezCD@users.noreply.github.com>
- **First commit**: 2026-11-17
- **Last commit**: 2026-11-28
- **Default branch**: `main` (existen además `chunked-db`, `chunked-db-v2`, `publicable`, `respaldo-pre-merge-20261119`; §54 declara la rama huérfana para chunks)

### Structure

```tree
.
├── README.md, requirements.txt, mkdocs.yml, LICENSE, INFORME_TECNICO.md/.pdf
├── Data/
│   ├── Revolico/                 # revolico.sqlite, pipeline.sqlite, chunks/, pipeline_chunks/, partes/, snapshots/
│   ├── catalogos_concesionarios/ # 11 concesionarios + 8 marketplaces (19 SQLite)
│   ├── analisis_rentabilidad/    # config.py, scripts/, data/compacto/, outputs/{tables,charts}/, 8 .md
│   ├── fuentes-oficiales/ONEI/   # 12 anuarios 2014–2025 (PDF/RAR/Excel), series_oficiales.csv
│   ├── repos-autos-referencias/  # referencias_autos.sqlite, ENCUESTAS_Y_ENTREVISTAS.md
│   ├── mapas/, apklis/, combustible/, integraciones/, auditoria/, _state/, _estado/
│   └── *.md                      # AUTOMATIZACION, ESTRUCTURA_ESPACIO, referencias, auditorías
├── Auxiliares/
│   ├── herramientas/             # scrapers, db_chunks.py, dashboard, mkdocs, tests, integraciones/
│   ├── .venv-py/                 # entorno en uso (885 MB, no versionado)
│   └── Repositorios Referencias/ # clones (606 MB, no versionados)
├── docs/                         # fuentes MkDocs + historia/apendice.md + gráficos + dashboard
├── site/                         # generado, ignorado por Git
├── Hombros/, Anexos/, Copias/    # corpus y referencias (Copias ignorado)
└── reviews/                      # auditorías, planes y artefactos E1–E3 / V1–V9
```

### Entry points

| Path | LOC | Args documented | Notes |
|---|---|---|---|
| `Data/analisis_rentabilidad/scripts/run_all.py` | 63 | yes | Comando único y semilla `SEED = 20261127` (L1533, L1560) |
| `Data/analisis_rentabilidad/scripts/01_ingest.py` | 409 | no | Ingesta y reconstrucción desde chunks (L1060, L1363) |
| `Data/analisis_rentabilidad/scripts/04_stats.py` | 137 | no | OLS, VIF, Kruskal-Wallis, ablación `hp` (L2109–2126) |
| `Auxiliares/herramientas/db_chunks.py` | 147 | yes | `split\|verify\|assemble` (L1363, L1560, L1710–1711) |
| `Auxiliares/herramientas/generar_dashboard.py` | 402 | yes | `--solo-si-cambia`; panel de 107 KB (L2339) |
| `Auxiliares/herramientas/actualizar_numeros.py` | 192 | yes | Marcadores `<!-- kpi:* -->`, `--check` (L2343) |
| `Auxiliares/herramientas/generar_sitio_mkdocs.py` | 242 | yes | Copia el panel a `docs/` (L1433–1435) |
| `Auxiliares/herramientas/validar_calidad.py` / `salud.py` | 64 / 98 | no | Cuarentena y `SALUD.md` (L2361, L2386–2387) |
| `Data/_state/run_step.sh` | 68 | yes | `flock` + `timeout` + estado atómico (L2347, L2384) |

### Tests

- Files: `Auxiliares/herramientas/test_dashboard.py`, `test_parquet_compacto.py`, `test_modelo.py`, `test_smoke_pipeline.py`
- Total LOC: 327 (92 + 83 + 84 + 68)
- Framework: scripts (sin `pytest.ini` ni `conftest.py`)
- Tests cover (named): panel autocontenido, Parquet compacto, modelo econométrico, smoke del pipeline; `probar_actualizar_numeros.py` y `scripts/03b_baselines.py` son verificaciones adicionales (L1560, L2343)

### Documentation

| File | LOC |
|---|---|
| README.md | 152 |
| INFORME_TECNICO.md | 1.617 |
| LICENSE | 14 |
| docs/ (.md) | ~1.100 |
| Data/analisis_rentabilidad/ (.md) | ~1.000 |
| Data/ (.md sueltos) | ~1.200 |
| reviews/ | ~30.000 (auditorías previas y planes) |

`LICENSE` existe y declara MIT para código y CC BY 4.0 para datos derivados y documentación, con exclusión expresa de fuentes de terceros; coincide con §71.5 (L1560), §71.8 (L1618–1620) y README (L1780). El expediente `informe-tecnico-2026-11-27-iter3` tiene 15 ficheros; el subconjunto informe + forense + E1/E2 + V1–V9 suma exactamente 13, coherente con la afirmación de L1505.

### Environment

- requirements.txt: present, 12 dependencias fijadas a serie menor (L1560)
- pyproject.toml: absent
- environment.yml: absent
- Dockerfile: absent
- LICENSE: present, 14 líneas (MIT + CC BY 4.0)
- Other: `mkdocs.yml` (48 líneas), `.gitattributes` (LFS para SQLite y `.bin`), `.gitignore` (excluye `outputs/` —L45—, `site/` —L50—, `Data/_estado/` —L69—, `Data/Revolico/*.sqlite`, `Copias/`); `Auxiliares/.venv-py/` presente (885 MB); `Auxiliares/.venv` **ausente** (§67, L1487, declara retirado el entorno antiguo). `estado.duckdb` inexistente: §66 (L1479) y §6 de `ARQUITECTURA_DATOS` (L2242) atribuyen el bloqueo a `SIGILL`.

### Heavy artifacts in repo

| Path | Size | Type |
|---|---|---|
| `Data/Revolico/revolico.sqlite` | 847 MB | sqlite, no versionado; reconstruible desde chunks |
| `Data/Revolico/pipeline.sqlite` | 786 MB | sqlite, no versionado |
| `Data/Revolico/partes/` | 759 MB | copia partida anterior, no versionada |
| `Data/Revolico/chunks/` | ~811 MB | 82 × `.bin` de 10 MiB + `MANIFEST.json` |
| `Data/Revolico/pipeline_chunks/` | ~518 MB | 52 × `.bin` + `MANIFEST.json` |
| `Data/catalogos_concesionarios/` | 309 MB | 19 SQLite (11 concesionarios + 8 marketplaces) |
| `Data/analisis_rentabilidad/data/compacto/` | 28 MB | Parquet zstd + `MANIFEST.json` (849 MB → 27,5 MB declarados) |
| `Data/repos-autos-referencias/referencias_autos.sqlite` | 3,3 MB | sqlite con 25 tablas |
| `Data/apklis/` | 34 MB | APK + decompilado |
| `Data/dashboard.html` / `docs/dashboard.html` | 108 KB c/u | HTML autocontenido (doc: 107 KB, L2339) |
| `Data/mapas/mapa_ofline.html` | 4,7 MB | HTML con Plotly embebido |
| `INFORME_TECNICO.pdf` | 984 KB | PDF |

## Datasets

| Name | Source | ID | Publicly accessible | Notes |
|---|---|---|---|---|
| Revolico | scraping propio | `Data/Revolico/revolico.sqlite` | no | 10.419 anuncios / 1.014 autos según `MANIFEST.json`; 82 chunks verificados (L1361) |
| Marketplaces (8 sitios) | Autocubana, iTENCEL, etc. | `Data/catalogos_concesionarios/marketplaces/*.sqlite` | unknown | 8 BDs; 2.232 anuncios citados (L1635), 2.191 limpios en `kpis.csv` |
| Concesionarios (11) | sitios oficiales | `Data/catalogos_concesionarios/*.sqlite` | unknown | 11 BDs, 256 vehículos (L119–134) |
| ONEI 2014–2025 | ONEI | `Data/fuentes-oficiales/ONEI/` | yes | 12 anuarios, 233 archivos, `series_oficiales.csv`, 12 `INDICE.md` por año |
| TRMI elTOQUE | elTOQUE | `Anexos/Investigacion Cambios/trmi_USD.csv` | unknown | 112 KB; convención fija 930 CUP/USD en `config.py` (L938, L1696) |
| Parquet compacto / `price_history` | propio | `Data/analisis_rentabilidad/data/compacto/` | unknown | 716 precios declarados (L2178–2180); snapshots semanales pendientes |
| Referencias externas | repos de terceros | `Data/repos-autos-referencias/referencias_autos.sqlite` | unknown | 25 tablas; encuesta de 33 respuestas y 68 entrevistas (L1303–1305) |
| Mapa unificado | OSM, Kargalaya, webs | `Data/mapas/mapa_elementos.sqlite` | unknown | 131 gasolineras, 12 carga, 25 concesionarios, 22 talleres (L1213) |
| Circuitos eléctricos | Telegram público + APK | `Data/mapas/circuitos_estado.sqlite`, `Data/mapas/circuitos/` | unknown | 3 JSON de geometría; 40 mensajes / 35 circuitos (L1443) |
| Combustible | CIMEX / elToque / precios publicados | `Data/combustible/precios_combustible.sqlite` | unknown | 18 observaciones (20/08–18/11/2026), L1193 |
| Telegram | vista pública `t.me/s/` | `Data/integraciones/telegram/` | unknown | 119 canales, 54 anuncios; `telegram.sqlite` es puntero LFS de 135.168 B, no reconstruido (L996) |
| APK Circuitos Habana | APK de terceros | `Data/apklis/circuitos_habana.apk` | unknown | 2.473 puntos, 244 circuitos, 166 polígonos extraídos (L1443) |

## Tables

### Cuadro 1 — KPIs del mercado
- **Section**: `PRESENTACION_STORYTELLING.md`, «Anexo: cuadros y gráficos» (L1985)
- **Lines**: 1989–2003 (encabezado L1989; filas 1991–2003)
- **Columns**: Métrica, Valor
- **Rows**: 11
- **Claims supported** (preliminary): 2.191 anuncios limpios, 1.500 locales, 691 importación, mediana 21.500 USD; respaldo `outputs/tables/kpis.csv` (idéntico al texto vigente)

### Cuadro 2 — Mercado local e importación
- **Section**: ídem (L2005)
- **Lines**: 2007–2011
- **Columns**: Canal, Tipo, Anuncios, Mediana USD, Media USD
- **Rows**: 3
- **Claims supported** (preliminary): mediana importación 26.000 USD vs local usado 21.500 USD (`kpis_canal.csv`, coincide)

### Cuadro 3 — Pasajeros transportados (ONEI, millones)
- **Section**: ídem (L2013)
- **Lines**: 2015–2024
- **Columns**: Año, Total, En ómnibus
- **Rows**: 8 (2014–2025)
- **Claims supported** (preliminary): 781,1 M en 2025, −59 % frente a 2019 (`series_oficiales.csv`)

### Cuadro 4 — Seguridad vial (ONEI)
- **Section**: ídem (L2026)
- **Lines**: 2028–2034
- **Columns**: Año, Accidentes, Fallecidos, Lesionados
- **Rows**: 5 (2021–2025)
- **Claims supported** (preliminary): 7.552 accidentes y 751 fallecidos en 2025 (`series_oficiales.csv`)

### Cuadro 5 — Modelo de depreciación (coeficientes vigentes)
- **Section**: ídem (L2036)
- **Lines**: 2038–2047
- **Columns**: Término, Coeficiente, p_valor
- **Rows**: 8
- **Claims supported** (preliminary): «Ningún coeficiente resulta estadísticamente significativo» (`modelo_depreciacion.csv`, `modelo_resumen.txt`; coeficientes y p-valores coinciden)

### Tablas sin numerar citadas en el corpus

| § / archivo | Líneas | Contenido |
|---|---|---|
| `INFORME_TECNICO` §2 / §9 | 49–59, 121–135 | fases y 11 tiendas con filas |
| `INFORME_TECNICO` §7 / §13 | 105–111, 316–782 | búsquedas y registro de altas (centenares de filas) |
| `INFORME_TECNICO` §17 / §18 | 831–844, 852–865 | guía metodológica y auditoría de procedencia |
| `INFORME_TECNICO` §29 / §41–§42 | 1000–1007, 1188–1213 | backfill Telegram, gasolineras y capas del mapa |
| `INFORME_TECNICO` §71.1 / §71.7 | 1525–1534, 1570–1612 | baselines y mapa de 41 referencias |
| `ARQUITECTURA_DATOS` §2 / §4 | 2194–2203, 2223–2230 | 7 motores y 6 fases de migración |
| `AUTOMATIZACION` §2 / §6b | 2321–2335, 2399–2405 | 11 jobs y ancho de banda |
| `ALCANCE_Y_RETENCION` §2 | 2273–2280 | 6 hitos de retención |
| `Data/mapas/README` | 2488–2493 | capas y colores del mapa |

Backing CSV/TXT: 21 archivos en `Data/analisis_rentabilidad/outputs/tables/`; los citados por nombre existen (`kpis.csv`, `kpis_canal.csv`, `baselines.csv`, `modelo_muestra.csv`, `comparaciones.csv`, `modelo_resumen.txt`, `modelo_depreciacion.csv`, `rechazos.csv`, `descartes_marketplaces.csv`, `importacion_por_marca.csv`, `benchmark_result.csv`). Sin embargo `outputs/` está ignorado por Git (`.gitignore:45`). A diferencia de la pasada anterior, los valores vigentes **ya coinciden** con el texto: `kpis.csv` = 2.191/1.500/691, `baselines.csv` = 18.257,48 y 16.666,23 USD, `modelo_muestra.csv` = 591 (R² 0,1012) y 30 (R² 0,3191), `comparaciones.csv` H = 45,881, `anomalias.csv` = 93 filas, `infravalorados.csv` = 30, `benchmark_result.csv` = 115 grupos. Única divergencia local: §71.3 (L1544) y §71.4 (L1554) citan 28 observaciones para el modelo completo, mientras `modelo_muestra.csv` y §59/§71.1/§71.2 citan 30.

## Figures

### Gráfico 1 — Distribución de precios
- **Section**: Storytelling, «Gráficos» (L2053)
- **Rendered in document**: no — solo enlace a `outputs/charts/01_precios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): distribución de precios (§3)

### Gráfico 2 — Distribución por año
- **Section**: ídem (L2054)
- **Rendered in document**: no — enlace a `outputs/charts/02_anios.html`
- **Type**: histograma HTML/Plotly
- **Claims supported** (preliminary): composición por año

### Gráfico 3 — Top marcas
- **Section**: ídem (L2055)
- **Rendered in document**: no — enlace a `outputs/charts/03_marcas.html`
- **Type**: bar chart HTML/Plotly
- **Claims supported** (preliminary): 50 marcas distintas

### Gráfico 4 — Precio por tier
- **Section**: ídem (L2056)
- **Rendered in document**: no — enlace a `outputs/charts/04_tiers.html`
- **Type**: box plot HTML/Plotly
- **Claims supported** (preliminary): Kruskal-Wallis por `brand_tier` (L2136)

### Gráfico 5 — Precio vs km
- **Section**: ídem (L2057)
- **Rendered in document**: no — enlace a `outputs/charts/05_km_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): dispersión precio/kilometraje

### Gráfico 6 — Precio vs antigüedad
- **Section**: ídem (L2058)
- **Rendered in document**: no — enlace a `outputs/charts/06_edad_precio.html`
- **Type**: scatter HTML/Plotly
- **Claims supported** (preliminary): curva de valor / depreciación

Los 6 HTML existen en `Data/analisis_rentabilidad/outputs/charts/` (12–52 KB), en `docs/graficos/` y en `site/graficos/`; el corpus los anuncia como «apoyos» (L1987) pero no los incrusta. El panel autocontenido vigente es `Data/dashboard.html` (108 KB), copiado a `docs/dashboard.html` (L1435, L2339). El apéndice visual referido como `apendice.md` (L1817, L1871, L1889, L1905) existe como `docs/historia/apendice.md` (102 líneas, con anclas `#cuadro-1`…`#grafico-6`), no junto al storytelling de `Data/analisis_rentabilidad/`.

## Missing artifacts

### Lista de marcas con evidencia
- **Mentioned in document**: §48 (L1279): «La lista completa, con evidencia y conteos, está en `Data/analisis_rentabilidad/marcas_cuba.md`».
- **Found in repo**: no
- **Observation**: no existe `marcas_cuba.md` en ningún directorio del checkout. La segmentación premium/no premium sí está en el cuerpo (L1276–1277) y en `config.py` (tiers `premium`/`medio`/`económico`), pero el archivo de respaldo con evidencia y conteos citado está ausente.

### Entorno Python antiguo
- **Mentioned in document**: §6 (L90, L97): «Se creó `Auxiliares/.venv` con patchright 1.64.4, PyPasser 1.1.0…».
- **Found in repo**: no
- **Observation**: solo permanece `Auxiliares/.venv-py/` (885 MB, el que usan los comandos vigentes de L1652–1654 y L1560). El §67 (L1487) declara retirado «el entorno de Python antiguo e inservible (1,7 GB)», de modo que la ruta citada en infraestructura describe un estado superado. Nota: `Data/mapas/README.md` (L2500–2501) todavía muestra comandos con `.venv/bin/python`.

### Aviso periódico de Revolico
- **Mentioned in document**: §27 (L977): «`revolico-aviso.timer` avisa cada 10 minutos mediante `revolico-aviso.py`…».
- **Found in repo**: no
- **Observation**: no hay `revolico-aviso.py` en el checkout ni unidad `revolico-aviso.*` en `~/.config/systemd/user/` (los timers activos son los cinco `precio-*` más `precio-revolico` y `precio-push-progreso`). Sí existe `Auxiliares/herramientas/aviso_revolico.py` (8 KB) y `Data/Revolico/progreso.md` (L978), generado ahora por esa ruta. El nombre con guion citado no es inspeccionable.

### Copia de seguridad de iTENCEL
- **Mentioned in document**: §58 (L1405): «se hizo copia de seguridad de `itencel.sqlite` antes de escribir (`itencel.sqlite.bak-20261123`)».
- **Found in repo**: no
- **Observation**: la BD `Data/catalogos_concesionarios/marketplaces/itencel.sqlite` existe (54 MB) y registra 961 anuncios, pero el `.bak-20261123` no. El §67 (L1487) consigna que la copia de seguridad se quitó en la optimización de espacio. El hecho queda documentado, pero el artefacto ya no es verificable.

### Paquete de auditoría a dos años (diferido)
- **Mentioned in document**: `AUTOMATIZACION` §3 (L2351), §5 (L2370, L2373): «LFS con ledger `_state/lfs_push_ledger.jsonl`…», «Un snapshot Parquet inmutable por semana (`snapshots/YYYY-Www/`) con puntero `LATEST.json`…», «`DICCIONARIO.md` y `LIMITACIONES.md`…».
- **Found in repo**: no
- **Observation**: no existen `Data/analisis_rentabilidad/snapshots/`, `LATEST.json`, `DICCIONARIO.md`, `LIMITACIONES.md` ni `Data/_state/lfs_push_ledger.jsonl`. El propio §6 (L2391) declara el ledger y la unificación de chunks como pendientes, pero §5 los presenta como ya guardados. Lo que sí existe es `Data/_state/watermarks.json`, `Data/_estado/alertas.jsonl`, `Data/_estado/salud.json`, los manifiestos de chunks y `Data/auditoria/SALUD.md`.

### Apéndice visual en la ruta del storytelling
- **Mentioned in document**: `PRESENTACION_STORYTELLING.md` (L1817): «*Apoyo: [Cuadro 3](apendice.md#cuadro-3).*» (ídem L1871, L1889, L1905, L1925, L1943).
- **Found in repo**: sí, en otra ruta
- **Observation**: el enlace relativo `apendice.md` no resuelve desde `Data/analisis_rentabilidad/PRESENTACION_STORYTELLING.md`, porque allí no hay tal archivo. El apéndice sí existe como `docs/historia/apendice.md` (102 líneas, anclas `#apoyos`, `#cuadro-1`…`#cuadro-5`, `#grafico-1`…`#grafico-6`) y está declarado en `mkdocs.yml:33` y en `docs/historia/index.md`. Es una discrepancia de ubicación, no una ausencia: el sitio publicado resuelve los enlaces; la fuente Markdown auditada no.

### Skills de redacción declaradas
- **Mentioned in document**: §55 (L1377): «Las skills `technical-writing`, `readme-writing`, `diataxis-docs`, `marketing-copy` y `pptx` quedaron instaladas y activas…».
- **Found in repo**: no
- **Observation**: no aparecen en `~/Utilidades/ai-skills/skills/` (solo `distill`, `ingest`, `pull`, `review`, `sota`) ni en `~/.config/opencode/skills/` o `~/.claude/skills/`. El resultado de su uso (README, storytelling, sitio MkDocs, apéndice) sí está en disco; las propias skills no son artefactos verificables en este checkout.

### Estado DuckDB (diseño, no implementado)
- **Mentioned in document**: `ARQUITECTURA_DATOS` §3 (L2210): «`estado.duckdb` # watermark + kpi_mes + benchmark_result», dentro del bloque «Diseño propuesto».
- **Found in repo**: no
- **Observation**: el propio documento lo enmarca como diseño de las fases 2–3 (L2227–2228) y §6 (L2242) explica que `import duckdb` falla con `SIGILL` en esta CPU, por lo que la Fase 1 se hace con pyarrow/pandas. Su ausencia es coherente con el texto y no constituye una contradicción, pero cualquier lector que busque el archivo citado no lo encuentra.

### Unidades systemd (fuera del checkout)
- **Mentioned in document**: §64–§66 (L1461, L1469, L2324, L2389).
- **Found in repo**: no aplica; fuera del checkout
- **Observation**: en `~/.config/systemd/user/` están los cinco timers `precio-{circuitos,calidad,salud,analisis,sitio}`, `precio-revolico` y `precio-push-progreso`, activos según `systemctl --user list-timers`; también hay unidades `precio-push-*`, en tensión con «ningún job de recolección hace `git push`» (L2317). No hay `revolico-aviso.timer`. Las rutas `~/Utilidades/Leyes/gaceta_catalog.json` (L145) y `~/Utilidades/HerramientasScraping/_clone_log.tsv` (L79) sí existen.

## Code-to-document mapping (when discernible)

| Document component | Repo location |
|---|---|
| Informe técnico (10 bloques) | `INFORME_TECNICO.md`, `INFORME_TECNICO.pdf` |
| README / quickstart | `README.md`, `requirements.txt`, `LICENSE` |
| Esquema y pipeline de Revolico | `Auxiliares/herramientas/scrape_revolico_pipeline.py`, `limpiar_revolico.py`, `db_chunks.py` |
| Chunks y reconstrucción | `Data/Revolico/chunks/MANIFEST.json`, `pipeline_chunks/MANIFEST.json` |
| Análisis, KPIs y modelos | `Data/analisis_rentabilidad/scripts/*.py`, `outputs/tables/`, `MODELOS_Y_FUNCIONES.md` |
| Storytelling y cuadros/gráficos | `PRESENTACION_STORYTELLING.md`, `docs/historia/apendice.md`, `outputs/charts/01…06_*.html` |
| Panel autocontenido y sitio | `Data/dashboard.html`, `docs/dashboard.html`, `mkdocs.yml`, `site/` |
| Marcadores KPI | `Auxiliares/herramientas/actualizar_numeros.py`, `outputs/tables/kpis.csv` |
| ONEI y series oficiales | `Data/fuentes-oficiales/ONEI/`, `series_oficiales.csv`, `ANALISIS_DATO.md` |
| Mapa, talleres y circuitos | `Data/mapas/mapa_elementos.sqlite`, `mapa_ofline.html`, `circuitos_estado.sqlite` |
| APK de Circuitos Habana | `Data/apklis/circuitos_habana.apk`, `analisis_circuitos_habana.md` |
| Referencias numeradas (41) | `Data/referencias.md`, `reviews/informe-tecnico-2026-11-27.e2-literature.md` |
| Auditoría de fuentes y novedades | `Data/auditoria-fuentes-2026-11-23.md`, `Data/auditoria-fuentes-contenido.md`, `Data/novedades-fuentes-2026-11-23.md` |
| Lista de marcas con evidencia | not located (`marcas_cuba.md` ausente) |
| Copia de seguridad de iTENCEL | not located (`.bak-20261123` ausente) |
| DICCIONARIO / LIMITACIONES / LATEST | not located (diseño pendiente, L2370–2373) |
| Skills de redacción | not located (L1377) |
