# テキスト解析 API (FastAPI)
![効果図](images/demo.png)
文字数・単語数・出現上位の単語・簡易的な感情判定を返す、極小の FastAPI サービスです。

**言語:** [English](README.md) | [日本語](README.ja.md)

## 主要エンドポイント
- `GET /analyze?text=...`（URL クエリ）  
- `POST /analyze`（JSON ボディ）  
- 健康チェック: `GET /health`  
- バージョン: `GET /version`  
- 自動ドキュメント: `/docs`（Swagger）, `/redoc`

## 使い方

```bash
# 1) 仮想環境の作成（推奨）
python -m venv venv
# macOS/Linux
source venv/bin/activate
# Windows (PowerShell)
# .\venv\Scripts\Activate.ps1

# 2) 依存パッケージのインストール
pip install -r requirements.txt

# 3) 起動
uvicorn main:app --reload
ブラウザで以下を開いてください：
http://127.0.0.1:8000/health
http://127.0.0.1:8000/version
http://127.0.0.1:8000/docs