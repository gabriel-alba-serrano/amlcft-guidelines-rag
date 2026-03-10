# AML/CFT Guidelines RAG System

Retrieval-augmented generation system for Anti-Money Laundering and Countering the Financing of Terrorism regulatory guidelines, focused on PDF ingestion, semantic retrieval, compliance-oriented answering, and evaluation of grounding, hallucination, and overclaiming.

## Overview

This project indexes AML/CFT guidance documents into a local Chroma vector store, retrieves the most relevant chunks for a user query, and uses OpenAI models to generate a structured answer grounded in the retrieved evidence.

The application includes:

- PDF ingestion from `data/raw`
- Text chunking with overlap
- Sentence Transformers embeddings
- Chroma persistent vector storage
- Streamlit interface for question answering
- Structured JSON answers with source and page attribution
- Evaluation scripts for retrieval quality, hallucination resistance, and precision

## Current stack

- Python
- Streamlit
- ChromaDB
- Sentence Transformers (`all-MiniLM-L6-v2`)
- OpenAI Responses API
- `gpt-4.1-mini` for answer generation
- `gpt-4.1` for answer judging

## Repository structure

```text
.
|-- app.py                      # Streamlit app
|-- build_kb.py                 # PDF ingestion, chunking, and vector index build
|-- data/raw/                   # Source AML/CFT PDF documents
|-- scripts/                    # Evaluation scripts and test questions
|-- src/
|   |-- config.py               # Environment variables and runtime settings
|   |-- load_docs.py            # PDF loading
|   |-- chunking.py             # Text chunking logic
|   |-- index_docs.py           # Chroma index construction
|   |-- retrieve.py             # Semantic retrieval
|   |-- llm.py                  # OpenAI answer generation
|   |-- judge.py                # LLM-based evaluation/judging
|   |-- pipeline.py             # End-to-end question-answer pipeline
|   |-- prompts.py              # Generation and judge prompts
|   `-- schemas.py              # Output schema
|-- vector_store/               # Persisted Chroma database
|-- test_questions_results.json
|-- hallucination_results.json
`-- precision_results.json
```

## How it works

1. PDF files are loaded page by page from `data/raw`.
2. Each page is split into overlapping chunks.
3. Chunks are embedded with `all-MiniLM-L6-v2`.
4. Embeddings and metadata are stored in a persistent Chroma collection.
5. A user question is embedded and matched against the indexed chunks.
6. Retrieved context is sent to the LLM with a strict grounding prompt.
7. The model returns JSON with:
   - `answer`
   - `risk_level`
   - `evidence`
   - `source`
   - `page`
8. A separate judge pipeline can evaluate whether the answer is correct, unsupported, hallucinated, or overclaimed.

## Setup

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a `.env` file

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

The application will fail at startup if `OPENAI_API_KEY` is missing.

## Build the knowledge base

To index the PDF files in `data/raw`:

```bash
python build_kb.py
```

This will:

- load PDFs from `data/raw`
- split them into chunks
- generate embeddings
- store them in `vector_store/`

Note: the current index builder appends documents to the existing Chroma collection. If you rebuild repeatedly without clearing `vector_store/`, you may duplicate indexed content.

## Run the app

Start the Streamlit interface:

```bash
streamlit run app.py
```

The UI allows you to:

- ask a question about the indexed AML/CFT documents
- inspect the generated structured answer
- review cited source and page information
- inspect the retrieved chunks used as evidence

## Evaluation

The repository includes scripted evaluations for different failure modes.

### Test questions

Runs in-scope QA evaluation and checks retrieval hits plus judged answer quality:

```bash
python scripts/evaluate_test_questions.py
```

Output:

- `test_questions_results.json`

### Hallucination evaluation

Runs out-of-scope or adversarial questions to measure abstention vs hallucination:

```bash
python scripts/evaluate_hallucination.py
```

Output:

- `hallucination_results.json`

### Precision evaluation

Tests whether answers stay within the exact evidence instead of overclaiming:

```bash
python scripts/evaluate_precision.py
```

Output:

- `precision_results.json`

## Configuration

Key runtime settings are defined in `src/config.py`:

- `VECTOR_STORE_DIR = "vector_store"`
- `COLLECTION_NAME = "aml_guidelines"`
- `CHUNK_SIZE = 900`
- `CHUNK_OVERLAP = 150`
- `TOP_K = 4`
- `EMBEDDING_MODEL = "all-MiniLM-L6-v2"`
- `LLM_MODEL = "gpt-4.1-mini"`
- `JUDGE_MODEL = "gpt-4.1"`

## Known limitations

- The system depends on text extracted directly from PDFs, so scanned or poorly structured PDFs may reduce quality.
- The current chunking strategy is simple character-based chunking rather than section-aware segmentation.
- Rebuilding the index appends new items instead of resetting the collection.
- The project currently relies on OpenAI for generation and judging, so usage requires API access and incurs cost.
- `vector_store/`, evaluation outputs, and raw documents may not be appropriate to publish in a public repository without review.

## Recommended GitHub visibility

Keep the repository private until you verify that it does not include:

- licensed or non-shareable source documents
- API keys or secrets
- generated artifacts you do not want to publish
- compliance-sensitive internal material

If you later make it public, consider removing committed artifacts such as `vector_store/`, `__pycache__/`, and generated evaluation result files, and add an appropriate `.gitignore`.

## Future improvements

- Add a proper `.gitignore`
- Add automated tests for ingestion and retrieval
- Reset or recreate the collection during index rebuilds
- Add document-level and chunk-level deduplication
- Improve chunking with section-aware parsing
- Add citation formatting and answer confidence controls
- Containerize the app for reproducible deployment
