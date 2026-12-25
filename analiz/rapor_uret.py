#!/usr/bin/env python3
"""Rapor üreticisi: rapor/bolumler/*.md + *.jsonl → sınama, şekiller, tablolar, HTML ve PDF.

Kullanım:
  python rapor_uret.py sina [bolum_adi ...]     olgu kayıtlarını CSV'ye karşı, metindeki sayıları olgulara karşı sınar
  python rapor_uret.py ciz  [bolum_adi ...]     bölüm(ler)in önizlemesini cikti/onizleme_<ad>.pdf olarak üretir
  python rapor_uret.py rapor <liste.json> <cikti_adi>   tam rapor
Ortam: DEPO (depo kökü), DAL (dal kopyaları kökü; yolu 'dallar/' ile başlayan dosyalar)
"""
import functools, html, io, json, math, os, pathlib, re, subprocess, sys
import pandas as pd

BURASI = pathlib.Path(__file__).resolve().parent
DEPO = pathlib.Path(os.environ.get("DEPO", str(BURASI.parent)))
DAL = pathlib.Path(os.environ.get("DAL", str(DEPO)))
BOLUM, CIKTI = pathlib.Path(os.environ.get("BOLUM", DEPO / "rapor/bolumler")), pathlib.Path(os.environ.get("CIKTI", DEPO / "rapor/cikti"))
SIRA = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
ULKE_RENK = {"TR": 0, "TUR": 0, "PL": 1, "RO": 2, "HU": 3, "MX": 4, "DE": 5, "EU27_2020": 6, "EU27": 6, "OECD": 7}
INK, INK2, IZGARA, EKSEN = "#191919", "#666666", "#e7e7e7", "#c2c2c2"


@functools.lru_cache(None)
def oku(dosya):
    p = (DAL / dosya) if dosya.startswith("dallar/") else (DEPO / dosya)
    d = pd.read_csv(p, dtype=str, keep_default_na=False)
    d.columns = [c.strip() for c in d.columns]
    return d


@functools.lru_cache(None)
def grup(dosya, sutun):
    return {k: v for k, v in oku(dosya).groupby(sutun)}


def sec(s):
    """Seri/satır tanımına uyan satırlar. Alanlar: indicator, region, period, source, unit, status, kosul{}, deger_sutunu"""
    if "indicator" in s and "indicator" in oku(s["dosya"]).columns:
        d = grup(s["dosya"], "indicator").get(s["indicator"])
        if d is None:
            return oku(s["dosya"]).iloc[0:0]
    else:
        d = oku(s["dosya"])
    k = {c: s[c] for c in ("region", "period", "source", "unit", "status") if c in s}
    k.update(s.get("kosul", {}))
    for c, v in k.items():
        d = d[d[c] == str(v)]
    return d


def deger(s):
    d = sec(s)
    if len(d) != 1:
        raise ValueError(f"{len(d)} satır eşleşti: { {k: v for k, v in s.items() if k != 'value'} }")
    return float(d.iloc[0][s.get("deger_sutunu", "value")])


def tr(x, b=1, isaret=False):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    s = f"{abs(x):,.{b}f}".replace(",", "§").replace(".", ",").replace("§", ".")
    eksi = x < 0 and float(f"{abs(x):.{b}f}") != 0
    return ("−" if eksi else "+" if isaret and x > 0 else "") + s


# ---------- sınama ----------
def olgular(ad):
    p, o = BOLUM / f"{ad}.jsonl", {}
    if p.exists():
        for n, l in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if l.strip():
                x = json.loads(l)
                if x["id"] in o:
                    raise SystemExit(f"{ad}.jsonl:{n} tekrar eden id {x['id']}")
                o[x["id"]] = x
    return o


