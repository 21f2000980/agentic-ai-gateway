from main import run_guardrail_agent

result = run_guardrail_agent(
    user_input="Summarize this document",
    available_domains=[
        "rag_chatbot",
        "summarizer",
        "translator"
    ]
)

print(result)