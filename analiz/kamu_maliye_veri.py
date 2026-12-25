#!/usr/bin/env python3
"""Kamu maliyesi ayrıntısı veri paketi (21 Aralık 2026).

Kapsam:
  (1) Vergi gelirlerinin yapısı   — OECD Global Revenue Statistics (DF_RSGLOBAL), genel yönetim (S13)
  (2) Harcamaların fonksiyonları  — IMF GFS COFOG (GFS_COFOG), genel yönetim (S13);
                                    OECD ortalaması için OECD Government at a Glance (DF_GOV_COFOG_YU)
  (3) Denge, faiz, borç           — IMF WEO Ekim 2026 (SDMX), IMF Public Finances in Modern History (FPP, DataMapper)

Ülkeler: TR, PL, RO, HU, DE, MX, BR ve OECD ortalaması. Dönem: 2010-…
(IMF WEO projeksiyonları 2027'ye kadar, status="kurum tahmini").

Çıktı: veriler/kamu-maliye-2026-12-21.csv / .json
Kullanım: python analiz/kamu_maliye_veri.py          (indir + işle)
          python analiz/kamu_maliye_veri.py --isle   (yalnız veriler/ham/kamu_maliye/ içinden üret)

Lisans: OECD verisi CC BY 4.0; IMF verisi IMF kullanım koşulları çerçevesinde kaynak gösterilerek alıntı.
"""
import csv
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "kamu_maliye"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-21")
CIKTI = KOK / "veriler" / f"kamu-maliye-{TARIH}"
UA = "tekir-veri-indir/1.0"
TEMA = "Kamu maliyesi ayrıntısı"
BASLANGIC = 2010
WEO_SON = 2027  # WEO projeksiyonlarının alınacağı son yıl

ULKE = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "DEU": "DE", "MEX": "MX", "BRA": "BR", "OECD_REP": "OECD"}
IMF_ULKE = ["TUR", "POL", "ROU", "HUN", "DEU", "MEX", "BRA"]

OECD_API = "https://sdmx.oecd.org/public/rest/data"
IMF_API = "https://api.imf.org/external/sdmx/2.1/data"

# --- (1) Vergi yapısı: OECD Global Revenue Statistics -------------------------------------------
VERGI = {
    "_T": "Toplam vergi geliri (sosyal güvenlik primleri dahil)",
    "T_1100": "Kişisel gelir vergisi (bireylerin gelir, kâr ve sermaye kazançları)",
    "T_1200": "Kurumlar vergisi (şirketlerin gelir, kâr ve sermaye kazançları)",
    "T_2000": "Sosyal güvenlik primleri",
    "T_4000": "Mülkiyet vergileri",
    "T_5000": "Mal ve hizmet vergileri (dolaylı vergiler)",
    "T_5111": "Katma değer vergisi (KDV)",
    "T_5121": "Özel tüketim vergileri (excise)",
}
REV_ANAHTAR = (f"{'+'.join(ULKE)}.TAX_REV.S13.{'+'.join(VERGI)}._T.PT_B1GQ+PT_OTR_SECTOR.A")
REV_URL = f"{OECD_API}/OECD.CTP.TPS,DSD_REV_COMP_GLOBAL@DF_RSGLOBAL,2.1/{REV_ANAHTAR}?startPeriod={BASLANGIC}"

