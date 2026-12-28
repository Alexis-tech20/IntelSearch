# IntelSearch

IntelSearch is a search and information analysis platform that uses AI and it is designed to help users find, understand, and summarize publicly available information.

## Project Objective 

The goal of this project is to combine traditional search algorithms, machine learning, and artificial intelligence to improve how information is retrieved and analyzed.

## Features

- Automated cybersecurity data collection using the NVD API
- Document storage in JSON format
- Text cleaning and normalization
- Breaking text into searchable tokens
- Removing unnecessary words while preserving important terms
- Automated data collection and preprocessing
- Dataset statistics and word frequency analysis
- Automated unit testing

## Planned Features

- Keyword search using TF-IDF and BM25
- Semantic search based on meaning
- Hybrid search combining keyword and semantic search
- Grouping related documents and events
- Tracking events and trends over time
- Detecting duplicate reports
- Analyzing sources and conflicting information
- AI-generated summaries with source citations
- Search performance evaluation
- Interactive search and analysis dashboard

## Technologies Used 

Currently:

- Python
- Requests
- Pandas
- JSON
- Pytest

Planned:

- Elasticsearch
- Sentence Transformers
- FastAPI
- Streamlit
- Docker
- AWS

## Data Sources

IntelSearch currently collects cybersecurity data from the National Vulnerability Database (NVD).

Future data sources include:

- Public government reports
- Cybersecurity advisories
- Vulnerability databases
- Other publicly available and appropriately licensed sources

## Getting Started

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Collect and process 100 documents

```bash
python main.py --limit 100
```

### 5. Process previously collected documents

```bash
python main.py --local
```

### 6. Analyze the dataset

```bash
python notebooks/analyze_dataset.py
```

### 7. Run automated tests

```bash
python -m pytest -v
```

## Project Status

Currently in development.

Data collection, text preprocessing, dataset analysis, and automated unit testing have been implemented.

The next step is implementing TF-IDF and cosine similarity from scratch to build the initial search engine.

## Data Attribution

This project uses data from the [NIST National Vulnerability Database (NVD)](https://nvd.nist.gov/).

This product uses data from the NVD API but is not endorsed or certified by the NVD.

## Disclaimer

IntelSearch is an independent educational and research project that uses publicly available information.
