#!/usr/bin/env python3
"""Ar-Ge, patent, dijital beceri ve işletmelerin dijitalleşmesi veri paketi.

Kullanım: python analiz/arge_dijital_veri.py          (indir + işle)
          python analiz/arge_dijital_veri.py --isle   (yalnız veriler/ham/arge_dijital/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-23)
Çıktı: veriler/arge-dijital-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/arge_dijital/

Kaynaklar (hepsi kamuya açık):
  - Eurostat: rd_e_* ve rd_p_* (Ar-Ge harcaması, firma büyüklüğü, sektör, yoğunlaşma, personel), gba_nabsfin07 (Ar-Ge bütçesi),
    pat_ep_tot (Avrupa Patent Ofisi başvuruları), htec_* (yüksek teknoloji istihdamı ve Ar-Ge'si), inn_cis13/14_* (yenilik anketi),
    isoc_e_* (işletmelerde dijital araçlar), isoc_sk_dskl_i21, isoc_r_dskl_i, isoc_ai_iaiu, isoc_ai_iaiuxr (bireyler)
  - OECD: MSTI, DSD_PATENTS (uluslararası patent başvuruları), DSD_RDTAX (Ar-Ge vergi desteği), DSD_ICT_HH_IND (gelir grubuna göre
    dijital kullanım), DSD_SDBSBSC_ISIC4 (sektör katma değeri ve çalışan sayısı)
  - Dünya Bankası WDI: patent, marka, tasarım başvurusu, fikrî mülkiyet geliri ve gideri, yüksek teknoloji ihracatı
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
HAM = KOK / "veriler" / "ham" / "arge_dijital"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-23")
CIKTI = KOK / "veriler" / f"arge-dijital-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Ar-Ge ve dijitalleşme"

ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ES_SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
OECD = "https://sdmx.oecd.org/public/rest/data/"
OECD_SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]={}&df[ag]={}"
WB = "https://api.worldbank.org/v2/country/{}/indicator/{}?date=2000:2025&format=json&per_page=2000"
WB_SAYFA = "https://data.worldbank.org/indicator/{}"

BOLGE = {"EU27_2020": "AB-27", "EL": "GR", "TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "DEU": "DE", "ITA": "IT", "ESP": "ES",
         "CZE": "CZ", "GRC": "GR", "BGR": "BG", "MEX": "MX", "BRA": "BR", "EU27": "AB-27", "EUU": "AB-27", "OED": "OECD"}
GEO = ["TR", "PL", "RO", "HU", "DE", "ES", "IT", "EL", "CZ", "BG", "EU27_2020"]


def p(ad, *deger):
    return "".join(f"&{ad}={d}" for d in deger)


G = p("geo", *GEO)
GX = p("geo", *GEO[1:])
TA = p("geo", "TR", "EU27_2020")

SEKTOR = {"TOTAL": "tüm kesimler", "BES": "şirketler", "GOV": "kamu kurumları", "HES": "üniversiteler", "PNP": "kâr amacı gütmeyen kuruluşlar"}
FON = {"BES": "şirketler", "GOV": "kamu", "HES": "üniversiteler", "ROW": "yurt dışı", "PNP": "kâr amacı gütmeyen kuruluşlar"}
BOY = {"10-49": "10-49 çalışan", "50-249": "50-249 çalışan", "GE250": "250+ çalışan", "GE10": "10+ çalışan", "TOTAL": "10+ çalışan"}
ARGE_BOY = {"0-9": "0-9 çalışan", "10-49": "10-49 çalışan", "50-249": "50-249 çalışan", "250-499": "250-499 çalışan", "GE500": "500+ çalışan",
            "GE250": "250+ çalışan"}
NACE = {"A": "Tarım", "B": "Madencilik", "C": "İmalat", "C10-C12": "Gıda, içecek, tütün", "C13": "Tekstil", "C14": "Giyim", "C15": "Deri",
        "C16": "Ağaç ürünleri", "C17": "Kâğıt", "C18": "Basım", "C19": "Kok ve rafine petrol", "C20": "Kimya", "C21": "Eczacılık",
        "C22": "Kauçuk ve plastik", "C23": "Metal dışı mineral", "C24": "Ana metal", "C25": "Metal ürünleri", "C254": "Silah ve mühimmat (C254)",
        "C26": "Bilgisayar, elektronik, optik", "C261": "Elektronik bileşen (C261)", "C263": "İletişim teçhizatı (C263)",
        "C264": "Tüketici elektroniği (C264)", "C265": "Ölçme, test ve seyrüsefer cihazları (C265)", "C27": "Elektrikli teçhizat",
        "C28": "Makine", "C29": "Motorlu kara taşıtı", "C30": "Diğer ulaşım araçları", "C301": "Gemi ve tekne (C301)",
        "C302": "Demiryolu aracı (C302)", "C303": "Hava ve uzay aracı (C303)", "C304": "Askerî savaş aracı (C304)", "C31": "Mobilya",
        "C32": "Diğer imalat", "C33": "Makine kurulum ve onarımı", "D_E": "Elektrik, gaz, su, atık", "F": "İnşaat", "G-N": "Piyasa hizmetleri (G-N)",
        "G": "Ticaret", "H": "Ulaştırma ve depolama", "I": "Konaklama ve yiyecek", "J": "Bilgi ve iletişim", "J58": "Yayımcılık",
        "J61": "Telekomünikasyon", "J62": "Bilgisayar programlama", "J63": "Bilgi hizmetleri", "K": "Finans ve sigorta", "M": "Mesleki, bilimsel, teknik",
        "M71": "Mimarlık ve mühendislik", "M72": "Bilimsel Ar-Ge", "N": "İdari ve destek"}
NACE21 = {"C10-T951_X_L": "Tüm sektörler (finans hariç)", "C": "İmalat", "C10-C12": "Gıda, içecek, tütün", "C13-C15": "Tekstil, giyim, deri",
          "C16-C18": "Ağaç, kâğıt, basım", "C19": "Kok ve rafine petrol", "C20": "Kimya", "C21": "Eczacılık", "C22_C23": "Plastik ve metal dışı mineral",
          "C24_C25": "Ana metal ve metal ürünleri", "C26": "Bilgisayar, elektronik, optik", "C27": "Elektrikli teçhizat", "C28": "Makine",
          "C29_C30": "Motorlu taşıt ve diğer ulaşım araçları", "C31-C33": "Mobilya, diğer imalat, onarım", "D_E": "Elektrik, gaz, su, atık",
          "F": "İnşaat", "G46": "Toptan ticaret", "G47": "Perakende ticaret", "G": "Ticaret", "H": "Ulaştırma ve depolama", "I": "Konaklama ve yiyecek",
          "I55": "Konaklama", "J": "Yayıncılık ve içerik", "K": "Telekom, programlama, bilişim altyapısı", "K61": "Telekomünikasyon",
          "K62_K63": "Programlama ve bilgi hizmetleri", "M": "Gayrimenkul", "N": "Mesleki, bilimsel, teknik", "N69-N71": "Hukuk, muhasebe, mühendislik",
          "N72": "Bilimsel Ar-Ge", "N73-N75": "Reklam, tasarım, diğer mesleki", "O": "İdari ve destek", "O79": "Seyahat acentesi",
          "ICT": "Bilişim sektörü toplamı"}
YZ = {"ANY": "en az bir yapay zekâ teknolojisi", "GE2": "en az iki yapay zekâ teknolojisi", "GE3": "en az üç yapay zekâ teknolojisi",
      "TM": "metin çözümleme", "ASR": "konuşma tanıma", "NLG": "metin ya da konuşma üretme", "PVSG": "görsel, video, ses üretme",
      "IR": "görüntü tanıma", "ML": "veri için makine öğrenmesi", "RPA": "iş akışı otomasyonu, karar desteği", "AR": "özerk robot, araç, insansız hava aracı"}
YZ_AMAC = {"MKTG_SLS": "pazarlama ya da satış", "PRD": "üretim süreci", "ORG_BAM": "idari işler ya da yönetim", "LOG": "lojistik",
           "ICT_SECU": "bilişim güvenliği", "FIN": "muhasebe, finans", "RND_INN_ACT": "Ar-Ge ya da yenilik"}
YZ_NEDEN = {"HCOST": "maliyet yüksek", "LEXPT_RLV": "uzmanlık yok", "INCOMP_ESS": "mevcut sistemle uyumsuz", "DIF_AVL_QUAL": "veri yok ya da kötü",
            "CNC_VL_DPR": "veri koruma kaygısı", "LCLRY_LEG": "yasal belirsizlik", "ETH": "etik kaygı", "NUSE": "işe yaramaz", "TOTAL": "düşündü ama kullanmıyor"}
YAZILIM = {"ERP": "kurumsal kaynak planlama (ERP)", "CRM": "müşteri ilişkileri (CRM)", "BI": "iş zekâsı (BI)", "SCM": "tedarik zinciriyle elektronik paylaşım",
           "ANY": "ERP, CRM ya da BI'dan en az biri"}
BULUT = {"ANY": "ücretli bulut hizmeti", "EM": "bulutta e-posta", "OFFICE": "bulutta ofis yazılımı", "FIN_ACCT": "bulutta muhasebe yazılımı", "ERP": "bulutta ERP",
         "CRM": "bulutta CRM", "SECU": "bulutta güvenlik yazılımı", "STFIL": "bulutta dosya saklama", "DBA": "bulutta veri tabanı",
         "CPOW": "bulutta işlem gücü", "PFMDEV": "bulutta uygulama geliştirme ortamı", "AI": "bulutta yapay zekâ yazılımı"}
GUVEN = {"ANY": "en az bir güvenlik önlemi", "GE5": "en az beş güvenlik önlemi", "OSBU": "ayrı yerde yedek", "TEST": "güvenlik testi",
         "ENCR": "şifreleme", "VPN": "sanal özel ağ", "CMB_GE2": "iki aşamalı kimlik doğrulama", "RSK_ASS": "risk değerlendirmesi"}
DII = {"LBASIC": "en az temel dijital yoğunluk", "VLOW": "çok düşük dijital yoğunluk", "LOW": "düşük dijital yoğunluk", "HIGH": "yüksek dijital yoğunluk",
       "VHIGH": "çok yüksek dijital yoğunluk"}
BECERI = {"I_DSK2_BAB": "temel ve üstü dijital beceri", "I_DSK2_AB": "temelin üstünde dijital beceri", "I_DSK2_X": "hiç dijital becerisi yok",
          "I_DSK2_NA": "son 3 ayda internet kullanmadığı için ölçülmedi", "I_DSK2_IL_BAB": "beceri alanı: bilgi ve veri", "I_DSK2_CC_BAB": "beceri alanı: iletişim ve işbirliği",
          "I_DSK2_DCC_BAB": "beceri alanı: içerik üretme", "I_DSK2_SF_BAB": "beceri alanı: güvenlik", "I_DSK2_PS_BAB": "beceri alanı: sorun çözme"}
KIM = {"IND_TOTAL": "16-74 yaş, toplam", "F_Y16_74": "kadın", "M_Y16_74": "erkek", "Y16_24": "16-24 yaş", "Y25_34": "25-34 yaş", "Y35_44": "35-44 yaş",
       "Y45_54": "45-54 yaş", "Y55_64": "55-64 yaş", "Y65_74": "65-74 yaş", "I0_2": "düşük eğitim", "I3_4": "orta eğitim", "I5_8": "yüksek eğitim",
       "Y16_24LO": "16-24 yaş, düşük eğitim", "Y16_24ME": "16-24 yaş, orta eğitim", "Y16_24HI": "16-24 yaş, yüksek eğitim",
       "Y25_54LO": "25-54 yaş, düşük eğitim", "Y25_54ME": "25-54 yaş, orta eğitim", "Y25_54HI": "25-54 yaş, yüksek eğitim",
       "Y55_74LO": "55-74 yaş, düşük eğitim", "Y55_74ME": "55-74 yaş, orta eğitim", "Y55_74HI": "55-74 yaş, yüksek eğitim",
       "F_Y16_24": "kadın, 16-24 yaş", "M_Y16_24": "erkek, 16-24 yaş", "F_Y25_54": "kadın, 25-54 yaş", "M_Y25_54": "erkek, 25-54 yaş",
       "F_Y55_74": "kadın, 55-74 yaş", "M_Y55_74": "erkek, 55-74 yaş", "F_I0_2": "kadın, düşük eğitim", "F_I5_8": "kadın, yüksek eğitim",
       "M_I0_2": "erkek, düşük eğitim", "M_I5_8": "erkek, yüksek eğitim",
       "IND_DEG1": "kent", "IND_DEG2": "kasaba ve banliyö", "IND_DEG3": "kır", "SAL": "ücretli", "SELF_FAM": "kendi hesabına, ücretsiz aile işçisi",
       "UNE": "işsiz", "STUD": "öğrenci", "RETIR_OTHER": "emekli ya da işgücü dışında", "ISCO0_5": "büro, hizmet ve uzmanlık işleri",
       "ISCO6_9": "tarım, zanaat, operatör ve nitelik gerektirmeyen işler"}
KIM_AZ = [k for k in KIM if k in ("IND_TOTAL", "F_Y16_74", "M_Y16_74", "Y16_24", "Y25_34", "Y35_44", "Y45_54", "Y55_64", "Y65_74", "I0_2", "I3_4", "I5_8")]
UYZ = {"I_IUAI": "herhangi bir amaçla", "I_IUAIWP": "iş için", "I_IUAIPR": "özel amaçla", "I_IUAIFE": "örgün eğitim için"}
UYZ_X = {"I_IUAIX_NUNN": "ihtiyaç duymadı", "I_IUAIX_NUUSE": "nasıl kullanılacağını bilmiyor", "I_IUAIX_NUUNK": "varlığından habersiz",
         "I_IUAIX_NUSEC": "gizlilik kaygısı", "I_IUAIX_NUETH": "etik kaygı", "I_IUAIX_NUOTH": "başka neden"}
NABS = {"NABS01": "yeryüzü araştırması", "NABS02": "çevre", "NABS03": "uzay", "NABS04": "ulaşım ve haberleşme altyapısı", "NABS05": "enerji",
        "NABS06": "sanayi üretimi ve teknolojisi", "NABS07": "sağlık", "NABS08": "tarım", "NABS09": "eğitim", "NABS10": "kültür",
        "NABS11": "siyasal ve toplumsal yapılar", "NABS12": "genel bilgi, üniversite fonları", "NABS13": "genel bilgi, diğer", "NABS14": "savunma"}
IBBS = {"TR1": "İstanbul", "TR2": "Batı Marmara", "TR3": "Ege", "TR4": "Doğu Marmara", "TR5": "Batı Anadolu", "TR6": "Akdeniz", "TR7": "Orta Anadolu",
        "TR8": "Batı Karadeniz", "TR9": "Doğu Karadeniz", "TRA": "Kuzeydoğu Anadolu", "TRB": "Ortadoğu Anadolu", "TRC": "Güneydoğu Anadolu"}
HTEC = {"C_HTC": "yüksek teknolojili imalat", "C_HTC_M": "orta-yüksek teknolojili imalat", "KIS_HTC": "yüksek teknolojili hizmetler",
        "HTC": "yüksek teknolojili sektörler", "KIS": "bilgi yoğun hizmetler"}
WIPO = ["Elektrikli makine, enerji", "Görsel-işitsel teknoloji", "Telekomünikasyon", "Sayısal iletişim", "Temel iletişim süreçleri", "Bilgisayar teknolojisi",
        "Yönetim için bilişim yöntemleri", "Yarı iletkenler", "Optik", "Ölçme", "Biyolojik malzeme çözümlemesi", "Kontrol", "Tıp teknolojisi",
        "Organik ince kimya", "Biyoteknoloji", "İlaç", "Makromoleküler kimya, polimerler", "Gıda kimyası", "Temel malzeme kimyası", "Malzeme, metalurji",
        "Yüzey teknolojisi, kaplama", "Mikro yapı ve nanoteknoloji", "Kimya mühendisliği", "Çevre teknolojisi", "Taşıma ve elleçleme", "Takım tezgâhları",
        "Motor, pompa, türbin", "Tekstil ve kâğıt makineleri", "Diğer özel makineler", "Isıl süreç ve cihazlar", "Mekanik parçalar", "Ulaşım",
        "Mobilya, oyun", "Diğer tüketim malları", "İnşaat mühendisliği"]
WDI = {"IP.PAT.RESD": ("Patent başvurusu, ulusal ofis, yerleşikler (WDI)", "adet"), "IP.PAT.NRES": ("Patent başvurusu, ulusal ofis, yerleşik olmayanlar (WDI)", "adet"),
       "IP.TMK.RSCT": ("Marka başvurusu, yerleşikler (WDI)", "adet"), "IP.IDS.RSCT": ("Endüstriyel tasarım başvurusu, yerleşikler (WDI)", "adet"),
       "IP.JRN.ARTC.SC": ("Bilimsel ve teknik makale sayısı (WDI)", "adet"), "BX.GSR.ROYL.CD": ("Fikrî mülkiyet kullanım geliri (WDI)", "milyon USD (cari)"),
       "BM.GSR.ROYL.CD": ("Fikrî mülkiyet kullanım gideri (WDI)", "milyon USD (cari)"), "TX.VAL.TECH.CD": ("Yüksek teknoloji ihracatı (WDI)", "milyon USD (cari)")}
GELIR = {"IND_QNT1": "en düşük gelirli %20", "IND_QNT2": "ikinci %20", "IND_QNT3": "üçüncü %20", "IND_QNT4": "dördüncü %20",
         "IND_QNT5": "en yüksek gelirli %20", "_T": "toplam"}
OLCU_IND = {"C5B_I": "son 3 ayda internet kullanan", "D1X_I": "üretken yapay zekâ kullanan (son 3 ay)",
            "D1XA_I": "üretken yapay zekâyı özel amaçla kullanan", "D1XB_I": "üretken yapay zekâyı iş için kullanan",
            "D1T_I": "internet bankacılığı kullanan", "G1_I": "son 12 ayda internetten alışveriş yapan",
            "F1_I": "son 12 ayda kamu kurumlarının sitesine giren", "H1A_I": "belge yazma yazılımı kullanan"}
MSTI = {"TD_EAERO": "Hava ve uzay aracı ihracatı", "TD_IAERO": "Hava ve uzay aracı ithalatı", "TD_ECOMP": "Bilgisayar, elektronik, optik ürün ihracatı",
        "TD_ICOMP": "Bilgisayar, elektronik, optik ürün ithalatı", "TD_EDRUG": "İlaç ihracatı", "TD_IDRUG": "İlaç ithalatı"}
MSTI2 = {("G", "PT_B1GQ"): ("Ar-Ge harcaması, GSYH'ye oran (OECD)", "% (GSYH)"), ("P_TRIAD", "PATN"): ("Üçlü patent ailesi (EPO, ABD, Japonya), buluşçuya göre", "adet"),
         ("G_FB", "PT_GERD"): ("Ar-Ge'nin finansmanı (OECD): şirketler", "% (toplam Ar-Ge)"), ("G_FG", "PT_GERD"): ("Ar-Ge'nin finansmanı (OECD): kamu", "% (toplam Ar-Ge)"),
         ("T_RS", "10P3EMP"): ("Araştırmacı, bin çalışan başına (OECD)", "kişi (tam zaman eşdeğeri)")}
VERGI = {"DF": "şirket Ar-Ge'sine doğrudan kamu desteği", "RDTAX": "Ar-Ge vergi teşviki", "DF_GTARD": "doğrudan destek ve vergi teşviki toplamı"}
O13 = "TUR+POL+ROU+HUN+DEU+ESP+ITA+GRC+CZE+BGR+MEX"
SDBS2 = ["C", "C10", "C11", "C12", "C13", "C14", "C15", "C16", "C17", "C18", "C19", "C20", "C21", "C22", "C23", "C24", "C25", "C26", "C27", "C28", "C29",
         "C30", "C31", "C32", "C33", "J62", "J61", "J58", "J", "M71", "M72", "C303", "C265", "C304", "C254"]
N14 = p("nace_r2", "B-M73_INN")
N2 = "&nace_r2_1=C10-T951_X_L"

ISLER = {
    # --- Ar-Ge ---
    "es_gerdtot.json": ES + "rd_e_gerdtot?" + G[1:] + p("unit", "PC_GDP", "MIO_PPS_KP05") + "&sinceTimePeriod=2005",
    "es_gerdfund.json": ES + "rd_e_gerdfund?unit=MIO_NAC" + G + p("sectperf", "TOTAL", "BES") + p("sectfund", "TOTAL", *FON) + "&sinceTimePeriod=2010",
    "es_gerdact.json": ES + "rd_e_gerdact?unit=MIO_NAC" + G + p("sectperf", "TOTAL", "BES") + p("rnd_act", "TOTAL", "BRSRCH", "ARSRCH", "EDEV") + "&sinceTimePeriod=2015",
    "es_gerdcost_tr.json": ES + "rd_e_gerdcost?unit=MIO_NAC&geo=TR" + p("sectperf", "TOTAL", "BES") + p("expend", "TOTAL", "CUR_LC", "CUR_OTH", "CAP") + "&sinceTimePeriod=2005",
    "es_berdind_tr.json": ES + "rd_e_berdindr2?geo=TR" + p("unit", "MIO_NAC", "MIO_PPS_KP05") + p("nace_r2", "TOTAL", *NACE) + "&sinceTimePeriod=2009",
    "es_berdind.json": ES + "rd_e_berdindr2?unit=MIO_NAC" + GX
    + p("nace_r2", "TOTAL", "C", "C20", "C21", "C26", "C27", "C28", "C29", "C30", "C303", "G-N", "J", "J62", "M", "M72") + "&sinceTimePeriod=2015",
    "es_berdsize.json": ES + "rd_e_berdsize?unit=MIO_NAC" + G + p("sectfund", "TOTAL", "GOV", "BES") + p("sizeclas", "TOTAL", *ARGE_BOY) + "&sinceTimePeriod=2013",
    "es_berdcon.json": ES + "rd_b_berdcon?" + G[1:],
    "es_perscon.json": ES + "rd_p_con?prof_pos=RSE" + G,
    "es_perssize_tr.json": ES + "rd_p_perssize?geo=TR&sex=T" + p("prof_pos", "RSE") + p("sizeclas", "TOTAL", *ARGE_BOY) + "&sinceTimePeriod=2015",
    "es_bempocc_tr.json": ES + "rd_p_bempoccr2?geo=TR&unit=FTE&prof_pos=RSE" + p("sex", "T", "F") + p("nace_r2", "TOTAL", *NACE) + "&sinceTimePeriod=2015",
    "es_persqual.json": ES + "rd_p_persqual11?prof_pos=RSE&unit=HC&sex=T" + G + p("sectperf", "TOTAL", "BES", "GOV", "HES") + p("isced11", "TOTAL", "ED8"),
    "es_gba.json": ES + "gba_nabsfin07?unit=MIO_NAC" + G + p("nabs07", "TOTAL", *NABS) + "&sinceTimePeriod=2008",
    "es_pat_ep.json": ES + "pat_ep_tot?" + G[1:],
    "es_htec_ber.json": ES + "htec_sti_exp2?geo=TR&unit=PC_TOT",
    "es_htec_emp.json": ES + "htec_emp_nat2?unit=PC_EMP" + p("sex", "T") + G + p("nace_r2", *HTEC),
    # --- yenilik anketi ---
    "es_cis14_bas.json": ES + "inn_cis14_bas?unit=PC&indic_inn=ENT" + G + N14 + p("enterpr", "INN", "PRD", "BPCS"),
    "es_cis13_bas.json": ES + "inn_cis13_bas?unit=PC&indic_inn=ENT" + G + N14 + p("enterpr", "INN", "PRD", "BPCS"),
    "es_cis14_bas_tr.json": ES + "inn_cis14_bas?unit=PC&indic_inn=ENT&geo=TR&enterpr=INN&sizeclas=TOTAL",
    "es_cis14_pub.json": ES + "inn_cis14_pub?unit=PC" + G + N14 + p("enterpr", "INN", "TOTAL") + p("src_fund", "PUB_FUND", "GOV_CTL", "EU_HP"),
    "es_cis14_inrd.json": ES + "inn_cis14_inrd?unit=PC" + G + N14 + p("bsn_act", "RND_IH", "RND_IH_CONT", "RND_CONTR_OUT"),
    "es_cis14_prodt.json": ES + "inn_cis14_prodt?unit=PC" + G + N14,
    "es_cis14_reas.json": ES + "inn_cis14_reas?unit=PC" + G + N14,
    "es_cis13_ipr.json": ES + "inn_cis13_ipr?unit=NR&enterpr=TOTAL" + G + N14,
    "es_cis13_nr.json": ES + "inn_cis13_bas?unit=NR&indic_inn=ENT&enterpr=TOTAL" + G + N14,
    # --- işletmelerde dijital araçlar: büyüklük ---
    "es_dii_s.json": ES + "isoc_e_diils?unit=PC_ENT&version=VER3&sinceTimePeriod=2025" + G,
    "es_ai_s.json": ES + "isoc_e_aits?unit=PC_ENT" + G,
    "es_aip_s.json": ES + "isoc_e_aips?sizeclas=GE10" + p("unit", "PC_ENT", "PC_ENT_AI_TANY") + G,
    "es_aip_tr.json": ES + "isoc_e_aips?geo=TR" + p("unit", "PC_ENT_AI_TANY"),
    "es_airn_s.json": ES + "isoc_e_airnus?sizeclas=GE10&unit=PC_ENT" + G,
    "es_cc_s.json": ES + "isoc_e_ccpss?unit=PC_ENT" + G,
    "es_bs_s.json": ES + "isoc_e_ds_uses?unit=PC_ENT" + G,
    "es_da_s.json": ES + "isoc_e_ds_pfs?unit=PC_ENT&perf=SAL_EPROV" + G,
    "es_ec_s.json": ES + "isoc_e_ecss?unit=PC_ENT" + p("ecom", "WS_EDIS", "WS", "EDIS") + G,
    "es_web_s.json": ES + "isoc_e_inp_dps?unit=PC_ENT" + G,
    "es_sec_s.json": ES + "isoc_e_cisc_ms?unit=PC_ENT" + p("ict_secm", *GUVEN) + G,
    "es_robot.json": ES + "isoc_eb_p3d?unit=PC_ENT&nace_r2=C10-S951_X_K" + p("indic_is", "E_RBT", "E_RBTI", "E_P3D") + G,
    # --- işletmelerde dijital araçlar: sektör (TR ve AB-27) ---
    "es_dii_n.json": ES + "isoc_e_diiln?unit=PC_ENT&version=VER3&sinceTimePeriod=2025" + p("lev_dii", "LBASIC", "HIGH", "VHIGH") + TA,
    "es_ai_n.json": ES + "isoc_e_aitn?unit=PC_ENT" + p("ai_tech", "ANY", "NLG", "PVSG", "ML", "RPA", "AR", "IR") + TA,
    "es_aip_n.json": ES + "isoc_e_aipn?unit=PC_ENT&time=2026" + p("purpose", *YZ_AMAC) + TA,
    "es_cc_n.json": ES + "isoc_e_ccpsn?unit=PC_ENT" + p("cc_serv", "ANY", "ERP") + TA,
    "es_bs_n.json": ES + "isoc_e_ds_usen?unit=PC_ENT" + TA,
    "es_da_n.json": ES + "isoc_e_ds_pfn?unit=PC_ENT&perf=SAL_EPROV" + TA,
    "es_ec_n.json": ES + "isoc_e_ecsn?unit=PC_ENT&ecom=WS_EDIS" + TA,
    # --- bireyler ---
    "es_dskl.json": ES + "isoc_sk_dskl_i21?unit=PC_IND" + TA + p("indic_is", *BECERI) + p("ind_type", *KIM),
    "es_dskl_u.json": ES + "isoc_sk_dskl_i21?unit=PC_IND" + p("geo", *GEO[1:-1]) + p("indic_is", "I_DSK2_BAB", "I_DSK2_X") + p("ind_type", *KIM_AZ),
    "es_dskl_r.json": ES + "isoc_r_dskl_i?unit=PC_IND" + p("indic_is", "I_DSK2_BAB", "I_DSK2_AB", "I_DSK2_X", "I_DSK2_NA") + p("geo", *IBBS),
    "es_iaiu.json": ES + "isoc_ai_iaiu?unit=PC_IND" + TA + p("indic_is", *UYZ) + p("ind_type", *KIM),
    "es_iaiu_u.json": ES + "isoc_ai_iaiu?unit=PC_IND&ind_type=IND_TOTAL" + p("geo", *GEO[1:-1]) + p("indic_is", *UYZ),
    "es_iaiux.json": ES + "isoc_ai_iaiuxr?unit=PC_IND_IUAIX" + TA + p("indic_is", *UYZ_X) + p("ind_type", *KIM_AZ),
    # --- OECD ---
    "oecd_msti.csv": OECD + "OECD.STI.STP,DSD_MSTI@DF_MSTI,/" + O13 + "+EU27_2020+OECD.A." + "+".join(MSTI) + "+G+P_TRIAD+G_FB+G_FG+T_RS"
    + ".USD+PT_B1GQ+PATN+PT_GERD+10P3EMP.V+_Z._Z?startPeriod=2005&format=csv",
    "oecd_pct.csv": OECD + "OECD.STI.PIE,DSD_PATENTS@DF_PATENTS,/9P50_1.A.AP..APPLICATION." + O13
    + "+BRA+EU27_2020+OECD..INVENTOR.._T+_Z._Z+AI+ICT?startPeriod=2005&format=csv",
    "oecd_pct_tr_wipo.csv": OECD + "OECD.STI.PIE,DSD_PATENTS@DF_PATENTS,/9P50_1.A.AP..APPLICATION.TUR..INVENTOR..."
    + "?startPeriod=2005&format=csv",
    "oecd_rdtax.csv": OECD + "OECD.STI.STP,DSD_RDTAX@DF_RDTAX,/" + O13 + "+BRA.A.DF+RDTAX+DF_GTARD.PT_BERD+PT_B1GQ..?startPeriod=2008&format=csv",
    "oecd_gelir_dijital.csv": OECD + "OECD.STI.DEP,DSD_ICT_HH_IND@DF_IND,/" + O13.replace("+MEX", "") + "+BRA+EU27.A." + "+".join(OLCU_IND)
    + "...Y16T74._T._T..?startPeriod=2021&format=csv",
    "oecd_sdbs_tr.csv": OECD + "OECD.SDD.TPS,DSD_SDBSBSC_ISIC4@DF_SDBS_ISIC4,/A.TUR.VAFC+EMPN." + "+".join(SDBS2) + "._T.?startPeriod=2015&format=csv",
}
for _k in WDI:
    ISLER[f"wdi_{_k}.json"] = WB.format("TUR;POL;ROU;HUN;DEU;ESP;ITA;GRC;CZE;BGR;MEX;BRA;EUU;OED", _k)

BAYRAK = {"b": "seri kırılması", "p": "geçici", "e": "tahmin", "i": "kurum tahmini", "d": "tanım farklı", "u": "düşük güvenilirlik",
          "s": "Eurostat tahmini", "r": "revize"}
OECD_DURUM = {"A": "", "B": "seri kırılması", "E": "tahmin", "P": "geçici", "I": "kurum tahmini", "U": "düşük güvenilirlik", "D": "tanım farklı"}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:140]} ({e})", file=sys.stderr)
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


def es(r, ind, unit, veri, note, val=None, flags=None, bolge=None):
    """Eurostat satırı; val verilirse türetilmiş sayılır."""
    b = bolge or r.bolge
    if veri == "pat_ep_tot":
        src = "Eurostat (Avrupa Patent Ofisi verisi)"
    elif veri.startswith("gba") and b == "TR":
        src = "Eurostat (TR verisi TÜİK)"
    else:
        src = "Eurostat (TR verisi TÜİK)" if b == "TR" or b[:2] == "TR" else "Eurostat"
    ekle(ind, b, r.time, r.value if val is None else val, unit, durum(r.flag if flags is None else flags, turet=val is not None),
         src, ES_SAYFA.format(veri), f"{veri}; {note}")


def pay(d, boyut, toplam, dizin):
    """Her satıra aynı grubun toplamına oranını (%) ve iki bayrağı ekler; toplamı olmayan satırı atar."""
    t = d[d[boyut] == toplam].set_index(dizin)[["value", "flag"]]
    x = d[d[boyut] != toplam].join(t, on=dizin, rsuffix="_t")
    x = x[x.value_t.notna() & (x.value_t > 0)].copy()
    x["pay"], x["fl"] = 100 * x.value / x.value_t, x.flag + x.flag_t
    return x


def arge():
    for r in oku("es_gerdtot.json").itertuples():
        if r.unit == "PC_GDP":
            es(r, f"Ar-Ge harcaması, GSYH'ye oran: {SEKTOR[r.sectperf]}", "% (GSYH)", "rd_e_gerdtot", f"{r.sectperf}/PC_GDP; harcamayı yapan kesime göre")
        elif r.sectperf in ("TOTAL", "BES") or r.bolge == "TR":
            es(r, f"Reel Ar-Ge harcaması: {SEKTOR[r.sectperf]}", "milyon SGP (2005 fiyatları)", "rd_e_gerdtot", f"{r.sectperf}/MIO_PPS_KP05")
    for r in pay(oku("es_gerdfund.json"), "sectfund", "TOTAL", ["geo", "sectperf", "time"]).itertuples():
        es(r, f"Ar-Ge'nin finansmanı, {SEKTOR[r.sectperf]}: {FON[r.sectfund]}", "% (harcama)", "rd_e_gerdfund",
           f"{r.sectperf}/{r.sectfund}, ulusal para payı", r.pay, r.fl)
    ad = {"BRSRCH": "temel araştırma", "ARSRCH": "uygulamalı araştırma", "EDEV": "deneysel geliştirme"}
    for r in pay(oku("es_gerdact.json"), "rnd_act", "TOTAL", ["geo", "sectperf", "time"]).itertuples():
        es(r, f"Ar-Ge'nin türü, {SEKTOR[r.sectperf]}: {ad[r.rnd_act]}", "% (harcama)", "rd_e_gerdact", f"{r.sectperf}/{r.rnd_act}", r.pay, r.fl)
    ad = {"CUR_LC": "personel", "CUR_OTH": "diğer cari", "CAP": "yatırım (bina, makine, yazılım)"}
    for r in pay(oku("es_gerdcost_tr.json"), "expend", "TOTAL", ["geo", "sectperf", "time"]).itertuples():
        es(r, f"Ar-Ge'nin gider türü, {SEKTOR[r.sectperf]}: {ad[r.expend]}", "% (harcama)", "rd_e_gerdcost", f"{r.sectperf}/{r.expend}", r.pay, r.fl)
    d = oku("es_berdind_tr.json")
    d = d[(d.value > 0)]  # sıfır yer tutucuları (gizli/yok) at
    for r in d.itertuples():
        nm = "Toplam" if r.nace_r2 == "TOTAL" else NACE[r.nace_r2]
        if r.unit == "MIO_NAC":
            es(r, f"Şirket Ar-Ge'si, cari: {nm}", "milyon TRY", "rd_e_berdindr2", f"NACE Rev. 2 {r.nace_r2}/MIO_NAC; firmanın ana faaliyetine göre")
        elif len(r.nace_r2) < 4 or "-" in r.nace_r2 or r.nace_r2 == "TOTAL":
            es(r, f"Şirket Ar-Ge'si, reel: {nm}", "milyon SGP (2005 fiyatları)", "rd_e_berdindr2", f"NACE Rev. 2 {r.nace_r2}/MIO_PPS_KP05; genel fiyat endeksiyle arındırılmış")
    h = pd.concat([d[d.unit == "MIO_NAC"], oku("es_berdind.json").query("value > 0")])
    for r in pay(h, "nace_r2", "TOTAL", ["geo", "time"]).itertuples():
        es(r, f"Şirket Ar-Ge'sinde sektör payı: {NACE[r.nace_r2]}", "% (şirket Ar-Ge'si)", "rd_e_berdindr2", f"NACE Rev. 2 {r.nace_r2}/TOTAL", r.pay, r.fl)
    d = oku("es_berdsize.json")
    d = d[d.value > 0]
    for r in pay(d[d.sectfund == "TOTAL"], "sizeclas", "TOTAL", ["geo", "time"]).itertuples():
        es(r, f"Şirket Ar-Ge'sinde büyüklük payı: {ARGE_BOY[r.sizeclas]}", "% (şirket Ar-Ge'si)", "rd_e_berdsize", f"{r.sizeclas}/TOTAL", r.pay, r.fl)
    for r in pay(d[d.sectfund.isin(["TOTAL", "GOV"])], "sectfund", "TOTAL", ["geo", "sizeclas", "time"]).itertuples():
        es(r, f"Şirket Ar-Ge'sinde kamunun finanse ettiği pay: {'tüm büyüklükler' if r.sizeclas == 'TOTAL' else ARGE_BOY[r.sizeclas]}", "% (harcama)",
           "rd_e_berdsize", f"{r.sizeclas}/GOV; vergi teşviki dahil değil", r.pay, r.fl)
    for r in oku("es_berdcon.json").itertuples():
        es(r, f"Şirket Ar-Ge'sinin yoğunlaşması: ilk {r.ranking[3:]} firmanın payı", "% (şirket Ar-Ge'si)", "rd_b_berdcon", r.ranking)
    for r in oku("es_perscon.json").itertuples():
        es(r, f"Şirket araştırmacılarının yoğunlaşması: ilk {r.ranking[3:]} firmanın payı", "% (şirket araştırmacıları)", "rd_p_con", f"RSE/{r.ranking}")
    d = oku("es_perssize_tr.json")
    for r in pay(d, "sizeclas", "TOTAL", ["geo", "time"]).itertuples():
        es(r, f"Şirket araştırmacılarında büyüklük payı: {ARGE_BOY[r.sizeclas]}", "% (tam zaman eşdeğeri)", "rd_p_perssize", f"RSE/{r.sizeclas}", r.pay, r.fl)
    d = oku("es_bempocc_tr.json")
    d = d[d.value > 0]
    for r in d[d.sex == "T"].itertuples():
        es(r, f"Şirket araştırmacıları: {'Toplam' if r.nace_r2 == 'TOTAL' else NACE[r.nace_r2]}", "kişi (tam zaman eşdeğeri)", "rd_p_bempoccr2", f"RSE/{r.nace_r2}/FTE")
    for r in pay(d, "sex", "T", ["geo", "nace_r2", "time"]).itertuples():
        if r.value_t >= 200:
            es(r, f"Şirket araştırmacılarında kadın payı: {'Toplam' if r.nace_r2 == 'TOTAL' else NACE[r.nace_r2]}", "% (tam zaman eşdeğeri)", "rd_p_bempoccr2",
               f"F/T, {r.nace_r2}; 200'den az araştırmacılı hücreler alınmadı", r.pay, r.fl)
    for r in pay(oku("es_persqual.json"), "isced11", "TOTAL", ["geo", "sectperf", "time"]).itertuples():
        es(r, f"Doktoralı araştırmacıların payı: {SEKTOR[r.sectperf]}", "% (araştırmacılar, kişi)", "rd_p_persqual11", f"RSE/{r.sectperf}/ED8/HC", r.pay, r.fl)
    d = oku("es_gba.json")
    for r in pay(d, "nabs07", "TOTAL", ["geo", "time"]).itertuples():
        if r.bolge == "TR" or r.nabs07 in ("NABS14", "NABS12", "NABS06"):
            es(r, f"Merkezi yönetim Ar-Ge bütçesinde amaç payı: {NABS[r.nabs07]}", "% (Ar-Ge bütçesi)", "gba_nabsfin07", f"{r.nabs07}/TOTAL", r.pay, r.fl)
    for r in oku("es_htec_ber.json").itertuples():
        a = {"C_HTC": "yüksek teknolojili imalat", "C_HTC_M": "orta-yüksek teknolojili imalat", "C_LTC_M": "orta-düşük teknolojili imalat",
             "C_LTC": "düşük teknolojili imalat", "G-N": "piyasa hizmetleri"}.get(r.nace_r2)
        if a:
            es(r, f"Şirket Ar-Ge'sinde teknoloji düzeyi payı: {a}", "% (şirket Ar-Ge'si)", "htec_sti_exp2",
               f"{r.nace_r2}/PC_TOT; TR'de C303 2024'ten önce ayrı verilmediği için 2023-2024 kayması sınıflamadan gelir")
    for r in oku("es_htec_emp.json").itertuples():
        es(r, f"İstihdamda pay: {HTEC[r.nace_r2]}", "% (toplam istihdam)", "htec_emp_nat2", f"NACE Rev. 2 {r.nace_r2}/PC_EMP/T")
    for r in oku("es_pat_ep.json").itertuples():
        kim = "başvuru sahibinin ülkesine göre" if r.coop_ptn == "APPL" else "buluşçunun ülkesine göre"
        if r.unit == "NR":
            es(r, f"Avrupa Patent Ofisi başvurusu, {kim}", "adet", "pat_ep_tot", f"{r.coop_ptn}/NR")
        elif r.coop_ptn == "APPL":
            es(r, f"Avrupa Patent Ofisi başvurusu, milyon kişi başına, {kim}", "adet/milyon kişi", "pat_ep_tot", f"{r.coop_ptn}/P_MHAB")


def yenilik():
    ad = {"INN": "yenilik çalışması yapan firma", "PRD": "ürün yeniliği yapan firma", "BPCS": "iş süreci yeniliği yapan firma"}
    for f, donem in (("es_cis14_bas.json", "2022-2024"), ("es_cis13_bas.json", "2020-2022")):
        for r in oku(f).itertuples():
            es(r, f"Yenilik anketi, {ad[r.enterpr]}: {BOY[r.sizeclas]}", "% (tüm firmalar)", f"inn_{f[3:8]}_bas",
               f"{r.enterpr}/B-M73_INN; {donem} üç yılını kapsar")
    for r in oku("es_cis14_bas_tr.json").itertuples():
        if r.nace_r2 in NACE and len(r.nace_r2) <= 3 or r.nace_r2 == "C10-C12":
            es(r, f"Yenilik anketi, yenilik çalışması yapan firma, 10+ çalışan: {NACE[r.nace_r2]}", "% (tüm firmalar)", "inn_cis14_bas",
               f"INN/{r.nace_r2}; 2022-2024 üç yılını kapsar")
    ad = {"PUB_FUND": "kamu desteği alan", "GOV_CTL": "merkezi yönetimden destek alan", "EU_HP": "AB Ufuk programından destek alan"}
    for r in oku("es_cis14_pub.json").itertuples():
        es(r, f"Yenilik anketi, {ad[r.src_fund]} {'yenilikçi firma' if r.enterpr == 'INN' else 'firma'}: {BOY[r.sizeclas]}",
           "% (tüm firmalar)", "inn_cis14_pub", f"{r.enterpr}/{r.src_fund}/B-M73_INN; 2022-2024; payda tüm firmalar")
    ad = {"RND_IH": "firma içinde Ar-Ge yapan", "RND_IH_CONT": "firma içinde sürekli Ar-Ge yapan", "RND_CONTR_OUT": "Ar-Ge'yi dışarıya yaptıran"}
    for r in oku("es_cis14_inrd.json").itertuples():
        es(r, f"Yenilik anketi, {ad[r.bsn_act]} yenilikçi firma: {BOY[r.sizeclas]}", "% (tüm firmalar)", "inn_cis14_inrd", f"INN/{r.bsn_act}/B-M73_INN; 2022-2024; payda tüm firmalar")
    t = oku("es_cis14_bas.json")
    t = t[t.enterpr == "INN"].set_index(["geo", "sizeclas"])[["value", "flag"]]
    for r in oku("es_cis14_inrd.json").itertuples():
        if r.bsn_act == "RND_IH" and (r.geo, r.sizeclas) in t.index:
            x = t.loc[(r.geo, r.sizeclas)]
            es(r, f"Yenilik anketi, yenilikçi firmalar içinde firma içi Ar-Ge yapanlar: {BOY[r.sizeclas]}", "% (yenilikçi firmalar)", "inn_cis14_inrd",
               "RND_IH / INN (inn_cis14_bas), B-M73_INN; 2022-2024", 100 * r.value / x.value, r.flag + x.flag)
    ad = {"PRD_NEW": "yeni ürünlerin", "PRD_NEW_ENT": "yalnız firma için yeni ürünlerin", "PRD_NEW_MKT": "pazar için de yeni ürünlerin"}
    for r in oku("es_cis14_prodt.json").itertuples():
        es(r, f"Yenilik anketi, {ad[r.innovat]} cirodaki payı: {BOY[r.sizeclas]}", "% (tüm firmaların cirosu)", "inn_cis14_prodt", f"INN/{r.innovat}/B-M73_INN; 2024 cirosu; payda tüm firmalar")
    ad = {"NND": "ihtiyaç duymadı", "LRES": "kaynak yetersiz", "OTH": "başka neden"}
    for r in oku("es_cis14_reas.json").itertuples():
        kim = "yenilik yapmayan firmanın" if r.enterpr == "NINN" else "yenilikçi firmanın daha fazlasını yapmama"
        es(r, f"Yenilik anketi, {kim} gerekçesi, {ad[r.reason]}: {BOY[r.sizeclas]}", "% (tüm firmalar)", "inn_cis14_reas", f"{r.enterpr}/{r.reason}/B-M73_INN; 2022-2024; payda tüm firmalar")
    t = oku("es_cis13_nr.json").set_index(["geo", "sizeclas"])[["value", "flag"]]
    ad = {"PAT": "patent başvurusu yapan", "TRDM": "marka tescil ettiren", "IDESG": "tasarım tescil ettiren", "TRDS": "ticari sır kullanan"}
    for r in oku("es_cis13_ipr.json").itertuples():
        if r.ipr_trn in ad and (r.geo, r.sizeclas) in t.index and t.loc[(r.geo, r.sizeclas)].value > 0:
            x = t.loc[(r.geo, r.sizeclas)]
            es(r, f"Yenilik anketi, {ad[r.ipr_trn]} firma: {BOY[r.sizeclas]}", "% (tüm firmalar)", "inn_cis13_ipr", f"{r.ipr_trn}/toplam firma, B-M73_INN; 2020-2022",
               100 * r.value / x.value, r.flag + x.flag)


def isletme():
    def boy(f, veri, alan, sozluk, on, birim="% (işletmeler)", dar=()):
        """dar: TR ve AB-27 dışındaki ülkelerde büyüklük kırılımı tutulacak kodlar (kalanında yalnız 10+)."""
        for r in oku(f).itertuples():
            kod = getattr(r, alan)
            if kod not in sozluk or r.sizeclas not in BOY:
                continue
            if r.bolge not in ("TR", "AB-27") and r.sizeclas != "GE10" and kod not in dar:
                continue
            es(r, f"{on}, {sozluk[kod]}: {BOY[r.sizeclas]}", birim, veri, f"{kod}/{r.sizeclas}/finans hariç tüm sektörler, NACE Rev. 2.1")
    boy("es_dii_s.json", "isoc_e_diils", "lev_dii", DII, "İşletmeler", dar=("LBASIC", "VLOW"))
    boy("es_ai_s.json", "isoc_e_aits", "ai_tech", YZ, "İşletmelerde yapay zekâ", dar=("ANY",))
    boy("es_airn_s.json", "isoc_e_airnus", "reason", YZ_NEDEN, "Yapay zekâ kullanmama nedeni")
    boy("es_cc_s.json", "isoc_e_ccpss", "cc_serv", BULUT, "İşletmeler", dar=("ANY",))
    boy("es_bs_s.json", "isoc_e_ds_uses", "bsn_soft", YAZILIM, "İşletmeler", dar=("ERP",))
    boy("es_da_s.json", "isoc_e_ds_pfs", "perf", {"SAL_EPROV": "veri çözümlemesi yapan ya da yaptıran"}, "İşletmeler", dar=("SAL_EPROV",))
    boy("es_ec_s.json", "isoc_e_ecss", "ecom", {"WS_EDIS": "e-ticaretle satış yapan", "WS": "web sitesi ya da uygulamadan satış yapan", "EDIS": "elektronik veri değişimiyle satış yapan"},
        "İşletmeler", dar=("WS_EDIS",))
    boy("es_web_s.json", "isoc_e_inp_dps", "dgtl_pres", {"WEB": "web sitesi olan", "SM": "sosyal medya kullanan"}, "İşletmeler", dar=("WEB",))
    boy("es_sec_s.json", "isoc_e_cisc_ms", "ict_secm", GUVEN, "İşletmeler", dar=("GE5",))
    for r in oku("es_aip_s.json").itertuples():
        if r.purpose in YZ_AMAC:
            if r.unit == "PC_ENT":
                es(r, f"İşletmelerde yapay zekânın amacı, {YZ_AMAC[r.purpose]}: 10+ çalışan", "% (işletmeler)", "isoc_e_aips", f"{r.purpose}/GE10/PC_ENT")
            elif r.bolge != "TR":
                es(r, f"Yapay zekâ kullanan işletmelerde amaç, {YZ_AMAC[r.purpose]}: 10+ çalışan", "% (yapay zekâ kullanan işletmeler)", "isoc_e_aips", f"{r.purpose}/GE10/PC_ENT_AI_TANY")
    for r in oku("es_aip_tr.json").itertuples():
        if r.purpose in YZ_AMAC and r.sizeclas in BOY:
            es(r, f"Yapay zekâ kullanan işletmelerde amaç, {YZ_AMAC[r.purpose]}: {BOY[r.sizeclas]}", "% (yapay zekâ kullanan işletmeler)", "isoc_e_aips",
               f"{r.purpose}/{r.sizeclas}/PC_ENT_AI_TANY")
    ad = {"E_RBT": "robot kullanan", "E_RBTI": "sanayi robotu kullanan", "E_P3D": "3B baskı kullanan"}
    for r in oku("es_robot.json").itertuples():
        if r.size_emp in BOY and (r.bolge in ("TR", "AB-27") or r.size_emp == "GE10"):
            es(r, f"İşletmeler, {ad[r.indic_is]}: {BOY[r.size_emp]}", "% (işletmeler)", "isoc_eb_p3d", f"{r.indic_is}/{r.size_emp}, NACE Rev. 2; seri 2022'de bitiyor")

    def sektor(f, veri, alan, sozluk, on):
        for r in oku(f).itertuples():
            kod = getattr(r, alan)
            if kod in sozluk and r.nace_r2_1 in NACE21 and r.nace_r2_1 != "C10-T951_X_L":
                es(r, f"{on}, {sozluk[kod]}, sektör: {NACE21[r.nace_r2_1]}", "% (10+ çalışanlı işletmeler)", veri, f"{kod}/{r.nace_r2_1}/GE10; NACE Rev. 2.1")
    sektor("es_dii_n.json", "isoc_e_diiln", "lev_dii", DII, "İşletmeler")
    sektor("es_ai_n.json", "isoc_e_aitn", "ai_tech", YZ, "İşletmelerde yapay zekâ")
    sektor("es_cc_n.json", "isoc_e_ccpsn", "cc_serv", BULUT, "İşletmeler")
    sektor("es_bs_n.json", "isoc_e_ds_usen", "bsn_soft", YAZILIM, "İşletmeler")
    sektor("es_da_n.json", "isoc_e_ds_pfn", "perf", {"SAL_EPROV": "veri çözümlemesi yapan ya da yaptıran"}, "İşletmeler")
    sektor("es_ec_n.json", "isoc_e_ecsn", "ecom", {"WS_EDIS": "e-ticaretle satış yapan"}, "İşletmeler")
    for r in oku("es_aip_n.json").itertuples():
        if r.nace_r2_1 in NACE21 and r.nace_r2_1 != "C10-T951_X_L":
            es(r, f"İşletmelerde yapay zekânın amacı, {YZ_AMAC[r.purpose]}, sektör: {NACE21[r.nace_r2_1]}", "% (10+ çalışanlı işletmeler)", "isoc_e_aipn",
               f"{r.purpose}/{r.nace_r2_1}/GE10; NACE Rev. 2.1")


def birey():
    for f in ("es_dskl.json", "es_dskl_u.json"):
        for r in oku(f).itertuples():
            es(r, f"Dijital beceri, {BECERI[r.indic_is]}: {KIM[r.ind_type]}", "% (bireyler)", "isoc_sk_dskl_i21", f"{r.indic_is}/{r.ind_type}/PC_IND")
    for r in oku("es_dskl_r.json").itertuples():
        es(r, f"Dijital beceri, {BECERI[r.indic_is]}: bölge", "% (bireyler)", "isoc_r_dskl_i", f"{r.indic_is}/{r.geo}, İBBS-1", bolge=f"{r.geo} {IBBS[r.geo]}")
    for f in ("es_iaiu.json", "es_iaiu_u.json"):
        for r in oku(f).itertuples():
            es(r, f"Üretken yapay zekâ kullanan bireyler, {UYZ[r.indic_is]}: {KIM[r.ind_type]}", "% (bireyler)", "isoc_ai_iaiu", f"{r.indic_is}/{r.ind_type}/PC_IND")
    for r in oku("es_iaiux.json").itertuples():
        es(r, f"Üretken yapay zekâ kullanmama nedeni, {UYZ_X[r.indic_is]}: {KIM[r.ind_type]}", "% (son 3 ayda internet kullanıp yapay zekâ kullanmayanlar)",
           "isoc_ai_iaiuxr", f"{r.indic_is}/{r.ind_type}/PC_IND_IUAIX")


def oecd_oku(f):
    d = pd.read_csv(HAM / f, low_memory=False)
    d = d[d.OBS_VALUE.notna() & ~d.OBS_STATUS.isin(["O", "Q", "M", "L", "H", "K"])].copy()
    d["f"] = d.OBS_STATUS.fillna("A")
    d["v"] = d.OBS_VALUE * 10.0 ** d.UNIT_MULT.fillna(0)
    d["bolge"] = d.REF_AREA.map(lambda x: BOLGE.get(x, x))
    return d


def oecd():
    U = OECD_SAYFA.format("DSD_MSTI%40DF_MSTI", "OECD.STI.STP")
    for r in oecd_oku("oecd_msti.csv").itertuples():
        if r.MEASURE in MSTI and r.UNIT_MEASURE == "USD" and r.PRICE_BASE == "V":
            ekle(f"{MSTI[r.MEASURE]} (OECD)", r.bolge, r.TIME_PERIOD, r.v / 1e6, "milyon USD (cari)", durum(r.f, sozluk=OECD_DURUM), "OECD MSTI", U, f"MSTI {r.MEASURE}/USD")
        elif (r.MEASURE, r.UNIT_MEASURE) in MSTI2:
            a, b = MSTI2[(r.MEASURE, r.UNIT_MEASURE)]
            if r.MEASURE == "P_TRIAD" and int(r.TIME_PERIOD) >= 2021:
                f = "tahmin"  # OECD son yılları nowcast ile tamamlar
            else:
                f = durum(r.f, sozluk=OECD_DURUM)
            ekle(a, r.bolge, r.TIME_PERIOD, r.v, b, f, "OECD MSTI", U, f"MSTI {r.MEASURE}/{r.UNIT_MEASURE}")
    U = OECD_SAYFA.format("DSD_PATENTS%40DF_PATENTS", "OECD.STI.PIE")
    d = oecd_oku("oecd_pct.csv")
    ad = {"_Z": "", "AI": ", yapay zekâ", "ICT": ", bilişim teknolojileri"}
    d = d[((d.OECD_TECHNOLOGY_PATENT == "_Z") & (d.WIPO == "_T")) | d.OECD_TECHNOLOGY_PATENT.isin(["AI", "ICT"])]
    for r in d.itertuples():
        ekle(f"Uluslararası patent başvurusu (PCT){ad[r.OECD_TECHNOLOGY_PATENT]}", r.bolge, r.TIME_PERIOD, r.v, "adet", durum(r.f, sozluk=OECD_DURUM), "OECD Patents", U,
             "PCT başvuruları, buluşçunun ülkesine göre, başvuru yılı; kesirli sayım")
    d = oecd_oku("oecd_pct_tr_wipo.csv")
    for r in d[d.WIPO.str.match(r"WIPO_\d\d") & (d.OECD_TECHNOLOGY_PATENT == "_Z")].itertuples():
        ekle(f"Uluslararası patent başvurusu (PCT), teknoloji alanı: {WIPO[int(r.WIPO[-2:]) - 1]}", r.bolge, r.TIME_PERIOD, r.v, "adet", durum(r.f, sozluk=OECD_DURUM),
             "OECD Patents", U, f"PCT, buluşçu, başvuru yılı, {r.WIPO} alanı; kesirli sayım, bir başvuru birden çok alana girebilir")
    U = OECD_SAYFA.format("DSD_RDTAX%40DF_RDTAX", "OECD.STI.STP")
    for r in oecd_oku("oecd_rdtax.csv").itertuples():
        b = "% (şirket Ar-Ge'si)" if r.UNIT_MEASURE == "PT_BERD" else "% (GSYH)"
        ekle(f"{VERGI[r.MEASURE][0].upper()}{VERGI[r.MEASURE][1:]}, {'şirket Ar-Ge harcamasına' if r.UNIT_MEASURE == 'PT_BERD' else 'GSYH' + chr(39) + 'ye'} oran", r.bolge,
             r.TIME_PERIOD, r.v, b, durum(r.f, sozluk=OECD_DURUM), "OECD R&D Tax Incentives", U, f"RDTAX {r.MEASURE}/{r.UNIT_MEASURE}")
    U = OECD_SAYFA.format("DSD_ICT_HH_IND%40DF_IND", "OECD.STI.DEP")
    d = oecd_oku("oecd_gelir_dijital.csv")
    d = d[d.INCOME_GROUP.isin(GELIR) & (d.SEX == "_T") & (d.EDUCATION_LEVEL == "_T") & (d.EMP_STATUS == "_T") & (d.AGE == "Y16T74")]
    d = d[d.v > 0]  # sıfırlar küçük örneklem yer tutucusu
    d = d[(d.TIME_PERIOD == 2025) | d.bolge.isin(["TR", "AB-27"])]
    for r in d.itertuples():
        ekle(f"Gelire göre, {OLCU_IND[r.MEASURE]}: {GELIR[r.INCOME_GROUP]}", r.bolge, r.TIME_PERIOD, r.v, "% (bireyler, 16-74 yaş)", durum(r.f, sozluk=OECD_DURUM),
             "OECD ICT Access and Usage" + (" (TR verisi TÜİK)" if r.bolge == "TR" else ""), U, f"{r.MEASURE}/{r.INCOME_GROUP}; hanehalkı gelir dilimi")


def verim():
    """Sektörün Ar-Ge yoğunluğu ve göreli verimi: OECD SDBS katma değeri ve çalışanı ile Eurostat şirket Ar-Ge'si."""
    U = OECD_SAYFA.format("DSD_SDBSBSC_ISIC4%40DF_SDBS_ISIC4", "OECD.SDD.TPS")
    d = oecd_oku("oecd_sdbs_tr.csv")
    x = d.pivot(index=["ACTIVITY", "TIME_PERIOD"], columns="MEASURE", values=["v", "f"])
    s = {}
    for (a, y), r in x.iterrows():
        if pd.notna(r[("v", "VAFC")]) and pd.notna(r[("v", "EMPN")]):
            s[(a, y)] = (r[("v", "VAFC")] / 1e6, r[("v", "EMPN")], [r[("f", "VAFC")], r[("f", "EMPN")]])
    for y in {k[1] for k in s}:  # gıda-içecek-tütün Ar-Ge'de tek grup
        k = [(c, y) for c in ("C10", "C11", "C12")]
        if all(i in s for i in k):
            s[("C10-C12", y)] = (sum(s[i][0] for i in k), sum(s[i][1] for i in k), sum((s[i][2] for i in k), []))
    b = oku("es_berdind_tr.json")
    b = b[(b.unit == "MIO_NAC") & (b.value > 0)].set_index(["nace_r2", "time"])[["value", "flag"]]
    src = "OECD SDBS (TR verisi TÜİK)"
    for (a, y), (va, emp, f) in sorted(s.items()):
        if a not in NACE or a in ("C303", "C265", "C304", "C254", "J58", "J", "M72") and (a, str(y)) not in b.index:
            continue
        ekle(f"Çalışan başına katma değer: {NACE[a]}", "TR", y, va * 1e6 / emp / 1000, "bin TRY (cari)", durum(*f, sozluk=OECD_DURUM, turet=True), src, U,
             f"SDBS VAFC/EMPN, {a}; tüm firma büyüklükleri")
        if ("C", y) in s and a != "C":
            t = s[("C", y)]
            ekle(f"Göreli verim (imalat = 100): {NACE[a]}", "TR", y, 100 * (va / emp) / (t[0] / t[1]), "endeks (imalat ortalaması = 100)",
                 durum(*f, *t[2], sozluk=OECD_DURUM, turet=True), src, U, f"{a} çalışan başına katma değeri / imalat ortalaması; fiyat etkisi içerir")
        if (a, str(y)) in b.index:
            r = b.loc[(a, str(y))]
            ekle(f"Ar-Ge yoğunluğu, katma değere oran: {NACE[a]}", "TR", y, 100 * r.value / va, "% (faktör maliyetiyle katma değer)",
                 durum(*f, sozluk=OECD_DURUM, turet=True) if not r.flag else durum(r.flag, turet=True), "Eurostat ve OECD SDBS (TR verisi TÜİK)", ES_SAYFA.format("rd_e_berdindr2"),
                 f"rd_e_berdindr2 {a} / SDBS VAFC {a}")


