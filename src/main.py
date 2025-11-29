import sys
from rag import get_rag_chain

def main():
    print("Initializing RAG system...")
    try:
        chain = get_rag_chain()
    except Exception as e:
        print(f"Error initializing RAG system: {e}")
        return

    print("RAG system ready! Type 'exit' to quit.")
    print("-" * 50)

    while True:
        query = input("\nEnter your question: ")
        if query.lower() in ["exit", "quit"]:
            break
        
        try:
            response = chain.invoke({"input": query})
            print(f"\nAnswer: {response['answer']}")
            
            # Optional: Print sources
            # print("\nSources:")
            # for doc in response['context']:
            #     print(f"- {doc.metadata['sheet']} (Row {doc.metadata['row']})")
                
        except Exception as e:
            print(f"Error processing query: {e}")

if __name__ == "__main__":
    main()
