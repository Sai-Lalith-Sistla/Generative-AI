import os
from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq


def load_env():
    load_dotenv(find_dotenv(), override=True)


def get_llm(model="openai/gpt-oss-20b", temperature=0):
    # Free-tier models (all share 8K TPM / 200K TPD / 30 RPM / 1K RPD):
    #   "openai/gpt-oss-20b"    — fastest, lowest token burn (default)
    #   "qwen/qwen3.8-27b"      — better quality, same limits
    #   "openai/gpt-oss-120b"   — highest quality, same limits, slower
    load_env()
    return ChatGroq(
        model=model,
        api_key=os.environ["GROQ_API_KEY"],
        temperature=temperature,
    )
