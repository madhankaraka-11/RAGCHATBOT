import os
from google import genai
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is not found")

client=genai.Client(api_key=api_key)

def generate_answer(question:str,context:str):
    prompt=f"""
     You are a helpful AI assistant.

    Answer the user's question using only the
    information provided in the context.
    Context:
    {context}
    Question:
    {question}
    If the answer is not available in the context,
    say that you don't know based on the provided documents
    """

    response=client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    return response.text
    