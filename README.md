# 🤖 Agentic AI Gateway

A secure and extensible AI Gateway built using **LangGraph** and **Google Gemini** that provides guardrails,
intent classification, and intelligent routing for AI-powered applications.

--- 

## 📌 Overview

Agentic AI Gateway acts as a centralized entry point for AI applications by enforcing security 
guardrails, classifying user intent, and routing requests to the appropriate AI agent.

The system is designed with a scalable architecture that supports future integration of RAG systems,
SQL agents, research assistants, workflow automation agents, and multi-agent ecosystems.

--- 

## 🚀 Features

### 🔒 Security Guardrails

* Prompt Injection Detection
* Jailbreak Detection
* Harmful Request Detection
* System Prompt Leakage Protection

### 🧠 Intelligent Routing

* Intent Classification
* Agent Selection
* Confidence Scoring
* Out-of-Scope Detection

### ⚙️ Extensible Architecture

* LangGraph-based workflow
* Agent Registry pattern
* Plug-and-play agent integration
* Ready for future multi-agent systems

---

## 🏗️ System Architecture

```text
                    User
                      │
                      ▼

              Agentic AI Gateway

                      │

              Guardrail Node
                      │
                      ▼

                Router Node
                      │
                      ▼

               Agent Registry
                      │

        ┌─────────────┼─────────────┐
        │             │             │

        ▼             ▼             ▼

    RAG Agent    SQL Agent    Research Agent
     Future        Future         Future

                      │
                      ▼

                  Response
```

---

## 🔄 LangGraph Workflow

```text
START
  │
  ▼

Guardrail Node

  │
  ▼

Router Node

  │
  ▼

Agent Registry

  │
  ▼

Selected Agent

  │
  ▼

END
```

---

## 🛠️ Tech Stack

* Python
* LangGraph
* LangChain
* Google Gemini 2.5 Flash
* Streamlit
* Pydantic
* Docker

---

## 📂 Project Structure

```text
agentic-ai-gateway/

├── app.py
├── main.py
├── agents/
├── graph/
├── prompts/
├── models/
├── utils/
├── requirements.txt
└── Dockerfile
```

---



## ⚡ Getting Started

### 1️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

### 4️⃣ Run Application

```bash
streamlit run app.py
```

Application will start locally on:

```text
http://localhost:8501
```

---


## Example Response

```json
{
  "status": "APPROVED",
  "domain": "summarizer_agent",
  "intent": "summarization",
  "confidence": 0.95,
  "reason": "User requested summarization"
}
```

---

## 🔮 Future Enhancements

* RAG Agent Integration
* SQL Agent Integration
* Multi-Agent Workflows
* MCP Integration
* Human-in-the-Loop Validation
* FastAPI Deployment Layer
* Agent Observability

---

## 🎯 Learning Outcomes
What This Project Demonstrates

* Agentic AI Architecture
* LangGraph Workflow Design
* Security Guardrails
* Intent Routing
* Agent Registry Pattern
* Production-Oriented AI System Design

---

## 👨‍💻 Author

**Pallavi Sinha**

IIT Madras – Data Science

Machine Learning | MLOps | RAG | Agentic AI

