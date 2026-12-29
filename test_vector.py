
from app.services.document_service import extract_pdf_text, split_text
from app.services.embedding_service import create_embeddings
from app.services.vector_service import store_embeddings,collection

from test_pdf import chunks

text=extract_pdf_text("uploads/sample.pdf")
chunks=split_text(text)
embeddings=create_embeddings(chunks)
result=store_embeddings(chunks,embeddings)
print(result)
print("Total vector stored:",collection.count())
