from src.retrieval.vector_store import load_vector_store
from src.retrieval.retrieve import retrieve_chunks
from src.rag.prompt import PROMPT_TEMPLATE
from src.rag.generator import generate_response

collection = load_vector_store()

def rag_pipeline(question):

    retrieved = retrieve_chunks(
        question,
        collection,
        k=5
    )

    context = "\n\n".join(
        retrieved["documents"][0]
    )

    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=question
    )

    answer = generate_response(prompt)

    return answer, retrieved
