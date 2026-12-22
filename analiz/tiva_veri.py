#!/usr/bin/env python3
"""İhracatta katma değer (OECD TiVA) veri paketi.

Kullanım: python analiz/tiva_veri.py          (indir + işle)
          python analiz/tiva_veri.py --isle   (yalnız veriler/ham/tiva/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-21)
Çıktı: veriler/tiva-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/tiva/ (kaynak CSV'leri; yalnız sabit DATAFLOW sütunu atılır, satırlar sıralanır)

Kaynaklar (OECD veri koşulu: atıfla her amaçla yeniden kullanım; ayrıntı paketin md dosyasında):
  - OECD Trade in Value Added (TiVA) 2026 baskısı, 1995-2024, akış sürümü 1.2
    (Aralık 2026 revizyonundan önceki sürüm; 1.3 tanımı yayımlandı, verisi 22.12.2026'da SDMX'te henüz yoktu)
    (DSD_TIVA_MAINLV@DF_MAINLV düzeyler, DSD_TIVA_MAINSH@DF_MAINSH paylar, DSD_TIVA_EXGRVA@DF_EXGRVA katma değerin kökeni)
    Bu akışlar sdmx.oecd.org/sti-public ucundan sunulur; /public ucu yalnız başlıkları listeler.
  - OECD Trade in Employment (TiM) 2025 baskısı, 1995-2022 (DSD_TIM_2025@DF_TIM_2025)
"""
import csv
import io
import json
import os
import pathlib
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "tiva"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-21")
CIKTI = KOK / "veriler" / f"tiva-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "İhracatta katma değer"

ULKE = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "MEX": "MX", "DEU": "DE", "ITA": "IT", "ESP": "ES", "CZE": "CZ",
        "KOR": "KR", "VNM": "VN", "CHN": "CN", "EU27_2020": "EU27_2020", "OECD": "OECD"}
AB_UYE = {"POL", "ROU", "HUN", "DEU", "ITA", "ESP", "CZE"}
# tüm ülkeler için sektörler
SEKTOR = {"_T": "toplam", "C": "imalat (C)", "C10T12": "gıda, içecek, tütün (C10-12)", "C13T15": "tekstil, giyim, deri (C13-15)",
          "C20": "kimya (C20)", "C22": "kauçuk ve plastik (C22)", "C24": "ana metal (C24)", "C25": "metal ürün (C25)",
          "C26": "bilgisayar ve elektronik (C26)", "C27": "elektrikli teçhizat (C27)", "C28": "makine (C28)",
          "C29": "motorlu taşıtlar (C29)", "GTT": "hizmetler (G-T, inşaat hariç)"}
# yalnız Türkiye için ek sektörler
SEKTOR_TR = {"A": "tarım, orman, balıkçılık (A)", "C19": "rafine petrol ve kok (C19)", "C21": "eczacılık (C21)",
             "C30": "diğer ulaşım araçları (C30)", "H": "ulaştırma ve depolama (H)", "I": "konaklama ve yiyecek (I)"}
TUM_SEKTOR = {**SEKTOR, **SEKTOR_TR}
CEKIRDEK = ("_T", "C")
ORTAK = {"EU27_2020": "AB-27", "DEU": "Almanya", "ITA": "İtalya", "CHN": "Çin", "RUS": "Rusya", "USA": "ABD", "KOR": "Güney Kore",
         "JPN": "Japonya"}
ORTAK_TR = {**ORTAK, "FRA": "Fransa", "GBR": "Birleşik Krallık", "IND": "Hindistan",
            "S3_X": "Batı Asya'nın ayrıca yayımlanmayan ülkeleri (S3_X)"}
KOKEN = ("EU27_2020", "DEU", "CHN", "RUS", "USA")  # imalat ihracatı için köken payı
ENERJI = ("B05_06", "C19", "D")
KOKEN_SEKTOR = ("C13T15", "C24", "C26", "C27", "C28", "C29")

STI = "https://sdmx.oecd.org/sti-public/rest/data/OECD.STI.PIE,"
LV, SH, VA = ("DSD_TIVA_MAINLV@DF_MAINLV,1.2", "DSD_TIVA_MAINSH@DF_MAINSH,1.2", "DSD_TIVA_EXGRVA@DF_EXGRVA,1.2")
TIM = "https://sdmx.oecd.org/public/rest/data/OECD.STI.PIE,DSD_TIM_2025@DF_TIM_2025,1.0"
SON = "?startPeriod=1995&format=csvfile"
SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=StiDisseminateFinalDMZ&df[id]={}&df[ag]=OECD.STI.PIE"
URL = {k: SAYFA.format(v.split(",")[0].replace("@", "%40")) for k, v in (("lv", LV), ("sh", SH), ("va", VA))}
URL["tim"] = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_TIM_2025%40DF_TIM_2025&df[ag]=OECD.STI.PIE"
KAYNAK, KAYNAK_TIM = "OECD TiVA 2026 baskısı", "OECD TiM 2025 baskısı"


