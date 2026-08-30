# Ollama Agent Sandbox

A local playground for prototyping and running Agentic AI workflows with **Ollama**, **LangChain**, and **LangGraph**, powered by `uv` for fast dependency management.

---

## 🛠️ Prerequisites

1. **Install `uv` (Fast Python package manager):**
   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   
   # Or via Homebrew on macOS
   brew install uv
   ```

2. **Install & Run Ollama:**
   Download and install Ollama from [ollama.com](https://ollama.com). Ensure the Ollama service is running.

3. **Pull a Tool-Supported Model:**
   ```bash
   ollama pull llama3.2
   
   # Alternative models with strong tool-calling capabilities:
   # ollama pull llama3.1
   # ollama pull qwen2.5:7b
   ```

---

## 🚀 Quickstart

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd ollama-agent-sandbox
```

### 2. Configure Environment Variables
Copy the environment template into an active `.env` file:
```bash
cp .env.example .env
```
*(Verify that `OLLAMA_MODEL` in `.env` matches the model pulled on your machine, e.g., `llama3.2`)*

### 3. Sync and Install Dependencies
`uv` automatically creates a localized virtual environment (`.venv`) and installs all project and development packages:
```bash
uv sync --all-extras
```

---

## 🧪 Running the Sandbox

### Run the ReAct Agent
Run the single ReAct loop agent directly inside the managed environment:
```bash
uv run python -m src.agents.single_react.runner
```

### Run Automated Tests
Run the test suite using `pytest`:
```bash
uv run pytest
```

### Launch Jupyter Notebooks
Start JupyterLab for interactive testing in `notebooks/`:
```bash
uv run jupyter lab
```

---

## 📁 Repository Structure

```text
ollama-agent-sandbox/
├── pyproject.toml              # Project metadata, dependencies, and dev tooling
├── uv.lock                     # Deterministic, locked dependency graph (commit to git)
├── .env.example                # Template configuration (Ollama URL, model name)
├── .gitignore                  # Git ignore rules (.venv, data/, caches)
├── notebooks/                  # Interactive experimentation notebooks
├── src/
│   ├── agents/
│   │   ├── langgraph_flows/    # Multi-agent stateful graph workflows
│   │   ├── single_react/       # Single ReAct agent loop
│   │   └── routing/            # Semantic intent classification
│   ├── tools/
│   │   ├── local_executors/    # Sandboxed execution environments (Python REPL)
│   │   ├── web_search/         # Database and lookup mock tools
│   │   └── mcp_servers/        # Model Context Protocol (MCP) clients
│   ├── memory/
│   │   └── chroma_stores/      # ChromaDB vector store configurations
│   ├── models/
│   │   └── schemas.py          # Pydantic structured output models
│   └── shared/
│       ├── config.py           # Environment variables via Pydantic Settings
│       ├── logger.py           # Rich-formatted application logger
│       └── llm_factory.py      # Ollama Chat client initializers
└── tests/
    └── test_tool_outputs.py    # Unit tests for tool functionality
```

---

## 📦 Git & Dependency Management Notes

* **Do Commit:** `pyproject.toml`, `uv.lock`, `.gitignore`, `.env.example`.
* **Do NOT Commit:** `.venv/`, `.env`, `data/`, `chroma_db/`.
