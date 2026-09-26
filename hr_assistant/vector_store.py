"""Step4: Store the Chunked Embeddings in the FAISS DB so that we can search them."""

import os
from langchain_community.vectorstores import FAISS
from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

# Build the vector store(FAISS)

def build_vector_store(chunks):
    """Embed every chunk and build a searchable faiss index in memory"""
    logger.info("Embedding %d chunk(s) and building FAISS index...", len(chunks))
    embeddings_model = get_embeddings_model()
    vector_store = FAISS.from_documents(chunks, embeddings_model)
    logger.info("Faiss index built in memory")
    return vector_store

# Save teh vector store

def save_vector_store(vector_store, path: str = config.VECTOR_STORE_PATH) -> None:
    """Save the FAISS index to the disk, so we need not rebuild it every time."""
    vector_store.save_local(path)
    logger.info("Saved FAISS index to'%s'",path)


# Load vector store(FAISS)

def load_vector_store(path: str = config.VECTOR_STORE_PATH):
    """Load the previously stored FAISS index from the disk."""
    logger.info("Loading FAISS index from '%s'", path)
    embeddings_model = get_embeddings_model()
    return FAISS.load_local(path, embeddings_model, allow_dangerous_deserialization= True )


#Check if vector store exists(FAISS)

def vector_store_exists(path: str = config.VECTOR_STORE_PATH) -> bool:
    """Check is the saved FAISS Index alreadyb exists on the disk."""
    return os.path.exists(os.path.join(path, "index.faiss"))


# get retriever method

def get_retriever(vector_store, k:int = config.TOP_K_RESULTS):
    """Turn a vector store into a retriever that returns top-k matching chunks."""
    logger.info("Creating retriever with top_k=%d", k)
    return vector_store.as_retriever(search_kwargs ={"k": k})