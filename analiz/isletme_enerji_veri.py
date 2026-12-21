#!/usr/bin/env python3
"""İşletme demografisi ve enerji ayrıntısı veri paketi (14 Aralık 2026).

Çıktı: veriler/isletme-enerji-2026-12-14.csv / .json (şema: ekonomi-genis ile aynı, `tema` dahil)
Kullanım: python3 analiz/isletme_enerji_veri.py   (yalnız işleme: --isle)

Kaynak: Eurostat. İşletme demografisi (bd_size) ve enerji istatistikleri (nrg_*) Türkiye için TÜİK ve
Enerji ve Tabii Kaynaklar Bakanlığı verisidir. Hepsi kamuya açık ve kaynak gösterilerek yeniden kullanılabilir.
"""
import csv
import json
import os
import pathlib
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "isletme_enerji"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-14")  # yeni paket: VERI_TARIHI=YYYY-AA-GG
CIKTI = KOK / "veriler" / f"isletme-enerji-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ES_API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
ES_VIEW = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
ULKE = "geo=TR&geo=DE&geo=ES&geo=IT&geo=PL&geo=RO&geo=HU&geo=BG&geo=FR"
ULKE_E = "geo=TR&geo=EU27_2020&geo=DE&geo=PL&geo=IT&geo=ES&geo=EL"
TOPLAM = "nace_r2=B-S_X_O_S94"

BD_ANA = ["ENT_NR", "ENT_BRTH_NR", "ENT_DTH_NR", "ENT_BRTHR_PC", "ENT_DTHR_PC", "ENT_BRTHR_DTHR_PC", "GRW_ENT_PC",
          "EMP_NR", "EMP_BRTHR_PC", "EMP_DTHR_PC", "ENT_BRTH_EMPSIZE_NR"]
SEKTOR = ["B-E", "C", "F", "G", "H", "I", "J", "K", "L", "M", "N"]
SIEC_E = ["TOTAL", "C0000X0350-0370", "G3000", "O4000XBIO", "RA100", "RA200", "RA300", "RA410", "RA420", "N900H",
          "R5110-5150_W6000RI", "W6100_6220"]
SIEC_B = ["TOTAL", "C0000X0350-0370", "O4000XBIO", "G3000", "RA000", "N900H"]
FC = ["FC_E", "FC_IND_E", "FC_TRA_E", "FC_OTH_HH_E", "FC_OTH_CP_E", "FC_OTH_AF_E"]


def q(par, deger):
    return "&".join(f"{par}={d}" for d in deger)


EUROSTAT = {
    "bd_ana": ("bd_size", f"{ULKE}&{TOPLAM}&sizeclas=TOTAL&age=TOTAL&{q('indic_sbs', BD_ANA)}&sinceTimePeriod=2011"),
    "bd_sektor": ("bd_size", f"geo=TR&{q('nace_r2', SEKTOR)}&sizeclas=TOTAL&age=TOTAL&indic_sbs=ENT_NR&indic_sbs=ENT_BRTHR_PC"
                             "&indic_sbs=ENT_DTHR_PC&sinceTimePeriod=2015"),
    "bd_hayatta": ("bd_size", f"{ULKE}&{TOPLAM}&sizeclas=TOTAL&age=Y1&age=Y3&age=Y5&indic_sbs=ENT_SRVL_NR&sinceTimePeriod=2012"),
    "bd_buyukluk": ("bd_size", f"geo=TR&geo=DE&geo=IT&geo=PL&{TOPLAM}&age=TOTAL&sizeclas=0&sizeclas=1-4&sizeclas=5-9&sizeclas=GE10"
                               "&sizeclas=TOTAL&indic_sbs=ENT_NR&indic_sbs=EMP_NR&sinceTimePeriod=2015"),
    "elk_uretim": ("nrg_bal_peh", f"{ULKE_E}&nrg_bal=GEP&unit=GWH&{q('siec', SIEC_E)}&sinceTimePeriod=2010"),
    "elk_aylik": ("nrg_cb_pem", "geo=TR&unit=GWH&sinceTimePeriod=2019-01"),
    "nihai_tuketim": ("nrg_bal_c", f"{ULKE_E}&siec=TOTAL&unit=KTOE&{q('nrg_bal', FC)}&sinceTimePeriod=2010"),
    "birincil": ("nrg_bal_c", f"{ULKE_E}&nrg_bal=GAE&unit=KTOE&{q('siec', SIEC_B)}&sinceTimePeriod=2010"),
}