def b(*x):
    return "+".join(x)


U, S = b(*ULKE), b(*TUM_SEKTOR)
SORGU = {
    "mainlv_sektor.csv": f"{STI}{LV}/EXGR+EXGR_DVA+EXGR_FVA.{U}.{S}.W..{SON}",
    "mainlv_cekirdek.csv": f"{STI}{LV}/EXGR_DDC+EXGR_IDC+EXGR_RIM+FFD_DVA+VALU.{U}._T+C.W..{SON}",
    "mainsh_sektor.csv": f"{STI}{SH}/EXGR_DVA+EXGR_FVA+EXGR_SERV_DVA+EXGR_SERV_FVA.{U}.{S}.W..{SON}",
    "mainsh_cekirdek.csv": f"{STI}{SH}/EXGR_FNL_DVA+EXGR_INT_DVA+FEXGR_DVA+FFD_DVA.{U}._T+C.W..{SON}",
    "mainsh_koken.csv": f"{STI}{SH}/EXGR_FVA_PSH.{U}._T.{b(*ORTAK_TR)}..{SON}",
    "mainsh_tr_ortak.csv": f"{STI}{SH}/FEXGR_DVA_PSH+EXGR_PSH+FFD_DVA_PSH.TUR._T.{b(*ORTAK_TR)}..{SON}",
    "exgrva_koken.csv": f"{STI}{VA}/EXGRVA.{b('W', *KOKEN, *(u for u in ULKE if u not in KOKEN))}._T.{U}.C..{SON}",
    "exgrva_tr_sektor.csv": f"{STI}{VA}/EXGRVA.{b('W', 'TUR', *KOKEN)}._T.TUR.{b(*KOKEN_SEKTOR)}..{SON}",
    "exgrva_enerji.csv": f"{STI}{VA}/EXGRVA.{b('W', 'RUS', *ULKE)}.{b(*ENERJI)}.{U}._T+C..{SON}",
    "tim.csv": f"{TIM}/EXGR_DEM+FFD_DEM.{U}._T+C.W.PS+PT_EMP.{SON}",
}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:140]} ({e})", file=sys.stderr)
            time.sleep(5 * (i + 1))
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    for ad, url in SORGU.items():
        g = getir(url)
        if not g:
            sys.exit(f"ALINAMADI {ad}")
        d = pd.read_csv(io.BytesIO(g), dtype=str, keep_default_na=False).drop(columns="DATAFLOW")
        d.sort_values(list(d.columns[:-2])).to_csv(HAM / ad, index=False, encoding="utf-8")
        print("indirildi", ad, len(d))
        time.sleep(3)  # OECD hız sınırı
    (HAM / "KAYNAKLAR.txt").write_text(
        time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime())
        + "Sabit DATAFLOW sütunu atıldı, satırlar sıralandı; değerler kaynaktaki gibidir.\n"
        + "\n".join(f"{ad}: {url}" for ad, url in SORGU.items()) + "\n", encoding="utf-8")


satir = []
# TR'de yıldan yıla 10 puanı aşan yerli pay sıçramaları (kaynakta bayrak yok)
KIRILMA = {"C19": "1997-1999 ve 2010-2011", "C20": "2021-2022", "C22": "2021-2022", "C24": "2020-2022", "C26": "2009-2010"}


def ekle(ind, u, per, val, unit, kay, note, turet=False, tim=False):
    satir.append(dict(indicator=ind, region=ULKE[u], period=str(per), value=round(float(val), 4), unit=unit,
                      status="tahmin (türetilmiş)" if turet else "tahmin", source=KAYNAK_TIM if tim else KAYNAK,
                      source_url=URL[kay], note=note, tema=TEMA))


def dikkat(u, a, pay=False):
    """KIRILMA sektörlerinin Türkiye satırlarına eklenecek uyarı."""
    if u != "TUR" or a not in KIRILMA:
        return ""
    ne = "" if pay else "bu sektörün yerli katma değer payında "
    return f"; DİKKAT: {ne}{KIRILMA[a]} arasında ani sıçrama (kaynakta bayrak yok)"


