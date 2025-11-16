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

## 3. Configuration
Set the OPENAI_API_KEY environment variable, for example on Windows:
```bash
set OPENAI_API_KEY=sk-...
```
Or use a .env file with python-dotenv if you prefer (not strictly required for this project).

## 4. Usage
Review a single Python file:
```bash
python src/review_file.py path\to\your_file.py
```
The tool will:
 - Read the file contents
 - Send it to the LLM for review
 - Print a short summary and suggestions to the console

## 5. Running tests
Tests are written with pytest and do not call the real OpenAI API.
Instead, they use a small fake client to validate logic and wiring.
```bash
pytest -vv
```

The tests include:

- test_get_client_raises_without_api_key – ensures the tool fails fast if no API key is configured.
- test_review_code_string_uses_provided_client – checks that review_code_string can work with an injected client and returns a predictable fake response.

## 6. Notes and future ideas
This project is intentionally small and pragmatic. Possible future extensions:
- Structured JSON output for easier post-processing 
- Severity levels (Minor / Major / Critical) in the review
- HTML or Markdown report generation
- Batch mode to review multiple files or directories