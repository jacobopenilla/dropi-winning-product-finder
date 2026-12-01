# Stage 2: Meta Ad Library

Runs only on products that passed stage 1. Two separate measurements: do not mix them.

## A. World demand (volume)

- `ad_active_status = ALL`, **no country**, query in **English** (Portuguese if the product is strong in Brazil).
- Search the **pain or category term the ads use**, not the product's name in the supplier catalog. Examples: "magnesium sleep", "muscle pain relief massager", "ear wax removal", "pet hair removal".
- Run 2 to 3 terms per product (name, pain, category) and keep the largest `estimated_total_count`.

| World volume | Reading |
| --- | --- |
| 50,000+ | strong demand |
| 20,000 to 50,000 | medium |
| under 20,000 | weak |

## B. Local competition

- Country = CO, status `ACTIVE`, query in Spanish, also by pain ("magnesio para dormir", "pelos de mascota").
- Count active ads for the product, list the pages that sell exactly it, then count active ads for each page. The page with the most is the local reference.

| Active ads in country | Reading |
| --- | --- |
| 150+ | hot market |
| 50 to 150 | in validation |
| under 50 | no local traction yet |

| Leading page, active ads | Reading |
| --- | --- |
| 70+ | scaling hard |
| 30 to 70 | medium validation |
| under 30 | nobody scaling yet |

## Cautions

- Ad Library searches are literal. Use the exact terms of the product and distrust irrelevant hits.
- Measuring world demand with `ACTIVE` undercounts by 5 to 30 times and discards good products. Use `ALL`.
