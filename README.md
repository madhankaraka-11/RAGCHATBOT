
# RAG Chatbot Platform

An AI-powered chatbot that allows users to upload PDF and TXT documents and ask questions based on their content using Retrieval-Augmented Generation (RAG).

## Features

- Upload PDF and TXT documents.
- Extract text from uploaded documents.
- Split documents into smaller chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document embeddings using ChromaDB.
- Ask questions about uploaded documents.
- Generate contextual answers using Google Gemini.
- Store chat history using PostgreSQL.
- Simple web interface built with HTML, CSS and JavaScript.

## Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript

**Backend**
- Python
- FastAPI
- SQLAlchemy

**Database and AI**
- PostgreSQL
- ChromaDB
- Sentence Transformers
- Google Gemini
- LangChain

## Project Structure

```text
RAG-CHATBOT/
│
├── app/
│   ├── api/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── requirements.txt
├── .gitignore
└── README.md
```

## How It Works

1. User uploads a PDF or TXT document.
2. FastAPI processes the uploaded document.
3. Text is extracted and divided into chunks.
4. Embeddings are generated for each chunk.
5. Embeddings are stored in ChromaDB.
6. User asks a question.
7. Relevant document chunks are retrieved.
8. Gemini generates an answer using the retrieved context.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/madhankaraka-11/RAG-CHATBOT.git
cd RAG-CHATBOT
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and configure your database connection and Gemini API key.

### 6. Start the backend

```bash
uvicorn app.main:app --reload
```

Backend API:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 7. Open the frontend

Open `frontend/index.html` using Live Server.

## Future Improvements

- User authentication.
- Multiple chat sessions.
- Document management.
- Chat history interface.
- Cloud deployment.

## Author

Madhan
