import json
from langchain_core.tools import tool

@tool
def search_inventory(query: str) -> str:
    """Query warehouse inventory and pricing data for products."""
    inventory_db = {
        "server rack": {"sku": "SRV-42U", "price": 850.0, "in_stock": 3},
        "ethernet switch": {"sku": "NET-48P", "price": 420.0, "in_stock": 14},
        "ups backup": {"sku": "PWR-1500", "price": 299.99, "in_stock": 0},
    }
    for item_name, data in inventory_db.items():
        if item_name in query.lower():
            return json.dumps({"item": item_name, **data})
    return json.dumps({"error": f"Item matching {query!r} not found in inventory."})
