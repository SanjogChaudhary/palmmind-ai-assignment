# PalmMind AI Backend Assignment
Client
   │
   ▼
FastAPI
   │
   ├── Upload API
   ├── Search API
   └── Booking API
        │
        ▼
Services Layer
   ├── PDF Processing
   ├── Chunking
   ├── Embeddings
   ├── Qdrant
   ├── Redis
   ├── Gemini
   └── Booking Extraction
        │
        ▼
Storage
   ├── SQLite
   └── Qdrant

## Overview

This project is a FastAPI-based backend implementing a Retrieval-Augmented Generation (RAG) system for document question answering and interview booking.

Features include:

- PDF and TXT document ingestion
- Configurable chunking strategies
- Sentence Transformer embeddings
- Qdrant vector database
- SQLite metadata storage
- Redis chat memory
- Custom RAG pipeline (without RetrievalQAChain)
- Gemini-powered conversational responses
- LLM-based interview booking with persistent storage

---

## Tech Stack

- FastAPI
- SQLite
- Qdrant
- Redis
- Sentence Transformers
- Google Gemini
- Docker

---

## Setup

### Clone repository

```bash
git clone <repo-url>
cd palmmind-ai-assignment
```

### Create virtual environment

```bash
python -m venv venv

source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file

```text
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run Qdrant

```bash
docker run -d \
--name qdrant \
-p 6333:6333 \
qdrant/qdrant
```

---

## Run Redis

```bash
docker run -d \
--name redis \
-p 6379:6379 \
redis:7
```

---

## Start API

```bash
uvicorn app.main:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### POST /upload

Upload PDF or TXT documents.

Supports:

- fixed chunking
- sentence chunking

---

### POST /search

Conversational RAG endpoint.

Features:

- Semantic search
- Redis chat history
- Gemini response generation

Example:

```json
{
  "session_id":"session1",
  "question":"Where did Sanjog study?"
}
```

---

### POST /booking

Books an interview using LLM extraction.

Example:

```json
{
  "message":"Hi, I'm John. My email is john@gmail.com. I'd like an interview next Friday at 2 PM."
}
```

---

## Project Structure

```
app/
│
├── api/
├── services/
├── database/
├── utils/
│
uploads/
requirements.txt
README.md
```

---

## Architecture

```
Upload
   │
Extract Text
   │
Chunking
   │
Embeddings
   │
Qdrant
   │
Semantic Search
   │
Redis Memory
   │
Gemini
   │
Response

SQLite
 ├── Documents
 ├── Chunks
 └── Bookings
```

---

## Future Improvements

- Better retrieval ranking
- Metadata filtering
- Authentication
- Streaming responses
- Calendar integration for interview booking