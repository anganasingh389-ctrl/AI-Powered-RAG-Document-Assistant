# 🤖 AI-Powered RAG Document Assistant

> **Upload your documents. Ask questions. Get intelligent, context-aware answers.**

An AI-powered **Retrieval-Augmented Generation (RAG) Document Assistant** that allows users to upload PDF or TXT documents and interact with their content using natural-language questions.

The system extracts document text, divides it into meaningful chunks, converts those chunks into semantic embeddings using **Sentence Transformers**, stores them in **FAISS** for efficient similarity search, and uses **Llama 3.1 through Ollama** to generate answers based on the retrieved document context.

---

## ✨ Features

* 📄 **PDF & TXT Document Support**
* 📤 **Easy Document Upload**
* 📝 **Automatic Text Extraction**
* ✂️ **Intelligent Text Chunking**
* 🧠 **Semantic Embeddings**
* 🔎 **FAISS Similarity Search**
* 🤖 **Llama 3.1 AI Generation**
* 🦙 **Local AI with Ollama**
* 💬 **Natural-Language Question Answering**
* 🎯 **Context-Based Responses**
* 🛡️ **Reduced Hallucination Through RAG**
* 🌐 **Simple Web-Based Interface**
* ⚡ **FastAPI Backend**

---

## 🧠 What is RAG?

**Retrieval-Augmented Generation (RAG)** combines document retrieval with a Large Language Model.

Instead of asking the AI to answer a question only from its general knowledge, this project first searches the uploaded document for relevant information and then provides that information to the LLM as context.

### Traditional LLM

```text
User Question
      ↓
    LLM
      ↓
   Answer
```

### This Project

```text
                 ┌─────────────────┐
                 │   PDF / TXT     │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │ Text Extraction │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │    Chunking     │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │    Embeddings   │
                 │SentenceTransform│
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │      FAISS      │
                 │  Vector Search  │
                 └────────┬────────┘
                          ↑
                    User Question
                          ↓
                 ┌─────────────────┐
                 │ Similarity Search│
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │ Relevant Context│
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │   Llama 3.1     │
                 │    Ollama       │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │     Answer      │
                 └─────────────────┘
```

---

## 🚀 How It Works

The application follows a complete RAG pipeline:

### 1️⃣ Document Upload

The user uploads a supported:

* PDF document
* TXT document

### 2️⃣ Text Extraction

The application extracts readable text from the uploaded document.

For PDF files, **PyPDF** is used for text extraction.

### 3️⃣ Text Chunking

Large documents are divided into smaller chunks so that relevant sections can be efficiently retrieved.

```text
Large Document
      ↓
 ┌──────────┐
 │ Chunk 1  │
 ├──────────┤
 │ Chunk 2  │
 ├──────────┤
 │ Chunk 3  │
 ├──────────┤
 │   ...    │
 └──────────┘
```

### 4️⃣ Embedding Generation

Each text chunk is converted into a numerical vector using **Sentence Transformers**.

These embeddings capture the semantic meaning of the text.

### 5️⃣ Vector Storage

The embeddings are stored in **FAISS**, enabling fast similarity-based retrieval.

### 6️⃣ Question Processing

When the user asks a question, the question is also converted into an embedding.

### 7️⃣ Similarity Search

FAISS compares the question embedding with document embeddings and retrieves the most relevant chunks.

### 8️⃣ Context Construction

The retrieved chunks are combined into context for the language model.

### 9️⃣ AI Answer Generation

The context and user's question are sent to **Llama 3.1 through Ollama**.

The model generates an answer grounded in the retrieved document content.

---

## 🛠️ Technology Stack

