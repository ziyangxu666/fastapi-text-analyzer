from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List
from collections import Counter
from datetime import datetime
import re

app = FastAPI(
    title="Text Analyzer API",
    version="0.1.0",
    description="A tiny FastAPI service that analyzes text (length, tokens, top words, sentiment).",
)

# (可选) 允许前端网页直接调用
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_headers=["*"],
    allow_methods=["*"],
)

# ---------- 数据模型 ----------
class AnalyzeInput(BaseModel):
    text: str = Field(..., min_length=1, description="Text to analyze")

class TopWord(BaseModel):
    word: str
    count: int

class AnalyzeOutput(BaseModel):
    chars: int
    words: int
    top_words: List[TopWord]
    sentiment: str
    timestamp: str

# ---------- 核心分析逻辑 ----------
def analyze_core(txt: str) -> AnalyzeOutput:
    txt = (txt or "").strip()
    tokens = [t.lower() for t in re.findall(r"[A-Za-z0-9\u4e00-\u9fa5]+", txt)]

    chars = len(txt)
    words = len(tokens)

    top_pairs = Counter(tokens).most_common(5)
    top_words = [TopWord(word=w, count=c) for w, c in top_pairs]

    pos = {"great","good","nice","excellent","喜欢","满意","棒","awesome","love","happy"}
    neg = {"bad","poor","terrible","hate","不喜欢","差","糟糕","awful","sad"}

    score = sum(1 for t in tokens if t in pos) - sum(1 for t in tokens if t in neg)
    sentiment = "positive" if score > 0 else "negative" if score < 0 else "neutral"

    return AnalyzeOutput(
        chars=chars,
        words=words,
        top_words=top_words,
        sentiment=sentiment,
        timestamp=datetime.utcnow().isoformat()
    )

# ---------- 健康/版本 ----------
@app.get("/health")
def health():
    return {"status": "ok", "time": datetime.utcnow().isoformat()}

@app.get("/version")
def version():
    return {"name": "Text Analyzer API", "version": "0.1.0"}

@app.get("/")
def root():
    return {"message": "Hello FastAPI from Text Analyzer API"}

# ---------- GET & POST 两种调用 ----------
@app.get("/analyze", response_model=AnalyzeOutput)
def analyze_get(text: str = Query(..., min_length=1, description="Text via URL query")):
    return analyze_core(text)

@app.post("/analyze", response_model=AnalyzeOutput)
def analyze_post(payload: AnalyzeInput):
    txt = (payload.text or "").strip()
    if not txt:
        raise HTTPException(status_code=400, detail="text is empty")
    return analyze_core(txt)