satirlar = []
GEOAD = {"EU27_2020": "AB-27"}


def getir(url, zaman=180):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=zaman) as r:
                v = r.read()
            if b"ASYNCHRONOUS_RESPONSE" in v[:300]:
                time.sleep(20)
                continue
            return v
        except Exception as e:  # noqa: BLE001
            if i == 3:
                print("  !", url[:120], e, file=sys.stderr)
            time.sleep(5)
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    for ad, (tablo, qs) in EUROSTAT.items():
        v = getir(f"{ES_API}/{tablo}?{qs}&format=JSON&lang=EN")
        if v and b'"error"' not in v[:200]:
            (HAM / f"{ad}.json").write_bytes(v)
            print("ESTAT", ad, len(v))
        else:
            print("ESTAT yok", ad, (v or b"")[:150])


def ekle(indicator, region, period, value, unit, status, source, url, note, tema):
    if value is None or pd.isna(value):
        return
    satirlar.append(dict(indicator=indicator, region=GEOAD.get(region, region), period=str(period), value=round(float(value), 4),
                         unit=unit, status=status, source=source, source_url=url, note=note, tema=tema))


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
    return out, d.get("updated", "")[:10]


BD_AD = {
    "ENT_NR": ("Aktif girişim sayısı", "girişim"),
    "ENT_BRTH_NR": ("Yeni doğan girişim sayısı", "girişim"),
    "ENT_DTH_NR": ("Kapanan girişim sayısı", "girişim"),
    "ENT_BRTHR_PC": ("Girişim doğum oranı", "% aktif girişim"),
    "ENT_DTHR_PC": ("Girişim ölüm oranı", "% aktif girişim"),
    "ENT_BRTHR_DTHR_PC": ("Girişim devir oranı (doğum + ölüm)", "% aktif girişim"),
    "GRW_ENT_PC": ("Girişim sayısında net artış", "%"),
    "EMP_NR": ("Aktif girişimlerde çalışan kişi", "kişi"),
    "EMP_BRTHR_PC": ("Yeni doğan girişimlerin istihdam payı", "% istihdam"),
    "EMP_DTHR_PC": ("Kapanan girişimlerin istihdam payı", "% istihdam"),
    "ENT_BRTH_EMPSIZE_NR": ("Yeni doğan girişim başına çalışan", "kişi"),
}
SEKTOR_AD = {"B-E": "sanayi (B–E)", "C": "imalat", "F": "inşaat", "G": "ticaret", "H": "ulaştırma ve depolama",
             "I": "konaklama ve yiyecek", "J": "bilgi ve iletişim", "K": "finans ve sigorta", "L": "gayrimenkul",
             "M": "mesleki, bilimsel ve teknik", "N": "idari ve destek hizmetleri"}
BUYUK_AD = {"0": "çalışanı olmayan", "1-4": "1–4 çalışan", "5-9": "5–9 çalışan", "GE10": "10+ çalışan", "TOTAL": "toplam"}
SIEC_AD = {"TOTAL": "toplam", "C0000X0350-0370": "kömür ve linyit", "G3000": "doğal gaz", "O4000XBIO": "petrol ürünleri",
           "RA100": "hidroelektrik", "RA200": "jeotermal", "RA300": "rüzgâr", "RA400": "güneş", "RA410": "güneş (termal)", "RA420": "güneş (fotovoltaik)", "N900H": "nükleer",
           "R5110-5150_W6000RI": "biyokütle ve yenilenebilir atık", "W6100_6220": "yenilenemeyen atık", "RA000": "yenilenebilir",
           "C0000": "kömür", "CF_R": "yanıcı yenilenebilir (biyokütle)"}
AYLIK = ["TOTAL", "C0000", "G3000", "O4000XBIO", "RA000", "RA100", "RA200", "RA300", "RA400", "CF_R"]
FC_AD = {"FC_E": "toplam", "FC_IND_E": "sanayi", "FC_TRA_E": "ulaştırma", "FC_OTH_HH_E": "konut (haneler)",
         "FC_OTH_CP_E": "ticaret ve kamu hizmetleri", "FC_OTH_AF_E": "tarım ve ormancılık"}


