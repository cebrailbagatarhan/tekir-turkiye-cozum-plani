#!/usr/bin/env python3
"""Rapor üreticisinin tarayıcısız sürümü: aynı bölüm biçimini (md + jsonl + sekil/tablo blokları) reportlab ile PDF'e çevirir.

Kullanım: python analiz/rapor_rl.py rapor/bolumler/liste_cilt3.json rapor/turkiye-yedi-kisa-konu.pdf
Bağımlılık: pandas, reportlab ve Liberation Sans / DejaVu Sans Mono yazı tipleri. Veri seçimi, sayı biçimi ve renkler
rapor_uret.py'den gelir; sınama da oradadır (python analiz/rapor_uret.py sina d00_giris ...).
"""
import csv, html, json, math, pathlib, re, sys
import rapor_uret as R
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Flowable, Frame, KeepTogether, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

YT = pathlib.Path("/usr/share/fonts/truetype")
for ad, yol in {"L": "liberation/LiberationSans-Regular.ttf", "LB": "liberation/LiberationSans-Bold.ttf", "LI": "liberation/LiberationSans-Italic.ttf",
                "LBI": "liberation/LiberationSans-BoldItalic.ttf", "M": "dejavu/DejaVuSansMono.ttf"}.items():
    pdfmetrics.registerFont(TTFont(ad, str(YT / yol)))
pdfmetrics.registerFontFamily("L", normal="L", bold="LB", italic="LI", boldItalic="LBI")
H = colors.HexColor
INK, INK2, IZGARA, EKSEN, MAVI = H(R.INK), H(R.INK2), H(R.IZGARA), H(R.EKSEN), H("#1b64be")
EN = A4[0] - 36 * mm
G = PS("g", fontName="L", fontSize=9.6, leading=14.2, textColor=INK, spaceAfter=6.5, allowWidows=0, allowOrphans=0)
def st(ad, **k): return PS(ad, parent=G, **k)
H1 = st("h1", fontName="LB", fontSize=21, leading=25, spaceAfter=16)
NO = st("no", fontSize=10, leading=13, textColor=INK2, spaceAfter=5)
H2 = st("h2", fontName="LB", fontSize=12.8, leading=16, spaceBefore=11, spaceAfter=5, keepWithNext=1)
LI = st("li", leftIndent=17, bulletIndent=3, spaceAfter=4)
OZ = st("oz", spaceAfter=0)
SB = st("sb", fontName="LB", fontSize=9.8, leading=13, spaceAfter=1.5)
SA = st("sa", fontSize=8.5, leading=11.5, textColor=INK2, spaceAfter=5)
SK = st("sk", fontSize=7.7, leading=10.6, textColor=INK2, spaceBefore=4, spaceAfter=0)
TH, THS = st("th", fontName="LB", fontSize=8.5, leading=11, spaceAfter=0), st("ths", fontName="LB", fontSize=8.5, leading=11, spaceAfter=0, alignment=TA_RIGHT)
TD, TDS = st("td", fontSize=8.6, leading=11.2, spaceAfter=0), st("tds", fontSize=8.6, leading=11.2, spaceAfter=0, alignment=TA_RIGHT)


R.ULKE_RENK["AB-27"] = 6      # AB her şekilde aynı renk


# ---------- çizim ----------
def eksen_adim(lo, hi, n=5):
    ham = (hi - lo) / n or 1
    us = 10 ** math.floor(math.log10(ham))
    adim = next(k * us for k in (1, 2, 2.5, 5, 10) if k * us >= ham * .999)
    a = math.floor(lo / adim + 1e-9) * adim
    t = [a]
    while t[-1] < hi - 1e-9 * adim: t.append(t[-1] + adim)
    return [round(x, 10) for x in t]


def sayi(x, b=1): return R.tr(x * (1 + 1e-12), b)      # 2,005 gibi tam yarımlar yukarı yuvarlansın
def et(v): return sayi(v, 0 if abs(v - round(v)) < 1e-9 else 1 if abs(v * 10 - round(v * 10)) < 1e-6 else 2)
def gen(s, p, f="L"): return pdfmetrics.stringWidth(s, f, p)


