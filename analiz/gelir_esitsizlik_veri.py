#!/usr/bin/env python3
"""Gelir dağılımı, yoksulluk ve ücret eşitsizliği veri paketi.

Kullanım: python analiz/gelir_esitsizlik_veri.py          (indir + işle)
          python analiz/gelir_esitsizlik_veri.py --isle   (yalnız veriler/ham/gelir_esitsizlik/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-23)
Çıktı: veriler/gelir-esitsizlik-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/gelir_esitsizlik/

Kaynaklar (hepsi kamuya açık):
  - Eurostat gelir ve yaşam koşulları (SILC): ilc_di01, di03, di12, di12b, di12c, li01-li04, li07-li11, li21, li22,
    iw01-iw05, iw07, mdsd11, mdsd13, peps01n, mdes04, lvho07a. Dönem = ANKET yılı; gelirler bir önceki takvim yılına aittir.
  - Eurostat kazanç yapısı anketi (SES, 10+ çalışanlı işletmeler): earn_ses_pub1s, pub1a, pub1i, earn_ses_hourly
  - Eurostat prc_hicp_aind, nama_10_pc: reel gelir hesabı ve çapraz sınama
  - OECD: IDD (gelir dağılımı; dönem = GELİR yılı), DSD_EARNINGS DEC_I / PAY_INCIDENCE / MIN2AVE
  - ILOSTAT: EAR_XTLP, EAR_EMTG, EAR_EHRG, EAR_EMTM (hanehalkı işgücü anketinden ücret dağılımı)
  - Dünya Bankası PIP: tüketim ve gelir anketlerinden ayrı ayrı Gini, onda birlik paylar, yoksulluk
"""
import csv
import json
import os
import pathlib
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "gelir_esitsizlik"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-23")
CIKTI = KOK / "veriler" / f"gelir-esitsizlik-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Gelir dağılımı, yoksulluk ve ücret eşitsizliği"

ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ES_SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
OECD = "https://sdmx.oecd.org/public/rest/data/"
OECD_SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]={}&df[ag]={}"
ILO = "https://rplumber.ilo.org/data/indicator/?id={}&ref_area={}&timefrom=2005&type=code&format=.csv"
ILO_SAYFA = "https://ilostat.ilo.org/data/"
PIP = "https://api.worldbank.org/pip/v1/pip?country={}&year=all&povline=8.3&format=csv"
PIP_SAYFA = "https://pip.worldbank.org/"

GEO = ["TR", "PL", "RO", "HU", "DE", "ES", "IT", "EL", "CZ", "BG", "EU27_2020"]
G = "".join("&geo=" + g for g in GEO)
ISO3 = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "DEU": "DE", "ESP": "ES", "ITA": "IT", "GRC": "GR", "CZE": "CZ",
        "BGR": "BG", "MEX": "MX", "BRA": "BR"}
BOLGE = {"EU27_2020": "AB-27", "EL": "GR", "OECD": "OECD", **ISO3}
AKRAN_BAS = 2014  # ana göstergelerde karşılaştırma ülkeleri bu yıldan başlar; TR kaynaktaki bütün anket yıllarıyla
# Satır sınırı için ayrıntı tablolarında yalnız bu bölgeler ve son yıllar; kalanı ham dosyalarda
DAR_BOLGE, DAR_BAS = ("AB-27", "PL", "RO", "ES"), 2021
ANA = {"di12", "di12b", "di12c", "li02", "li09", "li10", "iw01", "li22", "ses_s", "ses_saat"}
ANA_KOD = {"quant_inc": {"QU1", "QU5", "D10"}, "age": {"TOTAL", "Y_LT18", "Y_GE65", "Y_GE18"}, "sex": {"T"}}


def kapsam(bolge, yil, ana):
    return bolge == "TR" or (yil >= AKRAN_BAS if ana else bolge in DAR_BOLGE and yil >= DAR_BAS)


def p(ad, *deger):
    return "".join(f"&{ad}={d}" for d in deger)


# ---- Eurostat tabloları: her tanım bir sorgu ve bir ad kalıbı ----
YAS = {"TOTAL": "toplam", "Y_LT18": "18 yaş altı", "Y18-24": "18-24 yaş", "Y18-64": "18-64 yaş", "Y_GE65": "65 yaş ve üstü",
       "Y_GE75": "75 yaş ve üstü"}
Y4 = {k: YAS[k] for k in ("TOTAL", "Y_LT18", "Y18-64", "Y_GE65")}
CINS = {"T": "", "M": ", erkek", "F": ", kadın"}
IS = {"EMP": "çalışanlar (tümü)", "SAL": "ücretliler", "NSAL": "ücretli dışındaki çalışanlar (kendi hesabına, işveren, aile işçisi)",
      "UNE": "işsizler", "RET": "emekliler", "INAC_OTH": "diğer işgücü dışı kişiler", "NEMP": "çalışmayanlar (tümü)"}
EGT = {"ED0-2": "en fazla ortaokul", "ED3_4": "lise dengi", "ED5-8": "yükseköğretim"}
HANE = {"A1": "tek yetişkin", "A1_LT65": "65 yaşından küçük tek yetişkin", "A1_GE65": "65 yaş ve üstü tek yetişkin",
        "A1_DCH": "tek yetişkin ve bağımlı çocuk", "A2_2LT65": "65 yaşından küçük iki yetişkin",
        "A2_GE1_GE65": "en az biri 65 yaş ve üstü iki yetişkin", "A2_DCH1": "iki yetişkin ve bir çocuk", "A2_DCH2": "iki yetişkin ve iki çocuk",
        "A2_DCH_GE3": "iki yetişkin ve üç ya da daha çok çocuk", "A_GE3": "üç ya da daha çok yetişkin",
        "A_GE3_DCH": "üç ya da daha çok yetişkin ve çocuk", "DCH": "bağımlı çocuklu haneler", "NDCH": "bağımlı çocuksuz haneler"}
