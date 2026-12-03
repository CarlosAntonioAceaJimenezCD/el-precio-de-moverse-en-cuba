# Diccionario de datos / Data dictionary

Generado el 02/12/2026. Describe los campos de los archivos que produce el
pipeline de `Data/analisis_rentabilidad/`, la URL de origen declarada en el
proyecto y las constantes de `config.py`. Los límites conocidos de cada campo
están en `LIMITACIONES.md`. Todo se regenera con el comando único
(`cd Auxiliares && .venv-py/bin/python ../Data/analisis_rentabilidad/scripts/run_all.py`);
los CSV de `outputs/` no se versionan (están en `.gitignore`) porque son
derivados regenerables.

## 1. Fuentes de origen (URL declarada en el repositorio)

| Fuente | URL | Qué aporta |
|---|---|---|
| Revolico | `https://www.revolico.com` | base principal de anuncios (`Data/Revolico/revolico.sqlite`) |
| 8 marketplaces y concesionarios | la URL de cada anuncio vive en la columna `url`; los catálogos descargados están en `Data/catalogos_concesionarios/marketplaces/*.sqlite` (apululu, autocubana, carroscom, cogetucarro, cubisima, itencel, timbirichi, ventacuba) | precios pedidos y catálogos de referencia |
| TRMI de elTOQUE (informal) | `https://www.dolar-app.com/cu` (atribución registrada en `config.py`, `FX_NOTE`) | tasa de conversión 930 CUP/USD del 18/11/2026 |
| ONEI | `http://www.onei.gob.cu/cuba` | anuarios estadísticos (contexto, no precios) |
| Banco Central de Cuba (API) | `https://api.bc.gob.cu/v1/tasas-de-cambio/activas` | referencia oficial de contraste; **nunca** se usa para convertir precios |
| Gaceta Oficial | sin URL: edición oficial descargada, ver `Data/investigacion-mercado-automotor-cuba.md` | Decreto 163/2026 y resoluciones |

## 2. `data/listings_clean.parquet` (2.218 filas en la corrida del 27/11/2026)

Salida de `01_ingest.py` + `02_clean.py`. Reglas de limpieza: precio entre 200
y 250.000 USD, año entre 1990 y 2027, título válido, kilometraje ≤ 600.000 km;
los descartes se guardan con su motivo en `outputs/tables/rechazos.csv`. Se
eliminan duplicados por (`brand`, `model`, `year`, `mileage_km`, `price_usd`,
`source_type`, `canal`), quedando el último.

| Campo | Semántica |
|---|---|
| `source`, `source_id` | catálogo de origen (p. ej. `revolico`, marketplace) e id del anuncio en él |
| `url` | URL del anuncio; es la referencia de origen fila por fila |
| `title`, `description` | título y descripción tal como el vendedor los publicó |
| `price`, `currency` | precio y moneda anunciados, sin convertir |
| `price_usd` | precio convertido a USD con `config.FX` (TRMI 930 CUP/USD del 18/11/2026; EUR y MLC con su TRMI del mismo día) |
| `canal` | `local` (mercado interno) o `importacion` (sitios que publican oferta de importación, p. ej. iTENCEL) |
| `brand`, `model`, `year` | marca, modelo y año normalizados (alias y catálogo en `config.py`) |
| `mileage_km` | kilometraje en kilómetros |
| `hp`, `fuel`, `transmission`, `displacement`, `drivetrain`, `body`, `doors`, `seats` | características publicadas: potencia, combustible, caja, cilindrada, tracción, carrocería, puertas, asientos (pueden faltar) |
| `location` | ubicación publicada en el anuncio |
| `date` | fecha del anuncio (si el sitio la publica) |
| `scraped_at` | fecha en que se descargó el anuncio (UTC) |
| `ingested_at` | fecha en que entró a la base del proyecto |
| `is_new` | 1 si el anuncio es de vehículo nuevo (concesionario/oferta nueva), 0 si es usado |
| `images_count` | número de imágenes del anuncio |
| `condition` | estado textual publicado |
| `car_age` | `2026 − year` (`config.CURRENT_YEAR`) |
| `km_per_year` | `mileage_km / car_age` (redondeado; `NaN` si `car_age = 0`) |
| `brand_tier` | `premium`, `medio`, `economico` según las listas de `config.py`, o `desconocido` si la marca no está clasificada |
| `condition_score` | puntaje léxico −5…5: cuenta hasta 5 palabras positivas y hasta 5 negativas en la descripción (`02_clean.py`) |
| `price_per_1000km` | `price_usd / (mileage_km / 1000)` |
| `source_type` | `nuevo` si `source` contiene «concesionario», `usado` en caso contrario |

## 3. `data/compacto/` (copias Parquet versionadas)

Exportadas por `Auxiliares/herramientas/exportar_parquet_compacto.py` desde
`Data/Revolico/revolico.sqlite`; particionadas por `year=/month=` (Hive).

