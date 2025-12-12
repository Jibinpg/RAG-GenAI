# Renesas AI Chatbot POC

This project is a Proof of Concept (POC) for a GenAI-based chatbot that assists users with technical queries about Renesas boards. It utilizes Retrieval-Augmented Generation (RAG) to provide answers based on forum discussions and technical manuals.

## Features
- **Mock Forum UI**: Simulates the Renesas Community Forum experience.
- **RAG Pipeline**: Retrieves relevant info from a local Knowledge Base.
- **AI Assistant**: Sidebar chatbot powered by Llama 3 (via Fireworks AI).
- **Multi-Source Data**: Ingests data from mock forum posts and PDF manuals.
- **Local Embeddings**: Uses `all-MiniLM-L6-v2` locally for privacy and cost efficiency.

## Prerequisites
- Python 3.9+
- [Optional] Fireworks AI API Key (for Llama 3 generation)

## Installation

1.  **Clone/Open the project**
2.  **Create Virtual Environment & Install Dependencies**:
    You can simply run the provided batch script:
    ```powershell
    .\setup_env.bat
    ```
    Or manually:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    pip install -r requirements.txt
    pip install sentence-transformers pypdf
    ```

3.  **Configure API Key**:
    - Open the `.env` file in the root directory.
    - Add your Fireworks API key:
      ```env
      FIREWORKS_API_KEY=your_key_here
      ```
    - If you don't have a key, the bot will run in "Simulation Mode" (showing retrieved context only).

## Data Setup

1.  **Generate Knowledge Base**:
    Build the initial dataset (Mock Forum Posts + PDF Manuals):
    ```bash
    # Generate mock posts and extract PDF data
    python src/ingestion/add_pdf_data.py
    ```

2.  **Index Data**:
    Create the Vector Database (Embeddings):
    ```bash
    python -m src.rag.indexer
    ```
    *Note: If you encounter conflicts, delete the `data/chroma_db` folder and re-run the indexer.*

## Running the Application

Start the Streamlit web interface:
```bash
streamlit run src/app.py
```

## Usage
1.  The main page displays the "Forum Threads" (Knowledge Base).
2.  Open the **Sidebar**.
3.  Type a question (e.g., *"How to measure power on RA2E1?"* or *"What is Jumper 16 for?"*).
4.  The AI will answer based on the indexed data.

## Project Structure
- `src/app.py`: Main Streamlit Application.
- `src/rag/`: Retrieval Logic (Embeddings, Vector Store).
- `src/ingestion/`: Data generation scripts (Mock data, PDF parser).
- `data/`: Stores raw JSON data and ChromaDB vector files.
