import chromadb
import uuid
import os
from .embeddings import get_embedding_function

PERSIST_DIR = "data/chroma_db"

class VectorStore:
    def __init__(self):
        # Persistent Client
        self.client = chromadb.PersistentClient(path=PERSIST_DIR)
        self.embedding_fn = get_embedding_function()
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="renesas_forum_posts",
            embedding_function=self.embedding_fn
        )

    def add_documents(self, documents):
        """
        documents: List of dicts with 'content', 'url', 'title'
        """
        ids = [str(uuid.uuid4()) for _ in documents]
        documents_text = [d['content'] for d in documents]
        metadatas = [{"url": d['url'], "title": d['title']} for d in documents]
        
        self.collection.add(
            ids=ids,
            documents=documents_text,
            metadatas=metadatas
        )
        print(f"Added {len(documents)} documents to vector store.")

    def query_similar(self, query_text, n_results=3):
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results

# Singleton instance if needed or usage pattern
