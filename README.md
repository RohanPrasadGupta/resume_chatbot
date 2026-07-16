# Rohan's CV Chatbot API

A **Retrieval-Augmented Generation (RAG)** API that answers questions about Rohan Prasad Gupta’s professional background — skills, experience, education, certifications, and projects.

The service retrieves relevant profile chunks from a Pinecone vector index, then generates grounded answers with Anthropic Claude. It is designed to power the chat widget on [Rohan’s portfolio](https://rohanpdgupta-portfolio.netlify.app).

---

## Table of Contents

- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Knowledge Base](#knowledge-base)
- [Prerequisites](#prerequisites)
- [Environment Variables](#environment-variables)
- [Local Setup](#local-setup)
- [Ingesting Data into Pinecone](#ingesting-data-into-pinecone)
- [Running the API](#running-the-api)
- [API Reference](#api-reference)
- [RAG Pipeline Details](#rag-pipeline-details)
- [Deployment (Render)](#deployment-render)
- [Updating the Knowledge Base](#updating-the-knowledge-base)
- [Security & Limits](#security--limits)
- [Troubleshooting](#troubleshooting)

---

## How It Works

```
User question
    │
    ▼
FastAPI  (/ask)
    │
    ▼
Pinecone semantic search  (namespace: resume, top_k: 5)
    │
    ▼
Context formatting  (section-tagged chunks)
    │
    ▼
Claude (claude-haiku-4-5)  + system prompt (grounded answers only)
    │
    ▼
JSON response  { answer, sources, chunks_retrieved }
```

1. The client sends a natural-language question to `POST /ask`.
2. The query is enhanced with “Rohan” when missing, then searched against the Pinecone index `rohan-cv` in the `resume` namespace.
3. The top 5 matching chunks are formatted as context.
4. Claude answers **only** from that context (third person, no invented facts).
5. The API returns the answer plus source section labels and chunk count.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| API framework | FastAPI + Uvicorn |
| Vector database | Pinecone (inference / integrated embedding index) |
| LLM | Anthropic Claude (`claude-haiku-4-5-20251001`) |
| Rate limiting | SlowAPI (IP-based) |
| Config | `python-dotenv` |
| Hosting | Render (`render.yaml`) |
| Frontend consumer | Portfolio on Netlify (`rohanpdgupta-portfolio.netlify.app`) |

---

## Project Structure

```
resume_chatbot/
├── main.py                 # FastAPI app: CORS, rate limits, /health, /ask
├── rag.py                  # Retrieve → format context → generate answer
├── ingest.py               # Upsert knowledge-base chunks into Pinecone
├── requirements.txt        # Python dependencies (pinned)
├── render.yaml             # Render web service definition
├── .env                    # Local secrets (not committed)
├── .gitignore
└── knowledge_base/
    ├── __init__.py
    ├── cv_data.py          # Resume / CV chunks (24)
    ├── aiandrag_data.py    # AiAndRAG learning project chunks (12)
    └── virtualsoc_data.py  # VirtualSOC-LLM work project chunks (13)
```

| File | Role |
| --- | --- |
| `main.py` | HTTP layer: validation, CORS, rate limiting, response models |
| `rag.py` | Core RAG logic and Claude system prompt |
| `ingest.py` | One-shot script to load all chunks into Pinecone |
| `knowledge_base/*.py` | Source-of-truth text chunks + metadata |

---

## Knowledge Base

All content is stored as Python lists of chunk dicts and upserted into Pinecone under namespace **`resume`**.

**Total: 49 chunks** across three sources.

### 1. `cv_data.py` (24 chunks)

Derived from Rohan’s CV (`Rohan_Prasad_Gupta(CV).pdf`). Covers:

| Section | Content |
| --- | --- |
| Profile | Summary, location, stack overview |
| Contact | Email, phone, location, links |
| Technical Skills | Languages, frontend, backend, AI/automation, cloud/DevOps, databases |
| Professional Experience | RV Connex, Mercantile Office System, Online Saathi / Leapfrog |
| Key Projects | Restaurant Management System, THE CART e-commerce |
| Education | M.Sc. AI & IoT (SIIT), B.Tech. CSE |
| Certifications | Anthropic Claude API, AWS Developer Associate, Google Data Analytics |

### 2. `aiandrag_data.py` (12 chunks)

Learning project **AiAndRAG** — local RAG with Python, LangChain, ChromaDB, Neo4j, Ollama, LangGraph:

- Basic RAG pipeline (chunking, embeddings, ChromaDB, Ollama)
- Advanced RAG (query rewriting, multi-query, compression, prompts)
- Agentic RAG (LangGraph, multi-tool agents, query decomposition)
- Graph RAG with Neo4j and local LLMs via Ollama

### 3. `virtualsoc_data.py` (13 chunks)

Work project **VirtualSOC-LLM** at RV Connex — AI SOC investigation platform:

- FastAPI + AWS Bedrock incident analysis
- Alert structuring, risk verdicts, remediation
- Neo4j threat correlation, PostgreSQL persistence, Redis caching
- Structured reports and chatbot-assisted investigation

### Chunk format

Ingest expects each chunk roughly as:

```python
{
    "id": "unique_chunk_id",
    "text": "Natural language content used for embedding and retrieval...",
    "metadata": {
        "section": "Professional Experience",  # or projects, skills, etc.
        "type": "work_experience",
        "company": "RV Connex",               # optional
        "project": "VirtualSOC-LLM",          # optional
        # ... other flat fields
    }
}
```

`ingest.py` flattens list/dict metadata values (Pinecone accepts strings, numbers, and booleans only) and upserts records as:

```python
{"_id": "...", "text": "...", **flat_metadata}
```

---

## Prerequisites

- Python 3.11+ (tested with 3.11)
- A [Pinecone](https://www.pinecone.io/) account with an index named **`rohan-cv`** that supports integrated text search / `upsert_records`
- An [Anthropic](https://www.anthropic.com/) API key with access to Claude Haiku

---

## Environment Variables

Create a `.env` file in the project root (it is gitignored):

```env
ANTHROPIC_API_KEY=sk-ant-...
PINECONE_API_KEY=...
PINECONE_HOST=https://your-index-host.svc.pinecone.io
```

| Variable | Used by | Description |
| --- | --- | --- |
| `ANTHROPIC_API_KEY` | `rag.py` | Claude API authentication |
| `PINECONE_API_KEY` | `rag.py`, `ingest.py` | Pinecone authentication |
| `PINECONE_HOST` | `ingest.py` | Full index host URL for upserts |
| `PINECONE_NAMESPACE` | Render only | Set to `resume` in `render.yaml` (code hardcodes `resume` in `rag.py` / `ingest.py`) |

**Notes**

- Runtime retrieval in `rag.py` connects with `pc.Index("rohan-cv")` (index name).
- Ingestion uses `pc.Index(host=os.getenv("PINECONE_HOST"))` (host URL).
- Never commit `.env` or API keys.

---

## Local Setup

```bash
# Clone and enter the repo
git clone <your-repo-url>
cd resume_chatbot

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure secrets
cp .env.example .env       # or create .env manually
# Edit .env with your keys
```

There is no committed `.env.example`; use the [Environment Variables](#environment-variables) section as the template.

---

## Ingesting Data into Pinecone

Run once after creating the index, and again whenever knowledge-base files change:

```bash
source venv/bin/activate
python ingest.py
```

Expected output shape:

```
Total chunks to ingest: 49
  CV chunks:        24
  AiAndRAG chunks:  12
  VirtualSOC chunks:13

Ingesting to Pinecone...
  Uploaded 49/49 records

✅ Done. Total vectors in index: ...
```

Records are uploaded in batches of **50** to the `resume` namespace.

---

## Running the API

```bash
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

- Interactive docs: [http://localhost:8000/docs](http://localhost:8000/docs)
- Health check: [http://localhost:8000/health](http://localhost:8000/health)

---

## API Reference

### `GET /health`

Liveness check.

**Response**

```json
{
  "status": "ok",
  "service": "rohan-cv-bot"
}
```

### `POST /ask`

Ask a question about Rohan’s profile.

**Rate limit:** `10` requests per hour per client IP.

**Request body**

```json
{
  "question": "What technologies does Rohan use?"
}
```

| Field | Rules |
| --- | --- |
| `question` | Required string; min length 3 (after trim); max length 500 |

**Success response** (`AskResponse`)

```json
{
  "answer": "Rohan has expertise in Next.js, React, TypeScript, Go, Node.js, and MongoDB...",
  "sources": ["Technical Skills", "Profile"],
  "chunks_retrieved": 5
}
```

| Field | Meaning |
| --- | --- |
| `answer` | Claude’s grounded reply |
| `sources` | Unique section labels from retrieved chunks |
| `chunks_retrieved` | Number of Pinecone hits used as context |

**Error responses**

| Status | When |
| --- | --- |
| `400` | Question shorter than 3 characters or longer than 500 |
| `429` | Rate limit exceeded (`10/hour`) |

**Example (curl)**

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What did Rohan build at RV Connex?"}'
```

---

## RAG Pipeline Details

Implemented in `rag.py`:

| Constant | Value | Purpose |
| --- | --- | --- |
| Index | `rohan-cv` | Pinecone index name |
| Namespace | `resume` | Isolates CV vectors |
| `TOP_K` | `5` | Chunks retrieved per question |
| Model | `claude-haiku-4-5-20251001` | Fast, low-cost generation |
| `max_tokens` | `500` | Caps answer length |

### Query enhancement

If the question does not already contain “Rohan”, the retriever prefixes it (`"Rohan " + question`) to improve semantic matching against first-person-style profile text.

### System prompt behavior

The assistant:

1. Answers **only** from retrieved context (no general knowledge).
2. Refers to Rohan in the **third person**.
3. Declines off-topic questions with a fixed redirect message.
4. Says it lacks information when context does not contain the answer.
5. Does not invent or infer facts not present in the chunks.

### Debug helper

`debug_retrieve(question)` in `rag.py` prints the raw Pinecone search payload (JSON) for local retrieval debugging.

---

## Deployment (Render)

`render.yaml` defines a Python web service:

| Setting | Value |
| --- | --- |
| Service name | `rohan-cv-bot` |
| Build | `pip install -r requirements.txt` |
| Start | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| Env (secrets) | `ANTHROPIC_API_KEY`, `PINECONE_API_KEY` |
| Env (fixed) | `PINECONE_NAMESPACE=resume` |

Set secret env vars in the Render dashboard. After deploy, confirm `/health` and test `/ask` from the allowed frontend origin.

### CORS

Allowed origins in `main.py`:

- `http://localhost:3000` (local frontend)
- `https://rohanpdgupta-portfolio.netlify.app` (production portfolio)

Allowed methods: `GET`, `POST`. Credentials enabled; headers `*`.

---

## Updating the Knowledge Base

1. Edit or add chunks in `knowledge_base/cv_data.py`, `aiandrag_data.py`, and/or `virtualsoc_data.py`.
2. Keep a unique `id` per chunk (upserts overwrite by `_id`).
3. Prefer clear, self-contained `text` so retrieval works without neighboring chunks.
4. Re-run ingestion:

   ```bash
   python ingest.py
   ```

5. Restart or redeploy the API if needed (retrieval reads live from Pinecone; no restart required for vector updates alone).

---

## Security & Limits

- API keys live only in `.env` / host secrets — never in source.
- Input validation: question length 3–500 characters.
- Rate limiting: **10 requests/hour/IP** via SlowAPI.
- Answers are constrained by the system prompt to profile context only.

---

## Troubleshooting

| Issue | What to check |
| --- | --- |
| `401` / auth errors from Anthropic or Pinecone | `ANTHROPIC_API_KEY` / `PINECONE_API_KEY` in `.env` |
| Ingest fails connecting to index | `PINECONE_HOST` matches the index host in the Pinecone console |
| Empty or weak answers | Re-run `ingest.py`; use `debug_retrieve()`; confirm namespace `resume` and index `rohan-cv` |
| CORS errors in browser | Origin must be listed in `main.py`; methods must be GET/POST |
| `429 Too Many Requests` | Wait for the hourly window or adjust `@limiter.limit` in `main.py` |
| `Question too short` / `too long` | Send 3–500 characters |

---

## License

Private portfolio project for Rohan Prasad Gupta. Not licensed for public redistribution unless stated otherwise.
