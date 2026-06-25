from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

def generate_response(prompt):

    response = generator(
        prompt,
        max_new_tokens=200
    )

    return response[0]["generated_text"]
