"""Step6: Connect to LLM ( Brain of the Assistant )"""

from hr_assistant.gateway import get_gateway_llm
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def get_llm():
    """Returns a Groq chat model. Reads the GROQ_API_KEY from the environment."""
    logger.info("Initializing the LLM via Portkey gateway.")
    return get_gateway_llm()