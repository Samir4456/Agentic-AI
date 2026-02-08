# llm_mock.py
import json
import re

def mock_llm(messages, tools_spec):
    """
    Returns either:
      {"type": "tool_call", "name": "...", "arguments": {...}}
    or {"type": "final", "content": "..."}
    """

    last = messages[-1]["content"]

    # If the model just saw a tool result, produce final response.
    if messages[-1]["role"] == "tool":
        return {"type": "final", "content": f"Got it. Tool result: {messages[-1]['content']}"}

    # Heuristic: if user asks time
    if re.search(r"\b(time|date|day)\b", last.lower()):
        return {"type": "tool_call", "name": "time", "arguments": {}}

    # Heuristic: if user includes "calc:" or seems like math
    if "calc:" in last.lower():
        expr = last.split(":", 1)[1].strip()
        return {"type": "tool_call", "name": "calc", "arguments": {"expression": expr}}

    if re.search(r"(\d+\s*[\+\-\*\/]\s*\d+)|(\b(sqrt|log|sin|cos|tan)\b)", last.lower()):
        # Try to extract something that looks like an expression
        expr = last
        return {"type": "tool_call", "name": "calc", "arguments": {"expression": expr}}

    # Otherwise, just “chat”
    return {"type": "final", "content": f"(mock) You said: {last}"}
