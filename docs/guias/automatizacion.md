El uso de IA en redacción, código y auditoría se declara en §69 del `INFORME_TECNICO.md`.

# Automatización sin mantenimiento diario (23/11/2026)

Objetivo: que una persona abra el proyecto **dos años después** y lo encuentre como fuente confiable, sin haber tenido que hacer mantenimiento diario.

## 1. Principio: tres carriles desacoplados

**Recolectar → procesar → publicar.** Ningún job de recolección hace `git push`; ningún push dispara scrapers. Así un fallo de red no contamina los datos y un fallo de datos no bloquea la publicación.

## 2. Periodicidad realista

| Job | Frecuencia | Por qué |
|---|---|---|
| Radar Telegram (circuitos y anuncios, 2–3 páginas) | Diario | La vista pública solo conserva mensajes recientes |
| Descubrimiento de Revolico | Cada 30 minutos | Timer `precio-revolico.timer`, 3 páginas, sin `git push` |
| Drenaje de Revolico | Cada 5 minutos | Timer `precio-revolico-colas.timer`, 4 descargadores, comparte lock |
| Snapshots de precio (`price_history`) | Semanal, tras Revolico | series mensuales previstas; aún no hay estimación temporal publicada |
| Marketplaces (8 sitios) | Semanal | Más frecuencia aumenta bloqueos sin señal nueva |
| TRMI / tipo de cambio | Semanal, con fecha de vigencia | Evita el `FX=930` clavado en `config.py` |
| ONEI | Trimestral | Los anuarios son estáticos |
| `run_all.py` | Semanal, tras los snapshots | Recomputa desde Parquet y actualiza los números de los documentos |
| Sitio MkDocs | Semanal, tras el análisis | Publica auditoría junto a los KPIs |
| Validación de calidad + `SALUD.md` | Diario | Dead-man's switch visible en el repo |
| Metadatos pequeños a Git | Diario | Separado de los binarios grandes |
| Publicación LFS | Bajo demanda | Chunks de 10 MiB reanudables; push por bloques cuando hay cambios |

**Contrapresión:** el pipeline no supera `--max-en-vuelo` (50 anuncios sin commitear); el descubrimiento y la descarga esperan a que el procesamiento y el commit drenen. Las decisiones se vuelcan cada 20 s aunque no haya anuncios nuevos, y los estados en vuelo de corridas anteriores se recuperan al arrancar.

Todo se programa en **UTC**, con `Persistent=true` y `RandomizedDelaySec=5m` para recuperarse tras apagones sin picos de carga. La semilla `SEED = 20261127` está declarada en `run_all.py` y se propaga por la variable `PROYECTO_SEED`; solo el bootstrap de `03c_comparaciones.py` la consume, porque las demás etapas son deterministas.

### Panel interactivo autocontenido

`generar_dashboard.py` produce un único `Data/dashboard.html` con gráficos, mapa de servicios y mapa de circuitos. No usa CDN ni bibliotecas externas: vanilla JS + SVG, con fecha tomada de los datos para que sea idempotente. Medición antes/después: antes hacían falta los 6 HTML de Plotly (168 KB) más ~4,5 MB de JavaScript remoto por visita, y el mapa suelto pesaba 4,7 MB sin publicar en el sitio; ahora un solo archivo de **107 KB** sin peticiones externas funciona por `file://` y en 3G. Se regenera desde `run_all.py`, desde el job de circuitos y desde `sitio_build.sh`; `generar_sitio_mkdocs.py` lo copia a `docs/dashboard.html` y lo añade al menú. Pruebas: `Auxiliares/herramientas/test_dashboard.py`.

### Números que se actualizan solos

`README.md`, el storytelling, el análisis de alcance y el inventario de modelos llevan un marcador oculto `<!-- kpi:clave -->` justo antes de cada cifra. Al terminar `run_all.py`, `actualizar_numeros.py` lee los CSV y las bases vigentes y reemplaza **solo el número**, conservando las palabras de alrededor. El modo `--check` avisa sin escribir, y las pruebas de regresión viven en `probar_actualizar_numeros.py`. No hay que editar las cifras a mano.

## 3. Idempotencia y reanudación

