# 🤖 Q&A Chatbots — LangChain AI Projects Collection

A collection of **AI-powered chatbot and NLP applications** built with [LangChain](https://www.langchain.com/), [Streamlit](https://streamlit.io/), and [Gradio](https://www.gradio.app/). Each sub-project demonstrates a different LLM use-case — from simple Q&A to RAG pipelines, SQL agents, tool-augmented search, code generation, math solving, and content summarization.

---

## 📑 Table of Contents

- [Overview](#overview)
- [Projects](#projects)
  - [1. OpenAI Chatbot](#1-openai-chatbot)
  - [2. Ollama Chatbot](#2-ollama-chatbot)
  - [3. Chat with SQL Database](#3-chat-with-sql-database)
  - [4. RAG Document Q&A](#4-rag-document-qa)
  - [5. Conversational RAG with Chat History](#5-conversational-rag-with-chat-history)
  - [6. Tools & Agents](#6-tools--agents)
  - [7. CodeLlama Code Generator](#7-codellama-code-generator)
  - [8. MathGPT — Math Problem Solver](#8-mathgpt--math-problem-solver)
  - [9. URL / YouTube Summarizer](#9-url--youtube-summarizer)
  - [10. PDF Query with LangChain (Notebook)](#10-pdf-query-with-langchain-notebook)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Environment Variables](#environment-variables)
- [Running the Apps](#running-the-apps)
- [Project Structure](#project-structure)
- [API Keys & Services](#api-keys--services)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

This repository is a hands-on collection of AI chatbot projects that explore different patterns and capabilities of Large Language Models (LLMs). Each project is self-contained in its own directory and can be run independently. The projects progress from simple chatbots to more advanced architectures like Retrieval-Augmented Generation (RAG), AI agents with tool use, and specialized assistants.

---

## Projects

### 1. OpenAI Chatbot
**Directory:** `Openai_chatbot/`

A straightforward Q&A chatbot powered by **OpenAI's GPT models** (GPT-4o, GPT-4o-mini, GPT-4).

- **UI:** Streamlit
- **Features:**
  - Model selection via dropdown (GPT-4o, GPT-4o-mini, GPT-4)
  - Adjustable temperature and max token sliders
  - Real-time response generation
- **How to run:**
  ```bash
  streamlit run Openai_chatbot/app.py
  ```
- **Requires:** OpenAI API key (entered in sidebar)

---

### 2. Ollama Chatbot
**Directory:** `Ollama_chatbot/`

A Q&A chatbot that runs **locally** using [Ollama](https://ollama.com/) models (DeepSeek-R1, Gemma2) — no cloud API needed.

- **UI:** Streamlit
- **Features:**
  - Select between local models (DeepSeek-R1, Gemma2)
  - Adjustable temperature and max token sliders
  - Fully offline operation (models run locally via Ollama)
- **How to run:**
  ```bash
  # First, ensure Ollama is installed and models are pulled:
  ollama pull deepseek-r1
  ollama pull gemma2

  # Then run the app:
  streamlit run Ollama_chatbot/app.py
  ```
- **Requires:** [Ollama](https://ollama.com/) installed locally

---

### 3. Chat with SQL Database
**Directory:** `Chat_Sql/`

Chat in **natural language** with a SQL database. Ask questions like *"How many students scored above 90?"* and the AI translates your question into SQL, executes it, and returns human-readable answers.

- **UI:** Streamlit
- **Features:**
  - Supports **SQLite** (bundled student database) and **MySQL** (BYO connection)
  - Uses a LangChain SQL Agent with zero-shot reasoning
  - Displays the agent's thought process and SQL queries in real-time
  - Session-based chat history with a clear button
- **How to run:**
  ```bash
  # (Optional) Regenerate the sample SQLite database:
  python Chat_Sql/sqlite.py

  # Run the app:
  streamlit run Chat_Sql/app.py
  ```
- **Requires:** Groq API key (entered in sidebar). For MySQL, provide host, user, password, and database name.

---

### 4. RAG Document Q&A
**Directory:** `RAG_Document_QA/`

Ask questions about **research papers** (PDFs). Uses Retrieval-Augmented Generation with FAISS vector search and OpenAI embeddings to find relevant passages, then generates answers with Groq's Llama 3.1.

- **UI:** Streamlit
- **Features:**
  - Loads PDFs from a `research_papers/` directory
  - Creates FAISS vector embeddings with OpenAI embeddings
  - Retrieval chain for accurate, document-grounded answers
  - "Document Similarity Search" expander showing retrieved chunks
  - Response time tracking
- **How to run:**
  ```bash
  # Place your PDF files in:
  # RAG_Document_QA/research_papers/

  streamlit run RAG_Document_QA/app.py
  ```
- **Requires:** Groq API key and OpenAI API key (set in `.env`)

---

### 5. Conversational RAG with Chat History
**Directory:** `RAG_QA_Conversation_with_history/`

An advanced RAG chatbot that lets you **upload PDFs** and have a multi-turn conversation about their content. The bot remembers previous questions and uses chat history for context-aware follow-up answers.

- **UI:** Streamlit
- **Features:**
  - Upload one or more PDF files directly through the UI
  - HuggingFace embeddings (`all-MiniLM-L6-v2`) for semantic search
  - FAISS vector store for fast retrieval
  - **History-aware retriever** — reformulates follow-up questions using conversation context
  - Session ID support for separate chat histories
- **How to run:**
  ```bash
  streamlit run RAG_QA_Conversation_with_history/app.py
  ```
- **Requires:** Groq API key (entered in UI), HuggingFace token (set in `.env`)

---

### 6. Tools & Agents
**Directory:** `Tools_and_Agents/`

An AI agent that can **search the internet** to answer your questions. It intelligently decides whether to search Wikipedia, ArXiv academic papers, or the web via DuckDuckGo.

- **UI:** Streamlit
- **Features:**
  - **3 integrated tools:** DuckDuckGo web search, Wikipedia, ArXiv
  - Zero-shot agent with real-time thought/action display
  - Shows the agent's reasoning process as it searches for answers
  - Chat history with clear button
  - Example questions in sidebar
- **How to run:**
  ```bash
  streamlit run Tools_and_Agents/app.py
  ```
- **Requires:** Groq API key (entered in sidebar)

---

### 7. CodeLlama Code Generator
**Directory:** `codelama/`

A **code generation assistant** powered by [CodeLlama](https://ollama.com/library/codellama) running locally via Ollama. Describe what you need, and it generates clean, efficient code.

- **UI:** Gradio
- **Features:**
  - Custom Ollama model (`codeagent`) built on CodeLlama
  - Conversation history for multi-turn code discussions
  - Runs entirely locally — no cloud APIs needed
- **How to run:**
  ```bash
  # First, create the custom model from the Modelfile:
  ollama create codeagent -f codelama/modelfile

  # Then run the app:
  python codelama/app.py
  ```
- **Requires:** [Ollama](https://ollama.com/) installed with CodeLlama model pulled (`ollama pull codellama`)

---

### 8. MathGPT — Math Problem Solver
**Directory:** `matgpt/`

A smart assistant that **solves math problems**, answers word problems step-by-step, and can also search Wikipedia for factual information.

- **UI:** Streamlit
- **Features:**
  - Automatic question classification (Math / Wikipedia / Reasoning)
  - LLMMathChain for precise calculations
  - Step-by-step word problem solving
  - Wikipedia integration for factual queries
  - Example questions with one-click try buttons
- **How to run:**
  ```bash
  streamlit run matgpt/app.py
  ```
- **Requires:** Groq API key (entered in sidebar)

---

### 9. URL / YouTube Summarizer
**Directory:** `summarization/`

Paste a **YouTube video URL or any website URL** and get an AI-generated summary of the content in ~300 words.

- **UI:** Streamlit
- **Features:**
  - Supports both YouTube videos (via transcript extraction) and general web pages
  - URL validation
  - Content length and model info displayed
  - One-click summarization
- **How to run:**
  ```bash
  streamlit run summarization/app.py
  ```
- **Requires:** Groq API key (entered in sidebar)

---

### 10. PDF Query with LangChain (Notebook)
**File:** `PDFQuery_LangChain.ipynb`

A **Jupyter Notebook** demonstrating how to query PDF documents using LangChain. Great for learning and experimentation.

- **How to run:**
  ```bash
  jupyter notebook PDFQuery_LangChain.ipynb
  ```

---

## Tech Stack

| Technology | Purpose |
|---|---|
| **LangChain** | LLM orchestration, chains, agents, RAG pipelines |
| **Streamlit** | Web UI for most applications |
| **Gradio** | Web UI for the CodeLlama app |
| **Groq** | Cloud LLM inference (Gemma2, Llama 3.1) |
| **OpenAI** | GPT models and text embeddings |
| **Ollama** | Local LLM inference (DeepSeek, Gemma2, CodeLlama) |
| **FAISS** | Vector similarity search |
| **HuggingFace** | Embeddings (`all-MiniLM-L6-v2`) |
| **ChromaDB** | Vector database (used in some projects) |
| **Pinecone** | Cloud vector database |
| **SQLAlchemy** | SQL database connectivity |
| **PyPDF** | PDF document loading and parsing |
| **DuckDuckGo** | Web search tool for agents |
| **ArXiv / Wikipedia** | Academic and encyclopedic search tools |

---

## Getting Started

### Prerequisites

- **Python 3.11** (see `runtime.txt`)
- **pip** (Python package manager)
- **Ollama** (only for local model projects — Ollama_chatbot, codelama)
- API keys for cloud services (see [API Keys & Services](#api-keys--services))

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/Q-A_Chatbots.git
   cd Q-A_Chatbots
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   # or
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Environment Variables

Create a `.env` file in the project root with the following keys (add only the ones you need):

```env
# LangChain / LangSmith (optional, for tracing)
LANGCHAIN_API_KEY=your_langchain_api_key
LANGCHAIN_PROJECT=Q&A Chatbot

# Groq (required for most projects)
GROQ_API_KEY=your_groq_api_key

# OpenAI (required for OpenAI chatbot and RAG Document Q&A)
OPENAI_API_KEY=your_openai_api_key

# HuggingFace (required for conversational RAG)
HF_TOKEN=your_huggingface_token

# Pinecone (optional, for vector DB features)
PINECONE_API_KEY=your_pinecone_api_key
```

> ⚠️ **Important:** Never commit your `.env` file to version control. It is already included in `.gitignore`.

---

## Running the Apps

Each project is a standalone app. Navigate to the root directory and run:

```bash
# Streamlit apps (most projects)
streamlit run <project_folder>/app.py

# Gradio app (CodeLlama)
python codelama/app.py

# Jupyter Notebook
jupyter notebook PDFQuery_LangChain.ipynb
```

**Quick reference:**

| Project | Command |
|---|---|
| OpenAI Chatbot | `streamlit run Openai_chatbot/app.py` |
| Ollama Chatbot | `streamlit run Ollama_chatbot/app.py` |
| Chat with SQL | `streamlit run Chat_Sql/app.py` |
| RAG Document Q&A | `streamlit run RAG_Document_QA/app.py` |
| Conversational RAG | `streamlit run RAG_QA_Conversation_with_history/app.py` |
| Tools & Agents | `streamlit run Tools_and_Agents/app.py` |
| CodeLlama | `python codelama/app.py` |
| MathGPT | `streamlit run matgpt/app.py` |
| Summarizer | `streamlit run summarization/app.py` |

---

## Project Structure

```
Q&A_Chatbots/
├── Openai_chatbot/          # OpenAI GPT-powered chatbot
│   └── app.py
├── Ollama_chatbot/          # Local LLM chatbot (Ollama)
│   └── app.py
├── Chat_Sql/                # Natural language to SQL agent
│   ├── app.py
│   ├── sqlite.py            # Script to generate sample DB
│   └── student_database.db  # Sample SQLite database
├── RAG_Document_QA/         # RAG-based document Q&A
│   ├── app.py
│   └── research_papers/     # Place PDF files here
├── RAG_QA_Conversation_with_history/  # Conversational RAG with memory
│   └── app.py
├── Tools_and_Agents/        # AI agent with web search tools
│   ├── app.py
│   └── tools_and_agents.ipynb
├── codelama/                # Code generation with CodeLlama
│   ├── app.py
│   └── modelfile            # Ollama model configuration
├── matgpt/                  # Math problem solver
│   └── app.py
├── summarization/           # URL & YouTube summarizer
│   └── app.py
├── PDFQuery_LangChain.ipynb # PDF query notebook
├── requirements.txt         # Python dependencies
├── runtime.txt              # Python version specification
├── .env                     # Environment variables (not committed)
├── .gitignore
└── README.md
```

---

## API Keys & Services

| Service | Where to Get | Used By |
|---|---|---|
| **Groq** | [console.groq.com](https://console.groq.com/) | Chat_Sql, RAG_Document_QA, RAG_QA_Conversation, Tools_and_Agents, matgpt, summarization |
| **OpenAI** | [platform.openai.com](https://platform.openai.com/) | Openai_chatbot, RAG_Document_QA |
| **HuggingFace** | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) | RAG_QA_Conversation_with_history |
| **Pinecone** | [app.pinecone.io](https://app.pinecone.io/) | Optional vector DB features |
| **LangChain** | [smith.langchain.com](https://smith.langchain.com/) | Optional LangSmith tracing |
| **Ollama** | [ollama.com](https://ollama.com/) | Ollama_chatbot, codelama (local, no API key needed) |

---

## Contributing

Contributions are welcome! If you'd like to add a new chatbot project or improve an existing one:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-chatbot`)
3. Commit your changes (`git commit -m 'Add new chatbot project'`)
4. Push to the branch (`git push origin feature/new-chatbot`)
5. Open a Pull Request

---

## License

This project is open source and available for educational and personal use.

---

<p align="center">
  Built with ❤️ using LangChain, Streamlit, and open-source AI models
</p>