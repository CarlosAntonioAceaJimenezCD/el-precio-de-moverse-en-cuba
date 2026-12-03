Declaración de IA: ver §69 de `INFORME_TECNICO.md`.

# Funciones y modelos del análisis, y por qué están respaldados

Inventario de todo lo que transforma o estima el pipeline de `Data/analisis_rentabilidad`. Se separa en tres bloques: preparación determinista, estadística descriptiva e inferencia. La justificación es metodológica y también empírica: se dice qué se calculó, por qué esa forma y qué límite tiene con los datos actuales.

**Alcance declarado:** el análisis es **exploratorio y descriptivo del mercado
observado**; **no predice el precio de anuncios nuevos** ni de autos fuera de la
muestra. No hay partición de entrenamiento/prueba ni validación cruzada: las
estimaciones se calculan con los mismos anuncios que se describen (ver §71.4
del informe y `LIMITACIONES.md` §4).

## 1. Preparación determinista (sin inferencia)

Estas funciones no "descubren" nada: hacen que los valores sean comparables. Su respaldo es la reproducibilidad y la trazabilidad.

| Función / regla | Qué hace | Por qué está respaldada |
|---|---|---|
| `parse_price` | Convierte `"13.000 USD"` en 13.000, `"2,300"` en 2300 y `"1.234,56"` en 1234,56. | Los portales mezclan coma de miles y punto decimal. Sin esta regla, un auto de 13.000 USD entraba como 13 USD y era rechazado. Es una normalización sintáctica, no una estimación. |
| `parse_number` | Igual que `parse_price`, pero para km y potencia. | `"80,000 km"` se leía como 80 km. Corregirlo cambió la mediana de kilometraje de 80 a <!-- kpi:km_medianos -->30.000 km. |
| `to_usd(precio, moneda)` | `precio × FX[moneda]` con TRMI informal: USD 1, CUP 1/930, EUR 1000/930, MLC 845,35/930. | En Cuba la tasa oficial no representa la transacción cotidiana. Usar una sola tasa declarada y fechada (18/11/2026) permite comparar anuncios en USD, EUR y CUP. No es un modelo: es una convención monetaria explícita. |
| `parse_title` / `parse_specs` | Extraen marca, modelo, año, km, potencia, combustible y transmisión del texto libre. | Los anuncios no traen columnas estructuradas. El regex es auditable y se aplica igual a todas las fuentes. |
| `slug_title` / `repair_title` | Reconstruyen títulos de interfaz desde el slug o el JSON-LD. | Evita que páginas como "Reportar este anuncio" se conviertan en autos. |
| `is_non_car` | Descarta triciclos, motos, repuestos y piezas por palabras clave. | El objetivo del proyecto son solo autos. Es una regla conservadora: se aplica al inicio del título para no perder anuncios que mencionan una moto en el cuerpo. |
| `condition_score` | `min(5, palabras positivas) − min(5, palabras negativas)`. | Convierte adjetivos del anuncio en una señal ordinal acotada. Es un **heurístico léxico**, no una medición validada: sirve como control, no como prueba. |
| `brand_tier` | `premium / medio / económico / desconocido`, según listas declaradas en `config.py`. | Ordena marcas por segmento sin inventar precios. Es una clasificación previa, contrastada después con Kruskal-Wallis. |
| Deduplicación | Clave `(brand, model, year, mileage_km, price_usd, source_type, canal)`, se conserva la última fila. | Evita contar dos veces el mismo anuncio repetido por el scraper, sin mezclar canal local con importación. |
| Filtros de rango | Precio 200–250.000 USD, año 1990–2027, km ≤ 600.000, título ≥ 6 caracteres. | Eliminan errores de captura y anuncios de servicios. Los rechazos se guardan en `rechazos.csv`, nunca se descartan sin registro. |

## 2. Estadística descriptiva

| Medida | Dónde se usa | Por qué está respaldada |
|---|---|---|
| Mediana | KPI principal de precio, benchmarks y canal. | El precio del auto usado cubano es asimétrico y tiene valores extremos; la mediana resiste mejor esos valores que la media. |
| Media | KPI secundario y `media_usd` por canal. | Se conserva para comparar con la mediana; la diferencia entre ambas revela la cola derecha de la distribución. |
| Cuartiles (p25, p75) | Benchmarks por marca/modelo/año e importación. | Dan un rango robusto sin suponer normalidad. Con `n ≥ 2` por grupo se evita sobreinterpretar un solo anuncio. |
| `car_age = 2026 − año` | Feature y filtro 0–40 años. | Es la edad observable del vehículo. Se acota a 40 porque fuera de ese rango hay clásicos con lógica de precio distinta. |
| `km_per_year = km / car_age` | Anomalías. | Normaliza el uso por año; un auto de 15 años con 30.000 km y uno de 3 años con 30.000 km no son iguales. |
| `price_per_1000km` | Feature derivado. | Permite comparar precio por desgaste, no solo precio absoluto. |
| `descuento_pct = (mediana_grupo − precio) / mediana_grupo × 100` | Infravalorados. | Mide distancia relativa al comparable, no solo dólares absolutos. Solo se calcula con grupos de al menos 2 anuncios. |
| `gap_vs_nuevo_pct` | Diferencia usado vs nuevo por modelo. | Expresa la depreciación como porcentaje del precio nuevo, comparable entre marcas. |

