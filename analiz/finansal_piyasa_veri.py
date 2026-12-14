#!/usr/bin/env python3
"""Finansal piyasalar: döviz kurları, faizler ve tahvil getirileri, hisse senedi endeksleri (14 Aralık 2026).

Çıktı: veriler/dot-finansal-piyasalar-2026-12-14.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/finansal_piyasa_veri.py          (kaynaklardan indirir)
          python3 analiz/finansal_piyasa_veri.py --isle   (yalnız veriler/ham/finansal/ içeriğinden)

Kapsam: Türkiye ve takvim paketlerindeki 19 ekonomi (ABD, Euro Bölgesi, Almanya, Fransa, İtalya, İspanya,
Birleşik Krallık, Japonya, Çin, Kanada, Avustralya, İsviçre, Yeni Zelanda, Güney Kore, Hindistan, Brezilya, Meksika,
Güney Afrika, Rusya).
Kaynaklar (kamuya açık):
- Döviz kurları: BIS WS_XRU, ulusal para / ABD doları, aylık ortalama.
- Uzun vadeli faiz (devlet tahvili, genellikle 10 yıl), kısa vadeli faiz (3 ay), hisse senedi fiyat endeksi:
  OECD DF_FINMARK (aylık). Türkiye için OECD'de faiz serisi yok.
- Türkiye: reeskont faizi, mevduat faizi ve para politikası faizi, IMF MFS_IR (kaynak: TCMB), aylık.
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "finansal"
CIKTI = KOK / "veriler" / "dot-finansal-piyasalar-2026-12-14"
ISO3 = {"TUR": "Türkiye", "USA": "ABD", "EA20": "Euro Bölgesi", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
        "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
        "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
        "ZAF": "Güney Afrika", "RUS": "Rusya"}
ISO2 = {"TR": "Türkiye", "XM": "Euro Bölgesi", "DE": "Almanya", "FR": "Fransa", "IT": "İtalya", "ES": "İspanya",
        "GB": "Birleşik Krallık", "JP": "Japonya", "CN": "Çin", "CA": "Kanada", "AU": "Avustralya", "CH": "İsviçre",
        "NZ": "Yeni Zelanda", "KR": "Güney Kore", "IN": "Hindistan", "BR": "Brezilya", "MX": "Meksika", "ZA": "Güney Afrika",
        "RU": "Rusya"}
O = "https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_FINMARK,4.0/"
BIS = "https://stats.bis.org/api/v1/data/WS_XRU/"
IMF = "https://api.imf.org/external/sdmx/2.1/data/IMF.STA,MFS_IR/"
OECD_AD = {"IRLT": ("Uzun vadeli faiz (devlet tahvili getirisi)", "% yıllık", "Faiz"),
           "IR3TIB": ("Kısa vadeli faiz (3 aylık piyasa faizi)", "% yıllık", "Faiz"),
           "SHARE": ("Hisse senedi fiyat endeksi", "endeks (2015=100)", "Borsa")}
IMF_AD = {"DISR_RT_PT_A_PT": "Reeskont faizi", "MFS135_RT_PT_A_PT": "Mevduat faizi (ortalama)",
          "MFS166_RT_PT_A_PT": "Para politikasıyla ilişkili faiz"}


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    c3 = "+".join(ISO3)
    subprocess.run(["curl", "-sS", "-m", "600", "-o", str(HAM / "oecd.tam.csv"),
                    f"{O}{c3}.M.IR3TIB+IRLT+SHARE........?format=csvfile"], check=True)
    d = pd.read_csv(HAM / "oecd.tam.csv")
    d[["REF_AREA", "MEASURE", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "oecd_finmark.csv", index=False)
    (HAM / "oecd.tam.csv").unlink()
    subprocess.run(["curl", "-sS", "-m", "400", "-o", str(HAM / "bis_xru.json"),
                    f"{BIS}M.{'+'.join(ISO2)}/all?detail=dataonly&format=sdmx-json"], check=True)
    subprocess.run(["curl", "-sS", "-m", "400", "-H", "Accept: application/vnd.sdmx.data+csv;version=1.0.0",
                    "-o", str(HAM / "imf.tam.csv"), f"{IMF}TUR..M"], check=True)
    d = pd.read_csv(HAM / "imf.tam.csv", low_memory=False).dropna(subset=["TIME_PERIOD"])
    d[["INDICATOR", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "imf_mfs_ir_tur.csv", index=False)
    (HAM / "imf.tam.csv").unlink()


rows = []


def ekle(ind, reg, per, val, unit, src, url, note, tema):
    if val is None or pd.isna(val):
        return
    rows.append(dict(indicator=ind, region=reg, period=per, value=round(float(val), 4), unit=unit, status="gerçekleşme",
                     source=src, source_url=url, note=note, tema=tema))


def main():
    # Döviz kurları (BIS)
    b = json.loads((HAM / "bis_xru.json").read_text())
    dims = b["data"]["structure"]["dimensions"]
    sd = {d["id"]: (i, d["values"]) for i, d in enumerate(dims["series"])}
    tv = [v["id"] for v in dims["observation"][0]["values"]]
    for key, s in b["data"]["dataSets"][0]["series"].items():
        k = key.split(":")
        area = sd["REF_AREA"][1][int(k[sd["REF_AREA"][0]])]["id"]
        cur = sd["CURRENCY"][1][int(k[sd["CURRENCY"][0]])]["id"]
        coll = sd["COLLECTION"][1][int(k[sd["COLLECTION"][0]])]["id"]
        if coll != "A" or area not in ISO2:
            continue
        for t, ob in s["observations"].items():
            ekle(f"Döviz kuru, {cur} / ABD doları (aylık ortalama)", ISO2[area], tv[int(t)], ob[0], f"{cur} per USD",
                 "BIS (WS_XRU)", "https://data.bis.org/topics/XRU", f"M.{area}.{cur}.A", "Döviz")
    # OECD
    o = pd.read_csv(HAM / "oecd_finmark.csv")
    for _, r in o.iterrows():
        ad, unit, tema = OECD_AD[r.MEASURE]
        ekle(ad, ISO3[r.REF_AREA], r.TIME_PERIOD, r.OBS_VALUE, unit, "OECD (DF_FINMARK)", "https://data-explorer.oecd.org/ (DF_FINMARK)", f"{r.REF_AREA}.M.{r.MEASURE}", tema)
    # Türkiye faizleri (IMF)
    i = pd.read_csv(HAM / "imf_mfs_ir_tur.csv")
    for _, r in i.iterrows():
        ekle(f"{IMF_AD[r.INDICATOR]} (Türkiye)", "Türkiye", r.TIME_PERIOD.replace("-M", "-"), r.OBS_VALUE, "% yıllık",
             "IMF MFS_IR (kaynak: TCMB)", "https://data.imf.org/ (MFS_IR)", f"TUR.{r.INDICATOR}.M",
             "Faiz")

    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Finansal piyasalar: döviz, faiz, borsa", "tarih": "2026-12-14", "satir": len(rows), "sema": list(rows[0]),
         "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    g = df.assign(g=df.indicator.str.split(",").str[0].str.split(" \\(").str[0]).groupby(["g", "region"]).period.agg(["min", "max"])
    print(g.unstack(0).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
