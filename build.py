#!/usr/bin/env python3
"""Generate the multilingual static site from data/resources.json.

Writes index.html (zh-Hant default), per-language copies, sitemap.xml and robots.txt.
Pure Python standard library. Safe to re-run.
"""
from __future__ import annotations

import html
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "resources.json"
SITE_URL = "https://debbyyuan0715.github.io/free-resources-1plus1/"

LANGS = ("zh-Hant", "en", "id", "ja", "pt-BR")
DEFAULT_LANG = "zh-Hant"
LANG_ATTR = {
    "zh-Hant": "data-zh",
    "en": "data-en",
    "id": "data-id",
    "ja": "data-ja",
    "pt-BR": "data-pt-br",
}
LANG_HTML = {
    "zh-Hant": "zh-Hant",
    "en": "en",
    "id": "id",
    "ja": "ja",
    "pt-BR": "pt-BR",
}
LANG_OG = {
    "zh-Hant": "zh_TW",
    "en": "en_US",
    "id": "id_ID",
    "ja": "ja_JP",
    "pt-BR": "pt_BR",
}
LANG_PATH = {
    "zh-Hant": "",
    "en": "en/",
    "id": "id/",
    "ja": "ja/",
    "pt-BR": "pt-BR/",
}
LANG_NATIVE = {
    "zh-Hant": "繁體中文",
    "en": "English",
    "id": "Bahasa Indonesia",
    "ja": "日本語",
    "pt-BR": "Português (Brasil)",
}

CATEGORY_LABELS = {
    "learning": {
        "zh-Hant": "學習",
        "en": "Learning",
        "id": "Belajar",
        "ja": "学習",
        "pt-BR": "Aprendizado",
    },
    "books": {
        "zh-Hant": "書籍",
        "en": "Books",
        "id": "Buku",
        "ja": "書籍",
        "pt-BR": "Livros",
    },
    "tools": {
        "zh-Hant": "工具",
        "en": "Tools",
        "id": "Alat",
        "ja": "ツール",
        "pt-BR": "Ferramentas",
    },
    "design": {
        "zh-Hant": "設計",
        "en": "Design",
        "id": "Desain",
        "ja": "デザイン",
        "pt-BR": "Design",
    },
    "privacy": {
        "zh-Hant": "隱私",
        "en": "Privacy",
        "id": "Privasi",
        "ja": "プライバシー",
        "pt-BR": "Privacidade",
    },
    "data": {
        "zh-Hant": "數據",
        "en": "Data",
        "id": "Data",
        "ja": "データ",
        "pt-BR": "Dados",
    },
    "finance": {
        "zh-Hant": "理財",
        "en": "Finance",
        "id": "Keuangan",
        "ja": "マネー",
        "pt-BR": "Finanças",
    },
    "ai": {
        "zh-Hant": "AI",
        "en": "AI",
        "id": "AI",
        "ja": "AI",
        "pt-BR": "IA",
    },
}

TIER_LABELS = {
    "mainstream": {
        "zh-Hant": "主流必收",
        "en": "Mainstream",
        "id": "Pilihan utama",
        "ja": "定番",
        "pt-BR": "Principal",
    },
    "gem": {
        "zh-Hant": "非主流寶藏",
        "en": "Hidden Gem",
        "id": "Permata tersembunyi",
        "ja": "隠れた名品",
        "pt-BR": "Joia escondida",
    },
}

