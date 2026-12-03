# 4. La curva de valor

Si la sección anterior era una fotografía, esta es la película. Un auto no pierde valor de golpe: lo va perdiendo con cada año, con cada kilómetro y con cada anuncio de documentación incompleta. Pero la curva no es igual para todos.

A los autos **premium** siempre les dimos el beneficio de la duda: que envejecían como un bien de lujo y conservaban una prima al revender. En este relato llamamos premium a **Mercedes-Benz, BMW, Audi, Lexus, Volvo, Porsche, Land Rover, Jaguar, Cadillac, Infiniti y Acura**; son marcas de gama alta, con precio y posventa por encima del segmento masivo. El resto —Hyundai, Kia, Toyota, Lada, Fiat, Chevrolet, Peugeot, Honda, Nissan, MG, Dongfeng, Moskvich, Volkswagen, Mitsubishi, Geely, Ford, Jeep, Foton, GMC, SEAT, Renault, Buick, Mazda, BYD, Changan, JAC, Plymouth, Suzuki y Pontiac, entre otras— pertenece al grupo **no premium**: autos masivos, utilitarios, comerciales y clásicos. No todas tienen concesionario oficial en Cuba; muchas llegan por importación particular o como usados.

Los autos de uso medio —los que trabajan, cargan y recorren la ciudad todos los días— son los que más se mueven en el modelo, aunque ya no podemos afirmar que caigan más rápido de forma significativa. La antigüedad no actúa sola: se combina con el kilometraje, el estado real y la marca. Por eso un BMW viejo y un Lada viejo, con el mismo año en la chapa, no cuentan la misma historia.

Esto cambia la decisión de compra. Quien mira solo el precio de entrada puede terminar pagando más al salir. En una primera lectura parecía que la marca funcionaba como un **seguro de valor**; con los datos corregidos, esa prima premium dejó de ser significativa y ya no podemos ponerle un número fijo. Lo que permanece es la dispersión: en un mercado donde la divisa se mueve todos los días, la diferencia termina sintiéndose en la reventa.

??? info "Cuadro 5 — ver datos"

<a id="cuadro-5"></a>

    Modelo de depreciación (coeficientes vigentes)

    | Término | Coeficiente | p_valor |
    |---|---:|---:|
    | Intercepto | <!-- kpi:coef_intercept -->11,5480 | <!-- kpi:p_intercept -->0,000 |
    | Económico | <!-- kpi:coef_tier_economico -->-1,0725 | <!-- kpi:p_tier_economico -->0,141 |
    | Medio | <!-- kpi:coef_tier_medio -->-0,7637 | <!-- kpi:p_tier_medio -->0,198 |
    | Premium | <!-- kpi:coef_tier_premium -->0,6197 | <!-- kpi:p_tier_premium -->0,396 |
    | Antigüedad | <!-- kpi:coef_car_age -->-0,0819 | <!-- kpi:p_car_age -->0,073 |
    | log(km) | <!-- kpi:coef_log_km -->-0,0462 | <!-- kpi:p_log_km -->0,335 |
    | Potencia | <!-- kpi:coef_hp -->-0,0007 | <!-- kpi:p_hp -->0,717 |
    | Condición | <!-- kpi:coef_condition -->-0,0392 | <!-- kpi:p_condition -->0,730 |

    Ninguno de los siete regresores resulta estadísticamente significativo con la base actual (el intercepto sí, p = 0,000, aparte del umbral). Es parte de la historia: el mercado no admite una curva única. La tabla `modelo_muestra.csv` documenta las <!-- kpi:modelo_n_completo -->30 observaciones de este modelo frente a las <!-- kpi:modelo_n_principal -->593 del modelo principal; la pendiente positiva de este último refleja la selección de anuncios con kilometraje declarado y no se interpreta como depreciación.

??? tip "Gráfico 5 — ver precio vs km"

    <a id="grafico-5"></a> [Gráfico 5. Precio vs km](../graficos/05_km_precio.html)

---

