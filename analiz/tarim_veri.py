#!/usr/bin/env python3
"""Tarım ve gıda veri paketi (13 Aralık 2026): Türkiye ve uluslararası karşılaştırma.

Çıktı: veriler/tarim-2026-12-13.csv / .json (şema: ekonomi-genis ile aynı, `tema` dahil)
Kullanım: python3 analiz/tarim_veri.py

Kaynaklar (hepsi kamuya açık):
  - FAOSTAT toplu dosyaları (Üretim; Tüketici fiyat endeksleri; Üretici fiyatları), CC BY 4.0
    https://bulks-faostat.fao.org/production/  — büyük olduğu için depoya konmaz, betik indirir
  - Eurostat apro_cpsh1, apro_mt_lscatl, apro_mk_farm (TR verisi TÜİK)
  - OECD tarım politikası göstergeleri (PSE, TSE), SDMX
  - Dünya Bankası WDI
"""
import csv
import io
import json
import os
import pathlib
import sys
import time
import urllib.request
import zipfile

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "tarim"           # küçük API dosyaları (depoya girer)
FAO_DIR = KOK / "veriler" / "ham" / "fao_buyuk"   # FAO zip'leri (.gitignore)
TARIH = os.environ.get("VERI_TARIHI", "2026-12-13")  # yeni paket: VERI_TARIHI=YYYY-AA-GG
CIKTI = KOK / "veriler" / f"tarim-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ES_API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
ES_VIEW = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
FAO_BULK = "https://bulks-faostat.fao.org/production/{}"
FAO_DOSYA = {"uretim": "Production_Crops_Livestock_E_All_Data_(Normalized)",
             "tufe": "ConsumerPriceIndices_E_All_Data_(Normalized)",
             "fiyat": "Prices_E_All_Data_(Normalized)"}
FAO_VIEW = {"uretim": "https://www.fao.org/faostat/en/#data/QCL", "tufe": "https://www.fao.org/faostat/en/#data/CP",
            "fiyat": "https://www.fao.org/faostat/en/#data/PP"}

# FAO ürün adı -> Türkçe ad
URUNLER = {
    "Wheat": "buğday", "Barley": "arpa", "Maize (corn)": "mısır", "Hazelnuts, in shell": "fındık (kabuklu)",
    "Tomatoes": "domates", "Apricots": "kayısı", "Cherries": "kiraz", "Figs": "incir", "Oranges": "portakal",
    "Tangerines, mandarins, clementines": "mandalina", "Lemons and limes": "limon", "Olives": "zeytin", "Grapes": "üzüm",
    "Seed cotton, unginned": "kütlü pamuk", "Sugar beet": "şeker pancarı", "Potatoes": "patates",
    "Sunflower seed": "ayçiçeği tohumu", "Lentils, dry": "mercimek", "Chick peas, dry": "nohut",
    "Pistachios, in shell": "antep fıstığı (kabuklu)", "Apples": "elma", "Watermelons": "karpuz",
    "Cucumbers and gherkins": "hıyar", "Tea leaves": "çay (yaş yaprak)", "Raw milk of cattle": "inek sütü (çiğ)",
    "Meat of chickens, fresh or chilled": "tavuk eti", "Hen eggs in shell, fresh": "tavuk yumurtası",
    "Meat of cattle with the bone, fresh or chilled": "sığır eti",
}
KARSI = {"Türkiye": "TR", "Poland": "PL", "Romania": "RO", "Hungary": "HU", "Spain": "ES", "Italy": "IT", "Greece": "GR",
         "Mexico": "MX", "Brazil": "BR", "Egypt": "EG", "Iran (Islamic Republic of)": "IR", "World": "Dünya",
         "Bulgaria": "BG", "Indonesia": "ID", "South Africa": "ZA", "Germany": "DE"}

FAO_DOSYA.update({"ticaret": "Trade_CropsLivestock_E_All_Data_(Normalized)",
                  "gubre": "Inputs_FertilizersNutrient_E_All_Data_(Normalized)",
                  "ilac": "Inputs_Pesticides_Use_E_All_Data_(Normalized)"})
