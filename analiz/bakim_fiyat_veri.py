#!/usr/bin/env python3
"""Çocuk bakımı, kayıtlı iş ve gıda/kira fiyatları veri paketi.

Tekir'in 2. önerisi (çocuk bakımı ve kayıtlı iş) ve 4. önerisi (gıda ve kira) için başlangıç göstergeleri.
Kullanım: python analiz/bakim_fiyat_veri.py   (yalnız işleme: --isle; tarih: VERI_TARIHI=YYYY-AA-GG)
Çıktı: veriler/bakim-fiyat-<tarih>.csv / .json  (şema: ekonomi-genis ile aynı, `tema` dahil)
Ham: veriler/ham/bakim_fiyat/
Kaynak: Eurostat (Türkiye verisi TÜİK: Gelir ve Yaşam Koşulları Araştırması, Hanehalkı İşgücü Araştırması, TÜFE/HICP).
Kamuya açık; kaynak gösterilerek yeniden kullanılabilir (Komisyon Kararı 2011/833/AB).
"""
import csv
import datetime as dt
import json
import os
import pathlib
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "bakim_fiyat"
TARIH = os.environ.get("VERI_TARIHI", dt.date.today().isoformat())
CIKTI = KOK / "veriler" / f"bakim-fiyat-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ES_API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
ES_VIEW = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
ULKE = "geo=TR&geo=PL&geo=RO&geo=HU&geo=DE&geo=EU27_2020"
BOLGE = {"EU27_2020": "AB-27"}

SORGU = {
    "kres": ("ilc_caindformal", f"{ULKE}&sinceTimePeriod=2010"),
    "cocuk_istihdam": ("lfst_hheredch", f"{ULKE}&sinceTimePeriod=2010&sex=F&sex=M&age=Y25-49&isced11=TOTAL&agechild=TOTAL&unit=RT"),
    "isgucu_disi_neden": ("lfsa_igar", f"{ULKE}&sinceTimePeriod=2010&age=Y15-64&sex=F&sex=M&unit=PC_POP"),
    "hicp_gida_kira": ("prc_hicp_minr", f"{ULKE}&unit=RCH_A&sinceTimePeriod=2018-01"
                       "&coicop18=CP041&coicop18=CP011&coicop18=CP0111&coicop18=CP0112&coicop18=CP0113"
                       "&coicop18=CP0114&coicop18=CP0115&coicop18=CP0116&coicop18=CP0117&coicop18=CP0118"),
}

YAS = {"Y_LT3": "3 yaş altı", "Y3-CSA": "3 yaş - zorunlu okul yaşı", "Y_GE3": "3 yaş ve üstü"}
SURE = {"H0": "kurumsal bakım yok", "H1-29": "haftada 1-29 saat", "H_GE30": "haftada 30 saat ve üstü"}
COCUK = {"TOTAL": "tümü", "0": "çocuksuz", "1": "1 çocuk", "2": "2 çocuk", "GE3": "3 ve üstü çocuk"}
CINS = {"F": "kadın", "M": "erkek", "T": "toplam"}
NEDEN = {
    "FAM_CARE_PER_OTH": "Çocuk veya bakıma muhtaç yetişkin bakımı",
    "FAM_OTH": "Diğer aile nedenleri", "ILL_DIS_OWN": "Kendi hastalığı veya engellilik",
    "EDUC": "Eğitim", "RET": "Emeklilik", "NO_JOB": "İş bulamayacağını düşünme",
    "WAIT": "İşe başlamayı bekleme", "PER_OTH": "Diğer kişisel nedenler", "OTH": "Diğer nedenler",
    "LAYOFF": "İşten çıkarılma", "TOTAL": "Tüm nedenler", "NRP": "Yanıt yok",
}
COICOP = {
    "CP041": "Fiili kira", "CP011": "Gıda", "CP0111": "Ekmek ve tahıllar", "CP0112": "Et",
    "CP0113": "Balık ve deniz ürünleri", "CP0114": "Süt, peynir ve yumurta", "CP0115": "Yağlar",
    "CP0116": "Meyve", "CP0117": "Sebze", "CP0118": "Şeker, reçel, bal, çikolata",
}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                b = r.read()
            if b'"error"' in b[:300]:
                raise ValueError(b[:300].decode("utf-8", "replace"))
            return b
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url} ({e})", file=sys.stderr)
            time.sleep(3 * (i + 1))
    return None


