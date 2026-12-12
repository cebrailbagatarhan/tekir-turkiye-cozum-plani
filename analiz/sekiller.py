#!/usr/bin/env python3
"""Rapor şekilleri: veriler/ekonomi-genis-2026-12-13.csv → rapor/sekiller/*.png

Renkler dataviz referans paletinden (doğrulandı: 3 slot, açık zemin, CVD ΔE ≥ 12,6).
Turuncu ve camgöbeği 3:1 kontrastın altında; bu yüzden her seri doğrudan etiketlenir
ve her şeklin verisi aynı adlı CSV olarak rapor/sekiller/veri/ altına yazılır.
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402
import pandas as pd  # noqa: E402

KOK = pathlib.Path(__file__).resolve().parent.parent
DF = pd.read_csv(KOK / "veriler" / "ekonomi-genis-2026-12-13.csv")
OUT = KOK / "rapor" / "sekiller"
(OUT / "veri").mkdir(parents=True, exist_ok=True)

S1, S2, S3 = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, AXIS, GRAY = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#a8a8a8"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": INK2,
    "axes.edgecolor": AXIS, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True, "axes.spines.top": False,
    "axes.spines.right": False, "axes.spines.left": False, "lines.linewidth": 2,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 200,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
})


def seri(ind, region="TR", source=None, status=None):
    x = DF[(DF.indicator == ind) & (DF.region == region)]
    if source:
        x = x[x.source.str.startswith(source)]
    if status:
        x = x[x.status == status]
    return x.sort_values("period")[["period", "value"]].drop_duplicates("period")


def bitir(fig, ad, kaynak, veri: pd.DataFrame):
    fig.text(0.01, 0.005, "Kaynak: " + kaynak, fontsize=7.5, color=INK2, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / f"{ad}.png")
    plt.close(fig)
    veri.to_csv(OUT / "veri" / f"{ad}.csv", index=False)
    print("✓", ad)


def etiket(ax, x, y, metin, renk=INK, **kw):
    ax.annotate(metin, (x, y), xytext=(4, 0), textcoords="offset points", va="center", fontsize=8.5, color=renk, **kw)


# 1. Enflasyon ve politika faizi --------------------------------------------------------------
tufe = seri("TÜFE yıllık değişim", source="TÜİK (TCMB")
tufe["t"] = pd.to_datetime(tufe.period)
faiz = seri("Bir hafta vadeli repo ihale faiz oranı (karar tarihi)")
faiz["t"] = pd.to_datetime(faiz.period)
faiz = pd.concat([faiz, pd.DataFrame({"period": ["2026-12-10"], "value": [36.0], "t": [pd.Timestamp("2026-12-10")]})])
fig, ax = plt.subplots(figsize=(9, 4.4))
t2 = tufe[tufe.t >= "2010-01-01"]
ax.plot(t2.t, t2.value, color=S1)
ax.step(faiz.t, faiz.value, where="post", color=S2)
son = t2.iloc[-1]
etiket(ax, son.t, son.value, f"TÜFE %{son.value:.2f}".replace(".", ","), INK)
etiket(ax, faiz.t.iloc[-1], 36, "Politika faizi %36", INK)
ax.scatter([pd.Timestamp("2026-12-31")], [24], marker="D", s=40, color=INK, zorder=5)
etiket(ax, pd.Timestamp("2026-12-31"), 24, "2026 ara hedefi %24")
ax.axvline(pd.Timestamp("2026-01-01"), color=INK2, lw=1, ls=":")
ax.text(pd.Timestamp("2026-02-15"), 80, "Ocak 2026:\nTÜFE bazı\n2003=100 →\n2025=100", ha="left", va="top", fontsize=8, color=INK2)
ax.set_title("Enflasyon ve politika faizi, 2010–2026")
ax.set_ylabel("%")
ax.set_xlim(pd.Timestamp("2010-01-01"), pd.Timestamp("2028-06-01"))
ax.legend(["TÜFE, yıllık", "Bir hafta vadeli repo (2010'dan)"], frameon=False, loc="upper left", fontsize=8.5)
v = t2[["period", "value"]].rename(columns={"value": "tufe_yillik"}).merge(
    faiz[["period", "value"]].rename(columns={"value": "politika_faizi_karar"}), how="outer", on="period")
bitir(fig, "s01_enflasyon_faiz", "TÜİK (TCMB tablosu), TCMB faiz kararları; ara hedef TCMB ER 2026-IV", v)

# 2. Enflasyon bileşenleri (HICP, Eurostat) -------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4.2))
vv = []
for ind, renk, ad in [("HICP yıllık değişim, hizmetler", S2, "Hizmetler"), ("HICP yıllık değişim, genel", S1, "Genel"),
                      ("HICP yıllık değişim, mallar", S3, "Mallar")]:
    s = seri(ind)
    s["t"] = pd.to_datetime(s.period)
    ax.plot(s.t, s.value, color=renk)
    etiket(ax, s.t.iloc[-1], s.value.iloc[-1], f"{ad} %{s.value.iloc[-1]:.1f}".replace(".", ","))
    vv.append(s[["period", "value"]].rename(columns={"value": ad}))
ax.set_title("Enflasyonun bileşimi: hizmetler hâlâ yapışkan (HICP, yıllık %)")
ax.set_xlim(right=ax.get_xlim()[1] + 90)
ax.set_ylabel("%")
ax.legend(["Hizmetler", "Genel", "Mallar"], frameon=False, loc="upper right", fontsize=8.5)
v = vv[0].merge(vv[1], on="period", how="outer").merge(vv[2], on="period", how="outer")
bitir(fig, "s02_enflasyon_bilesim", "Eurostat prc_hicp_minr (TR verisi TÜİK), ECOICOP 2", v)

# 3. Beklentiler ve hedef --------------------------------------------------------------------
b = pd.DataFrame({
    "olcu": ["Hanehalkı beklentisi (12 ay)", "Reel sektör beklentisi (12 ay)", "Gerçekleşme (Kasım 2026)",
             "TCMB 2026 yıl sonu tahmini", "Piyasa katılımcıları (12 ay)", "TCMB 2026 ara hedefi", "TCMB 2027 ara hedefi"],
    "deger": [43.24, 31.7, 30.08, 29.5, 24.04, 24, 21]})
fig, ax = plt.subplots(figsize=(9, 3.8))
renk = [S2 if "beklenti" in o.lower() or "katılımcı" in o.lower() else (S1 if "Gerçek" in o else GRAY) for o in b.olcu]
ax.barh(b.olcu[::-1], b.deger[::-1], color=renk[::-1], height=0.55)
for i, (o, d) in enumerate(zip(b.olcu[::-1], b.deger[::-1])):
    ax.text(d + 0.6, i, f"%{d:.1f}".replace(".", ","), va="center", fontsize=8.5)
ax.set_title("Beklentiler hedefin üzerinde; hanehalkı en karamsar")
ax.grid(axis="y", visible=False)
ax.set_xlabel("%")
ax.set_xlim(0, 50)
bitir(fig, "s03_beklentiler", "TCMB Sektörel Enflasyon Beklentileri (Kasım 2026), TCMB ER 2026-IV, TÜİK", b)

# 4. Büyüme uzun dönem -----------------------------------------------------------------------
g = seri("Reel GSYH büyümesi", source="Dünya Bankası")
g["period"] = g.period.astype(int)
p = seri("Reel GSYH büyümesi", source="IMF", status="kurum tahmini")
p["period"] = p.period.astype(int)
fig, ax = plt.subplots(figsize=(9, 4.2))
ax.bar(g.period, g.value, color=[S1 if x >= 0 else S2 for x in g.value], width=0.75)
ax.bar(p.period, p.value, color="white", edgecolor=S1, hatch="////", width=0.75, linewidth=0.8)
ort = g[g.period >= 2003].value.mean()
ax.axhline(ort, color=INK2, lw=1, ls="--")
ax.text(2031.8, ort, f" 2003–2025\n ort. %{ort:.1f}".replace(".", ","), color=INK2, fontsize=8.5, va="center", ha="left")
ax.set_xlim(1959, 2036)
ax.axhline(0, color=AXIS, lw=1)
ax.set_title("Reel GSYH büyümesi: 1961–2025 Dünya Bankası (TÜİK verisi), 2026+ IMF projeksiyonu (taralı)", fontsize=11)
ax.set_ylabel("%")
ax.grid(axis="x", visible=False)
v = pd.concat([g.assign(tur="gerçekleşme"), p.assign(tur="IMF tahmini")])
bitir(fig, "s04_buyume_uzun", "Dünya Bankası WDI (NY.GDP.MKTP.KD.ZG); IMF WEO DataMapper (2026+)", v)

# 5. Çeyreklik talep bileşenleri ------------------------------------------------------------
fig, axes = plt.subplots(1, 4, figsize=(10, 3.2), sharey=True)
vv = []
for ax, (ind, ad) in zip(axes, [("Reel GSYH", "GSYH"), ("Hanehalkı tüketimi", "Hanehalkı tüketimi"),
                                ("Gayrisafi sabit sermaye oluşumu", "Sabit yatırım"), ("Mal ve hizmet ihracatı", "İhracat")]):
    s = seri(f"{ind}, çeyreklik reel yıllık değişim")
    s = s[s.period >= "2023-Q1"]
    ax.bar(range(len(s)), s.value, color=[S1 if x >= 0 else S2 for x in s.value], width=0.7)
    ax.set_title(ad, fontsize=10)
    ax.set_xticks([0, len(s) - 1], [s.period.iloc[0], s.period.iloc[-1]], fontsize=7.5)
    ax.axhline(0, color=AXIS, lw=1)
    ax.grid(axis="x", visible=False)
    ax.text(len(s) - 1, s.value.iloc[-1] + (0.8 if s.value.iloc[-1] >= 0 else -0.8), f"{s.value.iloc[-1]:.1f}".replace(".", ","),
            ha="center", va="bottom" if s.value.iloc[-1] >= 0 else "top", fontsize=8)
    vv.append(s.rename(columns={"value": ad}).set_index("period"))
axes[0].set_ylabel("% (geçen yılın aynı çeyreğine göre)")
fig.suptitle("Talep bileşenleri, çeyreklik reel yıllık değişim", x=0.01, ha="left", fontweight="bold")
bitir(fig, "s05_ceyreklik_talep", "Eurostat namq_10_gdp (TR verisi TÜİK), zincirlenmiş hacim, arındırılmamış",
      pd.concat(vv, axis=1).reset_index())

# 6. Kişi başı gelir, akranlar ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4.4))
vv = []
ad = {"TR": "Türkiye", "PL": "Polonya", "RO": "Romanya", "MX": "Meksika", "BR": "Brezilya", "HU": "Macaristan", "ZA": "G. Afrika", "ID": "Endonezya"}
for r in ["PL", "RO", "HU", "MX", "BR", "ZA", "ID", "TR"]:
    s = seri("Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", r)
    s = s[s.period.astype(int) >= 2000]
    s["period"] = s.period.astype(int)
    tr = r == "TR"
    ax.plot(s.period, s.value / 1000, color=S1 if tr else GRAY, lw=2.4 if tr else 1.2, zorder=3 if tr else 2)
    kay = {"HU": 0.9, "RO": -0.9, "ID": 0.5, "ZA": -0.5}.get(r, 0)
    etiket(ax, s.period.iloc[-1], s.value.iloc[-1] / 1000 + kay, ad[r], INK if tr else INK2, fontweight="bold" if tr else None)
    vv.append(s.rename(columns={"value": ad[r]}).set_index("period"))
ax.set_title("Kişi başı GSYH (SAGP, 2021 sabit $, bin): Türkiye ve benzer gelirli ülkeler")
ax.set_ylabel("bin uluslararası $")
ax.set_xlim(2000, 2028.5)
bitir(fig, "s06_kisi_basi_akran", "Dünya Bankası WDI (NY.GDP.PCAP.PP.KD)", pd.concat(vv, axis=1).reset_index())

# 7. İşsizlik aylık + genç -------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 4))
vv = []
for ind, renk, ad_ in [("İşsizlik oranı, aylık, mevsimsellikten arındırılmış, toplam, 15-24", S2, "15-24 yaş"),
                       ("İşsizlik oranı, aylık, mevsimsellikten arındırılmış, kadın, 15+", S3, "Kadın 15+"),
                       ("İşsizlik oranı, aylık, mevsimsellikten arındırılmış, toplam, 15+", S1, "Toplam 15+")]:
    s = seri(ind)
    s["t"] = pd.to_datetime(s.period)
    ax.plot(s.t, s.value, color=renk)
    etiket(ax, s.t.iloc[-1], s.value.iloc[-1], f"{ad_} %{s.value.iloc[-1]:.1f}".replace(".", ","))
    vv.append(s[["period", "value"]].rename(columns={"value": ad_}).set_index("period"))
ax.set_title("İşsizlik oranı, aylık: ILOSTAT serisi (ILOSTAT'ın kendi mevsimsel arındırması)", pad=22)
ax.text(0.0, 1.02, "TÜİK'in resmî arındırılmış serisinden farklıdır (2026-Q3 genç, çeyreklik: ILOSTAT 14,39 – TÜİK 14,1); iki seri birleştirilmedi.",
        transform=ax.transAxes, fontsize=8, color=INK2, va="bottom")
ax.set_ylabel("%")
ax.set_xlim(right=ax.get_xlim()[1] + 500)
bitir(fig, "s07_issizlik", "ILOSTAT UNE_DEA1_SEX_AGE_RT_M (kaynak: TÜİK HİA)", pd.concat(vv, axis=1).reset_index())

# 8. Kayıt dışılık sektör -------------------------------------------------------------------
k = DF[DF.indicator.str.startswith("Kayıt dışı istihdam oranı, ") & (DF.period == "2025")][["indicator", "value"]]
k["sektor"] = k.indicator.str.replace("Kayıt dışı istihdam oranı, ", "")
k = k.sort_values("value")
fig, ax = plt.subplots(figsize=(9, 3.6))
ax.barh(k.sektor, k.value, color=[S1 if s != "tüm sektörler" else INK2 for s in k.sektor], height=0.55)
for i, d in enumerate(k.value):
    ax.text(d + 0.8, i, f"%{d:.1f}".replace(".", ","), va="center", fontsize=8.5)
ax.set_title("Kayıt dışı istihdam oranı, faaliyete göre, 2025 (ILO tanımı)")
ax.grid(axis="y", visible=False)
ax.set_xlim(0, 100)
bitir(fig, "s08_kayitdisi", "ILOSTAT EMP_NIFL_SEX_ECO_RT_A (kaynak: TÜİK HİA)", k[["sektor", "value"]])

# 9. Katılım: kadın-erkek ve akranlar --------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 3.8))
rows = []
for r in ["TR", "MX", "BR", "ID", "ZA", "RO", "PL", "HU"]:
    f_ = seri("Kadın işgücüne katılım oranı (15+, ILO modellenmiş)", r)
    m_ = seri("Erkek işgücüne katılım oranı (15+, ILO modellenmiş)", r)
    rows.append((ad[r], f_[f_.period == "2025"].value.iloc[0], m_[m_.period == "2025"].value.iloc[0]))
q = pd.DataFrame(rows, columns=["ulke", "kadin", "erkek"]).sort_values("kadin")
y = range(len(q))
ax.hlines(y, q.kadin, q.erkek, color=GRID, lw=3)
ax.scatter(q.kadin, y, color=S2, s=60, zorder=3, label="Kadın")
ax.scatter(q.erkek, y, color=S1, s=60, zorder=3, label="Erkek")
ax.set_yticks(list(y), q.ulke)
for i, (a_, b_) in enumerate(zip(q.kadin, q.erkek)):
    ax.text(a_ - 1.2, i, f"{a_:.0f}", ha="right", va="center", fontsize=8)
    ax.text(b_ + 1.2, i, f"{b_:.0f}", ha="left", va="center", fontsize=8)
ax.set_xlim(20, 90)
ax.set_title("İşgücüne katılım oranı, 15+, 2025: en büyük açık Türkiye'de")
ax.legend(frameon=False, loc="lower right", fontsize=8.5)
ax.grid(axis="y", visible=False)
ax.set_xlabel("%")
bitir(fig, "s09_katilim_cinsiyet", "Dünya Bankası WDI (ILO modellenmiş tahminleri)", q)

# 10. Cari denge ve enerji -------------------------------------------------------------------
c = seri("Cari işlemler dengesi, GSYH %", source="Dünya Bankası")
c["period"] = c.period.astype(int)
fig, ax = plt.subplots(figsize=(9, 4))
ax.bar(c.period, c.value, color=[S1 if x >= 0 else S2 for x in c.value], width=0.75)
for y_, v_ in [(2027, -1.9), (2028, -1.8), (2029, -1.6)]:
    ax.bar(y_, v_, color="white", edgecolor=S2, hatch="////", width=0.75, linewidth=0.8)
ax.axhline(0, color=AXIS, lw=1)
ax.set_title("Cari işlemler dengesi, GSYH %, ve OVP öngörüsü (taralı)")
ax.set_ylabel("% GSYH")
ax.grid(axis="x", visible=False)
bitir(fig, "s10_cari_denge", "Dünya Bankası WDI (BN.CAB.XOKA.GD.ZS); SBB/HMB OVP 2027-2029", c)

# 11. Kamu borcu ve açık (IMF), akranlar -----------------------------------------------------
rows = []
for r in ["TR", "PL", "RO", "HU", "MX", "BR", "ZA", "ID"]:
    d_ = seri("Genel yönetim brüt borcu, GSYH %", r)
    n_ = seri("Genel yönetim net borç verme/borçlanma, GSYH %", r)
    rows.append((ad[r], d_[d_.period == "2025"].value.iloc[0], n_[n_.period == "2025"].value.iloc[0]))
q = pd.DataFrame(rows, columns=["ulke", "borc", "denge"]).sort_values("borc")
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
for ax, col, ttl, lim in [(axes[0], "borc", "Brüt borç, GSYH %", (0, 100)), (axes[1], "denge", "Bütçe dengesi, GSYH %", (-10, 1))]:
    ax.barh(q.ulke, q[col], color=[S1 if u == "Türkiye" else GRAY for u in q.ulke], height=0.55)
    for i, d in enumerate(q[col]):
        ax.text(d + (1 if col == "borc" else -0.2), i, f"{d:.1f}".replace(".", ","), va="center", ha="left" if col == "borc" else "right", fontsize=8)
    ax.set_title(ttl, fontsize=10)
    ax.set_xlim(*lim)
    ax.grid(axis="y", visible=False)
fig.suptitle("Genel yönetim, 2025: borç ve açık akranların altında", x=0.01, ha="left", fontweight="bold")
bitir(fig, "s11_kamu_akran", "IMF WEO DataMapper (GGXWDG_NGDP, GGXCNL_NGDP)", q)

# 12. YZ benimseme --------------------------------------------------------------------------
rows = []
for bk in ["10-49 çalışan", "50-249 çalışan", "250+ çalışan", "10+ çalışan"]:
    t_ = seri(f"Yapay zekâ kullanan işletme oranı, {bk}", "TR")
    e_ = seri(f"Yapay zekâ kullanan işletme oranı, {bk}", "AB-27")
    rows.append((bk.replace(" çalışan", ""), t_[t_.period == "2025"].value.iloc[0], e_[e_.period == "2025"].value.iloc[0]))
q = pd.DataFrame(rows, columns=["buyukluk", "TR", "AB27"])
fig, ax = plt.subplots(figsize=(9, 3.8))
x = range(len(q))
ax.bar([i - 0.19 for i in x], q.TR, width=0.36, color=S1, label="Türkiye")
ax.bar([i + 0.19 for i in x], q.AB27, width=0.36, color=S2, label="AB-27")
for i, (a_, b_) in enumerate(zip(q.TR, q.AB27)):
    ax.text(i - 0.19, a_ + 1, f"{a_:.1f}".replace(".", ","), ha="center", fontsize=8)
    ax.text(i + 0.19, b_ + 1, f"{b_:.1f}".replace(".", ","), ha="center", fontsize=8)
ax.set_xticks(list(x), [f"{b} çalışan" for b in q.buyukluk])
ax.set_title("Yapay zekâ kullanan işletme oranı, 2025: Türkiye AB'nin üçte biri")
ax.set_ylabel("% işletme")
ax.legend(frameon=False, fontsize=8.5)
ax.grid(axis="x", visible=False)
bitir(fig, "s12_yz_benimseme", "Eurostat isoc_eb_ai (TR verisi TÜİK); finans dışı işletmeler", q)

# 13. Gini ------------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 3.8))
vv = []
for r, renk, ad_ in [("TR", S1, "Türkiye"), ("AB-27", S2, "AB-27")]:
    s = seri("Gini katsayısı (eşdeğer harcanabilir gelir, SILC)", r)
    s["period"] = s.period.astype(int)
    ax.plot(s.period, s.value, color=renk, marker="o", ms=4)
    etiket(ax, s.period.iloc[-1], s.value.iloc[-1], f"{ad_} {s.value.iloc[-1]:.1f}".replace(".", ","))
    vv.append(s.rename(columns={"value": ad_}).set_index("period"))
ax.set_title("Gelir eşitsizliği (Gini, 0–100): Türkiye AB'den belirgin yüksek")
ax.set_xlim(right=ax.get_xlim()[1] + 1.5)
ax.set_ylim(25, 50)
ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
bitir(fig, "s13_gini", "Eurostat ilc_di12 (TR verisi TÜİK Gelir ve Yaşam Koşulları Araştırması)", pd.concat(vv, axis=1).reset_index())

# 14. Kur ve enflasyon farkı: dolar kuru ve TÜFE endeksinin yıllık artışı ---------------------
kur = seri("Gösterge döviz kuru, USD/TL (döviz alış)")
kur["t"] = pd.to_datetime(kur.period)
kur["yillik"] = kur.value.pct_change(12) * 100
t3 = tufe.copy()
fig, ax = plt.subplots(figsize=(9, 4))
k2 = kur.dropna()
ax.plot(k2.t, k2.yillik, color=S2)
t4 = t3[t3.t >= k2.t.min()]
ax.plot(t4.t, t4.value, color=S1)
etiket(ax, k2.t.iloc[-1], k2.yillik.iloc[-1], f"USD/TL yıllık %{k2.yillik.iloc[-1]:.1f}".replace(".", ","))
etiket(ax, t4.t.iloc[-1], t4.value.iloc[-1] + 3, f"TÜFE %{t4.value.iloc[-1]:.1f}".replace(".", ","))
ax.set_title("Kurun yıllık değişimi enflasyonun altında: reel değerlenme sürüyor")
ax.set_ylabel("% yıllık")
ax.set_xlim(right=ax.get_xlim()[1] + 400)
ax.legend(["USD/TL, yıllık değişim", "TÜFE, yıllık"], frameon=False, loc="upper left", fontsize=8.5)
v = k2[["period", "value", "yillik"]].rename(columns={"value": "usd_tl", "yillik": "usd_tl_yillik_degisim"})
bitir(fig, "s14_kur_enflasyon", "TCMB gösterge kurları (ayın 15'inden sonraki ilk iş günü); TÜİK", v)

# 15. Sektör katma değer payları ve istihdam -----------------------------------------------
kd = DF[(DF.indicator.str.startswith("Brüt katma değer, ")) & (DF.period == "2024")][["indicator", "value", "note"]]
kd["nace"] = kd.note.str.extract(r"NACE ([A-Z0-9-]+|TOTAL)")
toplam = kd[kd.nace == "TOTAL"].value.iloc[0]
NACE_TR = {"A": "Tarım, ormancılık, balıkçılık", "B-E": "Sanayi (inşaat hariç)", "C": "  imalat (sanayinin içinde)",
           "F": "İnşaat", "G-I": "Ticaret, ulaştırma, konaklama", "J": "Bilgi ve iletişim", "K": "Finans ve sigorta",
           "L": "Gayrimenkul", "M_N": "Mesleki, bilimsel, idari hizmetler", "O-Q": "Kamu yönetimi, eğitim, sağlık",
           "R-U": "Kültür, sanat ve diğer hizmetler"}
kd = kd[kd.nace != "TOTAL"].copy()
kd["pay"] = kd.value / toplam * 100
kd["ad"] = kd.nace.map(NACE_TR).fillna(kd.nace)
kd = kd.sort_values("pay")
fig, ax = plt.subplots(figsize=(9, 4.4))
ax.barh(kd.ad, kd.pay, color=[GRAY if n == "C" else S1 for n in kd.nace], height=0.6)
for i, d in enumerate(kd.pay):
    ax.text(d + 0.4, i, f"%{d:.1f}".replace(".", ","), va="center", fontsize=8)
ax.set_title("Brüt katma değerin sektörel dağılımı, 2024 (gri: sanayinin alt kalemi)")
ax.grid(axis="y", visible=False)
ax.tick_params(axis="y", labelsize=8.5)
bitir(fig, "s15_sektor_kd", "Eurostat nama_10_a10 (TR verisi TÜİK), cari fiyatlar", kd[["nace", "ad", "value", "pay"]])
