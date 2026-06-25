import chromadb

def load_vector_store():

    client = chromadb.PersistentClient(
        path="vector_store"
    )

    collection = client.get_collection(
        "complaints"
    )

    return collection
