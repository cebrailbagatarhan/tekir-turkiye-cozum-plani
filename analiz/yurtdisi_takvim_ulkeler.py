#!/usr/bin/env python3
"""Yurt dışı takvim göstergeleri, yeni ülkeler: İsviçre, Yeni Zelanda, Güney Kore, Hindistan, Brezilya, Meksika,
Güney Afrika, Rusya (14 Aralık 2026). PR #20-#22 ile aynı göstergeler ve şema.

Çıktı: veriler/dot-yurtdisi-takvim-ulkeler-2026-12-14.csv / .json
Kullanım: python3 analiz/yurtdisi_takvim_ulkeler.py          (kaynaklardan indirir)
          python3 analiz/yurtdisi_takvim_ulkeler.py --isle   (yalnız veriler/ham/takvim_ulkeler/ içeriğinden)

Kaynaklar (kamuya açık):
- Politika faizi: BIS WS_CBPOL, aylık (ay sonu oranı).
- İşsizlik: OECD DF_IALFS_UNE_M (aylık, yoksa çeyreklik; 15+, mevsimsellikten arındırılmış). OECD'de olmayan
  Brezilya, Güney Afrika, Rusya, Hindistan için ILOSTAT çeyreklik seri (15+, arındırılmamış; ulusal işgücü anketleri).
- TÜFE: OECD DF_PRICES_ALL, yıllık ortalamanın yıllık değişimi.
- GSYH: Dünya Bankası WDI NY.GDP.MKTP.KD.ZG.
- Sanayi üretimi: OECD DF_KEI yıllık GY; Güney Kore ve Meksika için yıllık endeksten hesaplanır, Güney Afrika için
  yalnız imalat (C) serisi var.
- Tüketici güveni: OECD DF_CLI CCICP, aylık, genlik ayarlı (uzun dönem ort.=100).
"""
import csv
import json
import pathlib
import subprocess
import sys
import time

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "takvim_ulkeler"
CIKTI = KOK / "veriler" / "dot-yurtdisi-takvim-ulkeler-2026-12-14"
O = "https://sdmx.oecd.org/public/rest/data/"
ISO3 = ["CHE", "NZL", "KOR", "IND", "BRA", "MEX", "ZAF", "RUS"]
ISO2 = {"CHE": "CH", "NZL": "NZ", "KOR": "KR", "IND": "IN", "BRA": "BR", "MEX": "MX", "ZAF": "ZA", "RUS": "RU"}
AD = {"CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
      "ZAF": "Güney Afrika", "RUS": "Rusya"}
C3 = "+".join(ISO3)
KAYNAK = {
    "bis.json": "https://stats.bis.org/api/v1/data/WS_CBPOL/M." + "+".join(ISO2.values()) + "/all?detail=dataonly&format=sdmx-json",
    "une_m.csv": f"{O}OECD.SDD.TPS,DSD_LFS@DF_IALFS_UNE_M,1.0/{C3}..._Z.Y._T.Y_GE15..M?format=csvfile",
    "une_q.csv": f"{O}OECD.SDD.TPS,DSD_LFS@DF_IALFS_UNE_M,1.0/{C3}..._Z.Y._T.Y_GE15..Q?format=csvfile",
    "cpi.csv": f"{O}OECD.SDD.TPS,DSD_PRICES@DF_PRICES_ALL,1.0/{C3}.A.N.CPI.PA._T.N.GY?format=csvfile",
    "ip.csv": f"{O}OECD.SDD.STES,DSD_KEI@DF_KEI,4.0/{C3}.A.PRVM.....?format=csvfile",
    "cc.csv": f"{O}OECD.SDD.STES,DSD_STES@DF_CLI,4.1/{C3}.M.CCICP.IX._Z.AA.IX._Z.H?format=csvfile",
    "gdp.json": "https://api.worldbank.org/v2/country/" + ";".join(ISO3) + "/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=2000",
}
ILO = ["BRA", "ZAF", "RUS", "IND"]


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    for ad, url in KAYNAK.items():
        subprocess.run(["curl", "-sS", "-m", "300", "-o", str(HAM / ad), url], check=True)
        time.sleep(2)
    for c in ILO:
        tmp = HAM / f"ilo_{c}.tam.csv"
        subprocess.run(["curl", "-sS", "-m", "200", "-o", str(tmp),
                        f"https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_RT_Q&ref_area={c}&format=.csv"], check=True)
        d = pd.read_csv(tmp)
        d = d[(d.sex == "SEX_T") & (d.classif1 == "AGE_YTHADULT_YGE15")]
        d[["ref_area", "source", "time", "obs_value", "obs_status"]].to_csv(HAM / f"ilo_{c}.csv", index=False)
        tmp.unlink()
    for f in ["une_m.csv", "une_q.csv", "cpi.csv", "ip.csv", "cc.csv"]:  # yalnız gerekli sütunlar
        d = pd.read_csv(HAM / f)
        keep = [c for c in ["REF_AREA", "FREQ", "MEASURE", "ACTIVITY", "TRANSFORMATION", "TIME_PERIOD", "OBS_VALUE", "OBS_STATUS"]
                if c in d.columns]
        d[keep].to_csv(HAM / f, index=False)