UI = {
    "title": {
        "zh-Hant": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab)",
        "en": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab)",
        "id": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab)",
        "ja": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab)",
        "pt-BR": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab)",
    },
    "description": {
        "zh-Hant": "蹭錢研究所 @gaoqianlab 的主流＋非主流免費公共資源 1+1。每日精選組合與完整免費資源庫，可用選單切換五種語言。",
        "en": "Mainstream and hidden-gem free public resources from 蹭錢研究所 (@gaoqianlab). Daily 1+1 pairs and a full free directory, switchable in five languages.",
        "id": "Sumber publik gratis arus utama dan permata tersembunyi dari 蹭錢研究所 (@gaoqianlab). Pasangan 1+1 harian dan direktori lengkap, bisa diganti dalam lima bahasa.",
        "ja": "蹭錢研究所（@gaoqianlab）による定番と隠れた名品の無料公共リソース1+1。毎日の組み合わせと一覧を、5言語で切り替えられます。",
        "pt-BR": "Recursos públicos gratuitos principais e joias escondidas de 蹭錢研究所 (@gaoqianlab). Duplas 1+1 do dia e um diretório completo, em cinco idiomas.",
    },
    "lang_label": {
        "zh-Hant": "語言",
        "en": "Language",
        "id": "Bahasa",
        "ja": "言語",
        "pt-BR": "Idioma",
    },
    "eyebrow": {
        "zh-Hant": "主流＋非主流 · 免費公共資源",
        "en": "Mainstream + Hidden Gem · Free public resources",
        "id": "Arus utama + Permata tersembunyi · Sumber publik gratis",
        "ja": "定番＋隠れた名品 · 無料の公共リソース",
        "pt-BR": "Principais + Joias escondidas · Recursos públicos gratuitos",
    },
    "h1": {
        "zh-Hant": "每日 1+1 免費資源庫",
        "en": "Daily 1+1 Free Resources",
        "id": "Sumber Gratis 1+1 Harian",
        "ja": "毎日の 1+1 無料リソース",
        "pt-BR": "Recursos gratuitos 1+1 do dia",
    },
    "lead": {
        "zh-Hant": "每一組都是 1 個主流必收，加上 1 個非主流寶藏。可用語言選單切換語言，選擇會記在這台裝置上。",
        "en": "Each pair is 1 mainstream pick plus 1 hidden gem. Use the language menu to switch languages; your choice stays on this device.",
        "id": "Setiap pasangan berisi 1 pilihan utama plus 1 permata tersembunyi. Gunakan menu bahasa untuk berganti bahasa; pilihan Anda tersimpan di perangkat ini.",
        "ja": "各セットは定番の必携1つと、隠れた名品1つです。言語メニューで切り替えられ、選択はこの端末に保存されます。",
        "pt-BR": "Cada dupla traz 1 escolha principal e 1 joia escondida. Use o menu de idioma para trocar o idioma; a escolha fica salva neste aparelho.",
    },
    "pairs_title": {
        "zh-Hant": "每日 1+1 精選組合",
        "en": "Daily 1+1 Pairs",
        "id": "Pasangan 1+1 Harian",
        "ja": "毎日の 1+1 セレクション",
        "pt-BR": "Duplas 1+1 do dia",
    },
    "pairs_note": {
        "zh-Hant": "最新的組合排在最前面。每組包含一個主流必收與一個非主流寶藏。",
        "en": "Newest pairs come first. Each pair has one mainstream pick and one hidden gem.",
        "id": "Pasangan terbaru tampil lebih dulu. Setiap pasangan punya satu pilihan utama dan satu permata tersembunyi.",
        "ja": "新しいセットが上に並びます。各セットには定番の必携と隠れた名品が1つずつあります。",
        "pt-BR": "As duplas mais novas aparecem primeiro. Cada dupla tem uma escolha principal e uma joia escondida.",
    },
    "no_pairs": {
        "zh-Hant": "尚無 1+1 組合。",
        "en": "No 1+1 pairs yet.",
        "id": "Belum ada pasangan 1+1.",
        "ja": "まだ 1+1 セットはありません。",
        "pt-BR": "Ainda não há duplas 1+1.",
    },
    "dir_title": {
        "zh-Hant": "全部免費資源庫",
        "en": "Full Free Directory",
        "id": "Direktori Lengkap Sumber Gratis",
        "ja": "無料リソース一覧",
        "pt-BR": "Diretório completo de recursos gratuitos",
    },
    "dir_note": {
        "zh-Hant": "可用分類或搜尋快速找到想要的免費資源。",
        "en": "Filter by type or search to find a free resource.",
        "id": "Saring menurut jenis atau cari untuk menemukan sumber gratis.",
        "ja": "分類や検索で、欲しい無料リソースをすぐに見つけられます。",
        "pt-BR": "Filtre por tipo ou pesquise para encontrar um recurso gratuito.",
    },
    "all": {
        "zh-Hant": "全部",
        "en": "All",
        "id": "Semua",
        "ja": "すべて",
        "pt-BR": "Todos",
    },
    "all_categories": {
        "zh-Hant": "全部類別",
        "en": "All categories",
        "id": "Semua kategori",
        "ja": "すべての分類",
        "pt-BR": "Todas as categorias",
    },
    "search": {
        "zh-Hant": "搜尋",
        "en": "Search",
        "id": "Cari",
        "ja": "検索",
        "pt-BR": "Pesquisar",
    },
    "search_placeholder": {
        "zh-Hant": "搜尋名稱、說明或網址",
        "en": "Search name, description, or URL",
        "id": "Cari nama, deskripsi, atau URL",
        "ja": "名前、説明、URL で検索",
        "pt-BR": "Pesquisar nome, descrição ou URL",
    },
    "empty": {
        "zh-Hant": "沒有符合的資源。",
        "en": "No matching resources.",
        "id": "Tidak ada sumber yang cocok.",
        "ja": "一致するリソースはありません。",
        "pt-BR": "Nenhum recurso correspondente.",
    },
    "copy": {
        "zh-Hant": "複製分享文案",
        "en": "Copy Share Text",
        "id": "Salin teks bagikan",
        "ja": "共有文をコピー",
        "pt-BR": "Copiar texto para compartilhar",
    },
    "copied": {
        "zh-Hant": "已複製",
        "en": "Copied",
        "id": "Tersalin",
        "ja": "コピーしました",
        "pt-BR": "Copiado",
    },
    "footer": {
        "zh-Hant": "蹭錢研究所 · Free 1+1 Picks（@gaoqianlab）。連結前往第三方網站，使用條件以各站說明為準。",
        "en": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab). Links go to third-party sites. Check each site for its own terms.",
        "id": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab). Tautan menuju situs pihak ketiga. Syarat penggunaan mengikuti masing-masing situs.",
        "ja": "蹭錢研究所 · Free 1+1 Picks（@gaoqianlab）。リンク先は第三者のサイトです。利用条件は各サイトの案内に従ってください。",
        "pt-BR": "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab). Os links levam a sites de terceiros. Confira os termos de cada site.",
    },
    "tier_group": {
        "zh-Hant": "類型",
        "en": "Tier",
        "id": "Jenis",
        "ja": "種類",
        "pt-BR": "Tipo",
    },
    "category_group": {
        "zh-Hant": "類別",
        "en": "Category",
        "id": "Kategori",
        "ja": "分類",
        "pt-BR": "Categoria",
    },
}


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def norm_url(url: str) -> str:
    return url.strip().rstrip("/").lower()


def fill_langs(mapping: dict[str, str], fallback: str) -> dict[str, str]:
    out = {}
    for lang in LANGS:
        value = (mapping.get(lang) or "").strip()
        out[lang] = value or fallback
    return out


def resource_descs(item: dict) -> dict[str, str]:
    return fill_langs(
        {
            "zh-Hant": item.get("desc_zh") or "",
            "en": item.get("desc_en") or "",
            "id": item.get("desc_id") or "",
            "ja": item.get("desc_ja") or "",
            "pt-BR": item.get("desc_pt") or "",
        },
        item.get("desc_en") or item.get("desc_zh") or "",
    )


def resource_names(item: dict) -> dict[str, str]:
    zh = item["name"]
    en = item.get("name_en") or zh
    return {
        "zh-Hant": zh,
        "en": en,
        "id": en,
        "ja": en,
        "pt-BR": en,
    }


