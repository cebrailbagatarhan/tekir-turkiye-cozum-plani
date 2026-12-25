#!/usr/bin/env python3
"""Türkiye ekonomisi ham verilerini resmî/uluslararası API'lerden indirir.

Çıktı: veriler/ham/<kaynak>/...  (her dosya kaynağın döndürdüğü biçimde saklanır)
Kullanım: python3 analiz/veri_indir.py

Kaynaklar (hepsi üyeliksiz, açık):
  - Dünya Bankası WDI API          https://api.worldbank.org/v2/
  - IMF DataMapper (WEO)           https://www.imf.org/external/datamapper/api/v1/
  - ILOSTAT (TÜİK HİA kaynaklı)    https://rplumber.ilo.org/data/indicator/
  - Eurostat (TÜİK kaynaklı)       https://ec.europa.eu/eurostat/api/dissemination/
  - TCMB web tabloları             https://www.tcmb.gov.tr/
TÜİK veri portalı otomatik istemcilere kapalı olduğu için TÜİK verisi
TCMB, Eurostat ve ILOSTAT'ın yeniden yayımladığı kopyalardan alınır.
"""
import json
import pathlib
import sys
import time
import urllib.request

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham"
UA = {"User-Agent": "tekir-veri-indir/1.0"}

ULKELER = ["TUR", "POL", "MEX", "BRA", "ROU", "ZAF", "IDN", "HUN"]

WB_GOSTERGELER = {
    "NY.GDP.MKTP.KD.ZG": "Reel GSYH büyümesi",
    "NY.GDP.PCAP.KD.ZG": "Kişi başı reel GSYH büyümesi",
    "NY.GDP.MKTP.CD": "GSYH, cari ABD doları",
    "NY.GDP.PCAP.CD": "Kişi başı GSYH, cari ABD doları",
    "NY.GDP.PCAP.PP.KD": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $",
    "NY.GDP.DEFL.KD.ZG": "GSYH deflatörü değişimi",
    "FP.CPI.TOTL.ZG": "TÜFE enflasyonu, yıllık ortalama",
    "NE.EXP.GNFS.ZS": "Mal ve hizmet ihracatı, GSYH %",
    "NE.IMP.GNFS.ZS": "Mal ve hizmet ithalatı, GSYH %",
    "BN.CAB.XOKA.GD.ZS": "Cari işlemler dengesi, GSYH %",
    "NE.GDI.TOTL.ZS": "Gayrisafi sermaye oluşumu, GSYH %",
    "NE.GDI.FTOT.ZS": "Gayrisafi sabit sermaye oluşumu, GSYH %",
    "NY.GNS.ICTR.ZS": "Gayrisafi yurt içi tasarruf, GSYH %",
    "NE.CON.PRVT.ZS": "Hanehalkı tüketimi, GSYH %",
    "FI.RES.TOTL.CD": "Toplam rezervler (altın dahil), cari $",
    "FI.RES.TOTL.MO": "Rezervler, ithalat ayı",
    "DT.DOD.DECT.GN.ZS": "Dış borç stoku, GSMG %",
    "BX.KLT.DINV.WD.GD.ZS": "Doğrudan yabancı yatırım girişi, GSYH %",
    "NV.AGR.TOTL.ZS": "Tarım, ormancılık, balıkçılık katma değeri, GSYH %",
    "NV.IND.MANF.ZS": "İmalat katma değeri, GSYH %",
    "NV.IND.TOTL.ZS": "Sanayi (inşaat dahil) katma değeri, GSYH %",
    "NV.SRV.TOTL.ZS": "Hizmetler katma değeri, GSYH %",
    "SL.TLF.CACT.FE.ZS": "Kadın işgücüne katılım oranı (15+, ILO modellenmiş)",
    "SL.TLF.CACT.MA.ZS": "Erkek işgücüne katılım oranı (15+, ILO modellenmiş)",
    "SL.UEM.TOTL.ZS": "İşsizlik oranı (ILO modellenmiş)",
    "SI.POV.GINI": "Gini katsayısı",
    "SI.DST.10TH.10": "En zengin %10'un gelir payı",
    "SI.DST.FRST.10": "En yoksul %10'un gelir payı",
    "SP.POP.TOTL": "Nüfus",
    "SP.DYN.TFRT.IN": "Toplam doğurganlık hızı",
    "SP.POP.65UP.TO.ZS": "65 yaş ve üzeri nüfus payı",
    "SP.POP.DPND": "Yaş bağımlılık oranı",
    "EG.IMP.CONS.ZS": "Net enerji ithalatı, enerji kullanımı %",
    "EG.FEC.RNEW.ZS": "Yenilenebilir enerjinin nihai tüketimdeki payı",
    "GB.XPD.RSDV.GD.ZS": "Ar-Ge harcaması, GSYH %",
    "TX.VAL.TECH.MF.ZS": "Yüksek teknoloji ihracatı, imalat ihracatı %",
    "FS.AST.PRVT.GD.ZS": "Özel sektöre yurt içi kredi, GSYH %",
    "PA.NUS.FCRF": "Resmî döviz kuru, TL/$ (dönem ortalaması)",
    "GC.TAX.TOTL.GD.ZS": "Vergi gelirleri, GSYH %",
    "SE.TER.ENRR": "Yükseköğretim brüt okullaşma oranı",
    "IT.NET.USER.ZS": "İnternet kullanan nüfus %",
}

