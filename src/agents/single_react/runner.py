from langgraph.prebuilt import create_react_agent
from src.shared.llm_factory import get_ollama_llm
from src.shared.logger import logger
from src.tools.web_search.database import search_inventory
from src.tools.local_executors.python_repl import execute_python_code

def create_single_agent():
    tools = [search_inventory, execute_python_code]
    llm = get_ollama_llm()
    return create_react_agent(llm, tools)

if __name__ == "__main__":
    agent = create_single_agent()
    query = "Check if we have server racks in stock, then run Python code to calculate total cost for 2 units plus 8% tax."
    logger.info(f"Dispatching query to Ollama: [bold green]{query}[/bold green]")
    events = agent.stream({"messages": [("user", query)]}, stream_mode="values")
    for event in events:
        event["messages"][-1].pretty_print()
