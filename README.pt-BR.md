# 蹭錢研究所 · Free 1+1 Picks

Languages: [English](README.md) | [繁體中文](README.zh-Hant.md) | [Bahasa Indonesia](README.id.md) | [日本語](README.ja.md) | [Português (Brasil)](README.pt-BR.md)

Diretório público de recursos gratuitos de 蹭錢研究所 (@gaoqianlab). Cada dupla do dia traz **1 escolha principal + 1 joia escondida**, além de um diretório completo com busca.

Site: https://debbyyuan0715.github.io/free-resources-1plus1/

## Idiomas

A interface do site e as notas dos recursos podem ser trocadas entre:

- English (`en`)
- Chinês tradicional (`zh-Hant`)
- Bahasa Indonesia (`id`)
- Japonês (`ja`)
- Português (Brasil) (`pt-BR`)

A página padrão está em chinês tradicional. Se o idioma do navegador coincidir com um dos cinco, esse idioma é usado. Caso contrário, o site volta ao chinês tradicional. A escolha fica salva no navegador deste aparelho.

URLs de cada idioma:

- https://debbyyuan0715.github.io/free-resources-1plus1/
- https://debbyyuan0715.github.io/free-resources-1plus1/en/
- https://debbyyuan0715.github.io/free-resources-1plus1/id/
- https://debbyyuan0715.github.io/free-resources-1plus1/ja/
- https://debbyyuan0715.github.io/free-resources-1plus1/pt-BR/

Os nomes de ferramentas e recursos permanecem no formato original.

## Abrir localmente

Este é um site estático. Abra `index.html` no navegador ou sirva a pasta:

```bash
python3 -m http.server 8765
```

Depois acesse `http://127.0.0.1:8765/`.

## Gerar de novo

Os dados ficam em `data/resources.json`. Depois de editá-los, gere o HTML outra vez:

```bash
python3 build.py
```

Para adicionar uma dupla do dia:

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

Os parâmetros opcionais `--theme-id`, `--theme-ja`, `--theme-pt`, `--main-id`, `--main-ja`, `--main-pt`, `--gem-id`, `--gem-ja` e `--gem-pt` gravam as notas nos outros idiomas. Se forem omitidos, o inglês é usado até a tradução ser incluída.

O GitHub Pages publica a raiz do repositório. O arquivo `.nojekyll` mantém os arquivos estáticos inalterados.