class Sekil(Flowable):
    """Bütün şekil türlerinin ortak tuvali; ölçüler punto."""
    def __init__(self, spec):
        super().__init__(); self.s = spec; self.width = EN * .94
        t = spec["tur"]; n = len(spec.get("satirlar", []))
        if t == "cizgi":
            self.lej = self.lejant([x["ad"] for x in spec["seriler"]], self.width) if len(spec["seriler"]) > 1 else []
            self.height = spec.get("yukseklik", 2.9) * 62 + 15 * len(self.lej)
        elif t == "kucuk":
            self.c = spec.get("sutun", 3); self.r = math.ceil(len(spec["paneller"]) / self.c)
            ad = [x["ad"] for x in spec["paneller"][0]["seriler"]]; self.lej = self.lejant(ad, self.width) if len(ad) > 1 else []
            self.height = self.r * 118 + 15 * len(self.lej)
        elif t == "cubuk": self.height = n * 17 + 18
        else: self.height = n * 17.5 + 36

    def wrap(self, *_): return self.width, self.height

    @staticmethod
    def lejant(adlar, en):
        sat, x = [[]], 0
        for i, a in enumerate(adlar):
            g = gen(a, 8.4) + 34
            if x + g > en and sat[-1]: sat.append([]); x = 0
            sat[-1].append((x, i, a)); x += g
        return sat

    def lej_ciz(self, renk, y):
        c = self.canv
        for k, sat in enumerate(self.lej):
            for x, i, a in sat:
                c.setStrokeColor(H(renk[i])); c.setLineWidth(2); c.line(x, y - 15 * k + 3, x + 13, y - 15 * k + 3)
                c.setFillColor(INK); c.setFont("L", 8.4); c.drawString(x + 18, y - 15 * k, a)

    def veri(self, s):
        d = R.sec(s).copy()
        if d.empty: raise ValueError(f"şekilde boş seri: {s}")
        d["t"] = d["period"].map(R.tarih)
        if d["t"].duplicated().any(): raise ValueError(f"şekilde dönem tekrarı: {s}")
        d = d.sort_values("t")
        return d.t.tolist(), (d["value"].astype(float) / self.s.get("bol", 1)).tolist()

    def cizgiler(self, seriler, renk, x0, y0, en, boy, tik, etiket, yil_ad=8, sol=True):
        c = self.canv; V = [self.veri(s) for s in seriler]
        t0, t1 = min(v[0][0] for v in V), max(v[0][-1] for v in V)
        X = lambda t: x0 + (t - t0) / (t1 - t0) * en
        Y = lambda v: y0 + (v - tik[0]) / (tik[-1] - tik[0]) * boy
        c.setLineCap(1); c.setLineJoin(1)
        for v in tik:
            c.setStrokeColor(EKSEN if v == tik[0] else IZGARA); c.setLineWidth(.6); c.line(x0, Y(v), x0 + en, Y(v))
            if sol: c.setFillColor(INK2); c.setFont("L", 7.8); c.drawRightString(x0 - 5, Y(v) - 2.7, et(v))
        nokta_yil = sorted({int(t) for v in V for t in v[0]})
        yil = nokta_yil if len(nokta_yil) <= 5 else [y for y in range(math.ceil(t0 - .2), math.floor(t1) + 1)]
        adim = max(1, math.ceil(len(yil) / yil_ad))
        for y in yil[(len(yil) - 1) % adim::adim]:
            c.setFillColor(INK2); c.setFont("L", 7.8); c.drawCentredString(X(max(y, t0)), y0 - 11, str(y))
        son = []
        for i in sorted(range(len(V)), key=lambda i: seriler[i].get("region") == "TR"):
            t, v = V[i]; c.setStrokeColor(H(renk[i])); c.setLineWidth(1.9)
            ara = sorted(b - a for a, b in zip(t, t[1:])); med = ara[len(ara) // 2] if ara else 1
            p = c.beginPath(); p.moveTo(X(t[0]), Y(v[0]))
            for k in range(1, len(t)):
                (p.moveTo if t[k] - t[k - 1] > max(2.6 * med, .3) and not self.s.get("bosluk_birlestir") else p.lineTo)(X(t[k]), Y(v[k]))
            c.drawPath(p)
            c.setFillColor(H(renk[i])); c.setStrokeColor(colors.white); c.setLineWidth(.9)
            for k in (range(len(t)) if len(t) <= 9 else [len(t) - 1]): c.circle(X(t[k]), Y(v[k]), 2.7, fill=1)
            son.append((Y(v[-1]), v[-1], i))
        if etiket:
            yer = []
            for y, v, i in sorted(son):
                yy = max(y, yer[-1][0] + 10.5) if yer else y
                yer.append((yy, v, i))
            for yy, v, i in yer:
                if len(son) > 1: c.setFillColor(H(renk[i])); c.setStrokeColor(colors.white); c.circle(x0 + en + 9, yy, 2.2, fill=1, stroke=0)
                c.setFillColor(INK); c.setFont("LB" if seriler[i].get("region") == "TR" and len(son) > 1 else "L", 8.2)
                c.drawString(x0 + en + (14 if len(son) > 1 else 6), yy - 2.8, sayi(v, self.s.get("basamak", 1)))

    def aralik(self, seriler, n=5):
        v = [x for s in seriler for x in self.veri(s)[1]]; lo, hi = min(v), max(v)
        if lo > 0 and (lo < .45 * hi or self.s.get("sifir")): lo = 0
        else: lo -= (hi - lo) * .08
        return eksen_adim(lo, hi, n)

    def draw(self):
        c, s, t = self.canv, self.s, self.s["tur"]
        if t == "cizgi":
            S = s["seriler"]; renk = R.renkler(S); tik = self.aralik(S)
            sol = max(gen(et(v), 7.8) for v in tik) + 7; ust = 15 * len(self.lej)
            if self.lej: self.lej_ciz(renk, self.height - 9)
            self.cizgiler(S, renk, sol, 15, self.width - sol - 42, self.height - 15 - ust - 8, tik, True)
        elif t == "kucuk":
            P = s["paneller"]; tik = self.aralik([x for p in P for x in p["seriler"]], 4)
            sol = max(gen(et(v), 7.8) for v in tik) + 7; ust = 15 * len(self.lej); hu = (self.width - sol) / self.c
            tek = all(len(p["seriler"]) == 1 for p in P)
            if self.lej: self.lej_ciz(R.SIRA, self.height - 9)
            for k, p in enumerate(P):
                x = sol + (k % self.c) * hu; y = self.height - ust - (k // self.c + 1) * 118
                c.setFillColor(INK); c.setFont("LB", 8.6); c.drawString(x, y + 106, p["ad"])
                self.cizgiler(p["seriler"], R.SIRA, x, y + 19, hu - (32 if tek else 30), 78, tik, tek, 4, k % self.c == 0)
        elif t == "cubuk":
            D = [(R.deger(x) / s.get("bol", 1), x) for x in s["satirlar"]]
            if s.get("sirala", True): D.sort(key=lambda z: -z[0])
            sol = max(gen(x["ad"], 8.4) for _, x in D) + 8
            lo, hi = min(0, min(v for v, _ in D)), max(0, max(v for v, _ in D)); tik = eksen_adim(lo, hi, 6)
            pay_s = 30 if lo < 0 else 0; en = self.width - sol - 36 - pay_s; lo, hi = min(tik[0], lo), tik[-1]
            X = lambda v: sol + pay_s + (v - lo) / (hi - lo) * en
            v_ = [bool(x.get("vurgu") or x.get("region") == "TR" and any(q.get("region") != "TR" for _, q in D)) for _, x in D]
            for v in tik:
                c.setStrokeColor(IZGARA); c.setLineWidth(.6); c.line(X(v), 15, X(v), self.height)
                c.setFillColor(INK2); c.setFont("L", 7.8); c.drawCentredString(X(v), 4, et(v))
            for k, (v, x) in enumerate(D):
                y = self.height - 17 * (k + 1) + 3
                c.setFillColor(H("#257de0") if v_[k] or not any(v_) else H("#b9bfc6")); a, b = sorted((X(0), X(v))); c.rect(a, y, max(b - a, .4), 10.6, stroke=0, fill=1)
                c.setFillColor(INK); c.setFont("LB" if v_[k] else "L", 8.4); c.drawString(0, y + 2.4, x["ad"])
                m = sayi(v, s.get("basamak", 1)); (c.drawString if v >= 0 else c.drawRightString)(X(v) + (4 if v >= 0 else -4), y + 2.4, m)
            c.setStrokeColor(EKSEN); c.setLineWidth(.9); c.line(X(0), 15, X(0), self.height)
        elif t == "nokta":
            b_ = s.get("bol", 1); D = [(R.deger({**x, **x["once"]}) / b_, R.deger({**x, **x["sonra"]}) / b_, x) for x in s["satirlar"]]
            D.sort(key=lambda z: -z[1]); sol = max(gen(x["ad"], 8.4) for *_, x in D) + 10
            hep = [v for a, b, _ in D for v in (a, b)]; tik = eksen_adim(min(0, min(hep)), max(hep), 6); en = self.width - sol - 34
            X = lambda v: sol + (v - tik[0]) / (tik[-1] - tik[0]) * en
            x = sol
            for ad, r in ((s["once_ad"], "#9aa3ad"), (s["sonra_ad"], "#257de0")):
                c.setFillColor(H(r)); c.circle(x + 4, self.height - 7, 3.2, stroke=0, fill=1); c.setFillColor(INK); c.setFont("L", 8.4); c.drawString(x + 11, self.height - 10, ad); x += gen(ad, 8.4) + 28
            for v in tik:
                c.setStrokeColor(IZGARA); c.setLineWidth(.6); c.line(X(v), 15, X(v), self.height - 18)
                c.setFillColor(INK2); c.setFont("L", 7.8); c.drawCentredString(X(v), 4, et(v))
            for k, (a, b, x) in enumerate(D):
                y = self.height - 18 - 17.5 * (k + .5); tr = x.get("region") == "TR" and any(q.get("region") != "TR" for *_, q in D)
                c.setStrokeColor(H("#cfd4da")); c.setLineWidth(2); c.line(X(a), y, X(b), y)
                for v, r, q in ((a, "#9aa3ad", 3), (b, "#257de0", 3.5)): c.setFillColor(H(r)); c.setStrokeColor(colors.white); c.setLineWidth(.8); c.circle(X(v), y, q, fill=1)
                c.setFillColor(INK); c.setFont("LB" if tr else "L", 8.4); c.drawString(0, y - 2.8, x["ad"])
                m = sayi(b, s.get("basamak", 1))
                if b >= a: c.drawString(X(b) + 7, y - 2.8, m)
                elif X(b) - 7 - gen(m, 8.4, "LB") > sol - 4: c.drawRightString(X(b) - 7, y - 2.8, m)
                else: c.drawString(X(a) + 7, y - 2.8, m)
        else: raise ValueError(f"bilinmeyen tür {t}")


def tablo(spec):
    """Hücre mantığı rapor_uret.tablo ile aynıdır; HTML çıktısı okunup reportlab tablosuna çevrilir, böylece değer seçimi tek yerde kalır."""
    h = R.tablo(spec); sat = re.findall(r"<tr( class=\"v\")?>(.*?)</tr>", h)
    T, vurgu = [], []
    for i, (v, ic) in enumerate(sat):
        hc = re.findall(r"<t[hd]( class=s)?>(.*?)</t[hd]>", ic); T.append([Paragraph(f"<b>{x}</b>" if v else x, (THS if s else TH) if i == 0 else (TDS if s else TD)) for s, x in hc])
        if v: vurgu.append(i)
    duz = [[re.sub("<.*?>", "", html.unescape(x)) for _, x in re.findall(r"<t[hd]( class=s)?>(.*?)</t[hd]>", ic)] for _, ic in sat]
    n = len(duz[0]); en = EN
    # sütun genişliği: en uzun hücreye, başlıkta en uzun sözcüğe göre
    ist = [max([gen(r[k], 8.6, "LB") for r in duz[1:]] + [max(gen(w, 8.5, "LB") for w in (duz[0][k] or " ").split() or [""])]) + 14 for k in range(n)]
    tercih = [max(ist[k], min(gen(duz[0][k], 8.5, "LB") + 14, 92)) for k in range(n)]
    kalan = en - sum(tercih[1:]); ilk = min(max(tercih[0], 0), kalan)
    if kalan < 90: ilk = 90
    ek = (en - ilk - sum(tercih[1:])) / max(1, n - 1)
    W = [ilk] + [w + ek for w in tercih[1:]]
    if n <= 3 and ilk < en * .5: W = [en * .5] + [en * .5 / (n - 1)] * (n - 1)
    t = Table(T, colWidths=W, repeatRows=1)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, 0), "BOTTOM"), ("VALIGN", (0, 1), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 1, H("#8b939c")), ("LINEBELOW", (0, 1), (-1, -1), .5, H("#e1e4e8")),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.6), ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5)]
                          + [("BACKGROUND", (0, i), (-1, i), H("#eff5fd")) for i in vurgu]))
    return t


