import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

MODEL = "openai/gpt-oss-20b"
BASE_URL = "https://api.groq.com/openai/v1"
API_KEY = os.getenv("GROQ_API_KEY")
# MODEL = "openrouter/free"
# BASE_URL = "https://openrouter.ai/api/v1"
# API_KEY = os.getenv("OPENROUTER_API_KEY")


def get_planner_llm():
    return ChatOpenAI(
        api_key=API_KEY,
        model=MODEL,
        base_url=BASE_URL,
        temperature=0,
        max_tokens=500,
        timeout=60,
        max_retries=2
    )


def get_task_llm():
    return ChatOpenAI(
        api_key=API_KEY,
        model=MODEL,
        base_url=BASE_URL,
        temperature=0,
        max_tokens=1000
    )


def get_eda_llm():
    return ChatOpenAI(
        api_key=API_KEY,
        model=MODEL,
        base_url=BASE_URL,
        temperature=0.2,
        max_tokens=500
    )


def get_explanation_llm():
    return ChatOpenAI(
        api_key=API_KEY,
        model=MODEL,
        base_url=BASE_URL,
        temperature=0.2,
        max_tokens=500
    )
