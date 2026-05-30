import json

with open("data/products.json")as f:
    PRODUCTS= json.load(f)

def filter_products(filters:dict):
    results=PRODUCTS

    if filters.get("gender"):
        results=[p for p in results if p["gender"].lower()==filters["gender"].lower()]

    if filters.get("category"):
        results=[p for p in results if p["category"].lower()==filters["category"].lower()]

    if filters.get("material"):
        results=[p for p in results if p["material"].lower()==filters["material"].lower()]

    if filters.get("max_price"):
        results=[p for p in results if p["price"]<= filters["max_price"]]

    return results