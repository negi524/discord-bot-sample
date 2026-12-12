# discord-bot-sample

Discord botのサンプルプログラムです。Python + [uv](https://docs.astral.sh/uv/) で構築しています。

メンションされると、その内容（メンション部分を除いた本文）をそのまま返信するシンプルなBotです。

## 必要なもの

- Python 3.15以上
- [uv](https://docs.astral.sh/uv/)（[mise](https://mise.jdx.dev/) 経由でのインストールも可）

## セットアップ

```bash
uv sync
```

### Discord Botの準備

1. [Discord Developer Portal](https://discord.com/developers/applications) でアプリケーションを作成し、Botを追加する
2. Botの設定で **MESSAGE CONTENT INTENT** を有効にする（メッセージ本文の取得に必須）
3. Botのトークンを発行する
4. OAuth2のURL Generatorで `bot` スコープと `Send Messages` / `Read Message History` 権限を選び、生成したURLからBotをサーバーに招待する

### 認証情報ファイルの作成

```bash
cp src/.env.sample src/.env
```

`src/.env` の `DISCORD_TOKEN` にBotのトークンを設定してください（トークンはコミットしないこと）。

## 実行

```bash
uv run python src/main.py
```

起動後、Botが参加しているサーバーで `@Bot名 こんにちは` のようにメンションすると、`こんにちは` と返信します。

## Dockerでの実行

`src/.env` を作成済みの前提です（[認証情報ファイルの作成](#認証情報ファイルの作成)参照）。

```bash
docker compose up -d --build
```

ログは `docker compose logs -f bot` で確認できます。停止は次のコマンドです。

```bash
docker compose down
```

`docker compose` を使わない場合は、miseタスクで実行できます（`src/.env` を使用）。

```bash
mise run docker-run    # イメージのビルドと起動（フォアグラウンド）
mise run docker-stop   # 別ターミナルから停止
```

mise を使わず直接実行する場合は次のとおりです。

```bash
docker build -t discord-bot-sample .
docker run --rm --env-file src/.env -v ./log:/app/log discord-bot-sample
```

## 開発用コマンド

[mise.toml](./mise.toml) にタスクを定義しています。

| コマンド | 内容 |
| --- | --- |
| `mise run main` | プログラムを実行 |
| `mise run test` | テストを実行 |
| `mise run format` | フォーマット（black） |
| `mise run type-check` | 型チェック（mypy） |
| `mise run docker-build` | Dockerイメージをビルド |
| `mise run docker-run` | Dockerコンテナで実行 |
| `mise run docker-stop` | Dockerコンテナを停止 |
| `mise run check-all` | フォーマット・型チェック・テストをまとめて実行 |

## ディレクトリ構成

```text
Dockerfile   コンテナイメージの定義
compose.yaml Docker Compose設定
src/         アプリケーション本体（bot.py: Bot本体 / main.py: エントリポイント）
tests/       テスト
log/         ログ出力先
output/      出力ファイル置き場
```

## バージョンアップ

```bash
uv version --bump patch
```

## ライセンス

[MIT](./LICENSE)