- Envoltorio único `Data/_state/run_step.sh <job> <comando>` con `flock`, `timeout`, estado atómico (`tmp` + `mv`) y `heartbeat_utc`.
- Claves por fuente: Revolico `id`; marketplaces URL canónica; Telegram `tg_<canal>_<id>`; snapshots `(id, fecha_lectura)`; LFS SHA-256 del chunk.
- Marcas de agua en `Data/_state/watermarks.json`, escritas solo tras verificar la salida.
- SQLite copiado con `Connection.backup()`, nunca con `cp` si hay WAL.
- LFS con ledger `_state/lfs_push_ledger.jsonl`: un objeto que falla 3 veces se cuarentena y alerta, pero no detiene a los demás. El push del ref solo cuando no queden pendientes.
- `loginctl enable-linger` **ya ejecutado** (Linger=yes) y timers `Persistent=true`: los jobs sobreviven al logout y recuperan el ciclo perdido tras un apagón.
- `StartLimitBurst=3` y `OnFailure` para que un job roto no se convierta en un `Restart=always` infinito (el servicio `push-final` con 8 reinicios fue detenido).

## 4. Calidad y alertas

1. **Ingesta:** columnas obligatorias, tipos, `price_usd > 0`, año 1990–`YEAR_MAX`, km ≤ 600.000, monedas permitidas, claves únicas.
2. **Entre etapas:** conteos por fuente dentro de ±40 % de la mediana de las últimas 8 corridas; frescura < 10 días; presencia de las 8 marketplaces y Revolico.
3. **Publicación:** `mkdocs build --strict`, KPIs no vacíos, snapshot semanal reciente.

Los registros inválidos van a **cuarentena** (`Data/_cuarentena/<fecha>/`), nunca se borran. Si el ratio de rechazo > 10 % el job falla; entre 5 y 10 % solo avisa. `Data/_estado/salud.json` y `Data/auditoria/SALUD.md` muestran el estado por job; `alertas.jsonl` deduplica por job/día. Si un job supera 2× su periodo sin éxito, aparece `ALERTA.stale`: quien abra el repo en 2028 lo ve sin correo ni webhook.

## 5. Auditoría a dos años

Se guarda, en UTC y con hashes:

- `Data/analisis_rentabilidad/VERSIONES.json`: Python real del entorno, **dependencias instaladas** (`pip freeze`, 61 paquetes), hash de `config.py`, `commit` de generación y **`commit_resultados: 1e17e7e`** con nota explícita de que el commit de generación no es el que produjo las cifras. `requirements.txt` fija series menores (`~=`); el estado exacto está en `VERSIONES.json`, no en un lockfile separado.
- `Data/analisis_rentabilidad/manifiesto_ejecucion.jsonl`: una línea por corrida con commit de generación, commit de resultados, Python, SHA de los 8 scripts, entradas y salidas SHA-256, número de filas por CSV, métricas de calidad de `tests.csv`, semilla, `watermark_antes` y estado.
- `Data/_state/watermarks.json`, `Data/_estado/salud.json` y `Data/_estado/alertas.jsonl` (el estado por job, con `last_success` y fallos consecutivos, vive en `Data/_state/`).
- **Snapshot semanal implementado (huellas):** `Auxiliares/herramientas/snapshot_semanal.py` escribe `Data/snapshots/YYYY-Www/SNAPSHOT.json` con SHA-256 de la copia compacta, KPIs, tests, watermarks y referencias, más `Data/snapshots/LATEST.json`. Es inmutable: no sobrescribe la semana existente. El usuario decide cuándo invocarlo; la cadencia automática no se activó sin su pedido. **Sigue pendiente el snapshot Parquet íntegro** (104 semanas ≈ 2 años) por su costo de espacio; la copia versionada es `data/compacto/` y su refresco es manual.
- `Data/analisis_rentabilidad/requirements.lock.json`: dependencias exactas del entorno real (`VERSIONES.json`); `requirements.txt` mantiene las series menores `~=`.
- `PYTHONHASHSEED`: `run_all.py` lo fija al mismo valor que `PROYECTO_SEED` para todos los subprocess. La semilla se documenta en §71.5.

**Decisión sobre `chunks/` LFS (pregunta abierta, resuelta el 03/12/2026):** se **conserva el snapshot verificado** de 82 chunks Git LFS (`Data/Revolico/chunks/MANIFEST.json`, `db_chunks.py verify` → `OK (82 chunks)`) como fuente de reconstrucción del estado del 20/11/2026. **No se regeneran los ~900 MB** mientras la extracción de Revolico esté detenida a petición del usuario; regenerar no añade información y rompe el principio de snapshot inmutable. Si en el futuro se reanuda la captura, se publica un snapshot **nuevo** con fecha distinta, nunca se sobrescribe el actual.

