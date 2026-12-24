#!/usr/bin/env python3
"""Antalya bölgesel profili veri paketi.

Antalya'da gıda zinciri ve konut pilotu için başlangıç verisi: TR61 (Antalya, Isparta, Burdur; NUTS-2) ve
mümkün olan tablolarda TR611 (Antalya ili; NUTS-3), Türkiye toplamı (TR) ve karşılaştırma bölgeleri
TR10 (İstanbul), TR31 (İzmir), TR51 (Ankara).
Kullanım: python analiz/antalya_veri.py   (yalnız işleme: --isle; tarih: VERI_TARIHI=YYYY-AA-GG)
Çıktı: veriler/antalya-<tarih>.csv / .json / (açıklama: .md elle yazılır)
Ham: veriler/ham/antalya/
Kaynak: Eurostat bölgesel tabloları (Türkiye verisi TÜİK). Kamuya açık; kaynak gösterilerek yeniden
kullanılabilir (Komisyon Kararı 2011/833/AB).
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
HAM = KOK / "veriler" / "ham" / "antalya"
TARIH = os.environ.get("VERI_TARIHI", dt.date.today().isoformat())
CIKTI = KOK / "veriler" / f"antalya-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ES_API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
ES_VIEW = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
TEMA = "Antalya bölgesel profili"

ADLAR = {
    "TR": "Türkiye", "TR61": "Antalya, Isparta, Burdur (TR61)", "TR611": "Antalya ili", "TR612": "Isparta ili",
    "TR613": "Burdur ili", "TR10": "İstanbul (TR10)", "TR100": "İstanbul ili", "TR31": "İzmir (TR31)",
    "TR310": "İzmir ili", "TR51": "Ankara (TR51)", "TR510": "Ankara ili",
}
G2 = ["TR", "TR61", "TR10", "TR31", "TR51"]
G3 = G2 + ["TR611", "TR612", "TR613", "TR100", "TR310", "TR510"]


def geo(liste):
    return "&".join(f"geo={g}" for g in liste)


# ad: (tablo, sorgu)
SORGU = {
    "gsyh_nuts2": ("nama_10r_2gdp", f"{geo(G2)}&sinceTimePeriod=2004"),
    "gsyh_nuts3": ("nama_10r_3gdp", f"{geo(G3)}&sinceTimePeriod=2004"),
    "gsyh_buyume": ("nama_10r_2gvagr", f"{geo(G2)}&sinceTimePeriod=2004"),
    "gsyh_nufus": ("nama_10r_3popgdp", f"{geo(G3)}&sinceTimePeriod=2004"),
    "katma_deger": ("nama_10r_3gva", f"{geo(G3)}&sinceTimePeriod=2004&unit=CP_MNAC&unit=CP_MEUR"),
    "istihdam_orani": ("lfst_r_lfe2emprt", f"{geo(G2)}&sinceTimePeriod=2008&age=Y15-64&age=Y20-64&age=Y15-24&age=Y55-64"),
    "issizlik": ("lfst_r_lfu3rt", f"{geo(G2)}&sinceTimePeriod=2008&isced11=TOTAL&age=Y15-74&age=Y15-24&age=Y15-29"),
    "katilim": ("lfst_r_lfp2act", f"{geo(G2)}&sinceTimePeriod=2008&age=Y15-64"),
    "katilim_oran": ("lfst_r_lfp2actrt", f"{geo(G2)}&sinceTimePeriod=2008&age=Y15-64"),
    "istihdam_sektor": ("lfst_r_lfe2en2", f"{geo(G2)}&sinceTimePeriod=2008&age=Y_GE15&sex=T"),
    "neet": ("edat_lfse_22", f"{geo(G2)}&sinceTimePeriod=2008&age=Y15-29"),
    "nufus_yas": ("demo_r_pjanaggr3", f"{geo(G3)}&sinceTimePeriod=2008&sex=T"),
    "nufus_yapi": ("demo_r_pjanind3", f"{geo(G3)}&sinceTimePeriod=2008&indic_de=MEDAGEPOP&indic_de=OLDDEP1"
                                     "&indic_de=YOUNGDEP1&indic_de=DEPRATIO1&indic_de=PC_Y0_14&indic_de=PC_Y65_MAX"),
    "nufus_degisim": ("demo_r_gind3", f"{geo(G3)}&sinceTimePeriod=2008"),
    "nufus_yogunluk": ("demo_r_d3dens", f"{geo(G3)}&sinceTimePeriod=2008"),
    "dogurganlik": ("demo_r_find2", f"{geo(G2)}&sinceTimePeriod=2008&indic_de=TOTFERRT"),
    "yasam_beklentisi": ("demo_r_mlifexp", f"{geo(G2)}&sinceTimePeriod=2008&age=Y_LT1"),
    "turizm_geceleme": ("tour_occ_nin2", f"{geo(G2)}&sinceTimePeriod=2008&nace_r2=I551-I553&unit=NR&unit=P_THAB"),
    "turizm_gelis": ("tour_occ_arn2", f"{geo(G2)}&sinceTimePeriod=2008&nace_r2=I551-I553&unit=NR"),
    "turizm_kapasite": ("tour_cap_nuts2", f"{geo(G2)}&sinceTimePeriod=2008&nace_r2=I551-I553&unit=NR"),
    "turizm_doluluk": ("tour_occ_anor2", f"{geo(G2)}&sinceTimePeriod=2008"),
    "bitkisel": ("apro_cpnhr", f"{geo(G2)}&sinceTimePeriod=2000"
                               "&crops=UAA&crops=ARA&crops=PECR&crops=V0000_S0000&crops=T0000&crops=F0000&crops=W1000"
                               "&crops=O1000&crops=N0000&crops=C1110&crops=C1120&crops=C1300&crops=C1500&crops=R1000"
                               "&crops=I5000&crops=I2300&strucpro=MAR_THS_HA&strucpro=AR_THS_HA&strucpro=HPRD_THS_T"),
    "hayvan": ("apro_mt_ls_r", f"{geo(G2)}&sinceTimePeriod=2000&animals=A2000&animals=A2300F&animals=A2400"
                               "&animals=A4100&animals=A4200&animals=A3100"),
    "sut": ("apro_mk_farm_r", f"{geo(G2)}&sinceTimePeriod=2000"),
    "hastane_yatak": ("hlth_rs_bdsrg2", f"{geo(G2)}&sinceTimePeriod=2008&unit=P_HTHAB"),
    "yoksulluk_tr": ("ilc_li41", "geo=TR&geo=TR61&sinceTimePeriod=2008"),
    "konut_yuku_tr": ("ilc_lvho07_r", "geo=TR&geo=TR61&sinceTimePeriod=2008"),
}

CINS = {"T": "toplam", "M": "erkek", "F": "kadın"}
YAS = {"Y15-64": "15-64 yaş", "Y20-64": "20-64 yaş", "Y15-24": "15-24 yaş", "Y55-64": "55-64 yaş",
       "Y15-74": "15-74 yaş", "Y15-29": "15-29 yaş", "Y_GE15": "15+ yaş"}
GDP_BIRIM = {
    "EUR_HAB": ("Kişi başı GSYH", "avro (cari)"),
    "PPS_EU27_2020_HAB": ("Kişi başı GSYH (satın alma gücü standardı)", "SGS (AB-27=2020)"),
    "PPS_HAB_EU27_2020": ("Kişi başı GSYH, AB-27 ortalamasına göre (SGS)", "endeks (AB-27=100)"),
    "MIO_EUR": ("GSYH, avro", "milyon avro (cari)"),
    "MIO_NAC": ("GSYH, TL", "milyon TL (cari)"),
}
NACE = {
    "TOTAL": "Toplam", "A": "Tarım, ormancılık ve balıkçılık", "B-E": "Sanayi (inşaat hariç)", "C": "İmalat",
    "F": "İnşaat", "G-I": "Ticaret, ulaştırma, konaklama ve yiyecek", "J": "Bilgi ve iletişim",
    "K": "Finans ve sigorta", "L": "Gayrimenkul", "M_N": "Mesleki, bilimsel, idari hizmetler",
    "O-Q": "Kamu yönetimi, eğitim, sağlık", "R-U": "Kültür, sanat, eğlence ve diğer hizmetler",
}
NUFUS_YAPI = {
    "MEDAGEPOP": ("Medyan yaş", "yıl"), "OLDDEP1": ("Yaşlı bağımlılık oranı (65+/15-64)", "%"),
    "YOUNGDEP1": ("Genç bağımlılık oranı (0-14/15-64)", "%"), "DEPRATIO1": ("Toplam yaş bağımlılık oranı", "%"),
    "PC_Y0_14": ("Nüfus payı: 0-14 yaş", "% (toplam nüfus)"), "PC_Y65_MAX": ("Nüfus payı: 65+ yaş", "% (toplam nüfus)"),
}
GIND = {
    "JAN": ("Nüfus (1 Ocak)", "kişi"), "GROWRT": ("Kaba nüfus artış hızı", "binde"),
    "NATGROWRT": ("Kaba doğal artış hızı", "binde"), "CNMIGRATRT": ("Kaba net göç hızı (istatistiksel düzeltme dahil)", "binde"),
    "GBIRTHRT": ("Kaba doğum hızı", "binde"), "GDEATHRT": ("Kaba ölüm hızı", "binde"),
    "CNMIGRAT": ("Net göç (istatistiksel düzeltme dahil)", "kişi"), "LBIRTH": ("Canlı doğum", "kişi"),
    "DEATH": ("Ölüm", "kişi"),
}
KONAKLAMA = {"DOM": "yerleşik (yurt içi)", "FOR": "yabancı (yurt dışı)", "TOTAL": "toplam"}
KAPASITE = {"ESTBL": ("Turizm konaklama tesisi sayısı", "adet"), "BEDPL": ("Turizm konaklama yatak sayısı", "yatak"),
            "BEDRM": ("Turizm konaklama oda sayısı", "oda")}
URUN = {
    "UAA": "Kullanılan tarım alanı", "ARA": "Ekilebilir arazi", "PECR": "Çok yıllık bitkiler",
    "V0000_S0000": "Taze sebze (kavun-karpuz dahil) ve çilek", "T0000": "Narenciye",
    "F0000": "Meyve, sert kabuklu (narenciye, üzüm, çilek hariç)", "W1000": "Üzüm", "O1000": "Zeytin",
    "N0000": "Çiçek ve süs bitkileri", "C1110": "Ekmeklik buğday", "C1120": "Makarnalık buğday", "C1300": "Arpa",
    "C1500": "Dane mısır", "R1000": "Patates", "I5000": "Tıbbi ve aromatik bitkiler", "I2300": "Pamuk (lif)",
}
URUN_OLCU = {"MAR_THS_HA": ("ana alan", "bin hektar"), "AR_THS_HA": ("alan (ekilen/hasat)", "bin hektar"),
             "HPRD_THS_T": ("hasat edilen üretim", "bin ton")}
HAYVAN = {"A2000": "Sığır (canlı)", "A2300F": "Süt ineği", "A2400": "Manda", "A4100": "Koyun", "A4200": "Keçi",
          "A3100": "Domuz"}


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
    """JSON-stat 2.0 -> (satırlar, güncelleme). Her satırda boyut kodları, 'deger' ve 'bayrak'."""
    d = json.loads(f.read_text(encoding="utf-8"))
    dims, size = d["id"], d["size"]
    cats = {k: {v: kk for kk, v in d["dimension"][k]["category"]["index"].items()} for k in dims}
    bayrak = d.get("status", {})
    out = []
    for idx, val in d["value"].items():
        if val is None:
            continue
        i, pos = int(idx), []
        for s in reversed(size):
            pos.append(i % s)
            i //= s
        r = {k: cats[k][p] for k, p in zip(dims, reversed(pos))}
        r["deger"] = val
        r["bayrak"] = bayrak.get(idx, "")
        out.append(r)
    return out, d.get("updated", "")


BAYRAK = {"p": "geçici", "e": "tahmini", "b": "seri kırılması", "u": "düşük güvenilirlik", "n": "anlamlı değil",
          "d": "tanım farklı", "c": "gizli", "s": "Eurostat tahmini"}


def main():
    HAM.mkdir(parents=True, exist_ok=True)
    if "--isle" not in sys.argv:
        for ad, (tablo, q) in SORGU.items():
            v = getir(f"{ES_API}/{tablo}?{q}&format=JSON&lang=EN")
            if v:
                (HAM / f"{ad}.json").write_bytes(v)
                print("ESTAT", ad, tablo, len(v))
            else:
                print("ESTAT yok:", ad, tablo)
        (HAM / "INDIRME_TARIHI.txt").write_text(time.strftime("%Y-%m-%d %H:%M UTC\n", time.gmtime()), encoding="utf-8")

    satir = []

    def ekle(ind, x, unit, tablo, guncel, note="", val=None, bayrak=None):
        g = x["geo"]
        if g not in ADLAR:
            return
        fl = (x.get("bayrak", "") if bayrak is None else bayrak).lower()
        notlar = [ADLAR[g], f"Eurostat {tablo}; güncelleme {guncel[:10]}"]
        if note:
            notlar.append(note)
        if fl:
            notlar.append("bayrak: " + ", ".join(f"{c} ({BAYRAK.get(c, '?')})" for c in fl if c.strip()))
        satir.append(dict(indicator=ind, region=g, period=str(x["time"]),
                          value=round(float(x["deger"] if val is None else val), 4), unit=unit,
                          status="geçici veri" if "p" in fl else "gerçekleşme",
                          source="Eurostat (TR verisi TÜİK)", source_url=ES_VIEW.format(tablo),
                          note="; ".join(notlar), tema=TEMA))

    def oku(ad):
        f = HAM / f"{ad}.json"
        if not f.exists():
            print("ham yok:", ad, file=sys.stderr)
            return [], ""
        return jsonstat(f)

    # --- GSYH: NUTS-2 ve TR için nama_10r_2gdp, NUTS-3 için nama_10r_3gdp
    r, g = oku("gsyh_nuts2")
    for x in r:
        if x["unit"] in GDP_BIRIM:
            ad, birim = GDP_BIRIM[x["unit"]]
            ekle(ad, x, birim, "nama_10r_2gdp", g)
    r, g = oku("gsyh_nuts3")
    for x in r:
        if x["unit"] in GDP_BIRIM and len(x["geo"]) == 5:
            ad, birim = GDP_BIRIM[x["unit"]]
            ekle(ad, x, birim, "nama_10r_3gdp", g)
    r, g = oku("gsyh_buyume")
    for x in r:
        if x["unit"] == "PCH_PRE":
            ad = "Reel GSYH büyümesi" if x["na_item"] == "B1GQ" else "Reel brüt katma değer büyümesi"
            ekle(ad, x, "% (önceki yıla göre)", "nama_10r_2gvagr", g)
    r, g = oku("gsyh_nufus")
    for x in r:
        ekle("Ortalama nüfus (bölgesel hesaplar)", x, "bin kişi", "nama_10r_3popgdp", g)

    # --- Katma değer: sektör düzeyi (milyon TL) ve payı (%, hesaplanmış)
    r, g = oku("katma_deger")
    toplam = {(x["geo"], x["time"]): x["deger"] for x in r if x["unit"] == "CP_MNAC" and x["nace_r2"] == "TOTAL"}
    for x in r:
        if x["nace_r2"] not in NACE:
            continue
        if x["unit"] == "CP_MNAC":
            ekle(f"Brüt katma değer: {NACE[x['nace_r2']]}", x, "milyon TL (cari)", "nama_10r_3gva", g,
                 f"NACE Rev.2 {x['nace_r2']}")
            t = toplam.get((x["geo"], x["time"]))
            if x["nace_r2"] != "TOTAL" and t:
                ekle(f"Brüt katma değer payı: {NACE[x['nace_r2']]}", x, "% (bölge toplam BKD)", "nama_10r_3gva", g,
                     f"hesaplanmış: sektör BKD / toplam BKD (cari TL); NACE Rev.2 {x['nace_r2']}",
                     val=100 * x["deger"] / t)

    # --- İşgücü
    r, g = oku("istihdam_orani")
    for x in r:
        ekle(f"İstihdam oranı, {YAS[x['age']]}, {CINS[x['sex']]}", x, "% (yaş grubundaki nüfus)", "lfst_r_lfe2emprt", g)
    r, g = oku("issizlik")
    for x in r:
        ekle(f"İşsizlik oranı, {YAS[x['age']]}, {CINS[x['sex']]}", x, "% (işgücü)", "lfst_r_lfu3rt", g)
    r, g = oku("katilim")
    for x in r:
        ekle(f"İşgücü, {YAS[x['age']]}, {CINS[x['sex']]}", x, "bin kişi", "lfst_r_lfp2act", g)
    r, g = oku("katilim_oran")
    for x in r:
        ekle(f"İşgücüne katılma oranı, {YAS[x['age']]}, {CINS[x['sex']]}", x, "% (yaş grubundaki nüfus)",
             "lfst_r_lfp2actrt", g)
    r, g = oku("istihdam_sektor")
    for x in r:
        if x["nace_r2"] in NACE:
            ekle(f"İstihdam (15+ yaş): {NACE[x['nace_r2']]}", x, "bin kişi", "lfst_r_lfe2en2", g,
                 f"NACE Rev.2 {x['nace_r2']}")
    r, g = oku("neet")
    for x in r:
        ekle(f"Ne eğitimde ne istihdamda (NEET), 15-29 yaş, {CINS[x['sex']]}", x, "% (yaş grubundaki nüfus)",
             "edat_lfse_22", g)

    # --- Nüfus ve yaş yapısı
    r, g = oku("nufus_yas")
    yas_ad = {"TOTAL": "toplam", "Y_LT15": "0-14 yaş", "Y15-64": "15-64 yaş", "Y_GE65": "65+ yaş"}
    for x in r:
        if x["age"] in yas_ad:
            ekle(f"Nüfus (1 Ocak): {yas_ad[x['age']]}", x, "kişi", "demo_r_pjanaggr3", g)
    r, g = oku("nufus_yapi")
    for x in r:
        ad, birim = NUFUS_YAPI[x["indic_de"]]
        ekle(ad, x, birim, "demo_r_pjanind3", g)
    r, g = oku("nufus_degisim")
    for x in r:
        if x["indic_de"] in GIND and x["indic_de"] != "JAN":  # JAN demo_r_pjanaggr3 ile aynı; tekrar etme
            ad, birim = GIND[x["indic_de"]]
            ekle(ad, x, birim, "demo_r_gind3", g)
    r, g = oku("nufus_yogunluk")
    for x in r:
        ekle("Nüfus yoğunluğu", x, "kişi/km²", "demo_r_d3dens", g)
    r, g = oku("dogurganlik")
    for x in r:
        ekle("Toplam doğurganlık hızı", x, "çocuk/kadın", "demo_r_find2", g)
    r, g = oku("yasam_beklentisi")
    for x in r:
        ekle(f"Doğuşta beklenen yaşam süresi, {CINS[x['sex']]}", x, "yıl", "demo_r_mlifexp", g)

    # --- Turizm
    r, g = oku("turizm_geceleme")
    for x in r:
        if x["unit"] == "NR":
            ekle(f"Turizm konaklama geceleme sayısı, {KONAKLAMA[x['c_resid']]}", x, "geceleme", "tour_occ_nin2", g,
                 "otel, tatil ve kısa süreli konaklama, kamp yerleri (NACE I55.1-I55.3)")
        elif x["unit"] == "P_THAB" and x["c_resid"] == "TOTAL":
            ekle("Turizm konaklama geceleme yoğunluğu", x, "geceleme / bin kişi", "tour_occ_nin2", g,
                 "NACE I55.1-I55.3")
    r, g = oku("turizm_gelis")
    for x in r:
        ekle(f"Turizm konaklama tesislerine geliş sayısı, {KONAKLAMA[x['c_resid']]}", x, "kişi", "tour_occ_arn2", g,
             "NACE I55.1-I55.3")
    r, g = oku("turizm_kapasite")
    for x in r:
        if x["accomunit"] in KAPASITE:
            ad, birim = KAPASITE[x["accomunit"]]
            ekle(ad, x, birim, "tour_cap_nuts2", g, "NACE I55.1-I55.3")
    r, g = oku("turizm_doluluk")
    for x in r:
        if x.get("accomunit") == "BEDPL":
            ekle("Otel yatak net doluluk oranı", x, "%", "tour_occ_anor2", g, "oteller ve benzeri (NACE I55.1)")

    # --- Tarım
    r, g = oku("bitkisel")
    for x in r:
        if x["crops"] in URUN and x["strucpro"] in URUN_OLCU:
            olcu, birim = URUN_OLCU[x["strucpro"]]
            ekle(f"Bitkisel üretim, {URUN[x['crops']]}: {olcu}", x, birim, "apro_cpnhr", g, f"ürün kodu {x['crops']}")
    r, g = oku("hayvan")
    for x in r:
        if x["animals"] in HAYVAN:
            ekle(f"Hayvan varlığı: {HAYVAN[x['animals']]}", x, "bin baş", "apro_mt_ls_r", g, f"kod {x['animals']}")
    r, g = oku("sut")
    for x in r:
        ekle("Çiftlikte inek sütü üretimi", x, "bin ton", "apro_mk_farm_r", g, "çiğ inek sütü (D1110A)")

    # --- Sağlık ve ulusal sosyal bağlam (TR61 için yayımlanmayanlar yalnız TR satırı verir)
    r, g = oku("hastane_yatak")
    for x in r:
        ekle("Hastane yatağı", x, "yatak / 100 bin kişi", "hlth_rs_bdsrg2", g)
    r, g = oku("yoksulluk_tr")
    for x in r:
        ekle("Göreli yoksulluk riski oranı (sosyal transferler sonrası)", x, "% (nüfus)", "ilc_li41", g,
             "Gelir ve Yaşam Koşulları Araştırması; TR61 için Eurostat'ta yayımlanmıyor")
    r, g = oku("konut_yuku_tr")
    for x in r:
        ekle("Konut maliyeti aşırı yük oranı", x, "% (nüfus)", "ilc_lvho07_r", g,
             "konut giderleri harcanabilir gelirin %40'ından fazla; TR61 için Eurostat'ta yayımlanmıyor")

    df = pd.DataFrame(satir)
    kolon = ["indicator", "region", "period", "value", "unit", "status", "source", "source_url", "note", "tema"]
    df = df[kolon].sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    bos = df.isna().sum().sum() + (df.astype(str) == "").sum().sum()
    if tekrar or bos:
        print(df[df.duplicated(["indicator", "region", "period"], keep=False)].groupby("indicator").size().to_string(), file=sys.stderr)
        raise SystemExit(f"Doğrulama hatası: {tekrar} tekrar, {bos} boş hücre")
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Antalya bölgesel profili veri paketi (TR61 / TR611, karşılaştırmalı)", "tarih": TARIH,
         "satir": len(df), "sema": kolon, "veri": df.to_dict(orient="records")},
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır;", df["indicator"].nunique(), "gösterge")
    print(df.groupby("region").size().to_string())


if __name__ == "__main__":
    main()
