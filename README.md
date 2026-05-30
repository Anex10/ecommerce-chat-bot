# ecommerce-chat-bot

A conversational AI backend for e-commerce, built with **FastAPI**, **Ollama LLM**, **RAG (Retrieval-Augmented Generation)**, and **Neo4j** as the knowledge graph database. Product data is loaded from structured JSON files.

---

## Overview

This system powers a smart shopping assistant that can answer product-related questions, make recommendations, and retrieve relevant product information using a RAG pipeline grounded in Neo4j graph queries — without relying on a vector database.

```
User Query
    │
    ▼
FastAPI Endpoint
    │
    ▼
RAG Pipeline
  ├── Neo4j Graph Query  ──► Retrieved Product Context
  └── Ollama LLM         ──► Final Natural Language Response
```

---

##  Tech Stack

| Layer              | Technology              |
|--------------------|-------------------------|
| API Framework      | FastAPI                 |
| LLM Runtime        | Ollama (local)          |
| RAG Orchestration  | Custom Python pipeline  |
| Knowledge Graph DB | Neo4j                   |
| Data Source        | JSON (product catalog)  |
| Language           | Python 3.10+            |

---



## Setup & Installation

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally
- Neo4j (local instance or [Neo4j AuraDB](https://neo4j.com/cloud/platform/aura-graph-database/))

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ecommerce-chatbot-backend.git
cd ecommerce-chatbot-backend
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```



### 5. Pull the Ollama Model

```bash
ollama pull llama3
```

> You can substitute `llama3` with any model supported by Ollama (e.g., `mistral`, `gemma`, `phi3`).

### 6. Ingest Product Data into Neo4j

```bash
python scripts/ingest_data.py
```

This reads `data/products.json` and populates Neo4j with product nodes and relationships.

### 7. Start the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

---

## Product Data Format

Products are stored in `data/products.json`. Each entry follows this structure:

```json
[
  {
        "id":"P001",
        "name":"Men Slim Fit Shirt",
        "category":"Shirt",
        "gender":"Men",
        "brand":"Rare Rabbit",
        "price":1299,
        "sizes":["S","M","L","XL"],
        "colors":["Blue","White"],
        "material":"Cotton",
        "description":"Breathable slim-fit cotton shirt for casual and office wear",
        "stock":25,
        "image_url":"https://via.placeholder.com/150"
    }
]
```

---

##  RAG Pipeline

The RAG pipeline works in two stages:

**1. Retrieval — Neo4j Graph Query**

Instead of a vector similarity search, the retriever uses structured Cypher queries against Neo4j to fetch relevant products based on extracted keywords, categories, or intent from the user's query.

```cypher
MATCH (p:Product)
WHERE toLower(p.category) CONTAINS $category
  AND p.in_stock = true
RETURN p.name, p.price, p.description, p.rating
ORDER BY p.rating DESC
LIMIT 5
```

**2. Generation — Ollama LLM**

The retrieved product context is injected into a prompt and sent to the local Ollama model to produce a natural language response.

```
System: You are a helpful e-commerce shopping assistant.
         Use the following product data to answer the user's question.

Context:
{retrieved_products}

User: {user_query}
```

---

##  API Endpoints

### `POST /chat`

Send a message to the chatbot and receive a response.

**Request Body:**
```json
{
  "session_id": "abc123",
  "message": "Show me wireless headphones under $200"
}
```

**Response:**
```json
{
  "session_id": "abc123",
  "reply": "Here are some great wireless headphones under $200: ...",
  "sources": ["P001", "P007"]
}
```

---

### `GET /health`

Check if the API and dependencies are running.

```json
{
  "status": "ok",
  "neo4j": "connected",
  "ollama": "reachable"
}
```

---

## Neo4j Graph Model

```
(:Product {id, name, price, description, rating, in_stock})
    │
    ├──[:BELONGS_TO]──► (:Category {name})
    ├──[:MADE_BY]──────► (:Brand {name})
    └──[:TAGGED_WITH]──► (:Tag {name})
```

This graph structure enables rich queries like "find all in-stock Sony electronics under $300 tagged wireless."

---

## Running Tests

```bash
pytest tests/ -v
```

---

##  Requirements

```
fastapi
uvicorn
pydantic
neo4j
httpx
python-dotenv
```

> Install all with: `pip install -r requirements.txt`

---

## Future Improvements

- Add conversation history / multi-turn memory
- Hybrid retrieval: combine Neo4j graph traversal with semantic similarity
- Admin endpoint for dynamic product catalog updates
- Auth & rate limiting for production deployment
- Streaming responses via Server-Sent Events (SSE)

---

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## License

[MIT](LICENSE)
