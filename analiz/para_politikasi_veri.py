#!/usr/bin/env python3
"""Para politikası ve aktarım veri paketi (21 Aralık 2026).

Türkiye ve karşılaştırma ülkeleri (BR, MX, PL, HU, ZA, CO, CL, ID, IN, US, XM=Euro Bölgesi) için
BIS Data Portal'dan (stats.bis.org SDMX REST API v2) şu seriler:
  - Merkez bankası politika faizi (WS_CBPOL, günlük -> ay sonu değeri bu betikte hesaplanır)
  - TÜFE yıllık değişim (WS_LONG_CPI, aylık, birim 771 = yıllık % değişim)
  - Nominal döviz kuru, ulusal para / ABD doları, aylık ortalama (WS_XRU, COLLECTION=A)
  - Merkez bankası toplam varlıkları (WS_CBTA; aylık ulusal para ve USD, çeyreklik GSYH %)
  - Reel politika faizi (ex post) = ay sonu politika faizi - aynı ayın yıllık TÜFE'si (kurum hesaplaması)

Çıktı : veriler/para-politikasi-2026-12-21.csv / .json  (şema ekonomi-ek ile aynı, `tema` dahil)
Ham   : veriler/ham/para_politikasi/
Kullanım:
  python analiz/para_politikasi_veri.py          # indir + işle
  python analiz/para_politikasi_veri.py --isle   # yalnız ham klasörden üret

Kaynak: Bank for International Settlements (BIS), https://data.bis.org — BIS kullanım koşulları
(https://www.bis.org/terms_conditions.htm) kaynak gösterilerek yeniden kullanıma izin verir.
"""
import calendar
import csv
import datetime as dt
import json
import pathlib
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "para_politikasi"
TARIH = "2026-12-21"
CIKTI = KOK / "veriler" / f"para-politikasi-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
API = "https://stats.bis.org/api/v2/data/dataflow/BIS/{akis}/1.0/{anahtar}"
TEMA = "Para politikası ve aktarım"
SEMA = ["indicator", "region", "period", "value", "unit", "status", "source", "source_url", "note", "tema"]

BOLGELER = ["TR", "BR", "MX", "PL", "HU", "ZA", "CO", "CL", "ID", "IN", "US", "XM"]
B = "+".join(BOLGELER)
BASLA_AY = "2015-01"

# ad: (akış, anahtar, ek sorgu)
INDIRMELER = {
    "cbpol_gunluk": ("WS_CBPOL", f"D.{B}", "startPeriod=2015-01-01&detail=dataonly"),
    "cbpol_aylik": ("WS_CBPOL", f"M.{B}", "startPeriod=2015-01&detail=dataonly"),  # BIS ay sonu serisi (çapraz kontrol)
    "cbpol_meta": ("WS_CBPOL", f"M.{B}", "startPeriod=2026-11&endPeriod=2026-11"),  # faiz tanımları (COMPILATION)
    "tufe": ("WS_LONG_CPI", f"M.{B}.771", "startPeriod=2015-01&detail=dataonly"),
    "kur": ("WS_XRU", f"M.{B}..A", "startPeriod=2015-01&detail=dataonly"),
    "cbta_aylik": ("WS_CBTA", f"M.{B}.B.XDC+USD..N", "startPeriod=2015-01&detail=dataonly"),
    "cbta_ceyrek": ("WS_CBTA", f"Q.{B}.B.XDF_R_B1GQ..N", "startPeriod=2015-Q1&detail=dataonly"),
}


def url_of(akis, anahtar, ek):
    return API.format(akis=akis, anahtar=anahtar) + f"?{ek}&format=csv"


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  hata ({i + 1}/{deneme}): {e}", file=sys.stderr)
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"indirilemedi: {url}")


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    gunluk = []
    for ad, (akis, anahtar, ek) in INDIRMELER.items():
        u = url_of(akis, anahtar, ek)
        print(f"indiriliyor: {ad}  {u}")
        veri = getir(u)
        if not veri.lstrip().startswith(b"FREQ"):
            raise RuntimeError(f"{ad}: beklenmeyen yanıt: {veri[:200]!r}")
        (HAM / f"{ad}.csv").write_bytes(veri)
        gunluk.append(f"{ad}\t{len(veri)} bayt\t{u}")
        time.sleep(1)
    zaman = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (HAM / "INDIRME.txt").write_text(f"indirme zamanı: {zaman}\n" + "\n".join(gunluk) + "\n", encoding="utf-8")