def oku(ad, carpan=False):
    d = pd.read_csv(HAM / ad, encoding="utf-8")
    d = d[d["OBS_VALUE"].notna()].copy()
    if carpan:  # milyon dolara çevir
        d["OBS_VALUE"] = d["OBS_VALUE"] * 10.0 ** (d["UNIT_MULT"].fillna(0).astype(int) - 6)
    return d


def sozluk(d, *kol):
    return d.set_index([*kol, "TIME_PERIOD"])["OBS_VALUE"].to_dict()


def yukle():
    kol = ("MEASURE", "REF_AREA", "ACTIVITY")
    lv = {**sozluk(oku("mainlv_sektor.csv", True), *kol), **sozluk(oku("mainlv_cekirdek.csv", True), *kol)}
    sh = {**sozluk(oku("mainsh_sektor.csv"), *kol), **sozluk(oku("mainsh_cekirdek.csv"), *kol)}
    vk = ("VALUE_ADDED_SOURCE_AREA", "VALUE_ADDED_SOURCE_ACTIVITY", "EXPORTING_AREA", "EXPORTING_ACTIVITY")
    va = {}
    for ad in ("exgrva_koken.csv", "exgrva_tr_sektor.csv", "exgrva_enerji.csv"):
        va.update(sozluk(oku(ad, True), *vk))
    return lv, sh, va


def ic_ortak(u, p):
    """Ortak, ihracatçının kendisi ya da ihracatçı birliğin içinde mi? (satır anlamsız / iç akış)"""
    return u == p or (u == "EU27_2020" and p in ("DEU", "ITA", "FRA")) \
        or (u == "OECD" and p in ("EU27_2020", "DEU", "ITA", "FRA", "USA", "KOR", "JPN", "GBR"))


def isle_ana(lv, sh):
    usd = "milyon ABD doları (cari)"
    tutar = {"EXGR": "Brüt ihracat", "EXGR_DVA": "İhracattaki yerli katma değer", "EXGR_FVA": "İhracattaki yabancı katma değer"}
    for (m, u, a, y), v in lv.items():
        sek = TUM_SEKTOR[a]
        if m in tutar and (a in CEKIRDEK or (u == "TUR" and m != "EXGR_FVA")):
            ekle(f"{tutar[m]}: {sek}", u, y, v, usd, "lv", f"MAINLV {m}/{a}" + dikkat(u, a))
        if m == "FFD_DVA":
            ekle(f"Yabancı nihai talepteki yerli katma değer: {sek}", u, y, v, usd, "lv",
                 f"MAINLV {m}/{a}; {'katma değeri üreten sektör' if a == 'C' else 'tüm sektörler'}")
        t = lv.get(("EXGR", u, a, y))
        if m in ("EXGR_DDC", "EXGR_IDC") and t:
            ad = "doğrudan (ihracatçı sektörün kendi)" if m == "EXGR_DDC" else "dolaylı (yerli tedarikçilerden)"
            ekle(f"İhracatta yerli katma değer payı, {ad}: {sek}", u, y, 100 * v / t, "% (sektörün brüt ihracatı)", "lv",
                 f"MAINLV {m}/EXGR, {a}", True)
        if m == "EXGR" and u == "TUR" and a != "_T":
            ekle(f"Brüt ihracatta sektör payı: {sek}", u, y, 100 * v / lv[("EXGR", u, "_T", y)], "% (toplam brüt ihracat)",
                 "lv", f"MAINLV EXGR {a}/_T" + dikkat(u, a), True)
        if m == "EXGR_DVA" and u == "TUR" and a != "_T":
            ekle(f"İhracattaki yerli katma değerde ihracatçı sektör payı: {sek}", u, y,
                 100 * v / lv[("EXGR_DVA", u, "_T", y)], "% (ihracattaki toplam yerli katma değer)", "lv",
                 f"MAINLV EXGR_DVA {a}/_T" + dikkat(u, a), True)
    be = "% (sektörün brüt ihracatı)"
    for (m, u, a, y), v in sh.items():
        sek, nt = TUM_SEKTOR[a], f"MAINSH {m}/{a}"
        if m == "EXGR_DVA" and (a in SEKTOR or u == "TUR"):
            ekle(f"İhracatta yerli katma değer payı: {sek}", u, y, v, be, "sh", nt + dikkat(u, a, True))
        elif m == "EXGR_FVA" and a in CEKIRDEK:
            ekle(f"İhracatta yabancı katma değer payı (geri GVC katılımı): {sek}", u, y, v, be, "sh", nt)
        elif m in ("EXGR_SERV_DVA", "EXGR_SERV_FVA") and (a in CEKIRDEK or u == "TUR"):
            ad = "yerli" if m == "EXGR_SERV_DVA" else "yabancı"
            nt += "; hizmetler inşaat dahil (F-T)" + dikkat(u, a)
            ekle(f"İhracatta {ad} hizmet katma değeri payı: {sek}", u, y, v, be, "sh", nt)
        elif m in ("EXGR_FNL_DVA", "EXGR_INT_DVA") and a == "_T":
            ad = "nihai" if m == "EXGR_FNL_DVA" else "ara"
            ekle(f"Yerli katma değerin {ad} ürün ihracatındaki kısmı: {sek}", u, y, v, be, "sh", nt)
        elif m == "FEXGR_DVA" and a == "_T":
            bt = "% (toplam brüt ihracat)"
            ekle("İleri GVC katılımı (yabancı ihracattaki yerli katma değer): toplam", u, y, v, bt, "sh", nt)
            g = sh.get(("EXGR_FVA", u, a, y))
            if g is not None:
                ekle("Toplam GVC katılımı (geri + ileri): toplam", u, y, v + g, bt, "sh", "MAINSH EXGR_FVA + FEXGR_DVA, _T", True)
        elif m == "FFD_DVA":
            ekle(f"Katma değerin yabancı nihai talebe giden payı: {sek}", u, y, v, "% (sektörün katma değeri)", "sh", nt)


