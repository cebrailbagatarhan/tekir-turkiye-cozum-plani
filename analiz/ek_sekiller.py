#!/usr/bin/env python3
"""Ek veri paketi şekilleri: rapor/sekiller/s16_bolgeler.png, s17_guven_oncu.png (+ veri CSV)."""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

KOK = pathlib.Path(__file__).resolve().parent.parent
D = pd.read_csv(KOK / "veriler" / "ekonomi-ek-2026-12-13.csv")
OUT = KOK / "rapor" / "sekiller"
(OUT / "veri").mkdir(parents=True, exist_ok=True)
S1, S2, S3 = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, AXIS, GRAY = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#a8a8a8"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": INK2, "axes.edgecolor": AXIS,
    "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "lines.linewidth": 2, "savefig.dpi": 200, "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
})


def bitir(fig, ad, kaynak, veri):
    fig.text(0.01, 0.005, "Kaynak: " + kaynak, fontsize=7.5, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / f"{ad}.png")
    plt.close(fig)
    veri.to_csv(OUT / "veri" / f"{ad}.csv", index=False)
    print("✓", ad)


# 16. Bölgeler: kişi başı gelir ve kadın istihdamı ---------------------------------------------
def yil_degeri(ind, per):
    x = D[(D.indicator == ind) & (D.period == per) & (D.region.str.match(r"^TR[0-9A-C]{2} "))][["region", "value"]]
    return x.set_index("region").value


g = yil_degeri("Kişi başı GSYH, SAGP, AB-27=100", "2024")
k = yil_degeri("İstihdam oranı, kadın, 20-64", "2025")
q = pd.DataFrame({"gsyh_ab100_2024": g, "kadin_istihdam_2025": k}).dropna().sort_values("gsyh_ab100_2024")
q.index = [r.split(" ", 1)[1] if len(r.split(" ", 1)[1]) < 34 else r.split(" ", 1)[1][:32] + "…" for r in q.index]
tr_g = D[(D.indicator == "Kişi başı GSYH, SAGP, AB-27=100") & (D.region == "TR") & (D.period == "2024")].value.iloc[0]
tr_k = D[(D.indicator == "İstihdam oranı, kadın, 20-64") & (D.region == "TR") & (D.period == "2025")].value.iloc[0]
fig, axes = plt.subplots(1, 2, figsize=(11, 7.2), sharey=True)
renk = [S2 if i.startswith("Antalya") else S1 for i in q.index]
for ax, col, ttl, ref, lab in [(axes[0], "gsyh_ab100_2024", "Kişi başı GSYH, SAGP, AB-27=100 (2024)", tr_g, "Türkiye"),
                               (axes[1], "kadin_istihdam_2025", "Kadın istihdam oranı, 20–64 yaş, % (2025)", tr_k, "Türkiye")]:
    ax.barh(q.index, q[col], color=renk, height=0.62)
    ax.axvline(ref, color=INK2, lw=1, ls="--")
    ax.text(ref, len(q) - 0.2, f" {lab} {ref:.0f}".replace(".", ","), color=INK2, fontsize=8, va="bottom")
    for i, v in enumerate(q[col]):
        ax.text(v + 1, i, f"{v:.0f}", va="center", fontsize=7.5)
    ax.set_title(ttl, fontsize=10)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", labelsize=8)
fig.suptitle("Bölgeler arası fark büyük; Antalya bölgesi (turuncu) ortalamanın üstünde", x=0.01, ha="left", fontweight="bold")
bitir(fig, "s16_bolgeler", "Eurostat nama_10r_2gdp, lfst_r_lfe2emprt (TR verisi TÜİK; NUTS2)", q.reset_index(names="bolge"))

