import chromadb
from chromadb.utils import embedding_functions
from src.utils.config import Config
from src.utils.logger import logger

# Initialize the persistent local database
# This stores your 'brain' in a folder called 'db' in your root
client = chromadb.PersistentClient(path="./db")

# Use a standard embedding function to turn text into math
# This is the industry-standard way to enable "Semantic Search"
embedding_fn = embedding_functions.DefaultEmbeddingFunction()

def get_or_create_collection(name: str):
    """
    Creates or retrieves a 'storage bin' for our AI memory.
    In the industry, we call these 'Collections'.
    """
    try:
        collection = client.get_or_create_collection(
            name=name,
            embedding_function=embedding_fn
        )
        logger.info(f"Vector Database collection '{name}' is active.")
        return collection
    except Exception as e:
        logger.error(f"Failed to initialize Vector DB: {e}")
        raise

# Initialize our primary lesson storage
lesson_memory = get_or_create_collection("lesson_repository")