FAO_VIEW.update({"ticaret": "https://www.fao.org/faostat/en/#data/TCL", "gubre": "https://www.fao.org/faostat/en/#data/RFN",
                 "ilac": "https://www.fao.org/faostat/en/#data/RP"})
TICARET_URUN = {
    "Wheat": "buğday", "Wheat and meslin flour": "buğday unu", "Uncooked pasta, not stuffed or otherwise prepared": "makarna",
    "Maize (corn)": "mısır", "Barley": "arpa", "Sunflower seed": "ayçiçeği tohumu", "Sunflower-seed oil, crude": "ham ayçiçek yağı",
    "Hazelnuts, shelled": "fındık içi", "Apricots, dried": "kuru kayısı", "Figs, dried": "kuru incir", "Raisins": "kuru üzüm",
    "Tomatoes": "domates", "Paste of tomatoes": "domates salçası", "Lemons and limes": "limon",
    "Tangerines, mandarins, clementines": "mandalina", "Cherries": "kiraz", "Lentils, dry": "mercimek", "Chick peas, dry": "nohut",
    "Olive oil": "zeytinyağı", "Meat of chickens, fresh or chilled": "tavuk eti", "Cotton lint, ginned": "pamuk lifi",
    "Pistachios, in shell": "antep fıstığı (kabuklu)", "Refined sugar": "rafine şeker", "Tea leaves": "çay",
}
OUTLOOK_URUN = {"Wheat": "buğday", "Maize (corn)": "mısır", "Other coarse grains": "diğer yem tahılları", "Poultry meat": "kanatlı eti",
                "Beef and veal": "sığır eti", "Raw milk from bovine animals": "inek sütü", "Sugar and molasses": "şeker",
                "Vegetable oils": "bitkisel yağlar", "Pulses (dried leguminous vegetables)": "bakliyat"}
OUTLOOK_OLCU = {"QP": "üretim", "QC": "tüketim", "IM": "ithalat", "EX": "ihracat", "YLD": "verim", "FO_PC": "kişi başı gıda tüketimi"}

EUROSTAT = {
    "es_bitkisel": ("apro_cpsh1", "geo=TR&geo=EU27_2020&strucpro=HPRD_HUMD_EU_THS_T&strucpro=AR_THS_HA&strucpro=YLD_HUMD_EU_T_HA"
                    "&crops=C1100&crops=C1300&crops=C1500&crops=P9100&crops=P9200&crops=R1000&crops=R2000&crops=I1120&sinceTimePeriod=2015"),
    "es_buyukbas": ("apro_mt_lscatl", "geo=TR&geo=EU27_2020&month=M11_M12&animals=A2000&animals=A2300F&sinceTimePeriod=2015"),
    "es_sut": ("apro_mk_farm", "geo=TR&geo=EU27_2020&milkitem=PRD&dairyprod=D1110A&dairyprod=D1120A&dairyprod=D1130A&sinceTimePeriod=2015"),
}
OECD = {
    "oecd_outlook": "https://sdmx.oecd.org/public/rest/data/OECD.TAD.ATM,DSD_AGR@DF_OUTLOOK_2026_2035,/TUR.....?startPeriod=2015&format=csvfilewithlabels",
    "oecd_azot": "https://sdmx.oecd.org/public/rest/data/OECD.TAD.ARP,DSD_AGRI_ENV@DF_NB,/TUR+OECD......?startPeriod=2000&format=csvfilewithlabels",
    "oecd_tarim_ghg": "https://sdmx.oecd.org/public/rest/data/OECD.TAD.ARP,DSD_AGRI_ENV@DF_AGGHGSEM,/TUR......?startPeriod=2000&format=csvfilewithlabels",
    "oecd_su": "https://sdmx.oecd.org/public/rest/data/OECD.TAD.ARP,DSD_AGRI_ENV@DF_AGWATER,/TUR+OECD......?startPeriod=2000&format=csvfilewithlabels",
    "oecd_arazi": "https://sdmx.oecd.org/public/rest/data/OECD.TAD.ARP,DSD_AGRI_ENV@DF_AGLAND,/TUR+OECD......?startPeriod=2000&format=csvfilewithlabels",
    "oecd_pse": "https://sdmx.oecd.org/public/rest/data/OECD.TAD.ARP,DSD_AGR_POLIND@DF_PSE,/TUR+OECD+EU....?startPeriod=2000&format=csvfilewithlabels",
    "oecd_tse": "https://sdmx.oecd.org/public/rest/data/OECD.TAD.ARP,DSD_AGR_POLIND@DF_TSE,/TUR+OECD+EU....?startPeriod=2000&format=csvfilewithlabels",
}
WB = {
    "AG.CON.FERT.ZS": ("Gübre kullanımı, ekilebilir arazi hektarı başına", "kg/ha"),
    "AG.LND.AGRI.ZS": ("Tarım arazisinin toplam araziye oranı", "%"),
    "AG.LND.ARBL.HA.PC": ("Kişi başı ekilebilir arazi", "ha/kişi"),
    "TM.VAL.FOOD.ZS.UN": ("Gıda ithalatı, mal ithalatı %", "%"),
    "TX.VAL.FOOD.ZS.UN": ("Gıda ihracatı, mal ihracatı %", "%"),
    "SN.ITK.DEFC.ZS": ("Yetersiz beslenme yaygınlığı", "% nüfus"),
}
ULKELER = ["TUR", "POL", "ROU", "HUN", "ESP", "ITA", "GRC", "MEX", "BRA", "EGY", "IRN", "WLD"]
ISO = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "ESP": "ES", "ITA": "IT", "GRC": "GR", "MEX": "MX", "BRA": "BR",
       "EGY": "EG", "IRN": "IR", "WLD": "Dünya"}