# ---------- metin ----------
def satir_ici(t):
    t = html.escape(t.replace("’", "'"), quote=False)
    t = re.sub(r"`([^`]+)`", r'<font name="M" size="8.2">\1</font>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\s*" + R.ATIF.pattern, lambda m: f'<super rise="3.4" size="6.1"><font color="#1b64be">\u00a0{",".join(R.atiflar(m[0]))}</font></super>', t)


class Baslik(Paragraph):
    def __init__(self, metin, stil, duzey, ic): super().__init__(metin, stil); self.duzey, self.ic = duzey, ic


class Cizim(KeepTogether): pass


def bolum(ad, no, sayac):
    t = (R.BOLUM / f"{ad}.md").read_text(encoding="utf-8"); F, h2 = [PageBreak()], 0
    for b in re.split(r"\n\s*\n", re.sub(r"(```(?:sekil|tablo)\n.*?```)", r"\n\n\1\n\n", t, flags=re.S)):
        b = b.strip()
        if not b: continue
        if m := re.fullmatch(r"```(sekil|tablo)\n(.*?)\n?```", b, flags=re.S):
            spec = json.loads(m[2]); k = "s" if m[1] == "sekil" else "t"; sayac[k] += 1
            g = Sekil(spec) if k == "s" else tablo(spec)
            F.append(Cizim([Spacer(1, 6), Paragraph(f"{'Şekil' if k == 's' else 'Tablo'} {sayac[k]}. {html.escape(spec['baslik'], quote=False)}", SB), Paragraph(html.escape(spec.get("alt", ""), quote=False), SA), g,
                                   Paragraph(f"Kaynak: {html.escape(spec['kaynak'], quote=False)}." + (" " + html.escape(spec["not"], quote=False) if spec.get("not") else ""), SK), Spacer(1, 12)]))
        elif b.startswith("# "):
            if no: F.append(Paragraph(f"Bölüm {no}", NO))
            m = satir_ici(b[2:]); F.append(Baslik(m, H1, 0, (f"{no}. " if no else "") + m))
        elif b.startswith("## "):
            h2 += 1; m = (f"{no}.{h2} " if no else "") + satir_ici(b[3:]); gizli = re.search("Ters yöndeki|Veriden çıkmayan|İzlenecek", b)
            F += [CondPageBreak(30 * mm), Baslik(m, H2, 1 if no and not gizli else None, m)]
        elif b.startswith(">"):
            p = Table([[Paragraph(satir_ici(re.sub(r"^>\s?", "", b, flags=re.M).replace("\n", " ")), OZ)]], colWidths=[EN])
            p.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), H("#f3f6fa")), ("ROUNDEDCORNERS", [5] * 4), ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12), ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
            F += [p, Spacer(1, 12)]
        elif re.match(r"[-*] |\d+\. ", b):
            for x in re.split(r"\n(?=[-*] |\d+\. )", b):
                m = re.match(r"([-*]|\d+\.) (.*)", x, flags=re.S); F.append(Paragraph(satir_ici(m[2].replace("\n", " ")), LI, bulletText="•" if m[1] in "-*" else m[1]))
        else: F.append(Paragraph(satir_ici(b.replace("\n", " ")), G))
    return F


