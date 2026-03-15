from src.document_loader import load_txt
from src.rag_pipeline import RAGPipeline

def main():

    print("Loading document...")

    text = load_txt("data/sample_document.txt")

    rag = RAGPipeline()

    rag.build_or_load_index(text)

    print("RAG assistant ready.\n")

    while True:

        question = input("Ask a question (or type exit): ")

        if question.lower() == "exit":
            break

        answer = rag.query(question)

        print("\nAnswer:", answer)
        print()


if __name__ == "__main__":
    main()