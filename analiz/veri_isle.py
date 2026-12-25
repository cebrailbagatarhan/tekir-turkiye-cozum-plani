#!/usr/bin/env python3
"""veriler/ham/ altındaki dosyaları Tekir'in açık veri şemasında tek bir uzun tabloya çevirir.

Şema (veriler/ekonomi-2026-12-12.csv ile aynı + `tema`):
  indicator, region, period, value, unit, status, source, source_url, note, tema

Çıktı: veriler/ekonomi-genis-<tarih>.csv / .json
Kullanım: python3 analiz/veri_isle.py  (yeni tarihli paket için: VERI_TARIHI=2026-12-21 python3 analiz/veri_isle.py)
"""
import csv
import json
import os
import pathlib
import re
import xml.etree.ElementTree as ET

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-13")  # yeni paket: VERI_TARIHI=YYYY-AA-GG
CIKTI = KOK / "veriler" / f"ekonomi-genis-{TARIH}"

ISO3_2 = {"TUR": "TR", "POL": "PL", "MEX": "MX", "BRA": "BR", "ROU": "RO", "ZAF": "ZA", "IDN": "ID", "HUN": "HU"}
ISO2_3 = {v: k for k, v in ISO3_2.items()}

satirlar = []


def ekle(indicator, region, period, value, unit, status, source, url, note="", tema=""):
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return
    satirlar.append(dict(indicator=indicator, region=region, period=str(period), value=round(float(value), 4),
                         unit=unit, status=status, source=source, source_url=url, note=note, tema=tema))


# --------------------------------------------------------------------------------------------
# Dünya Bankası
# --------------------------------------------------------------------------------------------
sys_path_hack = __import__("sys").path.insert(0, str(KOK / "analiz"))
from veri_indir import WB_GOSTERGELER, IMF_GOSTERGELER  # noqa: E402

WB_TEMA = {
    "NY.": "büyüme ve gelir", "FP.": "fiyatlar", "PA.": "fiyatlar", "NE.EXP": "dış denge", "NE.IMP": "dış denge",
    "BN.": "dış denge", "FI.": "dış denge", "DT.": "dış denge", "BX.": "dış denge", "NE.GDI": "yatırım ve tasarruf",
    "NY.GNS": "yatırım ve tasarruf", "NE.CON": "büyüme ve gelir", "NV.": "üretim yapısı", "SL.": "işgücü",
    "SI.": "gelir dağılımı", "SP.": "demografi", "EG.": "enerji", "GB.": "teknoloji ve beceri",
    "TX.": "teknoloji ve beceri", "SE.": "teknoloji ve beceri", "IT.": "teknoloji ve beceri",
    "FS.": "finans", "GC.": "kamu maliyesi",
}
WB_BIRIM = {
    "NY.GDP.MKTP.CD": "ABD doları", "NY.GDP.PCAP.CD": "ABD doları", "NY.GDP.PCAP.PP.KD": "uluslararası $ (2021)",
    "FI.RES.TOTL.CD": "ABD doları", "FI.RES.TOTL.MO": "ay", "SI.POV.GINI": "endeks (0-100)",
    "SP.POP.TOTL": "kişi", "SP.DYN.TFRT.IN": "çocuk/kadın", "PA.NUS.FCRF": "TL / ABD doları",
}


def wb_tema(kod):
    for k in sorted(WB_TEMA, key=len, reverse=True):
        if kod.startswith(k):
            return WB_TEMA[k]
    return "diğer"


for kod, ad in WB_GOSTERGELER.items():
    f = HAM / "worldbank" / f"{kod}.json"
    if not f.exists():
        continue
    d = json.loads(f.read_text(encoding="utf-8"))
    if len(d) < 2 or not d[1]:
        continue
    url = f"https://data.worldbank.org/indicator/{kod}?locations=TR"
    for x in d[1]:
        iso3 = x["countryiso3code"]
        if iso3 not in ISO3_2:
            continue
        yil = int(x["date"])
        if iso3 != "TUR" and yil < 2000:
            continue
        status = "modellenmiş tahmin (ILO)" if kod.startswith("SL.") else "gerçekleşme"
        ekle(ad, ISO3_2[iso3], yil, x["value"], WB_BIRIM.get(kod, "%"), status, "Dünya Bankası WDI", url,
             f"WDI kodu {kod}; son güncelleme {d[0].get('lastupdated', '')}", wb_tema(kod))

