#!/usr/bin/env python3
"""Generate one static SEO page per provider from providers.json (AI-assisted).

Each page carries that provider's own verified quota/limits/card/verified_at/source
fields, so pages are data pages, not template word-swaps. Re-run after providers.json
changes: python3 generate_seo.py
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "https://radar.batjyu.top"
STYLE = ("body{margin:0;font:15px/1.7 system-ui,sans-serif;background:#0f1115;color:#e8eaf0}"
         "main{max-width:760px;margin:auto;padding:24px 20px 48px}a{color:#8ab4ff}"
         ".muted{color:#9aa3b2;font-size:13px}table{border-collapse:collapse;width:100%}"
         "td,th{border:1px solid #262b36;padding:8px 10px;text-align:left;vertical-align:top}"
         "th{width:110px;background:#171a21}")

SLUGS = {"智谱 GLM": "zhipu-glm", "阿里云百炼 Model Studio": "aliyun-bailian",
         "腾讯混元": "tencent-hunyuan", "Meilisearch 开源自托管": "meilisearch-selfhosted"}

def slug(name: str) -> str:
    if name in SLUGS:
        return SLUGS[name]
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s or "provider"

def page(p: dict, s: str) -> str:
    e = lambda x: html.escape(str(x or "未明"))
    title = f"{e(p['name'])} 免费额度与限制 · 免费额度雷达"
    desc = f"{e(p['name'])}（{e(p['category'])}）免费额度：{e(p['quota'])}。限制：{e(p['limits'])}。核验 {e(p['verified_at'])}，以官方为准。"
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in [
        ("免费额度", e(p["quota"])), ("限制", e(p["limits"])),
        ("是否绑卡", e(p.get("card_required"))), ("分类", e(p["category"])),
        ("核验日期", e(p["verified_at"])),
        ("官方来源", f'<a href="{e(p["source_url"])}" rel="noopener noreferrer">{e(p["source_url"])}</a>')])
    return (f'<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{title}</title><meta name=\"description\" content=\"{desc}\">"
            f'<link rel="canonical" href="{BASE}/providers/{s}.html"><style>{STYLE}</style></head>'
            f"<body><main><p class=\"muted\"><a href=\"../index.html\">免费额度雷达</a> / "
            f'<a href="index.html">全部 {p["_total"]} 项</a></p>'
            f"<h1>{e(p['name'])} 免费额度</h1><table>{rows}</table>"
            f'<p class="muted">AI 辅助整理，核验日期 {e(p["verified_at"])}；额度随时会变，'
            f'使用前请以官方来源当日页面为准。免费层可能有商用、数据使用等限制，见上表「限制」。</p>'
            f"</main></body></html>\n")

def main() -> int:
    data = json.loads((ROOT / "providers.json").read_text(encoding="utf-8"))
    providers = data["providers"]
    out = ROOT / "providers"; out.mkdir(exist_ok=True)
    seen, links = {}, []
    for p in providers:
        s = slug(p["name"])
        if s in seen:  # keep slugs unique, never overwrite another provider
            s = f"{s}-{len(seen)}"
        seen[s] = p["name"]; p["_total"] = len(providers)
        (out / f"{s}.html").write_text(page(p, s), encoding="utf-8")
        links.append((s, p))
    items = "".join(f'<li><a href="{s}.html">{html.escape(p["name"])}</a> '
                    f'<span class="muted">{html.escape(p["category"])} · {html.escape(p["quota"])}</span></li>'
                    for s, p in links)
    (out / "index.html").write_text(
        f'<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>全部免费额度（{len(providers)} 项）· 免费额度雷达</title>"
        f'<meta name="description" content="免费额度雷达全部 {len(providers)} 项逐家页面，含额度、限制、绑卡与核验日期。">'
        f'<link rel="canonical" href="{BASE}/providers/"><style>{STYLE}</style></head>'
        f'<body><main><p class="muted"><a href="../index.html">免费额度雷达</a></p>'
        f"<h1>全部免费额度（{len(providers)} 项）</h1><ul>{items}</ul>"
        f'<p class="muted">AI 辅助整理，以官方来源为准。</p></main></body></html>\n', encoding="utf-8")
    urls = [f"{BASE}/", f"{BASE}/changelog.html", f"{BASE}/providers/"] + \
           [f"{BASE}/providers/{s}.html" for s, _ in links]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    print(f"generated {len(links)} provider pages + index + sitemap({len(urls)} urls) + robots")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
