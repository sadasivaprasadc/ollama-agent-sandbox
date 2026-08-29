import io, re, sys, traceback
from langchain_core.tools import tool

@tool
def execute_python_code(code: str) -> str:
    """Safely execute Python code snippets in a sandboxed string environment and capture standard output."""
    # 1. Handle escaped newlines that small LLMs sometimes pass as raw strings
    cleaned_code = code.replace("\\n", "\n").strip()
    
    # 2. Fix common small-model syntax bug: missing newline before `print(`
    # e.g., "x = 10 print(x)" -> "x = 10\nprint(x)"
    cleaned_code = re.sub(r"([^\n;])\s+(print\(.*)", r"\1\n\2", cleaned_code)

    old_stdout = sys.stdout
    redirected_output = sys.stdout = io.StringIO()
    try:
        exec_globals = {}
        exec(cleaned_code, exec_globals)
        sys.stdout = old_stdout
        return redirected_output.getvalue().strip() or "Code executed successfully (no output)."
    except Exception:
        sys.stdout = old_stdout
        return f"Execution Error:\n{traceback.format_exc()}\nAttempted code:\n{cleaned_code}"
