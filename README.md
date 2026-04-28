# Multi-Agent Customer Operations System

Production-ready system using LangGraph + Groq.
# Multi-Agent Customer Operations System

A production-ready **Multi-Agent AI system** built using **LangGraph** and **Groq LLM (LLaMA 3.3 70B)** to handle customer support, sales, and general queries through intelligent agent orchestration.

---

## 🚀 Features

* Multi-agent architecture (Router, Support, Sales, Context, Memory, Supervisor)
* Dynamic request handling based on user intent
* Shared state using LangGraph
* FastAPI REST API
* Groq LLM integration (ultra-fast inference)
* Modular and scalable design
* In-memory conversation tracking (Redis-ready)

---

## 🧠 Architecture

```
User → FastAPI → Router Agent
     → Context Agent
     → (Support / Sales Agents)
     → Memory Agent
     → Supervisor Agent → Final Response
```

---

## 📂 Project Structure

```
multi-agent-customer-ops/
├── app/
│   ├── main.py
│   ├── router.py
│   ├── agents/
│   ├── schemas/
│   ├── services/
│   ├── orchestrator/
│   └── utils/
├── tests/
├── docs/
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone <repo>
cd multi-agent-customer-ops

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create `.env` file:

```
GROQ_API_KEY=your_groq_api_key_here
```

---

## ▶️ Run Server

```bash
uvicorn app.main:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

---

## 📡 API Usage

### POST `/api/chat`

#### Request:

```json
{
  "user_id": "123",
  "session_id": "abc",
  "message": "I want to buy a phone"
}
```

#### Response:

```json
{
  "response": "Here are our products."
}
```

---

## 🤖 Agents Overview

### 1. Router Agent

* Detects user intent
* Decides which agents to call

### 2. Context Agent

* Fetches user history/context

### 3. Support Agent

* Handles complaints, refunds, issues

### 4. Sales Agent

* Handles product queries & buying intent

### 5. Memory Agent

* Stores conversation history

### 6. Supervisor Agent

* Validates final output
* Ensures no contradictions

---

## 🔄 Flow Logic

1. User sends message
2. Router determines intent
3. Context is loaded
4. Relevant agents execute
5. Memory is updated
6. Supervisor validates response
7. Final response returned

---

## 🧪 Testing

```bash
pytest
```

---

## ⚠️ Current Limitations

* Router logic is rule-based (not LLM-driven)
* No persistent storage (Redis optional)
* Supervisor does not retry failed outputs yet
* Minimal validation and logging

---

## 🔥 Future Improvements

* LLM-based intelligent routing
* Dynamic LangGraph conditional edges
* Redis-based memory persistence
* Tool integrations (CRM, DB, APIs)
* Advanced supervisor correction loop
* Full observability (logs + tracing)

---

## 📌 Tech Stack

* LangGraph (Orchestration)
* Groq API (LLM)
* LLaMA 3.3 70B
* FastAPI
* Pydantic v2
* Python Logging
* pytest

---

## 👨‍💻 Author

Built for scalable AI backend systems and real-world customer operations.

---
"# Complete-Multi-Agent-System-with-LangGraph-and-Groq" 