def pair_themes(pair: dict) -> dict[str, str]:
    return fill_langs(
        {
            "zh-Hant": pair.get("theme_zh") or "",
            "en": pair.get("theme_en") or "",
            "id": pair.get("theme_id") or "",
            "ja": pair.get("theme_ja") or "",
            "pt-BR": pair.get("theme_pt") or "",
        },
        pair.get("theme_en") or pair.get("theme_zh") or "",
    )


def cat_label(category: str) -> dict[str, str]:
    labels = CATEGORY_LABELS.get(category)
    if labels:
        return labels
    return {lang: category for lang in LANGS}


def lang_url(lang: str) -> str:
    return SITE_URL + LANG_PATH[lang]


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    resources = data.get("resources") or []
    pairs = data.get("pairs") or []
    seen = set()
    for item in resources:
        key = norm_url(item["url"])
        if key in seen:
            raise SystemExit(f"duplicate url in resources.json: {item['url']}")
        seen.add(key)
        if item.get("tier") not in ("mainstream", "gem"):
            raise SystemExit(f"bad tier for {item.get('id')}: {item.get('tier')}")
        for field in ("id", "name", "url", "category", "desc_zh", "desc_en", "added_date"):
            if not item.get(field):
                raise SystemExit(f"missing {field} on {item.get('id')}")
        if not str(item["url"]).startswith("https://") and not str(item["url"]).startswith("http://"):
            raise SystemExit(f"bad url: {item['url']}")
    by_id = {item["id"]: item for item in resources}
    for pair in pairs:
        if pair.get("mainstream_id") not in by_id or pair.get("gem_id") not in by_id:
            raise SystemExit(f"pair {pair.get('id')} points at a missing resource")
    return data


def i18n_attrs(texts: dict[str, str]) -> str:
    return " ".join(f'{LANG_ATTR[lang]}="{esc(texts[lang])}"' for lang in LANGS)


def i18n_tag(tag: str, texts: dict[str, str], default_lang: str, extra: str = "") -> str:
    return f"<{tag}{extra} {i18n_attrs(texts)}>{esc(texts[default_lang])}</{tag}>"


def stats_texts(n_pairs: int, n: int, n_main: int, n_gem: int) -> list[dict[str, str]]:
    pair_en = "pair" if n_pairs == 1 else "pairs"
    pair_id = "pasangan"
    pair_ja = "セット"
    pair_pt = "dupla" if n_pairs == 1 else "duplas"
    return [
        {
            "zh-Hant": f"{n_pairs} 組每日 1+1",
            "en": f"{n_pairs} daily 1+1 {pair_en}",
            "id": f"{n_pairs} {pair_id} 1+1 harian",
            "ja": f"毎日の 1+1 が {n_pairs} {pair_ja}",
            "pt-BR": f"{n_pairs} {pair_pt} 1+1 do dia",
        },
        {
            "zh-Hant": f"{n} 個已驗證資源",
            "en": f"{n} verified resources",
            "id": f"{n} sumber terverifikasi",
            "ja": f"確認済みリソース {n} 件",
            "pt-BR": f"{n} recursos verificados",
        },
        {
            "zh-Hant": f"{n_main} 個主流必收",
            "en": f"{n_main} mainstream",
            "id": f"{n_main} pilihan utama",
            "ja": f"定番 {n_main} 件",
            "pt-BR": f"{n_main} principais",
        },
        {
            "zh-Hant": f"{n_gem} 個非主流寶藏",
            "en": f"{n_gem} hidden gems",
            "id": f"{n_gem} permata tersembunyi",
            "ja": f"隠れた名品 {n_gem} 件",
            "pt-BR": f"{n_gem} joias escondidas",
        },
    ]


def pair_kicker(label: str) -> dict[str, str]:
    return {
        "zh-Hant": f"第 {label} 組",
        "en": f"Pair {label}",
        "id": f"Pasangan {label}",
        "ja": f"第 {label} セット",
        "pt-BR": f"Dupla {label}",
    }


def result_count_text(shown: int, lang: str) -> str:
    if lang == "en":
        return f"{shown} resource" if shown == 1 else f"{shown} resources"
    if lang == "id":
        return f"Menampilkan {shown} sumber"
    if lang == "ja":
        return f"{shown} 件のリソースを表示"
    if lang == "pt-BR":
        return f"Mostrando {shown} recursos"
    return f"顯示 {shown} 筆資源"


def resource_card(item: dict, default_lang: str) -> str:
    tier = item["tier"]
    names = resource_names(item)
    descs = resource_descs(item)
    cats = cat_label(item["category"])
    tiers = TIER_LABELS[tier]
    search = " ".join(
        [
            item["name"],
            item.get("name_en") or "",
            item["url"],
            *descs.values(),
            item["category"],
            *cats.values(),
            *tiers.values(),
        ]
    ).lower()
    return f"""<article class="card res-card tier-{esc(tier)}" data-tier="{esc(tier)}" data-category="{esc(item['category'])}" data-search="{esc(search)}">
  <div class="card-top">
    <span class="badge badge-{esc(tier)}" {i18n_attrs(tiers)}>{esc(tiers[default_lang])}</span>
    <span class="cat" {i18n_attrs(cats)}>{esc(cats[default_lang])}</span>
  </div>
  <h3 class="card-title"><a href="{esc(item['url'])}" target="_blank" rel="noopener noreferrer" {i18n_attrs(names)}>{esc(names[default_lang])}</a></h3>
  <p class="card-desc" {i18n_attrs(descs)}>{esc(descs[default_lang])}</p>
  <p class="card-url"><a href="{esc(item['url'])}" target="_blank" rel="noopener noreferrer">{esc(item['url'])}</a></p>
</article>"""