def isle_ortak():
    bt = "% (toplam brüt ihracat)"
    for r in oku("mainsh_koken.csv").itertuples():
        u, p = r.REF_AREA, r.COUNTERPART_AREA
        if not ic_ortak(u, p) and (p in ORTAK or u == "TUR"):
            ekle(f"Toplam ihracattaki yabancı katma değerin kökeni: {ORTAK_TR[p]}", u, r.TIME_PERIOD, r.OBS_VALUE, bt, "sh",
                 f"MAINSH EXGR_FVA_PSH/_T/{p}" + ("; AB-27'de ülkenin kendisi hariç" if p == "EU27_2020" and u in AB_UYE else ""))
    ad = {"FEXGR_DVA_PSH": ("İleri GVC katılımında ihracatçı ortak", bt),
          "EXGR_PSH": ("Brüt ihracatta varış ülkesi payı", bt),
          "FFD_DVA_PSH": ("Yabancı nihai talepteki yerli katma değerde nihai talep ülkesi payı",
                          "% (yabancı nihai talepteki yerli katma değer)")}
    for r in oku("mainsh_tr_ortak.csv").itertuples():
        i, bi = ad[r.MEASURE]
        ekle(f"{i}: {ORTAK_TR[r.COUNTERPART_AREA]}", "TUR", r.TIME_PERIOD, r.OBS_VALUE, bi, "sh",
             f"MAINSH {r.MEASURE}/_T/{r.COUNTERPART_AREA}")


def isle_koken(lv, va):
    for (p, k, u, a, y), v in sorted(va.items()):
        t = lv.get(("EXGR", u, a, y))
        if not t:
            continue
        if k == "_T" and p in KOKEN and not ic_ortak(u, p) and (a == "C" or u == "TUR"):
            uye = p == "EU27_2020" and u in AB_UYE
            x = v - va[(u, k, u, a, y)] if uye else v
            ekle(f"Sektör ihracatındaki yabancı katma değerin kökeni, {TUM_SEKTOR[a]}: {ORTAK[p]}", u, y, 100 * x / t,
                 "% (sektörün brüt ihracatı)", "va", f"EXGRVA {p}/_T/{a}, MAINLV EXGR'ye bölündü"
                 + ("; AB-27'de ülkenin kendisi hariç" if uye else "") + dikkat(u, a), True)
        if k == ENERJI[0] and p == "W":
            dis = sum(va[("W", e, u, a, y)] - va[(u, e, u, a, y)] for e in ENERJI)
            nt = f"EXGRVA kaynak sektör {'+'.join(ENERJI)}, ihracatçı {a}"
            be = "% (sektörün brüt ihracatı)"
            ekle(f"İhracatta enerji sektörlerinden gelen yabancı katma değer payı: {TUM_SEKTOR[a]}", u, y, 100 * dis / t, be,
                 "va", nt + "; dünya eksi ülkenin kendisi", True)
            if u == "TUR":
                ekle(f"İhracatta enerji sektörlerinden gelen yerli katma değer payı: {TUM_SEKTOR[a]}", u, y,
                     100 * sum(va[(u, e, u, a, y)] for e in ENERJI) / t, be, "va", nt + "; yerli", True)
                ekle(f"İhracatta Rusya'nın enerji sektörlerinden gelen katma değer payı: {TUM_SEKTOR[a]}", u, y,
                     100 * sum(va[("RUS", e, u, a, y)] for e in ENERJI) / t, be, "va", nt + "; Rusya", True)