# --------------------------------------------------------------------------------------------
# IMF WEO (DataMapper)
# --------------------------------------------------------------------------------------------
IMF_TEMA = {"NGDP_RPCH": "büyüme ve gelir", "PCPIPCH": "fiyatlar", "PCPIEPCH": "fiyatlar", "LUR": "işgücü",
            "BCA_NGDPD": "dış denge", "NGDPDPC": "büyüme ve gelir", "PPPPC": "büyüme ve gelir", "PPPSH": "büyüme ve gelir"}
IMF_BIRIM = {"NGDPDPC": "ABD doları", "PPPPC": "uluslararası $ (cari)"}
for kod, ad in IMF_GOSTERGELER.items():
    f = HAM / "imf" / f"{kod}.json"
    if not f.exists():
        continue
    vals = json.loads(f.read_text(encoding="utf-8")).get("values", {}).get(kod, {})
    for iso3, seri in vals.items():
        if iso3 not in ISO3_2:
            continue
        for yil, v in seri.items():
            yil = int(yil)
            if iso3 != "TUR" and yil < 2000:
                continue
            st = "kurum tahmini" if yil >= 2026 else "gerçekleşme (IMF derlemesi)"
            ekle(ad, ISO3_2[iso3], yil, v, IMF_BIRIM.get(kod, "%"), st, "IMF WEO (DataMapper)",
                 f"https://www.imf.org/external/datamapper/{kod}@WEO/TUR",
                 "2026 ve sonrası IMF projeksiyonu; gerçekleşme değil" if yil >= 2026 else "",
                 IMF_TEMA.get(kod, "kamu maliyesi"))

# --------------------------------------------------------------------------------------------
# ILOSTAT (kaynak: TÜİK Hanehalkı İşgücü Araştırması)
# --------------------------------------------------------------------------------------------
CINS = {"SEX_T": "toplam", "SEX_M": "erkek", "SEX_F": "kadın"}
YAS = {"AGE_YTHADULT_YGE15": "15+", "AGE_YTHADULT_Y15-24": "15-24", "AGE_YTHADULT_YGE25": "25+"}
ILO_AD = {
    "UNE_DEAP_SEX_AGE_RT_A": ("İşsizlik oranı", "işgücü"),
    "EAP_DWAP_SEX_AGE_RT_A": ("İşgücüne katılım oranı", "işgücü"),
    "EMP_DWAP_SEX_AGE_RT_A": ("İstihdam oranı", "işgücü"),
    "EIP_NEET_SEX_RT_A": ("NEET oranı (15-24)", "işgücü"),
    "EMP_NIFL_SEX_RT_A": ("Kayıt dışı istihdam oranı (ILO tanımı)", "işgücü"),
    "LUU_XLU4_SEX_AGE_RT_A": ("Atıl işgücü oranı (LU4, ILO)", "işgücü"),
    "UNE_DEA1_SEX_AGE_RT_M": ("İşsizlik oranı, aylık, mevsimsellikten arındırılmış", "işgücü"),
    "UNE_DEA1_SEX_AGE_RT_Q": ("İşsizlik oranı, çeyreklik, mevsimsellikten arındırılmış", "işgücü"),
    "SDG_0111_SEX_AGE_RT_A": ("Çalışan yoksulluğu oranı (ILO modellenmiş)", "gelir dağılımı"),
    "LAP_2GDP_NOC_RT_A": ("Emek gelirinin GSYH payı (ILO modellenmiş)", "gelir dağılımı"),
}


def ilo_donem(t):
    m = re.match(r"(\d{4})M(\d{2})", t)
    if m:
        return f"{m.group(1)}-{m.group(2)}"
    m = re.match(r"(\d{4})Q(\d)", t)
    if m:
        return f"{m.group(1)}-Q{m.group(2)}"
    return t


