#!/usr/bin/env python3
"""Perakende satış hacmi ve otomobil kayıtları paketi (15 Aralık 2026).

Çıktı: veriler/dot-perakende-otomobil-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/perakende_otomobil_veri.py          (OECD'den indirir)
          python3 analiz/perakende_otomobil_veri.py --isle   (yalnız veriler/ham/perakende/ içeriğinden)

Kapsam: Türkiye ve takvim paketlerindeki 19 ekonomi (Euro Bölgesi = EA20).
Kaynak: OECD ana ekonomik göstergeler (DF_KEI), aylık, mevsimsellikten arındırılmış:
- Perakende satış hacmi (G47): endeks (2015=100), geçen yılın aynı ayına göre değişim
- Binek otomobil kayıtları (G45): endeks (2015=100), geçen yılın aynı ayına göre değişim
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "perakende"
CIKTI = KOK / "veriler" / "dot-perakende-otomobil-2026-12-15"
AD3 = {"TUR": "Türkiye", "USA": "ABD", "EA20": "Euro Bölgesi", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
       "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
       "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya"}
AD = {"TOVM": ("Perakende satış hacmi", "Perakende"), "TOCAPA": ("Binek otomobil kayıtları", "Otomobil")}
DON = {"_Z": ("endeks", "endeks (2015=100)"), "GY": ("yıllık değişim", "%")}
URL = "https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_KEI@DF_KEI,4.0/{c}.M.TOVM+TOCAPA.....?format=csvfile"


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "kei.tam.csv"
    subprocess.run(["curl", "-sS", "-m", "600", "-o", str(tmp), URL.format(c="+".join(AD3))], check=True)
    d = pd.read_csv(tmp)
    d = d[d.TRANSFORMATION.isin(DON)]
    d[["REF_AREA", "MEASURE", "TRANSFORMATION", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "oecd_kei_perakende_otomobil.csv",
                                                                                    index=False)
    tmp.unlink()


def main():
    d = pd.read_csv(HAM / "oecd_kei_perakende_otomobil.csv")
    rows = []
    for _, r in d.iterrows():
        ad, tema = AD[r.MEASURE]
        tur, birim = DON[r.TRANSFORMATION]
        rows.append(dict(indicator=f"{ad}, {tur} (mevsimsellikten arındırılmış)", region=AD3[r.REF_AREA], period=r.TIME_PERIOD,
                         value=round(float(r.OBS_VALUE), 3), unit=birim, status="gerçekleşme", source="OECD (DF_KEI)",
                         source_url="https://data-explorer.oecd.org/", note=f"{r.REF_AREA}.M.{r.MEASURE}.{r.TRANSFORMATION}",
                         tema=tema))
    rows.sort(key=lambda r: (r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Perakende satış hacmi ve otomobil kayıtları (OECD)", "tarih": "2026-12-15", "satir": len(rows),
         "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    print(len(rows), "satır")


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
