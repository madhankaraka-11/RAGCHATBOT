
from app.services.retrieval_service import serach_document
from app.services.llm_service import generate_answer

question="What is RAG?"
results=serach_document(question)
documents=results["documents"][0]
context="\n".join(documents)

answer=generate_answer(question,context)
print("\nUser Question:",question)
print("\nAnswer:",answer)