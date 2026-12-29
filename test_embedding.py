
from app.services.document_service import extract_pdf_text,split_text
from app.services.embedding_service import create_embeddings
text=extract_pdf_text("uploads/sample.pdf")
chunks=split_text(text)
embeddings=create_embeddings(chunks)
print("Total chunks:",len(chunks))
print("Embedding shape:",embeddings.shape)
print("First embeddings:")
print(embeddings[0])