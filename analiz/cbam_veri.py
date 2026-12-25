#!/usr/bin/env python3
"""CBAM ve AB'ye karbon yoğun ihracat veri paketi.

Türkiye'nin AB-27'ye Sınırda Karbon Düzenleme Mekanizması (CBAM, Tüzük (AB) 2023/956 Ek I) kapsamındaki
ürün ihracatı: demir-çelik, alüminyum, çimento, gübre, hidrojen, elektrik. Değer (EUR) ve miktar (ton),
aylık (2015-01'den son aya) ve yıllık; Türkiye'nin AB-27 dışı ithalat içindeki payı; CBAM ürünlerinin
AB-27'nin Türkiye'den toplam ithalatı içindeki payı. Karşılaştırma: Çin, Hindistan, Ukrayna, Rusya (yıllık).

Kullanım: python analiz/cbam_veri.py   (yalnız işleme: --isle; tarih: VERI_TARIHI=YYYY-AA-GG)
Çıktı: veriler/cbam-<tarih>.csv / .json / (.md elle)
Ham: veriler/ham/cbam/
Kaynak: Eurostat Comext, DS-045409 "EU trade since 1988 by HS2-4-6 and CN8" (raportör EU27_2020, akış ithalat).
Kamuya açık; kaynak gösterilerek yeniden kullanılabilir (Komisyon Kararı 2011/833/AB).
"""
import csv
import datetime as dt
import json
import os
import pathlib
import sys
import time
import urllib.parse
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "cbam"
TARIH = os.environ.get("VERI_TARIHI", dt.date.today().isoformat())
CIKTI = KOK / "veriler" / f"cbam-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
API = "https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409"
KAYNAK_URL = "https://ec.europa.eu/eurostat/databrowser/view/DS-045409/default/table"
TEMA = "CBAM ve karbon yoğun ihracat"
BASLIK = "CBAM ve AB'ye karbon yoğun ihracat veri paketi"
BASLANGIC = 2015

# CBAM Ek I (Tüzük 2023/956) ürünlerinin HS4/HS6/CN8 eşlemesi.
SEKTOR = {
    "demir_celik": ("Demir-çelik", ["260112", "7201", "720211", "720219", "720241", "720249", "720260", "7203"]
                    + [str(k) for k in range(7205, 7230)]
                    + [str(k) for k in range(7301, 7312)] + ["7318", "7326"]),
    "aluminyum": ("Alüminyum", ["7601"] + [str(k) for k in range(7603, 7615)] + ["7616"]),
    "cimento": ("Çimento", ["25070080", "2523"]),
    "gubre": ("Gübre", ["2808", "2814", "283421", "3102", "310510", "310520", "310530", "310540",
                        "310551", "310559", "310590"]),
    "hidrojen": ("Hidrojen", ["280410"]),
    "elektrik": ("Elektrik", ["2716"]),
}
TOPLAM_KOD = "TOTAL"
ORTAK_AYLIK = ["TR", "EXT_EU27_2020"]
ORTAK_YILLIK = ["TR", "CN", "IN", "UA", "RU", "EXT_EU27_2020"]
BOLGE = {"TR": "TR", "CN": "CN", "IN": "IN", "UA": "UA", "RU": "RU", "EXT_EU27_2020": "AB-27 dışı"}
GOSTERGE = ["VALUE_IN_EUROS", "QUANTITY_IN_100KG"]


def url_yap(urunler, ortaklar, freq, bas, son=None):
    q = [("reporter", "EU27_2020"), ("flow", "1"), ("freq", freq), ("sinceTimePeriod", bas)]
    if son:
        q.append(("untilTimePeriod", son))
    q += [("partner", p) for p in ortaklar] + [("product", u) for u in urunler] + [("indicators", g) for g in GOSTERGE]
    return API + "?" + urllib.parse.urlencode(q)


def sorgular():
    # Comext büyük sorgularda zaman aşımına düştüğü için aylık sorgular yıl yıl bölünür.
    s = {}
    yillar = range(BASLANGIC, dt.date.today().year + 1)
    for k, (_, kodlar) in list(SEKTOR.items()) + [("toplam", (None, [TOPLAM_KOD]))]:
        for y in yillar:
            s[f"aylik_{k}_{y}"] = url_yap(kodlar, ORTAK_AYLIK, "M", f"{y}-01", f"{y}-12")
        s[f"yillik_{k}"] = url_yap(kodlar, ORTAK_YILLIK, "A", str(BASLANGIC))
    return s


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                b = r.read()
            if b'"error"' in b[:300]:
                raise ValueError(b[:300].decode("utf-8", "replace"))
            json.loads(b)
            return b
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:160]}... ({e})", file=sys.stderr)
            time.sleep(5 * (i + 1))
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
    zaman = list(d["dimension"]["time"]["category"]["index"])
    return pd.DataFrame(out), d.get("updated", ""), zaman


