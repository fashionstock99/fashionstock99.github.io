#!/usr/bin/env python3
"""Static site generator for the fashionstock99 looks site.

Reads looks.json and ad-code.html from the repo root and writes:
  index.html, looks/<slug>.html (one per look), boards/<slug>.html
(one per collection). Run:  python3 generate.py
"""
import html
import json
import os
from collections import OrderedDict
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE_URL = "https://fashionstock99.github.io/"
PINTEREST_URL = "https://www.pinterest.com/fashionstock99/"
SITE_NAME = "Beautiful Women Style"
BYLINE = "by Aliza"


def load_inputs():
    with open(os.path.join(ROOT, "looks.json"), encoding="utf-8") as f:
        looks = json.load(f)
    ad_path = os.path.join(ROOT, "ad-code.html")
    ad_code = ""
    if os.path.exists(ad_path):
        with open(ad_path, encoding="utf-8") as f:
            ad_code = f.read().strip()
    return looks, ad_code


def ad_slot(ad_code, slot_name):
    return f'<div class="ad-slot" data-slot="{slot_name}">\n{ad_code}\n</div>'


def header(prefix):
    return f"""<header class="site-header">
  <div class="site-name"><a href="{prefix}index.html">{SITE_NAME}</a></div>
  <div class="byline">{BYLINE}</div>
  <nav><a href="{prefix}index.html">Home</a><a href="{prefix}index.html#collections">Collections</a></nav>
</header>"""


def footer():
    return f"""<footer class="site-footer">
  <p>{SITE_NAME} &copy; 2026</p>
  <p><a href="{PINTEREST_URL}">Follow on Pinterest</a></p>
</footer>"""


def page(title, prefix, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | {SITE_NAME}</title>
<link rel="stylesheet" href="{prefix}assets/css/style.css">
</head>
<body>
{header(prefix)}
<main>
{body}
</main>
{footer()}
<script src="{prefix}assets/js/main.js"></script>
</body>
</html>
"""


def card(look, prefix):
    return f"""<article class="card">
  <a href="{prefix}looks/{look['slug']}.html"><img src="{prefix}{look['image']}" alt="{html.escape(look['title'])}"></a>
  <h3><a href="{prefix}looks/{look['slug']}.html">{html.escape(look['title'])}</a></h3>
  <div class="card-collection">{html.escape(look['collection'])}</div>
</article>"""


def build_index(looks, ad_code):
    cards = []
    for i, look in enumerate(looks, start=1):
        cards.append(card(look, ""))
        if i % 3 == 0:
            cards.append(ad_slot(ad_code, "infeed"))
    boards = OrderedDict()
    for look in looks:
        boards.setdefault(look["board_slug"], {"name": look["collection"], "count": 0})
        boards[look["board_slug"]]["count"] += 1
    collection_cards = "\n".join(
        f"""<div class="collection-card">
  <a href="boards/{slug}.html">{html.escape(info['name'])}</a>
  <div class="count">{info['count']} look{"s" if info['count'] != 1 else ""}</div>
</div>"""
        for slug, info in boards.items()
    )
    body = f"""<h1 class="page-title">Most Beautiful Women Fashion &amp; Styles</h1>
<p class="subtitle">Beautiful women fashion looks from around the world, curated by Aliza.</p>
<section class="grid">
{chr(10).join(cards)}
</section>
{ad_slot(ad_code, "below-grid")}
<h2 class="section-title" id="collections">Collections</h2>
<section class="collections">
{collection_cards}
</section>"""
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page("Most Beautiful Women Fashion & Styles", "", body))


def build_look(look, looks, ad_code, idx):
    page_url = BASE_URL + f"looks/{look['slug']}.html"
    media_url = BASE_URL + look["image"]
    save_url = (
        "https://www.pinterest.com/pin/create/button/?url="
        + quote(page_url, safe="")
        + "&media="
        + quote(media_url, safe="")
        + "&description="
        + quote(look["title"], safe="")
    )
    prev_link = ""
    if idx > 0:
        prev = looks[idx - 1]
        prev_link = f'<a href="{prev["slug"]}.html">&larr; Previous Look</a>'
    next_link = ""
    if idx < len(looks) - 1:
        nxt = looks[idx + 1]
        next_link = f'<a href="{nxt["slug"]}.html">Next Look &rarr;</a>'
    related = [other for j, other in enumerate(looks) if j != idx][:4]
    related_cards = "\n".join(card(other, "../") for other in related)
    related_section = ""
    if related:
        related_section = f"""<h2 class="section-title">Related Looks</h2>
<section class="grid">
{related_cards}
</section>"""
    body = f"""<article class="look-article">
  <a class="collection-link" href="../boards/{look['board_slug']}.html">{html.escape(look['collection'])}</a>
  <h1>{html.escape(look['title'])}</h1>
  <div class="look-date">{html.escape(look['date'])}</div>
  {ad_slot(ad_code, "look-top")}
  <img class="main-image" src="../{look['image']}" alt="{html.escape(look['title'])}">
  {ad_slot(ad_code, "look-mid")}
  <p class="look-desc">{html.escape(look['description'])}</p>
  <a class="btn-save" href="{save_url}" target="_blank" rel="noopener">Save to Pinterest</a>
</article>
<div class="prev-next">{prev_link}<span class="spacer"></span>{next_link}</div>
{related_section}
{ad_slot(ad_code, "look-bottom")}"""
    out = os.path.join(ROOT, "looks", look["slug"] + ".html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page(look["title"], "../", body))


def build_board(board_slug, board_looks, ad_code):
    name = board_looks[0]["collection"]
    cards = "\n".join(card(look, "../") for look in board_looks)
    body = f"""<h1 class="page-title">{html.escape(name)}</h1>
<p class="subtitle">{len(board_looks)} look{"s" if len(board_looks) != 1 else ""}</p>
<section class="grid">
{cards}
</section>
{ad_slot(ad_code, "below-grid")}
<p style="text-align:center"><a href="../index.html">&larr; Back to all looks</a></p>"""
    out = os.path.join(ROOT, "boards", board_slug + ".html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page(name, "../", body))


def main():
    looks, ad_code = load_inputs()
    build_index(looks, ad_code)
    for idx, look in enumerate(looks):
        build_look(look, looks, ad_code, idx)
    boards = OrderedDict()
    for look in looks:
        boards.setdefault(look["board_slug"], []).append(look)
    for slug, board_looks in boards.items():
        build_board(slug, board_looks, ad_code)
    print(f"Generated index.html, {len(looks)} look page(s), {len(boards)} board page(s).")


if __name__ == "__main__":
    main()
