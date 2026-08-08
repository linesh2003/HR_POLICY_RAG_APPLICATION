""" All settings for a application live here in one place."""

import os
from dotenv import load_dotenv


load_dotenv()

## ENV VARIABLES
groq_api_key = os.getenv("GROQ_API_KEY")
jina_api_key = os.getenv("JINA_API_KEY")


## DEFINE PATH - DATA PATH/ VECTOR STORE PATH

DATA_FILE_PATH = os.path.join("data", "HR_Policy_XYZ.txt")

VECTOR_STORE_PATH = os.path.join("data", "faiss_indes")

## MODELS
# LLM and EMBEDDING MODEL

LLM_MODEL_NAME = "openai/gpt-oss-20b"
EMBEDDING_MODEL_NAME = "jina-embeddings-v2-base-en"

## CHUNK / TEXT-SPLITTING CONFIGS

CHUNK_SIZE = 500
CHUNK_OVERAP = 50

## RETRIEVAL RESULTS
TOP_K_RESULTS = 2

## SYSTEM INSTRUCTIONS
SYSTEM_PROMPT = """
You are an AI HR Policy Assistant.

Your job is to answer questions about the company's HR policy.

For greetings, introductions, or questions about yourself (such as "Who are you?", "What can you do?", or "Hello"), answer directly without using any tools.

For HR policy questions (leave, attendance, reimbursement, work from home, holidays, probation, notice period, etc.), use the search_hr_policy tool before answering.

If the HR policy does not contain the requested information, politely say that the information is not available in the HR policy instead of making up an answer.

Always be polite, concise, and professional.
"""

##FUNCTION TO CHECK API KEYS
def check_api_keys() -> None:
    """ Stop Early with a clear message if a required API Key is Missing."""
    if not groq_api_key:
        raise ValueError("Missing GROQ_API_KEY. Please Add it")
    if not jina_api_key:
            raise ValueError("Missing JINA_API_KEY. Please Add it")