Y60 = {"statinfo": "MED_EI", "rskpovth": "B_60", "unit": "PC"}
KISI = "% (gruptaki kişiler)"
DILIM = {f"QU{i}": f"{i}. beşte birlik dilim" for i in range(1, 6)}
DILIM.update({f"D{i}": f"{i}. onda birlik dilim" for i in range(1, 11)})
DILIM.update({f"P{i}": f"{i}. yüzde birlik dilim" for i in (1, 2, 3, 4, 5, 95, 96, 97, 98, 99)}, P100="en zengin %1 (100. yüzde birlik dilim)")

# (dosya adı, tablo, sabit süzgeç, {boyut: {kod: ad}}, gösterge adı kalıbı, birim, yalnız TR mi)
TABLO = [
    ("di01_pay", "ilc_di01", {"statinfo": "SHARE", "unit": "NAC"}, {"quant_inc": DILIM}, "Gelir payı: {quant_inc}", "% (toplam eşdeğer gelir)", False),
    ("di01_sinir", "ilc_di01", {"statinfo": "TC", "unit": "NAC"}, {"quant_inc": {f"D{i}": f"{i}. onda birlik" for i in range(1, 10)}},
     "Gelir diliminin üst sınırı, yıllık eşdeğer gelir: {quant_inc}", "ulusal para/yıl", False),
    ("di03_nac", "ilc_di03", {"statinfo": "MED_EI", "unit": "NAC", "sex": "T"}, {"age": Y4},
     "Ortanca yıllık eşdeğer gelir, cari: {age}", "ulusal para/yıl", False),
    ("di03_pps", "ilc_di03", {"statinfo": "MED_EI", "unit": "PPS", "sex": "T"}, {"age": Y4},
     "Ortanca yıllık eşdeğer gelir, satın alma gücü standardı: {age}", "SGS/yıl", False),
    ("di03_ort", "ilc_di03", {"statinfo": "MEAN_EI", "unit": "NAC", "sex": "T"}, {"age": {"TOTAL": "toplam"}},
     "Ortalama yıllık eşdeğer gelir, cari: {age}", "ulusal para/yıl", False),
    ("di12", "ilc_di12", {"age": "TOTAL"}, {}, "Gini, transferlerden sonra (eşdeğer harcanabilir gelir)", "0-100", False),
    ("di12b", "ilc_di12b", {}, {}, "Gini, emekli aylıkları dahil bütün sosyal transferlerden önce", "0-100", False),
    ("di12c", "ilc_di12c", {}, {}, "Gini, emekli aylıkları dışındaki sosyal transferlerden önce", "0-100", False),
    ("li01", "ilc_li01", {"statinfo": "MED_EI", "rskpovth": "B_60"},
     {"hhcomp": {"A1": "tek kişilik hane", "A2_CH2_LT14": "iki yetişkin ve 14 yaş altı iki çocuk"},
      "unit": {"NAC": "ulusal para", "PPS": "satın alma gücü standardı"}},
     "Yoksulluk sınırı (ortanca gelirin %60'ı), yıllık: {hhcomp}, {unit}", {"NAC": "ulusal para/yıl", "PPS": "SGS/yıl"}, False),
    ("li02", "ilc_li02", dict(Y60, sex="T"), {"age": YAS}, "Göreli yoksulluk oranı (%60 sınırı): {age}", KISI, False),
    ("li02_cins", "ilc_li02", Y60, {"age": Y4, "sex": {"M": "erkek", "F": "kadın"}}, "Göreli yoksulluk oranı (%60 sınırı): {age}, {sex}", KISI, False),
    ("li02_sinir", "ilc_li02", {"statinfo": "MED_EI", "unit": "PC", "sex": "T"},
     {"rskpovth": {"B_40": "%40", "B_50": "%50", "B_70": "%70"}, "age": Y4}, "Göreli yoksulluk oranı ({rskpovth} sınırı): {age}", KISI, False),
    ("li02_kisi", "ilc_li02", {"statinfo": "MED_EI", "rskpovth": "B_60", "unit": "THS_PER", "sex": "T"}, {"age": Y4},
     "Göreli yoksul sayısı (%60 sınırı): {age}", "bin kişi", True),
    ("li09", "ilc_li09", dict(Y60, sex="T"), {"age": Y4},
     "Göreli yoksulluk oranı, emekli aylıkları dahil bütün sosyal transferlerden önce: {age}", KISI, False),
    ("li10", "ilc_li10", dict(Y60, sex="T"), {"age": Y4},
     "Göreli yoksulluk oranı, emekli aylıkları dışındaki sosyal transferlerden önce: {age}", KISI, False),
    ("li03", "ilc_li03", Y60, {"hhcomp": HANE}, "Göreli yoksulluk oranı, hane tipi: {hhcomp}", KISI, False),
    ("li03_kisi", "ilc_li03", dict(Y60, unit="THS_PER"), {"hhcomp": HANE}, "Göreli yoksul sayısı, hane tipi: {hhcomp}", "bin kişi", True),
    ("li04", "ilc_li04", dict(Y60, age="Y_GE18"), {"wstatus": IS, "sex": CINS},
     "Göreli yoksulluk oranı, iş durumu (18 yaş ve üstü): {wstatus}{sex}", KISI, False),
    ("li04_kisi", "ilc_li04", dict(Y60, age="Y_GE18", unit="THS_PER", sex="T"), {"wstatus": IS},
     "Göreli yoksul sayısı, iş durumu (18 yaş ve üstü): {wstatus}", "bin kişi", True),
    ("li07", "ilc_li07", dict(Y60, age="Y_GE18"), {"isced11": EGT, "sex": CINS},
     "Göreli yoksulluk oranı, eğitim (18 yaş ve üstü): {isced11}{sex}", KISI, False),
    ("li08", "ilc_li08", dict(Y60, sex="T"), {"tenure": {"OWN": "ev sahibi", "RENT": "kiracı"}, "age": Y4},
     "Göreli yoksulluk oranı, konut mülkiyeti: {tenure}, {age}", KISI, False),
    ("li11", "ilc_li11", dict(Y60, sex="T"), {"age": Y4}, "Yoksulluk açığı (yoksulların ortanca gelirinin sınıra uzaklığı): {age}",
     "% (yoksulluk sınırı)", False),
    ("li21", "ilc_li21", dict(Y60, sex="T"), {"age": Y4}, "Sürekli yoksulluk oranı (son yıl ve önceki üç yılın en az ikisi): {age}", KISI, False),
    ("li22", "ilc_li22", {"sex": "T"}, {"age": Y4}, "Sabit sınırla yoksulluk oranı (2019 sınırı, fiyatla güncellenmiş): {age}", KISI, False),
    ("iw01", "ilc_iw01", {"age": "Y_GE18"}, {"wstatus": {k: IS[k] for k in ("EMP", "SAL", "NSAL")}, "sex": CINS},
     "Çalışan yoksulluğu (18 yaş ve üstü): {wstatus}{sex}", "% (çalışanlar)", False),
    ("iw01_yas", "ilc_iw01", {"wstatus": "EMP", "sex": "T"},
     {"age": {"Y18-24": "18-24 yaş", "Y25-54": "25-54 yaş", "Y55-64": "55-64 yaş", "Y_GE65": "65 yaş ve üstü"}},
     "Çalışan yoksulluğu, yaş: {age}", "% (çalışanlar)", False),
    ("iw02", "ilc_iw02", {}, {"hhcomp": {**{k: HANE[k] for k in ("A1", "A1_DCH", "DCH", "NDCH")}, "A_GE2_DCH": "iki ya da daha çok yetişkin ve çocuk",
                                        "A_GE2_NDCH": "çocuksuz iki ya da daha çok yetişkin"}}, "Çalışan yoksulluğu, hane tipi: {hhcomp}",
     "% (çalışanlar)", False),
    ("iw03", "ilc_iw03", {}, {"workint": {"WI085-1": "çok yüksek (0,85-1)", "WI055-085": "yüksek (0,55-0,85)", "WI045-055": "orta (0,45-0,55)",
                                         "WI02-045": "düşük (0,2-0,45)", "WI0-02": "çok düşük (0-0,2)"},
                             "hhcomp": {"TOTAL": "tüm haneler", "DCH": "çocuklu", "NDCH": "çocuksuz"}},
     "Çalışan yoksulluğu, hanenin iş yoğunluğu: {workint}, {hhcomp}", "% (çalışanlar)", False),
    ("iw04", "ilc_iw04", {}, {"isced11": EGT}, "Çalışan yoksulluğu, eğitim: {isced11}", "% (çalışanlar)", False),
    ("iw05", "ilc_iw05", {}, {"wstatus": {"SAL_PERM": "sürekli işi olan ücretliler", "SAL_TEMP": "geçici işi olan ücretliler"}, "sex": CINS},
     "Çalışan yoksulluğu, sözleşme: {wstatus}{sex}", "% (ücretliler)", False),
    ("iw07", "ilc_iw07", {}, {"worktime": {"FT": "tam zamanlı", "PT": "yarı zamanlı"}}, "Çalışan yoksulluğu, çalışma süresi: {worktime}",
     "% (çalışanlar)", False),
    ("mdsd11", "ilc_mdsd11", {"unit": "PC", "sex": "T"}, {"age": Y4}, "Ciddi maddi ve sosyal yoksunluk: {age}", KISI, False),
    ("mdsd13", "ilc_mdsd13", {"unit": "PC", "hhcomp": "TOTAL"}, {"quant_inc": {f"QU{i}": DILIM[f"QU{i}"] for i in range(1, 6)}},
     "Ciddi maddi ve sosyal yoksunluk, gelir dilimi: {quant_inc}", KISI, False),
    ("peps01n", "ilc_peps01n", {"unit": "PC", "sex": "T"}, {"age": {k: YAS[k] for k in ("TOTAL", "Y18-64", "Y_GE65")}},
     "Yoksulluk veya sosyal dışlanma riski: {age}", KISI, False),
    ("mdes04", "ilc_mdes04", {"hhcomp": "TOTAL"}, {"rskpovth": {"B_60": "yoksullar", "A_60": "yoksul olmayanlar"}},
     "Beklenmedik harcamayı karşılayamayanlar: {rskpovth}", KISI, False),
    ("lvho07a", "ilc_lvho07a", {"age": "TOTAL", "sex": "T"}, {"rskpovth": {"B_60": "yoksullar", "A_60": "yoksul olmayanlar"}},
     "Konut maliyeti aşırı yükü: {rskpovth}", KISI, False),
    ("ses_s", "earn_ses_pub1s", {}, {"sex": {"T": "toplam", "M": "erkek", "F": "kadın"}},
     "Düşük ücretli payı, 10+ çalışanlı işletmeler: {sex}", "% (ücretliler)", False),
    ("ses_a", "earn_ses_pub1a", {}, {"age": {"Y_LT30": "30 yaş altı", "Y30-49": "30-49 yaş", "Y_GE50": "50 yaş ve üstü"}},
     "Düşük ücretli payı, 10+ çalışanlı işletmeler, yaş: {age}", "% (ücretliler)", False),
    ("ses_i", "earn_ses_pub1i", {}, {"isced11": EGT}, "Düşük ücretli payı, 10+ çalışanlı işletmeler, eğitim: {isced11}", "% (ücretliler)", False),
    ("ses_saat", "earn_ses_hourly", {"nace_r2": "B-S_X_O", "isco08": "TOTAL", "worktime": "TOTAL", "age": "TOTAL"},
     {"indic_se": {"D1_E_EUR": "1. onda birlik sınır (D1)", "MED_E_EUR": "ortanca (D5)", "D9_E_EUR": "9. onda birlik sınır (D9)"},
      "sex": {"T": "toplam", "M": "erkek", "F": "kadın"}},
     "Saatlik brüt kazanç, 10+ çalışanlı işletmeler: {indic_se}, {sex}", "avro/saat", False),
]


