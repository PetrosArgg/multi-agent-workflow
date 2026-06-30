import sys
import io
import traceback

from crewai.tools import tool


@tool("Python REPL")
def python_repl(code: str) -> str:
    """
    Execute Python code and return the combined stdout + stderr output.

    Use this tool whenever you need to:
    - Perform calculations or data transformations
    - Process lists, dicts, or strings programmatically
    - Read and manipulate data from files already loaded into memory
    - Run any Python logic that produces a result

    Args:
        code: Valid Python source code to execute.

    Returns:
        The captured stdout output, or an error traceback if execution failed.
    """
    stdout_capture = io.StringIO()
    stderr_capture = io.StringIO()

    old_stdout, old_stderr = sys.stdout, sys.stderr
    sys.stdout = stdout_capture
    sys.stderr = stderr_capture

    local_vars: dict = {}
    try:
        exec(code, local_vars)
    except Exception:
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        tb = traceback.format_exc()
        return f"[ERROR]\n{tb}"
    finally:
        sys.stdout = old_stdout
        sys.stderr = old_stderr

    output = stdout_capture.getvalue()
    errors = stderr_capture.getvalue()

    parts = []
    if output:
        parts.append(output)
    if errors:
        parts.append(f"[stderr]\n{errors}")
    return "\n".join(parts) if parts else "(no output)"
