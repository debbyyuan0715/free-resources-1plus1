# 蹭錢研究所 · Free 1+1 Picks

Languages: [English](README.md) | [繁體中文](README.zh-Hant.md) | [Bahasa Indonesia](README.id.md) | [日本語](README.ja.md) | [Português (Brasil)](README.pt-BR.md)

蹭錢研究所（@gaoqianlab）の無料リソース一覧です。毎日のセットは **定番1つ + 隠れた名品1つ** で、検索できる全件ディレクトリもあります。

サイト: https://debbyyuan0715.github.io/free-resources-1plus1/

## 言語

サイトの表示とリソース説明は、次の言語に切り替えられます。

- English（`en`）
- 繁體中文（`zh-Hant`）
- Bahasa Indonesia（`id`）
- 日本語（`ja`）
- Português (Brasil)（`pt-BR`）

初期ページは繁體中文です。ブラウザの言語がこの5つのいずれかに合う場合はその言語を使い、合わない場合は繁體中文に戻します。選んだ言語はこの端末のブラウザに保存されます。

各言語のURL:

- https://debbyyuan0715.github.io/free-resources-1plus1/
- https://debbyyuan0715.github.io/free-resources-1plus1/en/
- https://debbyyuan0715.github.io/free-resources-1plus1/id/
- https://debbyyuan0715.github.io/free-resources-1plus1/ja/
- https://debbyyuan0715.github.io/free-resources-1plus1/pt-BR/

ツール名とリソース名は原文のままです。

## ローカルで開く

静的サイトです。ブラウザで `index.html` を開くか、フォルダで次を実行します。

```bash
python3 -m http.server 8765
```

その後 `http://127.0.0.1:8765/` を開きます。

## 再生成

データは `data/resources.json` にあります。編集後に HTML を再生成します。

```bash
python3 build.py
```

毎日のセットを追加する例:

```bash
python3 scripts/add_pair.py \
  --date 2026-12-29 \
  --theme-zh "主題" --theme-en "Theme" \
  --main-name "Name" --main-url "https://example.com/" \
  --main-zh "說明" --main-en "Description" \
  --gem-name "Name" --gem-url "https://example.org/" \
  --gem-zh "說明" --gem-en "Description" \
  --category learning
```

任意の `--theme-id`、`--theme-ja`、`--theme-pt`、`--main-id`、`--main-ja`、`--main-pt`、`--gem-id`、`--gem-ja`、`--gem-pt` で他言語の説明を保存できます。省略した場合は、翻訳を足すまで英語を使います。

GitHub Pages はリポジトリのルートを配信します。`.nojekyll` により静的ファイルはそのまま公開されます。
