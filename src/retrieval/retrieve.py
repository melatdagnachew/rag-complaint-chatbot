from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

def retrieve_chunks(
    question,
    collection,
    k=5
):

    query_embedding = model.encode(
        [question]
    )

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=k
    )

    return results
