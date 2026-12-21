#!/usr/bin/env python3
"""Türkiye istihdam (ILOSTAT, TÜİK HİA kaynaklı) ve YZ/katma değer (Eurostat) serilerini indirir.

Çıktı: veriler/ilostat-eurostat-<tarih>/ham/  (her dosya kaynağın döndürdüğü biçimde)
Kullanım: python3 analiz/ilostat_eurostat_indir.py [YYYY-AA-GG]
"""
import datetime as dt
import json
import pathlib
import sys
import time
import urllib.request

KOK = pathlib.Path(__file__).resolve().parent.parent
ILO = "https://rplumber.ilo.org/data/indicator/?id={}&ref_area=TUR&format=.csv"
EST = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{}?{}&format=JSON&lang=EN"

SERILER = {
    "ilo_tur_isco2.csv": ILO.format("EMP_TEMP_SEX_OC2_NB_A"),
    "ilo_tur_sektor_meslek.csv": ILO.format("EMP_TEMP_ECO_OCU_NB_A"),
    "ilo_tur_EMP_TEMP_SEX_ECO_EST_NB_A.csv": ILO.format("EMP_TEMP_SEX_ECO_EST_NB_A"),
    "ilo_tur_EMP_TEMP_SEX_OCU_EST_NB_A.csv": ILO.format("EMP_TEMP_SEX_OCU_EST_NB_A"),
    "ilo_tur_EMP_TEMP_SEX_STE_ECO_NB_A.csv": ILO.format("EMP_TEMP_SEX_STE_ECO_NB_A"),
    "ilo_tur_kazanc_meslek.csv": ILO.format("EAR_EMTA_SEX_OCU_NB_A"),
    "ilostat_tur_EIP_NEET_SEX_RT_A.csv": ILO.format("EIP_NEET_SEX_RT_A"),
    "ilostat_tur_EMP_NIFL_SEX_RT_A.csv": ILO.format("EMP_NIFL_SEX_RT_A"),
    "ilostat_tur_EMP_NIFL_SEX_AGE_RT_A.csv": ILO.format("EMP_NIFL_SEX_AGE_RT_A"),
    "ilostat_tur_EMP_NIFL_SEX_ECO_RT_A.csv": ILO.format("EMP_NIFL_SEX_ECO_RT_A"),
    "ilostat_tur_EMP_NIFL_SEX_OCU_RT_A.csv": ILO.format("EMP_NIFL_SEX_OCU_RT_A"),
    "ilostat_tur_EMP_TEMP_SEX_AGE_OCU_NB_A.csv": ILO.format("EMP_TEMP_SEX_AGE_OCU_NB_A"),
    "eurostat_nama_10_a10.json": EST.format("nama_10_a10", "geo=TR&unit=CP_MNAC&na_item=B1G&na_item=D1"),
    "eurostat_ai_firma.json": EST.format("isoc_eb_ai", "geo=TR&geo=EU27_2020&indic_is=E_AI_TANY&unit=PC_ENT"),
    "eurostat_isoc_eb_ai.json": EST.format("isoc_eb_ai", "geo=TR"),
    "eurostat_isoc_ai_iaiu.json": EST.format("isoc_ai_iaiu", "geo=TR&geo=EU27_2020"),
}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tekir-veri-indir/1.0"})
            with urllib.request.urlopen(req, timeout=180) as r:
                b = r.read()
            json.loads(b) if url.endswith("JSON&lang=EN") else None
            if not url.endswith("JSON&lang=EN") and not b.startswith(b"ref_area,"):
                raise ValueError("ILOSTAT CSV değil")
            return b
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {e}", file=sys.stderr)
            time.sleep(5 * (i + 1))
    return None


if __name__ == "__main__":
    tarih = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    hedef = KOK / "veriler" / f"ilostat-eurostat-{tarih}" / "ham"
    hedef.mkdir(parents=True, exist_ok=True)
    for ad, url in SERILER.items():
        v = getir(url)
        if v:
            (hedef / ad).write_bytes(v)
            print(ad, len(v))
        else:
            print("indirilemedi:", ad)
