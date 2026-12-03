# Marcas y clasificación por tier / Brand tiers

Generado desde `Data/analisis_rentabilidad/config.py` (fuente de verdad). El informe §48 y el storytelling §4 remiten a este archivo.
La narrativa usa dos grupos (`premium` vs `no premium`) para ser legible; el modelo hedónico conserva `premium`, `medio`, `economico` y `desconocido`. El Kruskal-Wallis excluye `desconocido`.

| Tier | Marcas |
|---|---|
| `premium` (11) | acura, audi, bmw, cadillac, infiniti, jaguar, land rover, lexus, mercedes, porsche, volvo |
| `medio` (27) | baic, byd, changan, chevrolet, citroen, daewoo, dongfeng, fiat, ford, geely, gmc, honda, hyundai, isuzu, jeep, kia, mazda, mg, mitsubishi, nissan, opel, peugeot, renault, ssangyong, suzuki, toyota, volkswagen |
| `economico` (16) | lada, moskvich, dodge, plymouth, foton, seat, buick, pontiac, oldsmobile, chery, jac, volga, gac, bestune, maxus, vw |
| `desconocido` | cualquier marca no listada en `BRANDS`; se excluye del Kruskal-Wallis y se conserva en `C(brand_tier)` del modelo |

Total de marcas en `BRANDS`: 52.
