from src.vectorStore import search_chunks, build_VectoStore
import warnings

# Optional: Suppress the annoying max_size warning
warnings.filterwarnings("ignore", category=FutureWarning)


# build_VectoStore()

query = "What are the 3 main types of anomalies in database normalization which we try to fix?"
results = search_chunks(query, top_k=3)
print(results)