# --- (2) COFOG: IMF GFS (ülkeler) + OECD GaaG (OECD ortalaması) ----------------------------------
COFOG = {
    "TOTOUT": "Toplam harcama",
    "GF01": "Genel kamu hizmetleri",
    "GF0170": "Kamu borç işlemleri (faiz)",
    "GF02": "Savunma",
    "GF03": "Kamu düzeni ve güvenlik",
    "GF04": "Ekonomik işler",
    "GF05": "Çevre koruma",
    "GF06": "İskân ve toplum refahı",
    "GF07": "Sağlık",
    "GF08": "Dinlenme, kültür ve din",
    "GF09": "Eğitim",
    "GF10": "Sosyal koruma",
}
IMF_COFOG_ANAHTAR = (f"{'+'.join(IMF_ULKE)}.S13.G2MF.{'+'.join(k + '_T' for k in COFOG)}.POGDP_PT+POTO_PT.A")
IMF_COFOG_URL = f"{IMF_API}/IMF.STA,GFS_COFOG,11.0.0/{IMF_COFOG_ANAHTAR}?startPeriod={BASLANGIC}"
OECD_COFOG_SON = 2024  # OECD_REP 2025 değerleri az sayıda ülkeye dayanıyor, alınmadı
GF_OECD = [k for k in COFOG if k.startswith("GF") and len(k) == 4]
GAAG_ANAHTAR = f"A.OECD_REP.GE.PT_B1GQ+PT_OTE_S13.S13.{'+'.join(GF_OECD)}.YU.PF"
GAAG_URL = f"{OECD_API}/OECD.GOV.GIP,DSD_GOV_COFOG@DF_GOV_COFOG_YU,1.0/{GAAG_ANAHTAR}?startPeriod={BASLANGIC}"

# --- (3) WEO: denge, borç; FPP: brüt faiz ---------------------------------------------------------
WEO = {
    "GGR_NGDP": "Genel yönetim gelirleri",
    "GGX_NGDP": "Genel yönetim harcamaları",
    "GGXCNL_NGDP": "Genel yönetim toplam dengesi (net borç verme/alma)",
    "GGXONLB_NGDP": "Genel yönetim birincil dengesi (faiz hariç net borç verme/alma)",
    "GGXWDG_NGDP": "Genel yönetim brüt borç stoku",
}
WEO_URL = f"{IMF_API}/IMF.RES,WEO,9.0.0/{'+'.join(IMF_ULKE)}.{'+'.join(WEO)}.A?startPeriod={BASLANGIC}"
FPP_URL = f"https://www.imf.org/external/datamapper/api/v1/ie/{'/'.join(IMF_ULKE)}"

DOSYA = {
    "oecd_vergi.csv": (REV_URL, "application/vnd.sdmx.data+csv; charset=utf-8"),
    "oecd_cofog_oecd_ort.csv": (GAAG_URL, "application/vnd.sdmx.data+csv; charset=utf-8"),
    "imf_gfs_cofog.csv": (IMF_COFOG_URL, "application/vnd.sdmx.data+csv;version=1.0.0"),
    "imf_weo.csv": (WEO_URL, "application/vnd.sdmx.data+csv;version=1.0.0"),
    "imf_fpp_ie.json": (FPP_URL, None),
}

KAYNAK_URL = {
    "vergi": "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_REV_COMP_GLOBAL%40DF_RSGLOBAL&df[ag]=OECD.CTP.TPS",
    "gaag": "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_GOV_COFOG%40DF_GOV_COFOG_YU&df[ag]=OECD.GOV.GIP",
    "cofog": "https://data.imf.org/en/datasets/IMF.STA:GFS_COFOG",
    "weo": "https://data.imf.org/en/datasets/IMF.RES:WEO",
    "fpp": "https://www.imf.org/external/datamapper/ie@FPP",
}


def getir(url, kabul=None, zaman=180):
    """Önce urllib, olmazsa curl (IMF bazen urllib'i 403 ile reddediyor)."""
    bas = {"User-Agent": UA}
    if kabul:
        bas["Accept"] = kabul
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=bas), timeout=zaman) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            # IMF DataMapper özel User-Agent'ı 403'lüyor; curl'ü önce bizim UA ile, sonra varsayılan UA ile dene
            for ua in (["-A", UA], []):
                komut = ["curl", "-s", "-f", "-m", str(zaman)] + ua
                if kabul:
                    komut += ["-H", f"Accept: {kabul}"]
                r = subprocess.run(komut + [url], capture_output=True)
                if r.returncode == 0 and r.stdout:
                    return r.stdout
            print(f"  ! deneme {i + 1}: {url[:110]} … {e}", file=sys.stderr)
            time.sleep(3)
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    kayit = {"indirme_tarihi": time.strftime("%Y-%m-%d %H:%M"), "dosyalar": {}}
    for ad, (url, kabul) in DOSYA.items():
        if "oecd.org" in url:
            time.sleep(2.5)  # OECD istek sınırı
        v = getir(url, kabul)
        if not v or v.strip().startswith(b"NoRecordsFound") or len(v) < 100:
            print("YOK", ad, (v or b"")[:120])
            continue
        (HAM / ad).write_bytes(v)
        kayit["dosyalar"][ad] = {"url": url, "bayt": len(v)}
        print("indirildi", ad, len(v))
    (HAM / "indirme.json").write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")


