FROM python:3.15-slim

COPY --from=ghcr.io/astral-sh/uv:0.13.14 /uv /usr/local/bin/uv

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PYTHONUNBUFFERED=1

WORKDIR /app

# 依存関係を先にインストールしてレイヤーキャッシュを効かせる
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY src/ ./src/
# ログの出力先(logsetting.ymlの相対パス ./log)
RUN mkdir -p log

# DISCORD_TOKEN は環境変数で渡す
CMD ["uv", "run", "--no-sync", "python", "src/main.py"]
