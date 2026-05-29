from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)

def generate_question(context: str):

    if not context.strip():
        return "Please provide some text."

    prompt = f"Generate a question from this text: {context}"

    result = generator(
        prompt,
        max_length=50
    )

    return result[0]["generated_text"]