def es_url(tablo, sabit, degisen, tr):
    q = "".join(f"&{k}={v}" for k, v in sabit.items()) + "".join(p(k, *v) for k, v in degisen.items())
    return ES + tablo + "?" + ("&geo=TR" if tr else G)[1:] + q + "&sinceTimePeriod=2006"


ULKE = "+".join(ISO3)
IDD_OLCU = {
    "INC_MRKT_GINI": ("Gini, vergi ve transferlerden önce (piyasa geliri)", "0-100", 100),
    "INC_GROSS_GINI": ("Gini, transferlerden sonra ve vergiden önce (brüt gelir)", "0-100", 100),
    "INC_DISP_GINI": ("Gini, vergi ve transferlerden sonra (harcanabilir gelir)", "0-100", 100),
    "D9_1_INC_DISP": ("harcanabilir gelirde D9/D1 oranı", "kat", 1),
    "D9_5_INC_DISP": ("harcanabilir gelirde D9/D5 oranı", "kat", 1),
    "D5_1_INC_DISP": ("harcanabilir gelirde D5/D1 oranı", "kat", 1),
    "PAL_INC_DISP": ("Palma oranı (en üst %10'un payı / en alt %40'ın payı)", "kat", 1),
    "PR_INC_DISP": ("göreli yoksulluk, vergi ve transferlerden sonra", KISI, 1),
    "PR_INC_MRKT": ("göreli yoksulluk, vergi ve transferlerden önce", KISI, 1)}
