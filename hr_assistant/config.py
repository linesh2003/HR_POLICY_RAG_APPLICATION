"""All the settings for the app in one place"""

import os
from dotenv import load_dotenv

load_dotenv()

# Load the env variables (API keys)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
JINA_API_KEY = os.getenv("JINA_API_KEY")

# Gateway 
PORTKEY_API_KEY = os.getenv("PORTKEY_API_KEY")

# Guard Model
GUARD_MODEL_NAME = "openai/gpt-oss-safeguard-20b" 

# Tracing
LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING")
LANGSMITH_ENDPOINT = os.getenv("LANGSMITH_ENDPOINT")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
LANGSMITH_PROJECT = os.getenv("LANGSMITH_PROJECT")

# Define the file path (folder and file name)
DATA_FILE_PATH = os.path.join("data", "hr_policy.txt")

#Define the local data base path where you want to store it
# VECTOR_STORE_PATH = os.path.join("data","faiss_index")

# qdrant vector db configuration
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME", "hr_policy")

# Define the Models (LLM + EMBEDDINGS)
LLM_MODEL_NAME = "openai/gpt-oss-20b"
EMBEDDINGS_MODEL_NAME = "jina-embeddings-v2-base-en"

# Chunking (chunk size + chunk overlap)
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Retrieval Results
TOP_K_RESULTS = 3

# System instructions
SYSTEM_PROMPT = (
    "You are a friendly HR assistant. Always use the search_hr_policy tool to look up "
    "facts before answering. If the answer isn't in the search results, say you don't "
    "know instead of guessing."
)

# Function for checking API Keys
def check_api_keys() -> None:
    """Stop the execution if the API key is missing or not valid"""
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. Adda valid API Key"
        )

    if not JINA_API_KEY:
        raise ValueError(
            "JINA_API_KEY is missing. Add a valid API key"
        )
      