def oku(onek):
    """Sektör bazında toplanmış uzun tablo: sektor, partner, time, VALUE_IN_EUROS, QUANTITY_IN_100KG."""
    parca, guncel, zamanlar = [], "", []
    for k in list(SEKTOR) + ["toplam"]:
        dosyalar = sorted(HAM.glob(f"{onek}_{k}.json")) + sorted(HAM.glob(f"{onek}_{k}_[0-9][0-9][0-9][0-9].json"))
        if not dosyalar:
            raise SystemExit(f"ham dosya yok: {onek}_{k}")
        dfs, z = [], []
        for f in dosyalar:
            d1, g, z1 = jsonstat(f)
            guncel = max(guncel, g)
            dfs.append(d1)
            z += z1
        df = pd.concat(dfs, ignore_index=True)
        z = sorted(set(z))
        zamanlar = sorted(set(zamanlar) | set(z))
        ortak = ORTAK_AYLIK if onek == "aylik" else ORTAK_YILLIK
        # Comext sıfır ticareti yayımlamaz: sorgulanan her (ortak, dönem) için eksik = 0.
        iskelet = pd.MultiIndex.from_product([ortak, z, GOSTERGE], names=["partner", "time", "indicators"])
        if len(df):
            t = df.groupby(["partner", "time", "indicators"])["deger"].sum()
        else:
            t = pd.Series(dtype=float)
        t = t.reindex(iskelet, fill_value=0.0).unstack("indicators").reset_index()
        t["sektor"] = k
        parca.append(t)
    return pd.concat(parca, ignore_index=True), guncel, zamanlar


