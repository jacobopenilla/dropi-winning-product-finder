"""Stage 1 filter over saved Dropi list_products pages.

Usage: python stage1_filter.py page1.json [page2.json ...]

Each file is the JSON saved by the tool: either a list of products or an
object with the list under "objects" / "data" / "products". Field names follow
the Dropi payload: sale_price, suggested_price, stock, variations[].stock.
Adjust the extractors if your payload differs.
"""
import json
import sys

SHIPPING = 25_000
TICKET_MAX = 180_000
TICKET_MIN = 100_000
MULTIPLIER = 3
MAX_MARKET_RATIO = 1.6


def products(payload):
    if isinstance(payload, list):
        return payload
    for key in ("objects", "data", "products"):
        value = payload.get(key)
        if isinstance(value, list):
            return value
    return []


def num(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def stock(item):
    total = num(item.get("stock"))
    for variation in item.get("variations") or []:
        total += num(variation.get("stock"))
    return total


def check(item):
    p = num(item.get("sale_price"))
    s = num(item.get("suggested_price"))
    if p <= 0 or stock(item) <= 0:
        return None
    vmin = max(MULTIPLIER * p, 2 * (p + SHIPPING), TICKET_MIN)
    if vmin <= TICKET_MAX and vmin <= MAX_MARKET_RATIO * max(s, p):
        return vmin
    return None


def main(paths):
    seen = 0
    kept = []
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            for item in products(json.load(handle)):
                seen += 1
                vmin = check(item)
                if vmin is not None:
                    kept.append((item.get("name", "?"), num(item.get("sale_price")), vmin))
    print(f"{len(kept)} of {seen} pass stage 1")
    for name, price, vmin in sorted(kept, key=lambda row: row[2]):
        print(f"- {name}: supplier {price:,.0f}, minimum sale {vmin:,.0f}")


if __name__ == "__main__":
    main(sys.argv[1:])