## 3. Inferencia y modelos

### 3.1 Modelo hedónico log-lineal (OLS)

Fórmula vigente en `04_stats.py`:

```
log(price_usd) ~ car_age + log1p(mileage_km) + condition_score + C(brand_tier)        ← modelo principal (sin `hp`)
log(price_usd) ~ car_age + log1p(mileage_km) + hp + condition_score + C(brand_tier)  ← modelo completo (con `hp`)
```

Se estima por mínimos cuadrados ordinarios sobre **usados del canal local**, con precio > 0, año presente y `car_age` entre 0 y 40. Un término se incluye si tiene **más de 30 observaciones no nulas** (`notna > 30`); el modelo completo requiere además **al menos 30 filas** en la muestra final. **Modelo principal** (`04_stats.py`, `incluir_hp=False`): sin `hp`, **n=593**; **modelo completo** (`incluir_hp=True`, `hp` presente en 76 de 1.018): **n=30**. `modelo_depreciacion.csv` y `Cuadro 5` corresponden al **modelo completo**.

**Por qué está respaldado:**
- **Logaritmo del precio:** los precios son positivos y muy asimétricos; el log estabiliza la varianza y permite leer coeficientes como aproximaciones de cambio porcentual.
- **`log1p(km)`:** el kilometraje también es asimétrico y `log(0)` no existe; `log1p` admite autos con 0 km.
- **Atributos hedónicos:** precio, antigüedad, km, potencia, condición y marca son los determinantes estándar de un modelo hedónico de autos usados.
- **Dummies de marca (`C(brand_tier)`):** permiten que cada segmento tenga su propio intercepto sin imponer una relación lineal entre "categoría" y precio.
- **Muestreo restringido:** mezclar importación con mercado local, o nuevos con usados, introduciría dos regímenes de precios distintos; por eso se separaron en `canal` y `source_type`.

**Resultado actual y su límite:** con **<!-- kpi:modelo_n_completo -->30 observaciones completas** de <!-- kpi:modelo_candidatas -->1.018 candidatas **ninguno de sus siete regresores alcanza p < 0,05** (el p-valor más bajo es <!-- kpi:modelo_p_min -->0,0731; antigüedad tiene p = <!-- kpi:p_car_age -->0,073; `modelo_p_min` excluye el intercepto, cuyo p = 0,000 se señala aparte). La muestra se reduce a <!-- kpi:modelo_n_completo -->30 porque `hp` solo está presente en **76 filas** y `mileage_km` en **593** (no nulos; 573 > 0, 20 == 0) de las <!-- kpi:modelo_candidatas -->1.018 candidatas; al exigir todos los términos se descarta la mayor parte de las <!-- kpi:modelo_candidatas -->1.018 candidatas (R² = <!-- kpi:modelo_r2_completo -->0,319; p del F = <!-- kpi:modelo_pf_completo -->0,228). El modelo está correctamente especificado para la forma de los datos, pero **no permite afirmar una tasa de depreciación anual ni una prima premium** con esta muestra transversal. Decirlo es parte del respaldo: el método sostiene la conclusión de que no hay conclusión numérica estable.

**Modelo principal frente a modelo completo.** `04_stats.py` estima ahora dos especificaciones y deja constancia en `modelo_muestra.csv`: el modelo principal (sin `hp`) usa <!-- kpi:modelo_n_principal -->593 observaciones de <!-- kpi:modelo_candidatas -->1.018 candidatas (R² = <!-- kpi:modelo_r2_principal -->0,102; p del F <!-- kpi:modelo_pf_principal -->0,000) y el completo usa <!-- kpi:modelo_n_completo -->30 (R² = <!-- kpi:modelo_r2_completo -->0,319; p del F = <!-- kpi:modelo_pf_completo -->0,228). En el modelo principal el coeficiente de antigüedad es positivo y alcanza p < 0,05, pero esa asociación corresponde a la submuestra que declaró kilometraje y no debe leerse como depreciación: es un artefacto de selección, no una tasa anual. Por esa razón los archivos históricos (`modelo_depreciacion.csv`, `modelo_resumen.txt`, Cuadro 5) siguen alimentados por el modelo completo y ninguna narrativa afirma una pendiente anual con p < 0,05.

