# Stage 1: arithmetic filter

Uses Dropi catalog data only. No Meta Ad Library.

## Inputs per product

- `P`: supplier price (COP)
- `S`: suggested retail price from Dropi (COP)
- Stock: product stock plus the sum of stock across variations
- `F`: shipping per order, fixed at **25,000 COP**

## Rules

The minimum sale price `Vmin` that still works is the largest of:

- `3 x P` (multiplier of at least 3x on the supplier price)
- `2 x (P + F)` (margin of at least 50% once shipping is in the cost)
- `100,000` (the bottom of the Colombian cash-on-delivery sweet spot)

A product passes when both hold:

- `Vmin <= 180,000` (top of the sweet spot, 100k to 180k COP)
- `Vmin <= 1.6 x max(S, P)` (the market price leaves room for that sale price)

Also drop: branded or IP-protected products, weapon-like products, and anything with no stock.

## Pulling the catalog without flooding the context

- Call `list_products` with `page_size=100` and **no** `min_price` / `max_price`.
- The response is large, so the tool saves it to a file and returns a short pointer (about 600 tokens per page).
- Run [scripts/stage1_filter.py](../scripts/stage1_filter.py) over those files.
- Adding a price filter makes each page come back inline (about 18k tokens). Avoid it.
- Do this in the main conversation. A subagent burned about 138k tokens and finished a single category.
