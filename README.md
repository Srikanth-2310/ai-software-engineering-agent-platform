# 🤖 AI Software Engineering Agent Platform

An intelligent multi-agent software engineering workspace that transforms a raw product idea into a structured engineering blueprint.

The platform uses specialized AI agents to analyze software requirements, recommend a technology stack, and generate a high-level software architecture through a modern full-stack interface.

---

## 📌 Project Overview

Software project planning usually requires multiple engineering decisions:

- Understanding the product idea
- Identifying system actors
- Defining core modules
- Writing functional requirements
- Writing non-functional requirements
- Selecting frontend technologies
- Selecting backend technologies
- Choosing databases and engineering tools
- Designing software architecture
- Planning deployment infrastructure

This platform automates the initial engineering analysis using multiple specialized AI agents.

A user enters a software project idea, and the platform generates a structured engineering blueprint.

---

## ✨ Current Features

- Multi-agent AI analysis
- Requirements intelligence
- Technology stack recommendation
- Software architecture generation
- Concurrent agent execution
- Multi-LLM provider architecture
- Gemini integration
- Groq integration
- Provider abstraction
- Structured JSON parsing
- Pydantic response validation
- Persistent analysis history
- Recent project history
- Open previous analyses
- Reuse existing result cards
- Modern engineering workspace UI
- Fixed blueprint navigation
- Scrollable project history
- Responsive frontend layout
- FastAPI REST API
- React frontend
- SQLAlchemy database integration

---

## 🧠 Multi-Agent Workflow

The current platform contains three specialized engineering agents.

### 01 — Requirements Intelligence Agent

Analyzes the user's product idea and generates structured software requirements.

Current output includes:

- Project name
- System actors
- Core modules
- Functional requirements
- Non-functional requirements

```text
Product Idea
    ↓
Requirements Agent
    ↓
System Actors
Core Modules
Functional Requirements
Non-Functional Requirements
```

---

### 02 — Technology Intelligence Agent

Analyzes the software idea and recommends an appropriate technology stack.

Current output categories include:

- Frontend
- Backend
- Database
- Engineering tools
- Deployment technologies

```text
Project Requirements
       ↓
Technology Agent
       ↓
Frontend Stack
Backend Stack
Database Stack
Engineering Tools
Deployment Stack
```

---

### 03 — Architecture Intelligence Agent

Generates a structured high-level software architecture.

Current output can include:

- Architecture style
- Frontend layer
- Backend layer
- Database layer
- AI layer
- Deployment layer

```text
Project Idea
    ↓
Architecture Agent
    ↓
Architecture Style
Frontend Layer
Backend Layer
Database Layer
AI Layer
Deployment Layer
```

---

## ⚡ Concurrent Agent Execution

The backend executes the three AI agents concurrently using Python's `ThreadPoolExecutor`.

Instead of purely sequential execution:

```text
Requirement Agent
       ↓
Technology Agent
       ↓
Architecture Agent
```

The platform runs the agents approximately like this:

```text
                 ┌─────────────────────┐
                 │    Project Idea     │
                 └──────────┬──────────┘
                            │
          ┌─────────────────┼─────────────────┐
          │                 │                 │
          ▼                 ▼                 ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│ Requirement     │ │ Technology      │ │ Architecture    │
│ Agent           │ │ Agent           │ │ Agent           │
└────────┬────────┘ └────────┬────────┘ └────────┬────────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             ▼
                  ┌─────────────────────┐
                  │ Engineering        │
                  │ Blueprint          │
                  └─────────────────────┘
```

This reduces total waiting time compared with purely sequential execution.

---

## 🔄 Platform Processing Flow

```text
User Enters Project Idea
          ↓
React Frontend
          ↓
POST /analyze
          ↓
FastAPI Backend
          ↓
Concurrent Agent Execution
          ↓
┌──────────────────────────┐
│ Requirements Agent       │
│ Technology Agent         │
│ Architecture Agent       │
└──────────────────────────┘
          ↓
LLM Manager
          ↓
Provider Factory
          ↓
Gemini / Groq
          ↓
Structured AI Response
          ↓
JSON Parser
          ↓
Pydantic Validation
          ↓
Save Successful Analysis
          ↓
SQLAlchemy Database
          ↓
Return Engineering Blueprint
          ↓
React UI Visualization
```

---

## 🔌 Multi-LLM Architecture

The project contains a provider-based LLM architecture.

```text
LLMManager
    ↓
ProviderFactory
    ↓
┌──────────────────┐
│ Gemini Provider  │
├──────────────────┤
│ Groq Provider    │
└──────────────────┘
```

This architecture separates AI provider logic from agent logic.

### Current LLM Components