| Tabla | Filas (02/12/2026) | Campos |
|---|---:|---|
| `anuncios` | 10.694 | id, url, title, short_description, description, price, currency, status, updated_on_*, is_promoted, is_sold, views, images_count, province/municipality (id y nombre), category/subcategory (id y nombre), meta_json, ad_json, apollo_full, text, raw_html, scraped_at, es_auto, motivo_exclusion, pagina_revisada, datos_necesarios |
| `autos` | 1.289 | subconjunto de `anuncios` clasificado como auto |
| `imagenes` | 24.778 | ad_id, image_id, gcs_key, url |
| `revision` | 19.193 | id, url, categoria, motivo, revisado_utc (bitácora de depuración) |
| `price_history` | 716 | id, precio, moneda, fecha_lectura (lecturas históricas de precio) |

**Datos de contacto (F-V9-007, §71.8).** `contact_info`, `seller_name` (en
`anuncios`) y la tabla `telefonos` (ad_id, number, prefix, type, is_whatsapp)
**viven SOLO en la base privada `Data/Revolico/revolico.sqlite`** (`telefonos` =
12.915 filas ahí). **No se incluyen** en esta copia compacta versionada/publicada:
`exportar_parquet_compacto.py` **no exporta la tabla `telefonos`** y **filtra
`contact_info`/`seller_name`** (`COLUMNAS_EXCLUIDAS`); el `MANIFEST.json`
versionado no contiene contacto. **No se publica ningún dato personal de
anunciantes.** **Nota histórica:** versiones anteriores del repositorio
incluían `telefonos` y `contact_info`/`seller_name` en `data/compacto`; quedaron
**en el historial de git** hasta esta sanitización; purgar el historial
(`git filter-repo` + `push --force` a `origin/main`, reescritura de historia
compartida) **NO se hace** sin autorización explícita aparte.

## 4. `outputs/tables/` (CSV regenerables)

| Archivo | Contenido |
|---|---|
| `kpis.csv`, `kpis_canal.csv` | indicadores principales del pipeline y desglose por canal |
| `rechazos.csv` | anuncios descartados en la limpieza con su `motivo` |
| `descartes_marketplaces.csv` | anuncios descartados antes de entrar al panel, con motivo |
| `por_marca.csv`, `por_ubicacion.csv` | recuento y mediana de precio por marca y por ubicación |
| `benchmark.csv`, `benchmark_result.csv` | medianas (p25/mediana/p75) por `brand/model/year` y resumen del benchmark |
| `benchmark_nuevos.csv` | mediana del precio de vehículos nuevos por `brand/model` |
| `importacion_por_marca.csv` | precios del canal de importación por marca |
| `gap_usado_nuevo.csv` | brecha entre cada usado y la mediana de los nuevos del mismo modelo |
| `infravalorados.csv` | top-30 de anuncios con mayor `descuento_pct = (mediana_grupo − precio)/mediana_grupo × 100` bajo la mediana de su grupo (grupos con n ≥ 2; `nlargest(30)`, **no exige `descuento_pct > 0`**, puede incluir precio sobre la mediana) |
| `anomalias.csv` | anuncios con `km_anormal` (fuera de 500–40.000 km/año) o `precio_atipico` (precio fuera de **p1–p99**, `quantile([0.01, 0.99])`) |
| `baselines.csv` | líneas base predictivas (mediana global y mediana por marca) con MAE en USD |
| `comparaciones.csv` | Kruskal-Wallis por tier (sin `desconocido`), bootstrap de la diferencia de medianas premium−económico (2.000 réplicas) y Welch usado vs nuevo |
| `tests.csv` | estadístico y p de Kruskal-Wallis y de Welch |
| `modelo_muestra.csv` | ablación del modelo: candidatas, observaciones, R², p del F y términos |
| `modelo_depreciacion.csv` | coeficientes, p e intervalos del modelo hedónico |
| `vif.csv` | factores de inflación de varianza de las variables del modelo |

## 5. Constantes de `config.py`

| Constante | Valor | Significado |
|---|---|---|
| `FX` | USD 1 · CUP 1/930 · EUR 1000/930 · MLC 845,35/930 | TRMI informal de elTOQUE del 18/11/2026; la tasa oficial no se usa jamás para precios |
| `CURRENT_YEAR` | 2026 | base de `car_age` |
| `YEAR_MIN` / `YEAR_MAX` | 1990 / 2027 | rango de años aceptado |
| `PRICE_MIN_USD` / `PRICE_MAX_USD` | 200 / 250.000 | rango de precio aceptado (USD) |
| `MILEAGE_MAX_KM` | 600.000 | kilometraje máximo aceptado |
| `SEED` | 20261127 (en `run_all.py`, propagada por `PROYECTO_SEED`) | semilla del pipeline |
| `PREMIUM` / `MID` | listas de marcas | clasificación en tiers; el resto es `economico` o `desconocido` |