def main():
    HAM.mkdir(parents=True, exist_ok=True)
    if "--isle" not in sys.argv:
        for ad, url in sorgular().items():
            v = getir(url)
            if v:
                (HAM / f"{ad}.json").write_bytes(v)
                print("COMEXT", ad, len(v))
            else:
                print("COMEXT yok:", ad)
        (HAM / "INDIRME_TARIHI.txt").write_text(time.strftime("%Y-%m-%d %H:%M UTC\n", time.gmtime()), encoding="utf-8")
        (HAM / "SORGULAR.txt").write_text("\n".join(f"{a}\t{u}" for a, u in sorgular().items()) + "\n", encoding="utf-8")

    ay, guncel, _ = oku("aylik")
    yil, _, _ = oku("yillik")

    # Son yayımlanmış ay: AB-27 dışı toplam ithalatı > 0 olan en son ay.
    dolu = ay[(ay.sektor == "toplam") & (ay.partner == "EXT_EU27_2020") & (ay.VALUE_IN_EUROS > 0)]["time"]
    son_ay = max(dolu)
    ay = ay[ay.time <= son_ay].copy()
    son_yil, son_ay_no = int(son_ay[:4]), int(son_ay[5:7])
    tam_yil = son_yil if son_ay_no == 12 else son_yil - 1
    yil = yil[yil.time.astype(int) <= tam_yil].copy()
    gecici_bas = son_yil  # içinde bulunulan (son) yılın verileri geçici kabul edilir

    satir = []
    not_g = f"Eurostat Comext DS-045409; güncelleme {guncel[:10]}; raportör EU27_2020, akış ithalat (Türkiye için ayna ihracat)"

    def ekle(ind, reg, per, val, unit, note=""):
        yil_ = int(str(per)[:4])
        satir.append(dict(indicator=ind, region=reg, period=str(per), value=val, unit=unit,
                          status="geçici veri" if yil_ >= gecici_bas else "gerçekleşme",
                          source="Eurostat Comext (DS-045409)", source_url=KAYNAK_URL,
                          note=not_g + (f"; {note}" if note else ""), tema=TEMA))

    def cbam_toplam(df):
        c = df[df.sektor.isin(list(SEKTOR))].groupby(["partner", "time"])[GOSTERGE].sum().reset_index()
        c["sektor"] = "cbam"
        return pd.concat([df, c], ignore_index=True)

    ay, yil = cbam_toplam(ay), cbam_toplam(yil)
    AD = {k: f"{v[0]} (CBAM)" for k, v in SEKTOR.items()} | {"cbam": "CBAM kapsamı toplam"}
    KOD = {k: "+".join(v[1]) if len(v[1]) <= 12 else f"{len(v[1])} HS/CN kodu (Ek I)" for k, v in SEKTOR.items()}
    KOD["cbam"] = "6 sektörün toplamı"

    for frekans, df, ortaklar in (("aylık", ay, ORTAK_AYLIK), ("yıllık", yil, ORTAK_YILLIK)):
        for (sek, p, t), r in df.set_index(["sektor", "partner", "time"]).iterrows():
            if sek == "toplam":
                ekle(f"AB-27 toplam ithalatı (tüm ürünler), {frekans}: değer", BOLGE[p], t,
                     round(r.VALUE_IN_EUROS / 1e6, 6), "milyon EUR", "Tüm ürünler (TOTAL)")
                continue
            ekle(f"AB-27 ithalatı, {AD[sek]}, {frekans}: değer", BOLGE[p], t,
                 round(r.VALUE_IN_EUROS / 1e6, 6), "milyon EUR", f"Kodlar: {KOD[sek]}")
            if sek not in ("elektrik", "cbam"):
                ekle(f"AB-27 ithalatı, {AD[sek]}, {frekans}: miktar", BOLGE[p], t,
                     round(r.QUANTITY_IN_100KG / 10, 1), "ton", f"Kodlar: {KOD[sek]}")
            elif sek == "cbam":
                ekle(f"AB-27 ithalatı, {AD[sek]} (elektrik hariç), {frekans}: miktar", BOLGE[p], t,
                     round(r.QUANTITY_IN_100KG / 10, 1), "ton", "Elektriğin kütle miktarı yoktur")
        # Paylar
        ext = df[df.partner == "EXT_EU27_2020"].set_index(["sektor", "time"])
        for p in ortaklar:
            if p == "EXT_EU27_2020":
                continue
            o = df[df.partner == p].set_index(["sektor", "time"])
            for (sek, t), r in o.iterrows():
                if sek == "toplam":
                    continue
                payda = ext.loc[(sek, t), "VALUE_IN_EUROS"]
                if payda > 0:
                    ekle(f"Ortağın AB-27 dışı ithalattaki payı, {AD[sek]}, {frekans}: değer", BOLGE[p], t,
                         round(100 * r.VALUE_IN_EUROS / payda, 3), "% (AB-27'nin AB dışından ithalatı içinde)",
                         "Pay = ortaktan ithalat / AB-27 dışı tüm ortaklardan ithalat (değer, EUR)")
                tp = o.loc[("toplam", t), "VALUE_IN_EUROS"]
                if sek == "cbam" and tp > 0:
                    ekle(f"CBAM ürünlerinin AB-27'nin ortaktan toplam ithalatındaki payı, {frekans}", BOLGE[p], t,
                         round(100 * r.VALUE_IN_EUROS / tp, 3), "% (ortaktan toplam ithalat içinde)",
                         "Pay = CBAM kapsamı ithalat / tüm ürünler ithalatı (değer, EUR)")
        # CBAM payı AB-27 dışı toplam için de
        for t in ext.index.get_level_values("time").unique():
            tp = ext.loc[("toplam", t), "VALUE_IN_EUROS"]
            if tp > 0:
                ekle(f"CBAM ürünlerinin AB-27'nin ortaktan toplam ithalatındaki payı, {frekans}", "AB-27 dışı", t,
                     round(100 * ext.loc[("cbam", t), "VALUE_IN_EUROS"] / tp, 3), "% (ortaktan toplam ithalat içinde)",
                     "Pay = CBAM kapsamı ithalat / tüm ürünler ithalatı (değer, EUR)")

    # Yıllık birim değer (EUR/ton), kütle ölçülen sektörler
    for (sek, p, t), r in yil.set_index(["sektor", "partner", "time"]).iterrows():
        if sek in ("elektrik", "toplam", "cbam") or r.QUANTITY_IN_100KG <= 0:
            continue
        if sek == "hidrojen" and r.QUANTITY_IN_100KG < 1000:  # 100 tonun altı: birim değer anlamsız
            continue
        ekle(f"AB-27 ithalatı, {AD[sek]}, yıllık: birim değer", BOLGE[p], t,
             round(r.VALUE_IN_EUROS / (r.QUANTITY_IN_100KG / 10), 1), "EUR/ton", "Değer / miktar")

    # Yılbaşından son aya kümülatif (Türkiye ve AB-27 dışı): CBAM kesin döneminin (2026) ilk ayları karşılaştırması
    ay_adi = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    donem = f"Ocak-{ay_adi[son_ay_no - 1]}" if son_ay_no > 1 else "Ocak"
    k = ay[ay.time.str[5:7].astype(int) <= son_ay_no].copy()
    k["yil"] = k.time.str[:4]
    k = k.groupby(["sektor", "partner", "yil"])[GOSTERGE].sum().reset_index()
    for _, r in k.iterrows():
        if r.sektor == "toplam":
            continue
        ekle(f"AB-27 ithalatı, {AD[r.sektor]}, yılbaşından kümülatif ({donem}): değer", BOLGE[r.partner], r.yil,
             round(r.VALUE_IN_EUROS / 1e6, 6), "milyon EUR", f"Aylık verilerin {donem} toplamı")
        if r.sektor != "elektrik":
            ekle(f"AB-27 ithalatı, {AD[r.sektor]}, yılbaşından kümülatif ({donem}): miktar", BOLGE[r.partner], r.yil,
                 round(r.QUANTITY_IN_100KG / 10, 1), "ton",
                 f"Aylık verilerin {donem} toplamı" + ("; elektrik hariç" if r.sektor == "cbam" else ""))

    df = pd.DataFrame(satir).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    assert not df.duplicated(["indicator", "region", "period"]).any(), "tekrar eden satır"
    assert not df.isna().any().any(), "boş değer"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": BASLIK, "tarih": TARIH, "satir": len(df), "sema": list(df.columns),
         "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır; son ay", son_ay, "; son tam yıl", tam_yil)
    print(df.groupby("region").size())


if __name__ == "__main__":
    main()
