from sentence_transformers import SentenceTransformer
from src.parse_chunk import make_chunks



def embed_chunks():
    chunks = make_chunks()
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = model.encode([chunk['text'] for chunk in chunks])
    return chunks, embeddings