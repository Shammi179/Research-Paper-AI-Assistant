# Research Paper AI Assistant (LLM Version)

## Important setup note
- Recommended Python version: **3.11**
- If you get `No module named langchain.text_splitter`, run: `py -m pip install -r requirements.txt` again after updating this project, because `langchain-text-splitters` is required.

# Research Paper AI Assistant (LLM + RAG + Agentic AI)

This project is prepared for **Group 2: Research Paper AI Assistant**.
It follows the course guideline:
- **Project 1:** Research Paper Summarizer
- **Project 2:** Research Paper Question Answering System using **RAG + Vector DB**
- **Project 3:** Research Assistant AI Agent

The implementation uses:
- **LangChain** as the AI framework
- **Ollama** as the default LLM provider
- **FAISS** as the vector database
- **Sentence Transformers** as the embedding model
- **Streamlit** as the user interface

This version uses a **real LLM layer**. The summarizer, QA system, and agents all call an actual language model.

---

## 1. Folder Structure

```text
research_paper_ai_assistant_llm/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   └── project_note.md
│
├── notebooks/
│   └── experiments.ipynb
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── llm_provider.py
│   ├── prompts.py
│   ├── ingestion.py
│   ├── embeddings.py
│   ├── rag_pipeline.py
│   ├── summarizer.py
│   ├── citation_extractor.py
│   ├── gap_finder.py
│   ├── agents.py
│   └── utils.py
│
├── app/
│   └── streamlit_app.py
│
├── run_project1.py
├── run_project2.py
├── run_project3.py
├── requirements.txt
└── README.md
```

---

## 2. What is Project 1, 2, and 3?

### Project 1
**File:** `src/summarizer.py`

**What it does:**
- Reads a research paper PDF
- Sends the paper text to an LLM
- Produces:
  - Summary
  - Key contributions
  - Limitations

**Run it:**
```bash
python run_project1.py "paper.pdf"
```

---

### Project 2
**File:** `src/rag_pipeline.py`

**What it does:**
- Reads a research paper PDF
- Splits text into chunks
- Creates embeddings
- Stores chunks in **FAISS vector DB**
- Retrieves relevant chunks for the user question
- Sends retrieved context + question to the **LLM**
- Returns the final answer

**Run it:**
```bash
python run_project2.py "paper.pdf" "What is the methodology?"
```

---

### Project 3
**File:** `src/agents.py`

**What it does:**
Runs 3 simple research assistant agents:
- Paper summarizer agent
- Citation extractor agent
- Research gap finder agent

Each agent uses the same LLM but a different prompt and role.

**Run it:**
```bash
python run_project3.py "paper.pdf"
```

---

## 3. Recommended Setup

## Option A: Use Ollama locally (recommended)
This project is configured to use **Ollama** by default because it is easier for academic demo and does not require paid API credits.

### Step 1: Install Python
Install Python 3.10 or 3.11.
During installation, select **Add Python to PATH**.

### Step 2: Install Ollama
Install Ollama from the official Ollama website.

Then pull a model, for example:
```bash
ollama pull llama3.2
```

### Step 3: Install project dependencies
Inside the project folder:
```bash
py -m pip install -r requirements.txt
```

### Step 4: Run Streamlit app
```bash
py -m streamlit run app\streamlit_app.py
```

---

## 4. Configure the LLM

By default the project uses:
- Provider: `ollama`
- Model: `llama3.2`

You can change this using environment variables.

### Windows PowerShell
```powershell
$env:LLM_PROVIDER="ollama"
$env:OLLAMA_MODEL="llama3.2"
```

Optional providers are also supported in code:
- `openai`
- `gemini`

Example:
```powershell
$env:LLM_PROVIDER="openai"
$env:OPENAI_API_KEY="your_key_here"
$env:OPENAI_MODEL="gpt-4o-mini"
```

Or:
```powershell
$env:LLM_PROVIDER="gemini"
$env:GEMINI_API_KEY="your_key_here"
$env:GEMINI_MODEL="gemini-1.5-flash"
```

---

## 5. How to Run Each Part

### Full Web App
```bash
py -m streamlit run app\streamlit_app.py
```

### Project 1 only
```bash
py run_project1.py "paper.pdf"
```

### Project 2 only
```bash
py run_project2.py "paper.pdf" "What dataset was used?"
```

### Project 3 only
```bash
py run_project3.py "paper.pdf"
```

---

## 6. Where to put the PDF?

The easiest method is:
- keep your paper PDF inside the main project folder
- rename it as `paper.pdf`

Then run:
```bash
py run_project1.py "paper.pdf"
```

You can also use a full Windows path:
```bash
py run_project1.py "C:\Users\User\Downloads\paper.pdf"
```

---

## 7. Simple Coding Explanation

### `src/ingestion.py`
Reads PDF and extracts text page by page.

### `src/embeddings.py`
Creates embeddings for document chunks using `sentence-transformers`.

### `src/llm_provider.py`
Loads the selected LLM provider.
Default is Ollama.

### `src/summarizer.py`
Builds prompts and asks the LLM to generate:
- summary
- key contributions
- limitations

### `src/rag_pipeline.py`
Implements the RAG pipeline:
1. extract text
2. split text into chunks
3. embed the chunks
4. store chunks in FAISS
5. retrieve relevant chunks
6. ask the LLM to answer from retrieved context

### `src/citation_extractor.py`
Finds likely references and in-text citations with regex, then uses the LLM to organize them.

### `src/gap_finder.py`
Sends paper content to the LLM and asks it to identify research gaps, future directions, and improvement areas.

### `src/agents.py`
Connects the three agents into one assistant workflow.

### `app/streamlit_app.py`
Simple user interface for uploading PDF, summarizing, asking questions, and running the agents.

---

## 8. Important Note for Demo / Viva

This project now includes **actual LLM usage** in all three parts:
- Project 1 uses an LLM for summarization
- Project 2 uses **RAG + Vector DB + LLM answer generation**
- Project 3 uses **multiple role-based LLM agents**

So if your teacher asks whether LLM is implemented, the answer is **yes**.

---

## 9. Suggested Demo Flow

1. Upload one paper PDF
2. Show Project 1 summary
3. Ask 2 to 3 questions in Project 2
4. Run Project 3 and show:
   - summary
   - extracted citations
   - research gaps

---

## 10. Troubleshooting

### `pip` not recognized
Use:
```bash
py -m pip install -r requirements.txt
```

### Streamlit not found
Use:
```bash
py -m streamlit run app\streamlit_app.py
```

### Ollama model not found
Run:
```bash
ollama pull llama3.2
```

### FAISS install issue on Windows
Try:
```bash
py -m pip install faiss-cpu
```

---

## 11. Academic Use

You should still understand the code and explain it in your own words during presentation or viva.


## Recent updates
- Project 2 now keeps question-answer history for the current uploaded PDF.
- Follow-up questions can use earlier Q&A as context.
- Project 3 was simplified to one LLM call plus regex-based citation extraction for faster response.
