import json
from src.tools.web_search.database import search_inventory
from src.tools.local_executors.python_repl import execute_python_code

def test_search_inventory_success():
    data = json.loads(search_inventory.invoke({"query": "server rack"}))
    assert data["sku"] == "SRV-42U"
    assert data["in_stock"] == 3

def test_execute_python_code():
    output = execute_python_code.invoke({"code": "print(2 + 2)"})
    assert output == "4"