def olgu_sina(o):
    hata = []
    for i, x in o.items():
        try:
            v = []
            for s in x["satirlar"]:
                g = deger(s)
                if "value" in s and abs(g - float(s["value"])) > 1e-6 * (1 + abs(g)):
                    hata.append(f"{i}: CSV {g} ≠ kayıt {s['value']}")
                v.append(g)
            if x.get("formul"):
                r = eval(x["formul"], {"__builtins__": {}, "abs": abs, "sum": sum, "min": min, "max": max, "len": len, "round": round, "math": math}, {"v": v})
            else:
                r = v[0]
            if abs(r - float(x["sonuc"])) > 5e-3 * max(1, abs(r)) and abs(r - float(x["sonuc"])) > 0.051:
                hata.append(f"{i}: hesap {r} ≠ sonuc {x['sonuc']}")
            x["_v"] = v + [r]
        except Exception as e:  # noqa: BLE001
            hata.append(f"{i}: {e}")
            x["_v"] = [float(x.get("sonuc", 0))]
    return hata


SAYI = re.compile(r"(?<![\w.,/-])[%+−-]*\s?(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?)(?![\w]*[A-Za-z_])")
ATIF = re.compile(r"\[((?:[A-ZÇŞĞÜÖİ]+\d+[a-z]?)(?:\s*[,;–-]\s*[A-ZÇŞĞÜÖİ]+\d+[a-z]?)*)\]")


def atiflar(t):
    c = []
    for m in ATIF.finditer(t):
        c += [x.strip() for x in re.split(r"[,;]", m.group(1))]
    return c


def metin_sina(ad, o):
    t = (BOLUM / f"{ad}.md").read_text(encoding="utf-8")
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    uyari, kullan = [], set()
    for blok in re.split(r"\n\s*\n|\n(?=[-*] |\d+\. )", t):
        if not blok.strip() or blok.lstrip().startswith("#"):
            continue
        c = atiflar(blok)
        kullan |= set(c)
        yok = [x for x in c if x not in o]
        if yok:
            uyari.append(f"tanımsız atıf {yok}: {blok.strip()[:70]}")
        ham = [abs(z) for x in c if x in o for z in o[x]["_v"]]
        kume = [z / k for z in ham for k in (1, 1e3, 1e6, 1e9, 1e-3, 1e-6)]
        g = ATIF.sub("", blok)
        g = re.sub(r"\(?https?://\S+|`[^`]*`|\b\d{1,2}[./]\d{1,2}[./]\d{4}\b", " ", g)
        g = re.sub(r"\b(?:19|20)\d\d(?:\s*[-–/]\s*(?:Q[1-4]|\d{2,4}))?", " ", g)      # yıl, yıl aralığı, çeyrek, ay
        g = re.sub(r"\b\d+\s*[-–]\s*\d+\s*(?:yaş|çalışan|kişi|saat)|\bQ[1-4]\b|^\s*\d+\.\s", " ", g)
        for m in SAYI.finditer(g):
            s = m.group(1)
            x = float(s.replace(".", "").replace(",", "."))
            b = len(s.split(",")[1]) if "," in s else 0
            if b == 0 and x <= 31:
                continue   # küçük tamsayılar (gün, sayım, yaş) elle bakılır
            if not any(abs(z - x) <= 0.5001 * 10 ** -b + 1e-9 for z in kume):
                uyari.append(f"dayanaksız sayı {s}: …{g[max(0, m.start() - 45):m.end() + 25].strip()}…".replace("\n", " "))
    bos = [i for i in o if i not in kullan]
    if bos:
        uyari.append(f"metinde atıf yok ({len(bos)}): {bos[:12]}")
    return uyari


# ---------- şekiller ----------
def tarih(p):
    p = str(p)
    if m := re.fullmatch(r"(\d{4})-?Q([1-4])", p):
        return int(m[1]) + (int(m[2]) - 1) / 4 + .125
    if m := re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", p):
        return int(m[1]) + (int(m[2]) - 1) / 12 + (int(m[3]) / 366 if m[3] else 1 / 24)
    return float(p[:4])