# 17. Güven ve öncü göstergeler --------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4))
vv = []
for ind, reg, renk_, ad in [("Ekonomik güven endeksi (ESI)", "TR", S1, "ESI, Türkiye"),
                            ("Ekonomik güven endeksi (ESI)", "AB-27", GRAY, "ESI, AB-27"),
                            ("OECD öncü göstergesi (CLI), genlik ayarlı", "TR", S2, "OECD CLI, Türkiye")]:
    s = D[(D.indicator == ind) & (D.region == reg) & (D.period >= "2022-01")].sort_values("period")
    t = pd.to_datetime(s.period)
    ax.plot(t, s.value, color=renk_, lw=2.2 if reg == "TR" else 1.4)
    dy = {"ESI, Türkiye": 6, "ESI, AB-27": -6}.get(ad, 0)
    ax.annotate(f"{ad} {s.value.iloc[-1]:.1f}".replace(".", ","), (t.iloc[-1], s.value.iloc[-1]), xytext=(4, dy),
                textcoords="offset points", va="center", fontsize=8.5)
    vv.append(s[["period", "value"]].rename(columns={"value": ad}).set_index("period"))
ax.axhline(100, color=AXIS, lw=1)
ax.axvline(pd.Timestamp("2026-02-28"), color=INK2, lw=1, ls=":")
ax.text(pd.Timestamp("2026-03-10"), ax.get_ylim()[0] + 0.5, "Savaş başlangıcı", fontsize=8, color=INK2)
ax.set_title("Güven ve öncü göstergeler (uzun dönem ortalaması = 100)")
ax.set_xlim(right=ax.get_xlim()[1] + 330)
bitir(fig, "s17_guven_oncu", "Avrupa Komisyonu iş ve tüketici anketleri (Eurostat ei_bssi_m_r2); OECD CLI",
      pd.concat(vv, axis=1).reset_index())

# 18. Reel kur ve kredi döngüsü (BIS) ---------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
r = D[D.indicator.str.startswith("Reel efektif döviz kuru (BIS")].sort_values("period")
t = pd.to_datetime(r.period)
axes[0].plot(t, r.value, color=S1)
axes[0].axhline(100, color=AXIS, lw=1)
for per, txt, dy in [("2018-07", "Tem 2018\n111,5", 6), ("2021-12", "Ara 2021: 70,7", -8), ("2026-10", "Eki 2026\n110,3", 6)]:
    v = r[r.period == per].value.iloc[0]
    axes[0].annotate(txt, (pd.Timestamp(per), v), xytext=(0, dy), textcoords="offset points", ha="center", fontsize=8,
                     va="bottom" if dy > 0 else "top")
axes[0].set_title("Reel efektif kur (2020=100; yukarı = TL değer kazanır)", fontsize=9.5)
axes[0].set_ylim(55, 190)
k = D[D.indicator.isin(["Özel sektöre kredi, GSYH % (BIS)", "Özel sektöre kredi, GSYH %, uzun dönem eğilim (BIS)"])]
for ind, renk_, ad in [("Özel sektöre kredi, GSYH % (BIS)", S1, "Kredi/GSYH"),
                       ("Özel sektöre kredi, GSYH %, uzun dönem eğilim (BIS)", GRAY, "Uzun dönem eğilim")]:
    s = k[k.indicator == ind].sort_values("period")
    tt = pd.PeriodIndex(s.period.str.replace("-", ""), freq="Q").to_timestamp()
    axes[1].plot(tt, s.value, color=renk_, lw=2.2 if renk_ == S1 else 1.5)
    axes[1].annotate(f"{ad} {s.value.iloc[-1]:.0f}", (tt[-1], s.value.iloc[-1]), xytext=(4, 0), textcoords="offset points",
                     va="center", fontsize=8.5)
axes[1].set_title("Özel sektöre kredi, GSYH % ve eğilimi", fontsize=9.5)
axes[1].set_xlim(right=pd.Timestamp("2031-06-01"))
v18 = pd.concat([r[["period", "value"]].rename(columns={"value": "reel_efektif_kur"}),
                 k.pivot_table(index="period", columns="indicator", values="value").reset_index()])
bitir(fig, "s18_kur_kredi", "BIS reel efektif döviz kuru (geniş sepet) ve kredi açığı veri setleri", v18)

