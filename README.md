# StorySync

StorySync is an AI-powered continuity assistant designed for fiction writers. It helps authors maintain consistency across long-form narratives by automatically extracting story knowledge, building persistent memory, and detecting continuity issues in newly written scenes.

---

## Problem Statement

Writers working on novels, screenplays, and long-form fiction often face continuity challenges such as:

- Character inconsistencies
- Appearance contradictions
- Forgotten story details
- Location conflicts
- Loss of narrative coherence across chapters

As stories grow larger, manually tracking these details becomes increasingly difficult and time-consuming.

---

## Proposed Solution

StorySync automates continuity management through a Retrieval-Augmented Generation (RAG) workflow.

The system:

1. Processes a manuscript
2. Extracts structured story information
3. Generates a Story Bible
4. Creates a searchable memory layer
5. Retrieves relevant facts using semantic search
6. Evaluates new scenes against known story facts
7. Suggests corrections and revised scene alternatives

---

## System Architecture

```text
Manuscript
    ↓
Document Ingestion
    ↓
Text Chunking
    ↓
Fact Extraction (Gemini)
    ↓
Story Bible Generation
    ↓
Memory Construction
    ↓
Vector Database (ChromaDB)
    ↓
Semantic Retrieval
    ↓
Continuity Analysis
    ↓
Suggestions and Rewrites
```

---

## Key Features

### Story Bible Generation

Automatically extracts:

- Characters
- Personality traits
- Physical descriptions
- Locations
- Important story events

### Story Memory Layer

Converts extracted information into structured memory facts that can be retrieved later during continuity analysis.

### Semantic Retrieval

Uses vector embeddings and ChromaDB to retrieve only the most relevant story facts for a given scene.

### Continuity Checking

Detects:

- Character inconsistencies
- Appearance contradictions
- Location conflicts
- Memory-based continuity issues

### Rewrite Assistance

Provides:

- Continuity explanations
- Suggested fixes
- Revised scene alternatives

---

## Technology Stack

### Frontend

- Streamlit

### AI Models

- Gemini 2.5 Flash

### Embeddings

- Sentence Transformers
- all-MiniLM-L6-v2

### Vector Database

- ChromaDB

### Backend

- Python

### Document Processing

- PyPDF2
- python-docx
- LangChain Text Splitters

---

## Project Structure

```text
StorySync/

├── app.py
├── pipeline.py
├── requirements.txt

├── core/
│   ├── ingestor.py
│   ├── extractor.py
│   ├── merger.py
│   ├── memory.py
│   ├── vectorstore.py
│   └── continuity_checker.py

├── data/
│   └── sample.txt
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
```

Run the application:

```bash
streamlit run app.py
```

---

## Current MVP Scope

The current implementation supports:

- Story Bible generation
- Story memory creation
- Semantic fact retrieval
- Continuity checking
- Continuity suggestions
- Scene rewrite generation

---

## Future Enhancements

Planned improvements include:

- Character relationship graphs
- Timeline consistency tracking
- Event memory integration
- Multi-book continuity management
- Collaborative writing workflows
- Cloud-native deployment
- Fine-tuned fiction-specific models

---

## Team

Developed as part of the Capgemini AgentifAI Buildathon.

---

## License

This project was developed for educational, research, and demonstration purposes.
