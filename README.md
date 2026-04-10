# 🦜🔗 LangChain Learning Journey

A hands-on exploration of LangChain — from building a simple chatbot to a full end-to-end RAG application using local LLMs with Ollama.

---

## 📚 Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Step 1 — Simple Chatbot](#step-1--simple-chatbot)
- [Step 2 — RAG Application](#step-2--rag-application)
- [Step 3 — API Server with FastAPI + LangServe](#step-3--api-server-with-fastapi--langserve)
- [Step 4 — Agents with Custom Tools](#step-4--agents-with-custom-tools)
- [Step 5 — End-to-End RAG Project](#step-5--end-to-end-rag-project)
- [Setup & Installation](#setup--installation)
- [Key Learnings](#key-learnings)

---

## Overview

This repository documents my step-by-step learning journey through LangChain. Each step builds on the previous one, covering core concepts like chains, prompt templates, RAG pipelines, API deployment with LangServe, and autonomous agents with custom tools.

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| [LangChain](https://www.langchain.com/) | LLM application framework |
| [Ollama](https://ollama.com/) | Run LLMs locally (LLaMA 2, LLaMA 3) |
| [OpenAI API](https://platform.openai.com/) | GPT-3.5-turbo for cloud-based tasks |
| [Streamlit](https://streamlit.io/) | Interactive frontend UI |
| [FastAPI](https://fastapi.tiangolo.com/) | REST API server |
| [LangServe](https://python.langchain.com/docs/langserve) | Serve LangChain chains as APIs |
| [FAISS](https://faiss.ai/) | Vector store for similarity search |
| [LangSmith](https://smith.langchain.com/) | Tracing & debugging chains |

---

## Project Structure

```
langchain-learning/
│
├── 01_chatbot/
│   └── app.py                  # Simple chatbot with Streamlit + Ollama
│
├── 02_rag_app/
│   └── app.py                  # Basic RAG application
│
├── 03_api_server/
│   ├── app.py                  # FastAPI + LangServe server
│   └── client.py               # Streamlit client consuming the API
│
├── 04_agents/
│   └── agents.ipynb            # LangChain agents with Wikipedia, Arxiv & retriever tools
│
├── 05_end_to_end_rag/
│   └── app.py                  # Full RAG app with FAISS + Ollama + Streamlit
│
├── .env                        # API keys (not committed)
├── requirements.txt
└── README.md
```

---

## Step 1 — Simple Chatbot

A minimal chatbot built with LangChain's LCEL (LangChain Expression Language), Ollama (LLaMA 3), and Streamlit.

**Concepts covered:**
- `ChatPromptTemplate` for structuring system + user messages
- `StrOutputParser` for clean text output
- LCEL pipe syntax: `prompt | llm | output_parser`
- LangSmith tracing for chain observability

```bash
cd 01_chatbot
streamlit run app.py
```

---

## Step 2 — RAG Application

A Retrieval-Augmented Generation (RAG) app that grounds the LLM's answers in real documents.

**Concepts covered:**
- Document loading and chunking with `RecursiveCharacterTextSplitter`
- Vector embeddings and similarity search with FAISS
- `create_retrieval_chain` and `create_stuff_documents_chain`

---

## Step 3 — API Server with FastAPI + LangServe

Exposed LangChain chains as REST API endpoints using FastAPI and LangServe, then consumed them from a Streamlit frontend.

**Endpoints:**
| Route | Model | Task |
|-------|-------|------|
| `/essay/invoke` | GPT-3.5-turbo | Generate a 100-word essay |
| `/poem/invoke` | LLaMA 3 (local) | Generate a 100-word poem |
| `/openai` | GPT-3.5-turbo | Raw OpenAI access |

**Run the server:**
```bash
cd 03_api_server
python app.py
```

**Run the client:**
```bash
streamlit run client.py
```

---

## Step 4 — Agents with Custom Tools

Built a LangChain agent powered by 3 custom tools, demonstrating how agents dynamically choose the right tool based on a user's query.

**Tools built:**
- 🌐 **Wikipedia** — fetches summaries for general knowledge questions
- 📄 **Arxiv** — retrieves research paper abstracts
- 🔍 **Custom Retriever** — searches a local document vector store

```bash
cd 04_agents
jupyter notebook agents.ipynb
```

---

## Step 5 — End-to-End RAG Project

A fully local RAG chatbot that loads live web content, embeds it, and answers questions — all running on your machine with no API costs.

**Pipeline:**
```
Web Page → Document Loader → Text Splitter → FAISS Vector Store
                                                      ↓
User Question → Retriever → Context + Question → LLaMA 2 → Answer
```

**Features:**
- Loads live content from the web (`WebBaseLoader`)
- Embeds documents using Ollama Embeddings + FAISS
- Answers questions using LLaMA 2 locally
- Displays retrieved source documents with similarity search
- Shows response time for each query

```bash
cd 05_end_to_end_rag
streamlit run app.py
```

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/langchain-learning.git
cd langchain-learning
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables
Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key   # optional, for tracing
```

### 4. Install and run Ollama
Download Ollama from [ollama.com](https://ollama.com) and pull the required models:
```bash
ollama pull llama3
ollama pull llama2
```

---

## Key Learnings

- **LCEL (LangChain Expression Language)** — the `|` pipe syntax makes chains clean, readable, and composable
- **Modularity** — swapping a local LLaMA model for GPT-4 is a single line change
- **LangServe** — deploying chains as production-ready REST APIs is effortless
- **RAG pattern** — grounding LLMs in real documents dramatically improves accuracy
- **Agents** — dynamically routing to the right tool based on user intent unlocks powerful workflows
- **Local LLMs with Ollama** — zero cost, full privacy, surprisingly capable

---

## 📌 What's Next

- [ ] Conversational memory with `ConversationBufferMemory`
- [ ] Multi-agent systems
- [ ] Production-grade RAG with metadata filtering
- [ ] LangGraph for stateful agent workflows

---

> Built while learning LangChain 🚀 — feedback and contributions welcome!