rows = []


def ekle(ind, c, per, val, unit, status, src, url, note, tema):
    if val is None or pd.isna(val):
        return
    rows.append(dict(indicator=ind, region=AD[c], period=str(per), value=round(float(val), 2), unit=unit, status=status,
                     source=src, source_url=url, note=note, tema=tema))


def main():
    # Politika faizi
    b = json.loads((HAM / "bis.json").read_text())
    ds = b["data"]["dataSets"][0]["series"]
    dims = b["data"]["structure"]["dimensions"]
    sdim = {d["id"]: d["values"] for d in dims["series"]}
    tvals = [v["id"] for v in dims["observation"][0]["values"]]
    ra = [i for i, d in enumerate(dims["series"]) if d["id"] == "REF_AREA"][0]
    ters = {v: k for k, v in ISO2.items()}
    for key, s in ds.items():
        c2 = sdim["REF_AREA"][int(key.split(":")[ra])]["id"]
        for t, ob in s["observations"].items():
            per = tvals[int(t)]
            ekle("Merkez bankası politika faizi (ay sonu)", ters[c2], per, ob[0], "%", "gerçekleşme", "BIS (WS_CBPOL)",
                 f"https://stats.bis.org/api/v1/data/WS_CBPOL/M.{c2}/all?detail=dataonly&format=sdmx-json&startPeriod={per}&endPeriod={per}",
                 "BIS merkez bankası politika faizleri, aylık seri ay sonundaki geçerli oran. Karar günleri değil, her ayın son "
                 "günündeki oran.", "Faiz")
    # İşsizlik (OECD)
    m = pd.read_csv(HAM / "une_m.csv")
    q = pd.read_csv(HAM / "une_q.csv")
    q = q[~q.REF_AREA.isin(m.REF_AREA.unique())]
    for d, frek in ((m, "M"), (q, "Q")):
        for _, r in d.iterrows():
            ekle("İşsizlik oranı (mevsimsellikten arındırılmış)", r.REF_AREA, r.TIME_PERIOD, r.OBS_VALUE, "% işgücü", "gerçekleşme",
                 "OECD (DF_IALFS_UNE_M)",
                 f"{O}OECD.SDD.TPS,DSD_LFS@DF_IALFS_UNE_M,1.0/{r.REF_AREA}..._Z.Y._T.Y_GE15..{frek}?startPeriod={r.TIME_PERIOD}&endPeriod={r.TIME_PERIOD}",
                 "OECD uluslararası karşılaştırmalı işsizlik oranı, 15 yaş ve üstü, mevsimsellikten arındırılmış."
                 + (" Çeyreklik (OECD'de aylık seri yok)." if frek == "Q" else ""), "İstihdam")
    # İşsizlik (ILOSTAT)
    for c in ILO:
        d = pd.read_csv(HAM / f"ilo_{c}.csv")
        for _, r in d.iterrows():
            per = str(r.time).replace("Q", "-Q")
            ekle("İşsizlik oranı (15+, mevsimsellikten arındırılmamış)", c, per, r.obs_value, "% işgücü", "gerçekleşme",
                 "ILOSTAT (UNE_DEAP_SEX_AGE_RT_Q)",
                 f"https://rplumber.ilo.org/data/indicator/?id=UNE_DEAP_SEX_AGE_RT_Q&ref_area={c}&format=.csv",
                 f"ILO, ulusal işgücü anketi ({r.source}), 15 yaş ve üstü, çeyreklik, mevsimsellikten arındırılmamış. "
                 "OECD serisinde bu ülke yok.", "İstihdam")
    # TÜFE
    for _, r in pd.read_csv(HAM / "cpi.csv").iterrows():
        ekle("TÜFE yıllık değişim (yıllık ortalama)", r.REF_AREA, int(r.TIME_PERIOD), r.OBS_VALUE, "%", "gerçekleşme",
             "OECD (DF_PRICES_ALL)",
             f"{O}OECD.SDD.TPS,DSD_PRICES@DF_PRICES_ALL,1.0/{r.REF_AREA}.A.N.CPI.PA._T.N.GY?startPeriod={r.TIME_PERIOD}&endPeriod={r.TIME_PERIOD}",
             "Ulusal TÜFE'nin yıllık ortalamasının bir önceki yıla göre yüzde değişimi (aylık yıllık enflasyon değil).",
             "Enflasyon")
    # GSYH
    for r in json.loads((HAM / "gdp.json").read_text())[1]:
        ekle("Reel GSYH büyümesi (yıllık)", r["countryiso3code"], r["date"], r["value"], "%", "gerçekleşme",
             "Dünya Bankası (WDI NY.GDP.MKTP.KD.ZG)",
             f"https://api.worldbank.org/v2/country/{r['countryiso3code']}/indicator/NY.GDP.MKTP.KD.ZG?format=json&date={r['date']}",
             "Sabit fiyatlarla GSYH'nin bir önceki yıla göre yüzde değişimi, ulusal hesaplara dayanır.", "Büyüme")
    # Sanayi üretimi
    ip = pd.read_csv(HAM / "ip.csv")
    ip = ip[(ip.FREQ == "A") & (ip.MEASURE == "PRVM")]
    url = f"{O}OECD.SDD.STES,DSD_KEI@DF_KEI,4.0/{{c}}.A.PRVM..{{a}}..{{t}}?startPeriod={{p}}&endPeriod={{p}}"
    not0 = ("OECD ana ekonomik göstergeler: madencilik, imalat, elektrik-gaz-su (BTE) üretim hacmi endeksinin yıllık "
            "ortalamasının bir önceki yıla göre yüzde değişimi.")
    for c in ISO3:
        x = ip[ip.REF_AREA == c]
        gy = x[(x.ACTIVITY == "BTE") & (x.TRANSFORMATION == "GY")]
        if len(gy):
            for _, r in gy.iterrows():
                ekle("Sanayi üretimi, yıllık % değişim", c, int(r.TIME_PERIOD), r.OBS_VALUE, "%", "gerçekleşme", "OECD (DF_KEI)",
                     url.format(c=c, a="BTE", t="GY", p=r.TIME_PERIOD), not0, "Sanayi")
            continue
        ix = x[(x.ACTIVITY == "BTE") & (x.TRANSFORMATION == "_Z")].set_index("TIME_PERIOD").OBS_VALUE.sort_index()
        if len(ix):
            ch = ix.pct_change() * 100
            for p, v in ch.dropna().items():
                ekle("Sanayi üretimi, yıllık % değişim", c, int(p), v, "%", "hesaplama (Dot)", "OECD (DF_KEI)",
                     url.format(c=c, a="BTE", t="_Z", p=p), not0 + " OECD bu ülke için yıllık değişimi yayımlamıyor; "
                     "yıllık endeksten bu çalışmada hesaplandı.", "Sanayi")
            continue
        gy = x[(x.ACTIVITY == "C") & (x.TRANSFORMATION == "GY")]
        for _, r in gy.iterrows():
            ekle("Sanayi üretimi, yıllık % değişim", c, int(r.TIME_PERIOD), r.OBS_VALUE, "%", "gerçekleşme", "OECD (DF_KEI)",
                 url.format(c=c, a="C", t="GY", p=r.TIME_PERIOD),
                 "Yalnız imalat sanayi (C); OECD'de bu ülke için toplam sanayi (BTE) serisi yok. " + not0[33:], "Sanayi")
    # Tüketici güveni
    for _, r in pd.read_csv(HAM / "cc.csv").iterrows():
        ekle("Tüketici güveni, OECD bileşik endeksi (uzun dönem ort.=100)", r.REF_AREA, r.TIME_PERIOD, r.OBS_VALUE, "endeks",
             "gerçekleşme", "OECD (DF_CLI)",
             f"{O}OECD.SDD.STES,DSD_STES@DF_CLI,4.1/{r.REF_AREA}.M.CCICP.IX._Z.AA.IX._Z.H?startPeriod={r.TIME_PERIOD}&endPeriod={r.TIME_PERIOD}",
             "OECD'nin uyumlaştırdığı bileşik tüketici güveni göstergesi, genlik ayarlı; 100 üstü iyimser, altı kötümser. "
             "Ulusal manşet endekslerden farklıdır.", "Güven")

    rows.sort(key=lambda r: (r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Yurt dışı takvim göstergeleri, yeni ülkeler", "tarih": "2026-12-14", "satir": len(rows),
         "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby(["indicator", "region"]).period.agg(["min", "max", "size"]).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
