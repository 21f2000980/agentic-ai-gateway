import os

from dotenv import load_dotenv

from langchain_google_genai import (
    ChatGoogleGenerativeAI
)

load_dotenv()

GOOGLE_API_KEY = os.getenv(
    "GOOGLE_API_KEY"
)

MODEL_CACHE = {}


def get_model(
    model_name="gemini-2.5-flash"
):

    if model_name not in MODEL_CACHE:

        MODEL_CACHE[model_name] = (
            ChatGoogleGenerativeAI(
                model=model_name,
                temperature=0,
                google_api_key=GOOGLE_API_KEY
            )
        )

    return MODEL_CACHE[model_name]