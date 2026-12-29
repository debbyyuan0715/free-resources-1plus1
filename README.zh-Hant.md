# 蹭錢研究所 · Free 1+1 Picks

Languages: [English](README.md) | [繁體中文](README.zh-Hant.md) | [Bahasa Indonesia](README.id.md) | [日本語](README.ja.md) | [Português (Brasil)](README.pt-BR.md)

蹭錢研究所（@gaoqianlab）的免費公共資源庫。每日一組是 **1 個主流必收 + 1 個非主流寶藏**，並附完整可搜尋目錄。

網站：https://debbyyuan0715.github.io/free-resources-1plus1/

## 語言

網站介面與資源說明可切換：

- English（`en`）
- 繁體中文（`zh-Hant`）
- Bahasa Indonesia（`id`）
- 日本語（`ja`）
- Português (Brasil)（`pt-BR`）

預設頁面是繁體中文。若瀏覽器語言符合上述五種之一，會先使用該語言；否則回到繁體中文。語言選擇會記在這台裝置的瀏覽器裡。

各語言網址：

- https://debbyyuan0715.github.io/free-resources-1plus1/
- https://debbyyuan0715.github.io/free-resources-1plus1/en/
- https://debbyyuan0715.github.io/free-resources-1plus1/id/
- https://debbyyuan0715.github.io/free-resources-1plus1/ja/
- https://debbyyuan0715.github.io/free-resources-1plus1/pt-BR/

工具與資源名稱維持原文。

## 在本機開啟

這是靜態網站。可直接用瀏覽器開啟 `index.html`，或在資料夾內執行：

```bash
python3 -m http.server 8765
```

然後前往 `http://127.0.0.1:8765/`。

## 重新產生頁面

資料在 `data/resources.json`。修改後請重新產生 HTML：

```bash
python3 build.py
```

新增每日組合：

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

可選參數 `--theme-id`、`--theme-ja`、`--theme-pt`、`--main-id`、`--main-ja`、`--main-pt`、`--gem-id`、`--gem-ja`、`--gem-pt` 用來寫入其他語言說明。若省略，會先沿用英文，之後再補翻譯。

GitHub Pages 從儲存庫根目錄提供頁面。`.nojekyll` 讓靜態檔維持原樣。
