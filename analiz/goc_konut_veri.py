#!/usr/bin/env python3
"""Göç ve konut veri paketi (13 Aralık 2026).

Çıktı: veriler/goc-konut-2026-12-13.csv / .json (şema: ekonomi-genis ile aynı, `tema` dahil)
Kullanım: python3 analiz/goc_konut_veri.py   (yalnız işleme: --isle)

Kaynak: Eurostat (göç istatistikleri: AB ülkelerinin idari kayıtları; Türkiye'nin göç ve SILC verisi TÜİK;
kısa vadeli inşaat istatistikleri TÜİK). Hepsi kamuya açık ve kaynak gösterilerek yeniden kullanılabilir.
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
HAM = KOK / "veriler" / "ham" / "goc_konut"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-13")  # yeni paket: VERI_TARIHI=YYYY-AA-GG
CIKTI = KOK / "veriler" / f"goc-konut-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ES_API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
ES_VIEW = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
AB_ULKE = "geo=EU27_2020&geo=DE&geo=NL&geo=FR&geo=AT&geo=BE&geo=SE&geo=EL&geo=BG&geo=IT&geo=ES"
GEO_K = "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&geo=EL&geo=ES&geo=DE"

EUROSTAT = {
    # Göç: AB'deki Türk vatandaşları
    "ilk_izin": ("migr_resfirst", f"citizen=TR&{AB_ULKE}&reason=TOTAL&reason=FAM&reason=EDUC&reason=EMP&reason=OTH&duration=TOTAL&sinceTimePeriod=2010"),
    "gecerli_izin": ("migr_resvalid", f"citizen=TR&geo=EU27_2020&geo=DE&geo=NL&geo=FR&geo=AT&reason=TOTAL&duration=TOTAL&sinceTimePeriod=2010"),
    "siginma_yillik": ("migr_asyappctza", f"citizen=TR&{AB_ULKE}&applicant=FRST&sex=T&age=TOTAL&sinceTimePeriod=2008"),
    "siginma_yas": ("migr_asyappctza", "citizen=TR&geo=EU27_2020&applicant=FRST&sex=T&sex=F&age=Y18-34&age=Y35-64&age=Y_LT18&sinceTimePeriod=2015"),
    "siginma_aylik": ("migr_asyappctzm", "citizen=TR&geo=EU27_2020&geo=DE&applicant=FRST&sex=T&age=TOTAL&sinceTimePeriod=2022-01"),
    "vatandaslik": ("migr_acq", "citizen=TR&geo=EU27_2020&geo=DE&geo=NL&geo=FR&geo=AT&geo=SE&age=TOTAL&sex=T&agedef=REACH&sinceTimePeriod=2008"),
    # Türkiye'nin göç verisi (TÜİK)
    "tr_goc_verme": ("migr_emi1ctz", "geo=TR&citizen=TOTAL&citizen=TR&citizen=FOR&age=TOTAL&age=Y20-24&age=Y25-29&age=Y30-34&sex=T&agedef=REACH&sinceTimePeriod=2016"),
    "tr_goc_alma": ("migr_imm1ctz", "geo=TR&citizen=TOTAL&citizen=TR&citizen=FOR&age=TOTAL&sex=T&agedef=REACH&sinceTimePeriod=2016"),
    # Konut
    "yapi_izni": ("sts_cobp_q", f"geo=TR&geo=EU27_2020&indic_bt=BPRM_DW&indic_bt=BPRM_SQM&cpa2_1=CPA_F41001&s_adj=NSA&unit=I21&unit=PCH_SM&sinceTimePeriod=2016-Q1"),
    "insaat_maliyet": ("sts_copi_q", "geo=TR&geo=EU27_2020&indic_bt=COST&indic_bt=PRC_PRR&cpa2_1=CPA_F41001_X_410014&s_adj=NSA&unit=I21&unit=PCH_SM&sinceTimePeriod=2016-Q1"),
    "mulkiyet": ("ilc_lvho02", f"{GEO_K}&hhcomp=TOTAL&rskpovth=TOTAL&tenure=OWN&tenure=OWN_L&tenure=RENT&tenure=RENT_MKT&tenure=RENT_FR&sinceTimePeriod=2014"),
    "kira_yuku": ("ilc_lvho07c", f"{GEO_K}&tenure=TOTAL&tenure=OWN_L&tenure=RENT_MKT&tenure=RENT_FR&sinceTimePeriod=2014"),
    "konut_yoksunluk": ("ilc_mdho06a", f"{GEO_K}&age=TOTAL&sex=T&rskpovth=TOTAL&sinceTimePeriod=2014"),
}


def getir(url, zaman=120):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=zaman) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            if i == 2:
                print("  !", url[:120], e, file=sys.stderr)
            time.sleep(3)
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    for ad, (tablo, q) in EUROSTAT.items():
        v = getir(f"{ES_API}/{tablo}?{q}&format=JSON&lang=EN")
        if v and b'"error"' not in v[:200]:
            (HAM / f"{ad}.json").write_bytes(v)
            print("ESTAT", ad, len(v))
        else:
            print("ESTAT yok", ad, (v or b"")[:150])


satirlar = []
GEOAD = {"EU27_2020": "AB-27"}


def ekle(indicator, region, period, value, unit, status, source, url, note, tema):
    if value is None or pd.isna(value):
        return
    satirlar.append(dict(indicator=indicator, region=GEOAD.get(region, region), period=str(period), value=round(float(value), 4),
                         unit=unit, status=status, source=source, source_url=url, note=note, tema=tema))


def jsonstat(f):
    d = json.loads(f.read_text(encoding="utf-8"))
    ids, size = d["id"], d["size"]
    kat = [{v: k for k, v in d["dimension"][i]["category"]["index"].items()} for i in ids]
    out = []
    for flat, v in d["value"].items():
        flat = int(flat)
        idx = []
        for s in reversed(size):
            idx.append(flat % s)
            flat //= s
        idx = list(reversed(idx))
        rec = {ids[j]: kat[j][idx[j]] for j in range(len(ids))}
        rec["value"] = v
        out.append(rec)
    return out, d.get("updated", "")[:10]


def isle():
    sebep = {"TOTAL": "toplam", "FAM": "aile", "EDUC": "eğitim", "EMP": "çalışma", "OTH": "diğer"}
    src_ab = "Eurostat (AB ülkelerinin idari kayıtları)"
    f = HAM / "ilk_izin.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle(f"Türk vatandaşlarına verilen ilk oturum izni, {sebep[r['reason']]}", r["geo"], r["time"], r["value"], "izin",
                 "gerçekleşme", src_ab, ES_VIEW.format("migr_resfirst"), f"İzni veren ülke `region`; güncelleme {upd}", "göç")
    f = HAM / "gecerli_izin.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Türk vatandaşlarının geçerli oturum izinleri (yıl sonu stok)", r["geo"], r["time"], r["value"], "izin", "gerçekleşme",
                 src_ab, ES_VIEW.format("migr_resvalid"), f"güncelleme {upd}", "göç")
    f = HAM / "siginma_yillik.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Türk vatandaşlarının ilk kez sığınma başvurusu", r["geo"], r["time"], r["value"], "kişi", "gerçekleşme", src_ab,
                 ES_VIEW.format("migr_asyappctza"), f"Başvurulan ülke `region`; güncelleme {upd}", "göç")
    f = HAM / "siginma_yas.json"
    if f.exists():
        recs, upd = jsonstat(f)
        yas = {"Y18-34": "18–34 yaş", "Y35-64": "35–64 yaş", "Y_LT18": "18 yaş altı"}
        for r in recs:
            cins = {"T": "toplam", "F": "kadın"}[r["sex"]]
            ekle(f"Türk vatandaşlarının ilk kez sığınma başvurusu, {yas[r['age']]}, {cins}", r["geo"], r["time"], r["value"], "kişi",
                 "gerçekleşme", src_ab, ES_VIEW.format("migr_asyappctza"), f"güncelleme {upd}", "göç")
    f = HAM / "siginma_aylik.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Türk vatandaşlarının ilk kez sığınma başvurusu, aylık", r["geo"], r["time"], r["value"], "kişi", "gerçekleşme", src_ab,
                 ES_VIEW.format("migr_asyappctzm"), f"Son aylar revize edilebilir; güncelleme {upd}", "göç")
    f = HAM / "vatandaslik.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("AB ülkesi vatandaşlığı edinen Türk vatandaşları", r["geo"], r["time"], r["value"], "kişi", "gerçekleşme", src_ab,
                 ES_VIEW.format("migr_acq"), f"güncelleme {upd}", "göç")
    uyruk = {"TOTAL": "tüm uyruklar", "TR": "Türk vatandaşları", "FOR": "yabancılar"}
    yasad = {"TOTAL": "tüm yaşlar", "Y20-24": "20–24 yaş", "Y25-29": "25–29 yaş", "Y30-34": "30–34 yaş"}
    for ad, gosterge, tablo in [("tr_goc_verme", "Türkiye'den yurtdışına göç edenler", "migr_emi1ctz"),
                                ("tr_goc_alma", "Türkiye'ye yurtdışından göç edenler", "migr_imm1ctz")]:
        f = HAM / f"{ad}.json"
        if f.exists():
            recs, upd = jsonstat(f)
            for r in recs:
                ekle(f"{gosterge}, {uyruk.get(r['citizen'], r['citizen'])}, {yasad[r['age']]}", "TR", r["time"], r["value"], "kişi",
                     "gerçekleşme", "Eurostat (TR verisi TÜİK)", ES_VIEW.format(tablo), f"ADNKS tabanlı göç istatistiği; güncelleme {upd}", "göç")

    f = HAM / "yapi_izni.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ne = {"BPRM_DW": "daire sayısı", "BPRM_SQM": "alan (m²)"}[r["indic_bt"]]
            b = {"I21": "endeks (2021=100)", "PCH_SM": "% (geçen yılın aynı çeyreğine göre)"}[r["unit"]]
            if r["unit"] == "PCH_SM":
                ne += ", yıllık değişim"
            ekle(f"Konut yapı ruhsatları, {ne}", r["geo"], r["time"], r["value"], b, "gerçekleşme", "Eurostat (TR verisi TÜİK)",
                 ES_VIEW.format("sts_cobp_q"), f"Konut binaları (CPA F41001), arındırılmamış; güncelleme {upd}", "konut")
    f = HAM / "insaat_maliyet.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ne = {"COST": "inşaat maliyet endeksi", "PRC_PRR": "inşaat üretici fiyatı"}[r["indic_bt"]]
            b = {"I21": "endeks (2021=100)", "PCH_SM": "% (geçen yılın aynı çeyreğine göre)"}[r["unit"]]
            if r["unit"] == "PCH_SM":
                ne += ", yıllık değişim"
            ekle(f"Yeni konut, {ne}", r["geo"], r["time"], r["value"], b, "gerçekleşme", "Eurostat (TR verisi TÜİK)",
                 ES_VIEW.format("sts_copi_q"), f"Konut binaları (topluluk konutları hariç); güncelleme {upd}", "konut")
    mulk = {"OWN": "ev sahibi", "OWN_L": "ev sahibi, kredili", "RENT": "kiracı", "RENT_MKT": "kiracı, piyasa kirası",
            "RENT_FR": "kiracı, düşük/ücretsiz kira", "TOTAL": "tüm nüfus"}
    f = HAM / "mulkiyet.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle(f"Konut mülkiyet durumu: {mulk[r['tenure']]}", r["geo"], r["time"], r["value"], "% nüfus", "anket gerçekleşmesi",
                 "Eurostat (TR verisi TÜİK GYKA)", ES_VIEW.format("ilc_lvho02"), f"SILC; güncelleme {upd}", "konut")
    f = HAM / "kira_yuku.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle(f"Konut maliyeti aşırı yükü, {mulk[r['tenure']]}", r["geo"], r["time"], r["value"], "%", "anket gerçekleşmesi",
                 "Eurostat (TR verisi TÜİK GYKA)", ES_VIEW.format("ilc_lvho07c"),
                 f"Konut maliyeti harcanabilir gelirin %40'ından fazla; SILC; güncelleme {upd}", "konut")
    f = HAM / "konut_yoksunluk.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Ağır konut yoksunluğu", r["geo"], r["time"], r["value"], "% nüfus", "anket gerçekleşmesi",
                 "Eurostat (TR verisi TÜİK GYKA)", ES_VIEW.format("ilc_mdho06a"),
                 f"Kalabalık konut + en az bir yoksunluk (sızdıran çatı, banyo/tuvalet yok, karanlık); güncelleme {upd}", "konut")

    df = pd.DataFrame(satirlar).drop_duplicates(subset=["indicator", "region", "period", "unit"])
    df = df.sort_values(["tema", "indicator", "region", "period"]).reset_index(drop=True)
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Göç ve konut veri paketi", "tarih": TARIH, "satir": len(df), "sema": list(df.columns),
         "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby("tema").size().to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    isle()
