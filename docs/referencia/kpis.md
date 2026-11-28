# KPIs y evidencia del modelo

Página de referencia generada desde los CSV del pipeline. Si cambia el análisis, vuelve a generar el sitio.

## KPIs generales

| metrica | valor |
|---|---|
| anuncios_totales | 2191.0 |
| anuncios_locales | 1500.0 |
| anuncios_importacion | 691.0 |
| anuncios_usados_locales | 1479.0 |
| anuncios_nuevos_locales | 21.0 |
| marcas_distintas | 50.0 |
| precio_medio_usd | 28325.49 |
| precio_mediano_usd | 21500.0 |
| anio_mediano | 2020.0 |
| km_medianos | 30400.0 |
| antiguedad_media | 8.1 |

## Por canal

| canal | source_type | anuncios | mediana_usd | media_usd |
|---|---|---|---|---|
| importacion | usado | 691 | 26000.0 | 27046.22 |
| local | nuevo | 21 | 24623.66 | 24729.59 |
| local | usado | 1479 | 21500.0 | 28325.49 |

## Coeficientes del modelo

| termino | coeficiente | p_valor | intervalo_bajo | intervalo_alto |
|---|---|---|---|---|
| Intercept | 11.548 | 0.0 | 9.7232 | 13.3727 |
| C(brand_tier)[T.economico] | -1.0725 | 0.1412 | -2.5298 | 0.3848 |
| C(brand_tier)[T.medio] | -0.7637 | 0.1978 | -1.9564 | 0.429 |
| C(brand_tier)[T.premium] | 0.6197 | 0.3957 | -0.8639 | 2.1033 |
| car_age | -0.0819 | 0.0731 | -0.1721 | 0.0083 |
| np.log1p(mileage_km) | -0.0462 | 0.3353 | -0.1435 | 0.0511 |
| hp | -0.0007 | 0.7171 | -0.0049 | 0.0034 |
| condition_score | -0.0392 | 0.7301 | -0.2718 | 0.1934 |

El p_valor mínimo vigente es 0,165: ningún coeficiente es significativo con la base actual.
