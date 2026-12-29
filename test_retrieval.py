from app.services.retrieval_service import  serach_document
query="What is RAG?"
result= serach_document(query)
print("Search Results:")
for document in result["documents"][0]:
   print(document)