def isle():
    src_bd = "Eurostat (TR verisi TÜİK İş Kayıtları)"
    src_en = "Eurostat (TR verisi ETKB/TÜİK)"
    dogum = {}
    f = HAM / "bd_ana.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ad, b = BD_AD[r["indic_sbs"]]
            if r["indic_sbs"] == "ENT_BRTH_NR":
                dogum[(r["geo"], int(r["time"]))] = r["value"]
            ekle(ad, r["geo"], r["time"], r["value"], b, "gerçekleşme", src_bd, ES_VIEW.format("bd_size"),
                 f"İş ekonomisi (B–S, holding ve üyelik örgütleri hariç); güncelleme {upd}", "işletme")
    f = HAM / "bd_sektor.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ad, b = BD_AD[r["indic_sbs"]]
            ekle(f"{ad}, {SEKTOR_AD[r['nace_r2']]}", r["geo"], r["time"], r["value"], b, "gerçekleşme", src_bd,
                 ES_VIEW.format("bd_size"), f"NACE Rev.2 {r['nace_r2']}; güncelleme {upd}", "işletme")
    f = HAM / "bd_hayatta.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            k = int(r["age"][1:])
            ekle(f"{k} yıl hayatta kalan girişim sayısı", r["geo"], r["time"], r["value"], "girişim", "gerçekleşme", src_bd,
                 ES_VIEW.format("bd_size"), f"{int(r['time']) - k} yılında doğan girişimlerden; güncelleme {upd}", "işletme")
            dg = dogum.get((r["geo"], int(r["time"]) - k))
            if dg:
                ekle(f"{k} yıllık hayatta kalma oranı", r["geo"], r["time"], 100 * r["value"] / dg, "% doğan girişim",
                     "hesaplama (Dot)", src_bd, ES_VIEW.format("bd_size"),
                     f"{r['time']} yılında hayatta olan / {int(r['time']) - k} yılında doğan girişim", "işletme")
    f = HAM / "bd_buyukluk.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            if r["sizeclas"] == "TOTAL":
                continue
            ad, b = BD_AD[r["indic_sbs"]]
            ekle(f"{ad}, {BUYUK_AD[r['sizeclas']]}", r["geo"], r["time"], r["value"], b, "gerçekleşme", src_bd,
                 ES_VIEW.format("bd_size"), f"Çalışan büyüklük sınıfı {r['sizeclas']}; güncelleme {upd}", "işletme")
    f = HAM / "elk_uretim.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle(f"Brüt elektrik üretimi, {SIEC_AD[r['siec']]}", r["geo"], r["time"], r["value"], "GWh", "gerçekleşme", src_en,
                 ES_VIEW.format("nrg_bal_peh"), f"Ana faaliyet + otoprodüktör; güncelleme {upd}", "enerji")
    f = HAM / "elk_aylik.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            if r["siec"] not in AYLIK:
                continue
            ad = SIEC_AD[r["siec"]]
            ekle(f"Net elektrik üretimi, aylık, {ad}", r["geo"], r["time"], r["value"], "GWh", "gerçekleşme", src_en,
                 ES_VIEW.format("nrg_cb_pem"), f"SIEC {r['siec']}; güncelleme {upd}", "enerji")
    f = HAM / "nihai_tuketim.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle(f"Nihai enerji tüketimi, {FC_AD[r['nrg_bal']]}", r["geo"], r["time"], r["value"], "bin TEP", "gerçekleşme", src_en,
                 ES_VIEW.format("nrg_bal_c"), f"Enerji amaçlı; güncelleme {upd}", "enerji")
    f = HAM / "birincil.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle(f"Brüt kullanılabilir enerji, {SIEC_AD[r['siec']]}", r["geo"], r["time"], r["value"], "bin TEP", "gerçekleşme",
                 src_en, ES_VIEW.format("nrg_bal_c"), f"Birincil arz (üretim + ithalat − ihracat ± stok); güncelleme {upd}", "enerji")
    df = pd.DataFrame(satirlar).drop_duplicates(subset=["indicator", "region", "period", "unit"])
    df = df.sort_values(["tema", "indicator", "region", "period"]).reset_index(drop=True)
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "İşletme demografisi ve enerji ayrıntısı veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby("tema").size().to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    isle()
