# Excel RAG PoC

This is a Proof-of-Concept (PoC) for a Retrieval-Augmented Generation (RAG) system that ingests data from an Excel file and allows natural language querying.

## Features
- **Data Ingestion**: Loads data from multiple sheets in an Excel file.
- **Embeddings**: Converts text data into vector embeddings using OpenAI.
- **Vector Store**: Stores embeddings in a local FAISS index for efficient retrieval.
- **RAG Pipeline**: Uses LangChain to retrieve relevant context and generate answers using OpenAI's GPT models.

## Setup

1.  **Install Dependencies**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

2.  **Environment Variables**:
    Create a `.env` file in the root directory and add your OpenAI API key:
    ```
    OPENAI_API_KEY=sk-your-api-key-here
    ```

3.  **Data Preparation**:
    Place your Excel file in `data/project_data.xlsx`.
    (A sample file is automatically generated if you run `src/create_sample_data.py`)

## Usage

1.  **Ingest Data**:
    Run the ingestion script to process the Excel file and create the vector store.
    ```bash
    python src/ingest.py
    ```

2.  **Query Data**:
    Run the main script to start the interactive query interface.
    ```bash
    python src/main.py
    ```

## Project Structure
- `data/`: Contains the input Excel file.
- `vectorstore/`: Stores the FAISS index.
- `src/`: Source code.
    - `config.py`: Configuration settings.
    - `ingest.py`: Data ingestion logic.
    - `rag.py`: RAG pipeline definition.
    - `main.py`: CLI entry point.
