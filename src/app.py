import streamlit as st
import json
import os
import sys

# Ensure project root is in path so 'src' imports work
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.rag.vector_store import VectorStore
import openai

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page Config
st.set_page_config(page_title="Renesas Engineering Community", layout="wide")

# ... (CSS and Header remain same) ...

# ----------------
# Sidebar: AI Assistant
# ----------------
st.sidebar.title("🤖 Renesas AI Assistant")
st.sidebar.info("Ask me technical questions about Renesas boards!")
# Key is now loaded from .env
api_key = os.getenv("FIREWORKS_API_KEY")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize Vector Store
@st.cache_resource
def get_vector_store():
    return VectorStore()

vs = get_vector_store()

# Chat Input
user_query = st.sidebar.text_input("How can I help you today?")
ask_btn = st.sidebar.button("Ask AI")

if ask_btn and user_query:
    # 1. Retrieve Context
    st.sidebar.write("🔍 Searching Knowledge Base...")
    results = vs.query_similar(user_query, n_results=2)
    
    context_str = ""
    # Retrieve top matches
    if results['documents']:
        for i, doc in enumerate(results['documents'][0]):
            meta = results['metadatas'][0][i]
            context_str += f"Source ({meta.get('title', 'Doc')}): {doc}\n\n"
    
    # 2. Generate Answer (using Fireworks AI / Llama 3)
    if api_key:
        try:
            client = openai.OpenAI(
                base_url="https://api.fireworks.ai/inference/v1",
                api_key=api_key
            )
            system_prompt = f"""You are a helpful expert assistant for Renesas microcontrollers. 
            Answer the user's question using ONLY the provided context below.
            If the answer is not in the context, say "I couldn't find that info in the forum."
            
            Context:
            {context_str}
            """
            
            resp = client.chat.completions.create(
                model="accounts/fireworks/models/llama-v3p3-70b-instruct",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_query}
                ],
                temperature=0.1
            )
            response_text = resp.choices[0].message.content
        except Exception as e:
             response_text = f"Error calling Fireworks LLM: {e}"
    else:
        # Dummy Response for POC without Key
        response_text = f"**[Simulation Mode]** based on retrieved context:\n\n{context_str[:200]}...\n\n(Please set `FIREWORKS_API_KEY` in your `.env` file to generate a full answer with Llama 3)"

    st.session_state.messages.append({"role": "user", "content": user_query})
    st.session_state.messages.append({"role": "assistant", "content": response_text})

# Display Chat History in Sidebar
for msg in st.session_state.messages:
    role_icon = "👤" if msg['role'] == "user" else "🤖"
    st.sidebar.markdown(f"**{role_icon} {msg['role'].title()}:** {msg['content']}")

# ----------------
# Main Content: Dummy Forum
# ----------------
st.markdown("## Latest Technical Discussions")
st.markdown("---")

# Load Mock Data for display
try:
    with open("data/raw/scraped_data.json", "r") as f:
        posts = json.load(f)
        
    for post in posts:
        st.markdown(f"""
        <div class="forum-post">
            <div class="post-title"><a href="{post['url']}" target="_blank">{post['title']}</a></div>
            <p>{post['content'][:200]}...</p>
            <small style='color:grey'>Last active: Just now</small>
        </div>
        """, unsafe_allow_html=True)
except Exception as e:
    st.error("No forum data found. Please run ingestion.")