IMF_GOSTERGELER = {
    "NGDP_RPCH": "Reel GSYH büyümesi",
    "PCPIPCH": "Enflasyon, yıllık ortalama TÜFE",
    "PCPIEPCH": "Enflasyon, yıl sonu TÜFE",
    "LUR": "İşsizlik oranı",
    "BCA_NGDPD": "Cari işlemler dengesi, GSYH %",
    "GGXCNL_NGDP": "Genel yönetim net borç verme/borçlanma, GSYH %",
    "GGXWDG_NGDP": "Genel yönetim brüt borcu, GSYH %",
    "GGR_NGDP": "Genel yönetim gelirleri, GSYH %",
    "GGX_NGDP": "Genel yönetim harcamaları, GSYH %",
    "NGDPDPC": "Kişi başı GSYH, cari $",
    "PPPPC": "Kişi başı GSYH, SAGP, cari uluslararası $",
    "PPPSH": "Dünya GSYH'sindeki pay (SAGP) %",
}

ILO_GOSTERGELER = {
    "UNE_DEAP_SEX_AGE_RT_A": "İşsizlik oranı, cinsiyet ve yaşa göre (yıllık)",
    "EAP_DWAP_SEX_AGE_RT_A": "İşgücüne katılım oranı, cinsiyet ve yaşa göre (yıllık)",
    "EMP_DWAP_SEX_AGE_RT_A": "İstihdam oranı, cinsiyet ve yaşa göre (yıllık)",
    "EIP_NEET_SEX_RT_A": "Ne eğitimde ne istihdamda (NEET) gençler (yıllık)",
    "EMP_NIFL_SEX_RT_A": "Kayıt dışı istihdam oranı (yıllık)",
    "EMP_NIFL_SEX_ECO_RT_A": "Kayıt dışı istihdam oranı, faaliyet koluna göre (yıllık)",
    "LUU_XLU4_SEX_AGE_RT_A": "Atıl işgücü oranı LU4 (yıllık)",
    "EMP_TEMP_SEX_ECO_NB_A": "İstihdam, faaliyet koluna göre, bin kişi (yıllık)",
    "UNE_DEA1_SEX_AGE_RT_M": "İşsizlik oranı, aylık",
    "UNE_DEA1_SEX_AGE_RT_Q": "İşsizlik oranı, çeyreklik",
    "EAR_4MMN_CUR_NB_A": "Asgari ücret, aylık, yerel para",
    "EAR_INEE_NOC_NB_A": "Ortalama aylık kazanç (yerel para)",
    "SDG_0111_SEX_AGE_RT_A": "Çalışan yoksulluğu (günlük 3$ altı) %",
    "LAP_2GDP_NOC_RT_A": "Emek gelirinin GSYH payı %",
    "HOW_TEMP_SEX_ECO_NB_A": "Haftalık ortalama fiili çalışma saati, faaliyete göre",
}

EUROSTAT = {
    # tablo: sorgu parametreleri
    "prc_hicp_minr_tr": ("prc_hicp_minr", "geo=TR&geo=EU27_2020&unit=RCH_A&coicop18=TOTAL&coicop18=CP01&coicop18=CP04&coicop18=SERV&coicop18=GD&sinceTimePeriod=2024-01"),
    "nama_10_a10_tr": ("nama_10_a10", "geo=TR&unit=CP_MNAC&na_item=B1G&na_item=D1&sinceTimePeriod=2015"),
    "nama_10_gdp_tr": ("nama_10_gdp", "geo=TR&geo=EU27_2020&unit=CLV_PCH_PRE&na_item=B1GQ&na_item=P3&na_item=P51G&na_item=P6&na_item=P7&sinceTimePeriod=2010"),
    "namq_10_gdp_tr": ("namq_10_gdp", "geo=TR&unit=CLV_PCH_SM&s_adj=NSA&na_item=B1GQ&na_item=P31_S14&na_item=P3_S13&na_item=P51G&na_item=P6&na_item=P7&sinceTimePeriod=2018-Q1"),
    "namq_10_a10_tr": ("namq_10_a10", "geo=TR&unit=CLV_PCH_SM&s_adj=NSA&na_item=B1G&sinceTimePeriod=2018-Q1"),
    "isoc_eb_ai_tr": ("isoc_eb_ai", "geo=TR&geo=EU27_2020&indic_is=E_AI_TANY&unit=PC_ENT&size_emp=GE10&size_emp=10-49&size_emp=50-249&size_emp=GE250"),
    "nrg_ind_id_tr": ("nrg_ind_id", "geo=TR&geo=EU27_2020&siec=TOTAL"),
    "ilc_di12_tr": ("ilc_di12", "geo=TR&geo=EU27_2020&age=TOTAL"),
    "rd_e_gerdtot_tr": ("rd_e_gerdtot", "geo=TR&geo=EU27_2020&sectperf=TOTAL&unit=PC_GDP"),
}

