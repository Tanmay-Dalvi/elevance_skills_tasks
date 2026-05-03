import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import streamlit as st

class VectorStore:
    def __init__(self, papers):
        self.papers = papers
        # Load embedding model
        # Using st.cache_resource internally if wrapped in app.py, but caching the model loading here gives a good user experience
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self._build_index()

    def _build_index(self):
        """Creates a FAISS index from the abstracts of the papers."""
        abstracts = [p['abstract'] for p in self.papers]
        embeddings = self.model.encode(abstracts, convert_to_numpy=True)
        dimension = embeddings.shape[1]
        
        # Initialize L2 distance index
        self.index = faiss.IndexFlatL2(dimension)
        # Add vectors to the index
        self.index.add(embeddings)

    def search(self, query, top_k=3):
        """Searches for the most relevant papers given a text query."""
        query_embedding = self.model.encode([query], convert_to_numpy=True)
        distances, indices = self.index.search(query_embedding, top_k)
        
        results = []
        # Return top_k matching papers
        for d, i in zip(distances[0], indices[0]):
            if i < len(self.papers):
                results.append(self.papers[i])
        return results