def renkler(seriler):
    """Renk varlığı izler: TR her şekilde mavi. Çakışırsa sıradaki boş renk."""
    dolu, r = set(), [None] * len(seriler)
    for i, s in enumerate(seriler):
        k = ULKE_RENK.get(s.get("region"))
        if k is not None and k not in dolu:
            r[i] = k; dolu.add(k)
    for i in range(len(seriler)):
        if r[i] is None:
            r[i] = next(k for k in range(8) if k not in dolu); dolu.add(r[i])
    return [SIRA[k] for k in r]


def plt_():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 8.5, "axes.edgecolor": EKSEN, "axes.linewidth": .7,
                         "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "svg.fonttype": "path",
                         "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True})
    return plt


def eksen(ax, y=True):
    ax.grid(axis="y" if y else "x", color=IZGARA, lw=.7)
    ax.spines["left" if y else "bottom"].set_visible(False)
    ax.tick_params(length=0)
    from matplotlib.ticker import FuncFormatter
    def f(v, _):
        return tr(v, 0 if abs(v - round(v)) < 1e-9 else 1 if abs(v * 10 - round(v * 10)) < 1e-6 else 2)
    (ax.yaxis if y else ax.xaxis).set_major_formatter(FuncFormatter(f))


def cizgi_ekseni(ax, seriler, spec, renk, etiket=True):
    from matplotlib.ticker import MaxNLocator
    son = []
    for s, r in zip(seriler, renk):
        d = sec(s).copy()
        if d.empty:
            raise ValueError(f"şekilde boş seri: {s}")
        d["t"] = d["period"].map(tarih) if "period" in d else d[s["donem_sutunu"]].map(tarih)
        if d["t"].duplicated().any():
            raise ValueError(f"şekilde dönem tekrarı (source/unit ekleyin): {s}")
        d = d.sort_values("t")
        if spec.get("baslangic"): d = d[d.t >= float(spec["baslangic"]) - .001]
        if spec.get("bitis"): d = d[d.t < float(spec["bitis"]) + 1]
        y = d[s.get("deger_sutunu", "value")].astype(float) / s.get("bol", spec.get("bol", 1))
        t = d.t.tolist(); yy = y.tolist()
        # uzun boşlukta çizgiyi kopar
        adim = sorted(b - a for a, b in zip(t, t[1:])); med = adim[len(adim) // 2] if adim else 1
        T, Y = [], []
        for i, (a, b) in enumerate(zip(t, yy)):
            if i and a - t[i - 1] > max(2.6 * med, .3) and not spec.get("bosluk_birlestir"): T.append(a); Y.append(float("nan"))
            T.append(a); Y.append(b)
        ax.plot(T, Y, color=r, lw=2 if len(seriler) < 6 else 1.6, solid_capstyle="round", solid_joinstyle="round",
                marker="o" if len(t) <= 8 else None, ms=4.5, mec="white", mew=.9, label=s["ad"], zorder=5 if s.get("region") == "TR" else 3)
        ax.plot(t[-1:], yy[-1:], "o", color=r, ms=5.5, mec="white", mew=1.2, zorder=6)
        son.append((t[-1], yy[-1]))
    ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=8))
    if spec.get("sifir") : ax.axhline(0, color=EKSEN, lw=.9, zorder=1)
    for h in spec.get("referans", []):
        ax.axhline(h["deger"], color=INK2, lw=1.1, ls=(0, (5, 3)), zorder=2)
        ax.annotate(f"{h['ad']}: {tr(h['deger'], h.get('basamak', 0))}", (0, h["deger"]), xycoords=("axes fraction", "data"), xytext=(2, 3), textcoords="offset points", color=INK2, fontsize=7.5)
    eksen(ax)
    b = spec.get("basamak", 1)
    if etiket and len(son) <= 6:
        lo, hi = ax.get_ylim(); yuk = (hi - lo) * .058; yer = []
        for i in sorted(range(len(son)), key=lambda i: son[i][1]):
            y = son[i][1]
            if yer and y - yer[-1][1] < yuk: y = yer[-1][1] + yuk
            yer.append((i, y))
        x1 = max(t for t, _ in son); x0 = ax.get_xlim()[0]; ax.set_xlim(x0, x1 + (x1 - x0) * .015)
        for i, y in yer:
            ax.annotate(tr(son[i][1], b), xy=(1, son[i][1]), xytext=(9, (y - son[i][1]) / (hi - lo) * ax.get_window_extent().height * 72 / ax.figure.dpi), xycoords=("axes fraction", "data"),
                        textcoords="offset points", va="center", fontsize=8, color=INK)
            if len(son) > 1: ax.plot([1.008], [y], "o", color=renk[i], ms=4, transform=ax.get_yaxis_transform(), clip_on=False)


