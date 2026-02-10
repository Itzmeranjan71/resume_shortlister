# Resume Screening

A Python tool that ranks PDF resumes against a job description using semantic embeddings and cosine similarity. It uses **Ollama** with the **bge-m3** embedding model to score how well each resume matches the role.

## Features

- **PDF parsing** — Extracts text from resumes using `pdfplumber`
- **Semantic embeddings** — Uses Ollama’s embedding API (bge-m3) to vectorize job description and resumes
- **Similarity scoring** — Ranks resumes by cosine similarity to the job description
- **Simple CLI** — Run one script to get a ranked list of candidates

## Prerequisites

- **Python 3.8+**
- **Ollama** with the **bge-m3** embedding model

### Install Ollama and pull the embedding model

1. Install [Ollama](https://ollama.ai/) and ensure it is running.
2. Pull the embedding model:

   ```bash
   ollama pull bge-m3
   ```

3. Confirm the embed API is available at `http://localhost:11434` (Ollama’s default).

## Setup

1. Clone or download this repository.

2. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/macOS
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Project structure

```
resume_screening/
├── data/
│   ├── job_description.txt    # Job description to match against
│   └── resumes/               # PDF resumes (e.g. cv.pdf)
├── src/
│   ├── utils.py               # PDF text extraction
│   ├── embedder.py            # Ollama embedding client
│   └── similarity.py          # Cosine similarity scoring
├── main.py                    # Entry point: load, embed, rank, print
├── requirements.txt
└── README.md
```

## Usage

1. Put your job description in `data/job_description.txt`.
2. Put candidate PDF resumes in `data/resumes/`.
3. From the project root, run:

   ```bash
   python main.py
   ```

You’ll get a ranked list of resume filenames with similarity scores, e.g.:

```
📊 Resume Ranking:

1. cv.pdf → Score: 0.8234
2. another_resume.pdf → Score: 0.7123
```

## How it works

1. **Load** — Reads `data/job_description.txt` and all `.pdf` files in `data/resumes/`.
2. **Extract** — Uses `pdfplumber` to get plain text from each PDF.
3. **Embed** — Sends job text and resume texts to Ollama’s `/api/embed` endpoint (model: `bge-m3`) to get vectors.
4. **Score** — Computes cosine similarity between the job embedding and each resume embedding.
5. **Rank** — Sorts resumes by score (highest first) and prints the result.

## Configuration

- **Embedding API** — Default: `http://localhost:11434/api/embed`. Change the URL in `src/embedder.py` if your Ollama runs elsewhere.
- **Model** — Default: `bge-m3`. Update the `"model"` field in `src/embedder.py` to use another Ollama embedding model.

## License

Use and modify as needed for your project.