def getir(url, zaman=600):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=zaman) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if i == 2:
                print("  !", url[:110], e, file=sys.stderr)
            time.sleep(3)
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    FAO_DIR.mkdir(parents=True, exist_ok=True)
    for ad, dosya in FAO_DOSYA.items():
        hedef = FAO_DIR / f"{dosya}.zip"
        if not hedef.exists():
            v = getir(FAO_BULK.format(f"{dosya}.zip"))
            if v:
                hedef.write_bytes(v)
        print("FAO", ad, hedef.stat().st_size if hedef.exists() else "yok")
    for ad, (tablo, q) in EUROSTAT.items():
        v = getir(f"{ES_API}/{tablo}?{q}&format=JSON&lang=EN", 120)
        if v and b'"error"' not in v[:200]:
            (HAM / f"{ad}.json").write_bytes(v)
            print("ESTAT", ad, len(v))
    for ad, url in OECD.items():
        v = getir(url, 120)
        if v and v.startswith(b"STRUCTURE"):
            (HAM / f"{ad}.csv").write_bytes(v)
            print("OECD", ad, len(v))
    for kod in WB:
        v = getir(f"https://api.worldbank.org/v2/country/{';'.join(ULKELER)}/indicator/{kod}?format=json&per_page=2000&date=2000:2026", 120)
        if v:
            (HAM / f"wb_{kod}.json").write_bytes(v)
            print("WB", kod, len(v))


satirlar = []


def ekle(indicator, region, period, value, unit, status, source, url, note, tema="tarım"):
    if value is None or pd.isna(value):
        return
    satirlar.append(dict(indicator=indicator, region=region, period=str(period), value=round(float(value), 4), unit=unit,
                         status=status, source=source, source_url=url, note=note, tema=tema))


def fao_oku(ad, usecols):
    dosya = FAO_DOSYA[ad]
    with zipfile.ZipFile(FAO_DIR / f"{dosya}.zip") as z:
        with z.open(f"{dosya}.csv") as f:
            return pd.read_csv(f, encoding="utf-8", usecols=usecols, low_memory=False)


