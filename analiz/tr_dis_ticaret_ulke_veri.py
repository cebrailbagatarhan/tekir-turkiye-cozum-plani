#!/usr/bin/env python3
"""Türkiye'nin ülkelere göre dış ticareti (15 Aralık 2026).

Çıktı: veriler/dot-tr-dis-ticaret-ulkeler-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/tr_dis_ticaret_ulke_veri.py          (IMF'den indirir)
          python3 analiz/tr_dis_ticaret_ulke_veri.py --isle   (yalnız veriler/ham/tr_ticaret/ içeriğinden)

Kaynak: IMF Uluslararası Mal Ticareti İstatistikleri (IMTS, eski adıyla DOTS), Türkiye'nin bildirdiği ihracat (FOB)
ve ithalat (CIF), ortak ülkeye göre, aylık, milyon ABD doları (kaynak: TÜİK).
Kapsam: 2025 toplam ticaretine (ihracat + ithalat) göre ilk 30 ortak ülke ve 10 ülke grubu (dünya, AB, Euro Bölgesi,
gelişmiş ve gelişmekte olan ekonomiler, bölgeler).
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "tr_ticaret"
CIKTI = KOK / "veriler" / "dot-tr-dis-ticaret-ulkeler-2026-12-15"
URL = "https://api.imf.org/external/sdmx/2.1/data/IMF.STA,IMTS/TUR.XG_FOB_USD+MG_CIF_USD..M"
GRUP = {"G001": "Dünya", "G998": "Avrupa Birliği", "G163": "Euro Bölgesi", "G110": "Gelişmiş ekonomiler",
        "G200": "Gelişmekte olan ekonomiler", "GX405": "Orta Doğu", "GX901": "Bağımsız Devletler Topluluğu",
        "GX605": "Afrika", "G505": "Gelişmekte olan Asya", "G205": "Latin Amerika ve Karayipler"}
ULKE = {"DEU": "Almanya", "CHN": "Çin", "RUS": "Rusya", "USA": "ABD", "ITA": "İtalya", "GBR": "Birleşik Krallık",
        "FRA": "Fransa", "ESP": "İspanya", "IRQ": "Irak", "ARE": "Birleşik Arap Emirlikleri", "CHE": "İsviçre",
        "KOR": "Güney Kore", "NLD": "Hollanda", "POL": "Polonya", "ROU": "Romanya", "IND": "Hindistan", "BGR": "Bulgaristan",
        "BEL": "Belçika", "JPN": "Japonya", "AZE": "Azerbaycan", "ISR": "İsrail", "EGY": "Mısır", "IRN": "İran",
        "SAU": "Suudi Arabistan", "GRC": "Yunanistan", "BRA": "Brezilya", "CZE": "Çekya", "HUN": "Macaristan",
        "MYS": "Malezya", "KAZ": "Kazakistan", "UKR": "Ukrayna", "SVK": "Slovakya", "AUT": "Avusturya", "SWE": "İsveç",
        "IDN": "Endonezya", "VNM": "Vietnam", "TWN": "Tayvan", "PRT": "Portekiz", "LBY": "Libya", "GEO": "Gürcistan",
        "DZA": "Cezayir", "NOR": "Norveç", "DNK": "Danimarka", "IRL": "İrlanda", "TKM": "Türkmenistan", "QAT": "Katar",
        "MAR": "Fas", "SGP": "Singapur", "MEX": "Meksika", "CAN": "Kanada", "TUN": "Tunus", "CHL": "Şili", "ARG": "Arjantin",
        "THA": "Tayland", "SRB": "Sırbistan", "KWT": "Kuveyt", "OMN": "Umman", "LBN": "Lübnan", "SYR": "Suriye",
        "UZB": "Özbekistan", "TUR": "Türkiye", "HKG": "Hong Kong", "AUS": "Avustralya", "ZAF": "Güney Afrika"}
AKIS = {"XG_FOB_USD": "Türkiye'nin ihracatı (FOB)", "MG_CIF_USD": "Türkiye'nin ithalatı (CIF)"}


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "imts.tam.csv"
    subprocess.run(["curl", "-sS", "-m", "900", "-H", "Accept: application/vnd.sdmx.data+csv;version=1.0.0", "-o", str(tmp), URL],
                   check=True)
    d = pd.read_csv(tmp, low_memory=False).dropna(subset=["TIME_PERIOD", "OBS_VALUE"])
    d[["INDICATOR", "COUNTERPART_COUNTRY", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "imts_tur_tum.csv.tmp", index=False)
    tmp.unlink()
    secim(pd.read_csv(HAM / "imts_tur_tum.csv.tmp"))
    (HAM / "imts_tur_tum.csv.tmp").unlink()


def secim(d):
    """2025 toplam ticaretine göre ilk 30 ülke + gruplar; ham dosyaya yalnız bunları yazar."""
    ulke = d[d.COUNTERPART_COUNTRY.str.fullmatch(r"[A-Z]{3}")]  # grup kodları rakam içerir (G001, GX405)
    top = (ulke[ulke.TIME_PERIOD.str.startswith("2025")].groupby("COUNTERPART_COUNTRY").OBS_VALUE.sum()
           .sort_values(ascending=False).head(30).index.tolist())
    eksik = [c for c in top if c not in ULKE]
    assert not eksik, f"Türkçe adı eksik ülke: {eksik}"
    keep = d[d.COUNTERPART_COUNTRY.isin(top + list(GRUP))]
    keep.to_csv(HAM / "imts_tur_secili.csv", index=False)
    (HAM / "ilk30_2025.txt").write_text("\n".join(top) + "\n")


def main():
    d = pd.read_csv(HAM / "imts_tur_secili.csv")
    rows = []
    for _, r in d.iterrows():
        c = r.COUNTERPART_COUNTRY
        ad = GRUP.get(c) or ULKE[c]
        rows.append(dict(indicator=f"{AKIS[r.INDICATOR]}, ortak: {ad}", region="Türkiye", period=r.TIME_PERIOD.replace("-M", "-"),
                         value=round(r.OBS_VALUE / 1e6, 3), unit="milyon ABD doları", status="gerçekleşme",
                         source="IMF IMTS (kaynak: TÜİK)", source_url="https://data.imf.org/ (IMTS)",
                         note=f"TUR.{r.INDICATOR}.{c}.M", tema="Grup" if c in GRUP else "Ülke"))
    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Türkiye'nin ülkelere göre dış ticareti (IMF IMTS)", "tarih": "2026-12-15", "satir": len(rows),
         "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    print(len(rows), "satır")


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