for kod, (ad, tema) in ILO_AD.items():
    f = HAM / "ilostat" / f"{kod}.csv"
    if not f.exists():
        continue
    rows = list(csv.DictReader(f.open(encoding="utf-8-sig")))
    for r in rows:
        if r.get("sex") not in CINS:
            continue
        yas = r.get("classif1", "")
        if yas and yas not in YAS:
            continue
        if kod.endswith("_M") and int(r["time"][:4]) < 2014:
            continue
        etiket = f"{ad}, {CINS[r['sex']]}" + (f", {YAS[yas]}" if yas else "")
        modellenmis = "modellenmiş" in ad
        ekle(etiket, "TR", ilo_donem(r["time"]), r["obs_value"] or None, "%",
             "modellenmiş tahmin (ILO)" if modellenmis else "gerçekleşme",
             "ILOSTAT (kaynak: TÜİK HİA)" if not modellenmis else "ILOSTAT",
             f"https://rplumber.ilo.org/data/indicator/?id={kod}&ref_area=TUR&format=.csv",
             f"ILOSTAT kodu {kod}" + ("; ILOSTAT'ın kendi mevsimsel arındırması, TÜİK bülteniyle aynı değildir (gençlerde 0,3-0,5 puan fark olabilir)" if "_DEA1_" in kod else ""), tema)

# Faaliyet koluna göre kayıt dışılık ve istihdam (son yıl + 2014)
f = HAM / "ilostat" / "EMP_NIFL_SEX_ECO_RT_A.csv"
if f.exists():
    rows = [r for r in csv.DictReader(f.open(encoding="utf-8-sig")) if r["sex"] == "SEX_T" and r["classif1"].startswith("ECO_AGGREGATE")]
    for r in rows:
        sek = {"AGR": "tarım", "CON": "inşaat", "MAN": "imalat", "MEL": "madencilik ve enerji-su", "MKT": "piyasa hizmetleri",
               "PUB": "kamu, eğitim, sağlık ve diğer hizmetler", "TOTAL": "tüm sektörler"}.get(r["classif1"].replace("ECO_AGGREGATE_", ""))
        if sek is None:
            continue
        ekle(f"Kayıt dışı istihdam oranı, {sek}", "TR", r["time"],
             r["obs_value"] or None, "%", "gerçekleşme", "ILOSTAT (kaynak: TÜİK HİA)",
             "https://rplumber.ilo.org/data/indicator/?id=EMP_NIFL_SEX_ECO_RT_A&ref_area=TUR&format=.csv",
             "ILO kayıt dışılık tanımı; TÜİK'in 'sosyal güvenliğe kayıtlı olmama' oranından farklı olabilir", "işgücü")

f = HAM / "ilostat" / "HOW_TEMP_SEX_ECO_NB_A.csv"
if f.exists():
    for r in csv.DictReader(f.open(encoding="utf-8-sig")):
        ad_ = {"ECO_AGGREGATE_MAN": "imalat", "ECO_AGGREGATE_TOTAL": "tüm sektörler"}.get(r["classif1"])
        if r["sex"] == "SEX_T" and ad_:
            ekle(f"Çalışan başına haftalık fiili çalışma saati, {ad_}", "TR", r["time"], r["obs_value"] or None, "saat",
                 "gerçekleşme", "ILOSTAT (kaynak: TÜİK HİA)",
                 "https://rplumber.ilo.org/data/indicator/?id=HOW_TEMP_SEX_ECO_NB_A&ref_area=TUR&format=.csv",
                 "İstihdam edilenlerin ana işte fiilen çalıştığı ortalama saat", "işgücü")

f = HAM / "ilostat" / "EMP_TEMP_SEX_ECO_NB_A.csv"
if f.exists():
    rows = [r for r in csv.DictReader(f.open(encoding="utf-8-sig")) if r["sex"] == "SEX_T" and r["classif1"].startswith("ECO_SECTOR")]
    ad_map = {"ECO_SECTOR_TOTAL": "toplam", "ECO_SECTOR_AGR": "tarım", "ECO_SECTOR_IND": "sanayi", "ECO_SECTOR_SER": "hizmetler",
              "ECO_SECTOR_NAG": "tarım dışı"}
    for r in rows:
        if r["classif1"] in ad_map:
            ekle(f"İstihdam, {ad_map[r['classif1']]}", "TR", r["time"], r["obs_value"] or None, "bin kişi", "gerçekleşme",
                 "ILOSTAT (kaynak: TÜİK HİA)",
                 "https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_ECO_NB_A&ref_area=TUR&format=.csv",
                 "15+ yaş", "işgücü")

