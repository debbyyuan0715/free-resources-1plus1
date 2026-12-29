# 蹭錢研究所 · Free 1+1 Picks

Languages: [English](README.md) | [繁體中文](README.zh-Hant.md) | [Bahasa Indonesia](README.id.md) | [日本語](README.ja.md) | [Português (Brasil)](README.pt-BR.md)

Public directory of free resources from 蹭錢研究所 (@gaoqianlab). Each daily pair is **1 mainstream pick + 1 hidden gem**, plus a full searchable directory.

Live site: https://debbyyuan0715.github.io/free-resources-1plus1/

## Languages

The website UI and resource notes can be switched among:

- English (`en`)
- Traditional Chinese (`zh-Hant`)
- Indonesian (`id`)
- Japanese (`ja`)
- Brazilian Portuguese (`pt-BR`)

The default page is Traditional Chinese. If the browser language matches one of the five, that language is used. Otherwise the site falls back to Traditional Chinese. A language choice is saved in the browser on that device.

Language URLs:

- https://debbyyuan0715.github.io/free-resources-1plus1/
- https://debbyyuan0715.github.io/free-resources-1plus1/en/
- https://debbyyuan0715.github.io/free-resources-1plus1/id/
- https://debbyyuan0715.github.io/free-resources-1plus1/ja/
- https://debbyyuan0715.github.io/free-resources-1plus1/pt-BR/

Tool and resource names stay in their original form.

## Open locally

This is a static site. Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8765
```

Then visit `http://127.0.0.1:8765/`.

## Rebuild

Source data lives in `data/resources.json`. After editing it, rebuild the HTML:

```bash
python3 build.py
```

To add a daily pair:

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

Optional flags `--theme-id`, `--theme-ja`, `--theme-pt`, `--main-id`, `--main-ja`, `--main-pt`, `--gem-id`, `--gem-ja`, and `--gem-pt` store the other language notes. If they are omitted, English is used until a translation is added.

GitHub Pages serves the repository root. `.nojekyll` keeps the static files unchanged.