| Technology               | Purpose                   |
| ------------------------ | ------------------------- |
| 🐍 Python                | Core programming language |
| ⚡ FastAPI                | Backend REST API          |
| 📄 PyPDF                 | PDF text extraction       |
| 🧠 Sentence Transformers | Text embeddings           |
| 🔎 FAISS                 | Vector similarity search  |
| 🦙 Ollama                | Local LLM runtime         |
| 🤖 Llama 3.1             | Answer generation         |
| 🌐 HTML                  | Frontend structure        |
| 🎨 CSS                   | Frontend styling          |
| ⚙️ JavaScript            | Frontend interaction      |

---

## 📁 Project Structure

```text
AI-Powered-RAG-Document-Assistant/
│
├── backend/
│   ├── uploads/
│   │
│   ├── main.py
│   ├── document_processor.py
│   ├── rag.py
│   └── llm.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── venv/
│
└── README.md
```

> The exact structure may vary depending on the latest version of the repository.

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone <repository-url>
cd AI-Powered-RAG-Document-Assistant
```

---

## 2. Create a Virtual Environment

### Windows

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\Activate.ps1
```

You should see:

```text
(venv)
```

at the beginning of your terminal.

---

## 3. Install Python Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install the required packages:

```powershell
pip install fastapi uvicorn
pip install pypdf python-multipart
pip install sentence-transformers
pip install faiss-cpu
pip install numpy requests
```

---

# 🦙 Ollama & Llama Setup

This project uses **Ollama** to run Llama locally.

Install Ollama on your computer, then verify the installation:

```powershell
ollama --version
```

Download Llama 3.1:

```powershell
ollama pull llama3.1
```

Check the installed model:

```powershell
ollama list
```

You should see:

```text
llama3.1
```

Test the model:

```powershell
ollama run llama3.1
```

Try:

```text
What is Retrieval-Augmented Generation?
```

If Llama responds, the model is ready.

Exit with:

```text
/bye
```

---

# ▶️ Running the Application

## Start the Backend

Make sure your virtual environment is active:

```powershell
venv\Scripts\Activate.ps1
```

Run FastAPI:

```powershell
uvicorn backend.main:app --reload
```

The backend should be available at:

```text
http://127.0.0.1:8000
```

FastAPI documentation can be accessed through the `/docs` endpoint.

---

## Start the Frontend

Open another terminal.

Navigate to the frontend folder:

```powershell
cd frontend
```

Start a simple local server:

```powershell
python -m http.server 5500
```

Open the application in your browser.

```text
http://127.0.0.1:5500
```

---

# 💬 Example Usage

### Step 1 — Upload

Upload a document such as:

```text
research-paper.pdf
```

### Step 2 — Processing

The application performs:

```text
PDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Embeddings
 ↓
FAISS
```

### Step 3 — Ask

Example:

```text
What is the main objective of this document?
```

### Step 4 — Retrieval

The system searches FAISS and identifies the most relevant document chunks.

### Step 5 — Generation

Llama receives the retrieved context and generates the answer.

```text
Relevant Context
       +
User Question
       ↓
    Llama 3.1
       ↓
    Answer
```

---

# 🎯 Example Questions

You can ask questions such as:

```text
What is this document about?
```

```text
What are the main objectives?
```

```text
Summarize the key findings.
```

```text
What methodology was used?
```

```text
What are the important conclusions?
```

```text
What does the document say about machine learning?
```

---

# 🛡️ Context-Grounded Answers

One of the important goals of this project is to make answers depend on the uploaded document.

For example, if the document contains:

```text
RAG combines information retrieval with
large language models.
```

and the user asks:

```text
What is RAG?
```

the system retrieves the relevant text and generates an answer based on that context.

If the requested information cannot be found in the uploaded document, the assistant can indicate that the information was not found rather than presenting unrelated information as if it came from the document.

---

# 🔐 Privacy

The project is designed around a local AI workflow using Ollama and Llama.

The document-processing pipeline can operate locally:

```text
Your Document
     ↓
Local Application
     ↓
FAISS
     ↓
Local Ollama
     ↓
Llama
```

This makes the architecture suitable for experiments involving private documents where local processing is preferred.

---

# 📊 RAG Pipeline