# --------------------------------------------------------------------------------------------
# Eurostat (JSON-stat 2.0)
# --------------------------------------------------------------------------------------------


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
    return out, d.get("updated", "")


ES = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
GEO = {"TR": "TR", "EU27_2020": "AB-27"}

f = HAM / "eurostat" / "prc_hicp_minr_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    ad = {"TOTAL": "HICP yıllık değişim, genel", "CP01": "HICP yıllık değişim, gıda ve alkolsüz içecekler",
          "CP04": "HICP yıllık değişim, konut, su, elektrik, gaz", "SERV": "HICP yıllık değişim, hizmetler",
          "GD": "HICP yıllık değişim, mallar"}
    for r in recs:
        ekle(ad.get(r["coicop18"], r["coicop18"]), GEO[r["geo"]], r["time"], r["value"], "%", "gerçekleşme",
             "Eurostat (TR verisi TÜİK)", ES.format("prc_hicp_minr"), f"ECOICOP sürüm 2; güncelleme {upd[:10]}", "fiyatlar")

f = HAM / "eurostat" / "nama_10_gdp_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    ad = {"B1GQ": "Reel GSYH büyümesi (zincirlenmiş hacim)", "P3": "Nihai tüketim harcaması, reel değişim",
          "P51G": "Gayrisafi sabit sermaye oluşumu, reel değişim", "P6": "Mal ve hizmet ihracatı, reel değişim",
          "P7": "Mal ve hizmet ithalatı, reel değişim"}
    for r in recs:
        ekle(ad[r["na_item"]], GEO[r["geo"]], r["time"], r["value"], "%", "gerçekleşme", "Eurostat (TR verisi TÜİK)",
             ES.format("nama_10_gdp"), f"Bir önceki yıla göre; güncelleme {upd[:10]}", "büyüme ve gelir")

f = HAM / "eurostat" / "namq_10_gdp_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    ad = {"B1GQ": "Reel GSYH", "P31_S14": "Hanehalkı tüketimi", "P3_S13": "Devlet tüketimi",
          "P51G": "Gayrisafi sabit sermaye oluşumu", "P6": "Mal ve hizmet ihracatı", "P7": "Mal ve hizmet ithalatı"}
    for r in recs:
        ekle(f"{ad[r['na_item']]}, çeyreklik reel yıllık değişim", "TR", r["time"], r["value"], "%", "gerçekleşme",
             "Eurostat (TR verisi TÜİK)", ES.format("namq_10_gdp"),
             f"Zincirlenmiş hacim, geçen yılın aynı çeyreğine göre, arındırılmamış; güncelleme {upd[:10]}", "büyüme ve gelir")

f = HAM / "eurostat" / "namq_10_a10_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    for r in recs:
        ekle(f"Katma değer, çeyreklik reel yıllık değişim, {r['_lab']['nace_r2']}", "TR", r["time"], r["value"], "%",
             "gerçekleşme", "Eurostat (TR verisi TÜİK)", ES.format("namq_10_a10"),
             f"NACE {r['nace_r2']}; zincirlenmiş hacim, geçen yılın aynı çeyreğine göre; güncelleme {upd[:10]}", "üretim yapısı")

f = HAM / "eurostat" / "nama_10_a10_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    for r in recs:
        ad = "Brüt katma değer" if r["na_item"] == "B1G" else "Çalışanlara ödenen gelir (D1)"
        ekle(f"{ad}, {r['_lab']['nace_r2']}", "TR", r["time"], r["value"], "milyon TL (cari)", "gerçekleşme",
             "Eurostat (TR verisi TÜİK)", ES.format("nama_10_a10"), f"NACE {r['nace_r2']}; güncelleme {upd[:10]}", "üretim yapısı")

f = HAM / "eurostat" / "isoc_eb_ai_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    bk = {"GE10": "10+ çalışan", "10-49": "10-49 çalışan", "50-249": "50-249 çalışan", "GE250": "250+ çalışan"}
    for r in recs:
        ekle(f"Yapay zekâ kullanan işletme oranı, {bk.get(r['size_emp'], r['size_emp'])}", GEO[r["geo"]], r["time"], r["value"],
             "%", "anket gerçekleşmesi", "Eurostat (TR verisi TÜİK)", ES.format("isoc_eb_ai"),
             "Finans dışı işletmeler; en az bir YZ teknolojisi", "teknoloji ve beceri")

