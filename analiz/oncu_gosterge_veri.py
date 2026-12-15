#!/usr/bin/env python3
"""Öncü göstergeler ve iş dünyası güveni paketi (15 Aralık 2026).

Çıktı: veriler/dot-oncu-gostergeler-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/oncu_gosterge_veri.py          (OECD'den indirir)
          python3 analiz/oncu_gosterge_veri.py --isle   (yalnız veriler/ham/oncu/ içeriğinden)

Kapsam: Türkiye ve takvim paketlerindeki 19 ekonomi (Euro Bölgesi = EA20).
Kaynak: OECD DF_CLI (ana ekonomik göstergeler), aylık, genlik ayarlı:
- Bileşik öncü gösterge (CLI), uzun dönem ortalaması 100
- Bileşik iş dünyası güven göstergesi (BCI), uzun dönem ortalaması 100
Tüketici güveni (CCICP) PR #22 ve #26'da olduğu için burada yok.
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "oncu"
CIKTI = KOK / "veriler" / "dot-oncu-gostergeler-2026-12-15"
AD3 = {"TUR": "Türkiye", "USA": "ABD", "EA20": "Euro Bölgesi", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
       "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
       "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya"}
AD = {"LI": ("Bileşik öncü gösterge (CLI)", "Öncü"), "BCICP": ("İş dünyası güven göstergesi, OECD bileşik endeksi", "Güven")}
URL = "https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI,4.1/{c}.M.LI+BCICP...AA...?format=csvfile"


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "cli.tam.csv"
    subprocess.run(["curl", "-sS", "-m", "600", "-o", str(tmp), URL.format(c="+".join(AD3))], check=True)
    d = pd.read_csv(tmp)
    d[["REF_AREA", "MEASURE", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "oecd_cli_bci.csv", index=False)
    tmp.unlink()


def main():
    d = pd.read_csv(HAM / "oecd_cli_bci.csv")
    rows = []
    for _, r in d.iterrows():
        ad, tema = AD[r.MEASURE]
        rows.append(dict(indicator=f"{ad} (uzun dönem ort.=100)", region=AD3[r.REF_AREA], period=r.TIME_PERIOD,
                         value=round(float(r.OBS_VALUE), 3), unit="endeks", status="gerçekleşme", source="OECD (DF_CLI)",
                         source_url="https://data-explorer.oecd.org/", note=f"{r.REF_AREA}.M.{r.MEASURE}, genlik ayarlı",
                         tema=tema))
    rows.sort(key=lambda r: (r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Öncü göstergeler ve iş dünyası güveni (OECD)", "tarih": "2026-12-15", "satir": len(rows),
         "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    print(len(rows), "satır")


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
