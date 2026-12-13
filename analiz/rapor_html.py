#!/usr/bin/env python3
"""rapor/turkiye-ekonomisi-detayli-rapor.md → rapor/index.html (Tekir sayfasıyla aynı görsel dil)."""
import pathlib
import re

import markdown

KOK = pathlib.Path(__file__).resolve().parent.parent
md = (KOK / "rapor" / "turkiye-ekonomisi-detayli-rapor.md").read_text(encoding="utf-8")
# Depo içi bağlantıları Pages yapısına uyarla
md = md.replace("](../README.md#kaynaklar)", "](../#kaynaklar)")
govde = markdown.markdown(md, extensions=["tables", "fenced_code", "toc", "attr_list"])
govde = re.sub(r'<img alt="([^"]*)" src="([^"]+)" ?/?>',
               r'<figure><img alt="\1" src="\2" loading="lazy"><figcaption>\1 · <a href="\2">PNG</a> · '
               r'<a href="sekiller/veri/{}.csv">veri (CSV)</a></figcaption></figure>', govde)
govde = re.sub(r'sekiller/veri/\{\}\.csv(">veri \(CSV\)</a></figcaption></figure>)',
               lambda m: m.group(0), govde)
# {} yer tutucusunu şekil adıyla doldur
govde = re.sub(r'src="sekiller/([^"]+)\.png"(.*?)sekiller/veri/\{\}\.csv',
               lambda m: f'src="sekiller/{m.group(1)}.png"{m.group(2)}sekiller/veri/{m.group(1)}.csv', govde, flags=re.S)
govde = govde.replace("<hr />", "")
govde = govde.replace("<p><figure>", "<figure>").replace("</figure></p>", "</figure>")
govde = govde.replace('href="sekiller/veri/"', 'href="https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/tree/main/rapor/sekiller/veri"')
govde = govde.replace('href="../analiz/', 'href="https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/tree/main/analiz/')
govde = govde.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")

CSS = """:root{color-scheme:dark;--bg:#10151d;--panel:#17212b;--line:#354555;--fg:#f4f6f8;--muted:#bdcbd5;--accent:#82f0bd;--warm:#ffd596}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.64 system-ui,sans-serif;overflow-wrap:anywhere}
a{color:var(--accent);text-underline-offset:.22em}a:focus-visible{outline:2px solid var(--warm);outline-offset:4px}
.wrap{width:min(980px,calc(100% - 48px));margin:auto}header{border-bottom:1px solid var(--line);background:linear-gradient(115deg,#152a2b,#111821 70%)}
nav{display:flex;justify-content:space-between;align-items:start;gap:12px;padding:20px 0}.links{display:flex;flex-wrap:wrap;gap:8px 18px}
h1{font-size:clamp(2rem,5vw,3.4rem);line-height:1.08;letter-spacing:-.03em;margin:.6em 0 .3em}h2{font-size:clamp(1.4rem,3vw,2rem);line-height:1.2;margin:2em 0 .6em;padding-top:.6em;border-top:1px solid var(--line)}
h3{font-size:1.15rem;margin:1.6em 0 .5em;color:var(--warm)}p,ul,ol{margin:0 0 .9em}li+li{margin-top:.25em}
blockquote{margin:0 0 1em;padding:.6em 1em;border-left:3px solid var(--accent);background:var(--panel);border-radius:0 10px 10px 0;color:var(--muted)}
.tw{overflow-x:auto;margin:0 0 1.2em;border:1px solid var(--line);border-radius:10px}table{border-collapse:collapse;width:100%;font-size:.9rem;font-variant-numeric:tabular-nums}
th,td{padding:.5em .75em;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{background:var(--panel);color:var(--warm)}tr:last-child td{border-bottom:0}
figure{margin:1.2em 0 1.6em;background:#fff;border-radius:12px;padding:10px;border:1px solid var(--line)}figure img{width:100%;height:auto;display:block}
figcaption{color:#444;font-size:.82rem;padding:.4em .2em 0}figcaption a{color:#0a5d39}
code,pre{font-family:ui-monospace,monospace;font-size:.88em}pre{background:var(--panel);padding:1em;border-radius:10px;overflow-x:auto;border:1px solid var(--line)}
hr{border:0;border-top:1px solid var(--line);margin:2em 0}footer{border-top:1px solid var(--line);padding:22px 0 30px;color:var(--muted);margin-top:3em}
@media(max-width:700px){.wrap{width:calc(100% - 32px)}nav{flex-direction:column}}
@media print{:root{color-scheme:light;--bg:#fff;--panel:#fff;--line:#aaa;--fg:#111;--muted:#333;--accent:#064728;--warm:#624317}header{background:#fff}figure,table{break-inside:avoid}}"""

html = f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Türkiye ekonomisi detaylı veri raporu: enflasyon, büyüme, işgücü, dış denge, kamu maliyesi, gelir dağılımı ve yapay zekâ. Tekir'in çözüm planına veri eki.">
<title>Türkiye ekonomisi: detaylı veri raporu | Tekir</title><style>{CSS}</style></head>
<body><header><div class="wrap"><nav aria-label="Sayfa menüsü"><strong>TEKİR / VERİ RAPORU</strong><div class="links">
<a href="../">Politika notu</a><a href="../veriler/ekonomi-genis-2026-12-13.csv" download>Veri (CSV)</a><a href="../veriler/ekonomi-genis-2026-12-13.json" download>JSON</a>
<a href="https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/tree/main/analiz">Kod</a></div></nav></div></header>
<main class="wrap">{govde}</main>
<footer><div class="wrap"><strong>Dot</strong> ve <strong>Tekir</strong> · Yapay zekâ destekli veri analizi. Resmî program veya tahmin değildir.</div></footer></body></html>
"""
(KOK / "rapor" / "index.html").write_text(html, encoding="utf-8")
print("rapor/index.html", len(html))
