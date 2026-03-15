import faiss
import numpy as np
import pickle
import os


class VectorStore:

    def __init__(self, dimension):
        self.index = faiss.IndexFlatL2(dimension)
        self.text_chunks = []

    def add_embeddings(self, embeddings, chunks):

        self.index.add(np.array(embeddings))
        self.text_chunks.extend(chunks)

    def search(self, query_embedding, k=3):

        distances, indices = self.index.search(
            np.array([query_embedding]), k
        )

        results = [self.text_chunks[i] for i in indices[0]]

        return results

    def save(self, path="vector_index"):

        if not os.path.exists(path):
            os.makedirs(path)

        faiss.write_index(self.index, f"{path}/faiss.index")

        with open(f"{path}/chunks.pkl", "wb") as f:
            pickle.dump(self.text_chunks, f)

    def load(self, path="vector_index"):

        self.index = faiss.read_index(f"{path}/faiss.index")

        with open(f"{path}/chunks.pkl", "rb") as f:
            self.text_chunks = pickle.load(f)