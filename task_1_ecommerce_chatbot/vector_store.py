import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load the embedding model (modern and efficient)
# Using a popular model that gives good results for similarity search
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embeddings(texts):
    """Convert a list of strings into a list of embeddings."""
    if isinstance(texts, str):
        texts = [texts]
    return embedding_model.encode(texts)

def create_vector_store(texts):
    """Initialize a FAISS index with provided texts."""
    embeddings = get_embeddings(texts)
    dimension = embeddings.shape[1]
    
    # Using L2 distance for similarity
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings).astype('float32'))
    
    return index, texts

def add_to_vector_store(index, texts_list, new_texts):
    """Add new texts and their embeddings to the existing FAISS index."""
    if not new_texts:
        return index, texts_list
        
    new_embeddings = get_embeddings(new_texts)
    index.add(np.array(new_embeddings).astype('float32'))
    
    # Extend the original list of texts to maintain mapping
    texts_list.extend(new_texts)
    return index, texts_list

def search_vector_store(index, texts_list, query, k=3):
    """Retrieve top-k relevant text chunks for a query."""
    query_embedding = get_embeddings([query])
    distances, indices = index.search(np.array(query_embedding).astype('float32'), k)
    
    results = []
    for idx in indices[0]:
        if idx != -1 and idx < len(texts_list):
            results.append(texts_list[idx])
            
    return results