IDD_YAS = {"_T": "toplam", "Y_LT18": "18 yaş altı", "Y18T65": "18-65 yaş", "Y_GT65": "66 yaş ve üstü", "Y66T75": "66-75 yaş",
           "Y_GE76": "76 yaş ve üstü"}
OECD_TR = {"EAR": "ücret geliri", "SEC": "kendi hesabına çalışma geliri", "CAP_INC": "sermaye geliri", "TRRSSC": "kamu sosyal güvenlik transferleri",
           "TRROTC": "diğer nakit transferler", "TAC": "gelir vergisi ve sigorta primi (eksi)", "INC_DISP": "harcanabilir gelir"}
ISLER = {f"es_{ad}.json": es_url(t, s, d, tr) for ad, t, s, d, _, _, tr in TABLO}
ISLER.update({
    "es_hicp.json": ES + "prc_hicp_aind?" + G[1:] + "&unit=INX_A_AVG&coicop=CP00&sinceTimePeriod=2005",
    "es_nama_pc.json": ES + "nama_10_pc?" + G[1:] + "&unit=CLV_I20_HAB&na_item=P31_S14_S15&na_item=B1GQ&sinceTimePeriod=2005",
    "oecd_idd.csv": OECD + "OECD.WISE.INE,DSD_WISE_IDD@DF_IDD,1.0/" + f"{ULKE}.A." + "+".join(IDD_OLCU) + "...."
    + "METH2012.D_CUR.?startPeriod=2011&format=csv",
    "oecd_idd_tr_gelir.csv": OECD + "OECD.WISE.INE,DSD_WISE_IDD@DF_IDD,1.0/TUR.A." + "+".join(OECD_TR)
    + ".MEAN...METH2012.D_CUR.?startPeriod=2011&format=csv",
    "oecd_kazanc_desil.csv": OECD + f"OECD.ELS.SAE,DSD_EARNINGS@DEC_I,1.0/{ULKE}+OECD.......?startPeriod=2005&format=csv",
    "oecd_dusuk_yuksek_ucret.csv": OECD + f"OECD.ELS.SAE,DSD_EARNINGS@PAY_INCIDENCE,1.0/{ULKE}+OECD.......?startPeriod=2005&format=csv",
    "oecd_asgari_ucret_orani.csv": OECD + f"OECD.ELS.SAE,DSD_EARNINGS@MIN2AVE,1.0/{ULKE}+OECD.......?startPeriod=2005&format=csv",
    **{f"ilo_{k}.csv": ILO.format(k, ULKE) for k in ("EAR_XTLP_SEX_RT_A", "EAR_EMTG_SEX_NB_A", "EAR_EHRG_SEX_NB_A", "EAR_EMTM_SEX_NB_A")},
    **{f"ilo_{k}.csv": ILO.format(k, "TUR") for k in ("EAR_EMTG_SEX_EDU_NB_A", "EAR_EHRG_SEX_OCU_NB_A")},
    **{f"wb_pip_{k}.csv": PIP.format(k) for k in ISO3},
})
BAYRAK = {"b": "seri kırılması", "p": "geçici", "e": "tahmin", "i": "kurum tahmini", "d": "tanım farklı", "u": "düşük güvenilirlik",
          "s": "Eurostat tahmini", "r": "revize"}
OECD_DURUM = {"A": "", "B": "seri kırılması", "E": "tahmin", "P": "geçici", "I": "kurum tahmini", "U": "düşük güvenilirlik", "D": "tanım farklı"}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:160]} ({e})", file=sys.stderr)
            time.sleep(4 * (i + 1))
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)

    def yaz(ad):
        b = getir(ISLER[ad])
        if b is None:
            raise SystemExit(f"ALINAMADI {ad}")
        (HAM / ad).write_bytes(b)
        print("indirildi", ad, len(b))
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(yaz, [a for a in ISLER if not a.startswith("oecd")]))
    for ad in [a for a in ISLER if a.startswith("oecd")]:
        yaz(ad)
        time.sleep(3)  # OECD hız sınırı
    (HAM / "KAYNAKLAR.txt").write_text(time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime())
                                       + "\n".join(f"{a}: {u}" for a, u in ISLER.items()) + "\n", encoding="utf-8")


