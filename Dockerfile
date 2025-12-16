# Pythonの入ったOSイメージを使う
FROM python:3.9-slim

# 作業ディレクトリを設定
WORKDIR /app

# 必要なファイルをコピー
COPY requirements.txt .
COPY app.py .
COPY templates ./templates

# 必要なライブラリをインストール
RUN pip install --no-cache-dir -r requirements.txt

# アプリを起動
CMD ["python", "app.py"]