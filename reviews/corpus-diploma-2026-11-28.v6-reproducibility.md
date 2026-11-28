---
type: audit-artifact
phase: v6-reproducibility
slug: corpus-diploma-2026-11-28
generated_at: 2026-11-28T16:28:21-05:00
audited_document: /home/thony70807/Proyectos/El precio de moverse en Cuba/.playground/audit-cache/corpus-diploma-2026-11-28/corpus-diploma-2026-11-28.text.md
language: es
level: diploma
---

# V6 — Reproducibilidad

Alcance: se evaluaron los 10 bloques `# ARCHIVO:` del corpus unificado (L1–2584) contra **únicamente las filas `diploma`** de `level-criteria.md`: `V6.documentation.diploma`, `V6.environment.diploma`, `V6.determinism.diploma`, `V6.entry_points.diploma` y `V6.data_availability.diploma`. Se leyó íntegramente `reviews/corpus-diploma-2026-11-28.e3-artifacts.md` y se contrastaron las rutas citadas con el checkout `/home/thony70807/Proyectos/El precio de moverse en Cuba`. Las referencias `L…` son del texto cacheado. No se aplican los criterios `master`, `phd` ni `paper` (p. ej. pin.patch, lockfile, consistencia semilla código↔documento, url/licencia de datos, `V6.tests`, que a nivel diploma no se exige).

## Hallazgos

### F-V6-001 — README nombra el proyecto y declara cómo ejecutar el experimento principal

El bloque `README.md` (L1619–1774) abre con «# El precio de moverse en Cuba» (L1621) y ubica el repositorio en `https://github.com/CarlosAntonioAceaJimenezCD/el-precio-de-moverse-en-cuba` (L1625). La sección «Quickstart» (L1635–1653) da tres comandos ejecutables desde la carpeta del proyecto: `python3 -m venv Auxiliares/.venv-py` (L1640), `Auxiliares/.venv-py/bin/pip install -r requirements.txt` (L1641) y `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py` (L1642), seguidos de las etapas esperadas `INGESTA`, `LIMPIEZA`, `EDA`, `STATS` y `BENCHMARK` (L1645) y de las tres salidas que se actualizan (L1647–1651). El criterio `V6.documentation.diploma` se lee: «README naming the project + how to run the main experiment»; ambos elementos están presentes en el bloque auditado. `E3 §Documentation` registra `README.md` con ~116 líneas y verificado en disco. La mención a `Auxiliares/.venv` de §6 (L90, L232) pertenece a otro bloque y `E3 §Missing artifacts` la marca como retirada; la instrucción de ejecución del README emplea `.venv-py`, que `E3 §Environment` confirma presente.

