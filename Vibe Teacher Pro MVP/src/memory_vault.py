import chromadb
from src.utils.logger import logger

class MemoryVault:
    def __init__(self):
        """Initializes the Vector Database for Long-Term Memory."""
        try:
            self.client = chromadb.PersistentClient(path="./data/chroma_db")
            self.collection = self.client.get_or_create_collection(name="user_lessons")
            logger.info("MEMORY VAULT: Vector Database Initialized.")
        except Exception as e:
            logger.error(f"MEMORY VAULT FAILURE: {e}")

    def store_memory(self, user_id: str, content: str, metadata: dict):
        """Saves a lesson or interaction into the user's permanent memory."""
        self.collection.add(
            documents=[content],
            metadatas=[metadata],
            ids=[f"{user_id}_{hash(content)}"]
        )
        logger.info(f"MEMORY STORED: Data archived for User {user_id}")

    def recall_memory(self, query: str, n_results: int = 3):
        """Retrieves relevant context from the vault to help the AI answer."""
        results = self.collection.query(query_texts=[query], n_results=n_results)
        return results['documents']