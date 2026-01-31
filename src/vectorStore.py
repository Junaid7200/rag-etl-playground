from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from src.embedder import embed_chunks
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
# client = QdrantClient(path="../Data/qdrant_db")

def build_VectoStore():
    chunks, embeddings = embed_chunks()
    client = QdrantClient(path="Data/qdrant_db")
    client.create_collection(
        collection_name="db_normalization",
        vectors_config=VectorParams(size=384, distance=Distance.COSINE)
    )

    # Upload chunks
    points = []
    for i, chunk in enumerate(chunks):
        point = PointStruct(
            id=i,                         
            vector=embeddings[i].tolist(),
            payload=chunk                 
        )
        points.append(point)
    client.upsert(collection_name="db_normalization", points=points)



# hey HT, idk if you need a function that will encode the query and then search the vector store or a function that accepts an already encoded query and just does only search, so this function handles both cases
def search_chunks(query, top_k=3):
    if isinstance(query, str):
        query_vector = model.encode(query)
    else:
        query_vector = query
    client = QdrantClient(path="Data/qdrant_db")
    results = client.query_points(
        collection_name="db_normalization",
        query=query_vector,
        limit=top_k
    )
    return results

def get_formatted_chunks(chunks):
    refined_chunks = []
    for chunk in chunks.points:
        text = chunk.payload.get("text", "")
        refined_chunks.append(text)
    return refined_chunks