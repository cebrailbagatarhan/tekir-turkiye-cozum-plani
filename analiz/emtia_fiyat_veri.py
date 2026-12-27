#!/usr/bin/env python3
"""Emtia ve ürün fiyatları paketi (14 Aralık 2026).

Çıktı: veriler/dot-emtia-fiyatlari-2026-12-14.csv / .json (şema: indicator, region, period, value, unit, status,
source, source_url, note, tema)
Kullanım: python3 analiz/emtia_fiyat_veri.py          (kaynaklardan indirir)
          python3 analiz/emtia_fiyat_veri.py --isle   (yalnız veriler/ham/emtia/ içeriğinden üretir)

Kaynaklar (kamuya açık):
- Dünya Bankası Emtia Fiyat Verisi (Pink Sheet), aylık nominal ABD doları fiyatlar ve 2010=100 endeksler, 1960–.
  Ham dosya büyük olduğu için depoya yalnız seçilen sütunlar CSV olarak konur.
- FAO Gıda Fiyat Endeksi (2014–2016=100), aylık, 1990–.
- Türkiye gıda ve enerji fiyatları: Eurostat HICP alt endeksleri (TR verisi TÜİK), yıllık değişim, 1997–.
  2025-12'ye kadar eski sınıflama (prc_hicp_manr, ECOICOP), 2026 ayları yeni sınıflama (prc_hicp_minr, COICOP 2018);
  yalnız iki sınıflamada aynı kapsamdaki kalemler birleştirilir.
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "emtia"
CIKTI = KOK / "veriler" / "dot-emtia-fiyatlari-2026-12-14"
WB_SAYFA = "https://www.worldbank.org/en/research/commodity-markets"
FAO_SAYFA = "https://www.fao.org/worldfoodsituation/foodpricesindex/en/"
ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
KOICOP = {  # eski kod: (yeni kod, Türkçe ad)
    "CP011": ("CP011", "gıda"), "CP0111": ("CP0111", "ekmek ve tahıllar"), "CP0112": ("CP0112", "et"),
    "CP0113": ("CP0113", "balık ve deniz ürünleri"), "CP0114": ("CP0114", "süt, peynir ve yumurta"),
    "CP0115": ("CP0115", "yağlar"), "CP0116": ("CP0116", "meyve"), "CP0117": ("CP0117", "sebze"),
    "CP0118": ("CP0118", "şeker, reçel, bal, çikolata"), "CP0451": ("CP0451", "elektrik"), "CP0452": ("CP0452", "gaz"),
    "CP0722": ("CP0722", "akaryakıt (kişisel ulaşım)"),
}
EMTIA = {  # Pink Sheet sütun başlığı: (Türkçe ad, tema)
    "Crude oil, average": ("Ham petrol, ortalama (Brent, Dubai, WTI)", "Enerji"),
    "Crude oil, Brent": ("Ham petrol, Brent", "Enerji"), "Crude oil, Dubai": ("Ham petrol, Dubai", "Enerji"),
    "Crude oil, WTI": ("Ham petrol, WTI", "Enerji"), "Coal, Australian": ("Kömür, Avustralya", "Enerji"),
    "Natural gas, US": ("Doğal gaz, ABD (Henry Hub)", "Enerji"), "Natural gas, Europe": ("Doğal gaz, Avrupa", "Enerji"),
    "Liquefied natural gas, Japan": ("LNG, Japonya", "Enerji"),
    "Cocoa": ("Kakao", "Tarım"), "Coffee, Arabica": ("Kahve, Arabica", "Tarım"), "Coffee, Robusta": ("Kahve, Robusta", "Tarım"),
    "Tea, avg 3 auctions": ("Çay, 3 mezat ortalaması", "Tarım"), "Coconut oil": ("Hindistan cevizi yağı", "Tarım"),
    "Palm oil": ("Palm yağı", "Tarım"), "Soybeans": ("Soya fasulyesi", "Tarım"), "Soybean oil": ("Soya yağı", "Tarım"),
    "Soybean meal": ("Soya küspesi", "Tarım"), "Rapeseed oil": ("Kolza yağı", "Tarım"),
    "Sunflower oil": ("Ayçiçek yağı", "Tarım"), "Barley": ("Arpa", "Tarım"), "Maize": ("Mısır", "Tarım"),
    "Sorghum": ("Sorgum", "Tarım"), "Rice, Thai 5%": ("Pirinç, Tayland %5", "Tarım"),
    "Rice, Viet Namese 5%": ("Pirinç, Vietnam %5", "Tarım"), "Wheat, US SRW": ("Buğday, ABD SRW", "Tarım"),
    "Wheat, US HRW": ("Buğday, ABD HRW", "Tarım"), "Banana, US": ("Muz, ABD", "Tarım"), "Orange": ("Portakal", "Tarım"),
    "Beef": ("Sığır eti", "Tarım"), "Chicken": ("Tavuk eti", "Tarım"), "Lamb": ("Kuzu eti", "Tarım"),
    "Sugar, world": ("Şeker, dünya", "Tarım"), "Cotton, A Index": ("Pamuk, A endeksi", "Tarım"),
    "Rubber, TSR20": ("Kauçuk, TSR20", "Tarım"), "Groundnuts": ("Yer fıstığı", "Tarım"),
    "DAP": ("Gübre, DAP", "Gübre"), "Urea": ("Gübre, üre", "Gübre"), "Potassium chloride": ("Gübre, potasyum klorür", "Gübre"),
    "Phosphate rock": ("Fosfat kayası", "Gübre"),
    "Aluminum": ("Alüminyum", "Metal"), "Iron ore, cfr spot": ("Demir cevheri", "Metal"), "Copper": ("Bakır", "Metal"),
    "Lead": ("Kurşun", "Metal"), "Tin": ("Kalay", "Metal"), "Nickel": ("Nikel", "Metal"), "Zinc": ("Çinko", "Metal"),
    "Gold": ("Altın", "Değerli metal"), "Platinum": ("Platin", "Değerli metal"), "Silver": ("Gümüş", "Değerli metal"),
}
BIRIM = {"($/bbl)": "ABD doları/varil", "($/mt)": "ABD doları/ton", "($/mmbtu)": "ABD doları/milyon BTU",
         "($/kg)": "ABD doları/kg", "($/dmtu)": "ABD doları/kuru metrik ton birimi", "($/troy oz)": "ABD doları/ons"}
ENDEKS = {"Total Index": "toplam", "Energy": "enerji", "Non-energy": "enerji dışı", "Agriculture": "tarım",
          "Beverages": "içecek", "Food": "gıda", "Oils & Meals": "yağlar ve küspeler", "Grains": "tahıllar",
          "Other Food": "diğer gıda", "Raw Materials": "hammaddeler", "Timber": "kereste", "Other Raw Mat.": "diğer hammaddeler",
          "Fertilizers": "gübreler", "Metals  & Minerals": "metaller ve mineraller",
          "Base Metals (ex. iron ore)": "baz metaller (demir cevheri hariç)", "Precious Metals": "değerli metaller"}
FAO_AD = {"Food Price Index": "FAO gıda fiyat endeksi", "Meat": "FAO et fiyat endeksi", "Dairy": "FAO süt ürünleri fiyat endeksi",
          "Cereals": "FAO tahıl fiyat endeksi", "Oils": "FAO bitkisel yağ fiyat endeksi", "Sugar": "FAO şeker fiyat endeksi"}


def temiz(s):
    return str(s).replace("**", "").strip()


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "cmo.tam.xlsx"
    html = subprocess.run(["curl", "-sS", "-m", "60", WB_SAYFA], capture_output=True, text=True).stdout
    import re
    url = re.search(r'https?://[^"]+CMO-Historical-Data-Monthly\.xlsx', html).group(0)
    subprocess.run(["curl", "-sS", "-L", "-m", "180", "-o", str(tmp), url], check=True)
    fiyat = pd.read_excel(tmp, "Monthly Prices", header=None)
    keep = [0] + [j for j in range(1, fiyat.shape[1]) if temiz(fiyat.iat[4, j]) in EMTIA]
    out = fiyat.iloc[4:, keep]
    out.to_csv(HAM / "pink_sheet_fiyat_secili.csv", index=False, header=False)
    end = pd.read_excel(tmp, "Monthly Indices", header=None)
    end.iloc[5:, :].to_csv(HAM / "pink_sheet_endeks.csv", index=False, header=False)
    (HAM / "kaynak_url.txt").write_text(url + "\n")
    tmp.unlink()
    fao = subprocess.run(["curl", "-sS", "-m", "60", FAO_SAYFA], capture_output=True, text=True).stdout
    furl = re.search(r'href="([^"]+food_price_indices_data\.csv[^"]*)"', fao).group(1).replace("&amp;", "&")
    subprocess.run(["curl", "-sS", "-L", "-m", "120", "-o", str(HAM / "fao_ffpi.csv"), furl], check=True)
    q = "&".join(f"coicop={k}" for k in KOICOP)
    subprocess.run(["curl", "-sS", "-m", "180", "-o", str(HAM / "hicp_tr_eski.json"),
                    f"{ES}prc_hicp_manr?geo=TR&{q}&lang=EN"], check=True)
    q = "&".join(f"coicop18={v[0]}" for v in KOICOP.values())
    subprocess.run(["curl", "-sS", "-m", "180", "-o", str(HAM / "hicp_tr_yeni.json"),
                    f"{ES}prc_hicp_minr?geo=TR&unit=RCH_A&{q}&sinceTimePeriod=2025-01&lang=EN"], check=True)


def jsonstat(f):
    d = json.loads(f.read_text())
    ids, size = d["id"], d["size"]
    kat = [{v: k for k, v in d["dimension"][i]["category"]["index"].items()} for i in ids]
    out = []
    for flat, v in d["value"].items():
        flat, idx = int(flat), []
        for s in reversed(size):
            idx.append(flat % s)
            flat //= s
        rec = {ids[j]: kat[j][i] for j, i in enumerate(reversed(idx))}
        rec["value"] = v
        out.append(rec)
    return out


rows = []


def ekle(ind, reg, per, val, unit, status, src, url, note, tema):
    try:
        val = float(val)
    except (TypeError, ValueError):
        return
    if pd.isna(val):
        return
    rows.append(dict(indicator=ind, region=reg, period=per, value=round(val, 4), unit=unit, status=status, source=src,
                     source_url=url, note=note, tema=tema))


def main():
    # Pink Sheet fiyatları
    f = pd.read_csv(HAM / "pink_sheet_fiyat_secili.csv", header=None, dtype=str)
    for j in range(1, f.shape[1]):
        ad, tema = EMTIA[temiz(f.iat[0, j])]
        birim = BIRIM[f.iat[1, j].strip()]
        for i in range(2, len(f)):
            per = str(f.iat[i, 0]).replace("M", "-")
            ekle(f"{ad}, aylık ortalama fiyat", "Dünya", per, f.iat[i, j], birim, "gerçekleşme",
                 "Dünya Bankası (Pink Sheet)", WB_SAYFA, temiz(f.iat[0, j]), tema)
    # Pink Sheet endeksleri
    e = pd.read_csv(HAM / "pink_sheet_endeks.csv", header=None, dtype=str)
    for j in range(1, e.shape[1]):
        bas = [temiz(e.iat[r, j]) for r in range(0, 3) if str(e.iat[r, j]) not in ("nan", " ")]
        bas = [b for b in bas if b]
        if not bas:
            continue
        ad = ENDEKS[bas[0]]
        for i in range(3, len(e)):
            p = str(e.iat[i, 0])
            if not p[:4].isdigit():
                continue
            ekle(f"Dünya Bankası emtia fiyat endeksi, {ad}", "Dünya", p.replace("M", "-"), e.iat[i, j], "endeks (2010=100)",
                 "gerçekleşme", "Dünya Bankası (Pink Sheet)", WB_SAYFA, "Nominal", "Endeks")
    # FAO
    fao = pd.read_csv(HAM / "fao_ffpi.csv", skiprows=2).dropna(subset=["Date"])
    for k, ad in FAO_AD.items():
        for _, r in fao.iterrows():
            ekle(ad, "Dünya", str(r.Date)[:7], r[k], "endeks (2014–2016=100)", "gerçekleşme", "FAO", FAO_SAYFA,
                 "Nominal", "Endeks")
    # Türkiye HICP alt endeksleri
    eski = jsonstat(HAM / "hicp_tr_eski.json")
    yeni = jsonstat(HAM / "hicp_tr_yeni.json")
    yeni_kod = {v[0]: k for k, v in KOICOP.items()}
    son_eski = {}
    for r in eski:
        ad = KOICOP[r["coicop"]][1]
        son_eski[(r["coicop"], r["time"])] = r["value"]
        ekle(f"Türkiye tüketici fiyatları (HICP), {ad}, yıllık değişim", "TR", r["time"], r["value"], "%", "gerçekleşme",
             "Eurostat prc_hicp_manr (kaynak: TÜİK)", f"{ES}prc_hicp_manr?geo=TR&coicop={r['coicop']}",
             "ECOICOP sınıflaması; 2025-12'ye kadar.", "Türkiye fiyatları")
    fark = []
    for r in yeni:
        if r.get("unit", "RCH_A") != "RCH_A":
            continue
        k = yeni_kod[r["coicop18"]]
        if (k, r["time"]) in son_eski:
            fark.append(abs(son_eski[(k, r["time"])] - r["value"]))
            continue
        ekle(f"Türkiye tüketici fiyatları (HICP), {KOICOP[k][1]}, yıllık değişim", "TR", r["time"], r["value"], "%",
             "gerçekleşme", "Eurostat prc_hicp_minr (kaynak: TÜİK)", f"{ES}prc_hicp_minr?geo=TR&coicop18={r['coicop18']}",
             "COICOP 2018 sınıflaması; 2026'dan itibaren. Kapsam eski kodla aynı başlık.", "Türkiye fiyatları")
    print("eski/yeni sınıflama ortak aylarda en büyük fark:", round(max(fark), 2) if fark else "yok", "n=", len(fark))

    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Emtia ve ürün fiyatları", "tarih": "2026-12-14", "satir": len(rows), "sema": list(rows[0]), "veri": rows},
        ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby("indicator").period.agg(["min", "max", "size"]).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
