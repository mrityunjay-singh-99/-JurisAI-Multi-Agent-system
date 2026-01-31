# openai_client.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def get_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    return OpenAI(api_key=api_key)

def call_llm(prompt):
    client = get_client()
    return client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )
