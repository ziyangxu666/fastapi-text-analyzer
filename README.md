# Text Analyzer API (FastAPI)
![sample picture](images/demo.png)

A tiny FastAPI service that analyzes text: character count, token count, top words, and a toy sentiment score.

## Features
- `GET /analyze?text=...` and `POST /analyze` (JSON)
- `GET /health`, `GET /version`
- Auto docs: `/docs` (Swagger), `/redoc`

**Languages:** [English](README.md) | [日本語](README.ja.md)

## 🧩 Run locally

```bash
# Clone repo
git clone https://github.com/ziyangxu666/fastapi-text-analyzer.git
cd fastapi-text-analyzer

# Create venv
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload
Visit: http://127.0.0.1:8000/docs