def pair_side(item: dict, role: str, default_lang: str) -> str:
    names = resource_names(item)
    descs = resource_descs(item)
    tiers = TIER_LABELS[role]
    return f"""<article class="card pair-card tier-{esc(role)}">
  <span class="badge badge-{esc(role)}" {i18n_attrs(tiers)}>{esc(tiers[default_lang])}</span>
  <h3 class="card-title"><a href="{esc(item['url'])}" target="_blank" rel="noopener noreferrer" {i18n_attrs(names)}>{esc(names[default_lang])}</a></h3>
  <p class="card-desc" {i18n_attrs(descs)}>{esc(descs[default_lang])}</p>
  <p class="card-url"><a href="{esc(item['url'])}" target="_blank" rel="noopener noreferrer">{esc(item['url'])}</a></p>
</article>"""


def share_text(pair: dict, main: dict, gem: dict, lang: str) -> str:
    themes = pair_themes(pair)
    main_names = resource_names(main)
    gem_names = resource_names(gem)
    main_descs = resource_descs(main)
    gem_descs = resource_descs(gem)
    mainstream = TIER_LABELS["mainstream"][lang]
    gem_tier = TIER_LABELS["gem"][lang]
    brand = "蹭錢研究所 · Free 1+1 Picks (@gaoqianlab)"
    if lang == "zh-Hant":
        header = f"主流＋非主流免費資源 1+1｜{themes[lang]}"
        first = f"1. {mainstream} {main_names[lang]}"
        second = f"2. {gem_tier} {gem_names[lang]}"
    elif lang == "id":
        header = f"Sumber gratis 1+1: {themes[lang]}"
        first = f"1. {mainstream}: {main_names[lang]}"
        second = f"2. {gem_tier}: {gem_names[lang]}"
    elif lang == "ja":
        header = f"無料リソース 1+1｜{themes[lang]}"
        first = f"1. {mainstream} {main_names[lang]}"
        second = f"2. {gem_tier} {gem_names[lang]}"
    elif lang == "pt-BR":
        header = f"Recursos gratuitos 1+1: {themes[lang]}"
        first = f"1. {mainstream}: {main_names[lang]}"
        second = f"2. {gem_tier}: {gem_names[lang]}"
    else:
        header = f"Free 1+1: {themes[lang]}"
        first = f"1. Mainstream: {main_names[lang]}"
        second = f"2. Hidden gem: {gem_names[lang]}"
    return (
        f"{header}\n\n"
        f"{first}\n"
        f"{main_descs[lang]}\n"
        f"{main['url']}\n\n"
        f"{second}\n"
        f"{gem_descs[lang]}\n"
        f"{gem['url']}\n\n"
        f"{brand}"
    )


def share_attrs(pair: dict, main: dict, gem: dict) -> str:
    mapping = {
        "zh-Hant": "data-share-zh",
        "en": "data-share-en",
        "id": "data-share-id",
        "ja": "data-share-ja",
        "pt-BR": "data-share-pt-br",
    }
    return " ".join(
        f'{mapping[lang]}="{esc(share_text(pair, main, gem, lang))}"' for lang in LANGS
    )


def pair_block(pair: dict, by_id: dict, index_from_newest: int, default_lang: str) -> str:
    main = by_id[pair["mainstream_id"]]
    gem = by_id[pair["gem_id"]]
    number = int(pair.get("number") or index_from_newest)
    label = f"{number:02d}"
    themes = pair_themes(pair)
    kicker = pair_kicker(label)
    return f"""<section class="pair" aria-labelledby="pair-{esc(pair['id'])}">
  <div class="pair-head">
    <div>
      <p class="pair-kicker"><span {i18n_attrs(kicker)}>{esc(kicker[default_lang])}</span> · <time datetime="{esc(pair['date'])}">{esc(pair['date'])}</time></p>
      <h3 id="pair-{esc(pair['id'])}" class="pair-theme" {i18n_attrs(themes)}>{esc(themes[default_lang])}</h3>
    </div>
    <button type="button" class="copy-btn" {share_attrs(pair, main, gem)} {i18n_attrs(UI['copy'])}>{esc(UI['copy'][default_lang])}</button>
  </div>
  <div class="pair-grid">
    {pair_side(main, "mainstream", default_lang)}
    {pair_side(gem, "gem", default_lang)}
  </div>
</section>"""


def category_pills(resources: list[dict], default_lang: str) -> str:
    order = ["learning", "books", "tools", "design", "privacy", "data", "finance", "ai"]
    present = []
    for cat in order:
        if any(item["category"] == cat for item in resources):
            present.append(cat)
    for item in resources:
        if item["category"] not in present:
            present.append(item["category"])
    pills = [
        f'<button type="button" class="pill is-on" data-category="all" {i18n_attrs(UI["all_categories"])} aria-pressed="true">{esc(UI["all_categories"][default_lang])}</button>'
    ]
    for cat in present:
        labels = cat_label(cat)
        pills.append(
            f'<button type="button" class="pill" data-category="{esc(cat)}" {i18n_attrs(labels)} aria-pressed="false">{esc(labels[default_lang])}</button>'
        )
    return "\n      ".join(pills)


def json_ld(resources: list[dict], default_lang: str) -> str:
    items = []
    for i, item in enumerate(resources, start=1):
        names = resource_names(item)
        descs = resource_descs(item)
        items.append(
            {
                "@type": "ListItem",
                "position": i,
                "url": item["url"],
                "name": names[default_lang],
                "description": descs[default_lang],
            }
        )
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": "蹭錢研究所 · Free 1+1 Picks",
                "alternateName": "Free 1+1 Picks @gaoqianlab",
                "url": SITE_URL,
                "inLanguage": list(LANGS),
                "description": UI["description"]["en"],
                "publisher": {
                    "@type": "Organization",
                    "name": "蹭錢研究所",
                    "alternateName": "@gaoqianlab",
                },
            },
            {
                "@type": "ItemList",
                "name": UI["dir_title"][default_lang],
                "numberOfItems": len(resources),
                "itemListElement": items,
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2).replace("<", "\\u003c")


