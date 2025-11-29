import os
import pandas as pd
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from config import DATA_DIR, VECTORSTORE_DIR, OPENAI_API_KEY

def load_excel_data(file_path):
    """
    Loads an Excel file and converts each row in each sheet into a Document.
    """
    xls = pd.ExcelFile(file_path)
    documents = []
    
    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name)
        # Handle NaN values
        df = df.fillna("")
        
        for index, row in df.iterrows():
            # Create a text representation of the row
            content_parts = []
            for col in df.columns:
                content_parts.append(f"{col}: {row[col]}")
            
            page_content = "\n".join(content_parts)
            
            # Add metadata
            metadata = {
                "source": file_path,
                "sheet": sheet_name,
                "row": index
            }
            
            doc = Document(page_content=page_content, metadata=metadata)
            documents.append(doc)
            
    return documents

def ingest_data(file_path=None):
    if not OPENAI_API_KEY:
        print("Error: OPENAI_API_KEY is missing. Please set it in a .env file.")
        return False

    if file_path is None:
        file_path = os.path.join(DATA_DIR, "project_data.xlsx")
    
    if not os.path.exists(file_path):
        print(f"Error: Data file not found at {file_path}")
        return False

    print(f"Loading data from {file_path}...")
    try:
        documents = load_excel_data(file_path)
        print(f"Loaded {len(documents)} documents.")

        print("Creating embeddings...")
        embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
        
        print("Creating vector store...")
        vectorstore = FAISS.from_documents(documents, embeddings)
        
        print(f"Saving vector store to {VECTORSTORE_DIR}...")
        vectorstore.save_local(VECTORSTORE_DIR)
        print("Ingestion complete!")
        return True
    except Exception as e:
        print(f"Error during ingestion: {e}")
        return False

if __name__ == "__main__":
    ingest_data()