**Decisión sobre `revolico_parts_*` (03/12/2026):** existían 13 carpetas `Data/Revolico/revolico_parts_*` con **92 archivos versionados** (corrección: un conteo anterior con `git ls-files 'revolico_parts_*'` dio 0 por patrón de ruta, no por falta de seguimiento). Eran restos de directorios temporales, no el estado vivo: `actualizar_revolico.py` los crea con `TemporaryDirectory` y el repositorio los conservaba como piezas intermedias. **Se borraron las 13 carpetas con autorización explícita del usuario el 03/12/2026.** La base `Data/Revolico/revolico.sqlite` permanece íntegra (10.694 anuncios) y los 82 chunks LFS verifican `OK`; **no se rehace la base** porque el cambio no afecta su estructura. El test `test_publicar_seguro.sh` crea ahora su propio derivado temporal en lugar de depender de una carpeta real. `Data/Revolico/snapshots/ultimo.json` es un puntero separado del `LATEST.json` semanal pendiente. `outputs/` sigue gitignored por ser derivado regenerable.
- `price_history` en SQLite (`Data/Revolico/revolico.sqlite`): el activo más valioso para 2028.
- `Data/Revolico/chunks/MANIFEST.json` y `Data/Revolico/pipeline_chunks/MANIFEST.json` con `source_sha256`, offsets y generador.
- `Data/analisis_rentabilidad/DICCIONARIO.md` y `LIMITACIONES.md`: semántica de campos, URL de origen y límites conocidos.

**Regla de oro:** un snapshot se escribe una vez y nunca se sobrescribe; el estado actual es un puntero. Así se puede reconstruir qué se sabía en cualquier fecha.

## 6. Estado de implementación

**Ya hecho (23/11/2026):**
- `loginctl enable-linger thony70807` → **Linger=yes**: los timers corren aunque cierres sesión.
- Servicio `push-final` con 8 reinicios sin progreso: **detenido**.
- `Data/_state/run_step.sh`: `flock` por job, `timeout`, estado JSON atómico con `last_success`, `last_failure` y `fallos_consecutivos`.
- Wrappers `job_circuitos.sh`, `job_calidad.sh`, `job_salud.sh`, `job_analisis.sh`, `job_sitio.sh`.
- `validar_calidad.py`: 6 reglas, cuarentena en `Data/_cuarentena/`, umbral 10 %. Corrida vigente: 2.218 filas limpias, 0 inválidos; la corrida de 2.174 filas quedó registrada como estado anterior.
- `salud.py`: `Data/_estado/salud.json`, `Data/auditoria/SALUD.md`, `alertas.jsonl` y `ALERTA.stale`.
- Capturador de circuitos con **ETag / Last-Modified** (HTTP 304 = sin descarga) y evidencia en estado HTTP.
- Timers `precio-{circuitos,calidad,salud,analisis,sitio}.{service,timer}` creados, verificados con `systemd-analyze verify`, habilitados y activos.

**Pendiente (fase siguiente):** ledger LFS, unificación de `chunks/` con `partes/` y estimación temporal con la serie mensual; los timers de Revolico y circuitos ya están activos y no hacen push.

## 6.1. Internet y ancho de banda

**Sin internet no se puede scrapear**: la recolección necesita red. Lo que sí es posible es que ocurra **sin que tú estés presente ni conectado a la sesión**: `linger=yes` mantiene el gestor de usuario y los timers son `Persistent=true`, así que si el equipo estaba apagado o sin red, systemd dispara el ciclo pendiente al volver y `SALUD.md` registra el periodo perdido.

Consumo estimado con las peticiones condicionales ya implementadas:

| Job | Frecuencia | Sin cambios (304) | Con cambios |
|---|---|---:|---:|
| Circuitos (2 páginas) | Diario | ~2–5 KB/día | ~220 KB/día |
| Marketplaces (8 sitios, 2 páginas) | Semanal | ~20–50 KB/semana | ~1,5 MB/semana |
| Revolico incremental | Semanal | ~0,5 MB/semana | ~10–20 MB/semana |
| **Total estimado** | — | **~2–3 MB/mes** | **~56–100 MB/mes** |

Son estimaciones de diseño, no mediciones de facturación. El punto clave: con ETag/Last-Modified el coste de **comprobar** si hay novedades es despreciable; el ancho de banda se gasta solo cuando el contenido cambia. Para reducirlo más: limitar páginas por sitio, programar de madrugada y guardar solo HTML que cambió. Cada fase tiene criterio de «listo» medible en el informe técnico.

## 6.2. Publicar sin subir cientos de MB