def hreflang_links() -> str:
    lines = [
        f'  <link rel="alternate" hreflang="{esc(lang)}" href="{esc(lang_url(lang))}">'
        for lang in LANGS
    ]
    lines.append(f'  <link rel="alternate" hreflang="x-default" href="{esc(SITE_URL)}">')
    return "\n".join(lines)


def og_locale_tags(default_lang: str) -> str:
    lines = [f'  <meta property="og:locale" content="{esc(LANG_OG[default_lang])}">']
    for lang in LANGS:
        if lang == default_lang:
            continue
        lines.append(
            f'  <meta property="og:locale:alternate" content="{esc(LANG_OG[lang])}">'
        )
    return "\n".join(lines)


def lang_options(default_lang: str) -> str:
    options = []
    for lang in LANGS:
        selected = " selected" if lang == default_lang else ""
        options.append(
            f'<option value="{esc(lang)}"{selected}>{esc(LANG_NATIVE[lang])}</option>'
        )
    return "\n        ".join(options)


CSS = r"""
:root {
  --bg: #F8FAFC;
  --card: #FFFFFF;
  --line: #CBD5E1;
  --ink: #0F172A;
  --muted: #334155;
  --cobalt: #2563EB;
  --cobalt-soft: #EFF6FF;
  --ink-soft: #F1F5F9;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: "Noto Sans TC", "Noto Sans JP", "Noto Sans CJK TC", "Noto Sans CJK JP", "PingFang TC", "Hiragino Sans", "Yu Gothic", "Microsoft JhengHei", system-ui, sans-serif;
  line-height: 1.6;
  font-size: 16px;
}
a { color: var(--cobalt); }
a:focus-visible, button:focus-visible, input:focus-visible, select:focus-visible {
  outline: 3px solid #93C5FD;
  outline-offset: 2px;
}
.wrap { width: min(1120px, calc(100% - 32px)); margin: 0 auto; }
.topbar {
  position: sticky;
  top: 0;
  z-index: 5;
  background: rgba(248, 250, 252, 0.96);
  border-bottom: 1px solid var(--line);
  backdrop-filter: blur(8px);
}
.topbar-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 14px 0;
}
.brand { margin: 0; font-size: 1.05rem; font-weight: 750; letter-spacing: 0.01em; }
.brand span { display: block; color: var(--muted); font-size: 0.86rem; font-weight: 600; }
.lang-wrap { display: flex; align-items: center; gap: 8px; }
.lang-select {
  border: 1px solid var(--ink);
  background: var(--card);
  color: var(--ink);
  border-radius: 999px;
  padding: 8px 36px 8px 14px;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
  max-width: min(18rem, 62vw);
}
.hero { padding: 36px 0 8px; }
.eyebrow {
  margin: 0 0 8px;
  color: var(--cobalt);
  font-weight: 750;
  letter-spacing: 0.04em;
  font-size: 0.92rem;
}
h1 { margin: 0 0 12px; font-size: clamp(1.8rem, 4vw, 2.7rem); line-height: 1.2; letter-spacing: -0.02em; }
.lead { margin: 0; max-width: 46rem; color: var(--muted); font-size: 1.05rem; }
.stats { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px; }
.stat {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 999px;
  padding: 6px 12px;
  font-weight: 650;
  font-size: 0.92rem;
}
section.block { padding: 28px 0 8px; }
h2 { margin: 0 0 6px; font-size: 1.45rem; }
.section-note { margin: 0 0 16px; color: var(--muted); }
.pair {
  background: transparent;
  margin: 0 0 22px;
}
.pair-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 12px;
  margin-bottom: 12px;
}
.pair-kicker { margin: 0; color: var(--muted); font-weight: 700; font-size: 0.92rem; }
.pair-theme { margin: 2px 0 0; font-size: 1.25rem; }
.copy-btn {
  border: 1px solid var(--cobalt);
  background: var(--cobalt);
  color: #fff;
  border-radius: 10px;
  padding: 8px 12px;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
}
.copy-btn.is-done { background: #0F172A; border-color: #0F172A; }
.pair-grid, .res-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 14px;
}
.card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 18px 18px 16px;
  min-width: 0;
}
.pair-card.tier-mainstream { border-top: 4px solid var(--ink); }
.pair-card.tier-gem { border-top: 4px solid var(--cobalt); }
.card-top { display: flex; justify-content: space-between; gap: 8px; align-items: center; margin-bottom: 10px; }
.badge {
  display: inline-block;
  border-radius: 999px;
  padding: 3px 10px;
  font-size: 0.82rem;
  font-weight: 750;
  border: 1px solid var(--line);
}
.badge-mainstream { background: var(--ink); color: #fff; border-color: var(--ink); }
.badge-gem { background: var(--cobalt-soft); color: var(--cobalt); border-color: #BFDBFE; }
.cat { color: var(--muted); font-size: 0.86rem; font-weight: 650; }
.card-title { margin: 8px 0 8px; font-size: 1.15rem; line-height: 1.35; }
.card-title a { color: var(--ink); text-decoration: none; }
.card-title a:hover { text-decoration: underline; }
.card-desc { margin: 0 0 12px; color: var(--ink); }
.card-url { margin: 0; font-size: 0.92rem; overflow-wrap: anywhere; }
.card-url a { color: var(--cobalt); }
.filters { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 10px; }
.pill {
  border: 1px solid var(--line);
  background: var(--card);
  color: var(--ink);
  border-radius: 999px;
  padding: 7px 12px;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
}
.pill.is-on { background: var(--ink); color: #fff; border-color: var(--ink); }
.pill.gem-pill.is-on { background: var(--cobalt); border-color: var(--cobalt); }
.search-label { display: block; font-weight: 700; margin: 8px 0 6px; }
.search {
  width: 100%;
  border: 1px solid var(--line);
  background: var(--card);
  color: var(--ink);
  border-radius: 12px;
  padding: 12px 14px;
  font: inherit;
  margin-bottom: 8px;
}
.result-count { margin: 0 0 14px; color: var(--muted); font-weight: 650; }
.empty { display: none; padding: 18px; border: 1px dashed var(--line); border-radius: 12px; background: var(--card); }
.footer {
  margin-top: 28px;
  padding: 22px 0 36px;
  border-top: 1px solid var(--line);
  color: var(--muted);
  font-size: 0.95rem;
}
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  border: 0;
}
@media (min-width: 760px) {
  .pair-grid { grid-template-columns: 1fr 1fr; }
  .res-grid { grid-template-columns: 1fr 1fr; }
}
@media (min-width: 1040px) {
  .res-grid { grid-template-columns: 1fr 1fr 1fr; }
}
@media (max-width: 560px) {
  .pair-head { align-items: stretch; flex-direction: column; }
  .copy-btn { width: 100%; }
  .brand { font-size: 0.98rem; }
  .topbar-inner { align-items: stretch; flex-direction: column; }
  .lang-wrap { width: 100%; }
  .lang-select { max-width: none; width: 100%; }
}
"""

