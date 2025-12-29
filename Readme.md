# Treasure Island Q&A - RAG Application

A **Retrieval-Augmented Generation (RAG)** system that enables users to ask questions about "Treasure Island" by Robert Louis Stevenson and receive accurate, context-grounded answers.

The application processes the document, creates semantic embeddings, stores them in a vector database, and uses an LLM to generate answers based on retrieved relevant passages.

---

## Features

- **Document Processing**: Automatic PDF ingestion and text extraction
- **Semantic Search**: FAISS-based vector similarity search
- **Context-Aware Answers**: LLM generates answers based on retrieved document chunks
- **Source Attribution**: Each answer includes references to source passages
- **FastAPI Backend**: RESTful API with `/ask` endpoint
- **Simple Chat Interface**: Minimal Next.js frontend for interaction
- **Command-Line Tools**: Easy document ingestion and server management

---

## Architecture
```
User Question
     ↓
Frontend (Next.js)
     ↓
Backend API (FastAPI)
     ↓
FAISS Vector Search
     ↓
Document Chunks Retrieval
     ↓
LLM Generation (HuggingFace)
     ↓
Answer + Source Citations
```

---

## Project Structure
```
treasure-island-rag/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── rag.py               # RAG pipeline logic
│   ├── ingest.py            # Document ingestion script
│   ├── vectorstore/         # FAISS index storage
│   ├── .env                 # Environment configuration
│   └── requirements.txt     # Python dependencies
│
├── frontend/
│   ├── app/
│   │   └── page.js          # Chat interface
│   ├── package.json
│   └── next.config.js
│
├── documents/
│   └── Schatzinsel_E.pdf    # Source document
│
└── README.md
```

---

## Installation & Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- HuggingFace account (for API token)

### Backend Setup
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Configure environment
echo "HF_TOKEN=your_huggingface_token" > .env

# Ingest document and build vector store
python ingest.py

# Start API server
uvicorn main:app --reload --port 8000

```

### Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Access the application at `http://localhost:3000`

---

## API Documentation

### Endpoint: `POST /ask`

**Request:**
```json
{
  "question": "Who is Long John Silver?"
}
```

**Response:**
```json
{
  "answer": "Long John Silver is the cook aboard the Hispaniola, a man with one leg and a parrot named Captain Flint. He is revealed to be the leader of the mutineers.",
  "sources": [
    "Chapter VIII - At the Sign of the 'Spy-Glass'",
    "Chapter XI - What I Heard in the Apple Barrel"
  ],
  "confidence": 0.87
}
```

---

## Technical Stack

**Backend:**
- **Framework**: FastAPI
- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2`
- **Vector Store**: FAISS (Facebook AI Similarity Search)
- **LLM**: HuggingFace Inference API
- **Document Processing**: PyPDF2

**Frontend:**
- **Framework**: Next.js 14
- **UI**: React with Tailwind CSS
- **API Client**: Fetch API

**Why These Choices:**
- FAISS: Fast, efficient vector search without external dependencies
- HuggingFace: Free inference API, no API costs
- Sentence Transformers: Excellent semantic understanding for retrieval


## Example Questions

Try asking:
- "Who is the narrator of the story?"
- "What happens to Long John Silver at the end?"
- "How does Jim discover the mutineers' plans?"
- "What is the name of the ship?"
- "Who is Ben Gunn?"

---

## Environment Variables

Create a `.env` file in the `backend/` directory:
```env
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxx

```
Get your HuggingFace token at: https://huggingface.co/settings/tokens



