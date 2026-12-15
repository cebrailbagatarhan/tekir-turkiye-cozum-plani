#!/usr/bin/env python3
"""Enerji ve elektrik üretimi paketi (15 Aralık 2026).

Çıktı: veriler/claude-enerji-elektrik-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/enerji_elektrik_veri.py          (Our World in Data'dan indirir)
          python3 analiz/enerji_elektrik_veri.py --isle   (yalnız veriler/ham/enerji_elektrik/ içeriğinden)

Kapsam: Türkiye, takvim paketlerindeki 18 ülke, Avrupa Birliği (27) ve Dünya.
Kaynak: Our World in Data enerji veri seti (github.com/owid/energy-data). Elektrik üretimi 2000 sonrası Ember,
öncesi Energy Institute Statistical Review; birincil enerji 1965 sonrası Energy Institute. Fosil dışı kaynakların
birincil enerjisi "ikame yöntemi"yle hesaplanır (OWID/EI yöntemi).
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "enerji_elektrik"
CIKTI = KOK / "veriler" / "claude-enerji-elektrik-2026-12-15"
URL = "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv"
AD = {"Turkey": "Türkiye", "United States": "ABD", "European Union (27)": "Avrupa Birliği (27)", "Germany": "Almanya",
      "France": "Fransa", "Italy": "İtalya", "Spain": "İspanya", "United Kingdom": "Birleşik Krallık", "Japan": "Japonya",
      "China": "Çin", "Canada": "Kanada", "Australia": "Avustralya", "Switzerland": "İsviçre", "New Zealand": "Yeni Zelanda",
      "South Korea": "Güney Kore", "India": "Hindistan", "Brazil": "Brezilya", "Mexico": "Meksika",
      "South Africa": "Güney Afrika", "Russia": "Rusya", "World": "Dünya"}
KAYNAK = {"coal": "kömür", "gas": "doğal gaz", "oil": "petrol", "nuclear": "nükleer", "hydro": "hidroelektrik",
          "wind": "rüzgâr", "solar": "güneş", "biofuel": "biyoenerji", "renewables": "yenilenebilir toplam",
          "low_carbon": "düşük karbonlu (yenilenebilir + nükleer)", "fossil": "fosil toplam"}
SEC = {  # sütun: (gösterge, birim, tema)
    "electricity_generation": ("Elektrik üretimi, toplam", "TWh", "Elektrik"),
    "electricity_demand": ("Elektrik talebi", "TWh", "Elektrik"),
    "electricity_demand_per_capita": ("Kişi başı elektrik talebi", "kWh", "Elektrik"),
    "per_capita_electricity": ("Kişi başı elektrik üretimi", "kWh", "Elektrik"),
    "net_elec_imports": ("Net elektrik ithalatı", "TWh", "Elektrik"),
    "net_elec_imports_share_demand": ("Net elektrik ithalatı, talebin %", "%", "Elektrik"),
    "carbon_intensity_elec": ("Elektriğin karbon yoğunluğu", "g CO2e/kWh", "Elektrik"),
    "greenhouse_gas_emissions": ("Elektrik üretiminden sera gazı emisyonu", "milyon ton CO2e", "Elektrik"),
    "other_renewable_electricity": ("Elektrik üretimi, diğer yenilenebilir (biyoenerji dahil)", "TWh", "Elektrik"),
    "other_renewables_share_elec": ("Elektrik üretimindeki pay, diğer yenilenebilir (biyoenerji dahil)", "%", "Elektrik"),
    "other_renewable_exc_biofuel_electricity": ("Elektrik üretimi, diğer yenilenebilir (jeotermal, dalga vb.)", "TWh", "Elektrik"),
    "other_renewables_share_elec_exc_biofuel": ("Elektrik üretimindeki pay, diğer yenilenebilir (jeotermal, dalga vb.)", "%",
                                                "Elektrik"),
    "primary_energy_consumption": ("Birincil enerji tüketimi, toplam", "TWh", "Birincil enerji"),
    "energy_per_capita": ("Kişi başı birincil enerji tüketimi", "kWh", "Birincil enerji"),
    "energy_per_gdp": ("Birincil enerji yoğunluğu (GSYH başına)", "kWh / 2011 uluslararası $", "Birincil enerji"),
    "electricity_share_energy": ("Elektriğin birincil enerjideki payı", "%", "Birincil enerji"),
    "coal_production": ("Kömür üretimi", "TWh", "Üretim"),
    "oil_production": ("Petrol üretimi", "TWh", "Üretim"),
    "gas_production": ("Doğal gaz üretimi", "TWh", "Üretim"),
}
for k, ad in KAYNAK.items():
    SEC[f"{k}_electricity"] = (f"Elektrik üretimi, {ad}", "TWh", "Elektrik")
    SEC[f"{k}_share_elec"] = (f"Elektrik üretimindeki pay, {ad}", "%", "Elektrik")
    SEC[f"{k}_consumption" if k != "fossil" else "fossil_fuel_consumption"] = (f"Birincil enerji tüketimi, {ad}", "TWh",
                                                                                  "Birincil enerji")
    SEC[f"{k}_share_energy"] = (f"Birincil enerjideki pay, {ad}", "%", "Birincil enerji")
# OWID'de birincil enerjideki "biofuel" sıvı biyoyakıttır; elektrikteki "biofuel" ise biyoenerjidir (katı biyokütle dahil).
SEC["biofuel_consumption"] = ("Birincil enerji tüketimi, sıvı biyoyakıt", "TWh", "Birincil enerji")
SEC["biofuel_share_energy"] = ("Birincil enerjideki pay, sıvı biyoyakıt", "%", "Birincil enerji")


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "owid.tam.csv"
    subprocess.run(["curl", "-sS", "-m", "300", "-o", str(tmp), URL], check=True)
    d = pd.read_csv(tmp)
    d = d[d.country.isin(AD)][["country", "year"] + list(SEC)]
    d.dropna(how="all", subset=list(SEC)).to_csv(HAM / "owid_enerji_secim.csv", index=False)
    tmp.unlink()


def main():
    d = pd.read_csv(HAM / "owid_enerji_secim.csv")
    u = d.melt(id_vars=["country", "year"], var_name="kod", value_name="deger").dropna()
    rows = []
    for r in u.itertuples(index=False):
        ad, unit, tema = SEC[r.kod]
        rows.append(dict(indicator=ad, region=AD[r.country], period=str(int(r.year)), value=round(float(r.deger), 3),
                         unit=unit, status="gerçekleşme", source="Our World in Data (Ember, Energy Institute)",
                         source_url="https://github.com/owid/energy-data", note=r.kod, tema=tema))
    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Enerji ve elektrik üretimi (OWID: Ember, Energy Institute)", "tarih": "2026-12-15", "satir": len(rows),
         "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby(["tema", "indicator"]).agg(bolge=("region", "nunique"), ilk=("period", "min"),
                                                 son=("period", "max")).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