class Belge(BaseDocTemplate):
    def __init__(self, yol, liste):
        super().__init__(yol, pagesize=A4, leftMargin=19 * mm, rightMargin=17 * mm, topMargin=16 * mm, bottomMargin=17 * mm, title=liste["baslik"], subject=liste["alt"], author="Tekir çözüm planı", lang="tr")
        f = Frame(19 * mm, 17 * mm, EN, A4[1] - 33 * mm, 0, 0, 0, 0)
        self.addPageTemplates([PageTemplate("kapak", [f], onPage=self.kapak, autoNextPageTemplate="ic"), PageTemplate("ic", [f], onPage=self.alt)]); self.l = liste; self.n = 0
    def beforeDocument(self): self.n = 0
    def handle_flowable(self, F):
        # sayfaya sığmayan şekil ya da tablo, aynı kısmın sonraki paragraflarının arkasına geçer; sayfa sonu boş kalmaz
        if F and isinstance(F[0], Cizim) and len(F) > 1:
            y = self.frame; h = sum(x.wrap(EN, 10000)[1] + x.getSpaceBefore() + x.getSpaceAfter() for x in F[0]._content)
            bos = y._y - y._y1p; duz = lambda k: len(F) > k and type(F[k]) is Paragraph and F[k].style.name in ("g", "li")
            if h > bos:
                if duz(1): F[0], F[1] = F[1], F[0]
                elif bos > 70 * mm and len(F) > 3 and isinstance(F[1], CondPageBreak) and isinstance(F[2], Baslik) and F[2].duzey == 1 and duz(3): F[:4] = F[1:4] + F[:1]
        super().handle_flowable(F)
    def alt(self, c, d):
        c.setFont("L", 7.4); c.setFillColor(H("#777777")); c.drawString(19 * mm, 9 * mm, self.l["baslik"]); c.drawRightString(A4[0] - 17 * mm, 9 * mm, str(d.page))
    def kapak(self, c, d):
        for m, s, y in ((self.l["baslik"], PS("k", fontName="LB", fontSize=33, leading=39, textColor=INK), 215 * mm), (self.l["alt"], PS("ka", fontName="L", fontSize=12.5, leading=18.5, textColor=H("#444444")), 174 * mm), (self.l["kunye"], PS("kk", fontName="L", fontSize=9.5, leading=14, textColor=INK2), 42 * mm)):
            p = Paragraph(m, s); w, h = p.wrap(135 * mm if s.name == "ka" else EN, 300); p.drawOn(c, 19 * mm, y - h + (20 * mm if s.name == "k" else 0))
        self.alt(c, d)
    def afterFlowable(self, f):
        if isinstance(f, Baslik):
            self.n += 1; k = f"b{self.n}"; self.canv.bookmarkPage(k); m = re.sub("<.*?>", "", f.ic)
            self.canv.addOutlineEntry(html.unescape(m), k, 0 if f.duzey == 0 else 1, closed=1)
            if f.duzey is not None: self.notify("TOCEntry", (f.duzey, f.ic, self.page, k))


