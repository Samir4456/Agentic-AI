# run.py
from agent import agent_chat
from llm_mock import mock_llm

def main():
    print("Tool-Using Chatbot (Mock LLM). Type 'exit' to quit.\n")
    while True:
        user = input("You: ").strip()
        if user.lower() in {"exit", "quit"}:
            break

        out = agent_chat(mock_llm, user_input=user, max_turns=5)
        print(f"Bot: {out}\n")

if __name__ == "__main__":
    main()
