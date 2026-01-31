Product Requirements Document (PRD)

Project Name: Universal Knowledge Agent Developer: Junaid (7th Semester CS, NTU) 
1. Objectives

    Primary: Create a portfolio-grade AI application that demonstrates mastery of HuggingFace, Vector Search, and Agentic workflows.

    Secondary: Implement a "Senior Engineer" level architecture that separates Data Ingestion (ETL) from Inference.

    Constraint: Zero external costs. Must run offline/locally (excluding optional search).

2. System Architecture (The "3 Parts")

The system is divided into three isolated modules to simulate a team environment:

    Module A: The Ingestion Engine (Data Engineering)

        Responsibility: Extract, Transform, and Load (ETL) data from diverse sources.

        Tech: pymupdf (PDF), pandas (CSV), json, sentence-transformers.

        Output: A persisted FAISS index (.faiss) and metadata store (.json).

    Module B: The Semantic Brain (AI/ML)

        Responsibility: Classify user intent and generate natural language responses.

        Router: MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli (Zero-Shot Classification).

        Generator: microsoft/Phi-3-mini-4k-instruct (Quantized via bitsandbytes to 4-bit).

    Module C: The Application Layer (Full Stack)

        Responsibility: User Interface and State Management.

        Tech: Flask (Python), Jinja2 (HTML), tailwind (CSS).

        UI Features: Chat bubble interface, "Thinking" state indicator, Source citations.

3. Data Strategy (The 3 Domains)

The agent manages three distinct knowledge bases to prove multi-modal capability:

    Domain 1: Unstructured (Technical Guide)

        Source: db_normalization.pdf (11 Pages).

        Processing: Recursive text chunking (Page-level).

        Use Case: Answering conceptual questions about Database Normal Forms (1NF, 2NF, BCNF).

    Domain 2: Structured (Product Inventory)

        Source: laptop_pricing_dataset.csv.

        Processing: Row serialization (Row -> Natural Language Sentence).

        Use Case: Querying specs, prices, and hardware details (e.g., "Find me a Dell under 500 Euros").

    Domain 3: Semi-Structured (Technical Support)

        Source: http_errors.json (Nested Objects).

        Processing: Contextual flattening (Object -> Description/Solution pairs).

        Use Case: Troubleshooting specific error codes (e.g., "How do I fix Error 502?").

4. Functional Requirements

    Routing Logic: The system must classify a user query into [inventory_query, technical_support, db_guide, general_chat, duckduckgoInternetSearch] with >85% confidence.

    Retrieval: The system must retrieve the top 3 most relevant chunks from the FAISS index based on cosine similarity.

    Generation: The system must synthesize the retrieved chunks into a coherent answer, citing the source (e.g., "According to Page 5...").

    Fallback: If intent confidence is low (<50%), the system should default to a generic "I don't know" or trigger a web search (DuckDuckGo - Optional).

5. Non-Functional Requirements

    Performance: Inference time (Routing + Retrieval + Generation) must be under 15 seconds on a standard CPU/entry-level GPU.

    Storage: The vector index must be persistent (saved to disk) to allow instant server restarts.

    Privacy: No user data is sent to external clouds (OpenAI/Anthropic).

6. Success Metrics

    Completion: Working ingestion.py and app.py by Day 2.

    Quality: Correctly routes "My laptop is broken" to JSON domain and "Price of MacBook" to CSV domain.