def oku(ad):
    return pd.read_csv(HAM / f"{ad}.csv", encoding="utf-8", dtype={"TIME_PERIOD": str})


def bolge_url(ad, bolge):
    akis, anahtar, ek = INDIRMELER[ad]
    parca = anahtar.split(".")
    parca[1] = bolge
    return url_of(akis, ".".join(parca), ek.replace("&detail=dataonly", ""))


def isle():
    satirlar = []

    def ekle(ind, reg, per, val, unit, status, url, note):
        if val is None or pd.isna(val):
            return
        satirlar.append({"indicator": ind, "region": reg, "period": per, "value": float(val), "unit": unit,
                         "status": status, "source": "BIS Data Portal", "source_url": url, "note": note, "tema": TEMA})

    # --- Politika faizi: günlükten ay sonu ---
    meta = oku("cbpol_meta").drop_duplicates("REF_AREA").set_index("REF_AREA")["COMPILATION"].to_dict()
    g = oku("cbpol_gunluk").dropna(subset=["OBS_VALUE"])
    g["tarih"] = pd.to_datetime(g["TIME_PERIOD"])
    g = g[g["tarih"] >= f"{BASLA_AY}-01"].sort_values(["REF_AREA", "tarih"])
    g["ay"] = g["tarih"].dt.strftime("%Y-%m")
    ay_sonu = g.groupby(["REF_AREA", "ay"]).tail(1)
    bis_m = oku("cbpol_aylik").dropna(subset=["OBS_VALUE"])
    bis_m = bis_m.set_index(["REF_AREA", "TIME_PERIOD"])["OBS_VALUE"].to_dict()
    politika = {}
    uyumsuz = []
    for _, r in ay_sonu.iterrows():
        reg, ay, val = r.REF_AREA, r.ay, round(float(r.OBS_VALUE), 4)
        tanim = str(meta.get(reg, "")).strip()
        not_ = f"BIS WS_CBPOL günlük serinin ay içindeki son gözlemi ({r.tarih:%Y-%m-%d}). Faiz tanımı (BIS): {tanim}"
        yil, a = map(int, ay.split("-"))
        son_gun = dt.date(yil, a, calendar.monthrange(yil, a)[1])
        if (reg, ay) not in bis_m:
            not_ = (f"AY TAMAMLANMAMIŞ OLABİLİR: BIS aylık serisinde henüz yok; günlük serinin {r.tarih:%Y-%m-%d} "
                    f"tarihli son gözlemi (ay sonu {son_gun}). " + not_)
        elif abs(bis_m[(reg, ay)] - val) > 1e-6:
            uyumsuz.append((reg, ay, val, bis_m[(reg, ay)]))
        politika[(reg, ay)] = val
        ekle("Merkez bankası politika faizi (ay sonu)", reg, ay, val, "%", "gerçekleşme",
             bolge_url("cbpol_gunluk", reg), not_)
    if uyumsuz:
        print(f"UYARI: günlükten türetilen ay sonu ile BIS aylık serisi {len(uyumsuz)} noktada farklı; ilk 5: {uyumsuz[:5]}")
    else:
        print("kontrol: günlükten türetilen ay sonu değerleri BIS aylık (ay sonu) serisiyle örtüşen tüm aylarda aynı")

    # --- TÜFE yıllık ---
    t = oku("tufe").dropna(subset=["OBS_VALUE"])
    tufe = {}
    for _, r in t.iterrows():
        if r.TIME_PERIOD < BASLA_AY:
            continue
        val = round(float(r.OBS_VALUE), 4)
        tufe[(r.REF_AREA, r.TIME_PERIOD)] = val
        ekle("TÜFE yıllık enflasyon", r.REF_AREA, r.TIME_PERIOD, val, "% (yıllık değişim)", "gerçekleşme",
             bolge_url("tufe", r.REF_AREA),
             "BIS WS_LONG_CPI, birim 771 (bir önceki yılın aynı ayına göre % değişim); ulusal kaynaklardan BIS derlemesi")

    # --- Reel politika faizi (ex post) ---
    for (reg, ay), pf in sorted(politika.items()):
        if (reg, ay) in tufe:
            ekle("Reel politika faizi (ex post)", reg, ay, round(pf - tufe[(reg, ay)], 4), "% (yüzde puan farkı)",
                 "kurum hesaplaması", bolge_url("cbpol_gunluk", reg),
                 "Kurum hesaplaması: ay sonu politika faizi (BIS WS_CBPOL) eksi aynı ayın yıllık TÜFE'si "
                 "(BIS WS_LONG_CPI); ex post, basit fark (Fisher düzeltmesi yok)")

    # --- Nominal kur ---
    k = oku("kur").dropna(subset=["OBS_VALUE"])
    for _, r in k.iterrows():
        if r.REF_AREA == "US" or r.TIME_PERIOD < BASLA_AY:
            continue  # USD/USD = 1, anlamsız
        ekle("Nominal döviz kuru, ulusal para / ABD doları (aylık ortalama)", r.REF_AREA, r.TIME_PERIOD,
             round(float(r.OBS_VALUE), 6), f"{r.CURRENCY} / USD", "gerçekleşme", bolge_url("kur", r.REF_AREA),
             "BIS WS_XRU, COLLECTION=A (dönem içi gözlemlerin ortalaması); 1 USD karşılığı ulusal para birimi; "
             "artış ulusal paranın değer kaybıdır")

    # --- Merkez bankası toplam varlıkları ---
    c = oku("cbta_aylik").dropna(subset=["OBS_VALUE"])
    for _, r in c.iterrows():
        if r.TIME_PERIOD < BASLA_AY:
            continue
        if r.UNIT_MEASURE == "XDC":
            ind, unit = "Merkez bankası toplam varlıkları, ulusal para", f"milyar {r.CURRENCY}"
        else:
            ind, unit = "Merkez bankası toplam varlıkları, ABD doları", "milyar USD"
        ekle(ind, r.REF_AREA, r.TIME_PERIOD, round(float(r.OBS_VALUE), 3), unit, "gerçekleşme",
             bolge_url("cbta_aylik", r.REF_AREA),
             f"BIS WS_CBTA, BIS-spliced seri, kırılma düzeltmesiz (TRANSFORMATION=N), birim {r.UNIT_MEASURE}")
        if r.REF_AREA == "US" and r.UNIT_MEASURE == "XDC":  # ABD için USD = ulusal para
            ekle("Merkez bankası toplam varlıkları, ABD doları", "US", r.TIME_PERIOD, round(float(r.OBS_VALUE), 3),
                 "milyar USD", "gerçekleşme", bolge_url("cbta_aylik", "US"),
                 "BIS WS_CBTA, ulusal para (USD) serisi; BIS-spliced, kırılma düzeltmesiz (TRANSFORMATION=N)")
    q = oku("cbta_ceyrek").dropna(subset=["OBS_VALUE"])
    for _, r in q.iterrows():
        if r.TIME_PERIOD < "2015-Q1":
            continue
        ekle("Merkez bankası toplam varlıkları, GSYH %", r.REF_AREA, r.TIME_PERIOD, round(float(r.OBS_VALUE), 4),
             "% GSYH", "gerçekleşme", bolge_url("cbta_ceyrek", r.REF_AREA),
             "BIS WS_CBTA, çeyreklik, BIS-spliced, kırılma düzeltmesiz (TRANSFORMATION=N); GSYH paydası BIS")

    df = pd.DataFrame(satirlar, columns=SEMA)
    df = df.sort_values(["indicator", "region", "period"]).reset_index(drop=True)

    # --- Doğrulama ---
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    bos = df[["indicator", "region", "period", "value", "unit", "status", "source", "source_url", "tema"]].isna().sum().sum()
    assert tekrar == 0, f"tekrar eden anahtar: {tekrar}"
    assert bos == 0, f"boş değer: {bos}"

    CIKTI.parent.mkdir(parents=True, exist_ok=True)
    with open(f"{CIKTI}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_NONNUMERIC)
        w.writerow(SEMA)
        for r in df.itertuples(index=False):
            w.writerow(list(r))
    kayit = df.to_dict(orient="records")
    with open(f"{CIKTI}.json", "w", encoding="utf-8") as f:
        json.dump({"baslik": "Para politikası ve aktarım veri paketi (BIS)", "tarih": TARIH, "satir": len(kayit),
                   "sema": SEMA, "veri": kayit}, f, ensure_ascii=False)
    print(f"yazıldı: {CIKTI}.csv / .json — {len(df)} satır")
    print(df.groupby(["indicator"]).agg(n=("value", "size"), bolge=("region", "nunique"),
                                        ilk=("period", "min"), son=("period", "max")).to_string())
    return df


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    isle()