def jsonstat(f):
    d = json.loads(f.read_text(encoding="utf-8"))
    dims, size = d["id"], d["size"]
    cats = {k: {v: kk for kk, v in d["dimension"][k]["category"]["index"].items()} for k in dims}
    out = []
    for idx, val in d["value"].items():
        i, pos = int(idx), []
        for s in reversed(size):
            pos.append(i % s)
            i //= s
        r = {k: cats[k][p] for k, p in zip(dims, reversed(pos))}
        r["deger"] = val
        out.append(r)
    return out, d.get("updated", "")


def main():
    HAM.mkdir(parents=True, exist_ok=True)
    if "--isle" not in sys.argv:
        for ad, (tablo, q) in SORGU.items():
            v = getir(f"{ES_API}/{tablo}?{q}&format=JSON&lang=EN")
            if v:
                (HAM / f"{ad}.json").write_bytes(v)
                print("ESTAT", ad, len(v))
            else:
                print("ESTAT yok:", ad)
        (HAM / "INDIRME_TARIHI.txt").write_text(time.strftime("%Y-%m-%d %H:%M UTC\n", time.gmtime()), encoding="utf-8")

    satir = []

    def ekle(ind, geo, per, val, unit, tablo, guncel, note, tema):
        satir.append(dict(indicator=ind, region=BOLGE.get(geo, geo), period=str(per), value=round(float(val), 3), unit=unit,
                          status="gerçekleşme", source="Eurostat (TR verisi TÜİK)", source_url=ES_VIEW.format(tablo),
                          note=f"Eurostat {tablo}; güncelleme {guncel[:10]}" + (f"; {note}" if note else ""), tema=tema))

    r, g = jsonstat(HAM / "kres.json")
    for x in r:
        if x["age"] in YAS and x["duration"] in SURE:
            ekle(f"Kurumsal çocuk bakımı, {YAS[x['age']]}: {SURE[x['duration']]}", x["geo"], x["time"], x["deger"],
                 "% (yaş grubundaki çocuklar)", "ilc_caindformal", g, "Gelir ve Yaşam Koşulları Araştırması", "Çocuk bakımı")

    r, g = jsonstat(HAM / "cocuk_istihdam.json")
    for x in r:
        if x["n_child"] in COCUK:
            ekle(f"İstihdam oranı 25-49 yaş, {CINS[x['sex']]}, {COCUK[x['n_child']]}", x["geo"], x["time"], x["deger"],
                 "%", "lfst_hheredch", g, "Çocuk sayısı hanedeki 15 yaş altı çocuklara göre", "Çocuk bakımı ve kayıtlı iş")

    r, g = jsonstat(HAM / "isgucu_disi_neden.json")
    for x in r:
        if x["reason"] in NEDEN:
            ekle(f"İşgücü dışında olma nedeni, 15-64 yaş {CINS[x['sex']]}: {NEDEN[x['reason']]}", x["geo"], x["time"], x["deger"],
                 "% (yaş grubundaki nüfus)", "lfsa_igar", g, "Hanehalkı İşgücü Araştırması", "Çocuk bakımı ve kayıtlı iş")

    r, g = jsonstat(HAM / "hicp_gida_kira.json")
    for x in r:
        c = x.get("coicop18") or x.get("coicop")
        if c in COICOP:
            ekle(f"HICP yıllık değişim: {COICOP[c]}", x["geo"], x["time"], x["deger"], "% (yıllık)", "prc_hicp_minr", g,
                 f"COICOP 2018 {c}", "Gıda ve kira fiyatları")

    df = pd.DataFrame(satir).sort_values(["tema", "indicator", "region", "period"])
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Çocuk bakımı, kayıtlı iş ve gıda/kira fiyatları veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["tema"]).size())


if __name__ == "__main__":
    main()
