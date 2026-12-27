#!/usr/bin/env python3
"""Nüfus, demografi ve ücretler paketi (14 Aralık 2026).

Çıktı: veriler/dot-nufus-ucret-2026-12-14.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/nufus_ucret_veri.py          (kaynaklardan indirir)
          python3 analiz/nufus_ucret_veri.py --isle   (yalnız veriler/ham/nufus_ucret/ içeriğinden)

Kapsam: Türkiye, takvim paketlerindeki 18 ülke ve Euro Bölgesi (Dünya Bankası "EMU" toplamı).
Kaynaklar (kamuya açık):
- Dünya Bankası WDI (BM Nüfus Bölümü ve ulusal istatistik kurumları kaynaklı), yıllık, 1960–2024: nüfus, nüfus artışı,
  yaş grupları, bağımlılık oranları, doğurganlık, doğuşta yaşam beklentisi, kaba doğum/ölüm hızı, bebek ölüm hızı,
  kentleşme, net göç.
- OECD ortalama yıllık ücretler (AV_AN_WAGE), 2025 sabit fiyatları ve SAGP ile ABD doları, 1990–2025 (OECD ülkeleri).
"""
import csv
import json
import pathlib
import subprocess
import sys
import time

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "nufus_ucret"
CIKTI = KOK / "veriler" / "dot-nufus-ucret-2026-12-14"
AD3 = {"TUR": "Türkiye", "USA": "ABD", "EMU": "Euro Bölgesi", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
       "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
       "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya", "OECD": "OECD ortalaması"}
WDI = {
    "SP.POP.TOTL": ("Nüfus", "kişi"), "SP.POP.GROW": ("Nüfus artış hızı", "%"),
    "SP.POP.0014.TO.ZS": ("0–14 yaş nüfus payı", "% nüfus"), "SP.POP.1564.TO.ZS": ("15–64 yaş nüfus payı", "% nüfus"),
    "SP.POP.65UP.TO.ZS": ("65 yaş ve üzeri nüfus payı", "% nüfus"),
    "SP.POP.DPND": ("Yaş bağımlılık oranı", "% çalışma çağı nüfusu"),
    "SP.POP.DPND.OL": ("Yaşlı bağımlılık oranı", "% çalışma çağı nüfusu"),
    "SP.DYN.TFRT.IN": ("Toplam doğurganlık hızı", "kadın başına doğum"),
    "SP.DYN.LE00.IN": ("Doğuşta yaşam beklentisi", "yıl"), "SP.DYN.CBRT.IN": ("Kaba doğum hızı", "binde"),
    "SP.DYN.CDRT.IN": ("Kaba ölüm hızı", "binde"), "SP.DYN.IMRT.IN": ("Bebek ölüm hızı", "1.000 canlı doğumda"),
    "SP.URB.TOTL.IN.ZS": ("Kentsel nüfus payı", "% nüfus"), "SM.POP.NETM": ("Net göç", "kişi"),
}
WB = "https://api.worldbank.org/v2/country/{c}/indicator/{i}?format=json&per_page=5000"
OECD_W = "https://sdmx.oecd.org/public/rest/data/OECD.ELS.SAE,DSD_EARNINGS@AV_AN_WAGE,1.0/all?format=csvfile"


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    c = ";".join(k for k in AD3 if k != "OECD")
    tum = []
    for i in WDI:
        out = subprocess.run(["curl", "-sS", "-m", "200", WB.format(c=c, i=i)], capture_output=True, text=True, check=True).stdout
        for r in json.loads(out)[1] or []:
            if r["value"] is not None:
                tum.append([r["countryiso3code"], i, r["date"], r["value"]])
        time.sleep(1)
    pd.DataFrame(tum, columns=["ulke", "gosterge", "yil", "deger"]).to_csv(HAM / "wdi_demografi.csv", index=False)
    subprocess.run(["curl", "-sS", "-m", "300", "-o", str(HAM / "w.tam.csv"), OECD_W], check=True)
    d = pd.read_csv(HAM / "w.tam.csv")
    d = d[(d.UNIT_MEASURE == "USD_PPP") & d.REF_AREA.isin(AD3)]
    d[["REF_AREA", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "oecd_ortalama_ucret.csv", index=False)
    (HAM / "w.tam.csv").unlink()


rows = []


def main():
    w = pd.read_csv(HAM / "wdi_demografi.csv")
    for _, r in w.iterrows():
        ad, unit = WDI[r.gosterge]
        rows.append(dict(indicator=ad, region=AD3[r.ulke], period=str(int(r.yil)), value=round(float(r.deger), 3), unit=unit,
                         status="gerçekleşme", source="Dünya Bankası (WDI)", source_url="https://data.worldbank.org/",
                         note=r.gosterge, tema="Nüfus"))
    o = pd.read_csv(HAM / "oecd_ortalama_ucret.csv")
    for _, r in o.iterrows():
        rows.append(dict(indicator="Ortalama yıllık ücret (2025 sabit fiyatları, SAGP)", region=AD3[r.REF_AREA],
                         period=str(int(r.TIME_PERIOD)), value=round(float(r.OBS_VALUE), 0), unit="ABD doları, SAGP",
                         status="gerçekleşme", source="OECD (AV_AN_WAGE)", source_url="https://data-explorer.oecd.org/",
                         note="Tam zamanlı eşdeğer çalışan başına ortalama yıllık ücret", tema="Ücret"))
    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        wr.writeheader()
        wr.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Nüfus, demografi ve ücretler", "tarih": "2026-12-14", "satir": len(rows), "sema": list(rows[0]),
         "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby("indicator").agg(bolge=("region", "nunique"), ilk=("period", "min"), son=("period", "max")).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
