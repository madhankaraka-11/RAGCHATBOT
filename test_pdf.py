
from app.services.document_service import (extract_pdf_text,split_text)
file_path= "uploads/sample.pdf"
text=extract_pdf_text(file_path)
print(text)

chunks=split_text(text)
print("Toal chunks",len(chunks))
for i,chunks in enumerate(chunks):
    print(f"\n chunk{i+1}")
    print(chunks)