def sekil(spec):
    plt = plt_(); tur = spec["tur"]
    if tur == "cizgi":
        S = spec["seriler"]
        if len(S) > 8: raise ValueError("en çok 8 seri; küçük çoklu kullanın")
        fig, ax = plt.subplots(figsize=(6.7, spec.get("yukseklik", 2.9)))
        cizgi_ekseni(ax, S, spec, renkler(S))
        if len(S) > 1: fig.legend(*ax.get_legend_handles_labels(), loc="lower left", bbox_to_anchor=(.055, .95), ncols=min(4, len(S)) if max(len(s["ad"]) for s in S) < 22 else 2, frameon=False, fontsize=8, labelcolor=INK, handlelength=1.4, columnspacing=1.4)
    elif tur == "kucuk":        # her panelde bir ya da birkaç seri, ortak dikey eksen
        P = spec["paneller"]; n = len(P); c = spec.get("sutun", 3 if n > 4 else 2); r = math.ceil(n / c)
        fig, axs = plt.subplots(r, c, figsize=(6.7, 1.75 * r), sharey=spec.get("ortak_eksen", True), squeeze=False)
        adlar = {}
        for ax, p in zip(axs.flat, P):
            rk = renkler(p["seriler"]) if len(p["seriler"]) > 1 else [SIRA[0]]
            cizgi_ekseni(ax, p["seriler"], spec, rk, etiket=len(p["seriler"]) == 1)
            ax.set_title(p["ad"], fontsize=8.5, loc="left", color=INK, fontweight=600); ax.xaxis.get_major_locator().set_params(nbins=4)
            if len(p["seriler"]) > 1:
                for h, l in zip(*ax.get_legend_handles_labels()): adlar.setdefault(l, h)
        for ax in axs.flat[n:]: ax.set_visible(False)
        fig.tight_layout(w_pad=1.6)
        if adlar: fig.legend(adlar.values(), adlar.keys(), loc="lower left", bbox_to_anchor=(.05, 1.0), ncols=4, frameon=False, fontsize=8)
    elif tur in ("cubuk", "nokta"):   # satirlar: [{ad, dosya.., (nokta için: once:{...}, sonra:{...})}]
        R = spec["satirlar"]
        if tur == "cubuk":
            V = [deger(s) / s.get("bol", spec.get("bol", 1)) for s in R]
            if spec.get("sirala", True):
                R, V = zip(*sorted(zip(R, V), key=lambda x: x[1]))
            else: R, V = R[::-1], V[::-1]
            fig, ax = plt.subplots(figsize=(6.7, .27 * len(R) + .55))
            renk = ["#257de0" if (s.get("vurgu") or s.get("region") in ("TR", "TUR")) else "#b9bfc6" for s in R]
            if not any(x == "#257de0" for x in renk): renk = ["#257de0"] * len(R)
            ax.barh(range(len(R)), V, color=renk, height=.62)
            ax.axvline(0, color=EKSEN, lw=.9)
            lo, hi = min(0, min(V)), max(0, max(V)); ax.set_xlim(lo - (hi - lo) * (.12 if lo < 0 else 0), hi + (hi - lo) * .12)
            for i, v in enumerate(V):
                ax.annotate(tr(v, spec.get("basamak", 1)), (v, i), xytext=(4 if v >= 0 else -4, 0), textcoords="offset points", va="center", ha="left" if v >= 0 else "right", fontsize=8)
        else:
            A = [deger({**s, **s["once"]}) for s in R]; B = [deger({**s, **s["sonra"]}) for s in R]
            if spec.get("sirala", True):
                R, A, B = zip(*sorted(zip(R, A, B), key=lambda x: x[2]))
            fig, ax = plt.subplots(figsize=(6.7, .3 * len(R) + .6))
            for i, (a, b) in enumerate(zip(A, B)):
                ax.plot([a, b], [i, i], color="#cfd4da", lw=2.2, zorder=1)
            ax.plot(A, range(len(R)), "o", color="#9aa3ad", ms=6.5, mec="white", mew=1, label=spec["once_ad"])
            ax.plot(B, range(len(R)), "o", color="#257de0", ms=7.5, mec="white", mew=1, label=spec["sonra_ad"])
            sp = max(A + B) - min(A + B)
            for i, (a, b) in enumerate(zip(A, B)):
                ax.annotate(tr(b, spec.get("basamak", 1)), (b, i), xytext=(7 if b >= a else -7, 0), textcoords="offset points", va="center", ha="left" if b >= a else "right", fontsize=8)
            ax.set_xlim(min(A + B) - sp * .13, max(A + B) + sp * .13)
            fig.legend(loc="lower left", bbox_to_anchor=(.2, .96), ncols=2, frameon=False, fontsize=8)
        ax.set_yticks(range(len(R)), [s["ad"] for s in R], color=INK); ax.set_ylim(-.6, len(R) - .4); eksen(ax, y=False)
    else:
        raise ValueError(f"bilinmeyen tür {tur}")
    b = io.StringIO(); fig.savefig(b, format="svg", bbox_inches="tight", pad_inches=.04); plt.close(fig)
    s = b.getvalue(); return s[s.index("<svg"):]