**MAE comparable (mismo subconjunto, in-sample).** `04_stats.py` calcula también el MAE en USD sobre las <!-- kpi:modelo_n_principal -->593 observaciones del modelo principal y lo compara con las baselines en ese mismo subconjunto (`baselines.csv`): mediana global <!-- kpi:mae_mediana_global_subconjunto_modelo -->24.855,34 USD, mediana por marca <!-- kpi:mae_mediana_por_marca_subconjunto_modelo -->22.854,27 USD, modelo principal OLS <!-- kpi:mae_modelo_principal_ols -->25.219,85 USD. En esta métrica in-sample el modelo no mejora las baselines simples; el modelo se optimiza en log-precio, no en MAE de USD.

### 3.2 VIF (factor de inflación de varianza)

Para cada variable `j`: se regresa `X_j` contra el resto y se calcula `VIF_j = 1 / (1 − R²_j)`.

**Por qué está respaldado:** detecta multicolinealidad antes de interpretar coeficientes. Valores cercanos a 1 (los actuales van de <!-- kpi:vif_min -->1,09 a <!-- kpi:vif_max -->1,43) indican que los regresores no se explican entre sí; por tanto, la falta de significancia no se atribuye a colinealidad.

### 3.3 Kruskal-Wallis

Se aplica a los precios por `brand_tier` (grupos con más de 5 observaciones), sobre **usados del canal local con precio > 0** y **excluyendo `desconocido`** (`brand_tier.ne("desconocido")`; no es un cuarto tier; su tratamiento se reporta en el modelo hedónico `C(brand_tier)`). Resultado vigente: H = <!-- kpi:kw_h -->46,782 p = <!-- kpi:kw_p -->0,00000 **n = 1.248**. **n = 1.248 ≠ `modelo_candidatas` = 1.018** porque el Kruskal-Wallis no exige `car_age` presente ni el mínimo de términos del modelo.

**Por qué está respaldado:** es la alternativa no paramétrica a ANOVA; no exige normalidad y compara distribuciones completas, no solo medias. Encaja con precios asimétricos y con tres grupos de distinto tamaño. Permite afirmar que **los tiers no provienen de la misma distribución de precios**, aunque el OLS no asigne un coeficiente significativo a cada dummy.

### 3.4 Welch t-test (ejecutado en la corrida actual)

Compara precios usados vs nuevos con varianzas desiguales (`equal_var=False`).

**Qué hace `04_stats.py`:** Welch **sí se ejecuta** (`stats.ttest_ind(..., equal_var=False)`) sobre **todos los locales con precio > 0** (`dl`, **no** el subconjunto del modelo hedónico; `is_new==1 local=21` nuevos vs `is_new==0 local=1.506` usados; grupos con `len>5`) y anexa `Welch t-test usado vs nuevo` a `outputs/tables/tests.csv`. Corrida vigente: **t = 0,81 · p = 0,42713**. El contraste **no se narra como resultado principal** ni alimenta `modelo_p_min` ni KPI; el modelo hedónico **no incluye `is_new`** porque está restringido a usados (`source_type == usado`), pero el Welch se calcula sobre el conjunto local completo con nuevos. **Por qué está respaldado:** Welch no supone varianzas iguales; el tamaño de grupo es muy distinto (21 vs 1.506).

### 3.5 Detección de anomalías

- `km_anormal`: `km_per_year > 40.000` o `< 500`.
- `precio_atipico`: precio por debajo del percentil 1 o por encima del percentil 99.
- Se reportan <!-- kpi:anomalias -->94 anomalías en la corrida vigente.

**Por qué está respaldado:** los umbrales de km/año son criterios de uso extremo, y los percentiles 1/99 son una regla robusta de colas. No eliminan filas del análisis principal: solo las señalan para revisión.

## 4. Lo que NO se hace (y por eso el análisis es honesto)

- No se usa la tasa oficial de cambio.
- No se imputan precios ni kilómetros faltantes.
- No se afirma causalidad: el modelo es de asociación sobre un corte transversal.
- No se presenta una curva de depreciación temporal: hace falta una serie mensual de 6–12 meses.
- No se mezclan mercados: local e importación se reportan por separado.

Los números y tablas que alimentan estas funciones están en `outputs/tables/`; el detalle del OLS está en `outputs/tables/modelo_resumen.txt`.