def wdi():
    for k, (ad, birim) in WDI.items():
        j = json.loads((HAM / f"wdi_{k}.json").read_text(encoding="utf-8"))
        assert j[0]["pages"] == 1
        for r in j[1]:
            if r["value"] is None:
                continue
            b = BOLGE.get(r["countryiso3code"], r["countryiso3code"])
            v = r["value"] / 1e6 if birim.startswith("milyon") else r["value"]
            ekle(ad, b, r["date"], v, birim, "gerçekleşme", "Dünya Bankası WDI", WB_SAYFA.format(k), k)


def karsilastirma_suz(df):
    """TR (ve bölgeleri) tam kalır; karşılaştırma ülkelerinde satır sınırı için dönem ve gösterge daraltılır."""
    tr = df.region.str.startswith("TR")
    y, i, u = df.period.str[:4].astype(int), df.indicator, df.source_url
    ab = df.region == "AB-27"
    kural = [  # (tablo, karşılaştırma ülkesinde tutulacak satırlar)
        ("rd_e_gerdtot", (i.str.contains("GSYH'ye oran: (?:tüm kesimler|şirketler)") & (y >= 2010)) | (i.eq("Reel Ar-Ge harcaması: şirketler") & (y >= 2015))),
        ("rd_e_gerdfund", (y >= 2015) & i.str.contains(": (?:şirketler|kamu|yurt dışı)$")),
        ("rd_e_gerdact", y >= 2021),
        ("rd_e_berdindr2", y.isin([2015, 2023, 2024])),
        ("rd_e_berdsize", y.isin([2015, 2023, 2024])),
        ("rd_p_persqual11", y >= 2021),
        ("gba_nabsfin07", (y >= 2015) & i.str.contains("savunma|üniversite")),
        ("htec_emp_nat2", y.isin([2015, 2020]) | (y >= 2024)),
        ("pat_ep_tot", (y >= 2015) & i.str.contains("sahibinin")),
        ("inn_cis13_bas", ab | i.str.contains(r"yenilik çalışması.*10\+")),
        ("inn_cis14_pub", i.str.contains("yenilikçi")),
        ("inn_cis14_reas", i.str.contains("yenilik yapmayan")),
        ("isoc_e_", y >= 2025),
        ("isoc_sk_dskl_i21", y >= 2025),
        ("DSD_MSTI", (y >= 2015) & (i.str.contains("ihracat|ithalat|Üçlü|Araştırmacı") | df.region.isin(["MX", "OECD"]))),
        ("DSD_PATENTS", y >= 2013),
        ("DSD_RDTAX", (y >= 2015) & i.str.contains("şirket Ar-Ge harcamasına oran")),
        ("data.worldbank.org", y >= 2015),
    ]
    tut = pd.Series(True, index=df.index)
    for tablo, k in kural:
        tut &= ~u.str.contains(tablo, regex=False) | k
    genel = [  # TR dahil: ince kırılımın eski yılları atılır
        ("rd_e_berdindr2", ~(i.str.startswith("Şirket Ar-Ge'si, cari") & (y < 2015)) & ~(i.str.startswith("Şirket Ar-Ge'sinde sektör") & (y < 2012))),
        ("rd_p_bempoccr2", ~(i.str.contains("kadın payı: ") & ~i.str.endswith("Toplam") & (y < 2022))),
        ("isoc_sk_dskl_i21", ~(i.str.contains("beceri alanı|ölçülmedi") & (y < 2026))),
        ("DSD_ICT_HH_IND", tr | ab | ~i.str.contains("özel amaçla|belge yazma")),
        ("DSD_PATENTS", ~(i.str.contains("teknoloji alanı") & (y < 2013))),
    ]
    tut |= tr
    for tablo, k in genel:
        tut &= ~u.str.contains(tablo, regex=False) | k
    return df[tut]


def main():
    if "--isle" not in sys.argv:
        indir()
    arge()
    yenilik()
    isletme()
    birey()
    oecd()
    verim()
    wdi()
    df = karsilastirma_suz(pd.DataFrame(satir)).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df[df.duplicated(["indicator", "region", "period"], keep=False)]
    assert tekrar.empty, f"{len(tekrar)} tekrar satır\n{tekrar.head(12).to_string()}"
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Ar-Ge, patent, dijital beceri ve işletmelerin dijitalleşmesi veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source"]).size().to_string())


if __name__ == "__main__":
    main()