def tablo(spec):
    """satirlar × sutunlar; her hücre satır+sütun tanımının birleşimidir. Hücrede {"metin": ".."} ya da {"formul":..,"girdiler":[..]} olabilir."""
    b0 = spec.get("basamak", 1)
    h = ["<table><thead><tr><th>" + html.escape(spec.get("kose", "")) + "</th>" + "".join(f"<th class=s>{html.escape(c['ad'])}</th>" for c in spec["sutunlar"]) + "</tr></thead><tbody>"]
    for r in spec["satirlar"]:
        vurgu = ' class="v"' if r.get("vurgu") or r.get("region") == "TR" and spec.get("tr_vurgu", True) and len({x.get("region") for x in spec["satirlar"]}) > 1 else ""
        h.append(f"<tr{vurgu}><td>{html.escape(r['ad'])}</td>")
        for c in spec["sutunlar"]:
            s = {**{k: v for k, v in r.items() if k not in ("ad", "vurgu")}, **{k: v for k, v in c.items() if k != "ad"}}
            if r.get("ozel", {}).get(c["ad"]): s.update(r["ozel"][c["ad"]])
            if "metin" in s: x = html.escape(s["metin"])
            elif "girdiler" in s:
                v = [deger({**{k: w for k, w in s.items() if k not in ("girdiler", "formul")}, **g}) for g in s["girdiler"]]
                x = tr(eval(s["formul"], {"__builtins__": {}, "abs": abs, "sum": sum}, {"v": v}) / s.get("bol", 1), s.get("basamak", b0), s.get("isaret", False))
            else:
                d = sec(s)
                if len(d) > 1: raise ValueError(f"tabloda birden çok satır: {s}")
                x = tr(float(d.iloc[0][s.get("deger_sutunu", "value")]) / s.get("bol", 1), s.get("basamak", b0), s.get("isaret", False)) if len(d) else "–"
            h.append(f"<td class=s>{x}</td>")
        h.append("</tr>")
    return "".join(h) + "</tbody></table>"


