# 蹭錢研究所 · Free 1+1 Picks

Languages: [English](README.md) | [繁體中文](README.zh-Hant.md) | [Bahasa Indonesia](README.id.md) | [日本語](README.ja.md) | [Português (Brasil)](README.pt-BR.md)

Direktori publik sumber gratis dari 蹭錢研究所 (@gaoqianlab). Setiap pasangan harian berisi **1 pilihan utama + 1 permata tersembunyi**, plus direktori lengkap yang bisa dicari.

Situs: https://debbyyuan0715.github.io/free-resources-1plus1/

## Bahasa

Antarmuka situs dan catatan sumber bisa diganti ke:

- English (`en`)
- Traditional Chinese (`zh-Hant`)
- Bahasa Indonesia (`id`)
- Japanese (`ja`)
- Português (Brasil) (`pt-BR`)

Halaman bawaan memakai bahasa Mandarin tradisional. Jika bahasa browser cocok dengan salah satu dari lima bahasa itu, bahasa tersebut dipakai. Jika tidak, situs kembali ke Mandarin tradisional. Pilihan bahasa disimpan di browser pada perangkat itu.

URL tiap bahasa:

- https://debbyyuan0715.github.io/free-resources-1plus1/
- https://debbyyuan0715.github.io/free-resources-1plus1/en/
- https://debbyyuan0715.github.io/free-resources-1plus1/id/
- https://debbyyuan0715.github.io/free-resources-1plus1/ja/
- https://debbyyuan0715.github.io/free-resources-1plus1/pt-BR/

Nama alat dan sumber tetap dalam bentuk aslinya.

## Buka secara lokal

Ini situs statis. Buka `index.html` di browser, atau jalankan folder ini:

```bash
python3 -m http.server 8765
```

Lalu kunjungi `http://127.0.0.1:8765/`.

## Bangun ulang

Data sumber ada di `data/resources.json`. Setelah mengubahnya, bangun ulang HTML:

```bash
python3 build.py
```

Untuk menambah pasangan harian:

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

Opsi `--theme-id`, `--theme-ja`, `--theme-pt`, `--main-id`, `--main-ja`, `--main-pt`, `--gem-id`, `--gem-ja`, dan `--gem-pt` menyimpan catatan bahasa lain. Jika dikosongkan, bahasa Inggris dipakai sampai terjemahan ditambahkan.

GitHub Pages menyajikan akar repositori. `.nojekyll` menjaga berkas statis tetap apa adanya.
