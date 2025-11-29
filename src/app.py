import streamlit as st
from rag import get_rag_chain
from ingest import ingest_data
import os
from dotenv import load_dotenv
import shutil

# Load environment variables
load_dotenv()

# Page Config
st.set_page_config(
    page_title="Excel RAG Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for "Pop"
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #1e1e2f 0%, #2a2a40 100%);
        color: #ffffff;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #252538;
        border-right: 1px solid #3f3f5f;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #00d4ff !important;
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 700;
    }
    
    /* Chat Messages */
    .stChatMessage {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 10px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* User Message */
    .stChatMessage[data-testid="stChatMessage"]:nth-child(odd) {
        background-color: rgba(0, 212, 255, 0.1);
        border-color: rgba(0, 212, 255, 0.3);
    }

    /* Input Box */
    .stChatInputContainer {
        padding-bottom: 20px;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(90deg, #00d4ff 0%, #005bea 100%);
        color: white;
        border: none;
        border-radius: 25px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0, 212, 255, 0.4);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar for File Upload
with st.sidebar:
    st.title("📂 Data Management")
    st.markdown("Upload your Excel file to update the knowledge base.")
    
    uploaded_file = st.file_uploader("Choose an Excel file", type=['xlsx', 'xls'])
    
    if uploaded_file is not None:
        if st.button("🚀 Ingest Data"):
            with st.spinner("Processing your data... This may take a moment."):
                # Save uploaded file
                data_dir = "data"
                if not os.path.exists(data_dir):
                    os.makedirs(data_dir)
                
                file_path = os.path.join(data_dir, "uploaded_data.xlsx")
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Run ingestion
                success = ingest_data(file_path)
                
                if success:
                    st.success("✅ Data ingested successfully!")
                    st.cache_resource.clear() # Clear cache to reload chain
                else:
                    st.error("❌ Data ingestion failed. Check logs.")

    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.info("This RAG system allows you to chat with your Excel data. Upload a file to get started!")

# Main Chat Interface
st.title("🤖 Excel RAG Chatbot")
st.markdown("Ask questions about your data and get instant answers.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize RAG chain
@st.cache_resource
def load_chain():
    try:
        return get_rag_chain()
    except Exception as e:
        return None

chain = load_chain()

if not chain:
    st.warning("⚠️ Knowledge base is empty or not initialized. Please upload an Excel file in the sidebar to get started.")

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask a question about your Excel data..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Display assistant response
    with st.chat_message("assistant", avatar="🤖"):
        if chain:
            try:
                with st.spinner("Thinking..."):
                    response = chain.invoke({"input": prompt})
                    answer = response["answer"]
                    st.markdown(answer)
                    
                    # Optional: Display sources
                    if "context" in response:
                        with st.expander("🔍 View Sources"):
                            for doc in response["context"]:
                                source_info = f"**Sheet:** {doc.metadata.get('sheet', 'Unknown')} | **Row:** {doc.metadata.get('row', 'Unknown')}"
                                st.markdown(f"{source_info}\n\n_{doc.page_content}_")
                                st.divider()

                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"Error generating response: {e}")
        else:
             st.error("Please upload data to initialize the system.")