def jsonstat(f):
    d = json.loads(f.read_text(encoding="utf-8"))
    ids, size = d["id"], d["size"]
    kat = [{v: k for k, v in d["dimension"][i]["category"]["index"].items()} for i in ids]
    lab = [d["dimension"][i]["category"].get("label", {}) for i in ids]
    out = []
    for flat, v in d["value"].items():
        flat = int(flat)
        idx = []
        for s in reversed(size):
            idx.append(flat % s)
            flat //= s
        idx = list(reversed(idx))
        rec = {ids[j]: kat[j][idx[j]] for j in range(len(ids))}
        rec["_lab"] = {ids[j]: lab[j].get(kat[j][idx[j]], "") for j in range(len(ids))}
        rec["value"] = v
        out.append(rec)
    return out, d.get("updated", "")[:10]


def isle():
    src_fao = "FAOSTAT (TR verisi TÜİK)"
    # 1) Üretim, alan, verim; dünya payı ve sıralaması
    p = fao_oku("uretim", ["Area Code", "Area", "Item", "Element", "Year", "Unit", "Value"])
    p = p[p.Item.isin(URUNLER) & p.Element.isin(["Production", "Area harvested", "Yield"])]
    # Bazı ürünlerde (ör. yumurta) üretim hem ton hem adet olarak var; yalnızca ton birimli satırlar kullanılır
    p = p[~((p.Element == "Production") & (p.Unit != "t"))]
    ulke = p[p["Area Code"] < 5000]  # FAO'da 5000 ve üzeri kodlar bölge toplamlarıdır
    son = int(p.Year.max())
    for urun, tr_ad in URUNLER.items():
        u = p[p.Item == urun]
        tr = u[u.Area == "Türkiye"]
        for _, r in tr[(tr.Element == "Production") & (tr.Year >= 2000)].iterrows():
            ekle(f"Üretim, {tr_ad}", "TR", r.Year, r.Value, "ton", "gerçekleşme", src_fao, FAO_VIEW["uretim"], f"FAO ürünü: {urun}")
        for el, ad_, birim in [("Area harvested", "Hasat edilen alan", "ha"), ("Yield", "Verim", tr.Unit[tr.Element == "Yield"].iloc[0] if (tr.Element == "Yield").any() else "")]:
            x = u[(u.Element == el) & (u.Year.isin([son, 2014])) & u.Area.isin(KARSI)]
            for _, r in x.iterrows():
                ekle(f"{ad_}, {tr_ad}", KARSI[r.Area], r.Year, r.Value, birim if el == "Yield" else "ha", "gerçekleşme", "FAOSTAT",
                     FAO_VIEW["uretim"], f"FAO ürünü: {urun}")
        uy = ulke[(ulke.Item == urun) & (ulke.Element == "Production") & (ulke.Year == son)].dropna(subset=["Value"])
        uy = uy.sort_values("Value", ascending=False).reset_index(drop=True)
        dunya = u[(u.Area == "World") & (u.Element == "Production") & (u.Year == son)].Value
        if len(uy) and (uy.Area == "Türkiye").any():
            sira = int(uy.index[uy.Area == "Türkiye"][0]) + 1
            tr_v = float(uy[uy.Area == "Türkiye"].Value.iloc[0])
            ekle(f"Dünya üretim sıralaması, {tr_ad}", "TR", son, sira, "sıra", "kurum hesaplaması", "FAOSTAT (sıralama Dot hesabı)",
                 FAO_VIEW["uretim"], f"Lider: {uy.Area.iloc[0]} ({uy.Value.iloc[0]:,.0f} t)")
            if len(dunya) and dunya.iloc[0]:
                ekle(f"Dünya üretimindeki pay, {tr_ad}", "TR", son, tr_v / float(dunya.iloc[0]) * 100, "%", "kurum hesaplaması",
                     "FAOSTAT (pay Dot hesabı)", FAO_VIEW["uretim"], "Türkiye üretimi / dünya üretimi")
            if len(dunya):
                ekle(f"Üretim, {tr_ad}", "Dünya", son, dunya.iloc[0], "ton", "gerçekleşme", "FAOSTAT", FAO_VIEW["uretim"], f"FAO ürünü: {urun}")

    # 2) Gıda fiyat enflasyonu (aylık, yıllık %)
    c = fao_oku("tufe", ["Area", "Item", "Months", "Year", "Value"])
    ay = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                      "October", "November", "December"], 1)}
    c = c[(c.Item == "Food price inflation") & c.Area.isin(KARSI) & (c.Year >= 2019) & c.Months.isin(ay)]
    for _, r in c.iterrows():
        ekle("Gıda fiyat enflasyonu, yıllık (FAO)", KARSI[r.Area], f"{r.Year}-{ay[r.Months]:02d}", r.Value, "%", "gerçekleşme",
             "FAOSTAT (ulusal istatistik kurumlarından)", FAO_VIEW["tufe"], "Gıda TÜFE'sinin yıllık değişimi; FAO derlemesi", "fiyatlar")
    cw = fao_oku("tufe", ["Area", "Item", "Months", "Year", "Value"])
    cw = cw[(cw.Item == "Food price inflation, median") & (cw.Area == "World") & (cw.Year >= 2019) & cw.Months.isin(ay)]
    for _, r in cw.iterrows():
        ekle("Gıda fiyat enflasyonu, yıllık, dünya medyanı (FAO)", "Dünya", f"{r.Year}-{ay[r.Months]:02d}", r.Value, "%", "kurum hesaplaması",
             "FAOSTAT", FAO_VIEW["tufe"], "Ülkeler arası medyan", "fiyatlar")

    # 3) Üretici fiyatları (USD/ton, yıllık)
    pr = fao_oku("fiyat", ["Area", "Item", "Element", "Year", "Months", "Value"])
    pr = pr[(pr.Element == "Producer Price (USD/tonne)") & (pr.Months == "Annual value") & pr.Item.isin(URUNLER)
            & pr.Area.isin(KARSI) & (pr.Year >= 2015)]
    for _, r in pr.iterrows():
        ekle(f"Üretici fiyatı, {URUNLER[r.Item]}", KARSI[r.Area], r.Year, r.Value, "ABD doları/ton", "gerçekleşme", "FAOSTAT",
             FAO_VIEW["fiyat"], "Yıllık ortalama; ülkeler arası kalite ve pazarlama farkları var")

    # 4) Eurostat (TÜİK): 2025–2026 bitkisel üretim, büyükbaş, süt
    f = HAM / "es_bitkisel.json"
    if f.exists():
        recs, upd = jsonstat(f)
        ad_s = {"HPRD_HUMD_EU_THS_T": ("Hasat edilen üretim", "bin ton"), "AR_THS_HA": ("Ekim/hasat alanı", "bin ha"),
                "YLD_HUMD_EU_T_HA": ("Verim", "ton/ha")}
        urun = {"C1100": "buğday", "C1300": "arpa", "C1500": "dane mısır", "P9100": "mercimek", "P9200": "nohut",
                "R1000": "patates", "R2000": "şeker pancarı", "I1120": "ayçiçeği"}
        for r in recs:
            a, b = ad_s[r["strucpro"]]
            ekle(f"{a}, {urun[r['crops']]} (Eurostat)", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], b,
                 "gerçekleşme", "Eurostat (TR verisi TÜİK)", ES_VIEW.format("apro_cpsh1"), f"AB standart nemde; güncelleme {upd}")
    f = HAM / "es_buyukbas.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            hay = {"A2000": "sığır (toplam)", "A2300F": "süt ineği"}[r["animals"]]
            ekle(f"Hayvan varlığı, {hay}", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], "bin baş",
                 "gerçekleşme", "Eurostat (TR verisi TÜİK)", ES_VIEW.format("apro_mt_lscatl"), f"Kasım-Aralık sayımı; güncelleme {upd}")
    f = HAM / "es_sut.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            sut = {"D1110A": "inek", "D1120A": "koyun", "D1130A": "keçi"}[r["dairyprod"]]
            ekle(f"Çiğ süt üretimi, {sut}", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], "bin ton",
                 "gerçekleşme", "Eurostat (TR verisi TÜİK)", ES_VIEW.format("apro_mk_farm"), f"Çiftlikte elde edilen; güncelleme {upd}")

    # 5) OECD tarımsal destek
    for ad, url in OECD.items():
        f = HAM / f"{ad}.csv"
        if not f.exists() or ad not in ("oecd_pse", "oecd_tse"):
            continue
        d = pd.read_csv(f)
        for _, r in d.iterrows():
            if ad == "oecd_pse":
                m = {"PSEP": ("Üretici destek tahmini (%PSE), brüt çiftlik gelirlerinin %'si", "%"),
                     "PNPC": ("Üretici nominal koruma katsayısı (NPC)", "kat"),
                     "PSE": (f"Üretici destek tahmini (PSE), {r.get('Unit of measure', '')}", "milyon")}.get(r.MEASURE)
                if r.MEASURE == "PSE" and r.UNIT_MEASURE != "USD":
                    continue
                if m and r.MEASURE == "PSE":
                    m = ("Üretici destek tahmini (PSE), ABD doları", "milyon ABD doları")
            else:
                m = {"TSEP": ("Toplam tarımsal destek (TSE), GSYH %", "%")}.get(r.MEASURE)
            if not m:
                continue
            bolge = {"TUR": "TR", "OECD": "OECD", "EU": "AB"}.get(r.REF_AREA, r.REF_AREA)
            ekle(m[0], bolge, r.TIME_PERIOD, r.OBS_VALUE, m[1], "kurum hesaplaması", "OECD tarım politikası göstergeleri", url,
                 "OECD Agricultural Policy Monitoring; PSE üreticilere tüketici ve vergi mükelleflerinden aktarılan değer")

    # 7) FAO dış ticaret (Türkiye; parça parça okunur)
    dosya = FAO_DOSYA["ticaret"]
    with zipfile.ZipFile(FAO_DIR / f"{dosya}.zip") as z:
        parcalar = []
        for ch in pd.read_csv(z.open(f"{dosya}.csv"), encoding="utf-8", usecols=["Area Code", "Item", "Element", "Year", "Unit", "Value"],
                              chunksize=2_000_000, low_memory=False):
            parcalar.append(ch[(ch["Area Code"] == 223) & ch.Item.isin(TICARET_URUN) & (ch.Year >= 2000)])
    tc = pd.concat(parcalar)
    tc = tc[tc.Unit.isin(["t", "1000 USD"])]
    ad_e = {"Export quantity": ("İhracat miktarı", "ton"), "Import quantity": ("İthalat miktarı", "ton"),
            "Export value": ("İhracat değeri", "bin ABD doları"), "Import value": ("İthalat değeri", "bin ABD doları")}
    for _, r in tc.iterrows():
        a_, b_ = ad_e[r.Element]
        ekle(f"{a_}, {TICARET_URUN[r.Item]}", "TR", r.Year, r.Value, b_, "gerçekleşme", "FAOSTAT dış ticaret (TR verisi TÜİK)",
             FAO_VIEW["ticaret"], f"FAO ürünü: {r.Item}")

    # 8) FAO girdi: gübre (N, P2O5, K2O) ve tarım ilacı, ekili alan hektarı başına
    g = fao_oku("gubre", ["Area", "Item", "Element", "Year", "Unit", "Value"])
    g = g[g.Area.isin(KARSI) & (g.Element == "Use per area of cropland") & (g.Year >= 2000)]
    besin = {"Nutrient nitrogen N (total)": "azot (N)", "Nutrient phosphate P2O5 (total)": "fosfat (P2O5)",
             "Nutrient potash K2O (total)": "potas (K2O)"}
    for _, r in g[g.Item.isin(besin)].iterrows():
        ekle(f"Gübre kullanımı, {besin[r.Item]}, ekili alan hektarı başına", KARSI[r.Area], r.Year, r.Value, r.Unit, "gerçekleşme",
             "FAOSTAT", FAO_VIEW["gubre"], "Ekili alan = ekilebilir arazi + çok yıllık bitkiler")
    il = fao_oku("ilac", ["Area", "Item", "Element", "Year", "Unit", "Value"])
    il = il[il.Area.isin(KARSI) & (il.Element == "Use per area of cropland") & (il.Item == "Pesticides (total)") & (il.Year >= 2000)]
    for _, r in il.iterrows():
        ekle("Tarım ilacı kullanımı, ekili alan hektarı başına", KARSI[r.Area], r.Year, r.Value, r.Unit, "gerçekleşme", "FAOSTAT",
             FAO_VIEW["ilac"], "Etken madde")

    # 9) OECD-FAO Tarım Görünümü 2026-2035 (projeksiyon)
    f = HAM / "oecd_outlook.csv"
    if f.exists():
        d = pd.read_csv(f)
        d = d[d.Commodity.isin(OUTLOOK_URUN) & d.MEASURE.isin(OUTLOOK_OLCU)]
        for _, r in d.iterrows():
            carp = 1000 if str(r.get("UNIT_MULT", "")) == "3" else 1
            birim = {"T": "ton", "T_HA": "ton/ha", "KG": "kg/kişi"}.get(r.UNIT_MEASURE, str(r.get("Unit of measure", "")))
            yil = int(r.TIME_PERIOD)
            ekle(f"OECD-FAO Görünümü: {OUTLOOK_OLCU[r.MEASURE]}, {OUTLOOK_URUN[r.Commodity]}", "TR", yil,
                 r.OBS_VALUE * carp if r.MEASURE in ("QP", "QC", "IM", "EX") else r.OBS_VALUE, birim,
                 "kurum tahmini" if yil >= 2026 else "gerçekleşme (OECD-FAO derlemesi)", "OECD-FAO Agricultural Outlook 2026-2035",
                 OECD["oecd_outlook"], "2026 sonrası projeksiyon" if yil >= 2026 else "")

    # 10) OECD tarım-çevre göstergeleri
    for ad, olcu in [("oecd_azot", {"B0_H": ("Azot dengesi, tarım arazisi hektarı başına fazla", "kg N/ha")}),
                     ("oecd_tarim_ghg", {"CH4AGR": ("Tarımdan metan emisyonu", "bin ton CO2-eşdeğeri"), "N2OAGR": ("Tarımdan diazot monoksit emisyonu", "bin ton CO2-eşdeğeri")}),
                     ("oecd_su", {"TOTFRESHAG": ("Tarımın tatlı su çekimi", "milyon m³"), "IRRIGATIONAREA": ("Sulanan alan", "ha")}),
                     ("oecd_arazi", {"O_F": ("Organik tarım alanı", "ha"), "TOTAGR_LAND": ("Toplam tarım arazisi", "bin ha")})]:
        f = HAM / f"{ad}.csv"
        if not f.exists():
            continue
        d = pd.read_csv(f)
        for _, r in d[d.MEASURE.isin(olcu)].iterrows():
            a_, b_ = olcu[r.MEASURE]
            # Birim, OECD'nin birim çarpanı (UNIT_MULT) dikkate alınarak elle yazıldı; yukarıdaki sözlüğe bkz.
            birim = b_
            ekle(a_, {"TUR": "TR", "OECD": "OECD"}.get(r.REF_AREA, r.REF_AREA), r.TIME_PERIOD, r.OBS_VALUE, birim, "gerçekleşme",
                 "OECD tarım-çevre göstergeleri", OECD[ad], f"OECD ölçü kodu {r.MEASURE}; birim çarpanı {r.get('UNIT_MULT', '')}",
                 "tarım-çevre")

    # 6) Dünya Bankası
    for kod, (ad_, birim) in WB.items():
        f = HAM / f"wb_{kod}.json"
        if not f.exists():
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if len(d) < 2 or not d[1]:
            continue
        for x in d[1]:
            if x["countryiso3code"] in ISO:
                ekle(ad_, ISO[x["countryiso3code"]], x["date"], x["value"], birim, "gerçekleşme", "Dünya Bankası WDI",
                     f"https://data.worldbank.org/indicator/{kod}?locations=TR", f"WDI kodu {kod}")

    df = pd.DataFrame(satirlar).drop_duplicates(subset=["indicator", "region", "period", "source", "unit"])
    df = df.sort_values(["tema", "indicator", "region", "period"]).reset_index(drop=True)
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Türkiye tarım ve gıda veri paketi", "tarih": TARIH, "satir": len(df), "sema": list(df.columns),
         "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby("source").size().to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    isle()