— polarity: positive · confidence: high · related: [[#C021]] · criteria: V6.documentation.diploma

### F-V6-002 — Archivo de dependencias presente e invocado en la secuencia de instalación

El Quickstart instala explícitamente desde `requirements.txt` (L1641) y la «Estructura» lo lista en la raíz junto a `README.md` e `INFORME_TECNICO.md` (L1659). El §71.5 añade: «Las dependencias están fijadas a serie menor en `requirements.txt`» (L1552). `E3 §Environment` confirma `requirements.txt` presente (356 B, 12 dependencias activas con operador `~=`) y `E3 §Code-to-document mapping` empareja «README / quickstart» con `README.md` y `requirements.txt`. El criterio `V6.environment.diploma` exige «Dependencies file present (requirements.txt / pyproject.toml / environment.yml) even if loosely versioned»; el archivo existe y el documento declara su uso, sin que se requiera aquí lockfile, `pyproject.toml` ni fijado completo.

— polarity: positive · confidence: high · related: [[#C021]] · criteria: V6.environment.diploma

### F-V6-003 — Semilla mencionada en el documento en dos bloques distintos

El §71.5 «Protocolo, semillas y reproducción» declara: «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga a cada etapa por la variable de entorno `PROYECTO_SEED`; antes se declaraba sin efecto» (L1550–1552), y su versión en inglés afirma «The seed is declared and propagated to every stage» (L1554). `Data/AUTOMATIZACION.md` la repite: «La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga por la variable `PROYECTO_SEED`; solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas» (L2313). El criterio `V6.determinism.diploma` pide solo «Seeds mentioned in document; presence in code optional»; la semilla aparece con valor numérico y nombre de variable en dos bloques del corpus. La expresión «se propaga a cada etapa» (L1552) y «solo el bootstrap … la consume» (L2313) difieren en alcance, y el término «semillas» en L1366 designa las URLs semilla de los marketplaces, no la semilla aleatoria; ninguna de las dos cosas afecta al requisito diploma de mención documental.

— polarity: positive · confidence: high · related: [[#C063]] · criteria: V6.determinism.diploma

### F-V6-004 — Punto de entrada identifiable desde el README y desde el §71.5

El tercer comando del Quickstart invoca `Data/analisis_rentabilidad/scripts/run_all.py` (L1642) y el §71.5 lo nombra como «Comando único: `Auxiliares/.venv-py/bin/python Data/analisis_rentabilidad/scripts/run_all.py`» (L1552), añadiendo otros puntos de entrada: `generar_dashboard.py --solo-si-cambia`, `exportar_parquet_compacto.py --tablas ...`, `db_chunks.py split|verify|assemble` y `generar_sitio_mkdocs.py` (L1552). El README también documenta `db_chunks.py verify` y `assemble` (L1695–1700) y las tres invocaciones de `generar_sitio_mkdocs.py` / `mkdocs build` / `mkdocs serve` (L1706–1710). `E3 §Entry points` inventaría nueve scripts con sus argumentos. El criterio `V6.entry_points.diploma` exige «At least one entry-point script identifiable from documentation or filename»; `run_all.py` cumple por documento y por nombre de archivo.

— polarity: positive · confidence: high · related: [[#C030]] · criteria: V6.entry_points.diploma

### F-V6-005 — Conjuntos de datos nombrados con su fuente en la tabla «Fuentes de datos»

La sección «Fuentes de datos» del README (L1674–1684) nombra cinco grupos con su procedencia: «Marketplaces | Autocubana, iTENCEL, Cogetucarro, Cubisima, Timbirichi, Carros.com, Apululu, VentaCuba | 2.232 anuncios» (L1678), «Concesionarios | BDC One, Dongfeng, Changan, Chinautos, MCV, Finauto, ATR Export y otros | 256 vehículos» (L1679), Revolico («`autos` (tabla canónica)», L1680), «Referencias externas | Repos ICD, AutosxCuba, Mercado-automotriz y otros» (L1681) y «Oficiales | ONEI, Gaceta Oficial 65/2026, BCC, elTOQUE» (L1682), con la TRMI de elTOQUE fechada el 18/11/2026 (L1684). El corpus añade las rutas de los anuarios «los 12 anuarios del ONEI (2014–2025)» (L1632, L1664) y la reconstrucción de las SQLite desde `Data/Revolico/chunks/MANIFEST.json` (L1692, L1695–1699). `E3 §Datasets` recoge nueve conjuntos con columna «Source» (Revolico, 8 marketplaces, 11 concesionarios, ONEI 2014–2025, TRMI elTOQUE, Parquet compacto, referencias externas, mapa unificado y circuitos). El criterio `V6.data_availability.diploma` se limita a «Datasets named with source»; la tabla L1676–1682 nombra conjuntos y fuentes, sin que se exijan aquí URL, versión pinneada ni licencia.

— polarity: positive · confidence: high · related: [[#C049]], [[#C051]] · criteria: V6.data_availability.diploma

## Resumen

- Cinco hallazgos positivos, uno por cada fila `diploma` aplicada: README con ejecución, `requirements.txt`, semilla en el documento, `run_all.py` como punto de entrada y datasets con fuente.
- Ningún hallazgo negativo dentro de este alcance: las ausencias registradas en `E3 §Missing artifacts` (`Auxiliares/.venv`, `marcas_cuba.md`, `revolico-aviso.py`, `.bak-20261123`, paquete `DICCIONARIO`/`LIMITACIONES`/`LATEST.json`) corresponden a criterios de nivel superior o a otras dimensiones, no a los cinco requisitos diploma.
- Los únicos matices observados son internos al corpus —`.venv` retirado frente a `.venv-py` vigente (L90/L232 vs L1640) y alcance distinto de la propagación de la semilla (L1552 vs L2313)— y no alteran el cumplimiento del nivel diploma.
