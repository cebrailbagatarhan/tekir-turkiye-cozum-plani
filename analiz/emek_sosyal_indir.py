#!/usr/bin/env python3
"""Emek piyasası kurumları ve sosyal koruma paketinin ham dosyalarını indirir.

Adresler veriler/claude-tr-yurtdisi-emek-sosyal-2026-12-14.md "Yeniden üretme" bölümündekilerle aynıdır.
Çıktı: veriler/ham/emek_sosyal/  (emek_sosyal_paket.py bu klasörü okur)
Kullanım:
  python analiz/emek_sosyal_indir.py
  python -I analiz/emek_sosyal_paket.py veriler/ham/emek_sosyal veriler/claude-tr-yurtdisi-emek-sosyal-<tarih>
"""
import pathlib
import sys
import time
import urllib.request

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "emek_sosyal"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ULKE = "TUR+BRA+POL+ROU+MEX+IDN+HUN+ZAF"

ILO = ["INJ_FATL_ECO_RT_A", "ILR_TUMT_NOC_RT_A", "ILR_CBCT_NOC_RT_A", "SDG_0131_SEX_SOC_RT_A", "SDG_1041_NOC_RT_A"]
OECD = {
    "DF_TW_COMP": "OECD.CTP.TPS,DSD_TAX_WAGES_COMP@DF_TW_COMP,2.1",
    "DF_TUD": "OECD.ELS.SAE,DSD_TUD_CBC@DF_TUD,1.0",
    "DF_CBC": "OECD.ELS.SAE,DSD_TUD_CBC@DF_CBC,1.0",
    "DF_SOCX_AGG": "OECD.ELS.SPD,DSD_SOCX_AGG@DF_SOCX_AGG,1.0",
    "DF_PRR": "OECD.ELS.SPD,DSD_PAG@DF_PRR,1.0",
}
ES_DSKL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_sk_dskl_i21?"
           "geo=TR&geo=PL&geo=RO&geo=HU&geo=DE&geo=EU27_2020&indic_is=I_DSK2_BAB&indic_is=I_DSK2_AB"
           "&ind_type=IND_TOTAL&ind_type=Y16_24&unit=PC_IND&format=JSON&lang=EN")


def getir(url, deneme=4, zaman=180):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=zaman) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url} ({e})", file=sys.stderr)
            time.sleep(5 * (i + 1))
    return None


def yaz(ad, v):
    if v and len(v) > 100:
        (HAM / ad).write_bytes(v)
        print(ad, len(v))
    else:
        print("indirilemedi:", ad)


if __name__ == "__main__":
    HAM.mkdir(parents=True, exist_ok=True)
    for kod in ILO:
        yaz(f"ilo_{kod}.csv", getir(f"https://rplumber.ilo.org/data/indicator/?id={kod}&ref_area={ULKE}&timefrom=2012&format=.csv"))
    for v in ("source", "note_source", "note_indicator"):
        yaz(f"dic_{v}.csv", getir(f"https://rplumber.ilo.org/metadata/dic/?var={v}&format=.csv"))
    for ad, akis in OECD.items():
        yaz(f"oecd_{ad}.csv", getir(f"https://sdmx.oecd.org/public/rest/data/{akis}/all?startPeriod=2012&format=csvfilewithlabels"))
        time.sleep(2)  # OECD hız sınırı
    yaz("es_dskl.json", getir(ES_DSKL))
    (HAM / "INDIRME_TARIHI.txt").write_text(time.strftime("%Y-%m-%d %H:%M UTC\n", time.gmtime()), encoding="utf-8")
