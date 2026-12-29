
from fastapi import FastAPI

from app.api.routes import health
from app.api.routes import document
from app.api.routes import chat

from fastapi.middleware.cors import CORSMiddleware


app=FastAPI(
    title="RAG Chatbot Platform",
    description="Document Q&A and Smart Chatbot API",
    version="1.00"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
app.include_router(health.router)
app.include_router(document.router)
app.include_router(chat.router)
@app.get("/")
def welcome():
    return{
        "message":"backend stared sucessfully!"
    }