```text
backend/llm/
│
├── __init__.py
├── base_provider.py
├── exceptions.py
├── gemini_provider.py
├── groq_provider.py
├── llm_manager.py
└── provider_factory.py
```

### Benefits

- Provider abstraction
- Easier provider switching
- Cleaner architecture
- Reduced agent-provider coupling
- Better maintainability
- Future provider extensibility

---

## 🏗️ System Architecture

```text
┌───────────────────────────────────────────────┐
│                React Frontend                 │
│                                               │
│  Project Input                                │
│  Agent Progress                               │
│  Blueprint Navigation                         │
│  Recent Projects                              │
│  Requirements UI                              │
│  Technology UI                                │
│  Architecture UI                              │
└───────────────────────┬───────────────────────┘
                        │
                        │ HTTP / JSON
                        ▼
┌───────────────────────────────────────────────┐
│                FastAPI Backend                │
│                                               │
│  POST /analyze                                │
│  GET  /analyses                               │
│  GET  /analyses/{analysis_id}                 │
└───────────────────────┬───────────────────────┘
                        │
                        ▼
┌───────────────────────────────────────────────┐
│              Concurrent Execution             │
│                                               │
│  Requirement Agent                            │
│  Technology Agent                             │
│  Architecture Agent                           │
└───────────────────────┬───────────────────────┘
                        │
                        ▼
┌───────────────────────────────────────────────┐
│                  LLM Layer                    │
│                                               │
│  LLM Manager                                  │
│  Provider Factory                             │
│  Gemini Provider                              │
│  Groq Provider                                │
└───────────────────────┬───────────────────────┘
                        │
                        ▼
┌───────────────────────────────────────────────┐
│              Parsing & Validation             │
│                                               │
│  JSON Parser                                  │
│  Pydantic Models                              │
└───────────────────────┬───────────────────────┘
                        │
                        ▼
┌───────────────────────────────────────────────┐
│                Persistence Layer              │
│                                               │
│  SQLAlchemy                                   │
│  Analysis History                             │
└───────────────────────────────────────────────┘
```

---

## 🛠️ Technology Stack

### Frontend

- React
- Vite
- JavaScript
- CSS
- Axios

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic

### AI Layer

- Gemini
- Groq
- Multi-provider LLM architecture

### Database Layer

- SQLAlchemy
- Local relational database configuration

### Development Tools

- Git
- GitHub
- npm
- Python virtual environments
- VS Code

---

## 📂 Project Structure

```text
Ai-software-Engineering-Agent-Platform/
│
├── README.md
├── .gitignore
│
├── backend/
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base_agent.py
│   │   ├── requirement_agent.py
│   │   ├── technology_agent.py
│   │   └── architecture_agent.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   └── tables.py
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── base_provider.py
│   │   ├── exceptions.py
│   │   ├── gemini_provider.py
│   │   ├── groq_provider.py
│   │   ├── llm_manager.py
│   │   └── provider_factory.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── request_models.py
│   │   └── response_models.py
│   │
│   ├── parsers/
│   │   ├── __init__.py
│   │   └── json_parser.py
│   │
│   ├── prompts/
│   │   ├── __init__.py
│   │   ├── requirement_prompt.py
│   │   ├── technology_prompt.py
│   │   └── architecture_prompt.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── gemini_service.py
│   │   ├── groq_service.py
│   │   └── history_service.py
│   │
│   ├── main.py
│   ├── requirements.txt
│   ├── test_gemini.py
│   └── test_groq.py
│
└── frontend/
    │
    ├── public/
    │
    ├── src/
    │   │
    │   ├── assets/
    │   │
    │   ├── components/
    │   │   ├── AgentProgress.jsx
    │   │   ├── ArchitectureCard.jsx
    │   │   ├── ProjectIdeaForm.jsx
    │   │   ├── RecentProjects.jsx
    │   │   ├── RequirementsCard.jsx
    │   │   └── TechnologyCard.jsx
    │   │
    │   ├── services/
    │   │   └── api.js
    │   │
    │   ├── App.css
    │   ├── App.jsx
    │   ├── index.css
    │   └── main.jsx
    │
    ├── index.html
    ├── package.json
    ├── package-lock.json
    └── vite.config.js
```

---

## 🚀 Getting Started

### Prerequisites

Install the following:

- Python 3.11+
- Node.js
- npm
- Git