def oku(ad):
    """JSON-stat 2.0 dosyasını uzun tabloya çevirir; gizli/eksik bayraklı (c, n) değerleri atar."""
    j = json.loads((HAM / ad).read_text(encoding="utf-8"))
    ids, boy = j["id"], j["size"]
    kod = [sorted(j["dimension"][d]["category"]["index"], key=j["dimension"][d]["category"]["index"].get) for d in ids]
    R = []
    for i, v in j["value"].items():
        n, t = int(i), {}
        for d in range(len(boy) - 1, -1, -1):
            t[ids[d]] = kod[d][n % boy[d]]
            n //= boy[d]
        f = j.get("status", {}).get(i, "")
        if v is None or "c" in f or "n" in f:
            continue
        t.update(value=v, flag=f, bolge=BOLGE.get(t["geo"], t["geo"]), yil=int(t["time"]))
        R.append(t)
    return pd.DataFrame(R)


satir = []


def durum(*bayraklar, sozluk=BAYRAK, turet=False):
    ad = []
    for b in bayraklar:
        for h in (b if sozluk is BAYRAK else [b]):
            a = sozluk[h]  # tanınmayan bayrak hata versin
            if a and a not in ad:
                ad.append(a)
    ana = next((x for x in ("geçici", "tahmin", "Eurostat tahmini", "kurum tahmini", "düşük güvenilirlik") if x in ad), "gerçekleşme")
    ek = [x for x in ad if x != ana]
    return ana + (f" ({', '.join(ek)})" if ek else "") + (" (türetilmiş)" if turet else "")


def ekle(ind, bolge, per, val, unit, status, source, url, note):
    satir.append(dict(indicator=ind, region=bolge, period=str(per), value=round(float(val), 4), unit=unit, status=status,
                      source=source, source_url=url, note=note, tema=TEMA))


def es_kaynak(b):
    return "Eurostat (TR verisi TÜİK)" if b == "TR" else "Eurostat"


def silc_not(yil):
    return f"anket yılı {yil}, gelir yılı {yil - 1}"


es = {}  # türetmeler için: dosya adı -> tablo


def eurostat():
    for ad, tablo, sabit, degisen, kalip, birim, _ in TABLO:
        d = oku(f"es_{ad}.json")
        d = d[(d.bolge == "TR") | (d.yil >= AKRAN_BAS) | tablo.startswith("earn")]
        es[ad] = d
        silc = tablo.startswith("ilc_")
        for r in d.itertuples():
            q = r._asdict()
            ana = (ad in ANA or ad == "di01_pay") and all(q[k] in v for k, v in ANA_KOD.items() if k in q)
            if not kapsam(r.bolge, r.yil, ana) or (r.bolge != "TR" and ad in ("di01_sinir", "li02_cins", "di03_ort")):
                continue
            if r.bolge != "TR" and (q.get("sex") in ("M", "F") or q.get("rskpovth") in ("B_40", "B_70") or q.get("hhcomp") in ("DCH", "NDCH") and ad == "iw03"
                                    or str(q.get("quant_inc")) in ("D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9") or str(q.get("quant_inc"))[0] == "P"
                                    and q.get("quant_inc") != "P100"):
                continue
            isim = kalip.format(**{k: v[q[k]] for k, v in degisen.items()})
            b = birim[r.unit] if isinstance(birim, dict) else birim
            kod = "/".join([q[k] for k in degisen] + list(sabit.values()))
            ekle(isim, r.bolge, r.time, r.value, b, durum(r.flag), es_kaynak(r.bolge), ES_SAYFA.format(tablo),
                 f"{tablo} {kod}; " + (silc_not(r.yil) if silc else "kazanç yapısı anketi, Ekim ayı, sanayi+inşaat+hizmet (kamu yönetimi hariç)"))


def seri(ad, **kos):
    d = es[ad]
    for k, v in kos.items():
        d = d[d[k] == v]
    assert not d.duplicated(["bolge", "yil"]).any(), (ad, kos)
    return d.set_index(["bolge", "yil"])[["value", "flag"]]


def turet(ind, unit, tablo, parca, f, note, ana=True):
    """Aynı bölge ve yılda bütün parçalar varsa f(değerler) satırı yazar."""
    ortak = parca[0].index
    for x in parca[1:]:
        ortak = ortak.intersection(x.index)
    for b, y in ortak:
        if not kapsam(b, y, ana):
            continue
        ekle(ind, b, y, f(*[x.loc[(b, y), "value"] for x in parca]), unit, durum(*[x.loc[(b, y), "flag"] for x in parca], turet=True),
             es_kaynak(b), ES_SAYFA.format(tablo), note + ("" if tablo.startswith("earn") else "; " + silc_not(y)))