JS = r"""
(function () {
  var KEY = "fr11-lang";
  var LANGS = ["zh-Hant", "en", "id", "ja", "pt-BR"];
  var ATTR = {
    "zh-Hant": "data-zh",
    "en": "data-en",
    "id": "data-id",
    "ja": "data-ja",
    "pt-BR": "data-pt-br"
  };
  var SHARE = {
    "zh-Hant": "data-share-zh",
    "en": "data-share-en",
    "id": "data-share-id",
    "ja": "data-share-ja",
    "pt-BR": "data-share-pt-br"
  };
  var HTML_LANG = {
    "zh-Hant": "zh-Hant",
    "en": "en",
    "id": "id",
    "ja": "ja",
    "pt-BR": "pt-BR"
  };
  var PLACEHOLDER = {
    "zh-Hant": "data-placeholder-zh",
    "en": "data-placeholder-en",
    "id": "data-placeholder-id",
    "ja": "data-placeholder-ja",
    "pt-BR": "data-placeholder-pt-br"
  };
  var COPIED = {
    "zh-Hant": "已複製",
    "en": "Copied",
    "id": "Tersalin",
    "ja": "コピーしました",
    "pt-BR": "Copiado"
  };

  function normalize(value) {
    if (!value) return "";
    var raw = String(value).trim();
    if (!raw) return "";
    var lower = raw.toLowerCase().replace(/_/g, "-");
    if (lower === "zh" || lower === "zh-hant" || lower.indexOf("zh-hant") === 0 || lower === "zh-tw" || lower === "zh-hk" || lower === "zh-mo" || lower.indexOf("zh-tw") === 0 || lower.indexOf("zh-hk") === 0) return "zh-Hant";
    if (lower.indexOf("zh") === 0) return "zh-Hant";
    if (lower === "en" || lower.indexOf("en-") === 0) return "en";
    if (lower === "id" || lower.indexOf("id-") === 0 || lower === "in" || lower.indexOf("in-") === 0) return "id";
    if (lower === "ja" || lower.indexOf("ja-") === 0) return "ja";
    if (lower === "pt" || lower.indexOf("pt-") === 0) return "pt-BR";
    if (LANGS.indexOf(raw) !== -1) return raw;
    return "";
  }

  function queryLang() {
    try {
      return normalize(new URLSearchParams(location.search).get("lang"));
    } catch (e) {
      return "";
    }
  }

  function pathLang() {
    var parts = (location.pathname || "").split("/").filter(Boolean);
    var last = parts.length ? parts[parts.length - 1] : "";
    if (last === "index.html" && parts.length > 1) last = parts[parts.length - 2];
    if (last === "en" || last === "id" || last === "ja" || last === "pt-BR" || last === "zh-Hant") {
      return normalize(last);
    }
    return "";
  }

  function siteBasePath() {
    var path = location.pathname || "/";
    var parts = path.split("/");
    if (parts.length && parts[parts.length - 1] === "") parts.pop();
    var last = parts.length ? parts[parts.length - 1] : "";
    if (last === "index.html") {
      parts.pop();
      last = parts.length ? parts[parts.length - 1] : "";
    }
    if (last === "en" || last === "id" || last === "ja" || last === "pt-BR" || last === "zh-Hant") {
      parts.pop();
    }
    var base = parts.join("/");
    if (!base) base = "/";
    if (base.charAt(base.length - 1) !== "/") base += "/";
    return base;
  }

  function languageHref(next) {
    var base = siteBasePath();
    if (next === "zh-Hant") return base;
    return base + next + "/";
  }

  function storedLang() {
    try {
      return normalize(localStorage.getItem(KEY));
    } catch (e) {
      return "";
    }
  }

  function browserLang() {
    var list = [];
    try {
      if (navigator.languages && navigator.languages.length) {
        list = Array.prototype.slice.call(navigator.languages);
      } else if (navigator.language) {
        list = [navigator.language];
      }
    } catch (e) {}
    for (var i = 0; i < list.length; i += 1) {
      var matched = normalize(list[i]);
      if (matched) return matched;
    }
    return "";
  }

  function detectLang() {
    return queryLang() || pathLang() || storedLang() || browserLang() || "zh-Hant";
  }

  var lang = detectLang();
  var tier = "all";
  var category = "all";

  function textFor(el) {
    return el.getAttribute(ATTR[lang]) || el.getAttribute("data-zh") || el.textContent;
  }

  function applyLang(next, persist) {
    lang = normalize(next) || "zh-Hant";
    document.documentElement.lang = HTML_LANG[lang];
    document.querySelectorAll("[data-zh]").forEach(function (el) {
      if (el.classList.contains("copy-btn") && el.classList.contains("is-done")) return;
      var value = textFor(el);
      if (value) el.textContent = value;
    });
    var title = document.getElementById("doc-title");
    if (title) document.title = textFor(title);
    var meta = document.getElementById("meta-description");
    if (meta) meta.setAttribute("content", textFor(meta));
    var ogTitle = document.getElementById("og-title");
    if (ogTitle) ogTitle.setAttribute("content", document.title);
    var ogDesc = document.getElementById("og-description");
    if (ogDesc && meta) ogDesc.setAttribute("content", meta.getAttribute("content"));
    var twTitle = document.getElementById("tw-title");
    if (twTitle) twTitle.setAttribute("content", document.title);
    var twDesc = document.getElementById("tw-description");
    if (twDesc && meta) twDesc.setAttribute("content", meta.getAttribute("content"));
    var select = document.getElementById("lang-select");
    if (select) select.value = lang;
    var search = document.getElementById("search");
    if (search) {
      search.placeholder = search.getAttribute(PLACEHOLDER[lang]) || search.getAttribute("data-placeholder-zh") || "";
    }
    document.querySelectorAll("[data-aria-zh]").forEach(function (el) {
      var key = lang === "zh-Hant" ? "data-aria-zh" : "data-aria-" + (lang === "pt-BR" ? "pt-br" : lang);
      var label = el.getAttribute(key) || el.getAttribute("data-aria-zh");
      if (label) el.setAttribute("aria-label", label);
    });
    if (persist) {
      try { localStorage.setItem(KEY, lang); } catch (e) {}
      try {
        if (location.protocol !== "file:") {
          history.replaceState(null, "", languageHref(lang) + location.hash);
        }
      } catch (e) {}
    }
    updateCount();
  }

  function countText(shown) {
    if (lang === "en") return shown + (shown === 1 ? " resource" : " resources");
    if (lang === "id") return "Menampilkan " + shown + " sumber";
    if (lang === "ja") return shown + " 件のリソースを表示";
    if (lang === "pt-BR") return shown === 1 ? "Mostrando 1 recurso" : "Mostrando " + shown + " recursos";
    return "顯示 " + shown + " 筆資源";
  }

  function updateCount() {
    var cards = Array.prototype.slice.call(document.querySelectorAll(".res-card"));
    var q = (document.getElementById("search").value || "").trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var okTier = tier === "all" || card.getAttribute("data-tier") === tier;
      var okCat = category === "all" || card.getAttribute("data-category") === category;
      var okQ = !q || (card.getAttribute("data-search") || "").indexOf(q) !== -1;
      var show = okTier && okCat && okQ;
      card.hidden = !show;
      if (show) shown += 1;
    });
    var count = document.getElementById("result-count");
    if (count) count.textContent = countText(shown);
    var empty = document.getElementById("empty");
    if (empty) empty.style.display = shown ? "none" : "block";
  }

  function setPressed(group, attr, value) {
    document.querySelectorAll(group).forEach(function (btn) {
      var on = btn.getAttribute(attr) === value;
      btn.classList.toggle("is-on", on);
      btn.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  document.getElementById("lang-select").addEventListener("change", function (event) {
    applyLang(event.target.value, true);
  });

  document.querySelectorAll("[data-tier-filter]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      tier = btn.getAttribute("data-tier-filter");
      setPressed("[data-tier-filter]", "data-tier-filter", tier);
      updateCount();
    });
  });

  document.querySelectorAll("[data-category]").forEach(function (btn) {
    if (!btn.classList.contains("pill")) return;
    btn.addEventListener("click", function () {
      category = btn.getAttribute("data-category");
      setPressed(".pill[data-category]", "data-category", category);
      updateCount();
    });
  });

  document.getElementById("search").addEventListener("input", updateCount);

  document.querySelectorAll(".copy-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var text = btn.getAttribute(SHARE[lang]) || btn.getAttribute("data-share-zh") || "";
      function done() {
        btn.classList.add("is-done");
        btn.textContent = COPIED[lang];
        setTimeout(function () {
          btn.classList.remove("is-done");
          btn.textContent = textFor(btn);
        }, 1600);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done).catch(function () { fallback(text, done); });
      } else {
        fallback(text, done);
      }
    });
  });

  function fallback(text, done) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.left = "-9999px";
    document.body.appendChild(area);
    area.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(area);
    done();
  }

  applyLang(lang, false);
  try { localStorage.setItem(KEY, lang); } catch (e) {}
})();
"""


