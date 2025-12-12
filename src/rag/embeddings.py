import os
import openai
from chromadb.utils import embedding_functions

# Using Local Sentence Transformer for Embeddings
# Verified path: d:/GenAI/Hackathon_Chatbot/all-MiniLM-L6-v2
def get_embedding_function():
    # Use Chroma's built-in wrapper for SentenceTransformers
    # This automatically loads from the local path if it exists there, 
    # or downloads if not (but user said it's local)
    
    # We use the absolute path to be safe
    local_model_path = os.path.abspath("all-MiniLM-L6-v2")
    
    # Assuming the user unzipped the model there. 
    # If it's a raw file structure, SentenceTransformers usually expects the folder.
    
    return embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=local_model_path
    )
