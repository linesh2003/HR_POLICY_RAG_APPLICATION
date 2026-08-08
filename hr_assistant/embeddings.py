""" Step3: Convert the text into numbers(vectors) using JINA"""

from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config

def get_embeddings_model():
    """This function is going return the Jina embedding model and
    Reads the JINA_API_KEY FROM THE ENVIRONMENT"""
    return JinaEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)

