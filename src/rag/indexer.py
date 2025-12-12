import json
import os
from src.rag.vector_store import VectorStore

RAW_DATA_PATH = "data/raw/scraped_data.json"

def run_indexing():
    if not os.path.exists(RAW_DATA_PATH):
        print(f"No data found at {RAW_DATA_PATH}. Run scraping/mock_data first.")
        return

    with open(RAW_DATA_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Basic cleaning/chunking could happen here
    # For now, we treat each "Question + Answer" block as one document
    documents = []
    for entry in data:
        # Create a rich context string
        context = f"Title: {entry['title']}\n\n{entry['content']}"
        documents.append({
            "content": context,
            "url": entry['url'],
            "title": entry['title']
        })
    
    vs = VectorStore()
    vs.add_documents(documents)
    print("Indexing complete.")

if __name__ == "__main__":
    run_indexing()
