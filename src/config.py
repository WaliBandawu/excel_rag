import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
VECTORSTORE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "vectorstore")

if not OPENAI_API_KEY:
    print("Warning: OPENAI_API_KEY not found in environment variables.")