# 19. Yaşam koşulları ve dijital: Türkiye – AB-27 (2025, %) --------------------------------------
gost = [("Yoksulluk veya sosyal dışlanma riski (AROPE), tüm nüfus", "Yoksulluk/sosyal dışlanma riski"),
        ("Yoksulluk veya sosyal dışlanma riski (AROPE), 18 yaş altı", "  …18 yaş altı"),
        ("Ciddi maddi ve sosyal yoksunluk, tüm nüfus", "Ciddi maddi ve sosyal yoksunluk"),
        ("Aşırı kalabalık konutta yaşayanlar, tüm nüfus", "Aşırı kalabalık konut"),
        ("Konut maliyeti aşırı yükü (harcanabilir gelirin %40'ından fazlası), tüm nüfus", "Konut maliyeti aşırı yükü"),
        ("Son 12 ayda internetten alışveriş yapan bireyler, 16–74 yaş", "İnternetten alışveriş"),
        ("Son 12 ayda internet kullanan bireyler, 16–74 yaş", "İnternet kullanımı")]
rows = []
for ind, ad in gost:
    x = D[(D.indicator == ind) & (D.period == "2025")].set_index("region").value
    rows.append((ad, x.get("TR"), x.get("AB-27")))
q = pd.DataFrame(rows, columns=["gosterge", "TR", "AB27"]).iloc[::-1]
fig, ax = plt.subplots(figsize=(9, 4.2))
y = range(len(q))
ax.hlines(y, q[["TR", "AB27"]].min(axis=1), q[["TR", "AB27"]].max(axis=1), color=GRID, lw=3)
ax.scatter(q.AB27, y, color=GRAY, s=55, zorder=3, label="AB-27")
ax.scatter(q.TR, y, color=S1, s=60, zorder=3, label="Türkiye")
for i, (t_, a_) in enumerate(zip(q.TR, q.AB27)):
    sag, sol = (t_, a_) if t_ >= a_ else (a_, t_)
    ax.text(sag + 1.5, i, f"{(t_ if t_ >= a_ else a_):.0f}", va="center", fontsize=8, color=INK if t_ >= a_ else INK2)
    ax.text(sol - 1.5, i, f"{(a_ if t_ >= a_ else t_):.0f}", va="center", ha="right", fontsize=8, color=INK2 if t_ >= a_ else INK)
ax.set_yticks(list(y), q.gosterge)
ax.set_xlim(0, 105)
ax.set_xlabel("% (2025)")
ax.grid(axis="y", visible=False)
ax.legend(frameon=False, loc="upper right", fontsize=8.5)
ax.set_title("Yaşam koşulları ve dijital erişim: Türkiye ve AB-27, 2025")
bitir(fig, "s19_yasam_kosullari", "Eurostat SILC (ilc_peps01n, ilc_mdsd11, ilc_lvho05a, ilc_lvho07a) ve BT kullanım araştırması (TR verisi TÜİK)", q)

# 20. Tarım: dünya payı ve gıda enflasyonu ------------------------------------------------------
T = pd.read_csv(KOK / "veriler" / "tarim-2026-12-13.csv")
pay = T[T.indicator.str.startswith("Dünya üretimindeki pay, ")].copy()
pay["urun"] = pay.indicator.str.replace("Dünya üretimindeki pay, ", "")
sira = T[T.indicator.str.startswith("Dünya üretim sıralaması, ")].copy()
sira["urun"] = sira.indicator.str.replace("Dünya üretim sıralaması, ", "")
q = pay.merge(sira[["urun", "value"]].rename(columns={"value": "sira"}), on="urun").sort_values("value").tail(14)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw={"width_ratios": [1, 1.15]})
ax = axes[0]
ax.barh(q.urun, q.value, color=[S2 if s == 1 else S1 for s in q.sira], height=0.62)
for i, (v, s) in enumerate(zip(q.value, q.sira)):
    ax.text(v + 0.8, i, f"%{v:.0f} (#{int(s)})".replace(".", ","), va="center", fontsize=7.8)
