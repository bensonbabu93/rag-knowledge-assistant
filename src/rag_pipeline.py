import os
from src.embedder import embed_text
from src.vector_store import VectorStore
from src.llm_client import ask_llm
from src.document_loader import chunk_text


class RAGPipeline:

    def __init__(self):

        self.vector_store = None

    def build_or_load_index(self, text):

        index_path = "vector_index/faiss.index"

        if os.path.exists(index_path):

            print("Loading existing vector index...")

            dummy_embedding = embed_text(["test"])[0]
            dimension = len(dummy_embedding)

            self.vector_store = VectorStore(dimension)
            self.vector_store.load()

        else:

            print("Building new vector index...")

            chunks = chunk_text(text)

            embeddings = embed_text(chunks)

            dimension = len(embeddings[0])

            self.vector_store = VectorStore(dimension)

            self.vector_store.add_embeddings(embeddings, chunks)

            self.vector_store.save()

    def query(self, question):

        query_embedding = embed_text([question])[0]

        context_chunks = self.vector_store.search(query_embedding)

        context = "\n".join(context_chunks)

        answer = ask_llm(context, question)

        return answer, context_chunks