def placeholder_attrs() -> str:
    mapping = {
        "zh-Hant": "data-placeholder-zh",
        "en": "data-placeholder-en",
        "id": "data-placeholder-id",
        "ja": "data-placeholder-ja",
        "pt-BR": "data-placeholder-pt-br",
    }
    return " ".join(
        f'{mapping[lang]}="{esc(UI["search_placeholder"][lang])}"' for lang in LANGS
    )


def aria_attrs(texts: dict[str, str]) -> str:
    mapping = {
        "zh-Hant": "data-aria-zh",
        "en": "data-aria-en",
        "id": "data-aria-id",
        "ja": "data-aria-ja",
        "pt-BR": "data-aria-pt-br",
    }
    return " ".join(f'{mapping[lang]}="{esc(texts[lang])}"' for lang in LANGS)


def render(data: dict, default_lang: str = DEFAULT_LANG) -> str:
    resources = list(data["resources"])
    by_id = {item["id"]: item for item in resources}
    pairs = sorted(data.get("pairs") or [], key=lambda p: (p.get("date") or "", p.get("number") or 0), reverse=True)
    pair_html = "\n".join(pair_block(pair, by_id, i, default_lang) for i, pair in enumerate(pairs, start=1))
    if not pair_html:
        pair_html = i18n_tag("p", UI["no_pairs"], default_lang, ' class="section-note"')
    cards = "\n".join(resource_card(item, default_lang) for item in resources)
    n = len(resources)
    n_main = sum(1 for item in resources if item["tier"] == "mainstream")
    n_gem = sum(1 for item in resources if item["tier"] == "gem")
    n_pairs = len(pairs)
    title = UI["title"][default_lang]
    desc = UI["description"][default_lang]
    canonical = lang_url(default_lang)
    stats_html = "\n        ".join(
        i18n_tag("span", texts, default_lang, ' class="stat"')
        for texts in stats_texts(n_pairs, n, n_main, n_gem)
    )
    return f"""<!DOCTYPE html>
<html lang="{esc(LANG_HTML[default_lang])}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title id="doc-title" {i18n_attrs(UI["title"])}>{esc(title)}</title>
  <meta id="meta-description" name="description" content="{esc(desc)}" {i18n_attrs(UI["description"])}>
  <link rel="canonical" href="{esc(canonical)}">
{hreflang_links()}
  <meta property="og:type" content="website">
{og_locale_tags(default_lang)}
  <meta property="og:site_name" content="蹭錢研究所 · Free 1+1 Picks">
  <meta id="og-title" property="og:title" content="{esc(title)}">
  <meta id="og-description" property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta name="twitter:card" content="summary">
  <meta id="tw-title" name="twitter:title" content="{esc(title)}">
  <meta id="tw-description" name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:site" content="@gaoqianlab">
  <script type="application/ld+json">
{json_ld(resources, default_lang)}
  </script>
  <style>{CSS}</style>
</head>
<body>
  <header class="topbar">
    <div class="wrap topbar-inner">
      <p class="brand">蹭錢研究所 · Free 1+1 Picks<span>@gaoqianlab</span></p>
      <div class="lang-wrap">
        <label class="sr-only" for="lang-select" {i18n_attrs(UI["lang_label"])}>{esc(UI["lang_label"][default_lang])}</label>
        <select class="lang-select" id="lang-select" aria-label="{esc(UI["lang_label"][default_lang])}" {aria_attrs(UI["lang_label"])}>
        {lang_options(default_lang)}
        </select>
      </div>
    </div>
  </header>
  <main class="wrap">
    <section class="hero">
      {i18n_tag("p", UI["eyebrow"], default_lang, ' class="eyebrow"')}
      {i18n_tag("h1", UI["h1"], default_lang)}
      {i18n_tag("p", UI["lead"], default_lang, ' class="lead"')}
      <div class="stats">
        {stats_html}
      </div>
    </section>

    <section class="block" id="pairs" aria-labelledby="pairs-title">
      {i18n_tag("h2", UI["pairs_title"], default_lang, ' id="pairs-title"')}
      {i18n_tag("p", UI["pairs_note"], default_lang, ' class="section-note"')}
      {pair_html}
    </section>

    <section class="block" id="directory" aria-labelledby="dir-title">
      {i18n_tag("h2", UI["dir_title"], default_lang, ' id="dir-title"')}
      {i18n_tag("p", UI["dir_note"], default_lang, ' class="section-note"')}
      <div class="filters" role="group" aria-label="{esc(UI["tier_group"][default_lang])}" {aria_attrs(UI["tier_group"])}>
        <button type="button" class="pill is-on" data-tier-filter="all" {i18n_attrs(UI["all"])} aria-pressed="true">{esc(UI["all"][default_lang])}</button>
        <button type="button" class="pill" data-tier-filter="mainstream" {i18n_attrs(TIER_LABELS["mainstream"])} aria-pressed="false">{esc(TIER_LABELS["mainstream"][default_lang])}</button>
        <button type="button" class="pill gem-pill" data-tier-filter="gem" {i18n_attrs(TIER_LABELS["gem"])} aria-pressed="false">{esc(TIER_LABELS["gem"][default_lang])}</button>
      </div>
      <div class="filters" role="group" aria-label="{esc(UI["category_group"][default_lang])}" {aria_attrs(UI["category_group"])}>
      {category_pills(resources, default_lang)}
      </div>
      <label class="search-label" for="search" {i18n_attrs(UI["search"])}>{esc(UI["search"][default_lang])}</label>
      <input class="search" id="search" type="search" {placeholder_attrs()} placeholder="{esc(UI["search_placeholder"][default_lang])}" autocomplete="off">
      <p class="result-count" id="result-count">{esc(result_count_text(n, default_lang))}</p>
      <div class="res-grid" id="res-grid">
        {cards}
      </div>
      {i18n_tag("p", UI["empty"], default_lang, ' class="empty" id="empty"')}
    </section>
  </main>
  <footer class="footer">
    <div class="wrap">
      {i18n_tag("p", UI["footer"], default_lang)}
    </div>
  </footer>
  <script>{JS}</script>
</body>
</html>
"""


