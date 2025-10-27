from fastapi import FastAPI
from fastapi import Query
from pydantic import BaseModel, Field
from typing import List, Dict
from datetime import datetime
from typing import Union


app = FastAPI(
    title="Text Analyzer API",
    version="1.2.0",
    description="Analyze text and return word counts, top words, and sentiment.",
    docs_url="/docs",
    redoc_url="/redoc",
    debug=True
)


# ---- 数据模型 ----
class AnalyzeInput(BaseModel):
    text: str = Field(..., min_length=1, description="要分析的一段文字")

class AnalyzeOutput(BaseModel):
    chars: int
    words: int
    top_words: List[Dict[str, Union[str, int]]]
    sentiment: str
    timestamp: str

# ---- 健康检查 / 版本 ----
@app.get("/health")
def health():
    return {"status": "ok", "time": datetime.utcnow().isoformat()}

@app.get("/version")
def version():
    return {"name": "Edu AI Demo", "version": "0.1.0"}

# ---- 首页 ----
@app.get("/")
def read_root():
    return {"message": "Hello FastAPI!"}


# ---- 核心：文本分析 ----
@app.post("/analyze", response_model=AnalyzeOutput)
def analyze_text(payload: AnalyzeInput):
    txt = payload.text.strip()

    # 字符数（不含首尾空白）
    chars = len(txt)

    # 简单英文分词（演示用：按空格/标点切）
    import re
    tokens = [t.lower() for t in re.findall(r"[A-Za-z0-9\u4e00-\u9fa5]+", txt)]
    words = len(tokens)

    # 词频 Top5
    from collections import Counter
    top_pairs = Counter(tokens).most_common(5)
    top_words = [{"word": w, "count": c} for w, c in top_pairs]

    # 极简“情感判断”（关键词打分，演示用）
    pos = {"great","good","nice","excellent","喜欢","满意","棒"}
    neg = {"bad","poor","terrible","hate","不喜欢","差","糟糕"}
    score = sum(1 for t in tokens if t in pos) - sum(1 for t in tokens if t in neg)
    sentiment = "positive" if score > 0 else "negative" if score < 0 else "neutral"

    return AnalyzeOutput(
        chars=chars,
        words=words,
        top_words=top_words,
        sentiment=sentiment,
        timestamp=datetime.utcnow().isoformat()
    )


@app.get("/analyze", response_model=AnalyzeOutput)
def analyze_text_get(
    text: str = Query(..., min_length=1, description="Enter the text you wish to analyze")
):
    return analyze_text(AnalyzeInput(text=text))
