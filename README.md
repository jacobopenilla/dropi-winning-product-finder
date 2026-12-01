# Dropi winning-product finder

A two-stage method, run with Claude Code and the Dropi MCP connector, to find cash-on-delivery products worth testing in Colombia. It cuts a catalog of hundreds of products down to a short list using plain arithmetic first, and only then spends Meta Ad Library lookups on the survivors.

This repo documents the method, the scoring and the lessons. It contains no credentials, account IDs, supplier data or client data.

## The problem

A supplier catalog has hundreds of products. Checking each one against Meta Ad Library is slow and burns tool calls. Most of them fail on price alone: the margin does not survive shipping, or the ticket falls outside what sells cash-on-delivery.

## The method

```
Dropi catalog (MCP, list_products)
      │  page_size=100, no price filter, results saved to files
      ▼
Stage 1: arithmetic filter (no Meta)       ──► a small share survives
      │  margin with fixed shipping, multiplier, ticket range, stock, brands/IP
      ▼
Stage 2: Meta Ad Library (survivors only)  ──► world demand + local competition
      ▼
ACDC score (0-100)  ──► TEST / ITERATE / DISCARD
```

1. **Stage 1, Dropi data only.** Price, suggested price, stock and a fixed shipping cost. A script applies the margin rules to every product. No ad research yet. See [docs/stage-1-filter.md](docs/stage-1-filter.md).
2. **Stage 2, Meta Ad Library.** Only for products that passed stage 1. World demand is measured in English across all countries; local competition in Spanish in Colombia. See [docs/stage-2-meta-ad-library.md](docs/stage-2-meta-ad-library.md).
3. **Score.** The ACDC framework (Attraction, Clarity, Desire, Close) gives a 0-100 score and a verdict. See [docs/scoring.md](docs/scoring.md).

## Design decisions

- **Cheap checks first.** Arithmetic on the catalog costs almost nothing. Ad Library lookups do not. The expensive step only runs on finalists.
- **Fixed shipping, no quoting.** Cash-on-delivery shipping is a flat amount per order, so there is nothing to quote. Margin always includes it.
- **Keep the catalog out of the conversation.** Large `list_products` responses are saved to files by the tool and filtered with a script. Passing price filters to the tool makes the pages come back inline and costs about 30 times more context.
- **Measure world demand in English, not Spanish.** Spanish undercounts the real market for physical products.
- **Never invent a margin.** If the supplier price or shipping is missing, ask.

## Repo layout

| Path | What |
| --- | --- |
| [docs/stage-1-filter.md](docs/stage-1-filter.md) | The arithmetic filter and its thresholds |
| [docs/stage-2-meta-ad-library.md](docs/stage-2-meta-ad-library.md) | How to measure demand and competition |
| [docs/scoring.md](docs/scoring.md) | ACDC scoring and verdict rules |
| [docs/lessons.md](docs/lessons.md) | What went wrong first and what changed |
| [scripts/stage1_filter.py](scripts/stage1_filter.py) | Reference filter over saved catalog pages |
| [examples/sample_page.json](examples/sample_page.json) | Invented data to try the script |

## Try the script

```
python scripts/stage1_filter.py examples/sample_page.json
```

## Status

Used on real Colombian cash-on-delivery research. The thresholds are tuned for that market; other countries need their own ticket range.

## License

Documentation and a small reference script.
