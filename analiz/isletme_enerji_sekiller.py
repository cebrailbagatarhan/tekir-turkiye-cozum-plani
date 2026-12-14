#!/usr/bin/env python3
"""İşletme ve enerji paketi şekilleri: rapor/sekiller/s24_isletme.png, s25_elektrik.png (+ veri CSV)."""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

KOK = pathlib.Path(__file__).resolve().parent.parent
D = pd.read_csv(KOK / "veriler" / "isletme-enerji-2026-12-14.csv", dtype={"period": str})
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
ULKE = {"TR": "Türkiye", "DE": "Almanya", "ES": "İspanya", "IT": "İtalya", "PL": "Polonya", "RO": "Romanya",
        "HU": "Macaristan", "BG": "Bulgaristan", "FR": "Fransa"}


def bitir(fig, ad, kaynak, veri):
    fig.text(0.01, 0.005, "Kaynak: " + kaynak, fontsize=7.5, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / f"{ad}.png")
    plt.close(fig)
    veri.to_csv(OUT / "veri" / f"{ad}.csv", index=False)
    print("✓", ad)


def seri(ind, reg="TR"):
    x = D[(D.indicator == ind) & (D.region == reg)].set_index("period").value
    return x.sort_index()


def v(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


# 24. İşletme demografisi -------------------------------------------------------------------------
dg, ol = seri("Girişim doğum oranı"), seri("Girişim ölüm oranı")
hk = D[(D.indicator == "3 yıllık hayatta kalma oranı") & (D.period == "2024")].set_index("region").value.sort_values()
fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={"width_ratios": [1.3, 1]})
ax = axes[0]
for s, lab, c in [(dg, "Doğum oranı", S1), (ol, "Ölüm oranı", S2)]:
    ax.plot(s.index.astype(int), s.values, color=c, marker="o", ms=3)
    ax.text(int(s.index[-1]) + 0.25, s.iloc[-1], f"{lab} {v(s.iloc[-1])} ({s.index[-1]})", color=c, fontsize=8.5, va="center")
ax.set_xlim(2011, 2028.2)
ax.set_xticks(range(2011, 2025, 2))
ax.set_ylim(8, 18)
ax.set_title("Türkiye: girişim doğum ve ölüm oranı, % aktif girişim", fontsize=10)
ax = axes[1]
renk = [S2 if r == "TR" else S1 for r in hk.index]
ax.barh([ULKE[r] for r in hk.index], hk.values, color=renk, height=0.62)
for i, x in enumerate(hk.values):
    ax.text(x + 0.6, i, v(x), va="center", fontsize=8)
ax.set_xlim(0, 70)
ax.grid(axis="y", visible=False)
ax.set_title("3 yıl hayatta kalma oranı, % (2021'de doğanlar)", fontsize=10)
fig.suptitle("Türkiye'de girişim çok kuruluyor, çok kapanıyor: üç yılda yaklaşık yarısı kapanıyor",
             x=0.01, ha="left", fontweight="bold", fontsize=10.5)
veri = pd.concat([pd.DataFrame({"yil": dg.index, "dogum_orani": dg.values}).merge(
    pd.DataFrame({"yil": ol.index, "olum_orani": ol.values}), how="outer"),
    hk.rename("hayatta_kalma_3yil_2024").rename_axis("ulke").reset_index()], ignore_index=True)
bitir(fig, "s24_isletme", "Eurostat bd_size (TR verisi TÜİK İş Kayıtları); hayatta kalma oranı Dot hesaplaması", veri)

# 25. Elektrik üretim karışımı ---------------------------------------------------------------------
P = "Brüt elektrik üretimi, "
gr = {"Kömür ve linyit": ["kömür ve linyit"], "Doğal gaz": ["doğal gaz"], "Hidroelektrik": ["hidroelektrik"],
      "Rüzgâr": ["rüzgâr"], "Güneş": ["güneş (fotovoltaik)", "güneş (termal)"],
      "Jeotermal ve biyokütle": ["jeotermal", "biyokütle ve yenilenebilir atık"]}
top = seri(P + "toplam").loc["2010":"2024"]
pay = pd.DataFrame({k: sum(seri(P + s).loc["2010":"2024"] for s in ks) for k, ks in gr.items()}).div(top, axis=0) * 100
pay["Diğer"] = 100 - pay.sum(axis=1)
renk = ["#5b5b5b", S2, S1, S3, "#f2b705", "#8e6bd6", "#d0d0d0"]
fig, axes = plt.subplots(1, 2, figsize=(11.5, 5), gridspec_kw={"width_ratios": [1.25, 1]})
ax = axes[0]
yil = pay.index.astype(int)
ax.stackplot(yil, pay.T.values, colors=renk, linewidth=0)
alt = 0
for k, c in zip(pay.columns, renk):
    son = pay[k].iloc[-1]
    if son > 2.5:
        ax.text(2024.3, alt + son / 2, f"{k} {v(son, 0)}", fontsize=8, va="center", color=INK)
    alt += son
ax.set_xlim(2010, 2028.6)
ax.set_ylim(0, 100)
ax.set_xticks(range(2010, 2025, 2))
ax.grid(axis="x", visible=False)
ax.set_title("Türkiye: brüt elektrik üretiminde kaynak payı, % (etiketler 2024)", fontsize=10)
M = "Net elektrik üretimi, aylık, "
ays = [f"{{}}-{i:02d}" for i in range(1, 8)]
kal = ["kömür", "doğal gaz", "hidroelektrik", "rüzgâr", "güneş"]
a25 = {k: seri(M + k).loc[[a.format(2025) for a in ays]].sum() / 1000 for k in kal}
a26 = {k: seri(M + k).loc[[a.format(2026) for a in ays]].sum() / 1000 for k in kal}
ax = axes[1]
yv = range(len(kal))
ax.barh([i - 0.2 for i in yv], [a25[k] for k in kal], height=0.38, color=GRAY, label="Ocak–Temmuz 2025")
ax.barh([i + 0.2 for i in yv], [a26[k] for k in kal], height=0.38, color=S1, label="Ocak–Temmuz 2026")
for i, k in enumerate(kal):
    ax.text(max(a25[k], a26[k]) + 1, i, f"{a26[k] / a25[k] * 100 - 100:+.0f}%".replace("-", "−"), va="center", fontsize=8.5,
            color=S2 if a26[k] < a25[k] else S3, fontweight="bold")
ax.set_yticks(list(yv), [k.capitalize() for k in kal])
ax.set_ylim(len(kal) - 0.4, -1.2)
ax.set_xlim(0, 78)
ax.grid(axis="y", visible=False)
ax.legend(frameon=False, fontsize=8.5, loc="upper right", ncol=2)
ax.set_title("Net üretim, TWh: 2026'nın ilk 7 ayı", fontsize=10)
fig.suptitle("Kömür payı 10 yılda arttı; 2026'da hidroelektrik doğal gazın yerini aldı",
             x=0.01, ha="left", fontweight="bold", fontsize=10.5)
veri = pd.concat([pay.round(2).reset_index(names="yil"),
                  pd.DataFrame({"kaynak": kal, "oca_tem_2025_twh": [a25[k] for k in kal],
                                "oca_tem_2026_twh": [a26[k] for k in kal]})], ignore_index=True)
bitir(fig, "s25_elektrik", "Eurostat nrg_bal_peh, nrg_cb_pem (TR verisi ETKB/TÜİK); paylar Dot hesaplaması", veri)