f = HAM / "eurostat" / "nrg_ind_id_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    for r in recs:
        ekle("Enerji ithalat bağımlılığı", GEO[r["geo"]], r["time"], r["value"], "%", "gerçekleşme",
             "Eurostat (TR verisi TÜİK/ETKB)", ES.format("nrg_ind_id"), "Net ithalat / brüt kullanılabilir enerji", "enerji")

f = HAM / "eurostat" / "ilc_di12_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    for r in recs:
        if r["age"] != "TOTAL":  # dosyada 18 yaş altı (Y_LT18) da var
            continue
        ekle("Gini katsayısı (eşdeğer harcanabilir gelir, SILC)", GEO[r["geo"]], r["time"], r["value"], "endeks (0-100)",
             "gerçekleşme", "Eurostat (TR verisi TÜİK GYKA)", ES.format("ilc_di12"), "Gelir referans yılı anket yılından bir önce",
             "gelir dağılımı")

f = HAM / "eurostat" / "rd_e_gerdtot_tr.json"
if f.exists():
    recs, upd = jsonstat(f)
    for r in recs:
        ekle("Ar-Ge harcaması (GERD), GSYH %", GEO[r["geo"]], r["time"], r["value"], "%", "gerçekleşme",
             "Eurostat (TR verisi TÜİK)", ES.format("rd_e_gerdtot"), "", "teknoloji ve beceri")

# --------------------------------------------------------------------------------------------
# TCMB tabloları (TÜFE/ÜFE: TÜİK verisi, TCMB yeniden yayımı)
# --------------------------------------------------------------------------------------------
TUFE_URL = "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Tuketici+Fiyatlari"
UFE_URL = "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Uretici+Fiyatlari"
FAIZ_URL = "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Temel+Faaliyetler/Para+Politikasi/Merkez+Bankasi+Faiz+Oranlari/1+Hafta+Repo"


def sayi(x):
    try:
        return float(str(x).replace(",", "."))
    except ValueError:
        return None


f = HAM / "tcmb" / "tufe.html"
if f.exists():
    t = pd.read_html(f, thousands=None, decimal="§")[0].astype(str)
    for _, r in t.iterrows():
        m = re.match(r"(\d{2})-(\d{4})", str(r.iloc[0]))
        if not m:
            continue
        p = f"{m.group(2)}-{m.group(1)}"
        ekle("TÜFE yıllık değişim", "TR", p, sayi(r.iloc[1]), "%", "gerçekleşme", "TÜİK (TCMB tablosu)", TUFE_URL,
             "Bir önceki yılın aynı ayına göre; 2026'dan itibaren 2025=100", "fiyatlar")
        ekle("TÜFE aylık değişim", "TR", p, sayi(r.iloc[2]), "%", "gerçekleşme", "TÜİK (TCMB tablosu)", TUFE_URL,
             "Bir önceki aya göre", "fiyatlar")

f = HAM / "tcmb" / "ufe.html"
if f.exists():
    t = pd.read_html(f, thousands=None, decimal="§")[0].astype(str)
    for _, r in t.iterrows():
        m = re.match(r"(\d{2})-(\d{4})", str(r.iloc[0]))
        if not m:
            continue
        p = f"{m.group(2)}-{m.group(1)}"
        ekle("Yİ-ÜFE yıllık değişim", "TR", p, sayi(r.iloc[2]), "%", "gerçekleşme", "TÜİK (TCMB tablosu)", UFE_URL,
             "Yurt içi üretici fiyatları", "fiyatlar")
        ekle("Yİ-ÜFE aylık değişim", "TR", p, sayi(r.iloc[4]), "%", "gerçekleşme", "TÜİK (TCMB tablosu)", UFE_URL,
             "Yurt içi üretici fiyatları", "fiyatlar")