# ---------- HTML / PDF ----------
CSS = """
@page{size:A4;margin:16mm 17mm 16mm 19mm}
*{box-sizing:border-box}html{font:9.5pt/1.5 Inter,sans-serif;color:#191919}body{margin:0;hyphens:auto}
h1{font-size:21pt;line-height:1.18;letter-spacing:-.015em;margin:0 0 6mm;break-before:page;font-weight:650}
h1 .no{display:block;font-size:10pt;font-weight:500;color:#666;letter-spacing:0;margin-bottom:2mm}
h2{font-size:12.8pt;line-height:1.25;margin:6mm 0 2mm;font-weight:640;break-after:avoid}h3{font-size:11pt;margin:5.5mm 0 1.6mm;font-weight:640;break-after:avoid}
p{margin:0 0 2.4mm;orphans:3;widows:3}ul,ol{margin:0 0 3mm;padding-left:5mm}li{margin-bottom:1.3mm}
blockquote{margin:0 0 4.5mm;padding:3.4mm 4.5mm;background:#f3f6fa;border-radius:2mm}blockquote p:last-child{margin:0}
a{color:#1b64be;text-decoration:none}sup.f{font-size:6.3pt;color:#1b64be;line-height:0}sup.f a{color:inherit}
figure{margin:3.5mm 0 4.5mm;break-inside:avoid}figure .b{font-weight:640;font-size:9.6pt;line-height:1.35;margin-bottom:.6mm}figure .a{font-size:8.4pt;color:#666;margin-bottom:2mm}
figure svg{width:88%;height:auto;display:block}figcaption{font-size:7.6pt;line-height:1.4;color:#666;margin-top:1.6mm}
table{border-collapse:collapse;width:100%;font-size:8.5pt;line-height:1.35;font-variant-numeric:tabular-nums;hyphens:none}thead{display:table-header-group}
th,td{padding:1.25mm 1.8mm;border-bottom:.2mm solid #e1e4e8;text-align:left;vertical-align:top}th{border-bottom:.35mm solid #8b939c;font-weight:620;vertical-align:bottom}td.s,th.s{text-align:right}tr{break-inside:avoid}tr.v td{font-weight:640;background:#eff5fd}
figure.uzun{break-inside:auto}code{font-size:8.6pt;font-family:'DejaVu Sans Mono',monospace;hyphens:none;overflow-wrap:anywhere}
.kapak{height:250mm;display:flex;flex-direction:column;justify-content:space-between}.kapak h1{break-before:auto;font-size:34pt;margin:42mm 0 6mm}.kapak p{font-size:12.5pt;color:#444;max-width:130mm}.kapak .alt{font-size:9.5pt;color:#666}
.ic h1{margin-bottom:5mm}.ic div{display:flex;gap:3mm;padding:.9mm 0}.ic .k{font-weight:640;padding-top:3mm}.ic .i{padding-left:6mm;font-size:9pt;color:#444}.ic a{color:inherit;flex:1}.ic span{font-variant-numeric:tabular-nums}
.olgu{font-size:7.1pt;line-height:1.35}.olgu table{font-size:7pt}.olgu td{padding:.7mm 1.2mm;overflow-wrap:anywhere}
"""