def turetilenler():
    pay = {k: seri("di01_pay", quant_inc=k) for k in DILIM}
    turet("Gelir payı: orta %60 (2., 3. ve 4. beşte birlik dilimler)", "% (toplam eşdeğer gelir)", "ilc_di01", [pay["QU2"], pay["QU3"], pay["QU4"]],
          lambda *v: sum(v), "ilc_di01 QU2+QU3+QU4", False)
    turet("Gelir payı: en yoksul %40 (1. ve 2. beşte birlik dilimler)", "% (toplam eşdeğer gelir)", "ilc_di01", [pay["QU1"], pay["QU2"]],
          lambda *v: sum(v), "ilc_di01 QU1+QU2", False)
    turet("Gelir payı: en zengin %5", "% (toplam eşdeğer gelir)", "ilc_di01", [pay[f"P{i}"] for i in range(96, 101)],
          lambda *v: sum(v), "ilc_di01 P96+...+P100", False)
    s = {i: seri("di01_sinir", quant_inc=f"D{i}") for i in (1, 5, 9)}
    for a, c in ((9, 1), (9, 5), (5, 1)):
        turet(f"Gelir dağılımında D{a}/D{c} oranı", "kat", "ilc_di01", [s[a], s[c]], lambda x, y: x / y, f"ilc_di01 TC D{a}/D{c}, ulusal para")
    g, gb, gc = seri("di12"), seri("di12b"), seri("di12c")
    turet("Gini farkı: bütün sosyal transferlerin (emekli aylıkları dahil) indirdiği puan", "Gini puanı", "ilc_di12b", [gb, g], lambda x, y: x - y,
          "ilc_di12b - ilc_di12; hane davranışı sabit varsayılır")
    turet("Gini farkı: emekli aylığı dışındaki transferlerin indirdiği puan", "Gini puanı", "ilc_di12c", [gc, g], lambda x, y: x - y,
          "ilc_di12c - ilc_di12; hane davranışı sabit varsayılır")
    for yk, ya in Y4.items():
        son, once, onceki = seri("li02", age=yk), seri("li09", age=yk), seri("li10", age=yk)
        turet(f"Yoksulluk farkı: bütün sosyal transferlerin (emekli aylıkları dahil) indirdiği puan: {ya}", "yüzde puan", "ilc_li09", [once, son],
              lambda x, y: x - y, "ilc_li09 - ilc_li02, aynı yoksulluk sınırı", yk in ("TOTAL", "Y_GE65"))
        turet(f"Yoksulluk farkı: emekli aylığı dışındaki transferlerin indirdiği puan: {ya}", "yüzde puan", "ilc_li10", [onceki, son],
              lambda x, y: x - y, "ilc_li10 - ilc_li02, aynı yoksulluk sınırı", yk in ("TOTAL", "Y_LT18"))
        turet(f"Emekli aylığı dışındaki transferlerin yoksulluğu azaltma oranı: {ya}", "% (transfer öncesi yoksulluk)", "ilc_li10", [onceki, son],
              lambda x, y: 100 * (x - y) / x, "100*(ilc_li10 - ilc_li02)/ilc_li10", yk in ("TOTAL", "Y_LT18"))
        if yk != "TOTAL":
            turet(f"Ortanca gelirin toplam nüfusa oranı: {ya}", "% (toplam nüfusun ortancası)", "ilc_di03",
                  [seri("di03_nac", age=yk), seri("di03_nac", age="TOTAL")], lambda x, y: 100 * x / y, "ilc_di03 MED_EI, ulusal para", yk == "Y_GE65")
    turet("Ortalama gelirin ortancaya oranı", "kat", "ilc_di03", [seri("di03_ort", age="TOTAL"), seri("di03_nac", age="TOTAL")],
          lambda x, y: x / y, "ilc_di03 MEAN_EI/MED_EI", False)
    turet("Kiracı ile ev sahibi arasındaki yoksulluk farkı", "yüzde puan", "ilc_li08",
          [seri("li08", tenure="RENT", age="TOTAL"), seri("li08", tenure="OWN", age="TOTAL")], lambda x, y: x - y, "ilc_li08 RENT - OWN", False)
    # reel ortanca gelir: gelir yılının ortalama tüketici fiyatıyla
    h = oku("es_hicp.json").set_index(["bolge", "yil"])
    n = oku("es_nama_pc.json")
    m = seri("di03_nac", age="TOTAL")
    for (b, y), r in m.iterrows():
        if (b, y - 1) in h.index and (b, 2019) in m.index and kapsam(b, y, b in DAR_BOLGE + ("BG", "HU")):
            taban = m.loc[(b, 2019), "value"] / h.loc[(b, 2018), "value"]
            ekle("Reel ortanca eşdeğer gelir endeksi (anket 2019=100, tüketici fiyatıyla)", b, y, 100 * r.value / h.loc[(b, y - 1), "value"] / taban,
                 "endeks (anket 2019=100)", durum(r.flag, turet=True), es_kaynak(b), ES_SAYFA.format("ilc_di03"),
                 f"ilc_di03 MED_EI NAC / prc_hicp_aind {y - 1} yıllık ortalama; {silc_not(y)}")
    for k, isim in (("P31_S14_S15", "Kişi başına reel hanehalkı tüketimi, ulusal hesaplar"), ("B1GQ", "Kişi başına reel GSYH, ulusal hesaplar")):
        x = n[n.na_item == k].set_index(["bolge", "yil"])
        for (b, y), r in x.iterrows():
            if y >= 2010 and (b, 2018) in x.index and kapsam(b, y, b in DAR_BOLGE + ("BG", "HU")):
                ekle(f"{isim} (2018=100)", b, y, 100 * r.value / x.loc[(b, 2018), "value"], "endeks (2018=100)", durum(r.flag, turet=True),
                     es_kaynak(b), ES_SAYFA.format("nama_10_pc"), f"nama_10_pc {k}/CLV_I20_HAB, 2018=100 olarak yeniden ölçeklendi; takvim yılı")
    for c, ca in (("T", "toplam"), ("M", "erkek"), ("F", "kadın")):
        k = {i: seri("ses_saat", indic_se=i, sex=c) for i in ("D1_E_EUR", "MED_E_EUR", "D9_E_EUR")}
        if c != "T":
            k = {i: v[v.index.get_level_values(0) == "TR"] for i, v in k.items()}
        for a, z, isim in (("D9_E_EUR", "D1_E_EUR", "D9/D1"), ("D9_E_EUR", "MED_E_EUR", "D9/D5"), ("MED_E_EUR", "D1_E_EUR", "D5/D1")):
            turet(f"Saatlik kazançta {isim} oranı, 10+ çalışanlı işletmeler: {ca}", "kat", "earn_ses_hourly", [k[a], k[z]], lambda x, y: x / y,
                  f"earn_ses_hourly {a}/{z}; kazanç yapısı anketi, Ekim ayı")


def oecd_oku(ad):
    d = pd.read_csv(HAM / ad, low_memory=False)
    d = d[d.OBS_VALUE.notna() & ~d.OBS_STATUS.isin(["M", "L", "O", "Q", "H"])].copy()
    assert (d.UNIT_MULT.fillna(0) == 0).all()
    d["b"] = d.REF_AREA.map(BOLGE)
    return d[d.b.notna()]


