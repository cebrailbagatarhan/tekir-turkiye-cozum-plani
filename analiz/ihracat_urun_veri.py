#!/usr/bin/env python3
"""Türkiye'nin mal ticareti: ürün × ülke yapısı, birim değer, AB pazar payı, ithalat bağımlılığı, teknoloji düzeyi.

Kullanım: python analiz/ihracat_urun_veri.py          (indir + süz + işle; ~3,2 GB indirir, ~10 GB geçici disk, ~10 dk)
          python analiz/ihracat_urun_veri.py --isle   (yalnız veriler/ham/ihracat_urun/ altındaki süzülmüş tablolardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-23)
          BACI zipleri BACI_KLASOR altına iner (varsayılan: geçici klasör, iş bitince silinir; elle verilen klasör silinmez)
Çıktı: veriler/ihracat-urun-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/ihracat_urun/  (BACI ve Comext'ten yalnız süzülmüş toplamlar)

Kaynaklar (hepsi kamuya açık):
  - CEPII BACI 202601 (Etalab 2.0): HS02 2005-2024 ana seri, HS17 ve HS22 sınama serileri
  - Eurostat Comext DS-045409: AB-27 ithalatı, HS2/HS4/CN8 (değer ve miktar)
Teknoloji düzeyi BACI'den, aşağıda açık yazılı HS4 listesiyle hesaplanır (OECD BTiGE/BTDIxE yeniden yayım izni belirsiz olduğu için alınmadı).
"""
import csv
import io
import json
import os
import pathlib
import shutil
import sys
import tempfile
import time
import urllib.request
import zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "ihracat_urun"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-23")
CIKTI = KOK / "veriler" / f"ihracat-urun-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "İhracat ve ithalatın ürün yapısı"

BACI = "https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS{}_V202601.zip"
COMEXT = "https://ec.europa.eu/eurostat/api/comext/dissemination/sdmx/2.1/data/ds-045409/"
ELLE = os.environ.get("BACI_KLASOR")
GECICI = pathlib.Path(ELLE or pathlib.Path(tempfile.gettempdir()) / "baci_202601")

# BACI sayısal ülke kodları
ULKE = {"TR": 792, "PL": 616, "RO": 642, "HU": 348, "DE": 276, "ES": 724, "IT": 380, "GR": 300, "CZ": 203, "BG": 100, "MX": 484, "BR": 76}
HARIC = (27, 71, 99)  # mineral yakıt, değerli metal/altın, sınıflanmamış
# Rusya'ya yaptırım sonrası olası transit güzergâhı: RU, BY, KZ, KG, UZ, TJ, TM, AM, GE, AZ
TRANSIT = [643, 112, 398, 417, 860, 762, 795, 51, 268, 31]
KORFEZ = [784, 368, 364]  # BAE, Irak, İran
AB27 = [40, 56, 100, 196, 203, 276, 208, 233, 724, 246, 251, 300, 191, 348, 372, 380, 440, 442, 428, 470, 528, 616, 620, 642, 752, 705, 703]
DONEM = {"2005-07": (2005, 2006, 2007), "2013-15": (2013, 2014, 2015), "2017-19": (2017, 2018, 2019), "2022-24": (2022, 2023, 2024)}
GECIS = (("2005-07", "2013-15"), ("2013-15", "2022-24"), ("2017-19", "2022-24"))
GRUP = {"Gıda ve tarım": range(1, 25), "Mineral, çimento, cevher": (25, 26), "Kimya ve ilaç": range(28, 39),
        "Plastik ve kauçuk": (39, 40), "Deri, ağaç, kâğıt": range(41, 50), "Dokuma ve ev tekstili": [*range(50, 61), 63],
        "Giyim": (61, 62), "Ayakkabı ve aksesuar": range(64, 68), "Taş, seramik, cam": range(68, 71), "Demir-çelik": (72, 73),
        "Diğer metaller": range(74, 84), "Makine": (84,), "Elektrikli ve elektronik": (85,), "Otomotiv": (87,),
        "Uçak, gemi, demiryolu": (86, 88, 89), "Optik ve tıbbi alet": (90, 91, 92), "Mobilya, silah, çeşitli": range(93, 98)}
H2G = {h: g for g, hs in GRUP.items() for h in hs}
# Teknoloji düzeyi: ISIC tabanlı OECD Ar-Ge yoğunluğu mantığının HS4'e kaba uyarlaması (yazarın listesi, resmî dönüşüm değil).
# Yüksek: ilaç (30), hava-uzay (88), bilgisayar, haberleşme, elektronik, ölçü ve optik aletler, saat.
YUKSEK = {*range(3001, 3100), *range(8801, 8900), 8470, 8471, 8473, *range(8517, 8530), 8532, 8533, 8534, 8540, 8541, 8542,
          *range(9001, 9034), *range(9101, 9200)} - {9003, 9004, 9018, 9019, 9020, 9021}
# Orta-yüksek: kimya, birincil plastik, sentetik kauçuk ve lif, makine, elektrikli teçhizat, taşıt, demiryolu, silah, tıbbi alet.
ORTAYUKSEK = {*range(2801, 3000), *range(3101, 3900), *range(3901, 3915), 4002, *range(5402, 5406), *range(5501, 5505), *range(8401, 8600),
              *range(8601, 8800), *range(9301, 9400), 9003, 9004, 9018, 9019, 9020, 9021} - YUKSEK


# ---------------------------------------------------------------- 1. indirme ve süzme
def getir(url, bas=None, deneme=4):
    for n in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(bas or {})}), timeout=170) as r:
                return r.read()
        except Exception:
            if n == deneme - 1:
                raise
            time.sleep(5 * (n + 1))


def baci_indir(hs):
    yol = GECICI / f"BACI_HS{hs}_V202601.zip"
    if not yol.exists():
        with urllib.request.urlopen(urllib.request.Request(BACI.format(hs), headers=UA), timeout=600) as r, open(yol, "wb") as f:
            shutil.copyfileobj(r, f, 1 << 22)


def oku(hs, y):
    """Bir yılın BACI akışları: i ihracatçı, j ithalatçı, k HS6, v bin USD, q ton."""
    o = GECICI / f"hs{hs}_{y}.npz"
    if not o.exists():
        with zipfile.ZipFile(GECICI / f"BACI_HS{hs}_V202601.zip").open(f"BACI_HS{hs}_Y{y}_V202601.csv") as h:
            d = pd.read_csv(h, dtype={"i": "int16", "j": "int16", "k": "int32", "v": "float32"}, na_values=["NA"], skipinitialspace=True)
        d["q"] = pd.to_numeric(d.q, errors="coerce").astype("float32")
        np.savez(o, **{c: d[c].to_numpy() for c in "ijkvq"})
    z = np.load(o)
    d = pd.DataFrame({c: z[c] for c in "ijkvq"})
    d["v"], d["q"] = d.v.astype(float), d.q.astype(float)
    return d


def hhi(v):
    s = v / v.sum()
    return 1e4 * (s ** 2).sum()


def gort(r, w):
    return float(np.exp(np.average(r, weights=w)))


def hhi_sinama(d, y):
    """Ürün HHI'si (HS6) yakıt ve altından yalnız biri dahilken; etkinin hangisinden geldiğini ayırır."""
    h2 = d.k // 10000
    o = []
    for ad, n in ULKE.items():
        z = dict(y=y, u=ad)
        for sut, dis in (("altinli", (27, 99)), ("yakitli", (71, 99))):
            z[sut] = hhi(d[(d.i == n) & ~h2.isin(dis)].groupby("k").v.sum())
        o.append(z)
    return pd.DataFrame(o)