def write_sitemap(updated: str) -> None:
    urls = []
    for lang in LANGS:
        loc = lang_url(lang)
        links = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{esc(other)}" href="{esc(lang_url(other))}"/>'
            for other in LANGS
        )
        links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{esc(SITE_URL)}"/>'
        urls.append(
            f"""  <url>
    <loc>{esc(loc)}</loc>
    <lastmod>{esc(updated)}</lastmod>
    <changefreq>weekly</changefreq>
{links}
  </url>"""
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")


def write_robots() -> None:
    text = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}sitemap.xml
"""
    (ROOT / "robots.txt").write_text(text, encoding="utf-8")


def write_language_pages(data: dict) -> None:
    (ROOT / "index.html").write_text(render(data, "zh-Hant"), encoding="utf-8")
    for lang in LANGS:
        if lang == "zh-Hant":
            continue
        folder = ROOT / LANG_PATH[lang].rstrip("/")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(render(data, lang), encoding="utf-8")


def main() -> None:
    data = load()
    html_out = render(data, "zh-Hant")
    if "SusuJojo" in html_out:
        raise SystemExit("refusing to write page that mentions a disallowed account")
    write_language_pages(data)
    updated = data.get("site", {}).get("updated") or date.today().isoformat()
    write_sitemap(updated)
    write_robots()
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print(
        f"built multilingual site pairs={len(data.get('pairs') or [])} resources={len(data.get('resources') or [])}"
    )


if __name__ == "__main__":
    main()
