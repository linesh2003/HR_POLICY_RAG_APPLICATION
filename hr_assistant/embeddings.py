"""Step3: Convert the text into number representation(vectors) using Jina Embeddings."""

from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

def get_embeddings_model():
    """Returns the Jina Embedding Model.
    Reads the JINA_API_KEY from the environment """
    logger.info("Initializing the Embeddings model '%s'", config.EMBEDDINGS_MODEL_NAME)
    return JinaEmbeddings(model_name= config.EMBEDDINGS_MODEL_NAME)