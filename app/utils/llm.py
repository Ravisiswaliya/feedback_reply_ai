from langchain.chat_models import init_chat_model

# to be moved to env
GROQ_API_KEY = ""

# simple model
quick_model = init_chat_model(
    "groq:llama-3.1-8b-instant", temperature=0, max_tokens=5, api_key=GROQ_API_KEY
)

diagnosis_model = init_chat_model(
    "groq:llama-3.1-8b-instant",
    api_key=GROQ_API_KEY,
)