satirlar = []


def ekle(indicator, region, period, value, unit, status, source, url, note):
    if value is None or pd.isna(value):
        return
    satirlar.append(dict(indicator=indicator, region=region, period=str(int(period)), value=round(float(value), 4),
                         unit=unit, status=status, source=source, source_url=url, note=note, tema=TEMA))


def isle_vergi():
    f = HAM / "oecd_vergi.csv"
    if not f.exists():
        print("vergi ham dosyası yok", file=sys.stderr)
        return
    d = pd.read_csv(f, encoding="utf-8")
    d = d[d.OBS_VALUE.notna() & (d.TIME_PERIOD >= BASLANGIC)]
    for r in d.itertuples():
        ad = VERGI[r.STANDARD_REVENUE]
        if r.UNIT_MEASURE == "PT_B1GQ":
            ind, birim = f"{ad}, GSYH'ye oran", "% GSYH"
        else:
            if r.STANDARD_REVENUE == "_T":
                continue  # toplamın kendi içindeki payı = 100
            ind, birim = f"{ad}, toplam vergi gelirindeki pay", "% toplam vergi geliri"
        not_ = f"OECD kodu {r.STANDARD_REVENUE}; genel yönetim (S13)"
        if r.REF_AREA == "OECD_REP":
            not_ += "; OECD ülkelerinin basit ortalaması"
        ekle(ind, ULKE[r.REF_AREA], r.TIME_PERIOD, r.OBS_VALUE, birim, "gerçekleşme",
             "OECD Global Revenue Statistics (CC BY 4.0)", KAYNAK_URL["vergi"], not_)


def isle_cofog():
    f = HAM / "imf_gfs_cofog.csv"
    if f.exists():
        d = pd.read_csv(f, encoding="utf-8", low_memory=False)
        d = d[d.OBS_VALUE.notna() & (d.TIME_PERIOD >= BASLANGIC)]
        for r in d.itertuples():
            kod = r.INDICATOR[:-2]  # "_T" soneki
            ad = COFOG[kod]
            if r.TYPE_OF_TRANSFORMATION == "POGDP_PT":
                ind, birim = f"Genel yönetim harcaması: {ad}, GSYH'ye oran", "% GSYH"
            else:
                if kod == "TOTOUT":
                    continue
                ind, birim = f"Genel yönetim harcaması: {ad}, toplam harcamadaki pay", "% toplam harcama"
            not_ = f"COFOG {kod}; GFSM 2014, genel yönetim (S13)"
            ekle(ind, ULKE[r.COUNTRY], r.TIME_PERIOD, r.OBS_VALUE, birim, "gerçekleşme",
                 "IMF Government Finance Statistics, COFOG (kaynak gösterilerek alıntı)", KAYNAK_URL["cofog"], not_)
    else:
        print("IMF COFOG ham dosyası yok", file=sys.stderr)
    f = HAM / "oecd_cofog_oecd_ort.csv"
    if f.exists():
        d = pd.read_csv(f, encoding="utf-8")
        d = d[d.OBS_VALUE.notna() & (d.TIME_PERIOD >= BASLANGIC) & (d.TIME_PERIOD <= OECD_COFOG_SON)]
        for r in d.itertuples():
            ad = COFOG[r.EXPENDITURE]
            if r.UNIT_MEASURE == "PT_B1GQ":
                ind, birim = f"Genel yönetim harcaması: {ad}, GSYH'ye oran", "% GSYH"
            else:
                ind, birim = f"Genel yönetim harcaması: {ad}, toplam harcamadaki pay", "% toplam harcama"
            not_ = (f"COFOG {r.EXPENDITURE}; OECD ortalaması (Government at a Glance yıllık güncelleme, SNA 2008 "
                    "ulusal hesaplar); ülke değerleri IMF GFS'den, kaynak farkına dikkat")
            if r.OBS_STATUS == "P":
                not_ += "; geçici değer"
            ekle(ind, "OECD", r.TIME_PERIOD, r.OBS_VALUE, birim, "gerçekleşme",
                 "OECD Government at a Glance (CC BY 4.0)", KAYNAK_URL["gaag"], not_)


