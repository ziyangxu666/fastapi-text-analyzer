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
または以下の手順で実行できます：
# リポジトリをクローン
git clone https://github.com/ziyangxu666/fastapi-text-analyzer.git
cd fastapi-text-analyzer

# 仮想環境を作成
python3 -m venv venv
source venv/bin/activate   # Windows の場合は venv\Scripts\activate

# 依存パッケージをインストール
pip install -r requirements.txt

# サーバーを起動
uvicorn main:app --reload
ブラウザで以下にアクセスしてください：
👉 http://127.0.0.1:8000/docs