def oecd():
    say = OECD_SAYFA.format("DSD_WISE_IDD%40DF_IDD", "OECD.WISE.INE")
    idd = "OECD Gelir Dağılımı Veritabanı (IDD)"
    x = oecd_oku("oecd_idd.csv")
    for r in x.itertuples():
        ad, birim, carp = IDD_OLCU[r.MEASURE]
        if r.AGE not in IDD_YAS or (r.b != "TR" and (r.TIME_PERIOD < AKRAN_BAS - 1 or r.AGE not in ("_T", "Y_GT65") or r.POVERTY_LINE == "PL_60"
                                                     or r.MEASURE in ("D9_5_INC_DISP", "D5_1_INC_DISP"))):
            continue
        if r.MEASURE.startswith("PR_"):
            ad += f" (%{r.POVERTY_LINE[-2:]} sınırı)"
        nt = f"IDD {r.MEASURE}/{r.AGE}/METH2012; dönem gelir yılıdır (anket yılı değil); eşdeğer ölçek hane büyüklüğünün karekökü"
        if r.b == "TR":
            nt += "; TR'de 2016 yok, 2015 ile 2017 arasında kaynakta işaretlenmemiş düzey kırılması var"
        ekle(f"OECD, gelir yılı: {ad}: {IDD_YAS[r.AGE]}", r.b, r.TIME_PERIOD, carp * r.OBS_VALUE, birim, durum(r.OBS_STATUS, sozluk=OECD_DURUM),
             idd + (" (TR verisi TÜİK)" if r.b == "TR" else ""), say, nt)
    t = x[(x.AGE.isin(["_T", "Y_GT65"])) & x.MEASURE.isin(["INC_MRKT_GINI", "INC_GROSS_GINI", "INC_DISP_GINI"])
          & ((x.b == "TR") | (x.TIME_PERIOD >= AKRAN_BAS - 1))].pivot(index=["b", "TIME_PERIOD", "AGE"], columns="MEASURE", values=["OBS_VALUE", "OBS_STATUS"])
    for ust, alt, isim in (("INC_MRKT_GINI", "INC_DISP_GINI", "vergi ve transferlerin birlikte"), ("INC_MRKT_GINI", "INC_GROSS_GINI", "transferlerin"),
                           ("INC_GROSS_GINI", "INC_DISP_GINI", "vergi ve primlerin")):
        for (b, y, a), r in t.iterrows():
            if b != "TR" and a != "_T":
                continue
            u, v = r[("OBS_VALUE", ust)], r[("OBS_VALUE", alt)]
            if pd.notna(u) and pd.notna(v):
                ekle(f"OECD, gelir yılı: Gini farkı, {isim} indirdiği puan: {IDD_YAS[a]}", b, y, 100 * (u - v), "Gini puanı",
                     durum(r[("OBS_STATUS", ust)], r[("OBS_STATUS", alt)], sozluk=OECD_DURUM, turet=True),
                     idd + (" (TR verisi TÜİK)" if b == "TR" else ""), say, f"IDD {ust} - {alt}, METH2012; dönem gelir yılıdır"
                     + ("; TR'de 2015-2017 arasında işaretsiz kırılma" if b == "TR" else ""))
    k = oecd_oku("oecd_idd_tr_gelir.csv")
    k = k[k.AGE.isin(["_T", "Y_GT65"]) & (k.UNIT_MEASURE == "XDC_HH_EQ")]
    top = k[k.MEASURE == "INC_DISP"].set_index(["TIME_PERIOD", "AGE"]).OBS_VALUE
    for r in k.itertuples():
        if r.MEASURE != "INC_DISP":
            ekle(f"OECD, gelir yılı: gelir bileşimi, {OECD_TR[r.MEASURE]}: {IDD_YAS[r.AGE]}", r.b, r.TIME_PERIOD,
                 100 * r.OBS_VALUE / top[(r.TIME_PERIOD, r.AGE)], "% (harcanabilir gelir)", durum(r.OBS_STATUS, sozluk=OECD_DURUM, turet=True),
                 idd + " (TR verisi TÜİK)", say, f"IDD {r.MEASURE}/INC_DISP ortalamaları, METH2012; dönem gelir yılıdır; 2015-2017 arasında işaretsiz kırılma")
    src = "OECD Earnings Database"
    cins = {"_T": "toplam", "M": "erkek", "F": "kadın", "_Z": "toplam"}
    for dosya, df in (("oecd_kazanc_desil.csv", "DEC_I"), ("oecd_dusuk_yuksek_ucret.csv", "PAY_INCIDENCE"), ("oecd_asgari_ucret_orani.csv", "MIN2AVE")):
        d = oecd_oku(dosya)
        sayfa = OECD_SAYFA.format(f"DSD_EARNINGS%40{df}", "OECD.ELS.SAE")
        for r in d.itertuples():
            if r.b != "TR" and (r.TIME_PERIOD < AKRAN_BAS or r.SEX in ("M", "F")):
                continue
            if df == "DEC_I":
                if r.AGGREGATION_OPERATION not in ("D9_1", "D9_5", "D5_1"):
                    continue
                ad, birim = f"Tam zamanlı ücretlilerin brüt kazancında {r.AGGREGATION_OPERATION.replace('_', '/D')} oranı: {cins[r.SEX]}", "kat"
            elif df == "PAY_INCIDENCE":
                if r.OBS_VALUE == 0:
                    continue
                ad = {"LP_I": "Düşük ücretli payı (ortancanın 2/3'ünden az)", "HP_I": "Yüksek ücretli payı (ortancanın 1,5 katından çok)"}[r.MEASURE]
                ad, birim = f"{ad}, tam zamanlı ücretliler: {cins[r.SEX]}", "% (tam zamanlı ücretliler)"
            else:
                ad, birim = {"MEAN": "Asgari ücretin ortalama ücrete oranı", "MEDIAN": "Asgari ücretin ortanca ücrete oranı"}[r.AGGREGATION_OPERATION] \
                    + ", tam zamanlı", "% (ücret)"
            ekle(ad, r.b, r.TIME_PERIOD, r.OBS_VALUE, birim, durum(r.OBS_STATUS, sozluk=OECD_DURUM), src, sayfa, f"DSD_EARNINGS@{df} {r.MEASURE}")


