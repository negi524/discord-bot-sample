# discord-bot-sample

Discord botのサンプルプログラムです。Python + [uv](https://docs.astral.sh/uv/) で構築しています。

> 現在はテンプレートから作成した初期状態で、Discord連携の実装はこれから追加していきます。

## 必要なもの

- Python 3.15以上
- [uv](https://docs.astral.sh/uv/)（[mise](https://mise.jdx.dev/) 経由でのインストールも可）

## セットアップ

```bash
uv sync
```

### 認証情報ファイルの作成

```bash
cp src/.env.sample src/.env
```

`src/.env` に必要な値を記載してください（Botトークンなどの秘匿情報はコミットしないこと）。

## 実行

```bash
uv run python src/main.py
```

## 開発用コマンド

[mise.toml](./mise.toml) にタスクを定義しています。

| コマンド | 内容 |
| --- | --- |
| `mise run main` | プログラムを実行 |
| `mise run test` | テストを実行 |
| `mise run format` | フォーマット（black） |
| `mise run type-check` | 型チェック（mypy） |
| `mise run check-all` | フォーマット・型チェック・テストをまとめて実行 |

## ディレクトリ構成

```text
src/        アプリケーション本体
tests/      テスト
log/        ログ出力先
output/     出力ファイル置き場
```

## バージョンアップ

```bash
uv version --bump patch
```

## ライセンス

[MIT](./LICENSE)
