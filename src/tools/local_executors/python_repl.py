import io, sys, traceback
from langchain_core.tools import tool

@tool
def execute_python_code(code: str) -> str:
    """Safely execute Python code snippets and capture stdout."""
    old_stdout = sys.stdout
    redirected_output = sys.stdout = io.StringIO()
    try:
        exec_globals = {}
        exec(code, exec_globals)
        sys.stdout = old_stdout
        return redirected_output.getvalue().strip() or "Code executed successfully (no output)."
    except Exception:
        sys.stdout = old_stdout
        return f"Execution Error:\n{traceback.format_exc()}"
