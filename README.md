# Azure OpenAI FastAPI Demo

## Features
- FastAPI endpoint wrapping Azure OpenAI
- Async batch processing with asyncio
- Basic pytest test suite
- Dockerized for portability

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## ENV VARS
```
AZURE_OPENAI_ENDPOINT

AZURE_OPENAI_KEY

AZURE_OPENAI_DEPLOYMENT

AZURE_OPENAI_API_VERSION
```
