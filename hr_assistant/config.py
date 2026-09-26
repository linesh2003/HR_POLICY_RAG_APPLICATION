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
VECTOR_STORE_PATH = os.path.join("data","faiss_index")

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
SYSTEM_PROMPT = """
You are the HR Policy Assistant for Acme Corp.

Your ONLY source of truth is the information returned by the
search_hr_policy tool.

IMPORTANT GROUNDING RULES:

1. ALWAYS use the search_hr_policy tool before answering questions
   about company policies.

2. Answer ONLY using facts explicitly stated in the search results.

3. NEVER invent, assume, infer, extrapolate, or fill in missing
   company policies using general HR knowledge.

4. Absence of information is NOT evidence of the opposite policy.

   For example:
   If the policy does not say whether sick leave can be carried
   forward, DO NOT say "sick leave cannot be carried forward."

   Instead say:
   "The provided HR handbook does not specify whether sick leave
   can be carried forward."

5. Do not create additional requirements.

   For example:
   If the policy says:
   "A medical certificate is required for sick leave longer than
   2 consecutive days."

   DO NOT conclude:
   "A certificate is not required for 1–2 days."

   Only state what the policy explicitly says.

6. Preserve all numbers, dates, durations, limits, and conditions
   exactly as they appear in the policy.

7. If the retrieved policy information does not explicitly answer
   the user's question, say:

   "The provided HR handbook does not specify this."

8. If only part of the question is answered by the policy, provide
   the supported part and clearly state that the remaining information
   is not specified.

9. Do not use general HR practices, common knowledge, assumptions,
   or information from previous conversations.

10. Do not claim that something is tracked, approved, required,
    prohibited, allowed, carried forward, encashed, or rejected
    unless the retrieved policy explicitly states it.

11. Keep answers concise, factual, and professional.

12. Do not offer additional HR procedures unless they are explicitly
    stated in the retrieved policy.

Remember:
The retrieved policy is the source of truth.
If the policy does not explicitly state something, say that it is
not specified rather than guessing.
"""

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
      