def isle_tim():
    ad = {"EXGR_DEM": "Brüt ihracatın içerdiği yerli istihdam", "FFD_DEM": "Yabancı nihai talebin içerdiği yerli istihdam"}
    for r in oku("tim.csv").itertuples():
        kisi = r.UNIT_MEASURE == "PS"
        if r.MEASURE == "EXGR_DEM" and r.ACTIVITY == "C" and not kisi:
            continue  # pay: tedarikçi sektörler dahil istihdam / yalnız imalat istihdamı; %100'ü aşar, yanıltıcı
        if r.MEASURE == "FFD_DEM" and r.ACTIVITY == "C":
            sek = "imalatta çalışanlar (C)"
        else:
            sek = {"_T": "toplam", "C": "imalat ihracatı (C)"}[r.ACTIVITY]
        v = r.OBS_VALUE * 10.0 ** (int(r.UNIT_MULT) - 3) if kisi else r.OBS_VALUE
        ekle(f"{ad[r.MEASURE]}{'' if kisi else ' payı'}: {sek}", r.REF_AREA, r.TIME_PERIOD, v,
             "bin kişi" if kisi else "% (istihdam)", "tim", f"TiM {r.MEASURE}/{r.ACTIVITY}/{r.UNIT_MEASURE}", tim=True)


def karsilastir(lv, sh, va):
    """Tutarlardan hesaplanan payları kaynağın yayımladığı payla karşılaştırır (yüzde puan fark)."""
    fark = {}

    def koy(ad, hesap, yayin, anahtar):
        if hesap is not None and yayin is not None:
            fark.setdefault(ad, []).append((abs(hesap - yayin), anahtar, round(hesap, 3), yayin))

    for (m, u, a, y), v in sh.items():
        t = lv.get(("EXGR", u, a, y))
        if m in ("EXGR_DVA", "EXGR_FVA") and t:
            koy(f"{m}/EXGR", 100 * lv[(m, u, a, y)] / t, v, (u, a, y))
        if m == "FFD_DVA":
            koy("FFD_DVA/VALU", 100 * lv[(m, u, a, y)] / lv[("VALU", u, a, y)], v, (u, a, y))
    for (m, u, a, y), v in lv.items():
        if m == "EXGR" and v:
            koy("(DVA+FVA)/EXGR = 100", 100 * (lv[("EXGR_DVA", u, a, y)] + lv[("EXGR_FVA", u, a, y)]) / v, 100, (u, a, y))
        if m == "EXGR_DDC":
            koy("(DDC+IDC+RIM)/DVA = 100", 100 * (v + lv[("EXGR_IDC", u, a, y)] + lv[("EXGR_RIM", u, a, y)])
                / lv[("EXGR_DVA", u, a, y)], 100, (u, a, y))
    for (p, k, u, a, y), v in va.items():
        if k == "_T" and p == u:
            koy("EXGRVA kendi ülke/EXGR = DVA payı", 100 * v / lv[("EXGR", u, a, y)], sh.get(("EXGR_DVA", u, a, y)), (u, a, y))
    print("Hesaplanan ve yayımlanan pay karşılaştırması (n, 0,01 puandan büyük fark sayısı, en büyük fark):")
    for ad, l in fark.items():
        e = max(l)
        print(f"  {ad}: n={len(l)}, >0,01: {sum(x[0] > 0.01 for x in l)}, en büyük {e[0]:.4f} puan {e[1:]}")


def main():
    if "--isle" not in sys.argv:
        indir()
    lv, sh, va = yukle()
    isle_ana(lv, sh)
    isle_ortak()
    isle_koken(lv, va)
    isle_tim()
    karsilastir(lv, sh, va)
    df = pd.DataFrame(satir)
    df = df.sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    assert tekrar == 0, f"{tekrar} tekrar satır"
    assert not df.isna().any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "İhracatta katma değer veri paketi (OECD TiVA)", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source", "region"]).size())


if __name__ == "__main__":
    main()
