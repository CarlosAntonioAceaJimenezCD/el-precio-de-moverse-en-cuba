# Limitaciones conocidas / Known limitations

Actualizado el 02/12/2026. Lista lo que el análisis **no** cubre o lo que debe
leerse con cautela. La semántica de cada campo está en `DICCIONARIO.md`.

## 1. Naturaleza de los datos

- **Precios pedidos, no transaccionados.** Todo el panel viene de anuncios
  publicados: refleja lo que se pide, no lo que se paga. No hay cierre de venta
  asociado a ningún anuncio.
- **Sesgo de selección.** Publica quien quiere vender; las marcas, años y
  provincias con más anuncios no son necesariamente las del parque real. Las
  fuentes oficiales (ONEI, Gaceta) sirven de contexto, no de contrapeso
  cuantitativo: no existe serie oficial de matriculaciones ni de parque
  automotor en los anuarios del ONEI (verificado el 20/11/2026).
- **Cobertura parcial del historial.** `price_history` tiene 716 lecturas: es
  un comienzo de serie, no una serie completa de precios en el tiempo.

## 2. Conversión de moneda

- **TRMI fija de 930 CUP/USD del 18/11/2026** (`config.FX`). Es la tasa
  informal de elTOQUE y es la única usada para convertir precios; la tasa
  oficial del BCC **nunca** se aplica a los precios. La serie diaria de
  `Anexos/Investigacion Cambios/trmi_USD.csv` es referencia histórica.
- Al fijar la tasa, los precios CUP convertidos posteriormente no capturan la
  variación de la tasa posterior al 18/11/2026.

## 3. Estado de la recolección

- **La extracción de Revolico está detenida a petición del usuario** (timers
  `precio-revolico*.timer` en `disabled`); no se reactiva sin pedido expreso.
  La base se congela en su estado del 02/12/2026 (10.694 anuncios / 1.289 autos).
- **Los marketplaces están estáticos desde el 23/11/2026**: sus catálogos se
  descargaron una vez y no se refrescan en la cadencia actual.
- El pipeline de análisis se regenera cada 3 días (`precio-analisis.timer`);
  los KPIs citados en el informe corresponden a la corrida del 27/11/2026
  (2.218 anuncios limpios).

## 4. Alcance del modelo

**Declaración de alcance:** el análisis es **exploratorio y descriptivo**. No
promete **predecir el precio de anuncios nuevos** ni generalizar a autos fuera
del panel. No hay partición de entrenamiento/prueba, validación cruzada ni
evaluación fuera de muestra: las medias, el modelo hedónico, los benchmarks y
las oportunidades infravaloradas se calculan sobre los propios anuncios que se
describen. Sirven para caracterizar el mercado observado, no para pronosticar
una venta futura.

- **El modelo hedónico solo usa vehículos usados** (1.018 candidatas con
  `source_type = usado`; rango de antigüedad 0–40 años). El contraste de Welch
  usado vs nuevo, en cambio, se calcula sobre **todos** los locales con precio
  (1.506 usados y 21 nuevos).
- **`brand_tier = desconocido` se excluye del Kruskal-Wallis**: las marcas sin
  clasificación no conforman un cuarto tier; su efecto se absorbe en el modelo
  hedónico.
- **`condition_score` es léxico**, no peritaje: cuenta palabras positivas y
  negativas en la descripción (−5…5) y no sustituye una inspección.
- Los benchmarks por grupo trabajan con grupos pequeños (`n ≥ 2` en
  `infravalorados.csv`): la mediana de un grupo de 2 anuncios es frágil.
- Las anomalías son **outliers estadísticos** (kilometraje/año fuera de
  500–40.000 (`km_anormal`) **o** precio fuera de **p1–p99** (`precio_atipico`,
  `quantile([0.01, 0.99])`)), no errores detectados: un anuncio anomalía puede
  ser perfectamente legítimo.

## 5. Publicación y reproducibilidad

- **Los CSV de `outputs/` no están en git** (`.gitignore`): son derivados
  regenerables. Las cifras del informe se reproducen con
  `cd Auxiliares && .venv-py/bin/python ../Data/analisis_rentabilidad/scripts/run_all.py`.
- **Datos de contacto excluidos**: `telefonos`, `contact_info` y `seller_name`
  viven solo en la base privada `Data/Revolico/revolico.sqlite`; **no se publican**
  (declaración §71.8 del informe; **F-V9-007**). La copia compacta versionada
  `data/compacto/` **no incluye `telefonos` ni `contact_info`/`seller_name`**;
  `exportar_parquet_compacto.py` no exporta esa tabla y filtra esas columnas.
  **Historial de Git:** la sanitización aplica a la copia versionada actual; el
  historial de Git anterior a F-V9-007 no ha sido reescrito/purgado. Pueden
  existir blobs antiguos en el historial remoto/local hasta que se ejecute una
  purga explícita con `git filter-repo`/BFG y `push --force`, acción que
  **requiere autorización explícita** del dueño del repositorio. Mientras no se
  purgue, la declaración de privacidad debe leerse como “excluido de la versión
  actual publicada”, no como “ausente de todo el historial”.
- La copia compacta versionada (`data/compacto/`) se refresca con
  `Auxiliares/herramientas/exportar_parquet_compacto.py`; si la base privada
  avanza sin ese paso, la copia del repo queda rezagada respecto del vivo.
