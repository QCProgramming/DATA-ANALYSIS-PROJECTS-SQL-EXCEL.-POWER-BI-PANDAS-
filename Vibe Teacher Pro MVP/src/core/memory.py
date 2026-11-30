import chromadb
from sentence_transformers import SentenceTransformer
import os


class ProjectMemory:
    def __init__(self, persist_dir="data/vector_db"):
        # Initialize ChromaDB with persistent storage
        self.client = chromadb.PersistentClient(path=persist_dir)
        self.collection = self.client.get_or_create_collection(name="codebase_index")
        # Load a lightweight, high-performance model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def index_file(self, file_path):
        """Reads a file and stores its content in the vector DB."""
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        embedding = self.model.encode(content).tolist()
        self.collection.add(
            documents=[content],
            embeddings=[embedding],
            ids=[file_path],
            metadatas=[{"path": file_path}]
        )
        print(f"Indexed: {file_path}")

    def query(self, query_text, n_results=2):
        """Retrieves relevant code chunks based on the query."""
        query_embedding = self.model.encode(query_text).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results["documents"]


# Verification Test
if __name__ == "__main__":
    memory = ProjectMemory()
    print("Memory Layer Initialized.")