---

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/Srikanth-2310/ai-software-engineering-agent-platform.git
```

Move into the project:

```bash
cd ai-software-engineering-agent-platform
```

---

## 2️⃣ Backend Setup

Move into the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

### Windows PowerShell

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Environment Variables

Create a `.env` file inside the `backend` directory:

```text
backend/.env
```

Example:

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

> Never commit `.env` files or real API keys to GitHub.

---

## 4️⃣ Start the Backend

From the `backend` directory:

```bash
uvicorn main:app --reload
```

Backend server:

```text
http://127.0.0.1:8000
```

FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 5️⃣ Frontend Setup

Open another terminal.

Move into the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The terminal will display the local frontend address, typically:

```text
http://localhost:5173
```

---

## 🔗 Current API Endpoints

### Health / Home

```http
GET /
```

Example response:

```json
{
  "project": "AI Software Engineering Agent Platform",
  "status": "Running"
}
```

---

### Analyze Project

```http
POST /analyze
```

Example request:

```json
{
  "idea": "Build a smart campus placement management platform"
}
```

The response contains:

```text
requirements
technology_stack
architecture
```

---

### Get Analysis History

```http
GET /analyses
```

Returns saved project analysis summaries.

---

### Get Analysis by ID

```http
GET /analyses/{analysis_id}
```

Returns the complete stored blueprint for a selected previous analysis.

---

## 💾 Analysis History

Successful analyses are persisted through the backend database layer.

```text
User Analyzes Project
        ↓
Three AI Agents Execute
        ↓
Structured Results Generated
        ↓
Successful Analysis Saved
        ↓
GET /analyses
        ↓
Recent Projects UI
        ↓
User Selects Previous Project
        ↓
GET /analyses/{id}
        ↓
Existing Blueprint Cards Reused
```

This allows users to reopen previous engineering blueprints without generating duplicate UI components.

---

## 🎨 EngineerOS Interface

The frontend is designed as a modern AI engineering workspace.

Current UI features include:

- Dark engineering workspace
- Gradient visual effects
- Project idea input panel
- Agent progress indicators
- Engineering Blueprint view
- Two-column result workspace
- Sticky blueprint navigation
- Requirements navigation
- Technology navigation
- Architecture navigation
- Blueprint status indicator
- Recent project history
- Independently scrollable history list
- Reusable AI output cards
- Responsive layout

---

## 🔐 Security Practices

The repository uses `.gitignore` rules to avoid committing sensitive or generated files.

Examples:

```text
.env
.env.*
node_modules/
__pycache__/
*.db
*.sqlite
*.sqlite3
venv/
.venv/
```

Important security rules:

- Never hardcode API keys
- Never commit `.env`
- Never expose provider credentials
- Rotate any accidentally exposed API key immediately
- Keep local databases private when they contain user data

---

## 🗺️ Roadmap

### ✅ Completed

- [x] FastAPI backend
- [x] React frontend
- [x] Requirements Agent
- [x] Technology Agent
- [x] Architecture Agent
- [x] Base Agent architecture
- [x] Structured prompts
- [x] JSON parser
- [x] Pydantic validation
- [x] LLM Manager
- [x] Provider Factory
- [x] Gemini provider
- [x] Groq provider
- [x] Concurrent agent execution
- [x] Analysis persistence
- [x] Analysis history API
- [x] Analysis detail API
- [x] Recent Projects UI
- [x] Reuse existing blueprint cards
- [x] Sticky agent navigation
- [x] Scrollable history workspace
- [x] Git version control
- [x] GitHub repository

### 🔜 Planned

- [ ] Session Management
- [ ] Explicit session close workflow
- [ ] Session-based project isolation
- [ ] Dynamic Agent Map
- [ ] Agent Registry
- [ ] Scalable agent discovery
- [ ] Additional engineering agents
- [ ] Testing Agent
- [ ] Security Agent
- [ ] DevOps Agent
- [ ] Database Design Agent
- [ ] API Design Agent
- [ ] Code Generation Agent
- [ ] Project export
- [ ] Authentication and user workspaces
- [ ] Deployment pipeline
- [ ] Production database configuration

---

## 🔮 Future Vision

The long-term goal is to evolve the platform from a three-agent engineering analyzer into a scalable AI software engineering workspace.

```text
User Product Idea
        ↓
Session Workspace
        ↓
Dynamic Agent Map
        ↓
Agent Registry
        ↓
Relevant Agents Selected
        ↓
Parallel / Dependency-Aware Execution
        ↓
Requirements Engineering
        ↓
Technology Selection
        ↓
Architecture Design
        ↓
Database Design
        ↓
API Design
        ↓
Security Review
        ↓
Testing Strategy
        ↓
DevOps Planning
        ↓
Code Generation
        ↓
Complete Engineering Workspace
```

---

## 👨‍💻 Author

**Kommu Srikanth**

GitHub: `Srikanth-2310`

Project:

**AI Software Engineering Agent Platform**

---

## ⭐ Support

If you find this project useful, consider starring the repository.

Contributions, suggestions, and engineering feedback are welcome.