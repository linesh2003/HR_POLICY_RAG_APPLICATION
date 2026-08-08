"""step6: Coonect to LLM(The "Brain" of the assistant)"""

from langchain_groq import ChatGroq
from hr_assistant import config


def get_llm():
    """Return a groq chat model. Reads the GROQ_API_KEY from the environment. """
    return ChatGroq(model = config.LLM_MODEL_NAME, temperature=0)