ax.set_title("Dünya üretimindeki pay ve sıra, 2024 (turuncu: 1.)", fontsize=9.5)
ax.grid(axis="y", visible=False)
ax.tick_params(axis="y", labelsize=8)
ax.set_xlim(0, 70)
ax = axes[1]
vv = []
for reg, renk_, ad in [("TR", S1, "Türkiye"), ("Dünya", GRAY, "Dünya medyanı")]:
    ind = "Gıda fiyat enflasyonu, yıllık (FAO)" if reg == "TR" else "Gıda fiyat enflasyonu, yıllık, dünya medyanı (FAO)"
    s = T[(T.indicator == ind) & (T.region == reg)].sort_values("period")
    t = pd.to_datetime(s.period)
    ax.plot(t, s.value, color=renk_, lw=2.2 if reg == "TR" else 1.6)
    ax.annotate(f"{ad} %{s.value.iloc[-1]:.1f}".replace(".", ","), (t.iloc[-1], s.value.iloc[-1]), xytext=(4, 0),
                textcoords="offset points", va="center", fontsize=8.5)
    vv.append(s[["period", "value"]].rename(columns={"value": ad}).set_index("period"))
ax.set_title("Gıda fiyat enflasyonu, yıllık %", fontsize=9.5)
ax.set_xlim(right=ax.get_xlim()[1] + 500)
fig.suptitle("Tarım: birkaç üründe dünya lideri, gıda enflasyonunda dünyadan çok uzak", x=0.01, ha="left", fontweight="bold")
bitir(fig, "s20_tarim", "FAOSTAT üretim (2024) ve tüketici fiyat endeksleri (TR verisi TÜİK); sıra ve pay Dot hesabı",
      pd.concat([q[["urun", "value", "sira"]].rename(columns={"value": "dunya_payi"}).set_index("urun"), pd.concat(vv, axis=1)]).reset_index())

# 21. Buğday dengesi: ithalat, un/makarna ihracatı ve OECD-FAO projeksiyonu -----------------------
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axes[0]
vv = []
for ind, renk_, ad in [("İthalat miktarı, buğday", S1, "Buğday ithalatı"), ("İhracat miktarı, buğday unu", S2, "Un ihracatı"),
                       ("İhracat miktarı, makarna", S3, "Makarna ihracatı")]:
    s = T[(T.indicator == ind) & (T.region == "TR")].sort_values("period")
    s = s.assign(yil=s.period.astype(int))
    ax.plot(s.yil, s.value / 1e6, color=renk_)
    ax.annotate(f"{ad} {s.value.iloc[-1] / 1e6:.1f}".replace(".", ","), (s.yil.iloc[-1], s.value.iloc[-1] / 1e6), xytext=(4, 0),
                textcoords="offset points", va="center", fontsize=8.5)
    vv.append(s.set_index("period").value.rename(ad))
ax.set_title("Buğday ithalatı ve un/makarna ihracatı, milyon ton", fontsize=9.5)
ax.set_xlim(2000, 2031)
ax = axes[1]
for olcu, renk_, ad in [("üretim", S1, "Üretim"), ("tüketim", INK2, "Tüketim"), ("ithalat", S2, "İthalat")]:
    s = T[T.indicator == f"OECD-FAO Görünümü: {olcu}, buğday"].sort_values("period")
    s = s.assign(yil=s.period.astype(int))
    gec, gel = s[s.yil <= 2025], s[s.yil >= 2025]
    ax.plot(gec.yil, gec.value / 1e6, color=renk_)
    ax.plot(gel.yil, gel.value / 1e6, color=renk_, ls="--")
    ax.annotate(f"{ad} {s.value.iloc[-1] / 1e6:.1f}".replace(".", ","), (s.yil.iloc[-1], s.value.iloc[-1] / 1e6), xytext=(4, 0),
                textcoords="offset points", va="center", fontsize=8.5)
    vv.append(s.set_index("period").value.rename(f"OECD-FAO {ad}"))
ax.axvline(2025.5, color=AXIS, lw=1, ls=":")
ax.text(2026, ax.get_ylim()[1] * 0.97, "projeksiyon", fontsize=8, color=INK2, va="top")
ax.set_title("Buğday: OECD-FAO dengesi ve 2035 projeksiyonu, milyon ton", fontsize=9.5)
ax.set_xlim(2015, 2038.5)
fig.suptitle("Türkiye buğday ithal edip un ve makarna olarak ihraç ediyor", x=0.01, ha="left", fontweight="bold")
bitir(fig, "s21_bugday", "FAOSTAT dış ticaret (TR verisi TÜİK); OECD-FAO Agricultural Outlook 2026-2035",
      pd.concat(vv, axis=1).reset_index().rename(columns={"index": "yil"}))
