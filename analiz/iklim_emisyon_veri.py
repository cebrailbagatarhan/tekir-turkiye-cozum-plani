#!/usr/bin/env python3
"""CO2, sera gazı ve hava kirliliği paketi (15 Aralık 2026).

Çıktı: veriler/claude-iklim-emisyon-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/iklim_emisyon_veri.py          (kaynaklardan indirir)
          python3 analiz/iklim_emisyon_veri.py --isle   (yalnız veriler/ham/iklim_emisyon/ içeriğinden)

Kapsam: Türkiye, takvim paketlerindeki 18 ülke, Avrupa Birliği (27) ve Dünya.
Kaynaklar (kamuya açık):
- Our World in Data CO2 veri seti (github.com/owid/co2-data): fosil CO2 ve yakıt kırılımı Global Carbon Project
  (Global Carbon Budget 2025), tüketim bazlı CO2 GCP, CH4/N2O/toplam sera gazı ve sıcaklık katkısı Jones vd. (2024).
- Dünya Bankası WDI: PM2.5 maruziyeti, orman alanı, su stresi, korunan alanlar.
"""
import csv
import io
import json
import pathlib
import subprocess
import sys
import time
import zipfile

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "iklim_emisyon"
CIKTI = KOK / "veriler" / "claude-iklim-emisyon-2026-12-15"
URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
AD = {"Turkey": "Türkiye", "United States": "ABD", "European Union (27)": "Avrupa Birliği (27)", "Germany": "Almanya",
      "France": "Fransa", "Italy": "İtalya", "Spain": "İspanya", "United Kingdom": "Birleşik Krallık", "Japan": "Japonya",
      "China": "Çin", "Canada": "Kanada", "Australia": "Avustralya", "Switzerland": "İsviçre", "New Zealand": "Yeni Zelanda",
      "South Korea": "Güney Kore", "India": "Hindistan", "Brazil": "Brezilya", "Mexico": "Meksika",
      "South Africa": "Güney Afrika", "Russia": "Rusya", "World": "Dünya"}
AD3 = {"TUR": "Türkiye", "USA": "ABD", "EUU": "Avrupa Birliği (27)", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
       "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
       "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya", "WLD": "Dünya"}
GCP, JONES = "Our World in Data (Global Carbon Project)", "Our World in Data (Jones vd. 2024)"
SEC = {  # sütun: (gösterge, birim, kaynak, tema)
    "co2": ("Fosil CO2 emisyonu (arazi kullanımı hariç)", "milyon ton CO2", GCP, "CO2"),
    "co2_per_capita": ("Kişi başı fosil CO2 emisyonu", "ton CO2", GCP, "CO2"),
    "co2_including_luc": ("CO2 emisyonu, arazi kullanımı değişimi dahil", "milyon ton CO2", GCP, "CO2"),
    "land_use_change_co2": ("Arazi kullanımı değişiminden CO2", "milyon ton CO2", GCP, "CO2"),
    "coal_co2": ("Fosil CO2 emisyonu, kömür", "milyon ton CO2", GCP, "CO2"),
    "oil_co2": ("Fosil CO2 emisyonu, petrol", "milyon ton CO2", GCP, "CO2"),
    "gas_co2": ("Fosil CO2 emisyonu, doğal gaz", "milyon ton CO2", GCP, "CO2"),
    "cement_co2": ("Fosil CO2 emisyonu, çimento", "milyon ton CO2", GCP, "CO2"),
    "flaring_co2": ("Fosil CO2 emisyonu, gaz yakma (flaring)", "milyon ton CO2", GCP, "CO2"),
    "other_industry_co2": ("Fosil CO2 emisyonu, diğer sanayi", "milyon ton CO2", GCP, "CO2"),
    "consumption_co2": ("Tüketim bazlı CO2 emisyonu", "milyon ton CO2", GCP, "CO2"),
    "consumption_co2_per_capita": ("Kişi başı tüketim bazlı CO2 emisyonu", "ton CO2", GCP, "CO2"),
    "trade_co2_share": ("Ticarete gömülü net CO2, üretim bazlı emisyonun %", "%", GCP, "CO2"),
    "co2_per_gdp": ("GSYH başına fosil CO2", "kg CO2 / 2011 uluslararası $", GCP, "CO2"),
    "co2_per_unit_energy": ("Birincil enerji başına fosil CO2", "kg CO2 / kWh", GCP, "CO2"),
    "cumulative_co2": ("Birikimli fosil CO2 emisyonu", "milyon ton CO2", GCP, "CO2"),
    "share_global_co2": ("Dünya fosil CO2 emisyonundaki pay", "%", GCP, "CO2"),
    "share_global_cumulative_co2": ("Dünya birikimli fosil CO2 emisyonundaki pay", "%", GCP, "CO2"),
    "total_ghg": ("Toplam sera gazı emisyonu (arazi kullanımı dahil)", "milyon ton CO2e", JONES, "Sera gazı"),
    "total_ghg_excluding_lucf": ("Toplam sera gazı emisyonu (arazi kullanımı hariç)", "milyon ton CO2e", JONES, "Sera gazı"),
    "ghg_per_capita": ("Kişi başı sera gazı emisyonu (arazi kullanımı dahil)", "ton CO2e", JONES, "Sera gazı"),
    "ghg_excluding_lucf_per_capita": ("Kişi başı sera gazı emisyonu (arazi kullanımı hariç)", "ton CO2e", JONES, "Sera gazı"),
    "methane": ("Metan (CH4) emisyonu", "milyon ton CO2e", JONES, "Sera gazı"),
    "nitrous_oxide": ("Diazot monoksit (N2O) emisyonu", "milyon ton CO2e", JONES, "Sera gazı"),
    "temperature_change_from_ghg": ("Sera gazı emisyonlarının küresel ısınmaya katkısı", "°C", JONES, "Sera gazı"),
    "share_of_temperature_change_from_ghg": ("Küresel ısınmaya katkı payı", "%", JONES, "Sera gazı"),
}
WDI = {
    "EN.ATM.PM25.MC.M3": ("PM2.5 ortalama yıllık maruziyet", "µg/m³"),
    "EN.ATM.PM25.MC.ZS": ("WHO PM2.5 kılavuz değerini aşan maruziyetteki nüfus", "% nüfus"),
    "AG.LND.FRST.ZS": ("Orman alanı", "% kara alanı"),
    "ER.H2O.FWST.ZS": ("Su stresi (tatlı su çekimi, kullanılabilir kaynağın %)", "%"),
    "ER.PTD.TOTL.ZS": ("Korunan kara ve deniz alanları", "% toplam alan"),
}
WB = "https://api.worldbank.org/v2/en/indicator/{i}?downloadformat=csv"


