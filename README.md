# LLM-Powered RAG Application with Prompt Engineering
🚀 A production-ready Python RAG pipeline combining semantic search with advanced prompt engineering matrixes to deliver grounded, hallucination-free LLM generation.

This repository contains a high-performance Retrieval-Augmented Generation (RAG) application built in Python. The system combines semantic search with advanced prompt engineering techniques to deliver precise, context-aware answers from your local document knowledge base.

## Features

* **Advanced RAG Pipeline**: Document ingestion, chunking, embedding generation, and vector storage.
* **Semantic Search**: Fast and accurate context retrieval using state-of-the-art embedding models.
* **Prompt Engineering Matrix**: Production-ready prompt templates featuring few-shot examples, system role definition, and strict constraint enforcement.
* **Context Anchoring**: Guardrails within prompts to eliminate LLM hallucinations.

## Architecture

1. **Ingestion**: Documents (`.txt`, `.pdf`, `.md`) are parsed and broken into overlapping chunks.
2. **Embedding**: Chunks are vectorized using an embedding model and stored in a vector database.
3. **Retrieval**: User queries are vectorized to fetch the top-K most relevant document chunks.
4. **Generation**: The retrieved context and user query are injected into an optimized prompt template and processed by the LLM.

## Directory Structure

```text
├── data/               # Raw source documents for the knowledge base
├── src/
│   ├── ingestion.py    # Document loading, chunking, and embedding pipeline
│   ├── retrieval.py    # Vector database search logic
│   ├── prompts.py      # Prompt engineering templates and techniques
│   └── app.py          # Main application entry point
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Getting Started

### Prerequisites

* Python 3.9 or higher
* API key for your chosen LLM provider (e.g., OpenAI, Anthropic) or a local LLM setup (e.g., Ollama)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd rag-prompt-engineering
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure your environment variables. Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_api_key_here
   VECTOR_DB_PATH=./data/vector_store
   ```

### Running the Application

1. Place your source documents inside the `data/` folder.
2. Index your documents to build the vector store:
   ```bash
   python src/ingestion.py
   ```
3. Run the interactive RAG query application:
   ```bash
   python src/app.py
   ```

## Prompt Engineering Implementations

The project highlights several key prompt engineering strategies located in `src/prompts.py`:

* **Role Prompting**: Explicitly defining the LLM's persona as an expert research assistant.
* **Strict Grounding Constraints**: Instructions that command the model to say "I don't know" if the answer cannot be found in the provided context, preventing hallucinations.
* **Output Formatting**: Forcing structured Markdown outputs for better readability.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
