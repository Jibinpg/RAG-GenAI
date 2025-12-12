import json
import os
import sys
import time
from pypdf import PdfReader

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from src.ingestion.mock_data import MOCK_POSTS

PDF_PATH = "r12uz0147ej0120-rzv2h-evaluation-kit.pdf"
DATA_DIR = "data/raw"

def extract_pdf_data():
    if not os.path.exists(PDF_PATH):
        print(f"Error: PDF not found at {PDF_PATH}")
        return

    print(f"Reading PDF: {PDF_PATH}...")
    reader = PdfReader(PDF_PATH)
    
    # Extract text from pages
    # We will chunk it roughly by page or sections for the "forum post" simulation
    # Since this is a manual, we can treat each major section as a "Knowledge Base Article"
    
    new_entries = []
    
    # Simplified extraction: 1 page = 1 entry (or chunk)
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if not text or len(text) < 50:
            continue
            
        # Create a mock "Knowledge Base" entry
        entry = {
            "url": f"local://manual/rzv2h-evk/page/{i+1}",
            "title": f"RZ/V2H Evaluation Kit Manual - Page {i+1}",
            "content": f"Source: RZ/V2H Evaluation Kit User's Manual (r12uz0147ej0120)\n\n{text}",
            "scraped_at": time.time()
        }
        new_entries.append(entry)
        
    print(f"Extracted {len(new_entries)} pages from PDF.")
    
    # Combine with existing mock data
    all_data = MOCK_POSTS + new_entries
    
    output_path = os.path.join(DATA_DIR, "scraped_data.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(all_data, f, indent=2)
    
    print(f"Saved total {len(all_data)} items (Mock + PDF) to {output_path}")

if __name__ == "__main__":
    extract_pdf_data()