def main():
    liste = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")); cik = pathlib.Path(sys.argv[2])
    ic = TableOfContents(dotsMinLevel=9); ic.levelStyles = [st("i1", fontName="LB", fontSize=9.6, leading=13, spaceBefore=6, spaceAfter=0, rightIndent=20), st("i2", fontSize=9, leading=13.6, leftIndent=16, spaceAfter=0, textColor=H("#444444"), rightIndent=20)]
    F = [Spacer(1, 1), PageBreak(), Paragraph("İçindekiler", H1), ic]; no, sayac, kayit = 0, {"s": 0, "t": 0}, {}
    for b in liste["bolumler"]:
        n = None if b.get("numarasiz") else (no := no + 1)
        o = R.olgular(b["ad"]); hata = R.olgu_sina(o)
        if hata: raise SystemExit("\n".join(hata))
        for i, x in o.items():
            if b["ad"][1:3] != "00": kayit[i] = (b["ad"], x)
        F += bolum(b["ad"], n, sayac)
    d = Belge(str(cik), liste); d.multiBuild(F); print(cik, d.page, "sayfa", sayac, len(kayit), "olgu")
    if liste.get("olgu_csv"):
        with open(R.BOLUM / liste["olgu_csv"], "w", encoding="utf-8", newline="") as g:
            w = csv.writer(g, lineterminator="\n"); w.writerow("no,bolum,iddia,deger,hesap,dosya,gosterge,bolge,donem,satir_degerleri,kaynak".split(","))
            bir = lambda s, k: "; ".join(dict.fromkeys(str(z[k]) for z in s))
            for i, (ad, x) in kayit.items():
                s = x["satirlar"]; w.writerow([i, ad, x["iddia"], x["sonuc"], x.get("formul", ""), bir(s, "dosya"), bir(s, "indicator"), bir(s, "region"), bir(s, "period"), "; ".join(str(z["value"]) for z in s), x["kaynak"]])


if __name__ == "__main__":
    main()
