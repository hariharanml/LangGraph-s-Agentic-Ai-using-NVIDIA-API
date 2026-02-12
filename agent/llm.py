from langchain_nvidia_ai_endpoints import ChatNVIDIA

def get_llm(model_name: str):
    if model_name.lower() == "nvidia":
        client = ChatNVIDIA(
            model="nvidia/nemotron-3-nano-30b-a3b",
            api_key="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",  # replace with your key
            temperature=0.7,
            top_p=1,
            max_completion_tokens=2048,  # updated param
            reasoning_budget=2048,
            chat_template_kwargs={"enable_thinking": True},
        )
        return client
    raise ValueError(f"Unsupported model: {model_name}")