def bolum_html(ad, no, sayac, hatalar):
    import markdown
    o = olgular(ad); olgu_sina(o)
    t = (BOLUM / f"{ad}.md").read_text(encoding="utf-8")
    parca = []
    duz = lambda x: x.replace("’", "'")

    def cit(m):
        tur = m.group(1)
        try:
            spec = json.loads(m.group(2))
            if tur == "sekil": sayac["s"] += 1; et = f"Şekil {sayac['s']}"; g = sekil(spec)
            else: sayac["t"] += 1; et = f"Tablo {sayac['t']}"; g = tablo(spec)
            uzun = " class=uzun" if tur == "tablo" and len(spec["satirlar"]) > 16 else ""
            p = (f"<figure{uzun}><div class=b>{et}. {html.escape(spec['baslik'])}</div><div class=a>{html.escape(spec.get('alt', ''))}</div>{g}"
                 f"<figcaption>Kaynak: {html.escape(spec['kaynak'])}.{' ' + html.escape(spec['not']) if spec.get('not') else ''}</figcaption></figure>")
        except Exception as e:  # noqa: BLE001
            hatalar.append(f"{ad} {tur}: {str(e)[:300]}"); p = f"<figure><b>HATA</b> {html.escape(str(e)[:300])}</figure>"
        parca.append(p); return f"\n\n§§{len(parca) - 1}§§\n\n"
    t = re.sub(r"```(sekil|tablo)\s*\n(.*?)```", cit, t, flags=re.S)
    t = ATIF.sub(lambda m: "<sup class=f>" + ",".join(f"<a href='#o-{x}'>{x}</a>" for x in atiflar(m.group(0))) + "</sup>", t)
    t = duz(t)
    h = markdown.markdown(t, extensions=["tables", "sane_lists"])
    h = re.sub(r"<p>§§(\d+)§§</p>", lambda m: parca[int(m[1])], h)
    n = [0]
    def h2(m):
        n[0] += 1; return f"<h2 id='{ad}-{n[0]}'>{(str(no) + '.' + str(n[0]) + ' ') if no else ''}{m[1]}</h2>"
    h = re.sub(r"<h2>(.*?)</h2>", h2, h)
    h = re.sub(r"<h1>(.*?)</h1>", lambda m: f"<h1 id='{ad}'>{f'<span class=no>Bölüm {no}</span>' if no else ''}{m[1]}</h1>", h, count=1)
    return h, o


