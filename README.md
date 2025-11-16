# simple-code-review-with-ai

A small command-line tool that uses an LLM (e.g. GPT-5 mini) to review source code files
and provide short, actionable feedback.

The project is intentionally minimal and focuses on:
- A thin OpenAI client wrapper (`src/ai_client.py`)
- A CLI entry point that reviews a single file (`src/review_file.py`)
- Basic tests with a fake client (`tests/test_ai_client.py`)


## 1. Installation

Create and activate a virtual environment (optional, but recommended):

```bash
python -m venv .venv
.\.venv\Scripts\activate        # Windows
pip install -r requirements.txt
# source .venv/bin/activate     # Linux / macOS
```

## 2. Code Structure
```bash
simple-code-review-with-ai/
├─ src/
│  ├─ __init__.py           
│  ├─ ai_client.py
│  └─ review_file.py
├─ tests/
│  ├─ __init__.py 
│  └─ test_ai_client.py
├─ scripts/
│  ├─ set_pythonpath.bat
└─ README.md
└─ .gitignore
└─ requirements.txt
```