El capturador escribe `Data/Revolico/revolico_parts_*/` con partes de 16 MiB de la base viva. Son **derivados de trabajo**: se reconstruyen desde `chunks/*.bin` (Git LFS) y no se versionan. Un `git add -A` los metió una vez como blobs crudos (896 MiB) y la subida se truncó a mitad. Hay tres barreras:

1. `.gitignore` excluye `Data/Revolico/revolico_parts_*/`. No aparecen en `git status` ni entran con `git add -A`.
2. `Auxiliares/herramientas/hooks/pre-commit`, instalado como symlink en `.git/hooks/pre-commit`, rechaza esa ruta aunque se fuerce con `git add -f` y rechaza cualquier commit cuyos blobs superen 32 MiB. El umbral se fijó midiendo el blob legítimo más grande del repositorio: 28,3 MB (anuario del ONEI). Los punteros LFS pesan ~130 B, así que pasan sin problema. El guardia tarda ~12 ms y no toca `core.hooksPath`, por lo que los hooks de Git LFS siguen activos.
3. `Auxiliares/herramientas/publicar.sh "mensaje"` hace `git add` solo de texto, código y configuración, ejecuta el guardia, commitea y pushea. Si se le pasan rutas, usa solo esas.

```bash
Auxiliares/herramientas/publicar.sh "docs: tema"
Auxiliares/herramientas/publicar.sh "datos: tema" ruta/a/archivo.csv
```

En un clon nuevo hay que reinstalar el symlink: `ln -s ../../Auxiliares/herramientas/hooks/pre-commit .git/hooks/pre-commit`. Para publicar datos grandes se usa `db_chunks.py split` → `Data/Revolico/chunks/*.bin` con LFS y su `MANIFEST.json`, nunca las carpetas de trabajo.

`precio-push-migas.service` quedó inactivo con un override que lo deja en `/bin/true`: su script original terminaba en `git reset --hard` y podía descartar trabajo local. Se revierte borrando `~/.config/systemd/user/precio-push-migas.service.d/override.conf`.

Prueba sin red: `bash Auxiliares/herramientas/test_publicar_seguro.sh` verifica las cuatro barreras.

## 6.3. Recolección activa de anuncios

Dos carriles que comparten el lock de SQLite:

- **Descubrimiento** (`precio-revolico.timer`, a las :05, :15, :25, :35, :45 y :55, sin límite de reloj): `--descubrir --max-pages 1` recorre la página más reciente y encola los enlaces. No descarga, no inserta en `anuncios`/`autos` y no genera partes. `job_revolico.sh` pone `TIMEOUT=0` y la unidad `TimeoutStartSec=infinity`: el job termina por trabajo, no por tiempo. Si la cola ya tiene 50 anuncios en vuelo, `discover()` devuelve el control en vez de esperar sin tope; así el drenador puede commitear y el siguiente disparo vuelve a buscar más. `LOCK_WAIT=240` evita que se omita cuando el drenador aún tiene el lock.
- **Drenaje** (`precio-revolico-colas.timer`, cada 10 min, `TIMEOUT=1800`, `TimeoutStartSec=32m`): `--solo-colas` descarga, clasifica, commitea y solo rehace las copias de 915 MB si procesó algo. El timeout alto es red de seguridad; la condición real de salida es «colas vacías». Corrida verificada: 42 enlaces, 1 anuncio nuevo, 285 s, pico 1,5 G, `rc=0`, temporales limpios.

Antes el descubrimiento descargaba y generaba partes dentro de un plazo fijo de 300 s: recibía TERM a los 300 s y KILL a los 330 s (`rc=137`), dejaba un directorio temporal de ~200 MB por intento y llevaba desde el 30/11 sin descubrir páginas nuevas. El reloj ya no es el criterio de parada: lo es la contrapresión (`MAX_EN_VUELO=50`). `systemd` no acepta `TimeoutStartSec=0` para desactivar el límite en esta versión: hay que escribir `infinity`.

Prueba sin red: `bash Auxiliares/herramientas/test_descubrimiento_activo.sh` (7 comprobaciones, incluida la simulación de cola llena).

## 7. Límites que hay que aceptar

La vista pública de Telegram es un **radar de novedades**, no una serie histórica: ~20 mensajes por página, ventana de ~8 días, sin garantía de ediciones o borrados. Los selectores y la tasa de cambio envejecen: la automatización avisa y degrada con elegancia, pero no sustituye una revisión trimestral de 30 minutos. Eso, escrito aquí, es parte de que el proyecto sea confiable en 2028.
