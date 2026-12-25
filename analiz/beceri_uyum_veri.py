#!/usr/bin/env python3
"""Eğitim ile iş arasındaki uyum ve beceriler veri paketi.

Kullanım: python analiz/beceri_uyum_veri.py          (indir + işle)
          python analiz/beceri_uyum_veri.py --isle   (yalnız veriler/ham/beceri_uyum/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-23)
Çıktı: veriler/beceri-uyum-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/beceri_uyum/

Kaynaklar (hepsi kamuya açık):
  - Eurostat işgücü anketi: lfsa_ergaed, lfsa_urgaed, lfsq_ergaed, lfsq_urgaed (eğitime göre istihdam ve işsizlik),
    edat_lfse_24, edat_lfse_25 (yeni mezunlar), edat_lfse_20, edat_lfse_21 (NEET), lfsa_eoqgan2 (fazla eğitimlilik),
    lfsa_egised, lfsa_egai2d (meslek), trng_lfse_01/02/03 (son dört haftada eğitim), lfso_24match* (2024 gençler modülü)
  - Eurostat diğer: educ_uoe_grad02/03 (mezunlar), trng_aes_* (yetişkin eğitimi anketi), earn_ses* (kazanç yapısı),
    isoc_sks_*, isoc_ski_* (bilişim uzmanları ve bilişim eğitimliler), isoc_ske_itts, isoc_e_sp_* (işletmeler)
  - OECD Education at a Glance LSO: göreli kazanç, kazanç dağılımı, alana göre istihdam ve işsizlik
  - ILOSTAT: eğitim uyumsuzluğu (normatif), eğitime göre kazanç ve kayıt dışılık
  - TÜİK Yükseköğretim İstihdam Göstergeleri: bülten metinlerinden derlenmiş küçük tablo (tuik_yuksekogretim_istihdam.csv;
    veri portalı tabloları anahtarsız indirilemediği için indirme adımı bu dosyaya dokunmaz)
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
HAM = KOK / "veriler" / "ham" / "beceri_uyum"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-23")
CIKTI = KOK / "veriler" / f"beceri-uyum-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Eğitim-iş uyumu"

ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ES_SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
OECD = "https://sdmx.oecd.org/public/rest/data/OECD.EDU.IMEP,DSD_EAG_LSO_EA@DF_LSO_{},/{}?{}format=csv"
OECD_SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_EAG_LSO_EA%40DF_LSO_{}&df[ag]=OECD.EDU.IMEP"
ILO = "https://rplumber.ilo.org/data/indicator/?id={}&ref_area={}&format=.csv"
ILO_SAYFA = "https://ilostat.ilo.org/data/"

GEO = ["TR", "PL", "RO", "HU", "DE", "ES", "IT", "EL", "CZ", "BG", "EU27_2020"]
# Yeni mezun istihdamında TR'nin AB içindeki yerini sınamak için: öteki AB üyeleri ve Kuzey Makedonya
EK_GEO = ["BE", "DK", "EE", "IE", "FR", "HR", "CY", "LV", "LT", "LU", "MT", "NL", "AT", "PT", "SI", "SK", "FI", "SE", "MK"]
UC = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "DEU": "DE", "ESP": "ES", "ITA": "IT", "GRC": "GR", "CZE": "CZ",
      "BGR": "BG", "MEX": "MX", "BRA": "BR", "OECD": "OECD"}
BOLGE = {"EU27_2020": "AB-27", "EL": "GR", **UC}

CINS = {"T": "toplam", "M": "erkek", "F": "kadın", "_T": "toplam", "SEX_T": "toplam", "SEX_M": "erkek", "SEX_F": "kadın"}
EGT = {"TOTAL": "tüm eğitim düzeyleri", "ED0-2": "en fazla ortaokul", "ED3-8": "lise ve üstü", "ED3_4": "lise dengi",
       "ED34_44": "genel lise", "ED35_45": "meslek lisesi", "ED5-8": "yükseköğretim", "ED5": "önlisans", "ED6": "lisans",
       "ED7": "yüksek lisans", "ED8": "doktora", "ED35": "meslek lisesi"}
SURE = {"TOTAL": "mezuniyetten beri süre: tümü", "Y1-3": "mezuniyetten 1-3 yıl sonra", "Y_GT5": "mezuniyetten 5 yıldan çok sonra"}
ALAN = {"TOTAL": "tüm alanlar", "F00": "genel programlar", "F01": "eğitim (öğretmenlik)", "F02": "sanat ve beşerî bilimler",
        "F03": "sosyal bilimler, gazetecilik", "F04": "işletme, yönetim, hukuk", "F05": "doğa bilimleri, matematik, istatistik",
        "F06": "bilişim", "F07": "mühendislik, imalat, inşaat", "F08": "tarım, ormancılık, veterinerlik", "F09": "sağlık ve refah",
        "F10": "hizmetler", "F05T07": "fen, bilişim, mühendislik (STEM)"}
DAR = {"F061": "bilişim ve iletişim teknolojileri", "F068": "bilişim içeren disiplinlerarası programlar",
       "F048": "işletme ve hukuk içeren disiplinlerarası programlar", "F091": "sağlık", "F092": "refah (sosyal hizmet)",
       "F0922": "çocuk bakımı ve gençlik hizmetleri", "F0112": "okul öncesi öğretmenliği"}
MESLEK = {"TOTAL": "tüm meslekler", "OC1": "yöneticiler", "OC2": "profesyoneller", "OC3": "teknisyenler", "OC4": "büro çalışanları",
          "OC5": "hizmet ve satış", "OC6": "nitelikli tarım", "OC7": "zanaatkârlar", "OC8": "makine operatörleri",
          "OC9": "nitelik gerektirmeyen işler", "OC21": "fen ve mühendislik profesyonelleri", "OC22": "sağlık profesyonelleri",
          "OC23": "öğretmenler", "OC24": "işletme ve yönetim profesyonelleri", "OC25": "bilişim profesyonelleri",
          "OC26": "hukuk, sosyal ve kültür profesyonelleri", "OC35": "bilişim teknisyenleri"}
NACE = {"TOTAL": "tüm sektörler", "A": "tarım", "B": "madencilik", "C": "imalat", "D": "elektrik, gaz", "E": "su, atık", "F": "inşaat",
        "G": "ticaret", "H": "ulaştırma", "I": "konaklama, yiyecek", "J": "bilgi ve iletişim", "K": "finans", "L": "gayrimenkul",
        "M": "mesleki, bilimsel hizmetler", "N": "idari ve destek hizmetleri", "O": "kamu yönetimi", "P": "eğitim", "Q": "sağlık",
        "R": "kültür, eğlence", "S": "diğer hizmetler"}
EGT_TUR = {"FE_NFE": "her tür eğitim", "FE": "örgün", "NFE": "yaygın", "NFE_JB": "işle ilgili yaygın eğitim",
           "NFE_JB_ES": "işverenin desteklediği işle ilgili yaygın eğitim", "NFE_JB_NES": "işverenin desteklemediği işle ilgili yaygın eğitim",
           "NFE_NJB": "işle ilgili olmayan yaygın eğitim"}
OLCEK = {"GE10": "10+ çalışan", "10-49": "10-49 çalışan", "50-249": "50-249 çalışan", "GE250": "250+ çalışan"}
UYUM = {"ED_MATCH": "işin gerektirdiği düzeyde", "ED_HGR": "işin gerektirdiğinden yüksek", "ED_LWR": "işin gerektirdiğinden düşük",
        "SKIL_MATCH": "beceri işe uygun", "SKIL_HGR": "beceri işin gerektirdiğinden yüksek", "SKIL_LWR": "beceri işin gerektirdiğinden düşük",
        "VH_H": "alan uyumu yüksek", "MOD_LOW": "alan uyumu orta ya da düşük", "NMATCH": "alan uyumu yok"}
NEDEN = {"DST": "uzaklık", "COST": "maliyet", "FAM": "aile sorumlulukları", "PER_OTH": "diğer kişisel nedenler",
         "HLTH_AGE": "sağlık ya da yaş", "EDUC_TNG_NSUI": "uygun eğitim bulunmaması", "LSUPP_EMPL_PUB": "işveren ya da kamu desteği yok",
         "SKD": "zaman çizelgesi", "CO_BKD_OUT": "eğitimin iptali ya da dolması", "REG_TF": "ön koşullar", "OTH": "diğer"}
SAGLAYAN = {"FEI": "örgün eğitim kurumları", "NFEI": "yaygın eğitim kurumları", "EMPL": "işverenler", "IND": "bireyler",
            "PUB_PRV_OTH": "diğer kamu ve özel kurumlar"}


def yas(k):
    return {"Y_GE15": "15+ yaş", "TOTAL": "tüm yaşlar"}.get(k, k.replace("Y", "", 1).replace("T", "-") + " yaş")


U = ("T", "M", "F")
TF = ("T", "F")
OKU3 = ("ED0-2", "ED3_4", "ED5-8")
OKU5 = OKU3 + ("ED34_44", "ED35_45")
YIL = 2014   # AB-27'de başlangıç
YIL_D = 2019  # diğer karşılaştırma ülkelerinde başlangıç (satır sayısını sınırlamak için; öncesi ham dosyada)
# Tablo tanımı: dosya -> (tablo, ortak süzgeç, TR'ye özel süzgeç, diğer bölgelere özel süzgeç, ad kalıbı, birim, TR ilk yıl, diğer ilk yıl)
# Süzgeçte bir boyut verilmezse o boyutta tek değer kaldığı denetlenir. None: diğer bölgeler alınmaz.
T = {
    "lfsa_ergaed": ("lfsa_ergaed", {"unit": ["PC"]}, {"isced11": OKU5, "age": ["Y25-29", "Y25-64", "Y55-64"], "sex": U},
                    {"isced11": OKU3, "age": ["Y25-64"], "sex": TF},
                    lambda r: f"İstihdam oranı: {EGT[r.isced11]}, {yas(r.age)}, {CINS[r.sex]}", "%", 2006, YIL),
    "lfsa_urgaed": ("lfsa_urgaed", {"unit": ["PC"]}, {"isced11": OKU5, "age": ["Y25-29", "Y25-64", "Y55-64"], "sex": U},
                    {"isced11": OKU3, "age": ["Y25-64"], "sex": ["T"]},
                    lambda r: f"İşsizlik oranı: {EGT[r.isced11]}, {yas(r.age)}, {CINS[r.sex]}", "%", 2006, YIL),
    "lfsq_ergaed": ("lfsq_ergaed", {"unit": ["PC"]}, {"isced11": OKU3, "age": ["Y25-64"], "sex": U}, None,
                    lambda r: f"İstihdam oranı, çeyreklik (arındırılmamış): {EGT[r.isced11]}, {yas(r.age)}, {CINS[r.sex]}", "%", 2021, None),
    "lfsq_urgaed": ("lfsq_urgaed", {"unit": ["PC"]}, {"isced11": OKU3, "age": ["Y25-64"], "sex": U}, None,
                    lambda r: f"İşsizlik oranı, çeyreklik (arındırılmamış): {EGT[r.isced11]}, {yas(r.age)}, {CINS[r.sex]}", "%", 2021, None),
    "edat_lfse_24": ("edat_lfse_24", {"unit": ["PC"], "age": ["Y20-34"]},
                     {"isced11": ("ED0-2",) + OKU5[1:], "duration": ["Y1-3", "Y_GT5"], "sex": U},
                     {"isced11": ["ED35_45", "ED5-8"], "duration": ["Y1-3"], "sex": TF},
                     lambda r: f"Eğitimde olmayan gençlerin istihdam oranı: {EGT[r.isced11]}, {SURE[r.duration]}, {yas(r.age)}, {CINS[r.sex]}",
                     "%", 2006, YIL),
    "edat_lfse_24_hep": ("edat_lfse_24", {"unit": ["PC"], "age": ["Y20-34"], "isced11": ["ED5-8"], "duration": ["Y1-3"], "sex": ["T"]}, {}, None,
                         lambda r: f"Eğitimde olmayan gençlerin istihdam oranı: {EGT[r.isced11]}, {SURE[r.duration]}, {yas(r.age)}, {CINS[r.sex]}",
                         "%", YIL_D, None),
    "edat_lfse_25": ("edat_lfse_25", {"unit": ["PC"], "age": ["Y20-34"], "duration": ["Y1-3"]},
                     {"isced11": OKU5[1:], "sex": U}, {"isced11": ["ED3_4", "ED35_45", "ED5-8"], "sex": ["T"]},
                     lambda r: f"Eğitimde olmayan gençlerin işsizlik oranı: {EGT[r.isced11]}, {SURE[r.duration]}, {yas(r.age)}, {CINS[r.sex]}",
                     "%", 2006, YIL),
    "edat_lfse_20": ("edat_lfse_20", {"unit": ["PC"], "training": ["NO_FE_NO_NFE"], "wstatus": ["UNE", "INAC", "WANT", "NWANT"]},
                     {"age": ["Y15-29", "Y25-34"], "sex": U}, None,
                     lambda r: f"Ne eğitimde ne işte olan gençler, alt grup: {dict(UNE='işsiz', INAC='işgücü dışında', WANT='çalışmak isteyen', NWANT='çalışmak istemeyen')[r.wstatus]}, {yas(r.age)}, {CINS[r.sex]}",
                     "% (yaş grubu nüfusu)", 2014, None),
    "edat_lfse_21": ("edat_lfse_21", {"unit": ["PC"], "training": ["NO_FE_NO_NFE"], "wstatus": ["NEMP"]},
                     {"isced11": ("TOTAL",) + OKU5, "age": ["Y15-29", "Y25-34"], "sex": U},
                     {"isced11": ("TOTAL", "ED5-8"), "age": ["Y25-34"], "sex": TF},
                     lambda r: f"Ne eğitimde ne işte olan gençler: {EGT[r.isced11]}, {yas(r.age)}, {CINS[r.sex]}", "%", 2006, YIL),
    "lfsa_eoqgan2": ("lfsa_eoqgan2", {"unit": ["PC"]}, {"nace_r2": ["TOTAL"], "age": ["Y20-64", "Y20-34", "Y25-34", "Y35-64"], "sex": U},
                     {"nace_r2": ["TOTAL"], "age": ["Y20-64", "Y20-34"], "sex": TF},
                     lambda r: f"Fazla eğitimlilik oranı (yükseköğretim mezunu çalışanlar): {yas(r.age)}, {CINS[r.sex]}",
                     "% (yükseköğretim mezunu çalışanlar)", 2008, YIL),
    "lfsa_eoqgan2_nace": ("lfsa_eoqgan2", {"unit": ["PC"], "age": ["Y20-64"], "sex": ["T"], "nace_r2": [n for n in NACE if n != "TOTAL"]},
                          {}, None, lambda r: f"Fazla eğitimlilik oranı, sektöre göre: {NACE[r.nace_r2]}, {yas(r.age)}, {CINS[r.sex]}",
                          "% (yükseköğretim mezunu çalışanlar)", 2014, None),
    "lfsa_egised": ("lfsa_egised", {"unit": ["THS_PER"], "age": ["Y20-64"], "isco08": ["TOTAL"] + [f"OC{i}" for i in range(1, 10)]},
                    {"isced11": ["ED5-8"], "sex": U}, {"isced11": ["ED5-8"], "sex": ["T"]},
                    lambda r: f"İstihdam: {EGT[r.isced11]}, {MESLEK[r.isco08]}, {yas(r.age)}, {CINS[r.sex]}", "bin kişi", 2014, 2024),
    "lfsa_egai2d": ("lfsa_egai2d", {"unit": ["THS_PER"], "age": ["Y_GE15"]},
                    {"isco08": ["TOTAL", "OC2", "OC21", "OC22", "OC23", "OC24", "OC25", "OC26", "OC35", "OC4"], "sex": U},
                    {"isco08": ["TOTAL", "OC25", "OC35"], "sex": ["T"]},
                    lambda r: f"İstihdam, mesleğe göre: {MESLEK[r.isco08]}, {yas(r.age)}, {CINS[r.sex]}", "bin kişi", 2011, YIL),
    "trng_lfse_01": ("trng_lfse_01", {"unit": ["PC"]}, {"age": ["Y18-24", "Y25-34", "Y35-54", "Y55-64", "Y25-64"], "sex": U},
                     {"age": ["Y25-64"], "sex": U},
                     lambda r: f"Son dört haftada eğitime katılım: {yas(r.age)}, {CINS[r.sex]}", "%", 2006, YIL),
    "trng_lfse_02": ("trng_lfse_02", {"unit": ["PC"], "age": ["Y25-64"], "sex": ["T"], "wstatus": ["EMP", "UNE", "INAC"]}, {}, {},
                     lambda r: f"Son dört haftada eğitime katılım, işgücü durumuna göre: {dict(EMP='istihdamda', UNE='işsiz', INAC='işgücü dışında')[r.wstatus]}, {yas(r.age)}, {CINS[r.sex]}",
                     "%", 2006, 2021),
    "trng_lfse_03": ("trng_lfse_03", {"unit": ["PC"], "age": ["Y25-64"], "isced11": OKU3}, {"sex": U}, {"sex": ["T"]},
                     lambda r: f"Son dört haftada eğitime katılım, eğitim düzeyine göre: {EGT[r.isced11]}, {yas(r.age)}, {CINS[r.sex]}",
                     "%", 2006, YIL),
    "match_duzey": ("lfso_24match03", {"unit": ["PC"], "match_qj": ["ED_MATCH", "ED_HGR", "ED_LWR"], "age": ["Y15-34", "Y25-34"]},
                    {"isced11": ("TOTAL",) + OKU5, "duration": ["TOTAL", "Y1-3", "Y_GT5"], "sex": U},
                    {"isced11": ["TOTAL", "ED35_45", "ED5-8"], "duration": ["TOTAL"], "sex": U, "age": ["Y15-34"]},
                    lambda r: f"2024 gençler modülü, eğitim düzeyi {UYUM[r.match_qj]}: {EGT[r.isced11]}, {SURE[r.duration]}, {yas(r.age)}, {CINS[r.sex]}",
                    "% (eğitimde olmayan, işi olan ya da olmuş gençler)", 2024, 2024),
    "match_beceri": ("lfso_24match12", {"unit": ["PC"], "match_qj": ["SKIL_MATCH", "SKIL_HGR", "SKIL_LWR"], "age": ["Y15-34"],
                                        "duration": ["TOTAL"]},
                     {"isced11": ("TOTAL",) + OKU5, "sex": U}, {"isced11": ["TOTAL", "ED5-8"], "sex": ["T"]},
                     lambda r: f"2024 gençler modülü, {UYUM[r.match_qj]}: {EGT[r.isced11]}, {yas(r.age)}, {CINS[r.sex]}",
                     "% (eğitimde olmayan, işi olan ya da olmuş gençler)", 2024, 2024),
    "match_alan": ("lfso_24match06", {"unit": ["PC"], "lev_match": ["VH_H", "MOD_LOW", "NMATCH"], "age": ["Y15-34"]},
                   {"isced11": ["ED5-8", "ED35_45"], "sex": U, "iscedf13": [a for a in ALAN if a != "F05T07"]},
                   {"isced11": ["ED5-8"], "sex": ["T"], "iscedf13": [a for a in ALAN if a != "F05T07"]},
                   lambda r: f"2024 gençler modülü, {UYUM[r.lev_match]}: {EGT[r.isced11]}, {ALAN[r.iscedf13]}, {yas(r.age)}, {CINS[r.sex]}",
                   "% (işi olan ya da olmuş gençler)", 2024, 2024),
    "match_alan_meslek": ("lfso_24match07", {"unit": ["PC"], "lev_match": ["VH_H", "MOD_LOW", "NMATCH"], "age": ["Y15-34"],
                                             "isced11": ["ED5-8"], "isco08": [f"OC{i}" for i in range(1, 10)], "sex": ["T"]}, {}, None,
                          lambda r: f"2024 gençler modülü, mesleğe göre {UYUM[r.lev_match]}: {EGT[r.isced11]}, {MESLEK[r.isco08]}, {yas(r.age)}, {CINS[r.sex]}",
                          "% (işi olan ya da olmuş gençler)", 2024, None),
    "grad02": ("educ_uoe_grad02", {"unit": ["NR"], "iscedf13": [a for a in ALAN if a not in ("F00", "F05T07")], "sex": U},
               {"isced11": ["ED5-8", "ED6"]}, None,
               lambda r: f"Mezun sayısı: {EGT[r.isced11]}, {ALAN[r.iscedf13]}, {CINS[r.sex]}", "kişi", 2014, None),
    "grad02_dar": ("educ_uoe_grad02", {"unit": ["NR"], "iscedf13": list(DAR), "sex": ["T"]}, {"isced11": ["ED5-8", "ED6"]}, None,
                   lambda r: f"Mezun sayısı, dar alan: {EGT[r.isced11]}, {DAR[r.iscedf13]} ({r.iscedf13})", "kişi", 2014, None),
    "grad02_ml": ("educ_uoe_grad02", {"unit": ["NR"], "iscedf13": [a for a in ALAN if a not in ("F00", "F05T07")], "sex": ["T"],
                                      "isced11": ["ED35"]}, {}, None,
                  lambda r: f"Mezun sayısı: {EGT[r.isced11]}, {ALAN[r.iscedf13]}, {CINS[r.sex]}", "kişi", 2014, None),
    "grad03": ("educ_uoe_grad03", {"unit": ["PC"], "isced11": ["ED5-8"], "sex": ["T"],
                                   "iscedf13": [a for a in ALAN if a not in ("F00", "F05T07", "TOTAL")]}, {}, {},
               lambda r: f"Mezunların alan dağılımı: {EGT[r.isced11]}, {ALAN[r.iscedf13]}, {CINS[r.sex]}", "% (mezunlar)", 2014, YIL),
    "aes_100": ("trng_aes_100", {"unit": ["PC"], "age": ["Y25-64"], "sex": U}, {"training": ["FE_NFE", "FE", "NFE"]}, {"training": ["FE_NFE", "NFE"]},
                lambda r: f"Son 12 ayda eğitime katılım ({EGT_TUR[r.training]}): {yas(r.age)}, {CINS[r.sex]}", "%", 2007, 2016),
    "aes_101": ("trng_aes_101", {"unit": ["PC"], "age": ["Y25-34", "Y35-44", "Y45-54", "Y55-64"], "training": ["FE_NFE", "NFE"]}, {}, {},
                lambda r: f"Son 12 ayda eğitime katılım, yaşa göre ({EGT_TUR[r.training]}): {yas(r.age)}, toplam", "%", 2007, 2016),
    "aes_102": ("trng_aes_102", {"unit": ["PC"], "age": ["Y25-64"], "isced11": OKU3, "training": ["FE_NFE", "NFE"]}, {}, {},
                lambda r: f"Son 12 ayda eğitime katılım, eğitim düzeyine göre ({EGT_TUR[r.training]}): {EGT[r.isced11]}, {yas(r.age)}, toplam",
                "%", 2007, 2016),
    "aes_120": ("trng_aes_120", {"unit": ["PC"], "age": ["Y25-64"], "sex": U, "training": ["NFE_JB", "NFE_JB_ES", "NFE_JB_NES"]}, {}, {},
                lambda r: f"Son 12 ayda katılım, {EGT_TUR[r.training]}: {yas(r.age)}, {CINS[r.sex]}", "%", 2007, 2016),
    "aes_122": ("trng_aes_122", {"unit": ["PC"], "age": ["Y25-64"], "isced11": OKU3, "training": ["NFE_JB", "NFE_JB_ES"]}, {}, {},
                lambda r: f"Son 12 ayda katılım, {EGT_TUR[r.training]}, eğitim düzeyine göre: {EGT[r.isced11]}, {yas(r.age)}, toplam",
                "%", 2007, 2016),
    "aes_123": ("trng_aes_123", {"unit": ["PC"], "age": ["Y25-64"], "wstatus": ["EMP"], "training": ["NFE_JB", "NFE_JB_ES"]}, {}, {},
                lambda r: f"Son 12 ayda katılım, {EGT_TUR[r.training]}, istihdamdakiler: {yas(r.age)}, toplam", "% (istihdamdakiler)", 2007, 2016),
    "aes_151": ("trng_aes_151", {"unit": ["HR"], "age": ["Y25-64"], "sex": ["T"], "training": ["FE_NFE", "NFE"]}, {}, {},
                lambda r: f"Katılımcı başına ortalama eğitim süresi ({EGT_TUR[r.training]}): {yas(r.age)}, {CINS[r.sex]}", "saat", 2007, 2016),
    "aes_170": ("trng_aes_170", {"unit": ["PC"], "age": ["Y25-64"], "training": ["NFE"], "tngprov": list(SAGLAYAN)}, {}, {},
                lambda r: f"Yaygın eğitim etkinliklerinin sağlayıcısı: {SAGLAYAN[r.tngprov]}, {yas(r.age)}", "% (etkinlikler)", 2007, 2016),
    "aes_175": ("trng_aes_175", {"unit": ["PC"], "age": ["Y25-64"], "particip": ["PT_W", "PT_NW", "NPT_W", "NPT_NW"]}, {}, {},
                lambda r: "Eğitime katılım ve istek: " + dict(PT_W="katıldı, daha fazlasını istiyor", PT_NW="katıldı, daha fazlasını istemiyor",
                                                             NPT_W="katılmadı, istiyor", NPT_NW="katılmadı, istemiyor")[r.particip]
                + f", {yas(r.age)}", "%", 2016, 2016),
    "aes_179": ("trng_aes_179", {"unit": ["PC"], "age": ["Y25-64"], "reason": list(NEDEN)}, {"sex": U}, {"sex": ["T"]},
                lambda r: f"Eğitim isteyip katılmayanlarda ana engel: {NEDEN[r.reason]}, {yas(r.age)}, {CINS[r.sex]}",
                "% (isteyip katılmayanlar)", 2016, 2016),
    "ses_medyan": ("earn_ses_pub2i", {"unit": ["NAC"], "sizeclas": ["GE10"], "isced11": ("TOTAL",) + OKU3}, {}, {},
                   lambda r: f"Medyan saatlik brüt kazanç, 10+ çalışanlı işletmeler: {EGT[r.isced11]}", "ulusal para/saat", 2006, 2006),
    "ses18_16": ("earn_ses18_16", {"unit": ["NAC"], "indic_se": ["ERN"], "sizeclas": ["GE10"], "nace_r2": ["B-S_X_O"],
                                   "isced11": ("TOTAL",) + OKU3, "sex": U}, {}, {},
                 lambda r: f"Ortalama saatlik brüt kazanç, 10+ çalışanlı işletmeler: {EGT[r.isced11]}, {CINS[r.sex]}", "ulusal para/saat",
                 2018, 2018),
    "isoc_itspt": ("isoc_sks_itspt", {"unit": ["THS_PER", "PC_EMP"]}, {}, {}, lambda r: f"Bilişim uzmanı istihdamı: {'bin kişi' if r.unit == 'THS_PER' else 'toplam istihdamdaki pay'}",
                   None, 2011, YIL),
    "isoc_itspa": ("isoc_sks_itspa", {"age": ["Y15-34", "Y35-74"]}, {"unit": ["THS_PER", "PC"]}, {"unit": ["PC"]},
                   lambda r: f"Bilişim uzmanı istihdamı, yaşa göre: {yas(r.age)}, {'bin kişi' if r.unit == 'THS_PER' else 'pay'}", None, 2011, YIL),
    "isoc_itsps": ("isoc_sks_itsps", {"sex": ["M", "F"]}, {"unit": ["THS_PER", "PC"]}, {"unit": ["PC"]},
                   lambda r: f"Bilişim uzmanı istihdamı, cinsiyete göre: {CINS[r.sex]}, {'bin kişi' if r.unit == 'THS_PER' else 'pay'}", None, 2011, YIL),
    "isoc_itspe": ("isoc_sks_itspe", {"isced11": ["ED0-4", "ED5-8"]}, {"unit": ["THS_PER", "PC"]}, {"unit": ["PC"]},
                   lambda r: f"Bilişim uzmanı istihdamı, eğitime göre: {'yükseköğretim' if r.isced11 == 'ED5-8' else 'lise ve altı'}, {'bin kişi' if r.unit == 'THS_PER' else 'pay'}",
                   None, 2011, YIL),
    "isoc_itemp": ("isoc_ski_itemp", {"unit": ["THS"], "wstatus": ["ACT", "EMP", "UNE"]}, {}, {},
                   lambda r: f"Bilişim eğitimi almış kişiler (lise ve üstü): {dict(ACT='işgücü', EMP='istihdam', UNE='işsiz')[r.wstatus]}", "bin kişi", 2009, YIL),
    "isoc_itage": ("isoc_ski_itage", {"unit": ["THS"], "age": ["Y15-34", "Y35-74"]}, {}, {},
                   lambda r: f"Bilişim eğitimi almış istihdamdakiler: {yas(r.age)}", "bin kişi", 2009, YIL),
    "isoc_itedu": ("isoc_ski_itedu", {"unit": ["THS"], "isced11": ["ED3_4", "ED5-8"]}, {}, {},
                   lambda r: f"Bilişim eğitimi almış istihdamdakiler: {EGT[r.isced11]}", "bin kişi", 2009, YIL),
    "isoc_itts": ("isoc_ske_itts", {"unit": ["PC_ENT"], "nace_r2": ["C10-S951_X_K"], "indic_is": ["E_ITT2", "E_ITUST2", "E_ITSPT2"]},
                  {"size_emp": list(OLCEK)}, {"size_emp": ["GE10", "GE250"]},
                  lambda r: f"Çalışanına bilişim eğitimi veren işletmeler ({dict(E_ITT2='herhangi bir çalışan', E_ITUST2='bilişim uzmanı olmayanlara', E_ITSPT2='bilişim uzmanlarına')[r.indic_is]}, NACE Rev. 2): {OLCEK[r.size_emp]}",
                  "% (işletmeler)", 2012, 2018),
    "isoc_devs": ("isoc_e_sp_devs", {"unit": ["PC_ENT"], "pers_cat": ["PER", "EMP_OTH", "ICTSP"]}, {"sizeclas": list(OLCEK)}, {"sizeclas": ["GE10", "GE250"]},
                  lambda r: f"Çalışanına bilişim eğitimi veren işletmeler ({dict(PER='herhangi bir çalışan', EMP_OTH='bilişim uzmanı olmayanlara', ICTSP='bilişim uzmanlarına')[r.pers_cat]}, NACE Rev. 2.1): {OLCEK[r.sizeclas]}",
                  "% (işletmeler)", 2022, 2022),
    "isoc_rcs": ("isoc_e_sp_rcs", {"unit": ["PC_ENT"], "emp_act": ["RECR_ICTSP", "HFVAC_ICTSP"]}, {"sizeclas": list(OLCEK)}, {"sizeclas": ["GE10", "GE250"]},
                 lambda r: f"{dict(RECR_ICTSP='Bilişim uzmanı alan ya da almaya çalışan', HFVAC_ICTSP='Bilişim uzmanı açığını doldurmakta zorlanan')[r.emp_act]} işletmeler (NACE Rev. 2.1): {OLCEK[r.sizeclas]}",
                 "% (işletmeler)", 2022, 2022),
    "isoc_difs": ("isoc_e_sp_difs", {"unit": ["PC_ENT_ITSPRCR2"], "sizeclas": ["GE10"], "barrier": ["LAPPL", "LICTQLF", "LWE", "EXPCLC_TH"]}, {}, {},
                  lambda r: f"Bilişim uzmanı alımında güçlük (NACE Rev. 2.1): {dict(LAPPL='başvuru azlığı', LICTQLF='bilişim niteliği eksik', LWE='deneyim eksik', EXPCLC_TH='ücret beklentisi yüksek')[r.barrier]}, 10+ çalışan",
                  "% (bilişim uzmanı alan ya da almaya çalışan işletmeler)", 2022, 2022),
}
BIRIM2 = {"THS_PER": "bin kişi", "PC_EMP": "% (toplam istihdam)", "PC": "% (bilişim uzmanları)"}
CEYREK = {"lfsq_ergaed", "lfsq_urgaed"}
UOE = {"grad02", "grad02_dar", "grad02_ml", "grad03"}


def es_url(ad):
    veri, ortak, tr, dig, *_, y_tr, y_d = T[ad]
    s = {}
    for sz in (ortak, tr, dig or {}):
        for b, v in sz.items():
            s.setdefault(b, [])
            s[b] += [x for x in v if x not in s[b]]
    q = [f"geo={g}" for g in (GEO if dig is not None else ["TR"])] + [f"{b}={x}" for b, v in s.items() for x in v]
    ilk = min(y for y in (y_tr, y_d) if y)
    if ad == "edat_lfse_24_hep":
        q = q[1:]  # geo süzgeci yok: kaynaktaki bütün ülkeler
    return ES + veri + "?" + "&".join(q) + f"&sinceTimePeriod={ilk}" + ("-Q1" if ad in CEYREK else "")


OA = "+".join(UC)
N11 = "." * 11
ISLER = {f"es_{a}.json": es_url(a) for a in T}
ISLER.update({
    "oecd_goreli_kazanc.csv": OECD.format("EARN_REL_UPPER", f"{OA}._T+F+M.Y25T64+Y25T34+Y55T64.ISCED11A_0T2+ISCED11A_5T8{N11}_T..", "startPeriod=2012&"),
    "oecd_goreli_kazanc_tr_tamzaman.csv": OECD.format("EARN_REL_UPPER", f"TUR._T+F+M.Y25T64+Y25T34+Y55T64.ISCED11A_0T2+ISCED11A_5T8{N11}FT..", "startPeriod=2012&"),
    "oecd_cinsiyet_kazanc.csv": OECD.format("EARN_REL_MALE", f"{OA}.F.Y25T64+Y25T34.ISCED11A_0T2+ISCED11A_3_4+ISCED11A_5T8{N11}_T..", "startPeriod=2012&"),
    "oecd_kazanc_dagilimi.csv": OECD.format("EARN_DISTR_MEDIAN", f"TUR+OECD._T+F+M.Y25T64.ISCED11A_0T2+ISCED11A_3_4+ISCED11A_5T8{N11}_T..", "startPeriod=2013&"),
    "oecd_alan_istihdam.csv": OECD.format("NEAC_EMP_FIELD", f"{OA}._T+F+M.Y25T64.ISCED11A_5T8{'.' * 10}OBS...", ""),
    "oecd_alan_issizlik.csv": OECD.format("NEAC_UNEMP_FIELD", f"{OA}._T+F+M.Y25T64.ISCED11A_5T8{'.' * 10}OBS...", ""),
    "oecd_alan_dagilim.csv": OECD.format("NEAC_DISTR_EA_FIELD", f"{OA}._T+F+M.Y25T64.ISCED11A_5T8{'.' * 10}OBS...", ""),
    "ilo_uyumsuzluk.csv": ILO.format("EMP_TEMP_SEX_SKN_EDU_NB_A", "+".join(u for u in UC if u != "OECD")) + "&timefrom=2014",
    "ilo_kazanc_ortalama.csv": ILO.format("EAR_EMTA_SEX_EDU_NB_A", "TUR"),
    "ilo_kazanc_medyan.csv": ILO.format("EAR_EMTM_SEX_EDU_NB_A", "TUR"),
    "ilo_kayitdisi.csv": ILO.format("EMP_NIFL_SEX_EDU_RT_A", "TUR"),
})
BAYRAK = {"b": "seri kırılması", "p": "geçici", "e": "tahmin", "i": "kurum tahmini", "d": "tanım farklı", "u": "düşük güvenilirlik",
          "s": "Eurostat tahmini", "r": "revize"}
DURUM3 = {"A": "", "B": "seri kırılması", "E": "tahmin", "P": "geçici", "I": "kurum tahmini", "U": "düşük güvenilirlik",
          "W": "başka kategoriyi de içerir", "D": "tanım farklı"}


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
                                       + "\n".join(f"{a}: {u}" for a, u in ISLER.items())
                                       + "\ntuik_yuksekogretim_istihdam.csv: TÜİK Yükseköğretim İstihdam Göstergeleri 2023, 2024, 2025 bülten metinleri; "
                                       + "okunan adres her satırda, 23.12.2026'da derlendi\n", encoding="utf-8")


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
        t.update(value=v, flag=f, bolge=BOLGE.get(t["geo"], t["geo"]))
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


def eurostat():
    for ad, (veri, ortak, tr, dig, kalip, birim, y_tr, y_d) in T.items():
        d = oku(f"es_{ad}.json")
        boyut = [c for c in d.columns if c not in ("value", "flag", "bolge", "geo", "time", "freq")]
        for r in d.itertuples():
            if ad == "edat_lfse_24_hep" and (r.geo in GEO or r.geo not in EK_GEO):
                continue  # ana ülkeler edat_lfse_24 dosyasından gelir
            ozel, ilk = (tr, y_tr) if r.geo == "TR" or ad == "edat_lfse_24_hep" else (dig, y_d)
            if r.geo not in ("TR", "EU27_2020") and ilk == YIL:
                ilk = YIL_D
            if int(r.time[:4]) < ilk or any(getattr(r, b) not in v for b, v in ozel.items()):
                continue
            src = "Eurostat" + (" (TR verisi TÜİK)" if r.geo == "TR" and ad not in UOE else "")
            if ad in UOE:
                src = "Eurostat (UNESCO-OECD-Eurostat ortak derlemesi)"
            ekle(kalip(r), r.bolge, r.time, r.value, birim or BIRIM2[r.unit], durum(r.flag), src, ES_SAYFA.format(veri),
                 f"{veri}; " + "/".join(str(getattr(r, b)) for b in boyut))
    # türetilenler
    t = oku("es_isoc_itemp.json").pivot(index=["bolge", "time"], columns="wstatus", values=["value", "flag"])
    for (b, y), r in t.iterrows():
        if int(y) < (2009 if b == "TR" else YIL) or pd.isna(r[("value", "UNE")]) or pd.isna(r[("value", "ACT")]):
            continue
        ekle("Bilişim eğitimi almış kişiler (lise ve üstü): işsizlik oranı", b, y, 100 * r[("value", "UNE")] / r[("value", "ACT")], "%",
             durum(r[("flag", "UNE")], r[("flag", "ACT")], turet=True), "Eurostat" + (" (TR verisi TÜİK)" if b == "TR" else ""),
             ES_SAYFA.format("isoc_ski_itemp"), "isoc_ski_itemp; UNE/ACT, 15-74 yaş")
    t = oku("es_ses_medyan.json").pivot(index=["bolge", "time"], columns="isced11", values=["value", "flag"])
    for (b, y), r in t.iterrows():
        for pay in ("ED5-8", "ED0-2"):
            if pd.notna(r[("value", pay)]) and pd.notna(r[("value", "ED3_4")]):
                ekle(f"Medyan saatlik kazanç oranı (lise dengi = 100), 10+ çalışanlı işletmeler: {EGT[pay]}", b, y,
                     100 * r[("value", pay)] / r[("value", "ED3_4")], "endeks (lise dengi = 100)",
                     durum(r[("flag", pay)], r[("flag", "ED3_4")], turet=True), "Eurostat" + (" (TR verisi TÜİK)" if b == "TR" else ""),
                     ES_SAYFA.format("earn_ses_pub2i"), f"earn_ses_pub2i; {pay}/ED3_4, brüt saatlik")


def oecd():
    ED = {"ISCED11A_0T2": "lise altı", "ISCED11A_3_4": "lise dengi", "ISCED11A_5T8": "yükseköğretim"}
    ATLA = ["O", "M", "L", "Q", "H", "K", "N"]

    def oku3(ad):
        d = pd.read_csv(HAM / ad)
        d = d[d.OBS_VALUE.notna() & ~d.OBS_STATUS.isin(ATLA) & d.REF_AREA.isin(UC)]
        assert (d.CONF_STATUS.fillna("F").isin(["F"])).all(), ad
        return d

    def yaz(r, ind, birim, tablo, note):
        b = BOLGE[r.REF_AREA]
        ekle(ind, b, r.TIME_PERIOD, r.OBS_VALUE, birim, durum(r.OBS_STATUS, sozluk=DURUM3),
             "OECD Education at a Glance" + (" (TR verisi TÜİK)" if b == "TR" else ""), OECD_SAYFA.format(tablo),
             f"OECD DF_LSO_{tablo}; {note}")
    for ad, ek in (("oecd_goreli_kazanc.csv", ""), ("oecd_goreli_kazanc_tr_tamzaman.csv", ", tam yıl tam zamanlı")):
        for r in oku3(ad).itertuples():
            if r.REF_AREA != "TUR" and (r.AGE == "Y55T64" or r.SEX != "_T" or (r.REF_AREA != "OECD" and r.TIME_PERIOD < 2018)):
                continue
            yaz(r, f"Göreli kazanç (lise mezunu = 100){ek}: {ED[r.ATTAINMENT_LEV]}, {yas(r.AGE)}, {CINS[r.SEX]}", "endeks (lise mezunu = 100)",
                "EARN_REL_UPPER", f"{r.ATTAINMENT_LEV}/{r.AGE}/{r.SEX}/{r.WORK_TIME_ARNGMNT}")
    for r in oku3("oecd_cinsiyet_kazanc.csv").itertuples():
        if r.REF_AREA not in ("TUR", "OECD") and r.TIME_PERIOD < 2018:
            continue
        yaz(r, f"Kadınların kazancı (aynı eğitimdeki erkek = 100): {ED[r.ATTAINMENT_LEV]}, {yas(r.AGE)}", "endeks (erkek = 100)", "EARN_REL_MALE",
            f"{r.ATTAINMENT_LEV}/{r.AGE}/F/{r.WORK_TIME_ARNGMNT}")
    KZ = {"MILE_50": "medyanın yarısı ya da altı", "MIGT_50_LE100": "medyanın yarısı ile medyan arası", "MIGT_100": "medyanın üstü"}
    for r in oku3("oecd_kazanc_dagilimi.csv").itertuples():
        if r.INCOME in KZ and (r.REF_AREA == "TUR" or r.SEX == "_T"):
            yaz(r, f"Kazanç dağılımı, {KZ[r.INCOME]}: {ED[r.ATTAINMENT_LEV]}, {yas(r.AGE)}, {CINS[r.SEX]}", "% (kazancı olanlar)",
                "EARN_DISTR_MEDIAN", f"{r.INCOME}/{r.ATTAINMENT_LEV}/{r.AGE}/{r.SEX}")
    for ad, tablo, isim, birim in (("oecd_alan_istihdam.csv", "NEAC_EMP_FIELD", "Alana göre istihdam oranı", "%"),
                                   ("oecd_alan_issizlik.csv", "NEAC_UNEMP_FIELD", "Alana göre işsizlik oranı", "%"),
                                   ("oecd_alan_dagilim.csv", "NEAC_DISTR_EA_FIELD", "Yetişkin yükseköğretimlilerin alan dağılımı", "%")):
        for r in oku3(ad).itertuples():
            if r.EDUCATION_FIELD not in ALAN or r.EDUCATION_FIELD in ("TOTAL", "F00") or (r.REF_AREA != "TUR" and r.SEX != "_T"):
                continue
            yaz(r, f"{isim}: yükseköğretim, {ALAN[r.EDUCATION_FIELD]}, {yas(r.AGE)}, {CINS[r.SEX]}", birim, tablo,
                f"{r.EDUCATION_FIELD}/ISCED11A_5T8/{r.AGE}/{r.SEX}")


def ilostat():
    ED = {"EDU_AGGREGATE_TOTAL": "tüm eğitim düzeyleri", "EDU_AGGREGATE_LTB": "ilkokul altı", "EDU_AGGREGATE_BAS": "temel eğitim",
          "EDU_AGGREGATE_INT": "lise dengi", "EDU_AGGREGATE_ADV": "yükseköğretim"}  # lisans ve yüksek lisans satırları toplamla tutarsız, alınmadı

    def oku3(ad):
        d = pd.read_csv(HAM / ad)
        d = d[d.obs_value.notna()].copy()
        d["f"] = d.obs_status.where(d.obs_status.notna(), "A")
        return d

    def kaynak(b):
        return "ILOSTAT" + (" (TÜİK işgücü anketi)" if b == "TR" else "")
    d = oku3("ilo_uyumsuzluk.csv")
    k = ["ref_area", "sex", "classif2", "time"]
    ad = {"SKN_NORM_OVER": "fazla eğitimli", "SKN_NORM_UNDER": "eksik eğitimli", "SKN_NORM_MATCH": "uyumlu"}
    # aynı ülke-yılda birden çok anket varsa durdur
    assert not d.duplicated(k + ["classif1"]).any()
    top = d[d.classif1 == "SKN_NORM_TOTAL"].set_index(k)
    for r in d[d.classif1.isin(ad) & d.classif2.isin(list(ED)[:5])].itertuples():
        i = (r.ref_area, r.sex, r.classif2, r.time)
        if i not in top.index or r.sex not in CINS:
            continue
        if r.ref_area != "TUR" and (r.sex != "SEX_T" or r.time < YIL_D or r.classif2 not in ("EDU_AGGREGATE_TOTAL", "EDU_AGGREGATE_ADV")):
            continue
        t, b = top.loc[i], BOLGE[r.ref_area]
        ekle(f"Eğitim uyumsuzluğu (ILO normatif ölçü), {ad[r.classif1]} çalışanların payı: {ED[r.classif2]}, {CINS[r.sex]}", b, r.time,
             100 * r.obs_value / t.obs_value, "% (istihdam)", durum(r.f, t.f, sozluk=DURUM3, turet=True), kaynak(b), ILO_SAYFA,
             f"EMP_TEMP_SEX_SKN_EDU_NB_A; {r.classif1}/SKN_NORM_TOTAL, {r.classif2}; kaynak {r.source}")
    for ad, isim, kod in (("ilo_kazanc_ortalama.csv", "Ortalama", "EAR_EMTA_SEX_EDU_NB_A"), ("ilo_kazanc_medyan.csv", "Medyan", "EAR_EMTM_SEX_EDU_NB_A")):
        d = oku3(ad)
        assert not d.duplicated(["sex", "classif1", "time"]).any()
        s = d.set_index(["sex", "classif1", "time"])
        for r in d[d.classif1.isin(ED) & d.sex.isin(CINS if isim == "Ortalama" else ["SEX_T"])].itertuples():
            ekle(f"{isim} aylık kazanç, ücretliler, cari: {ED[r.classif1]}, {CINS[r.sex]}", "TR", r.time, r.obs_value, "TRY/ay",
                 durum(r.f, sozluk=DURUM3), kaynak("TR"), ILO_SAYFA, f"{kod}; {r.classif1}; kaynak {r.source}")
            i = (r.sex, "EDU_AGGREGATE_INT", r.time)
            if r.classif1 not in ("EDU_AGGREGATE_INT", "EDU_AGGREGATE_TOTAL") and i in s.index:
                ekle(f"{isim} aylık kazanç oranı (lise dengi = 100): {ED[r.classif1]}, {CINS[r.sex]}", "TR", r.time,
                     100 * r.obs_value / s.loc[i].obs_value, "endeks (lise dengi = 100)", durum(r.f, s.loc[i].f, sozluk=DURUM3, turet=True),
                     kaynak("TR"), ILO_SAYFA, f"{kod}; {r.classif1}/EDU_AGGREGATE_INT; kaynak {r.source}")
    for r in oku3("ilo_kayitdisi.csv").itertuples():
        if r.classif1 in list(ED)[:5] and r.time >= 2014:
            ekle(f"Kayıt dışı istihdam oranı, eğitime göre: {ED[r.classif1]}, {CINS[r.sex]}", "TR", r.time, r.obs_value, "%",
                 durum(r.f, sozluk=DURUM3), kaynak("TR"), ILO_SAYFA, f"EMP_NIFL_SEX_EDU_RT_A; {r.classif1}; kaynak {r.source}")


def tuik():
    OLCU = {"kio": ("Kayıtlı istihdam oranı", "% (mezunlar)"), "sure": ("Ortalama ilk iş bulma süresi", "ay"),
            "uyum": ("Kendi alanıyla uyumlu meslekte çalışma oranı (SGK 4/A ücretlileri)", "%")}
    AD = {"toplam": "tüm alanlar", "bilişim ve iletişim teknolojileri": "bilişim", "eğitim": "eğitim (öğretmenlik)",
          "iş, yönetim ve hukuk": "işletme, yönetim, hukuk", "mühendislik, imalat ve inşaat": "mühendislik, imalat, inşaat",
          "tarım, ormancılık, balıkçılık ve veterinerlik": "tarım, ormancılık, veterinerlik", "sağlık ve refah": "sağlık ve refah",
          "sosyal bilimler, gazetecilik ve enformasyon": "sosyal bilimler, gazetecilik", "hizmetler": "hizmetler",
          "doğa bilimleri, matematik ve istatistik": "doğa bilimleri, matematik, istatistik"}
    for r in pd.read_csv(HAM / "tuik_yuksekogretim_istihdam.csv").itertuples():
        ad, birim = OLCU[r.olcu]
        ekle(f"{ad}: {r.duzey} mezunları, {AD[r.alan]}", "TR", r.yil, r.deger, birim, "gerçekleşme", "TÜİK Yükseköğretim İstihdam Göstergeleri",
             r.okunan_adres, f"{r.bulten_yili} bülteni; bülten metninin yeniden yayımından okundu, idari kayıt")


def main():
    if "--isle" not in sys.argv:
        indir()
    eurostat()
    oecd()
    ilostat()
    tuik()
    df = pd.DataFrame(satir).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    assert tekrar == 0, f"{tekrar} tekrar satır: {df[df.duplicated(['indicator', 'region', 'period'], keep=False)].head(6).to_string()}"
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Eğitim-iş uyumu ve beceriler veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source"]).size().to_string())


if __name__ == "__main__":
    main()