f = HAM / "tcmb" / "politika_faizi.html"
if f.exists():
    t = pd.read_html(f, thousands=None, decimal="§")[0].astype(str)
    for _, r in t.iterrows():
        m = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", str(r.iloc[0]))
        if not m:
            continue
        ekle("Bir hafta vadeli repo ihale faiz oranı (karar tarihi)", "TR", f"{m.group(3)}-{m.group(2)}-{m.group(1)}",
             sayi(r.iloc[2]), "%", "politika kararı", "TCMB", FAIZ_URL, "Değişikliğin yürürlük tarihi", "para politikası")

kur_dir = HAM / "tcmb" / "kur"
if kur_dir.exists():
    for f in sorted(kur_dir.glob("*.xml")):
        root = ET.fromstring(f.read_bytes())
        tarih = root.get("Tarih")
        for c in root.findall("Currency"):
            if c.get("Kod") in ("USD", "EUR"):
                v = sayi(c.findtext("ForexBuying"))
                g, a, y = tarih.split(".")
                ekle(f"Gösterge döviz kuru, {c.get('Kod')}/TL (döviz alış)", "TR", f"{y}-{a}", v, "TL",
                     "gerçekleşme", "TCMB", f"https://www.tcmb.gov.tr/kurlar/{y}{a}/{g}{a}{y}.xml",
                     f"{tarih} tarihli gösterge kur (ayın 15'inden sonraki ilk iş günü)", "fiyatlar")

# --------------------------------------------------------------------------------------------
# Tekir'in 12 Aralık paketi: aynen taşınır (tema eklenir)
# --------------------------------------------------------------------------------------------
TEKIR_TEMA = [("enflasyon", "beklentiler"), ("TÜFE", "fiyatlar"), ("işsiz", "işgücü"), ("İşsiz", "işgücü"), ("atıl işgücü", "işgücü"), ("istihdam", "işgücü"), ("GSYH", "büyüme ve gelir"),
              ("repo", "para politikası"), ("Cari", "dış denge"), ("enflasyon", "beklentiler"), ("Yapay", "teknoloji ve beceri"),
              ("Otomotiv", "dış denge"), ("otomobil", "dış denge"), ("İmalat", "dış denge"), ("token", "teknoloji ve beceri"),
              ("İstek", "teknoloji ve beceri")]
tekir = list(csv.DictReader((KOK / "veriler" / "ekonomi-2026-12-12.csv").open(encoding="utf-8")))
for r in tekir:
    tema = next((t for k, t in TEKIR_TEMA if k in r["indicator"] or k.lower() in r["indicator"].lower()), "diğer")
    r = dict(r)
    r["note"] = (r["note"] + "; " if r["note"] else "") + "Tekir 12.12.2026 paketinden"
    satirlar.append({**r, "value": float(r["value"]), "tema": tema})

# --------------------------------------------------------------------------------------------
# 2026 belgelerinden elle aktarılan satırlar
# --------------------------------------------------------------------------------------------
for elle in ("guncel-2026-belgeler.csv",):
    yol = KOK / "veriler" / elle
    if yol.exists():
        for r in csv.DictReader(yol.open(encoding="utf-8")):
            satirlar.append({**r, "value": float(r["value"])})

# --------------------------------------------------------------------------------------------
df = pd.DataFrame(satirlar)
df = df.drop_duplicates(subset=["indicator", "region", "period", "source", "status"], keep="last")
# 12 Aralık paketinden taşınan satır, aynı değer başka kaynaktan zaten varsa ikinci kez yazılmaz
tasinan = df["note"].astype(str).str.contains("Tekir 12.12.2026 paketinden")
df = df[~(tasinan & df.duplicated(["indicator", "region", "period", "value"], keep=False))]
df = df.sort_values(["tema", "indicator", "region", "period"]).reset_index(drop=True)
df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
meta = {
    "baslik": "Türkiye ekonomisi genişletilmiş açık veri paketi",
    "tarih": TARIH,
    "satir": len(df),
    "sema": list(df.columns),
    "uyari": "Gerçekleşme, anket beklentisi, politika kararı, modellenmiş tahmin ve kurum tahmini ayrı statülerdir; karıştırılmamalıdır.",
    "kaynaklar": sorted(df["source"].unique().tolist()),
    "veri": df.to_dict(orient="records"),
}
pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(len(df), "satır →", CIKTI.name)
print(df.groupby(["tema"]).size().to_string())
print(df.groupby(["source"]).size().to_string())
