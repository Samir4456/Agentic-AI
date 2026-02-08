# agent.py
from tools import TOOLS, ToolError

def build_tools_spec():
    """What an LLM would see: tool names, descriptions, and schemas."""
    spec = []
    for name, meta in TOOLS.items():
        spec.append({
            "name": name,
            "description": meta["description"],
            "schema": meta["schema"],
        })
    return spec

def run_tool(name: str, arguments: dict) -> str:
    if name not in TOOLS:
        raise ToolError(f"Unknown tool: {name}")
    return TOOLS[name]["handler"](arguments)

def agent_chat(llm_fn, user_input: str, max_turns: int = 5):
    """
    llm_fn(messages, tools_spec) -> dict with:
      - {"type":"tool_call","name":..., "arguments":...}
      - {"type":"final","content":...}
    """
    tools_spec = build_tools_spec()

    messages = [
        {"role": "system", "content": "You are a helpful tool-using assistant."},
        {"role": "user", "content": user_input},
    ]

    for _ in range(max_turns):
        decision = llm_fn(messages, tools_spec)

        if decision["type"] == "final":
            return decision["content"]

        if decision["type"] == "tool_call":
            tool_name = decision["name"]
            tool_args = decision.get("arguments", {}) or {}

            try:
                result = run_tool(tool_name, tool_args)
                messages.append({"role": "assistant", "content": f"Calling tool: {tool_name}({tool_args})"})
                messages.append({"role": "tool", "content": result, "name": tool_name})
            except ToolError as e:
                messages.append({"role": "tool", "content": f"ERROR: {e}", "name": tool_name})

    return "Stopped: too many tool iterations."
