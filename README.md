# Text Analyzer API (FastAPI)
![sample picture](images/demo.png)

A tiny FastAPI service that analyzes text: character count, token count, top words, and a toy sentiment score.

## Features
- `GET /analyze?text=...` and `POST /analyze` (JSON)
- `GET /health`, `GET /version`
- Auto docs: `/docs` (Swagger), `/redoc`

**Languages:** [English](README.md) | [日本語](README.ja.md)

## Quick Start

```bash
# 1) Create venv (recommended)
python -m venv venv
# macOS/Linux
source venv/bin/activate
# Windows (PowerShell)
# .\venv\Scripts\Activate.ps1

# 2) Install deps
pip install -r requirements.txt

# 3) Run
uvicorn main:app --reload

#Once its on and running, visit
http://127.0.0.1:8000/health
http://127.0.0.1:8000/version
http://127.0.0.1:8000/docs