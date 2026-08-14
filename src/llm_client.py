import os

from dotenv import load_dotenv

from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEndpoint
)

load_dotenv()

hf_token = os.getenv("HF_TOKEN")

if not hf_token:
    raise ValueError("HF_TOKEN not found")


# Analyzer → Qwen2.5-7B
analyzer_llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation",
    max_new_tokens=2000,
    temperature=0,
    huggingfacehub_api_token=hf_token,
)

analyzer_model = ChatHuggingFace(
    llm=analyzer_llm
)


# Customizer → Qwen2.5-14B
customizer_llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    task="text-generation",
    max_new_tokens=3000,
    temperature=0.1,
    huggingfacehub_api_token=hf_token,
)

customizer_model = ChatHuggingFace(
    llm=customizer_llm
)