def ilo():
    cins = {"SEX_T": "toplam", "SEX_M": "erkek", "SEX_F": "kadın"}
    egt = {"EDU_AGGREGATE_LTB": "ilkokul altı", "EDU_AGGREGATE_BAS": "temel eğitim", "EDU_AGGREGATE_INT": "lise dengi", "EDU_AGGREGATE_ADV": "yükseköğretim"}
    mes = {"OCU_SKILL_L1": "nitelik gerektirmeyen işler (düzey 1)", "OCU_SKILL_L2": "orta nitelikli işler (düzey 2)",
           "OCU_SKILL_L34": "yüksek nitelikli işler (düzey 3-4)"}

    def al(ad):
        d = pd.read_csv(HAM / f"ilo_{ad}.csv", low_memory=False)
        d = d[d.obs_value.notna() & (d.obs_value != 0)].copy()  # 0 = yer tutucu
        d["b"] = d.ref_area.map(BOLGE)
        d["f"] = d.obs_status.fillna("A").astype(str)
        return d[(d.b == "TR") | ((d.time >= AKRAN_BAS) & (d.sex == "SEX_T"))]

    def yaz(d, ad, birim, isim, carp=1):
        for r in d.itertuples():
            ekle(isim(r), r.b, r.time, carp * r.obs_value, birim, durum(r.f, sozluk=OECD_DURUM), "ILOSTAT" + (" (TR verisi TÜİK)" if r.b == "TR" else ""),
                 ILO_SAYFA, f"{ad}; kaynak kodu {r.source}" + ("; hanehalkı işgücü anketi, bütün ücretliler" if r.b == "TR" else ""))
    yaz(al("EAR_XTLP_SEX_RT_A"), "EAR_XTLP_SEX_RT", "% (ücretliler)", lambda r: f"Düşük ücretli payı, bütün ücretliler (ILOSTAT): {cins[r.sex]}")
    yaz(al("EAR_EMTG_SEX_NB_A"), "EAR_EMTG_SEX_NB", "0-100", lambda r: f"Aylık kazanç Gini'si, ücretliler (ILOSTAT): {cins[r.sex]}", 100)
    yaz(al("EAR_EHRG_SEX_NB_A"), "EAR_EHRG_SEX_NB", "0-100", lambda r: f"Saatlik kazanç Gini'si, ücretliler (ILOSTAT): {cins[r.sex]}", 100)
    d = al("EAR_EMTG_SEX_EDU_NB_A")
    yaz(d[d.classif1.isin(egt) & (d.sex == "SEX_T")], "EAR_EMTG_SEX_EDU_NB", "0-100", lambda r: f"Aylık kazanç Gini'si, eğitim (ILOSTAT): {egt[r.classif1]}", 100)
    d = al("EAR_EHRG_SEX_OCU_NB_A")
    yaz(d[d.classif1.isin(mes) & (d.sex == "SEX_T")], "EAR_EHRG_SEX_OCU_NB", "0-100", lambda r: f"Saatlik kazanç Gini'si, beceri düzeyi (ILOSTAT): {mes[r.classif1]}", 100)
    # reel ortanca kazanç: gelir anketindeki reel artışı ikinci bir kaynakla sınamak için
    d = al("EAR_EMTM_SEX_NB_A")
    d = d[(d.sex == "SEX_T") & (d.b == "TR")].set_index("time")
    h = oku("es_hicp.json")
    h = h[h.bolge == "TR"].set_index("yil").value
    for y, r in d.iterrows():
        if y in h.index:
            ekle("Reel ortanca aylık kazanç endeksi, ücretliler (2018=100, tüketici fiyatıyla)", "TR", y,
                 100 * (r.obs_value / h[y]) / (d.obs_value[2018] / h[2018]), "endeks (2018=100)", durum(r.f, sozluk=OECD_DURUM, turet=True),
                 "ILOSTAT ve Eurostat (TR verisi TÜİK)", ILO_SAYFA, "EAR_EMTM_SEX_NB / prc_hicp_aind yıllık ortalama; takvim yılı")


def pip():
    for k, b in ISO3.items():
        d = pd.read_csv(HAM / f"wb_pip_{k}.csv", low_memory=False)
        d = d[(d.reporting_level == "national") & (d.estimation_type == "survey") & (d.reporting_year >= (2002 if b == "TR" else AKRAN_BAS))]
        for r in d.itertuples():
            tur = {"income": "gelir", "consumption": "tüketim"}[r.welfare_type]
            nt = f"PIP {r.survey_acronym}, refah ölçüsü {tur}, karşılaştırılabilirlik grubu {r.survey_comparability} ({r.comparable_spell}); 2021 SGP"
            src = "Dünya Bankası PIP"

            def yaz(ad, v, birim):
                if pd.notna(v):
                    ekle(f"Dünya Bankası, {tur} anketi: {ad}", b, r.reporting_year, v, birim, "gerçekleşme", src, PIP_SAYFA, nt)
            yaz("Gini", 100 * r.gini if pd.notna(r.gini) else None, "0-100")
            yaz("günde 8,30 doların altındakiler", 100 * r.headcount, "% (nüfus)")
            yaz("ortanca günlük tutar", r.median, "2021 SGP doları/gün")
            for i in range(1, 11) if b == "TR" else (1, 10):
                yaz(f"{i}. onda birlik dilimin payı", 100 * getattr(r, f"decile{i}"), "% (toplam)")


def main():
    if "--isle" not in sys.argv:
        indir()
    eurostat()
    turetilenler()
    oecd()
    ilo()
    pip()
    df = pd.DataFrame(satir).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df[df.duplicated(["indicator", "region", "period"], keep=False)]
    assert tekrar.empty, f"{len(tekrar)} tekrar satır\n{tekrar.head(20).to_string()}"
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Gelir dağılımı, yoksulluk ve ücret eşitsizliği veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source", "region"]).size().to_string())


if __name__ == "__main__":
    main()
