from langchain_ollama import ChatOllama
from tools import TOOLS

# ---------------------------
# 1. Load Ollama LLM
# ---------------------------
llm = ChatOllama(
    model="llama3.2:latest",
    temperature=0,
    format="json",
)

# Bind all tools
llm_with_tools = llm.bind_tools(list(TOOLS.values()))

# ---------------------------
# 2. Interactive query loop
# ---------------------------
print("🟢 Threat-Intelligence Bot (type 'quit' to exit)")

while True:
    # Show list of tools
    print("\nAvailable tools:")
    for tool_name, tool_obj in TOOLS.items():
        print(f" - {tool_name}: {tool_obj.description}")

    # Get user input
    user_input = input("\nYou: ")
    if user_input.lower() in ["quit", "exit"]:
        print("Exiting... 👋")
        break

    messages = [
        ("system", "You are a helpful assistant."),
        ("human", user_input)
    ]

    # Ask the LLM
    response = llm_with_tools.invoke(messages)
    print("\n[LLM RAW RESPONSE]:", response)

    # Execute any tool calls dynamically
    if response.tool_calls:
        for call in response.tool_calls:
            tool_name = call["name"]
            args = call["args"]

            if tool_name in TOOLS:
                try:
                    result = TOOLS[tool_name].invoke(args)
                    print(f"[Tool Executed] {tool_name}({args}) = {result}")
                except Exception as e:
                    print(f"[Tool Error] {tool_name} failed: {e}")
            else:
                print(f"[Tool Not Found] {tool_name}")