def isle_weo():
    f = HAM / "imf_weo.csv"
    if not f.exists():
        print("WEO ham dosyası yok", file=sys.stderr)
        return
    d = pd.read_csv(f, encoding="utf-8", low_memory=False)
    d = d[d.OBS_VALUE.notna() & (d.TIME_PERIOD >= BASLANGIC) & (d.TIME_PERIOD <= WEO_SON)]
    son_gercek = d.groupby("COUNTRY").LATEST_ACTUAL_ANNUAL_DATA.max().to_dict()
    kaynak = "IMF World Economic Outlook, Ekim 2026 (kaynak gösterilerek alıntı)"

    def durum(ulke, yil):
        s = son_gercek.get(ulke)
        return "kurum tahmini" if (pd.notna(s) and yil > s) else "gerçekleşme"

    for r in d.itertuples():
        s = son_gercek.get(r.COUNTRY)
        ekle(f"{WEO[r.INDICATOR]}, GSYH'ye oran", ULKE[r.COUNTRY], r.TIME_PERIOD, r.OBS_VALUE, "% GSYH",
             durum(r.COUNTRY, r.TIME_PERIOD), kaynak, KAYNAK_URL["weo"],
             f"WEO kodu {r.INDICATOR}; son gerçekleşme yılı {int(s) if pd.notna(s) else '?'}")
    # Türetilmiş net faiz: birincil denge − toplam denge
    p = d.pivot_table(index=["COUNTRY", "TIME_PERIOD"], columns="INDICATOR", values="OBS_VALUE")
    if {"GGXONLB_NGDP", "GGXCNL_NGDP"} <= set(p.columns):
        for (ulke, yil), r in p.iterrows():
            v = r["GGXONLB_NGDP"] - r["GGXCNL_NGDP"]
            ekle("Genel yönetim net faiz ödemeleri (türetilmiş), GSYH'ye oran", ULKE[ulke], yil, v, "% GSYH",
                 durum(ulke, yil), kaynak, KAYNAK_URL["weo"],
                 "Türetilmiş: GGXONLB_NGDP − GGXCNL_NGDP (net faiz = ödenen − alınan faiz)")


def isle_fpp():
    f = HAM / "imf_fpp_ie.json"
    if not f.exists():
        print("FPP ham dosyası yok", file=sys.stderr)
        return
    v = json.loads(f.read_text(encoding="utf-8")).get("values", {}).get("ie", {})
    for ulke in IMF_ULKE:
        for yil, deger in v.get(ulke, {}).items():
            if int(yil) >= BASLANGIC:
                ekle("Kamu borcu brüt faiz ödemeleri, GSYH'ye oran", ULKE[ulke], yil, deger, "% GSYH", "gerçekleşme",
                     "IMF Public Finances in Modern History (FPP), DataMapper (kaynak gösterilerek alıntı)",
                     KAYNAK_URL["fpp"], "FPP kodu ie; kapsam ülkeye göre genel/merkezi yönetim olabilir")


def yaz():
    df = pd.DataFrame(satirlar, columns=["indicator", "region", "period", "value", "unit", "status", "source",
                                         "source_url", "note", "tema"])
    df = df.sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    assert tekrar == 0, f"{tekrar} tekrar satır"
    assert df.value.notna().all()
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Kamu maliyesi ayrıntısı: vergi yapısı, harcamaların fonksiyonel dağılımı, faiz ve denge",
         "tarih": TARIH, "satir": len(df), "sema": list(df.columns), "veri": df.to_dict("records")},
        ensure_ascii=False), encoding="utf-8")
    print(f"yazıldı: {CIKTI}.csv / .json — {len(df)} satır")
    print(df.groupby(["region"]).size().to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    isle_vergi()
    isle_cofog()
    isle_weo()
    isle_fpp()
    yaz()
