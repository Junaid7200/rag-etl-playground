# RAG ETL Playground

Experiments on the extraction layer of RAG pipelines. This repo compares PDF
extraction/OCR tools, chunking strategies, and embedding pipelines, with
notebook exports hosted on GitHub Pages.

## Highlights
- Library comparisons: PyPDF2, pdfplumber, Camelot, Tabula, PyMuPDF, Tesseract,
  Docling, Unstructured, LlamaParse
- Image/table OCR plus enrichment
- Semantic chunking and Qdrant storage
- Notebook exports for sharing

## GitHub Pages
- Extraction notebook export:
  https://junaid7200.github.io/rag-etl-playground/Data/Extraction.html

## Repo layout
- Data/: sample PDFs, notebook exports, intermediate artifacts
- src/: extraction, chunking, embeddings, vector store helpers
- Docs/: notes and plans
- misc/: scratch experiments and reference notebooks

## Quickstart
1) Install deps
   uv sync
2) Set env vars in .env
   GEMINI_API_KEY=...
   LLAMA_CLOUD_API_KEY=... (optional)
3) Run the demo
   python main.py

## Notes
This is a research repo; outputs and dependencies may change.