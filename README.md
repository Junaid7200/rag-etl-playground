# RAG ETL Playground

Hands-on experiments on the ingestion side of a RAG pipeline: getting clean, retrievable text out of messy PDFs. The notebooks compare nine PDF extraction and OCR tools on the same test document (a database normalization guide with real tables, tables saved as images, and diagrams), write down what each one gets right and wrong, and then turn the winning approach into a small working pipeline: Unstructured for parsing, Tesseract OCR plus a Gemini/Gemma vision call to describe images, section-aware chunking with overlap, MiniLM embeddings, and a local Qdrant vector store with top-k search.

## What is inside

| Path | What it is |
| --- | --- |
| `Data/exploration.ipynb` | First pass through every library on `db_normalization.pdf`, with notes on where each one fails (for example pdfplumber turning paragraphs into tables, Camelot losing headers). |
| `Data/Extraction.ipynb` | Cleaned-up comparison: PyPDF2, pdfplumber, Camelot, Tabula, PyMuPDF, Tesseract OCR, Unstructured, Docling, LlamaParse and PyMuPDF4LLM, plus image captioning trials and a summary of findings. |
| `Data/Extraction.html` | HTML export of the extraction notebook, hosted on GitHub Pages. |
| `src/parse_chunk.py` | Parses the PDF with Unstructured (`hi_res`, table structure, image extraction), OCRs images with Tesseract, asks Gemma 3 27B (Gemini API) for a short description of each image, then chunks by section with a 1000 character limit and overlap context. |
| `src/embedder.py` | Embeds chunks with `all-MiniLM-L6-v2` (Sentence Transformers). |
| `src/vectorStore.py` | Builds a local Qdrant collection (384 dimensions, cosine) and searches it with a text or pre-encoded query. |
| `main.py` | Demo: runs a top-3 search against the Qdrant store. |
| `Docs/plan.md` | Plan for the larger "Universal Knowledge Agent" this ingestion layer was built for (PDF, CSV and JSON sources, intent routing, local generation). |
| `misc/` | Scratch chunking code and a reference multimodal RAG notebook. |

## Findings from the comparison

- **Text:** PyMuPDF is good enough and has the most extras. PyPDF2 is fine but ignores images.
- **Tables:** Camelot was the most reliable of the classic tools (no invented tables on most pages, but it drops headers). pdfplumber works only with strict custom rules. Tabula did poorly on this PDF.
- **Images:** extract with PyMuPDF, OCR with Tesseract. For diagrams, a vision LLM description works far better than BLIP captions.
- **All-in-one parsers:** Unstructured gave the best results out of the box (tables as HTML, built-in chunking, OCR). Docling exports the whole document as Markdown, which pairs well with a Markdown splitter and Nomic embeddings.

## Tech

Python, Unstructured, Docling, LlamaParse, PyMuPDF, PyMuPDF4LLM, PyPDF2, pdfplumber, Camelot, Tabula, Tesseract (pytesseract), Google GenAI SDK (Gemini / Gemma), Sentence Transformers, LangChain text splitters, Qdrant, uv.

## How to run

1. Install dependencies (Python 3.11 or 3.12):
   ```bash
   uv sync
   ```
   Tesseract must be installed on the system for OCR. Tabula needs a Java runtime.
2. Create a `.env` file:
   ```
   GEMINI_API_KEY=your_key
   LLAMA_CLOUD_API_KEY=your_key   # only for the LlamaParse cells
   ```
3. Build the vector store once by uncommenting `build_VectoStore()` in `main.py`, then run a search:
   ```bash
   uv run python main.py
   ```
4. Open the notebooks in `Data/` to see the tool comparison. The rendered export is at https://junaid7200.github.io/rag-etl-playground/Data/Extraction.html