TCMB = {
    "tufe.html": "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Tuketici+Fiyatlari",
    "politika_faizi.html": "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Temel+Faaliyetler/Para+Politikasi/Merkez+Bankasi+Faiz+Oranlari/1+Hafta+Repo",
    "ufe.html": "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Uretici+Fiyatlari",
}


def getir(url, deneme=4, zaman=90):
    for i in range(deneme):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=zaman) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if i == deneme - 1:
                print(f"  ! başarısız: {url} ({e})", file=sys.stderr)
                return None
            time.sleep(2 * (i + 1))


def yaz(yol, veri):
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_bytes(veri)


def dunya_bankasi():
    for kod in WB_GOSTERGELER:
        url = (f"https://api.worldbank.org/v2/country/{';'.join(ULKELER)}/indicator/{kod}"
               f"?format=json&per_page=5000&date=1960:2026")
        v = getir(url)
        if v:
            yaz(HAM / "worldbank" / f"{kod}.json", v)
            print("WB", kod, len(v))


def imf():
    # IMF DataMapper urllib isteklerini 403 ile geri çeviriyor; curl ile sorunsuz.
    import subprocess
    for kod in IMF_GOSTERGELER:
        url = f"https://www.imf.org/external/datamapper/api/v1/{kod}/{'/'.join(ULKELER)}"
        r = subprocess.run(["curl", "-s", "-f", "-m", "90", url], capture_output=True)
        v = r.stdout if r.returncode == 0 else None
        if v:
            yaz(HAM / "imf" / f"{kod}.json", v)
            print("IMF", kod, len(v))


def ilo():
    for kod in ILO_GOSTERGELER:
        url = f"https://rplumber.ilo.org/data/indicator/?id={kod}&ref_area=TUR&format=.csv"
        v = getir(url)
        if v and len(v) > 200:
            yaz(HAM / "ilostat" / f"{kod}.csv", v)
            print("ILO", kod, len(v))
        else:
            print("ILO yok:", kod)


def eurostat():
    for ad, (tablo, q) in EUROSTAT.items():
        url = f"https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{tablo}?{q}&format=JSON&lang=EN"
        v = getir(url)
        if v and b'"error"' not in v[:200]:
            yaz(HAM / "eurostat" / f"{ad}.json", v)
            print("ESTAT", ad, len(v))
        else:
            print("ESTAT yok:", ad, (v or b"")[:200])


def tcmb():
    for ad, url in TCMB.items():
        v = getir(url)
        if v:
            yaz(HAM / "tcmb" / ad, v)
            print("TCMB", ad, len(v))


def tcmb_kur():
    """Her ayın 15'inden itibaren ilk yayımlanan gösterge kur XML'i (2018-01 ... bugün)."""
    import datetime as dt
    bugun = dt.date.today()
    for yil in range(2018, bugun.year + 1):
        for ay in range(1, 13):
            if dt.date(yil, ay, 15) > bugun:
                break
            hedef = HAM / "tcmb" / "kur" / f"{yil}{ay:02d}.xml"
            if hedef.exists():
                continue
            for gun in range(15, 23):
                url = f"https://www.tcmb.gov.tr/kurlar/{yil}{ay:02d}/{gun:02d}{ay:02d}{yil}.xml"
                v = getir(url, deneme=1, zaman=30)
                if v and v.lstrip().startswith(b"<?xml"):
                    yaz(hedef, v)
                    break
        print("TCMB kur", yil)


if __name__ == "__main__":
    adimlar = sys.argv[1:] or ["dunya_bankasi", "imf", "ilo", "eurostat", "tcmb", "tcmb_kur"]
    for a in adimlar:
        globals()[a]()
    (HAM / "INDIRME_TARIHI.txt").write_text(time.strftime("%Y-%m-%d %H:%M UTC\n", time.gmtime()))