| Stage | Component             | Function                          |
| ----- | --------------------- | --------------------------------- |
| 1     | File Upload           | Accept PDF/TXT                    |
| 2     | PyPDF                 | Extract document text             |
| 3     | Chunking              | Divide text into smaller sections |
| 4     | Sentence Transformers | Generate embeddings               |
| 5     | FAISS                 | Store/search vectors              |
| 6     | Similarity Search     | Retrieve relevant chunks          |
| 7     | Context Builder       | Prepare retrieved information     |
| 8     | Ollama                | Local model interface             |
| 9     | Llama 3.1             | Generate final response           |

---

# 💡 Why This Project?

Large Language Models are powerful, but they do not automatically know the contents of a user's private documents.

This project demonstrates how **RAG** can connect an LLM with external document knowledge.

It provides practical experience with:

* Artificial Intelligence
* Natural Language Processing
* Large Language Models
* Vector Embeddings
* Semantic Search
* Vector Databases
* FastAPI
* Local LLMs
* Document Processing

---

# 🎓 Learning Outcomes

Through this project, you can learn how to:

* Build a complete RAG pipeline
* Process PDF and TXT documents
* Generate semantic embeddings
* Perform vector similarity search
* Integrate FAISS with an AI application
* Connect FastAPI with an AI backend
* Use Sentence Transformers
* Run Llama locally using Ollama
* Build a web interface for an AI application
* Ground LLM responses using retrieved context

---

# 🔮 Future Improvements

Possible future enhancements include:

* 📚 Multiple-document support
* 💾 Persistent FAISS indexes
* 📑 Source/page citations
* 🧠 Improved semantic chunking
* 🔍 Hybrid keyword + vector search
* 💬 Conversation history
* 📊 Document analytics
* 🗂️ Document management
* 🌙 Dark-mode UI
* 🎤 Voice-based questions
* 📈 RAG evaluation metrics
* 🔐 User authentication
* ☁️ Optional cloud deployment
* 🐳 Docker support

---

# 🧪 Testing the RAG System

A simple test document can contain:

```text
Artificial Intelligence is a branch of computer science.
Machine learning is a subset of artificial intelligence.
Deep learning uses neural networks to learn from data.
RAG combines information retrieval with language generation.
```

Upload the document and ask:

```text
What is artificial intelligence?
```

Then ask:

```text
What is RAG?
```

Finally, ask something unrelated to the document:

```text
What is the population of India?
```

The final question helps test whether the system properly restricts answers to the available document context.

---

# 🏗️ Architecture

```text
┌───────────────────────┐
│        USER           │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│   Web Interface       │
│ HTML / CSS / JS       │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│      FastAPI          │
│       Backend         │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│ Document Processing   │
│       PyPDF           │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│       Chunking        │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│ Sentence Transformers │
│      Embeddings       │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│        FAISS          │
│    Vector Search      │
└───────────┬───────────┘
            │
       Relevant Chunks
            │
            ▼
┌───────────────────────┐
│      Ollama           │
│      Llama 3.1        │
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│     Final Answer      │
└───────────────────────┘
```

---

# 📌 Project Highlights

> 🚀 **End-to-End RAG Pipeline**

> 🧠 **Semantic Document Understanding**

> 🔎 **Fast Vector Similarity Search**

> 🦙 **Local Llama 3.1 Inference**

> ⚡ **FastAPI Backend**

> 🌐 **Interactive Web Interface**

> 📄 **PDF/TXT Document Q&A**

---

# 👨‍💻 Author

**Angana Singh**

AI/ML • Python • RAG • Generative AI

---

# ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

Your feedback and suggestions are welcome!

---

## 📜 License

Add your preferred license to the repository if applicable.

---

<p align="center">

### 🚀 Built with Python • FastAPI • FAISS • Sentence Transformers • Ollama • Llama

**Turning your documents into an intelligent AI assistant. 🤖📚**

</p>
