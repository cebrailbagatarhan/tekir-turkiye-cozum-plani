#!/usr/bin/env python3
"""Göç ve konut paketi şekilleri: rapor/sekiller/s22_goc.png, s23_konut.png (+ veri CSV)."""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

KOK = pathlib.Path(__file__).resolve().parent.parent
D = pd.read_csv(KOK / "veriler" / "goc-konut-2026-12-13.csv", dtype={"period": str})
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


def seri(ind, reg):
    x = D[(D.indicator == ind) & (D.region == reg)].set_index("period").value
    x.index = x.index.astype(int) if x.index.str.len().max() == 4 else x.index
    return x.sort_index()


def tl(v):
    return f"{v:,.0f}".replace(",", ".")


# 22. AB'de Türk vatandaşları: ilk oturum izinleri (gerekçeye göre) ve ilk kez sığınma başvurusu ------
IZ = "Türk vatandaşlarına verilen ilk oturum izni, "
q = pd.DataFrame({
    "aile": seri(IZ + "aile", "AB-27"), "egitim": seri(IZ + "eğitim", "AB-27"), "calisma": seri(IZ + "çalışma", "AB-27"),
    "siginma_ilk_basvuru": seri("Türk vatandaşlarının ilk kez sığınma başvurusu", "AB-27"),
}).loc[2014:2025]
fig, ax = plt.subplots(figsize=(10, 5.4))
for col, lab, c, ls in [("aile", "Aile birleşimi izni", S1, "-"), ("calisma", "Çalışma izni", S2, "-"),
                        ("egitim", "Eğitim izni", S3, "-"), ("siginma_ilk_basvuru", "İlk kez sığınma başvurusu", GRAY, "--")]:
    ax.plot(q.index, q[col] / 1000, color=c, ls=ls, marker="o", ms=3)
    son = q[col].iloc[-1] / 1000
    dy = {"egitim": -2.2, "calisma": 2.0}.get(col, 0)
    ax.text(2025.15, son + dy, f"{lab} {son:.1f}".replace(".", ","), color=c if c != GRAY else INK2, fontsize=8.5, va="center")
pk = q.siginma_ilk_basvuru.idxmax()
ax.annotate(f"{pk}: {q.siginma_ilk_basvuru.max() / 1000:.1f} bin".replace(".", ","), (pk, q.siginma_ilk_basvuru.max() / 1000),
            xytext=(pk - 3.3, 84), fontsize=8.5, color=INK2, arrowprops={"arrowstyle": "-", "color": GRAY})
ax.set_xlim(2014, 2028.3)
ax.set_xticks(range(2014, 2026, 2))
ax.set_ylabel("bin")
ax.set_title("AB-27'de Türk vatandaşları: ilk oturum izinleri ve sığınma başvuruları, bin", fontsize=10)
fig.suptitle("Çalışma izni 2023'ten beri geriliyor; eğitim ve aile izinleri rekorda, sığınma 2023 zirvesinin dörtte biri",
             x=0.01, ha="left", fontweight="bold", fontsize=10.5)
bitir(fig, "s22_goc", "Eurostat migr_resfirst, migr_asyappctza (AB-27, vatandaşlık: Türkiye)", q.reset_index(names="yil"))

# 23. Konut: piyasa kirası ödeyen kiracılarda aşırı konut maliyeti yükü; mülkiyet yapısı --------------
YK = "Konut maliyeti aşırı yükü, kiracı, piyasa kirası"
w = pd.DataFrame({r: seri(YK, r) for r in ["TR", "AB-27", "DE"]}).loc[2014:2025]
fig, axes = plt.subplots(1, 2, figsize=(11, 5), gridspec_kw={"width_ratios": [1.4, 1]})
ax = axes[0]
for r, lab, c in [("TR", "Türkiye", S2), ("AB-27", "AB-27", S1), ("DE", "Almanya", GRAY)]:
    s = w[r].dropna()
    ax.plot(s.index, s.values, color=c, marker="o", ms=3)
    ax.text(s.index[-1] + 0.2, s.iloc[-1], f"{lab} {s.iloc[-1]:.1f}".replace(".", ","), color=c if c != GRAY else INK2,
            fontsize=8.5, va="center")
ax.set_xlim(2014, 2027.6)
ax.set_xticks(range(2014, 2026, 2))
ax.set_ylim(0, 55)
ax.set_title("Gelirinin %40'ından fazlasını konuta veren kiracılar, %", fontsize=10)
ax.text(0, -0.13, "Piyasa kirası ödeyen hanelerde yaşayanlar", transform=ax.transAxes, fontsize=8, color=INK2)
ax = axes[1]
kal = [("Konut mülkiyet durumu: kiracı, piyasa kirası", "Piyasa kirasıyla kiracı"),
       ("Konut mülkiyet durumu: ev sahibi, kredili", "Kredili ev sahibi"),
       ("Ağır konut yoksunluğu", "Ağır konut yoksunluğu*")]
rows = []
for ind, lab in kal:
    x = D[(D.indicator == ind) & D.region.isin(["TR", "AB-27"])]
    per = x[x.region == "TR"].period.max()
    x = x[x.period == per].set_index("region").value
    rows.append({"gosterge": lab, "yil": per, "TR": x["TR"], "AB-27": x["AB-27"]})
b = pd.DataFrame(rows)
yv = range(len(b))
ax.barh([i + 0.2 for i in yv], b["TR"], height=0.38, color=S2, label="Türkiye")
ax.barh([i - 0.2 for i in yv], b["AB-27"], height=0.38, color=S1, label="AB-27")
for i, rr in b.iterrows():
    ax.text(rr["TR"] + 0.6, i + 0.2, f"{rr['TR']:.1f}".replace(".", ","), va="center", fontsize=8)
    ax.text(rr["AB-27"] + 0.6, i - 0.2, f"{rr['AB-27']:.1f}".replace(".", ","), va="center", fontsize=8)
ax.set_yticks(list(yv), [f"{g} ({y})" for g, y in zip(b.gosterge, b.yil)], fontsize=8.5)
ax.set_ylim(len(b) - 0.45, -1.0)
ax.grid(axis="y", visible=False)
ax.legend(frameon=False, fontsize=8.5, loc="upper left", ncol=2)
ax.set_title("Nüfus içindeki pay, %", fontsize=10)
ax.text(0, -0.13, "*Kalabalık konut + en az bir eksiklik (çatı, banyo, ışık)", transform=ax.transAxes, fontsize=7.5, color=INK2)
fig.suptitle("Kiracı yükü AB'nin iki katına yakın; konut kredisi kullanan az, ağır konut yoksunluğu beş kat",
             x=0.01, ha="left", fontweight="bold", fontsize=10.5)
v = w.reset_index(names="yil").melt(id_vars="yil", var_name="bolge", value_name="kira_yuku_piyasa_kiraci")
bitir(fig, "s23_konut", "Eurostat ilc_lvho07c, ilc_lvho02, ilc_mdho06a (TR verisi TÜİK Gelir ve Yaşam Koşulları Araştırması)",
      pd.concat([v, b.rename(columns={"gosterge": "gosterge_sag_panel"})], ignore_index=True))
