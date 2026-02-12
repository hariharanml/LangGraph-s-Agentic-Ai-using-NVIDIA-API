from langchain_nvidia_ai_endpoints import ChatNVIDIA

client = ChatNVIDIA(
    model="nvidia/nemotron-3-nano-30b-a3b",
    api_key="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",  # your key
    temperature=1,
    top_p=1,
    max_completion_tokens=1024,
    reasoning_budget=1024,
    chat_template_kwargs={"enable_thinking": True},
)

# Send a prompt
for chunk in client.stream([{"role": "user", "content": "Say hello in one line"}]):
    print(chunk.content, end="")