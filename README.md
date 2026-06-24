# 🚀 System Design Playground

> Design distributed systems. Analyze architecture decisions. Learn system design through interactive experimentation.

System Design Playground is a full-stack platform that enables users to design distributed system architectures, visualize component relationships, detect architectural issues, and receive AI-powered feedback through a Retrieval-Augmented Generation (RAG) pipeline.

The platform combines graph-based architecture modeling, rule-based validation, and AI-assisted analysis to help developers understand scalability, reliability, and system design best practices.

---

# ✨ Features

## Interactive Architecture Builder

Design systems using common infrastructure components:

* Load Balancer
* API Server
* Database
* Cache
* Message Queue
* CDN
* Storage Service

Create connections between components to model real-world architectures.

---

## Graph-Based Architecture Modeling

Architectures are internally represented as directed graphs.

This enables:

* Dependency analysis
* Architecture visualization
* Bottleneck detection
* Future graph algorithms
* System topology inspection

---

## Rule-Based Analysis Engine

Automatically detects common system design issues:

### High Severity

* Missing Load Balancer
* Database Single Point of Failure

### Medium Severity

* Missing Cache Layer
* Missing Message Queue

The analysis engine is designed to be easily extended with additional architectural rules.

---

## AI-Powered Architecture Analysis

The platform includes a Retrieval-Augmented Generation (RAG) pipeline that provides:

* Architecture reviews
* Design recommendations
* Scalability suggestions
* Reliability improvements
* Educational explanations

Instead of relying solely on LLM knowledge, the AI retrieves relevant system design concepts from a curated knowledge base before generating recommendations.

---

## Architecture Summary Engine

Automatically generates:

* Total Components
* Total Connections
* Component Distribution
* Infrastructure Breakdown
* Architecture Statistics

---

# 📸 Screenshots

## Home Dashboard

![Home](screenshots/Home.png)

Interactive workspace for creating and managing architectures.

---

## Architecture Summary

![Summary](screenshots/Summary.png)

Overview of architecture statistics and infrastructure composition.

---

## Architecture Validation

![Validation](screenshots/Validations.png)

Automatic detection of architectural weaknesses and design issues.

---

## API Documentation

![Swagger](screenshots/Swagger.png)

Interactive FastAPI Swagger documentation.

---

# 🏗️ System Architecture

```text
Frontend
    │
    ▼
FastAPI Backend
    │
    ├── Architecture Service
    ├── Component Service
    ├── Connection Service
    ├── Analysis Engine
    ├── AI Analysis Service
    │
    ▼
RAG Pipeline
    │
    ├── Retriever
    ├── Vector Store
    ├── Prompt Builder
    └── LLM
    │
    ▼
Knowledge Base
```

---

# 🧠 RAG Knowledge Base

The AI analysis system retrieves information from curated system design documents covering:

* Caching
* Replication
* Database Sharding
* Load Balancing
* CDNs
* Message Queues
* Microservices
* Scalability Patterns

This allows the AI to provide recommendations grounded in system design principles.

---

# 🛠️ Tech Stack

## Backend

* FastAPI
* SQLAlchemy
* Pydantic
* SQLite

## AI / RAG

* LangChain
* ChromaDB
* OpenAI Embeddings
* Retrieval-Augmented Generation (RAG)

## Frontend

* HTML
* CSS
* JavaScript
* Cytoscape.js

## Development Tools

* Swagger UI
* Git
* GitHub
* UV

---

# 📂 Project Structure

```text
system-design-playground/
│
├── app/
│   ├── api/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── analysis/
│
├── rag/
│   ├── retriever.py
│   ├── vector_store.py
│   ├── prompt_builder.py
│   ├── llm.py
│   └── rag_service.py
│
├── knowledge/
│   ├── caching/
│   ├── databases/
│   ├── messaging/
│   ├── networking/
│   └── scalability/
│
├── scripts/
│   └── embed_docs.py
│
├── Frontend/
├── screenshots/
├── README.md
└── requirements.txt
```

---

# 📡 API Endpoints

## Architectures

```http
POST   /architectures
GET    /architectures
GET    /architectures/{id}
PATCH  /architectures/{id}
DELETE /architectures/{id}
```

## Components

```http
POST   /architectures/{id}/components
GET    /architectures/{id}/components
PATCH  /components/{id}
DELETE /components/{id}
```

## Connections

```http
POST   /architectures/{id}/connections
GET    /architectures/{id}/connections
DELETE /connections/{id}
```

## Analysis

```http
GET /architectures/{id}/analysis
```

## AI Analysis

```http
GET /architectures/{id}/ai-analysis
```

## Summary

```http
GET /architectures/{id}/summary
```

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/ritviktabishala/system-design-playground.git

cd system-design-playground
```

## Create Virtual Environment

```bash
uv venv
```

## Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
uv sync
```

or

```bash
pip install -r requirements.txt
```

---

# 📚 Build the Knowledge Base

Before using AI-powered analysis, generate the vector database from the system design documents.

Run:

```bash
python scripts/embed_docs.py
```

This creates the local Chroma vector store used by the RAG pipeline.

> The generated vector database is intentionally excluded from version control and can be rebuilt at any time.

---

# ▶️ Run the Application

Start the backend:

```bash
uvicorn main:app --reload
```

Backend:

```text
http://localhost:8000
```

Swagger Documentation:

```text
http://localhost:8000/docs
```

Frontend:

```text
Frontend/index.html
```

---

# 🎯 Future Improvements

* Drag-and-drop architecture editor
* Visual connection creation
* Architecture health scoring
* Cloud architecture templates
* Kubernetes analysis
* Export architecture diagrams
* Multi-user collaboration
* Real-time architecture sharing
* Advanced AI architecture reviews

---

# 📈 What This Project Demonstrates

* Backend Engineering
* REST API Design
* Database Modeling
* System Design Concepts
* Graph Data Structures
* Software Architecture
* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Prompt Engineering
* AI Integration
* Full-Stack Development

---

# 👨‍💻 Author

**Ritvik Rohan Reddy**

IIT Hyderabad

Backend Developer • System Design Enthusiast • AI Engineer
