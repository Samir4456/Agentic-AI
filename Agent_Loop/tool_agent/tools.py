# tools.py
import math
import datetime as dt

class ToolError(Exception):
    pass

def tool_time(_: dict) -> str:
    """Return current local time."""
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def tool_calc(args: dict) -> str:
    """
    Safe-ish calculator: supports + - * / ** ( ) and math functions.
    Example args: {"expression": "sqrt(9) + 2**3"}
    """
    expr = args.get("expression", "")
    if not isinstance(expr, str) or not expr.strip():
        raise ToolError("Missing 'expression' string.")

    allowed = {
        "abs": abs,
        "round": round,
        "min": min,
        "max": max,
        "sqrt": math.sqrt,
        "log": math.log,
        "exp": math.exp,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "pi": math.pi,
        "e": math.e,
    }

    # Basic safety: disallow suspicious characters/keywords
    banned = ["__", "import", "open(", "exec", "eval", "os.", "sys.", "subprocess", "lambda", "globals", "locals"]
    lowered = expr.lower()
    if any(b in lowered for b in banned):
        raise ToolError("Expression contains disallowed content.")

    try:
        result = eval(expr, {"__builtins__": {}}, allowed)
    except Exception as e:
        raise ToolError(f"Calc error: {e}")

    return str(result)

TOOLS = {
    "time": {
        "description": "Get the current local time.",
        "handler": tool_time,
        "schema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    "calc": {
        "description": "Evaluate a math expression safely (supports sqrt, log, exp, trig, pi, e).",
        "handler": tool_calc,
        "schema": {
            "type": "object",
            "properties": {"expression": {"type": "string"}},
            "required": ["expression"],
            "additionalProperties": False,
        },
    },
}