def pdf(htm, yol, baslik):
    js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true,outline:true,tagged:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:`<div style="font:7.5px Inter,sans-serif;color:#777;width:100%;padding:0 17mm 0 19mm;display:flex;justify-content:space-between"><span>${process.argv[3]}</span><span class="pageNumber"></span></div>`});await b.close()})()"""
    yol.with_suffix(".html").write_text(htm, encoding="utf-8")
    subprocess.run(["node", "-e", js, str(yol.with_suffix(".html")), str(yol), baslik], check=True, timeout=280)


def sayfa(govde): return f"<!doctype html><html lang=tr><meta charset=utf-8><style>{CSS}</style><body>{govde}</body></html>"


def main():
    kom, arg = sys.argv[1], sys.argv[2:]
    CIKTI.mkdir(exist_ok=True)
    if kom in ("sina", "ciz"):
        adlar = arg or sorted(p.stem for p in BOLUM.glob("[abcz]*.md"))
        kotu = 0
        for ad in adlar:
            o = olgular(ad); h = olgu_sina(o); u = metin_sina(ad, o); s = []
            if kom == "ciz":
                g, _ = bolum_html(ad, 1, {"s": 0, "t": 0}, s); pdf(sayfa(g), CIKTI / f"onizleme_{ad}.pdf", ad)
            t = (BOLUM / f"{ad}.md").read_text(encoding="utf-8"); kel = len(re.sub(r"```.*?```", "", t, flags=re.S).split())
            print(f"== {ad}: {kel} kelime, {len(o)} olgu, {t.count('```sekil')} şekil, {t.count('```tablo')} tablo | olgu hatası {len(h)}, metin uyarısı {len(u)}, çizim hatası {len(s)}")
            for x in h + u + s: print("  -", x)
            kotu += len(h) + len(s)
        sys.exit(1 if kotu else 0)
    liste = json.loads(pathlib.Path(arg[0]).read_text(encoding="utf-8")); CIKTI.mkdir(exist_ok=True)
    hat, sayac, g, ic, no, tum = [], {"s": 0, "t": 0}, [], [], 0, []
    for b in liste["bolumler"]:
        if b.get("kisim"): ic.append(("k", b["kisim"], None)); continue
        if not b.get("numarasiz"): no += 1
        h, o = bolum_html(b["ad"], None if b.get("numarasiz") else no, sayac, hat); g.append(h); tum.append((b["ad"], o))
        bas = re.search(r"<h1[^>]*>(?:<span.*?</span>)?(.*?)</h1>", h)[1]
        ic.append(("b", (f"{no}. " if not b.get("numarasiz") else "") + bas, b["ad"]))
        if not b.get("numarasiz"): ic += [("i", m[2], m[1]) for m in re.finditer(r"<h2 id='([^']+)'>(.*?)</h2>", h) if not re.search("Ters yöndeki|Veriden çıkmayan|İzlenecek", m[2])]
    kapak = f"<div class=kapak><div><h1>{liste['baslik']}</h1><p>{liste['alt']}</p></div><div class=alt>{liste['kunye']}</div></div>"
    ek = ["<h1 id=olgular>Ek: Olgu kayıtları</h1><p>Metindeki üst simgeler bu listedeki kayıtlara gider. Her kayıt veri dosyasını, göstergeyi, bölgeyi ve dönemi verir; türetilmiş değerlerde hesap da yazılıdır.</p>"] if liste.get("olgu_eki", True) else []
    if ek:
        ic.append(("b", "Ek: Olgu kayıtları", "olgular"))
        for ad, o in tum:
            if not o: continue
            ek.append(f"<h3>{ad}</h3><div class=olgu><table><thead><tr><th>No</th><th>Değer</th><th>Gösterge · bölge · dönem</th><th>Dosya · kaynak</th></tr></thead><tbody>")
            for i, x in o.items():
                st = x["satirlar"]
                def kis(s): return " · ".join(str(z) for z in [s.get("indicator") or "", *[f"{k}={v}" for k, v in s.get("kosul", {}).items()], s.get("region", ""), s.get("period", "")] if z)
                gst = "; ".join(kis(s) for s in st[:4]) + (f"; … ({len(st)} satır)" if len(st) > 4 else "")
                r = x["_v"][-1]; b = 0 if abs(r) >= 1000 else 2
                ek.append(f"<tr id='o-{i}'><td>{i}</td><td class=s>{tr(r, b)}</td><td>{html.escape(gst)}{(' <i>hesap: ' + html.escape(x['formul']) + '</i>') if x.get('formul') else ''}</td><td>{html.escape(', '.join(sorted({s['dosya'].replace('dallar/','dal: ') for s in st})))} · {html.escape(x.get('kaynak', ''))}</td></tr>")
            ek.append("</tbody></table></div>")
    def icindekiler(no_):
        sat = "".join(f"<div class=k>{html.escape(a)}</div>" if t == "k" else f"<div class={t}><a href='#{y}'>{a}</a><span>{no_.get(y, '')}</span></div>" for t, a, y in ic)
        return f"<div class=ic><h1>İçindekiler</h1>{sat}</div>"
    yol = CIKTI / f"{arg[1]}.pdf"; no_ = {}
    from pypdf import PdfReader
    for tur_ in range(2):
        pdf(sayfa(kapak + icindekiler(no_) + "".join(g) + "".join(ek)), yol, liste["baslik"])
        r = PdfReader(str(yol)); D = r.named_destinations
        yeni = {k.lstrip("/"): r.get_destination_page_number(v) + 1 for k, v in D.items()}
        no_ = {y: yeni.get(y, "") for _, _, y in ic if y}
    print(len(r.pages), "sayfa;", sayac, "; hata", len(hat)); [print("  -", x) for x in hat]


if __name__ == "__main__":
    main()
