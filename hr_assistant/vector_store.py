"""Step4: Store the Chunked Embeddings in the FAISS DB so that we can search them."""

import os
# from langchain_community.vectorstores import FAISS
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model
from hr_assistant.logger import get_logger

logger = get_logger(__name__)

# Build the vector store(FAISS)

# def build_vector_store(chunks):
#     """Embed every chunk and build a searchable faiss index in memory"""
#     logger.info("Embedding %d chunk(s) and building FAISS index...", len(chunks))
#     embeddings_model = get_embeddings_model()
#     vector_store = FAISS.from_documents(chunks, embeddings_model)
#     logger.info("Faiss index built in memory")
#     return vector_store

# Build the vector store(Qdrant)

def build_vector_store(chunks):
    """Embedd every chunk and upload it into the Qdrant vector db collection"""
    logger.info("Embedding %d chunk(s) and uploading to Qdrant collection '%s'...", len(chunks), config.QDRANT_COLLECTION_NAME)
    embeddings_model = get_embeddings_model()
    vector_store = QdrantVectorStore.from_documents(
        chunks,
        embedding = embeddings_model,
        url = config.QDRANT_URL,
        api_key = config.QDRANT_API_KEY,
        collection_name = config.QDRANT_COLLECTION_NAME,
    )
    logger.info("Qdrant collection '%s' built and uploaded", config.QDRANT_COLLECTION_NAME)
    return vector_store


# Save teh vector store

# def save_vector_store(vector_store, path: str = config.VECTOR_STORE_PATH) -> None:
#     """Save the FAISS index to the disk, so we need not rebuild it every time."""
#     vector_store.save_local(path)
#     logger.info("Saved FAISS index to'%s'",path)


# Load vector store(FAISS)

# def load_vector_store(path: str = config.VECTOR_STORE_PATH):
#     """Load the previously stored FAISS index from the disk."""
#     logger.info("Loading FAISS index from '%s'", path)
#     embeddings_model = get_embeddings_model()
#     return FAISS.load_local(path, embeddings_model, allow_dangerous_deserialization= True )

# Load vector store(Qdrant)
def load_vector_store():
    """Connect to the Qdrant vector db collection and load it into memory."""
    logger.info("connecting to qdrant cloud")
    embeddings_model = get_embeddings_model()
    return QdrantVectorStore.from_existing_collection(
        embedding = embeddings_model,
        url = config.QDRANT_URL,
        api_key = config.QDRANT_API_KEY,
        collection_name = config.QDRANT_COLLECTION_NAME,
    )


#Check if vector store exists(FAISS)

# def vector_store_exists(path: str = config.VECTOR_STORE_PATH) -> bool:
#     """Check is the saved FAISS Index alreadyb exists on the disk."""
#     return os.path.exists(os.path.join(path, "index.faiss"))

#Check if vector store exists(Qdrant)
def vector_store_exists() -> bool:
    """Check if a qdrant store already exists."""
    client = QdrantClient(
    url = config.QDRANT_URL,
    api_key = config.QDRANT_API_KEY,
    )
    return client.collection_exists(config.QDRANT_COLLECTION_NAME)


# get retriever method

def get_retriever(vector_store, k:int = config.TOP_K_RESULTS):
    """Turn a vector store into a retriever that returns top-k matching chunks."""
    logger.info("Creating retriever with top_k=%d", k)
    return vector_store.as_retriever(search_kwargs ={"k": k})