def yil_ozeti(a):
    """Tek yıldan süzülen her şey: TR HS4, ortaklar, çeşitlilik, ithalat yoğunlaşması, göreli birim değer."""
    hs, y = a
    d = oku(hs, y)
    h2 = d.k // 10000
    cik = {}
    x4 = d.assign(h4=d.k // 100)
    dunya = x4.groupby("h4").v.sum().rename("dunya")
    tr = pd.concat([x4[x4.i == 792].groupby("h4").v.sum().rename("ihr"), x4[x4.j == 792].groupby("h4").v.sum().rename("ith"), dunya], axis=1)
    cik["hs4"] = tr.fillna(0).reset_index().assign(hs=hs, y=y)
    # HS4 başına TR ithalatının ilk beş kaynağı ve Çin'in dünya ihracatındaki payı
    if hs == "02":
        t = x4[x4.j == 792].groupby(["h4", "i"]).v.sum().reset_index().sort_values(["h4", "v"], ascending=[True, False])
        cik["kaynak"] = t.groupby("h4").head(5).assign(y=y)
        cik["cin4"] = x4[(x4.i == 156) & (x4.j != 792)].groupby("h4").v.sum().rename("cin").reset_index().assign(y=y)
        o = pd.concat([d[d.i == 792].groupby("j").v.sum().rename("ihr"), d[d.j == 792].groupby("i").v.sum().rename("ith")], axis=1)
        cik["ortak"] = o.fillna(0).rename_axis("ortak").reset_index().assign(y=y)
        # transit sınaması: ihracat toplamları ve TR'nin net ithalatçı olduğu HS6'larda bölgeye satış
        n = d[~h2.isin(HARIC)]
        tx = n[n.i == 792]
        mk = n[n.j == 792].groupby("k").v.sum()
        ihrk = tx.groupby("k").v.sum()
        net = mk.reindex(ihrk.index).fillna(0) > 2 * ihrk
        s = tx[tx.j.isin(TRANSIT)]
        cik["transit"] = pd.DataFrame([dict(y=y, dunya=n.v.sum(), ihr=tx.v.sum(), dunya_disi=n[~n.j.isin(TRANSIT)].v.sum(),
                                            transit=s.v.sum(), transit_net_ithal=s[s.k.map(net)].v.sum(),
                                            korfez=tx[tx.j.isin(KORFEZ)].v.sum(), ab27=d[(d.i == 792) & d.j.isin(AB27)].v.sum(),
                                            h27x=d[(d.i == 792) & (h2 == 27)].v.sum(), h71x=d[(d.i == 792) & (h2 == 71)].v.sum(),
                                            h27m=d[(d.j == 792) & (h2 == 27)].v.sum(), h71m=d[(d.j == 792) & (h2 == 71)].v.sum(),
                                            h71dunya=d[h2 == 71].v.sum(), tumdunya=d.v.sum())])
    ces, bag, uvs, uvg, tek = [], [], [], [], []
    nz = d[~h2.isin(HARIC)]
    h4 = nz.k // 100
    sinif = pd.Series(np.where(h4.isin(YUKSEK), "yuksek", np.where(h4.isin(ORTAYUKSEK), "ortayuksek", "diger")), index=nz.index)
    for ad, n in ULKE.items():
        z = dict(y=y, u=ad)
        for yon, b in (("ihr", nz.i == n), ("ith", nz.j == n)):
            q = nz.v[b].groupby(sinif[b]).sum()
            z.update({f"{yon}_toplam": q.sum(), f"{yon}_yuksek": q["yuksek"], f"{yon}_ortayuksek": q["ortayuksek"]})
        tek.append(z)
    for ad, n in ULKE.items():
        x, g = d[d.i == n], nz[nz.i == n]
        gk = g.groupby("k").v.sum()
        ces.append(dict(hs=hs, y=y, u=ad, hhi6=hhi(x.groupby("k").v.sum()), hhi6x=hhi(gk), hhi4x=hhi(g.groupby(g.k // 100).v.sum()),
                        ilk10=100 * gk.nlargest(10).sum() / gk.sum(), n1m=int((gk > 1000).sum()), hhij=hhi(x.groupby("j").v.sum()),
                        hhijx=hhi(g.groupby("j").v.sum()), ciftler=int((g.groupby(["j", "k"]).v.sum() > 100).sum())))
        m = nz[nz.j == n][["i", "k", "v"]]
        t = m.groupby("k").v.agg(["sum", "max"])
        t["hhi"] = (m.assign(s=(m.v / m.k.map(t["sum"])) ** 2).groupby("k").s.sum())
        t["i"] = m.loc[m.groupby("k").v.idxmax()].set_index("k").i
        yog = t[t["max"] > .5 * t["sum"]]
        cok = t[(t.hhi > .4) & (t["sum"] > gk.reindex(t.index).fillna(0))]
        T = t["sum"].sum()
        bag.append(dict(hs=hs, y=y, u=ad, tek50=100 * yog["sum"].sum() / T, tek50_cin=100 * yog[yog.i == 156]["sum"].sum() / T,
                        tek50_de=100 * yog[yog.i == 276]["sum"].sum() / T, tek50_ru=100 * yog[yog.i == 643]["sum"].sum() / T,
                        yogun=100 * cok["sum"].sum() / T, yogun_cin=100 * cok[cok.i == 156]["sum"].sum() / T,
                        cin=100 * m[m.i == 156].v.sum() / T, n_tek50_cin=int((yog[yog.i == 156]["sum"] > 1000).sum())))
    # göreli birim değer: aynı alıcı ülke ve aynı HS6 içinde ihracatçının USD/ton değeri ÷ diğer bütün satıcılarınki
    u = nz[nz.q.gt(0) & nz.v.gt(1)].copy()
    t = u.groupby(["j", "k"], sort=False)[["v", "q"]].transform("sum")
    with np.errstate(divide="ignore", invalid="ignore"):
        u["r"] = np.log(u.v / u.q / ((t.v - u.v) / (t.q - u.q)))
    cn = u[u.i == 156].assign(c=lambda z: z.v / z.q)[["j", "k", "c"]]
    for ad, n in {**ULKE, "CN": 156}.items():
        x = u[(u.i == n) & np.isfinite(u.r)]
        for sinir in (10, 3) if ad == "TR" else (10,):
            b = x[x.r.abs() < np.log(sinir)].sort_values("r")
            med = b.r.iloc[(b.v.cumsum() >= .5 * b.v.sum()).argmax()]
            uvs.append(dict(hs=hs, y=y, u=ad, sinir=sinir, ort=gort(b.r, b.v), ortanca=float(np.exp(med)), kapsam=b.v.sum() / nz[nz.i == n].v.sum()))
        if ad == "TR":
            b = x[x.r.abs() < np.log(10)]
            m = b.merge(cn, on=["j", "k"])
            rc = np.log(m.v / m.q / m.c)
            ok = rc.abs() < np.log(10)
            uvs.append(dict(hs=hs, y=y, u="TR/CN", sinir=10, ort=gort(rc[ok], m.v[ok]), ortanca=np.nan, kapsam=m.v[ok].sum() / nz[nz.i == n].v.sum()))
            for g, q in b.groupby((b.k // 10000).map(H2G)):
                uvg.append(dict(hs=hs, y=y, grup=g, ort=gort(q.r, q.v), deger=q.v.sum()))
    if hs == "02":
        # zincirleme fiyat için TR ve rakip birim değerleri saklanır
        b = u[(u.i == 792) & np.isfinite(u.r)][["j", "k", "v", "q", "r"]]
        b.assign(uv=b.v / b.q).to_pickle(GECICI / f"trbd_{y}.pkl")
    if hs == "02":
        cik["tek"] = pd.DataFrame(tek)
        cik["hhs"] = hhi_sinama(d, y)
    cik.update(ces=pd.DataFrame(ces), bag=pd.DataFrame(bag), uvs=pd.DataFrame(uvs), uvg=pd.DataFrame(uvg))
    return cik


def zincir():
    """TR birim değerindeki yıllık değişim eksi rakiplerinki (aynı alıcı, aynı HS6, iki yılda da var); iki yılın ortalama değer ağırlığı."""
    o, e, bak = [], None, {2: 100.0, 3: 100.0}
    for y in range(2005, 2025):
        d = pd.read_pickle(GECICI / f"trbd_{y}.pkl").set_index(["j", "k"])
        if e is not None:
            m = d.join(e, how="inner", rsuffix="0")
            tr_, fark = np.log(m.uv / m.uv0), m.r - m.r0
            w = (m.v / d.v.sum() + m.v0 / e.v.sum()) / 2
            satir_ = dict(y=y)
            for s in bak:
                ok = (tr_.abs() < np.log(s)) & (fark.abs() < np.log(s))
                bak[s] *= gort(fark[ok], w[ok])
                satir_[f"endeks{s}"], satir_[f"kapsam{s}"] = bak[s], w[ok].sum()
            o.append(satir_)
        else:
            o.append(dict(y=y, endeks2=100.0, endeks3=100.0, kapsam2=1.0, kapsam3=1.0))
        e = d
    return pd.DataFrame(o)


def pencere(donem):
    """Üç yıllık ortalama akışlar (HARIC fasılları yok)."""
    p = []
    for y in DONEM[donem]:
        d = oku("02", y)
        p.append(d[~(d.k // 10000).isin(HARIC)][["i", "j", "k", "v"]])
    return (pd.concat(p).groupby(["i", "j", "k"], sort=False).v.sum() / 3e6).reset_index()  # milyar USD


def ayristir(g):
    """Sabit pazar payı ayrıştırması ve yaygın/yoğun büyüme payları."""
    a, b = (pencere(x) for x in g)
    o, trg, trp = [], [], []
    for duzey in (6, 4):
        bol = 1 if duzey == 6 else 100
        A, B = (z.assign(k=z.k // bol).groupby(["i", "j", "k"], sort=False).v.sum() for z in (a, b))
        W0, W1 = (z.groupby(level=[1, 2]).sum() for z in (A, B))
        K0, K1 = (z.groupby(level=1).sum() for z in (W0, W1))
        r = K1.sum() / K0.sum() - 1
        for ad, n in ULKE.items():
            t = pd.concat([A.loc[n].rename("x0"), B.loc[n].rename("x1")], axis=1).fillna(0)
            t["w0"], t["w1"] = W0.reindex(t.index).fillna(0), W1.reindex(t.index).fillna(0)
            k0 = t.groupby(level=1).x0.sum()
            rk = (K1 / K0 - 1).reindex(k0.index).fillna(-1)
            bek = (t.x0 * (t.w1 / t.w0)).where(t.x0 > 0, 0.0)
            X0, X1 = t.x0.sum(), t.x1.sum()
            j0 = t.groupby(level=0).x0.sum()
            J0, J1 = W0.groupby(level=0).sum(), W1.groupby(level=0).sum()
            rj = (J1 / J0 - 1).reindex(j0.index).fillna(-1)
            o.append(dict(gecis="→".join(g), duzey=duzey, u=ad, x0=X0, x1=X1, buyume=100 * r, urun=100 * (rk * k0).sum() / X0 - 100 * r,
                          pazar=100 * (bek.sum() - X0 - (rk * k0).sum()) / X0, rekabet=100 * (X1 - bek.sum()) / X0,
                          pazar_once=100 * (rj * j0).sum() / X0 - 100 * r, urun_sonra=100 * (bek.sum() - X0 - (rj * j0).sum()) / X0,
                          pay0=100 * X0 / K0.sum(), pay1=100 * X1 / K1.sum()))
            if duzey == 6:
                esik = 1e-4  # 0,1 milyon USD
                p0, p1 = k0, t.groupby(level=1).x1.sum()
                ku = t.index.get_level_values(1)
                yeni_u = ku.map(p0) < esik
                eski_u = ku.map(p1) < esik
                f0, f1 = t.x0 >= esik, t.x1 >= esik
                d_ = t.x1 - t.x0
                o[-1].update(yeni_urun=100 * d_[yeni_u].sum() / X0, biten_urun=100 * d_[eski_u & ~yeni_u].sum() / X0,
                             yeni_pazar=100 * d_[~yeni_u & ~eski_u & ~f0 & f1].sum() / X0, biten_pazar=100 * d_[~yeni_u & ~eski_u & f0 & ~f1].sum() / X0,
                             suren=100 * d_[~yeni_u & ~eski_u & (f0 == f1)].sum() / X0)
            if ad == "TR":
                t["rek"] = t.x1 - bek
                q = t.groupby((t.index.get_level_values(1) // (10000 // bol)).map(H2G))[["x0", "x1", "rek"]].sum().rename_axis("grup").reset_index()
                trg.append(q.assign(gecis="→".join(g), duzey=duzey))
                q = t.groupby(level=0)[["x0", "x1", "rek"]].sum().rename_axis("ortak").reset_index()
                trp.append(q.assign(gecis="→".join(g), duzey=duzey))
    return pd.DataFrame(o), pd.concat(trg), pd.concat(trp)


SORGU = []


def comext(yol, **p):
    q = "&".join(["format=SDMX-CSV", *(f"{a}={b}" for a, b in p.items())])
    SORGU.append(f"{COMEXT}{yol}?{q}")
    d = pd.read_csv(io.BytesIO(getir(f"{COMEXT}{yol}?{q}")), dtype={"product": str, "TIME_PERIOD": str}, keep_default_na=False)
    return d.rename(columns={"product": "u", "partner": "p", "indicators": "g", "TIME_PERIOD": "t", "OBS_VALUE": "v"})[["u", "p", "g", "t", "v"]].astype({"v": float})


EXT, INT = "EXT_EU27_2020", "INT_EU27_2020"
AB_ISO = "AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()


def comext_uc_urun():
    """Çamaşır makinesi, sıcak yassı çelik ve kamyonda her yıl; AB içi satıcılar ve Romanya dahil."""
    d = comext(f"A.EU27_2020.TR+CN+RO+{EXT}+{INT}.8450+7208+8704.1.VALUE_IN_EUROS", startPeriod=2010, endPeriod=2025)
    d.assign(v=d.v / 1e6).pivot(index=["u", "p"], columns="t", values="v").round(3).to_csv(HAM / "comext_uc_urun.csv")


def comext_suz():
    h2 = "+".join(f"{h:02d}" for h in range(1, 100) if h not in (77, 98))
    # yıllık HS2
    ort = ["TR+CN+IN+VN+BD", "PK+MA+TN+EG+KR", "JP+US+GB+CH+RU", f"UA+XS+TW+{EXT}+{INT}"]
    with ThreadPoolExecutor(4) as h:
        d = pd.concat(h.map(lambda o: comext(f"A.EU27_2020.{o}.TOTAL+{h2}.1.VALUE_IN_EUROS", startPeriod=2005, endPeriod=2025), ort))
    d.assign(v=d.v.round(-3) / 1e6).pivot(index=["u", "p"], columns="t", values="v").round(3).to_csv(HAM / "comext_hs2_yillik.csv")
    # Ocak-Ekim HS2
    is_ = [(o, y) for y in (2025, 2026) for o in ("TR+CN+IN+VN+BD", f"{EXT}+MA+EG+GB")]
    with ThreadPoolExecutor(2) as h:
        d = pd.concat(h.map(lambda z: comext(f"M.EU27_2020.{z[0]}.TOTAL+{h2}.1.VALUE_IN_EUROS", startPeriod=f"{z[1]}-01", endPeriod=f"{z[1]}-10"), is_))
    assert d.t.nunique() == 20, sorted(d.t.unique())
    d = d.assign(y=d.t.str[:4]).groupby(["u", "p", "y"]).v.sum().unstack() / 1e6
    d.round(3).to_csv(HAM / "comext_hs2_ocak_ekim.csv")
    # miktar: €/kg ve ton için seçili fasıllar
    d = comext("A.EU27_2020.TR+CN+BD+VN+MA+EXT_EU27_2020.61+62+63+72+73+76+87.1.VALUE_IN_EUROS+QUANTITY_IN_100KG", startPeriod=2010, endPeriod=2025)
    d.assign(g=d.g.map({"VALUE_IN_EUROS": "eur", "QUANTITY_IN_100KG": "yuzkg"})).pivot(index=["u", "p", "t"], columns="g", values="v").round(0).to_csv(HAM / "comext_miktar.csv")
    # HS4: TR'den ithalatı 2019 ya da 2025'te 20 milyon avroyu geçen ürünler, bütün ortaklar
    t = pd.concat([comext("A.EU27_2020.TR..1.VALUE_IN_EUROS", startPeriod=y, endPeriod=y) for y in (2019, 2025)])
    t = t[(t.u.str.len() == 4) & t.u.str.isdigit() & (t.v > 2e7)]
    kod = "+".join(sorted(t.u.unique()))
    yil = (2010, 2015, 2019, 2021, 2022, 2023, 2024, 2025)
    with ThreadPoolExecutor(4) as h:
        d = pd.concat(h.map(lambda y: comext(f"A.EU27_2020..{kod}.1.VALUE_IN_EUROS", startPeriod=y, endPeriod=y), yil))
    d = d[~d.p.isin(AB_ISO)].assign(v=lambda z: z.v / 1e6).pivot(index=["u", "p"], columns="t", values="v").fillna(0)
    top = d.xs(EXT, level=1)
    oran = d.div(top.reindex(d.index.get_level_values(0)).to_numpy())
    p = d.index.get_level_values(1)
    d[(oran[["2019", "2025"]].max(axis=1) >= .02) | p.isin(["TR", EXT, INT, "CN", "GB", "RU"])].round(3).to_csv(HAM / "comext_hs4.csv")
    comext_uc_urun()
    # CN8 göreli birim değer
    o = []
    for y in (2010, 2015, 2017, 2019, 2021, 2022, 2023, 2024, 2025):
        with ThreadPoolExecutor(4) as h:
            X = dict(zip(("TR", "CN", EXT, INT), h.map(lambda q: comext(f"A.EU27_2020.{q}..1.VALUE_IN_EUROS+QUANTITY_IN_100KG", startPeriod=y, endPeriod=y), ("TR", "CN", EXT, INT))))
        X = {a: z[(z.u.str.len() == 8) & z.u.str.isdigit()].pivot(index="u", columns="g", values="v").set_axis(["q", "v"], axis=1) for a, z in X.items()}
        t = X["TR"]
        hk = t.index.str[:2].astype(int)
        t = t[~hk.isin(HARIC) & (t.v > 1e4)]
        for ad, q in (("AB dışı rakipler", EXT), ("Çin", "CN"), ("AB içi satıcılar", INT)):
            c = X[q].reindex(t.index)
            if q == EXT:
                c = c - t
            with np.errstate(divide="ignore", invalid="ignore"):
                r = np.log((t.v / t.q) / (c.v / c.q))
            ok = np.isfinite(r) & (r.abs() < np.log(10))
            z = pd.DataFrame({"r": r[ok], "v": t.v[ok], "g": [H2G[int(k[:2])] for k in t.index[ok]]})
            o.append(dict(y=y, rakip=ad, grup="toplam", ort=gort(z.r, z.v), kapsam=z.v.sum() / t.v.sum()))
            for g, w in z.groupby("g"):
                o.append(dict(y=y, rakip=ad, grup=g, ort=gort(w.r, w.v), kapsam=w.v.sum() / t.v[[H2G[int(k[:2])] == g for k in t.index]].sum()))
    pd.DataFrame(o).round(4).to_csv(HAM / "comext_birim_deger.csv", index=False)


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    GECICI.mkdir(parents=True, exist_ok=True)
    bas = time.strftime("%Y-%m-%d %H:%M", time.gmtime())
    if "--baci-atla" not in sys.argv:
        with ThreadPoolExecutor(3) as h:
            list(h.map(baci_indir, ("02", "17", "22")))
        ulke = pd.read_csv(zipfile.ZipFile(GECICI / "BACI_HS02_V202601.zip").open("country_codes_V202601.csv"), keep_default_na=False)
        ulke.to_csv(HAM / "baci_ulke_kodlari.csv", index=False)
        isler = [("02", y) for y in range(2005, 2025)] + [("17", y) for y in range(2018, 2025)] + [("22", y) for y in (2022, 2023, 2024)]
        with ProcessPoolExecutor(3) as h:
            R = list(h.map(yil_ozeti, isler))

        def yaz(ad, dosya, basamak=4):
            t = pd.concat([r[ad] for r in R if ad in r])
            t.round(basamak).to_csv(HAM / dosya, index=False)
        t = pd.concat([r["hs4"] for r in R])
        ana = t[t.hs == "02"].drop(columns="hs").round(0).astype(int)
        ana[(ana.ihr > 0) | (ana.ith > 0)].to_csv(HAM / "baci_tr_hs4.csv", index=False)
        sin = t[(t.hs != "02") & t.y.isin([2018, 2019, 2022, 2023, 2024])].round(0).astype({"ihr": int, "ith": int, "dunya": int})
        sin[sin.ihr > 1000].to_csv(HAM / "baci_tr_hs4_sinama.csv", index=False)
        k = pd.concat([r["kaynak"] for r in R if "kaynak" in r]).round(0).astype(int)
        k[k.y.isin([2005, 2010, 2015, 2019, 2021, 2022, 2023, 2024]) & (k.v > 500)].to_csv(HAM / "baci_tr_ithalat_kaynak.csv", index=False)
        c = pd.concat([r["cin4"] for r in R if "cin4" in r]).round(0).astype(int)
        c[c.y.isin([2015, 2022, 2023, 2024])].to_csv(HAM / "baci_cin_hs4.csv", index=False)
        yaz("ortak", "baci_tr_ortak.csv", 0)
        yaz("transit", "baci_tr_transit.csv", 0)
        yaz("tek", "baci_teknoloji.csv", 0)
        yaz("ces", "baci_cesitlilik.csv", 3)
        yaz("hhs", "baci_hhi_yakit_altin.csv", 3)
        yaz("bag", "baci_ithalat_yogunlasma.csv", 3)
        yaz("uvs", "baci_birim_deger.csv")
        yaz("uvg", "baci_birim_deger_grup.csv")
        zincir().round(4).to_csv(HAM / "baci_birim_deger_zincir.csv", index=False)
        A = [ayristir(g) for g in GECIS]
        for n, ad in enumerate(("baci_pazar_payi_ayristirma.csv", "baci_tr_rekabet_grup.csv", "baci_tr_rekabet_ortak.csv")):
            pd.concat([a[n] for a in A]).round(5).to_csv(HAM / ad, index=False)
        if not ELLE:
            shutil.rmtree(GECICI)
    comext_suz()
    (HAM / "KAYNAKLAR.txt").write_text("\n".join([
        f"İndirme: {bas} UTC. Ham klasörde kaynak dosyaların kendisi değil, analiz/ihracat_urun_veri.py ile süzülmüş toplamları durur.",
        "", "CEPII BACI, sürüm 202601 (Etalab 2.0): baci_*.csv", *("  " + BACI.format(h) for h in ("02", "17", "22")),
        "  Atıf: Gaulier, G. ve Zignago, S. (2010) BACI: International Trade Database at the Product-Level. CEPII Working Paper 2010-23.",
        "", "Eurostat Comext DS-045409: comext_*.csv (hs2_yillik: A...TOTAL+01..; hs2_ocak_ekim: M...; miktar: 61+62+..; uc_urun: 8450+7208+8704; hs4: tek yıl, bütün ortaklar; birim_deger: ortak..1)", *("  " + u for u in sorted(set(SORGU))),
        ""]), encoding="utf-8")



# ---------------------------------------------------------------- 2. adlar
AD2 = {1: "canlı hayvan", 2: "et", 3: "balık", 4: "süt, yumurta, bal", 7: "sebze", 8: "meyve ve kuruyemiş", 9: "kahve, çay, baharat", 10: "hububat",
       11: "un ve değirmencilik", 12: "yağlı tohum", 15: "yağlar", 17: "şekerleme", 18: "kakaolu ürün", 19: "makarna, bisküvi, unlu mamul",
       20: "sebze ve meyve konservesi", 21: "çeşitli gıda", 22: "içecek", 23: "yem ve küspe", 24: "tütün", 25: "tuz, taş, çimento", 26: "metal cevheri",
       27: "mineral yakıt", 28: "inorganik kimyasal", 29: "organik kimyasal", 30: "ilaç", 31: "gübre", 32: "boya", 33: "kozmetik", 34: "sabun ve deterjan",
       35: "nişasta ve yapıştırıcı", 38: "çeşitli kimyasal", 39: "plastik", 40: "kauçuk", 42: "deri eşya", 44: "ağaç ürünü", 47: "selüloz", 48: "kâğıt",
       52: "pamuk ve pamuklu kumaş", 54: "sentetik iplik", 55: "sentetik lif", 56: "dokunmamış kumaş", 57: "halı", 59: "teknik dokuma", 60: "örme kumaş",
       61: "örme giyim", 62: "dokuma giyim", 63: "ev tekstili", 64: "ayakkabı", 68: "işlenmiş taş", 69: "seramik", 70: "cam", 71: "altın ve mücevher",
       72: "demir-çelik", 73: "demir-çelik eşya", 74: "bakır", 76: "alüminyum", 79: "çinko", 82: "alet ve bıçak", 83: "çeşitli metal eşya",
       84: "makine", 85: "elektrikli ve elektronik", 87: "taşıt ve parçaları", 88: "hava taşıtı", 89: "gemi ve tekne", 90: "optik ve tıbbi alet",
       93: "silah ve mühimmat", 94: "mobilya ve aydınlatma", 95: "oyuncak ve spor", 96: "çeşitli mamul"}
# HS 2002 dört haneli başlıklar; kısa Türkçe adlar (resmî tarife metni değildir)
AD4 = {201: "sığır eti, taze", 207: "kanatlı eti", 302: "balık, taze", 303: "balık, donmuş", 304: "balık filetosu", 709: "diğer taze sebze", 713: "kuru baklagil",
       802: "fındık ve sert kabuklu", 805: "narenciye", 806: "üzüm", 809: "kayısı, kiraz, şeftali", 901: "kahve", 1001: "buğday", 1003: "arpa", 1101: "buğday unu", 1201: "soya fasulyesi",
       1206: "ayçiçeği tohumu", 1507: "soya yağı", 1511: "palm yağı", 1512: "ayçiçeği yağı", 1704: "şekerleme", 1801: "kakao çekirdeği", 1806: "çikolata",
       1902: "makarna", 1905: "bisküvi ve unlu mamul", 2008: "işlenmiş meyve ve kuruyemiş", 2009: "meyve suyu", 2106: "diğer gıda müstahzarı", 2208: "damıtık içki",
       2302: "kepek", 2303: "nişasta ve damıtma artığı", 2304: "soya küspesi", 2306: "ayçiçeği ve diğer küspe", 2309: "hayvan yemi", 2402: "sigara ve puro",
       2515: "mermer blok", 2523: "çimento", 2601: "demir cevheri", 2603: "bakır cevheri", 2610: "krom cevheri", 2707: "aromatik yağlar", 2809: "fosforik asit", 2836: "karbonatlar (soda külü)",
       2840: "borat", 2905: "asiklik alkoller", 2909: "eter ve türevleri", 2917: "polikarboksilik asit (PTA)", 3002: "aşı ve kan ürünü", 3004: "ilaç, dozlanmış", 3102: "azotlu gübre", 3402: "deterjan",
       3824: "kimyasal müstahzar", 3901: "etilen polimeri", 3902: "propilen polimeri", 3903: "stiren polimeri", 3904: "PVC", 3907: "poliester ve PET", 3917: "plastik boru", 3920: "plastik levha ve film",
       3921: "diğer plastik levha", 3923: "plastik ambalaj", 3924: "plastik mutfak eşyası", 3926: "diğer plastik eşya", 4009: "kauçuk hortum", 4011: "lastik, yeni",
       4016: "kauçuk parça", 4411: "lif levha (MDF)", 4703: "kimyasal odun hamuru", 4803: "temizlik kâğıdı", 4818: "hijyenik kâğıt, bez ve ped", 4819: "karton kutu", 5201: "pamuk, işlenmemiş",
       5205: "pamuk ipliği", 5402: "sentetik filament ipliği", 5407: "sentetik filament dokuma", 5503: "sentetik elyaf", 5603: "dokunmamış kumaş", 5702: "dokuma halı",
       5703: "tufte halı", 6006: "örme kumaş", 6103: "erkek örme takım ve pantolon", 6104: "kadın örme elbise ve pantolon", 6106: "kadın örme bluz", 6109: "tişört", 6110: "kazak ve hırka", 6115: "çorap",
       6203: "erkek dokuma takım ve pantolon", 6204: "kadın dokuma elbise ve pantolon", 6205: "erkek gömlek", 6206: "kadın bluz ve gömlek", 6211: "eşofman ve diğer giyim",
       6302: "çarşaf, havlu, masa örtüsü", 6802: "işlenmiş mermer", 6907: "seramik karo (6907+6908)", 6910: "seramik sağlık gereci", 7201: "pik demir", 7204: "hurda demir-çelik", 7207: "çelik yarı mamul",
       7208: "yassı çelik, sıcak haddelenmiş", 7209: "yassı çelik, soğuk haddelenmiş", 7210: "yassı çelik, kaplamalı", 7213: "filmaşin", 7214: "inşaat demiri ve çubuk",
       7216: "çelik profil", 7219: "paslanmaz yassı çelik", 7225: "alaşımlı yassı çelik", 7228: "alaşımlı çelik çubuk", 7305: "geniş çelik boru", 7306: "kaynaklı çelik boru", 7308: "çelik yapı ve aksamı",
       7318: "vida ve cıvata", 7326: "diğer demir-çelik eşya", 7403: "rafine bakır", 7408: "bakır tel", 7601: "alüminyum, ham", 7604: "alüminyum profil", 7606: "alüminyum levha",
       7607: "alüminyum folyo", 7610: "alüminyum yapı", 7901: "çinko, ham", 8302: "metal bağlantı ve donanım", 8403: "kalorifer kazanı", 8407: "benzinli motor", 8408: "dizel motor", 8409: "motor parçası",
       8411: "türbin ve jet motoru", 8412: "diğer motor (rüzgâr türbini dahil)", 8413: "sıvı pompası", 8414: "hava pompası, kompresör, fan", 8415: "klima",
       8418: "buzdolabı ve dondurucu", 8421: "filtre ve santrifüj", 8422: "bulaşık ve ambalaj makinesi", 8424: "püskürtme aleti", 8428: "asansör ve taşıma makinesi",
       8429: "iş makinesi", 8431: "iş makinesi parçası", 8450: "çamaşır makinesi", 8451: "kurutma ve ütü makinesi", 8467: "elektrikli el aleti", 8471: "bilgisayar",
       8474: "taş kırma ve karma makinesi", 8479: "özel işlevli makine", 8480: "kalıp", 8481: "vana ve musluk", 8483: "dişli ve mil", 8501: "elektrik motoru ve jeneratör", 8502: "jeneratör grubu",
       8503: "motor ve jeneratör parçası", 8504: "transformatör ve güç kaynağı", 8507: "akü ve pil", 8511: "ateşleme donanımı", 8516: "ısıtıcı, fırın, küçük ev aleti",
       8517: "telefon ve ağ cihazı", 8518: "hoparlör ve mikrofon", 8525: "cep telefonu, verici ve kamera", 8528: "televizyon ve monitör", 8529: "TV ve verici parçası", 8536: "şalter ve priz",
       8537: "elektrik panosu", 8541: "güneş hücresi ve yarı iletken", 8542: "tümleşik devre", 8544: "kablo", 8606: "yük vagonu", 8701: "traktör ve çekici", 8702: "otobüs ve minibüs", 8703: "otomobil",
       8704: "kamyon ve kamyonet", 8708: "taşıt parçası", 8710: "tank ve zırhlı araç", 8714: "bisiklet ve motosiklet parçası", 8716: "römork", 8802: "uçak ve helikopter",
       8803: "hava taşıtı parçası", 8901: "yük ve yolcu gemisi", 8903: "yat ve tekne", 8905: "özel amaçlı gemi", 9014: "seyir aleti", 9018: "tıbbi cihaz", 9102: "kol saati",
       9304: "diğer silah", 9306: "mühimmat", 9401: "koltuk ve oturma grubu", 9403: "mobilya", 9405: "aydınlatma", 9503: "oyuncak"}
# Comext güncel HS kullanır; HS 2002'den kapsamı farklı başlıkların adı
AD4_YENI = {8517: "telefon ve ağ cihazı (cep telefonu dahil)", 8525: "kamera ve verici", 8803: "hava taşıtı parçası (eski kod)", 6907: "seramik karo", 8807: "hava taşıtı parçası",
            9619: "bez ve ped", 4818: "tuvalet kâğıdı ve peçete", 8524: "ekran modülü", 8806: "insansız hava aracı"}

# ---------------------------------------------------------------- 3. işleme
satir = []
SRC = {"B": ("CEPII BACI 202601", "https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37"),
       "C": ("Eurostat Comext (DS-045409)", "https://ec.europa.eu/eurostat/databrowser/view/DS-045409/default/table")}
SON_YIL_NOT = "2024 BACI'de geçicidir"


def ekle(ind, bolge, donem, deger, birim, k, nt, durum=None):
    if deger is None or not np.isfinite(deger):
        return
    if durum is None:
        durum = "geçici (türetilmiş)" if k == "B" and "2024" in str(donem) else "gerçekleşme (türetilmiş)"
    src, url = SRC[k]
    satir.append((ind, bolge, str(donem), float(f"{deger:.6g}"), birim, durum, src, url, nt, TEMA))


def ham(ad, **k):
    return pd.read_csv(HAM / ad, keep_default_na=False, na_values=[""], **k)


SON, ONCE = DONEM["2022-24"], DONEM["2013-15"]
P_SON, P_ONCE = "2022-2024", "2013-2015"
YIL8 = (2005, 2010, 2015, 2019, 2021, 2022, 2023, 2024)


def kodlar():
    """BACI sayısal kodu → ISO2; Tayvan BACI'de "Other Asia, nes" (490)."""
    k = ham("baci_ulke_kodlari.csv").set_index("country_code").country_iso2
    k[490] = "TW"
    return k.dropna()


def baci_urun():
    t = ham("baci_tr_hs4.csv")
    t["h2"] = t.h4 // 100
    f = t.groupby(["h2", "y"])[["ihr", "ith", "dunya"]].sum().reset_index()
    buyuk = f[f.y.isin(SON)].groupby("h2")[["ihr", "ith"]].mean().max(axis=1) >= 1.5e6  # küçük fasıllarda yalnız seçili yıllar
    for r in f.itertuples():
        if r.h2 in AD2 and (buyuk[r.h2] or r.y in YIL8):
            ad = f"{AD2[r.h2]} (HS {r.h2:02d})"
            ekle(f"İhracat, HS2: {ad}", "TR", r.y, r.ihr / 1e3, "milyon USD", "B", "HS 2002; FOB")
            ekle(f"İthalat, HS2: {ad}", "TR", r.y, r.ith / 1e3, "milyon USD", "B", "HS 2002; FOB")
            ekle(f"Dünya ihracatındaki pay, HS2: {ad}", "TR", r.y, 100 * r.ihr / r.dunya, "%", "B", "HS 2002")
    # HS4: dönüşümde birleşen 6907 ve 6908 tek satır
    t["h4"] = t.h4.replace(6908, 6907)
    X, M, W = (t.pivot_table(index="h4", columns="y", values=c, aggfunc="sum").fillna(0) / 1e3 for c in ("ihr", "ith", "dunya"))
    o = lambda Z, a: Z[list(a)].mean(axis=1)
    et = (o(X, SON) / o(W, SON) - o(X, ONCE) / o(W, ONCE)) * o(W, SON)
    s = ham("baci_tr_hs4_sinama.csv")
    s["h4"] = s.h4.replace(6908, 6907)
    s17 = (s[(s.hs == 17) & s.y.isin(SON)].groupby("h4").ihr.sum() / 3e3).reindex(X.index).fillna(0)
    dahil = ~(X.index // 100).isin(HARIC)
    sec = X.index[dahil & ((o(X, SON) >= 600) | (et.abs() >= 250))]
    for h in sec:
        ad = f"{AD4[h]} (HS {h:04d})"
        fark = 100 * (s17[h] / o(X, SON)[h] - 1)
        uy = f"; HS 2017 ile aynı kodun değeri %{abs(fark):.0f} {'fazla' if fark > 0 else 'az'}, dönüşüme duyarlı".replace(".", ",") if abs(fark) > 10 else ""
        for y in YIL8:
            ekle(f"İhracat, HS4: {ad}", "TR", y, X[y][h], "milyon USD", "B", "HS 2002" + uy)
            ekle(f"Dünya ihracatındaki pay, HS4: {ad}", "TR", y, 100 * X[y][h] / W[y][h], "%", "B", "HS 2002" + uy)
        for p, a in ((P_ONCE, ONCE), (P_SON, SON)):
            ekle(f"İhracat, HS4: {ad}", "TR", p, o(X, a)[h], "milyon USD", "B", "üç yıl ortalaması; HS 2002" + uy)
            ekle(f"Dünya ihracatındaki pay, HS4: {ad}", "TR", p, 100 * o(X, a)[h] / o(W, a)[h], "%", "B", "üç yıl ortalaması; HS 2002" + uy)
        ekle(f"Pay değişiminin ihracata etkisi, HS4: {ad}", "TR", P_SON, et[h], "milyon USD", "B",
             "(2022-24 dünya payı − 2013-15 dünya payı) × 2022-24 dünya ihracatı" + uy)
    e, d = et[dahil], (o(X, SON) - o(X, ONCE))[dahil]
    for ad, v, b in (("Pay etkisi toplamı, payı artan HS4 ürünler", e[e > 0].sum(), "milyon USD"), ("Pay etkisi toplamı, payı azalan HS4 ürünler", e[e < 0].sum(), "milyon USD"),
                     ("Dolar değeri artan HS4 ürün sayısı", (d > 0).sum(), "adet"), ("Dolar değeri azalan HS4 ürün sayısı", (d < 0).sum(), "adet"),
                     ("Dünya payı azalan HS4 ürünlerin ihracattaki ağırlığı", 100 * o(X, SON)[dahil][e < 0].sum() / o(X, SON)[dahil].sum(), "%")):
        ekle(ad, "TR", P_SON, v, b, "B", "2013-15 ile 2022-24 ortalamaları; HS 27, 71, 99 hariç")
    # ithalatta kaynak
    k = ham("baci_tr_ithalat_kaynak.csv")
    iso = kodlar()
    ci = ham("baci_cin_hs4.csv")
    ort = o(M, SON)
    g = k[k.y.isin(SON)].groupby(["h4", "i"]).v.sum() / 3e3
    for h in ort.index[dahil & (ort >= 250)]:
        q = g.loc[h].sort_values(ascending=False)
        pay = 100 * q.iloc[0] / ort[h]
        if pay < 45 and ort[h] < 1000:
            continue
        ad, ilk = f"{AD4[h]} (HS {h:04d})", q.index[0]
        cin = lambda yy: 100 * k[(k.h4 == h) & (k.i == 156) & k.y.isin(yy)].v.sum() / 1e3 / len(yy) / o(M, yy)[h]
        ekle(f"İthalat, HS4: {ad}", "TR", P_SON, ort[h], "milyon USD", "B", "üç yıl ortalaması; HS 2002")
        ekle(f"İthalatta en büyük kaynağın payı, HS4: {ad}", "TR", P_SON, pay, "%", "B", f"üç yıl ortalaması; en büyük kaynak {iso[ilk]}")
        ekle(f"Çin'in dünya ihracatındaki payı (Türkiye'ye satış hariç), HS4: {ad}", "CN", P_SON,
             100 * ci[(ci.h4 == h) & ci.y.isin(SON)].cin.sum() / 1e3 / 3 / (o(W, SON)[h] - ort[h]), "%", "B", "üç yıl ortalaması; HS 2002")
        ekle(f"İthalatta Çin'in payı, HS4: {ad}", "TR", P_SON, cin(SON), "%", "B", "üç yıl ortalaması; ilk beş kaynak dışındaysa 0")
        ekle(f"Net ihracat, HS4: {ad}", "TR", P_SON, o(X, SON)[h] - ort[h], "milyon USD", "B", "üç yıl ortalaması; HS 2002")
        for y in (2005, 2015, 2019, 2024):
            if M[y][h] > 0:
                z = k[(k.h4 == h) & (k.y == y)]
                ekle(f"İthalat, HS4: {ad}", "TR", y, M[y][h], "milyon USD", "B", "HS 2002")
                ekle(f"İthalatta Çin'in payı, HS4: {ad}", "TR", y, 100 * z[z.i == 156].v.sum() / 1e3 / M[y][h], "%", "B", "HS 2002; ilk beş kaynak dışındaysa 0")
                ekle(f"İthalatta {iso[ilk]} payı (2022-24'ün en büyük kaynağı), HS4: {ad}", "TR", y, 100 * z[z.i == ilk].v.sum() / 1e3 / M[y][h], "%", "B",
                     "HS 2002; ilk beş kaynak dışındaysa 0") if ilk != 156 else None


def baci_toplam():
    t = ham("baci_tr_transit.csv")
    for r in t.itertuples():
        B = lambda ad, v, b="%", nt="HS 2002": ekle(ad, "TR", r.y, v, b, "B", nt)
        h = "HS 27, 71, 99 hariç"
        B("Toplam ihracat (BACI)", (r.ihr + r.h27x + r.h71x) / 1e3, "milyon USD", "HS 2002; HS 27 ve 71 dahil")
        B("Toplam ihracat, yakıt ve altın hariç (BACI)", r.ihr / 1e3, "milyon USD", h)
        B("Dünya mal ihracatındaki pay, bütün mallar", 100 * (r.ihr + r.h27x + r.h71x) / r.tumdunya)
        B("Dünya mal ihracatındaki pay, yakıt ve altın hariç", 100 * r.ihr / r.dunya, nt=h)
        B("Dünya mal ihracatındaki pay, yakıt, altın ve Rusya-Orta Asya-Kafkasya alıcıları hariç", 100 * (r.ihr - r.transit) / r.dunya_disi,
          nt=h + "; alıcılardan RU, BY, KZ, KG, UZ, TJ, TM, AM, GE, AZ hem payda hem paydada çıkarıldı")
        B("Rusya, Orta Asya ve Kafkasya'ya ihracat, yakıt ve altın hariç", r.transit / 1e3, "milyon USD", h + "; RU, BY, KZ, KG, UZ, TJ, TM, AM, GE, AZ")
        B("Rusya, Orta Asya ve Kafkasya'ya ihracat, Türkiye'nin net ithalatçı olduğu ürünler", r.transit_net_ithal / 1e3, "milyon USD",
          h + "; HS6 düzeyinde ithalatı ihracatının iki katını aşan ürünler, olası yeniden ihracatın kaba üst göstergesi")
        B("BAE, Irak ve İran'a ihracat, yakıt ve altın hariç", r.korfez / 1e3, "milyon USD", h)
        B("AB-27'nin ihracattaki payı (BACI)", 100 * r.ab27 / (r.ihr + r.h27x + r.h71x))
        B("Altın ve mücevher ihracatı (HS 71)", r.h71x / 1e3, "milyon USD")
        B("Altın ve mücevher ithalatı (HS 71)", r.h71m / 1e3, "milyon USD")
    olc = {"hhi6": ("Ürün yoğunlaşması (HHI, HS6), bütün mallar", "HHI (0-10000)"), "hhi6x": ("Ürün yoğunlaşması (HHI, HS6), yakıt ve altın hariç", "HHI (0-10000)"),
           "hhi4x": ("Ürün yoğunlaşması (HHI, HS4), yakıt ve altın hariç", "HHI (0-10000)"), "ilk10": ("İlk on ürünün ihracattaki payı (HS6), yakıt ve altın hariç", "%"),
           "n1m": ("1 milyon USD'yi aşan ihraç ürünü sayısı (HS6), yakıt ve altın hariç", "adet"), "hhij": ("Pazar yoğunlaşması (HHI, alıcı ülke), bütün mallar", "HHI (0-10000)"),
           "hhijx": ("Pazar yoğunlaşması (HHI, alıcı ülke), yakıt ve altın hariç", "HHI (0-10000)"),
           "ciftler": ("100 bin USD'yi aşan ürün-pazar çifti sayısı (HS6), yakıt ve altın hariç", "adet")}
    bag = {"tek50": "İthalatta tek ülkenin yarıdan fazlasını sağladığı ürünlerin payı (HS6)", "tek50_cin": "İthalatta Çin'in yarıdan fazlasını sağladığı ürünlerin payı (HS6)",
           "yogun": "İthalatta yoğun ve net ithal ürünlerin payı (HS6, HHI > 0,4 ve ithalat > ihracat)", "cin": "İthalatta Çin'in payı, yakıt ve altın hariç"}
    for dosya, olcu, not_ in (("baci_cesitlilik.csv", olc, "yıllık"), ("baci_ithalat_yogunlasma.csv", {a: (b, "%") for a, b in bag.items()}, "HS 27, 71, 99 hariç; HS6")):
        for r in ham(dosya).to_dict("records"):
            hs = int(r["hs"])
            if hs != 2 and r["u"] != "TR":
                continue
            for a, (ad, birim) in olcu.items():
                ekle(ad + ("" if hs == 2 else f" — sınama, HS 20{hs:02d}"), r["u"], r["y"], r[a], birim, "B", f"HS 20{hs:02d}; {not_}")


    for r in ham("baci_hhi_yakit_altin.csv").itertuples():
        if r.u == "TR" or r.y in (2005, 2015, 2024):
            ekle("Ürün yoğunlaşması (HHI, HS6), altın dahil, yakıt hariç", r.u, r.y, r.altinli, "HHI (0-10000)", "B", "HS 2002; HS 27, 99 hariç")
            ekle("Ürün yoğunlaşması (HHI, HS6), yakıt dahil, altın hariç", r.u, r.y, r.yakitli, "HHI (0-10000)", "B", "HS 2002; HS 71, 99 hariç")


def baci_fiyat():
    for r in ham("baci_birim_deger.csv").to_dict("records"):
        hs, u = int(r["hs"]), r["u"]
        nt = f"HS 20{hs:02d}; aynı alıcı ve HS6 içinde USD/ton, öteki bütün satıcılara oran; geometrik ortalama; kapsam %{100 * r['kapsam']:.0f}"
        ek = "" if hs == 2 else f" — sınama, HS 20{hs:02d}"
        if u == "TR/CN":
            ekle("Göreli birim değer, Çin'e göre" + ek, "TR", r["y"], 100 * r["ort"], "Çin=100", "B", nt.replace("öteki bütün satıcılara", "Çin'e"))
        elif r["sinir"] == 10 and (hs == 2 or u == "TR"):
            ekle("Göreli birim değer, bütün rakiplere göre" + ek, u, r["y"], 100 * r["ort"], "rakipler=100", "B", nt)
            if hs == 2:
                ekle("Göreli birim değer, bütün rakiplere göre (ağırlıklı ortanca)", u, r["y"], 100 * r["ortanca"], "rakipler=100", "B", nt.replace("geometrik ortalama", "ortanca"))
        elif hs == 2:
            ekle("Göreli birim değer, bütün rakiplere göre — sınama, 3 kattan büyük farklar atıldı", u, r["y"], 100 * r["ort"], "rakipler=100", "B", nt)
    for r in ham("baci_birim_deger_grup.csv").itertuples():
        if r.hs == 2:
            ekle(f"Göreli birim değer, bütün rakiplere göre: {r.grup}", "TR", r.y, 100 * r.ort, "rakipler=100", "B", "HS 2002; aynı alıcı ülke ve HS6 içinde USD/ton; ihracat değeriyle ağırlıklı")
    for r in ham("baci_birim_deger_zincir.csv").itertuples():
        ekle("Göreli birim değer, zincirleme endeks", "TR", r.y, r.endeks3, "endeks (2005=100)", "B",
             f"yalnız iki yılda da satılan ürün-pazarların yıllık birim değer değişimi eksi rakiplerinki; 3 kattan büyük değişimler atıldı; kapsam %{100 * r.kapsam3:.0f}")
        ekle("Göreli birim değer, zincirleme endeks — sınama, 2 kattan büyük değişimler atıldı", "TR", r.y, r.endeks2, "endeks (2005=100)", "B", f"kapsam %{100 * r.kapsam2:.0f}")


def baci_ayristirma():
    donem = {"2005-07→2013-15": P_ONCE, "2013-15→2022-24": P_SON, "2017-19→2022-24": P_SON}
    ad = {"buyume": "dünya ticaretinin büyümesi", "urun": "ürün bileşimi", "pazar": "pazar bileşimi", "rekabet": "pay değişimi"}
    yy = {"yeni_urun": "yeni ürün", "biten_urun": "biten ürün", "yeni_pazar": "var olan ürünle yeni pazar", "biten_pazar": "bırakılan pazar", "suren": "süren ürün-pazar"}
    for r in ham("baci_pazar_payi_ayristirma.csv").to_dict("records"):
        bas, p = r["gecis"].split("→")[0], donem[r["gecis"]]
        nt = f"HS{r['duzey']} × alıcı ülke; üç yıllık ortalamalar {r['gecis'].replace('→', ' ile ')}; ilk dönem ihracatının yüzdesi; HS 27, 71, 99 hariç"
        if r["duzey"] == 6 and r["u"] != "TR" and bas == "2017-19":
            continue
        ek = "" if r["duzey"] == 4 else " — sınama, HS6"
        ekle(f"İhracat artışı, {bas} tabanlı (sabit pazar payı{ek}): toplam", r["u"], p, 100 * (r["x1"] / r["x0"] - 1), "%", "B", nt)
        for a, b in ad.items():
            ekle(f"İhracat artışı, {bas} tabanlı (sabit pazar payı{ek}): {b}", r["u"], p, r[a], "yüzde puan", "B", nt)
        if r["duzey"] == 6 and bas != "2017-19":
            for a, b in yy.items():
                ekle(f"İhracat artışı, {bas} tabanlı (yaygın/yoğun): {b}", r["u"], p, r[a], "yüzde puan", "B", nt + "; varlık eşiği yılda 0,1 milyon USD")
    for r in ham("baci_tr_rekabet_grup.csv").itertuples():
        bas = r.gecis.split("→")[0]
        ekle(f"Pay değişiminin ihracata etkisi, {bas} tabanlı{'' if r.duzey == 4 else ' — sınama, HS6'}: {r.grup}", "TR", donem[r.gecis], 1e3 * r.rek, "milyon USD", "B",
             f"HS{r.duzey} × alıcı ülke sabit pazar payı; {r.gecis.replace('→', ' ile ')}")
    iso = kodlar()
    q = ham("baci_tr_rekabet_ortak.csv")
    for g, z in q[q.duzey == 4].groupby("gecis"):
        for r in pd.concat([z.nlargest(12, "rek"), z.nsmallest(8, "rek")]).itertuples():
            ekle(f"Pay değişiminin ihracata etkisi, {g.split('→')[0]} tabanlı, alıcı ülkeye göre", iso[r.ortak], donem[g], 1e3 * r.rek, "milyon USD", "B",
                 f"Türkiye'nin ihracatı, bölge = alıcı ülke; HS4 sabit pazar payı; {g.replace('→', ' ile ')}")


RAKIP_FASIL = ("TOTAL", "08", "39", "61", "62", "63", "72", "73", "76", "84", "85", "87")


def comext_isle():
    d = ham("comext_hs2_yillik.csv", dtype={"u": str}).set_index(["u", "p"])
    d.columns = d.columns.astype(int)
    adi = lambda u: "bütün mallar" if u == "TOTAL" else f"{AD2[int(u)]} (HS {u})"
    for u in d.index.get_level_values(0).unique():
        if u != "TOTAL" and int(u) not in AD2:
            continue
        q = d.loc[u]
        for y in d.columns if u in RAKIP_FASIL else (2005, 2010, 2015, 2019, 2022, 2023, 2024, 2025):
            ekle(f"AB-27'nin Türkiye'den ithalatı, HS2: {adi(u)}", "TR", y, q.at["TR", y], "milyon EUR", "C", "raportör EU27_2020, menşe ülkeye göre")
            for p in q.index if u in RAKIP_FASIL else ("TR",):
                if p in (EXT, INT):
                    continue
                s = 100 * q.loc[p] / q.loc[EXT]
                if p == "TR" or s.max() >= 6:
                    ekle(f"AB dışından ithalatta pay, HS2: {adi(u)}", "RS" if p == "XS" else p, y, s[y], "%", "C", "bölge = satıcı ülke; Birleşik Krallık her yıl AB dışı sayıldı")
            if u in RAKIP_FASIL:
                ekle(f"AB-27'nin toplam ithalatında pay (AB içi dahil), HS2: {adi(u)}", "TR", y, 100 * q.at["TR", y] / (q.at[EXT, y] + q.at[INT, y]), "%", "C", "payda: AB dışı ithalat + AB içi varışlar")
                ekle(f"AB dışından ithalatta pay, Birleşik Krallık ve Rusya hariç, HS2: {adi(u)}", "TR", y, 100 * q.at["TR", y] / (q.at[EXT, y] - np.nan_to_num(q.at["GB", y]) - np.nan_to_num(q.at["RU", y])), "%", "C", "GB ve RU paydadan çıkarıldı")
    m = ham("comext_hs2_ocak_ekim.csv", dtype={"u": str}).set_index(["u", "p"])
    for u in m.index.get_level_values(0).unique():
        if u != "TOTAL" and int(u) not in AD2:
            continue
        q = m.loc[u]
        for y in ("2025", "2026"):
            for p in ("TR", "CN", "BD", "VN") if u in RAKIP_FASIL else ("TR",):
                if p in q.index and (p == "TR" or q.at[p, y] > .03 * q.at[EXT, y]):
                    ekle(f"AB-27'nin ithalatı, yılbaşından kümülatif (Ocak-Ekim), HS2: {adi(u)}", p, y, q.at[p, y], "milyon EUR", "C", "aylık verilerin Ocak-Ekim toplamı; bölge = satıcı ülke", "geçici (türetilmiş)")
                    ekle(f"AB dışından ithalatta pay, Ocak-Ekim, HS2: {adi(u)}", p, y, 100 * q.at[p, y] / q.at[EXT, y], "%", "C", "aylık verilerin Ocak-Ekim toplamı", "geçici (türetilmiş)")
    # yakıt ve altın hariç toplam
    for dosya, ek, durum in (("comext_hs2_yillik.csv", "", None), ("comext_hs2_ocak_ekim.csv", ", Ocak-Ekim", "geçici (türetilmiş)")):
        z = ham(dosya, dtype={"u": str}).set_index(["u", "p"])
        n = z.loc["TOTAL"] - z.loc["27"].reindex(z.loc["TOTAL"].index).fillna(0) - z.loc["71"].reindex(z.loc["TOTAL"].index).fillna(0)
        for y in z.columns:
            ekle(f"AB dışından ithalatta pay{ek}, yakıt ve altın hariç bütün mallar", "TR", y, 100 * n.at["TR", y] / n.at[EXT, y], "%", "C", "HS 27 ve 71 hem payda hem paydada çıkarıldı", durum)
            if not ek:
                g = n.loc[EXT, y] - n.loc["GB", y] - n.loc["RU", y]
                ekle("AB dışından ithalatta pay, yakıt ve altın hariç, Birleşik Krallık ve Rusya hariç", "TR", y, 100 * n.at["TR", y] / g, "%", "C", "HS 27 ve 71 ile GB ve RU çıkarıldı")
    for z in ham("comext_miktar.csv", dtype={"u": str}).itertuples():
        if z.t in (2010, 2015, 2019, 2021, 2022, 2023, 2024, 2025) and z.yuzkg >= 1e4:  # bin tonun altı gürültü
            b = "AB-27 dışı" if z.p == EXT else z.p
            ekle(f"AB-27'nin ithalatı, miktar: {adi(z.u)}", b, z.t, z.yuzkg / 1e4, "bin ton", "C", "bölge = satıcı ülke")
            ekle(f"AB-27'nin ithalatı, ortalama birim değer: {adi(z.u)}", b, z.t, z.eur / z.yuzkg / 100, "EUR/kg", "C", "bölge = satıcı ülke; ürün bileşimi sabit değildir")
    # HS4 kazanç ve kayıp
    c = ham("comext_hs4.csv", dtype={"u": int}).set_index(["u", "p"])
    c.columns = c.columns.astype(int)
    c = c[~(c.index.get_level_values(0) // 100).isin(HARIC)]
    E, T = c.xs(EXT, level=1), c.xs("TR", level=1)
    D = E.sub(c.xs("GB", level=1).reindex(E.index).fillna(0)).sub(c.xs("RU", level=1).reindex(E.index).fillna(0))
    r = c[~c.index.get_level_values(1).isin([EXT, INT, "TR"])]
    ur = r.index.get_level_values(0)
    for a, b in ((2015, 2019), (2019, 2025)):
        et = (T[b] / E[b] - T[a] / E[a]) * E[b]
        nt = f"{len(E)} HS4 ürün (Türkiye'den ithalat 2019 ya da 2025'te 20 milyon avronun üstünde); HS 27, 71, 99 hariç; {a} ile {b}"
        for ad, v, birim in (("net", et.sum(), "milyon EUR"), ("payı artan ürünler", et[et > 0].sum(), "milyon EUR"), ("payı azalan ürünler", et[et < 0].sum(), "milyon EUR"),
                             ("net, Birleşik Krallık ve Rusya paydadan çıkarılınca", ((T[b] / D[b] - T[a] / D[a]) * D[b]).sum(), "milyon EUR"),
                             ("payı artan ürün sayısı", (et > 0).sum(), "adet"), ("payı azalan ürün sayısı", (et < 0).sum(), "adet")):
            ekle(f"AB pazarında pay etkisi, {a} tabanlı: {ad}", "TR", b, v, birim, "C", nt)
        # kayıp, her üründe payı artan rakiplere kazançları oranında dağıtılır
        kaz = ((r[b] / E[b].reindex(ur).to_numpy() - r[a] / E[a].reindex(ur).to_numpy())).clip(lower=0)
        kay = -et.clip(upper=0)
        dag = kaz / kaz.groupby(level=0).transform("sum") * kay.reindex(ur).to_numpy()
        g = dag.groupby(level=1).sum().sort_values(ascending=False)
        for p, v in g.head(12).items():
            ekle(f"AB pazarında Türkiye'nin pay kaybını üstlenen ülke, {a} tabanlı", "RS" if p == "XS" else p, b, 100 * v / kay.sum(), "% (kaybın)", "C",
                 nt + "; her üründe kayıp, payı artan ve payı %2'yi geçen rakiplere kazançları oranında dağıtıldı; muhasebe dağılımıdır, neden göstermez")
        if a == 2019:
            sec = et.index[(et.abs() >= 80)]
            for u in sec:
                ad = f"{AD4_YENI.get(u, AD4.get(u))} (HS {u:04d})"
                assert "None" not in ad, u
                ekle(f"AB pazarında pay etkisi, 2019 tabanlı, HS4: {ad}", "TR", 2025, et[u], "milyon EUR", "C", "(2025 payı − 2019 payı) × AB'nin 2025'te AB dışından ithalatı; güncel HS")
                q = 100 * c.loc[u] / E.loc[u]
                for p in q.index:
                    if p in (EXT, INT):
                        continue
                    if p == "TR" or q.loc[p, [2019, 2025]].max() >= 10:
                        for y in c.columns if p == "TR" else (2015, 2019, 2022, 2025):
                            ekle(f"AB dışından ithalatta pay, HS4: {ad}", "RS" if p == "XS" else p, y, q.at[p, y], "%", "C", "güncel HS; bölge = satıcı ülke")
                for y in (2015, 2019, 2022, 2025):
                    ekle(f"AB-27'nin Türkiye'den ithalatı, HS4: {ad}", "TR", y, T.at[u, y], "milyon EUR", "C", "güncel HS")
                    ekle(f"AB-27'nin toplam ithalatında pay (AB içi dahil), HS4: {ad}", "TR", y, 100 * T.at[u, y] / (E.at[u, y] + c.at[(u, INT), y]), "%", "C", "güncel HS")
    q = ham("comext_uc_urun.csv", dtype={"u": int}).set_index(["u", "p"])
    q.columns = q.columns.astype(int)
    for u in (8450, 7208, 8704):
        ad, a = f"{AD4_YENI.get(u, AD4.get(u))} (HS {u:04d})", q.loc[u].fillna(0)
        for y in q.columns.difference(c.columns):
            ekle(f"AB dışından ithalatta pay, HS4: {ad}", "TR", y, 100 * a.at["TR", y] / a.at[EXT, y], "%", "C", "güncel HS; bölge = satıcı ülke")
        for y in (2015, 2019, 2022, 2025):
            for p, b in (("CN", "CN"), ("RO", "RO"), (INT, "AB-27 içi")):
                ekle(f"AB-27'nin toplam ithalatında pay (AB içi dahil), HS4: {ad}", b, y, 100 * a.at[p, y] / (a.at[EXT, y] + a.at[INT, y]), "%", "C", "güncel HS; bölge = satıcı")
            ekle(f"AB-27'nin Romanya'dan ithalatı (AB içi), HS4: {ad}", "RO", y, a.at["RO", y], "milyon EUR", "C", "güncel HS; öteki AB ülkelerinin beyanı")
    for z in ham("comext_birim_deger.csv").itertuples():
        ekle(f"AB pazarında göreli birim değer, {z.rakip}na göre: {z.grup}".replace("rakiplerna", "rakiplere").replace("Çinna", "Çin'e").replace("satıcılarna", "satıcılara"), "TR", z.y, 100 * z.ort,
             "karşılaştırılan=100", "C", f"aynı CN8 içinde EUR/100 kg oranı; ağırlıklı geometrik ortalama; kapsam %{100 * z.kapsam:.0f}; HS 27, 71, 99 hariç")


def teknoloji_isle():
    ad = {"yuksek": "yüksek teknolojili", "ortayuksek": "orta-yüksek teknolojili"}
    nt = "HS4 listesi md'de; payda HS 27, 71, 99 dışı mallar; HS 2002"
    d = ham("baci_teknoloji.csv")
    tv = ham("baci_tr_hs4.csv").query("h4 == 8528").set_index("y").ihr
    for r in d[d.u == "TR"].itertuples():
        ekle("İhracatta televizyon dışı yüksek teknolojili ürünlerin payı", "TR", r.y, 100 * (r.ihr_yuksek - tv[r.y]) / r.ihr_toplam, "%", "B", "HS 8528 paydan çıkarıldı, paydada kaldı; HS 2002")
    for r in d.to_dict("records"):
        for y, on in (("ihr", "İhracatta"), ("ith", "İthalatta")):
            if y == "ith" and r["u"] != "TR":
                continue
            T = r[f"{y}_toplam"]
            for k in ad:
                ekle(f"{on} {ad[k]} ürünlerin payı", r["u"], r["y"], 100 * r[f"{y}_{k}"] / T, "%", "B", nt)
            ekle(f"{on} yüksek ve orta-yüksek teknolojili ürünlerin payı", r["u"], r["y"], 100 * (r[f"{y}_yuksek"] + r[f"{y}_ortayuksek"]) / T, "%", "B", nt)
        if r["u"] == "TR":
            for k in ad:
                for y, isim in (("ihr", "ihracatı"), ("ith", "ithalatı")):
                    ekle(f"{ad[k].capitalize()} ürün {isim}", "TR", r["y"], r[f"{y}_{k}"] / 1e3, "milyon USD", "B", nt)
                ekle(f"Dış ticaret dengesi: {ad[k]} ürünler", "TR", r["y"], (r[f"ihr_{k}"] - r[f"ith_{k}"]) / 1e3, "milyon USD", "B", nt)


def main():
    if "--isle" not in sys.argv:
        indir()
    for f in (baci_urun, baci_toplam, baci_fiyat, baci_ayristirma, comext_isle, teknoloji_isle):
        f()
    df = pd.DataFrame(satir, columns=["indicator", "region", "period", "value", "unit", "status", "source", "source_url", "note", "tema"])
    df = df.sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tek = df.duplicated(["indicator", "region", "period"], keep=False)
    assert not tek.any(), df[tek].head(10).to_string()
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "İhracat ve ithalatın ürün yapısı veri paketi", "tarih": TARIH, "satir": len(df), "sema": list(df.columns), "veri": df.to_dict(orient="records")},
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby("source").size().to_string())


if __name__ == "__main__":
    main()
