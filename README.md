# RedhuS AI – AI Service Desk Copilot

An intelligent AI-powered service desk application that helps streamline IT support operations through Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), semantic search, and automated ticket intelligence.

RedhuS AI analyzes support tickets, recommends classifications and resolutions, retrieves relevant knowledge, and assists support teams in handling incidents more efficiently.

## Overview

Traditional IT service desks often require support agents to manually review, categorize, prioritize, and resolve incoming incidents. This can lead to repetitive work, slower response times, and inconsistent resolutions.

**RedhuS AI** addresses these challenges by integrating AI capabilities into the service desk workflow.

The application combines a Python FastAPI backend, a React frontend, MySQL for structured ticket storage, and ChromaDB for vector-based retrieval.

It is designed to act as an intelligent copilot for IT support operations rather than simply a ticket management system.

## Key Features

### AI-Powered Ticket Analysis
- Automatically analyzes incoming support tickets.
- Recommends ticket categories and priorities.
- Suggests appropriate assignment teams.
- Generates ticket summaries.
- Provides recommended resolutions and troubleshooting steps.

### Retrieval-Augmented Generation (RAG)
- Retrieves relevant information from the knowledge base.
- Uses semantic similarity to identify useful context.
- Provides contextual information to the LLM when generating recommendations.
- Uses ChromaDB for vector storage and retrieval.

### Intelligent Incident Detection
- Identifies potentially duplicate incidents.
- Finds similar historical tickets.
- Uses semantic similarity to improve incident analysis.

### Ticket Management
- Stores and manages support ticket information.
- Maintains ticket-related data in MySQL.
- Supports ticket analysis and operational workflows.

### Notifications
- Provides notifications for relevant ticket activities and updates.

## Architecture

RedhuS AI follows a frontend–backend architecture with an AI processing and retrieval layer.

```text
                  USER
                    |
                    v
          React + Vite Frontend
                    |
                    v
             FastAPI Backend
                    |
          +---------+---------+
          |         |         |
          v         v         v
      Ticket     AI Engine   Notification
      Services   / LLM       Services
          |         |
          |         +----------------+
          |                          |
          v                          v
       MySQL                   RAG Pipeline
    Ticket Storage                  |
                                    v
                                ChromaDB
                                    |
                                    v
                            Sentence Embeddings
                            all-MiniLM-L6-v2
```

### Architecture Components

| Component | Responsibility |
|---|---|
| React + Vite | User interface |
| Tailwind CSS | Frontend styling |
| FastAPI | Backend API and application logic |
| Python | AI processing and backend services |
| MySQL | Structured ticket storage |
| ChromaDB | Vector database for semantic retrieval |
| all-MiniLM-L6-v2 | Text embedding model |
| OpenRouter | LLM API integration |
| RAG | Context-aware information retrieval |

## Technology Stack

**Frontend**
- React
- Vite
- Tailwind CSS
- JavaScript

**Backend**
- Python 3.12
- FastAPI
- Pydantic

**AI / GenAI**
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Prompt Engineering
- Semantic Search
- Sentence Transformers
- all-MiniLM-L6-v2
- OpenRouter API

**Database and Storage**
- MySQL
- ChromaDB

**Development Tools**
- Git
- GitHub
- Visual Studio Code
- Uvicorn
- Jupyter Notebook

## Project Structure

```text
RedhuS-AI/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── constants.py
│   │
│   ├── models/
│   │   └── ticket_models.py
│   │
│   ├── repositories/
│   │   ├── ticket_repository.py
│   │   └── history_repository.py
│   │
│   ├── services/
│   │   ├── ticket_service.py
│   │   └── history_service.py
│   │
│   └── [additional backend modules]
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   └── [other frontend modules]
│   │
│   ├── public/
│   ├── package.json
│   └── package-lock.json
│
├── docs/
│   ├── knowledge-base guides
│   └── support documentation
│
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The tree highlights the main project areas and known modules. Additional files and folders may exist in the repository.*

## Getting Started

### Prerequisites

Install the following before running the application:

- Python 3.12 or later
- Node.js and npm
- MySQL Server
- Git

You will also need an API key for the configured LLM provider.

### 1. Clone the Repository

```bash
git clone https://github.com/Sampath5r/RedhuS-AI.git
cd RedhuS-AI
```

### 2. Backend Setup

Create and activate a Python virtual environment.

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables and database connection according to the backend configuration.

Make sure your MySQL server is running and the application's database and required tables are configured.

### 3. Start the Backend

```powershell
cd backend
uvicorn app:app --reload
```

The FastAPI application will be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 4. Frontend Setup

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

The Vite development server will display the local frontend URL in the terminal, typically:

```text
http://localhost:5173
```

### 5. Configure AI and Database Services

Before using the application, ensure that:

- MySQL connection settings are configured correctly.
- The required LLM API credentials are configured securely.
- ChromaDB and the embedding model can be initialized.
- The frontend is configured to communicate with the backend API.

**Important:** Never commit API keys, passwords, database credentials, or other secrets to GitHub. Keep them in local environment configuration files.

## Core Concepts

### Retrieval-Augmented Generation (RAG)

RAG improves the relevance of AI-generated responses by retrieving useful information before generating an answer.

The general workflow is:

1. Receive a support ticket.
2. Convert relevant text into embeddings.
3. Retrieve semantically similar knowledge-base information from ChromaDB.
4. Provide the retrieved context to the LLM.
5. Generate context-aware recommendations.

### Semantic Similarity

RedhuS AI uses vector embeddings to compare ticket descriptions and identify semantically related incidents, even when their wording differs.

### AI-Assisted Ticket Resolution

The AI engine analyzes ticket information and produces structured recommendations to assist support agents with incident handling.

## Project Goals

- Reduce repetitive manual ticket classification.
- Improve incident prioritization.
- Make relevant knowledge easier to retrieve.
- Identify duplicate and similar incidents.
- Assist support agents with contextual troubleshooting.
- Explore practical applications of LLMs and RAG in IT service management.

## Future Enhancements

Planned areas of development include:

- Enhanced ticket lifecycle and action intelligence.
- More comprehensive ticket history and audit tracking.
- Advanced operational analytics and dashboards.
- Improved AI response evaluation and reliability.
- Additional intelligent automation capabilities.

## Project Status

**Active Development**

RedhuS AI is an independently developed project focused on applying Generative AI, LLMs, and RAG to practical IT service desk workflows.

## Author

**Revuri Reddy Sampath**

- GitHub: https://github.com/Sampath5r
- Project Repository: https://github.com/Sampath5r/RedhuS-AI

---

*RedhuS AI – Making IT support more intelligent, contextual, and efficient.*