def wb_toplu(kod, ulkeler, deneme=4):
    """WDI göstergesini toplu CSV (zip) olarak indirir; uzun biçim döndürür. (JSON API sık zaman aşımına düşüyor.)"""
    for k in range(deneme):
        try:
            zb = subprocess.run(["curl", "-sS", "-L", "-m", "120", WB.format(i=kod)], capture_output=True, check=True).stdout
            with zipfile.ZipFile(io.BytesIO(zb)) as z:
                ad = next(n for n in z.namelist() if n.startswith("API_"))
                d = pd.read_csv(z.open(ad), skiprows=4)
            break
        except Exception:
            if k == deneme - 1:
                raise
            time.sleep(10 * (k + 1))
    d = d[d["Country Code"].isin(ulkeler)]
    yil = [c for c in d.columns if c.isdigit()]
    u = d.melt(id_vars=["Country Code"], value_vars=yil, var_name="yil", value_name="deger").dropna()
    u = u.rename(columns={"Country Code": "ulke"})
    u.insert(1, "gosterge", kod)
    return u[["ulke", "gosterge", "yil", "deger"]].sort_values(["ulke", "yil"])


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "owid.tam.csv"
    subprocess.run(["curl", "-sS", "-m", "300", "-o", str(tmp), URL], check=True)
    d = pd.read_csv(tmp)
    d = d[d.country.isin(AD)][["country", "year"] + list(SEC)]
    d.dropna(how="all", subset=list(SEC)).to_csv(HAM / "owid_co2_secim.csv", index=False)
    tmp.unlink()
    tum = pd.concat([wb_toplu(i, AD3) for i in WDI])
    tum.to_csv(HAM / "wdi_cevre.csv", index=False)


def main():
    d = pd.read_csv(HAM / "owid_co2_secim.csv")
    u = d.melt(id_vars=["country", "year"], var_name="kod", value_name="deger").dropna()
    rows = []
    for r in u.itertuples(index=False):
        ad, unit, src, tema = SEC[r.kod]
        rows.append(dict(indicator=ad, region=AD[r.country], period=str(int(r.year)), value=round(float(r.deger), 4),
                         unit=unit, status="gerçekleşme", source=src, source_url="https://github.com/owid/co2-data",
                         note=r.kod, tema=tema))
    w = pd.read_csv(HAM / "wdi_cevre.csv")
    for r in w.itertuples(index=False):
        ad, unit = WDI[r.gosterge]
        rows.append(dict(indicator=ad, region=AD3[r.ulke], period=str(int(r.yil)), value=round(float(r.deger), 3), unit=unit,
                         status="gerçekleşme", source="Dünya Bankası (WDI)", source_url="https://data.worldbank.org/",
                         note=r.gosterge, tema="Çevre"))
    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        wr.writeheader()
        wr.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "CO2, sera gazı ve hava kirliliği (OWID: GCP, Jones vd.; Dünya Bankası)", "tarih": "2026-12-15",
         "satir": len(rows), "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby(["tema", "indicator"]).agg(bolge=("region", "nunique"), ilk=("period", "min"),
                                                 son=("period", "max")).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
