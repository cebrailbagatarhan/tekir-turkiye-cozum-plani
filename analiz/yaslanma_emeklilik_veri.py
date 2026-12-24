#!/usr/bin/env python3
"""Nüfus, yaşlanma ve emeklilik yükü veri paketi.

Kullanım: python analiz/yaslanma_emeklilik_veri.py          (indir + işle; BM dosyaları 350 MB, süzülerek saklanır)
          python analiz/yaslanma_emeklilik_veri.py --isle   (yalnız veriler/ham/yaslanma_emeklilik/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-23)
Çıktı: veriler/yaslanma-emeklilik-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/yaslanma_emeklilik/

Kaynaklar (hepsi kamuya açık):
  - BM World Population Prospects 2024 (CC BY 3.0 IGO): 1950-2023 kurum tahmini, 2024-2100 projeksiyon (orta, düşük, yüksek, sabit
    doğurganlık, sıfır göç)
  - Eurostat: demo_pjanind, demo_r_pjanind3, demo_gind, demo_find (nüfus), spr_pns_ben, spr_exp_pens, spr_exp_func, spr_exp_fol
    (sosyal koruma), ilc_pnp2, ilc_pnp3, ilc_pns6, ilc_di03, ilc_peps01n, ilc_lvps30 (yaşlı geliri), lfsa_ergan, lfsa_egan,
    lfsi_dwl_a (istihdam)
  - OECD: DSD_PAG@DF_PAG (Pensions at a Glance)
Senaryo satırları bu derlemenin hesabıdır; tahmin değildir (varsayımlar md dosyasında ve note sütununda).
"""
import csv
import io
import json
import os
import pathlib
import sys
import tempfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "yaslanma_emeklilik"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-23")
CIKTI = KOK / "veriler" / f"yaslanma-emeklilik-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Nüfus, yaşlanma ve emeklilik yükü"

ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ES_SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
PAG_URL = "https://sdmx.oecd.org/public/rest/data/OECD.ELS.SPD,DSD_PAG@DF_PAG,/all?format=csvfilewithlabels&startPeriod=2000"
PAG_SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_PAG%40DF_PAG&df[ag]=OECD.ELS.SPD"
WPP = "https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/"
WPP_SAYFA = "https://population.un.org/wpp/"
WPP_DOSYA = {"yas": "WPP2024_PopulationByAge5GroupSex_Medium.csv.gz", "yas_v": "WPP2024_PopulationByAge5GroupSex_OtherVariants.csv.gz",
             "gos": "WPP2024_Demographic_Indicators_Medium.csv.gz", "gos_v": "WPP2024_Demographic_Indicators_OtherVariants.csv.gz"}

AKRAN = ["TR", "PL", "RO", "HU", "DE", "ES", "IT", "GR", "CZ", "BG", "MX", "BR"]
ES_GEO = "".join("&geo=" + {"GR": "EL"}.get(g, g) for g in AKRAN if g not in ("MX", "BR")) + "&geo=EU27_2020"
BOLGE = {"EL": "GR", "EU27_2020": "AB-27"}
ISO3 = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "DEU": "DE", "ESP": "ES", "ITA": "IT", "GRC": "GR", "CZE": "CZ", "BGR": "BG",
        "MEX": "MX", "BRA": "BR", "OECD": "OECD"}
# BM dosyasındaki konum kodları: akranlar + yaşlanmada önde giden ya da benzer yoldaki ülkeler + toplamlar
WPP_YER = {792: "TR", 616: "PL", 642: "RO", 348: "HU", 276: "DE", 724: "ES", 380: "IT", 300: "GR", 203: "CZ", 100: "BG", 484: "MX", 76: "BR",
           410: "KR", 392: "JP", 250: "FR", 156: "CN", 764: "TH", 152: "CL", 1551: "AB-27", 1505: "OECD", 900: "WLD"}
VARYANT = {3: "yüksek doğurganlık", 4: "düşük doğurganlık", 5: "sabit doğurganlık", 7: "sıfır göç"}


def p(ad, *deger):
    return "".join(f"&{ad}={d}" for d in deger)


YAS5 = [f"Y{a}-{a + 4}" for a in range(15, 75, 5)] + ["Y_GE75"]
ISLER = {
    "es_nufus_yapisi.json": "demo_pjanind?" + p("indic_de", "PC_Y65_MAX", "PC_Y80_MAX", "MEDAGEPOP", "OLDDEP1", "OLDDEP3")[1:] + ES_GEO
    + "&sinceTimePeriod=2005",
    "es_nufus_il.json": "demo_r_pjanind3?" + p("indic_de", "PC_Y65_MAX", "MEDAGEPOP", "OLDDEP1")[1:] + "&sinceTimePeriod=2014&geoLevel=nuts3",
    "es_nufus_nuts2.json": "demo_r_pjanind3?" + p("indic_de", "PC_Y65_MAX", "MEDAGEPOP", "OLDDEP1")[1:] + "&sinceTimePeriod=2014&geoLevel=nuts2",
    "es_nufus_hareket.json": "demo_gind?geo=TR" + p("indic_de", "AVG", "JAN", "LBIRTH", "DEATH", "NATGROWRT", "CNMIGRAT") + "&sinceTimePeriod=2007",
    "es_nufus_ort.json": "demo_gind?indic_de=AVG" + ES_GEO + "&sinceTimePeriod=2006",
    "es_dogurganlik.json": "demo_find?indic_de=TOTFERRT" + ES_GEO + "&sinceTimePeriod=2009",
    "es_emekli_sayi.json": "spr_pns_ben?spdepm=TOTAL" + p("spdepb", "TOTAL", "OLD_SRV", "OLD_TOT", "OLD", "AOLD", "DIS_TOT", "SRV") + ES_GEO,
    "es_emekli_primsiz.json": "spr_pns_ben?spdepm=MT&sex=T&spdepb=OLD&spdepb=SRV&spdepb=DIS&geo=TR",
    "es_emekli_harcama.json": "spr_exp_pens?spdepm=TOTAL" + p("unit", "PC_GDP", "MIO_NAC") + ES_GEO,
    "es_sosyal_islev.json": "spr_exp_func?spdeps=SPR" + p("spfunc", "TOTAL", "OLD", "SRV", "FAM", "UNE", "SICK", "DIS") + p("unit", "PC_GDP") + ES_GEO,
    "es_yaslilik_turu.json": "spr_exp_fol?spdepm=TOTAL&unit=PC_GDP" + p("spdep", "SPR", "CASH_P", "CASH_P_CARE", "CASH_LUMP", "KND") + ES_GEO,
    "es_goreli_gelir.json": "ilc_pnp2?age=Y_GE65" + ES_GEO,
    "es_ikame.json": "ilc_pnp3?" + ES_GEO[1:],
    "es_emekli_yoksulluk.json": "ilc_pns6?rskpovth=B_60" + ES_GEO,
    "es_ortanca_gelir.json": "ilc_di03?statinfo=MED_EI&sex=T" + p("age", "Y_GE65", "Y18-64", "TOTAL") + p("unit", "PPS", "NAC") + ES_GEO,
    "es_arope.json": "ilc_peps01n?unit=PC&age=Y_GE65" + ES_GEO,
    "es_hane65.json": "ilc_lvps30?unit=PC" + ES_GEO,
    "es_istihdam_orani.json": "lfsa_ergan?citizen=TOTAL" + p("age", *YAS5, "Y55-64", "Y20-64", "Y_GE65")
    + "&geo=TR&geo=EU27_2020&sinceTimePeriod=2006",
    "es_istihdam_orani_akran.json": "lfsa_ergan?citizen=TOTAL" + p("age", "Y55-59", "Y60-64", "Y65-69", "Y55-64")
    + "".join("&geo=" + {"GR": "EL"}.get(g, g) for g in AKRAN if g not in ("TR", "MX", "BR")) + "&sinceTimePeriod=2010",
    "es_istihdam.json": "lfsa_egan?citizen=TOTAL&sex=T" + p("age", "Y_GE15", "Y15-64", "Y20-64") + ES_GEO + "&sinceTimePeriod=2006",
    "es_calisma_omru.json": "lfsi_dwl_a?" + ES_GEO[1:],
    "es_fiyat.json": "prc_hicp_aind?geo=TR&coicop=CP00&unit=INX_A_AVG",
}
CINS = {"F": "kadın", "M": "erkek"}
PAG = {  # Pensions at a Glance ölçüleri: (gösterge adı, birim)
    "ELMEA": ("İşgücü piyasasından fiilî çıkış yaşı", "yaş"), "EYLME": ("İşgücü piyasasından çıkıştan sonra beklenen ömür", "yıl"),
    "CRPLF22": ("Bugün emekli olabilme yaşı, 22 yaşında işe girmiş kişi", "yaş"),
    "FRPLF22": ("Gelecekte emekli olabilme yaşı, bugün 22 yaşında işe giren kişi", "yaş"),
    "PEP": ("Kamu emeklilik harcaması (OECD)", "% (GSYH)"), "PPEP": ("Kamu emeklilik harcaması, projeksiyon (OECD)", "% (GSYH)"),
    "PTOP": ("66 yaş üstü gelirinde kamu transferinin payı", "% (brüt gelir)"),
    "EIOP": ("66 yaş üstü gelirinde çalışma gelirinin payı", "% (brüt gelir)"),
    "CIOP": ("66 yaş üstü gelirinde sermaye gelirinin payı", "% (brüt gelir)"),
    "OCOP": ("66 yaş üstü gelirinde meslekî emeklilik payı", "% (brüt gelir)"),
    "GPW100": ("Brüt emeklilik serveti, ortalama ücretli", "yıllık ücret katı")}
BAYRAK = {"b": "seri kırılması", "p": "geçici", "e": "tahmin", "i": "kurum tahmini", "d": "tanım farklı", "u": "düşük güvenilirlik",
          "s": "Eurostat tahmini", "r": "revize"}
OECD_DURUM = {"A": "", "B": "seri kırılması", "E": "tahmin", "P": "geçici", "I": "kurum tahmini", "U": "düşük güvenilirlik", "D": "tanım farklı"}


def getir(url, deneme=4, sure=90):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=sure) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:140]} ({e})", file=sys.stderr)
            time.sleep(4 * (i + 1))
    return None


def wpp_suz(kls):
    """Büyük BM dosyalarını süzer: yalnız gereken yerler, yıllar ve sütunlar ham klasöre yazılır (değerler değiştirilmez)."""
    def oku_csv(ad, sut):
        return pd.read_csv(kls / WPP_DOSYA[ad], usecols=sut, encoding="utf-8-sig", low_memory=False)
    sut = ["LocID", "ISO2_code", "LocTypeName", "Location", "VarID", "Time", "AgeGrp", "AgeGrpStart", "PopMale", "PopFemale", "PopTotal"]
    d = oku_csv("yas", sut)
    d = d[d.Time <= 2100]
    s = d[d.LocID.isin(WPP_YER)]
    s.pivot(index=["LocID", "Time"], columns="AgeGrpStart", values="PopTotal").to_csv(HAM / "wpp_yas_orta.csv")
    t = s[s.LocID == 792][["VarID", "Time", "AgeGrpStart", "PopMale", "PopFemale"]]
    v = oku_csv("yas_v", sut)
    v = v[(v.LocID == 792) & v.VarID.isin(VARYANT) & (v.Time <= 2100)][["VarID", "Time", "AgeGrpStart", "PopMale", "PopFemale"]]
    pd.concat([t[t.Time >= 2000], v]).to_csv(HAM / "wpp_yas_tr.csv", index=False)
    u = d[d.ISO2_code.notna()]
    top = u.groupby(["ISO2_code", "Location", "Time"]).PopTotal.sum().rename("PopTotal")
    yas = u[u.AgeGrpStart >= 65].groupby(["ISO2_code", "Location", "Time"]).PopTotal.sum().rename("Pop65")
    w = pd.concat([top, yas], axis=1).round(3).reset_index()
    buyuk = w[(w.Time == 2023) & (w.PopTotal >= 5000)].ISO2_code
    w[w.ISO2_code.isin(buyuk)].to_csv(HAM / "wpp_65ustu_ulkeler.csv", index=False)
    g = ["LocID", "VarID", "Time", "TPopulation1July", "MedianAgePop", "TFR", "Births", "LEx", "LE65", "NetMigrations"]
    a, b = oku_csv("gos", g), oku_csv("gos_v", g)
    pd.concat([a[a.LocID.isin(WPP_YER) & (a.Time <= 2100)], b[(b.LocID == 792) & b.VarID.isin(VARYANT) & (b.Time <= 2100)]]) \
        .to_csv(HAM / "wpp_gosterge.csv", index=False)


def indir():
    HAM.mkdir(parents=True, exist_ok=True)

    def yaz(ad):
        b = getir(ES + ISLER[ad])
        if b is None:
            raise SystemExit(f"ALINAMADI {ad}")
        if ad.startswith("es_nufus_il") or ad.startswith("es_nufus_nuts2"):
            b = tr_bolgeleri(b)
        (HAM / ad).write_bytes(b)
        print("indirildi", ad, len(b))
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(yaz, ISLER))
    d = pd.read_csv(io.BytesIO(getir(PAG_URL)), low_memory=False)
    d = d[d.REF_AREA.isin(ISO3) & d.MEASURE.isin(PAG)]
    d[["REF_AREA", "MEASURE", "Measure", "UNIT_MEASURE", "SEX", "AGE", "OPTIONALITY", "Optionality", "TIME_PERIOD", "OBS_VALUE", "OBS_STATUS"]] \
        .to_csv(HAM / "oecd_pag.csv", index=False)
    onbellek = os.environ.get("WPP_KLASOR")  # daha önce indirilmiş BM dosyaları varsa
    with tempfile.TemporaryDirectory() as gec:
        kls = pathlib.Path(onbellek or gec)
        if not onbellek:
            with ThreadPoolExecutor(4) as ex:
                list(ex.map(lambda f: (kls / f).write_bytes(getir(WPP + f, sure=600)), WPP_DOSYA.values()))
        wpp_suz(kls)
    (HAM / "KAYNAKLAR.txt").write_text(
        time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime()) + "\n".join(f"{a}: {ES + u}" for a, u in ISLER.items())
        + "\n(es_nufus_il ve es_nufus_nuts2 yalnız TR bölgelerine süzüldü)\n"
        + f"oecd_pag.csv: {PAG_URL} (yalnız kullanılan ülke, ölçü ve sütunlar)\n"
        + f"wpp_yas_orta.csv, wpp_65ustu_ulkeler.csv: {WPP + WPP_DOSYA['yas']} (süzüldü)\n"
        + f"wpp_yas_tr.csv: {WPP + WPP_DOSYA['yas']} ve {WPP + WPP_DOSYA['yas_v']} (süzüldü)\n"
        + f"wpp_gosterge.csv: {WPP + WPP_DOSYA['gos']} ve {WPP + WPP_DOSYA['gos_v']} (süzüldü)\n", encoding="utf-8")


def coz(j):
    """JSON-stat 2.0'ı satırlara çevirir."""
    ids, boy = j["id"], j["size"]
    kod = [sorted(j["dimension"][d]["category"]["index"], key=j["dimension"][d]["category"]["index"].get) for d in ids]
    for i, v in j["value"].items():
        n, t = int(i), {}
        for d in range(len(boy) - 1, -1, -1):
            t[ids[d]] = kod[d][n % boy[d]]
            n //= boy[d]
        yield {**t, "value": v, "flag": j.get("status", {}).get(i, "")}


def tr_bolgeleri(b):
    j = json.loads(b)
    ad = j["dimension"]["geo"]["category"]["label"]
    R = [r for r in coz(j) if r["geo"].startswith("TR")]
    return json.dumps({"kayit": "yalnız TR bölgelerine süzülmüş", "label": j["label"], "updated": j.get("updated"),
                       "geo": {k: v for k, v in ad.items() if k.startswith("TR")},
                       "satir": [[r["indic_de"], r["unit"], r["geo"], r["time"], r["value"], r["flag"]] for r in R]},
                      ensure_ascii=False, separators=(",", ":")).encode()



def oku(ad):
    """JSON-stat dosyasını tabloya çevirir; gizli/eksik bayraklı (c, n, z) değerleri atar."""
    R = [r for r in coz(json.loads((HAM / ad).read_text(encoding="utf-8")))
         if r["value"] is not None and not set(r["flag"]) & set("cnz")]
    d = pd.DataFrame(R)
    d["bolge"] = d.geo.map(lambda g: BOLGE.get(g, g))
    d["yil"] = d.time.astype(int)
    return d


satir = []


def durum(*bayraklar, sozluk=BAYRAK, turet=False):
    ad = []
    for b in bayraklar:
        for h in (b if sozluk is BAYRAK else [b]):
            a = sozluk[h]  # tanınmayan bayrak hata versin
            if a and a not in ad:
                ad.append(a)
    ana = next((x for x in ("geçici", "tahmin", "Eurostat tahmini", "kurum tahmini", "düşük güvenilirlik") if x in ad), "gerçekleşme")
    ek = [x for x in ad if x != ana]
    return ana + (f" ({', '.join(ek)})" if ek else "") + (" (türetilmiş)" if turet else "")


def ekle(ind, bolge, per, val, unit, status, source, url, note):
    satir.append(dict(indicator=ind, region=bolge, period=str(per), value=round(float(val), 4), unit=unit, status=status,
                      source=source, source_url=url, note=note, tema=TEMA))


def es_ekle(bolge, yil, val, ind, unit, veri, note, *bayrak, turet=False):
    ekle(ind, bolge, yil, val, unit, durum(*bayrak, turet=turet), "Eurostat (TR verisi TÜİK)" if bolge.startswith("TR") else "Eurostat",
         ES_SAYFA.format(veri), f"{veri}; {note}")


# --- BM nüfus tahmin ve projeksiyonları -------------------------------------------------------------------------------------
def bm_durum(yil, varyant="orta senaryo", turet=False):
    return ("kurum tahmini" if yil <= 2023 else f"projeksiyon ({varyant})") + (" (türetilmiş)" if turet else "")


def bm_ekle(ind, bolge, yil, val, unit, note, varyant="orta senaryo", turet=False):
    ekle(ind, bolge, yil, val, unit, bm_durum(int(yil), varyant, turet), "BM World Population Prospects 2024", WPP_SAYFA, "WPP 2024; " + note)


def bm_yas():
    d = pd.read_csv(HAM / "wpp_yas_orta.csv").set_index(["LocID", "Time"])
    d.columns = [int(float(c)) for c in d.columns]
    return d


def bm():
    d = bm_yas()
    top, y65, y80 = d.sum(axis=1), d.loc[:, 65:].sum(axis=1), d.loc[:, 80:].sum(axis=1)
    cag, y55 = d.loc[:, 20:60].sum(axis=1), d.loc[:, 55:].sum(axis=1)
    g = pd.read_csv(HAM / "wpp_gosterge.csv")
    orta = g[g.VarID == 2].set_index(["LocID", "Time"])
    nt = "yıl ortası; 2023'e kadar kurum tahmini, 2024'ten sonra orta senaryo projeksiyonu"
    for (loc, y), t in top.items():
        b, i = WPP_YER[loc], (loc, y)
        if b != "TR" and (y < 1970 or y > 2060) and y % 5:  # TR dışında 1970-2060 yıllık, kalanı beş yılda bir
            continue
        bm_ekle("65 yaş ve üstü nüfus payı (BM, orta senaryo)", b, y, 100 * y65[i] / t, "% (nüfus)", nt, turet=True)
        if b != "TR" and (y < 1990 or (y % 5 and y not in (2023, 2024))):  # öteki göstergeler TR dışında 1990'dan beş yılda bir
            continue
        bm_ekle("Yaşlı bağımlılık oranı, 65+/20-64 (BM, orta senaryo)", b, y, 100 * y65[i] / cag[i], "20-64 yaştaki 100 kişiye", nt, turet=True)
        bm_ekle("80 yaş ve üstü nüfus payı (BM, orta senaryo)", b, y, 100 * y80[i] / t, "% (nüfus)", nt, turet=True)
        bm_ekle("20-64 yaş nüfus (BM, orta senaryo)", b, y, cag[i] / 1e3, "milyon kişi", nt, turet=True)
        bm_ekle("65 yaş ve üstü nüfus (BM, orta senaryo)", b, y, y65[i] / 1e3, "milyon kişi", nt, turet=True)
        r = orta.loc[i]
        bm_ekle("Ortanca yaş (BM, orta senaryo)", b, y, r.MedianAgePop, "yaş", nt)
        bm_ekle("Toplam doğurganlık hızı (BM, orta senaryo)", b, y, r.TFR, "çocuk/kadın", nt)
        if b == "TR":
            bm_ekle("Doğum sayısı (BM, orta senaryo)", b, y, r.Births, "bin", nt)
            bm_ekle("65 yaşında beklenen ömür (BM, orta senaryo)", b, y, r.LE65, "yıl", nt)
            bm_ekle("Nüfus (BM, orta senaryo)", b, y, t / 1e3, "milyon kişi", nt, turet=True)
            bm_ekle("55 yaş ve üstü nüfus (BM, orta senaryo)", b, y, y55[i] / 1e3, "milyon kişi", nt, turet=True)
    # TR: öteki varyantlar
    v = pd.read_csv(HAM / "wpp_yas_tr.csv")
    v["t"] = v.PopMale + v.PopFemale
    for (k, y), h in v[v.VarID != 2].groupby(["VarID", "Time"]):
        if y > 2060 and y % 5:
            continue
        s = h.set_index("AgeGrpStart").t
        e65, c = s[s.index >= 65].sum(), s[(s.index >= 20) & (s.index < 65)].sum()
        ad = VARYANT[k]
        n = f"varyant: {ad}; ilk projeksiyon yılı 2024"
        bm_ekle(f"65 yaş ve üstü nüfus payı (BM, {ad})", "TR", y, 100 * e65 / s.sum(), "% (nüfus)", n, ad, True)
        bm_ekle(f"Yaşlı bağımlılık oranı, 65+/20-64 (BM, {ad})", "TR", y, 100 * e65 / c, "20-64 yaştaki 100 kişiye", n, ad, True)
        bm_ekle(f"20-64 yaş nüfus (BM, {ad})", "TR", y, c / 1e3, "milyon kişi", n, ad, True)
        r = g[(g.VarID == k) & (g.Time == y)].iloc[0]
        if k == 7:  # sıfır göçte doğurganlık orta senaryoyla aynı
            continue
        bm_ekle(f"Toplam doğurganlık hızı (BM, {ad})", "TR", y, r.TFR, "çocuk/kadın", n, ad)
        bm_ekle(f"Doğum sayısı (BM, {ad})", "TR", y, r.Births, "bin", n, ad)
    # TR: yaş piramidi
    for r in v[(v.VarID == 2) & v.Time.isin([2000, 2023, 2025, 2035, 2050, 2075])].itertuples():
        a = int(r.AgeGrpStart)
        yas = "100 yaş ve üstü" if a == 100 else f"{a}-{a + 4} yaş"
        for c, x in (("erkek", r.PopMale), ("kadın", r.PopFemale)):
            bm_ekle(f"Yaş grubuna göre nüfus (BM, orta senaryo): {yas}, {c}", "TR", r.Time, x, "bin kişi", nt)


ESIK = (7, 10, 14, 15, 20, 21)


def bm_hiz():
    """Nüfusu 2023'te 5 milyonu aşan ülkelerde 65+ payının eşikleri ilk aştığı yıl ve eşikler arası süre."""
    d = pd.read_csv(HAM / "wpp_65ustu_ulkeler.csv", keep_default_na=False)
    d["pay"] = 100 * d.Pop65.astype(float) / d.PopTotal.astype(float)
    P = d.pivot(index="Time", columns="ISO2_code", values="pay")
    nt = f"nüfusu 2023'te 5 milyonu aşan {P.shape[1]} ülke içinde; eşiğin ilk aşıldığı yıl ortası; 1950'de eşiğin üstünde olan ülke alınmadı"
    yil = {b: {e: (int(P.index[P[b] >= e][0]) if (P[b] >= e).any() and P[b].iloc[0] < e else None) for e in ESIK} for b in P}
    sec = set(WPP_YER.values()) & set(P)
    for b in sorted(sec):
        for e in ESIK:
            if yil[b][e]:
                bm_ekle(f"65+ payının %{e} eşiğini aştığı yıl (BM)", b, yil[b][e], yil[b][e], "yıl", nt, turet=True)
    for a, z in ((7, 14), (10, 15), (10, 20), (14, 21)):
        sure = {b: yil[b][z] - yil[b][a] for b in P if yil[b][a] and yil[b][z]}
        for b, s in sorted(sure.items()):
            bm_ekle(f"65+ payının %{a}'{'den' if a == 7 else 'dan' if a == 10 else 'ten'} %{z}'{'e' if z in (14, 15) else 'ye' if z == 20 else 'e'} çıkma süresi (BM)",
                    b, yil[b][z], s, "yıl", nt, turet=True)
        if "TR" in sure:
            ic = {b: s for b, s in sure.items() if yil[b][z] <= yil["TR"][z]}  # eşiği TR'den önce ya da aynı yıl geçenler
            ek = f"%{a}'den %{z}'e; eşiği TR'den önce ya da aynı yıl aşan ülkeler"
            bm_ekle(f"65+ payı %{a}-%{z} geçişini TR'ye kadar tamamlayan ülke sayısı (BM)", "TR", yil["TR"][z], len(ic), "ülke", ek, turet=True)
            bm_ekle(f"65+ payı %{a}-%{z} geçişini TR'den kısa sürede tamamlayan ülke sayısı (BM)", "TR", yil["TR"][z],
                    sum(s < sure["TR"] for s in ic.values()), "ülke", ek, turet=True)
    for n in (10, 25):
        for b in sorted(sec):
            y = yil[b][10]
            if y and y + n <= 2100:
                bm_ekle(f"65+ payı, %10 eşiğinden {n} yıl sonra (BM)", b, y + n, P[b][y + n], "% (nüfus)", f"eşik yılı {y}; " + nt, turet=True)


# --- Eurostat ---------------------------------------------------------------------------------------------------------------
def nufus():
    ad = {"PC_Y65_MAX": ("65 yaş ve üstü nüfus payı, 1 Ocak", "% (nüfus)"), "PC_Y80_MAX": ("80 yaş ve üstü nüfus payı, 1 Ocak", "% (nüfus)"),
          "MEDAGEPOP": ("Ortanca yaş, 1 Ocak", "yaş"), "OLDDEP1": ("Yaşlı bağımlılık oranı, 65+/15-64, 1 Ocak", "15-64 yaştaki 100 kişiye"),
          "OLDDEP3": ("Yaşlı bağımlılık oranı, 65+/20-64, 1 Ocak", "20-64 yaştaki 100 kişiye")}
    for r in oku("es_nufus_yapisi.json").itertuples():
        if r.indic_de == "OLDDEP1" and r.bolge not in ("TR", "AB-27"):
            continue
        es_ekle(r.bolge, r.yil, r.value, *ad[r.indic_de], "demo_pjanind", r.indic_de, r.flag)
    for dosya, yillar in (("es_nufus_nuts2.json", None), ("es_nufus_il.json", (2015, 2025))):
        j = json.loads((HAM / dosya).read_text(encoding="utf-8"))
        for i, u, geo, t, v, f in j["satir"]:
            if v is None or (yillar and int(t) not in yillar) or geo == "TR" or i == "OLDDEP1":
                continue
            es_ekle(geo, t, v, *ad[i], "demo_r_pjanind3", f"{j['geo'][geo]}; {i}", f)
    h = {"JAN": ("Nüfus, 1 Ocak", 1e6, "milyon kişi"), "LBIRTH": ("Doğum sayısı", 1e3, "bin"), "DEATH": ("Ölüm sayısı", 1e3, "bin"),
         "NATGROWRT": ("Doğal nüfus artışı", 1, "binde"), "CNMIGRAT": ("Net göç, istatistiksel düzeltme dahil", 1e3, "bin kişi")}
    for r in oku("es_nufus_hareket.json").itertuples():
        if r.indic_de in h:
            a, bol, birim = h[r.indic_de]
            es_ekle("TR", r.yil, r.value / bol, a, birim, "demo_gind", r.indic_de, r.flag)
    for r in oku("es_dogurganlik.json").itertuples():
        es_ekle(r.bolge, r.yil, r.value, "Toplam doğurganlık hızı", "çocuk/kadın", "demo_find", "TOTFERRT", r.flag)


AYLIK = {"TOTAL": "bütün aylıklar", "OLD_SRV": "yaşlılık ve dul-yetim", "OLD_TOT": "yaşlılık (erken dahil)", "OLD": "yaşlılık (standart)",
         "AOLD": "erken yaşlılık", "DIS_TOT": "malullük", "DIS": "malullük", "SRV": "dul-yetim", "ERRC": "çalışma gücü kaybına bağlı erken emeklilik",
         "ERLM": "işgücü piyasası nedeniyle erken emeklilik", "PART": "kısmi emeklilik"}


def emeklilik():
    d = oku("es_emekli_sayi.json")
    d = d[d.value > 0]  # 0'lar yayımlanmayan alt tür yer tutucusu
    kisi = "yıl sonu; birden çok aylık alan bir kez sayılır"
    for r in d.itertuples():
        if r.bolge != "TR" and (r.yil < 2008 or r.sex != "T" or r.spdepb not in ("TOTAL", "OLD_SRV", "OLD_TOT", "SRV")):
            continue
        c = "" if r.sex == "T" else ", " + CINS[r.sex]
        es_ekle(r.bolge, r.yil, r.value / 1e6, f"Aylık alan kişi: {AYLIK[r.spdepb]}{c}", "milyon kişi", "spr_pns_ben", f"{r.spdepb}; {kisi}", r.flag)
    for r in oku("es_emekli_primsiz.json").itertuples():
        if r.value > 0:
            es_ekle("TR", r.yil, r.value / 1e6, f"Aylık alan kişi, gelir testine bağlı: {AYLIK[r.spdepb]}", "milyon kişi", "spr_pns_ben", f"{r.spdepb}/MT; {kisi}", r.flag)
    h = oku("es_emekli_harcama.json")
    for r in h[h.value > 0].itertuples():
        if r.bolge != "TR" and (r.yil < 2008 or r.spdepb not in ("TOTAL", "OLD", "SRV")):
            continue
        if r.unit == "PC_GDP":
            es_ekle(r.bolge, r.yil, r.value, f"Emekli aylığı harcaması: {AYLIK[r.spdepb]}", "% (GSYH)", "spr_exp_pens", f"{r.spdepb}; brüt, ESSPROS", r.flag)
        elif r.bolge == "TR" and r.spdepb == "TOTAL":
            es_ekle("TR", r.yil, r.value / 1e3, "Emekli aylığı harcaması, cari: bütün aylıklar", "milyar TRY", "spr_exp_pens", "TOTAL; brüt, ESSPROS", r.flag)
    # türetilenler: kişi başına aylık, çalışan başına emekli
    T = {k: x.set_index(["bolge", "yil"]) for k, x in (
        ("n", d[(d.sex == "T") & (d.spdepb == "TOTAL")]), ("os", d[(d.sex == "T") & (d.spdepb == "OLD_SRV")]),
        ("h", h[(h.unit == "PC_GDP") & (h.spdepb == "TOTAL")]), ("tl", h[(h.unit == "MIO_NAC") & (h.spdepb == "TOTAL")]),
        ("p", oku("es_nufus_ort.json")))}
    e = oku("es_istihdam.json")
    T["e"] = e[e.age == "Y_GE15"].set_index(["bolge", "yil"])
    f = oku("es_fiyat.json").set_index("yil").value
    for i in T["n"].index:
        b, y = i
        if b != "TR" and y < 2008:
            continue
        n, fn = T["n"].value[i], T["n"].flag[i]
        if i in T["e"].index and i in T["os"].index:
            E, fe = T["e"].value[i] * 1e3, T["e"].flag[i]
            nt = "spr_pns_ben (yıl sonu) / lfsa_egan (15+, yıllık ortalama)"
            os_, fo = T["os"].value[i], T["os"].flag[i]
            for ad, x, fx in (("bütün aylıklar", n, fn), ("yaşlılık ve dul-yetim", os_, fo)):
                es_ekle(b, y, 100 * x / E, f"100 çalışana düşen aylık alan kişi: {ad}", "kişi", "spr_pns_ben", nt, fx, fe, turet=True)
            es_ekle(b, y, E / os_, "Aylık alan kişi başına çalışan: yaşlılık ve dul-yetim", "çalışan", "spr_pns_ben", nt, fo, fe, turet=True)
            if i in T["h"].index:
                es_ekle(b, y, T["h"].value[i] * E / n, "Ortalama aylığın çalışan başına GSYH'ye oranı", "%", "spr_exp_pens",
                        "harcama payı x çalışan / aylık alan", T["h"].flag[i], fn, fe, turet=True)
        if i in T["h"].index and i in T["p"].index:
            es_ekle(b, y, T["h"].value[i] * T["p"].value[i] / n, "Ortalama aylığın kişi başına GSYH'ye oranı", "%", "spr_exp_pens",
                    "harcama payı x ortalama nüfus / aylık alan (yıl sonu)", T["h"].flag[i], fn, T["p"].flag[i], turet=True)
        if i in T["tl"].index and y in f.index:
            taban = T["tl"].value[(b, 2015)] / T["n"].value[(b, 2015)] / f[2015]
            es_ekle(b, y, 100 * T["tl"].value[i] / n / f[y] / taban, "Kişi başına ortalama aylık, reel endeks", "endeks (2015=100)", "spr_exp_pens",
                    "harcama / aylık alan (yıl sonu) / prc_hicp_aind yıllık ortalama; yıl içinde başlayan aylıklar ortalamayı aşağı çeker",
                    T["tl"].flag[i], fn, turet=True)
    isl = {"TOTAL": "toplam", "OLD": "yaşlılık", "SRV": "dul-yetim", "FAM": "aile ve çocuk", "UNE": "işsizlik", "SICK": "sağlık", "DIS": "engellilik"}
    for r in oku("es_sosyal_islev.json").itertuples():
        if r.bolge in ("TR", "AB-27"):
            es_ekle(r.bolge, r.yil, r.value, f"Sosyal koruma harcaması, işleve göre: {isl[r.spfunc]}", "% (GSYH)", "spr_exp_func", r.spfunc, r.flag)
    tur = {"SPR": "toplam", "CASH_P": "düzenli nakdî", "CASH_P_CARE": "nakdî bakım ödeneği", "CASH_LUMP": "toplu ödeme (ikramiye vb.)", "KND": "ayni (bakım, barınma)"}
    for r in oku("es_yaslilik_turu.json").itertuples():
        if r.yil >= (2008 if r.bolge == "TR" else 2015):
            es_ekle(r.bolge, r.yil, r.value, f"Yaşlılık işlevi harcaması: {tur[r.spdep]}", "% (GSYH)", "spr_exp_fol", r.spdep, r.flag)


def gelir():
    ny = "anket yılı {}, gelir yılı {}"

    def don(dosya, veri, ad, birim, kosul=lambda r: True, bas=2006, bol=1):
        for r in oku(dosya).itertuples():
            if r.bolge != "TR" and (getattr(r, "sex", "T") != "T" or r.yil < 2010):  # cinsiyet kırılımı ve eski yıllar yalnız TR
                continue
            if r.yil >= bas and kosul(r):
                c = "" if getattr(r, "sex", "T") == "T" else ", " + CINS[r.sex]
                es_ekle(r.bolge, r.yil, r.value * bol, ad(r) + c, birim(r), veri, ny.format(r.yil, r.yil - 1), r.flag)
    don("es_goreli_gelir.json", "ilc_pnp2", lambda r: "65+ ortanca gelirinin 65 yaş altına oranı", lambda r: "oran")
    don("es_ikame.json", "ilc_pnp3", lambda r: "Toplulaştırılmış ikame oranı (65-74 emekli aylığı / 50-59 kazancı)", lambda r: "oran")
    don("es_emekli_yoksulluk.json", "ilc_pns6", lambda r: "Göreli yoksulluk oranı (%60 sınırı), emekliler: " + {"Y_GE65": "65 yaş ve üstü", "Y_GE18": "18 yaş ve üstü"}[r.age],
        lambda r: "% (emekli)", lambda r: r.age == "Y_GE65")
    don("es_arope.json", "ilc_peps01n", lambda r: "Yoksulluk veya sosyal dışlanma riski (AROPE): 65 yaş ve üstü", lambda r: "% (yaş grubu)")
    h = {"A1_GE65": "tek başına", "CPL_NCH_NOTH": "yalnız eşiyle", "CPL_OTH": "eşi ve başkalarıyla", "OTH": "diğer hane"}
    don("es_hane65.json", "ilc_lvps30", lambda r: f"65 yaş ve üstü kişinin yaşadığı hane: {h[r.hhcomp]}", lambda r: "% (65+)",
        lambda r: r.bolge == "TR" or r.yil >= 2018)
    y = {"Y_GE65": "65 yaş ve üstü", "Y18-64": "18-64 yaş", "TOTAL": "toplam"}
    don("es_ortanca_gelir.json", "ilc_di03", lambda r: f"Ortanca yıllık eşdeğer gelir: {y[r.age]}", lambda r: "satın alma gücü standardı (SGS)", lambda r: r.unit == "PPS")
    # TR: tüketici fiyatıyla düzeltilmiş ortanca gelir (gelir yılı fiyatı)
    f = oku("es_fiyat.json").set_index("yil").value
    d = oku("es_ortanca_gelir.json")
    d = d[(d.bolge == "TR") & (d.unit == "NAC")]
    for a, x in d.groupby("age"):
        x = x.set_index("yil")
        for yil, r in x.iterrows():
            es_ekle("TR", yil, 100 * (r.value / f[yil - 1]) / (x.value[2015] / f[2014]), f"Reel ortanca eşdeğer gelir endeksi: {y[a]}",
                    "endeks (anket yılı 2015=100)", "ilc_di03", "prc_hicp_aind yıllık ortalama ile, gelir yılı fiyatı; " + ny.format(yil, yil - 1), r.flag, turet=True)


def istihdam():
    ad = {"Y55-64": "55-64 yaş", "Y20-64": "20-64 yaş", "Y_GE65": "65 yaş ve üstü", "Y_GE75": "75 yaş ve üstü"}
    for dosya in ("es_istihdam_orani.json", "es_istihdam_orani_akran.json"):
        for r in oku(dosya).itertuples():
            if r.bolge != "TR" and (r.yil < 2014 or (dosya.endswith("akran.json") and r.age != "Y55-64" and r.sex == "T")
                                    or (r.bolge == "AB-27" and r.yil < 2021 and r.age not in ("Y55-64", "Y20-64", "Y_GE65"))):
                continue
            yas = ad.get(r.age, r.age[1:] + " yaş")
            c = "toplam" if r.sex == "T" else CINS[r.sex]
            es_ekle(r.bolge, r.yil, r.value, f"İstihdam oranı: {yas}, {c}", "% (yaş grubu)", "lfsa_ergan", f"{r.age}/{r.sex}", r.flag)
    for r in oku("es_istihdam.json").itertuples():
        if r.age != "Y15-64":
            es_ekle(r.bolge, r.yil, r.value / 1e3, "Çalışan sayısı: " + {"Y_GE15": "15 yaş ve üstü", "Y20-64": "20-64 yaş"}[r.age], "milyon kişi",
                    "lfsa_egan", r.age, r.flag)
    for r in oku("es_calisma_omru.json").itertuples():
        if r.bolge not in ("TR", "AB-27") and (r.sex != "T" or r.yil < 2010):
            continue
        c = "toplam" if r.sex == "T" else CINS[r.sex]
        es_ekle(r.bolge, r.yil, r.value, f"Beklenen çalışma ömrü: {c}", "yıl", "lfsi_dwl_a", "15 yaşındaki kişinin işgücünde geçireceği yıl", r.flag)


def oecd():
    d = pd.read_csv(HAM / "oecd_pag.csv")
    d = d[d.OBS_VALUE.notna()]
    yas = {"Y66T75": ", 66-75 yaş", "Y_GE76": ", 76 yaş ve üstü"}
    for r in d.drop_duplicates(["REF_AREA", "MEASURE", "SEX", "AGE", "TIME_PERIOD", "OPTIONALITY"]).itertuples():
        if r.MEASURE in ("ELMEA", "EYLME") and r.TIME_PERIOD < 2010 and r.REF_AREA not in ("TUR", "OECD"):
            continue
        ad, birim = PAG[r.MEASURE]
        proj = r.MEASURE == "PPEP" or r.TIME_PERIOD > 2026
        st = "projeksiyon" if proj else durum(r.OBS_STATUS, sozluk=OECD_DURUM)
        if r.MEASURE in ("FRPLF22", "GPW100"):
            st = "model hesabı (yürürlükteki kurallar)"
        ekle(ad + yas.get(r.AGE, "") + (f", {CINS[r.SEX]}" if r.SEX in CINS else ""), ISO3[r.REF_AREA], r.TIME_PERIOD, r.OBS_VALUE, birim, st,
             "OECD Pensions at a Glance", PAG_SAYFA, f"DF_PAG {r.MEASURE}")


# --- Senaryo ----------------------------------------------------------------------------------------------------------------
def senaryo():
    """Açık varsayımlı basit hesap; tahmin değildir. Varsayımlar md dosyasındaki tabloda."""
    v = pd.read_csv(HAM / "wpp_yas_tr.csv")
    v["AgeGrpStart"] = v.AgeGrpStart.clip(upper=75)
    n = v.groupby(["VarID", "Time", "AgeGrpStart"])[["PopMale", "PopFemale"]].sum()
    o = oku("es_istihdam_orani.json")
    o = o[(o.yil == 2025) & o.age.isin(YAS5) & (o.sex != "T")]
    o["a"] = o.age.map(lambda x: 75 if x == "Y_GE75" else int(x[1:3]))
    oran = {b: o[o.bolge == b].pivot(index="a", columns="sex", values="value") for b in ("TR", "AB-27")}
    e = oku("es_istihdam.json")
    b = oku("es_emekli_sayi.json")
    b = b[(b.sex == "T") & (b.spdepb == "OLD_SRV") & (b.yil == 2024)].set_index("bolge").value / 1e3  # bin kişi
    E = e[(e.bolge == "TR") & (e.age == "Y_GE15")].set_index("yil").value
    ab = bm_yas().loc[1551]
    ab_oran = b["AB-27"] / ab.loc[2024, 65:].sum()  # AB'de 65+ kişi başına aylık alan
    HEDEF = {"oranlar 2025'teki gibi kalırsa": lambda a, c: False,
             "kadın istihdamı AB düzeyine çıkarsa": lambda a, c: c == "F" and a < 65,
             "55-64 yaş istihdamı AB düzeyine çıkarsa": lambda a, c: a in (55, 60),
             "kadın ve erkek istihdamı AB düzeyine çıkarsa": lambda a, c: a < 65}

    def calisan(vid, t, hedef):
        k = min(1, max(0, (t - 2025) / 25))  # 2025'ten 2050'ye doğrusal yaklaşma
        top = 0
        for a in range(15, 80, 5):
            for c, s in (("M", "PopMale"), ("F", "PopFemale")):
                r = oran["TR"].loc[a, c]
                if hedef(a, c):
                    r += k * max(0, oran["AB-27"].loc[a, c] - r)  # TR oranı zaten yüksekse düşürülmez
                top += n.loc[(vid if t > 2023 else 2, t, a), s] * r / 100
        return top

    def yasli(vid, t, bas):
        x = n.loc[(vid if t > 2023 else 2, t)]
        return x[x.index >= bas].sum().sum()
    src = "Bu derlemenin hesabı (BM WPP 2024, Eurostat)"
    SN = "senaryo hesabı, tahmin değil (türetilmiş)"

    def yaz(ad, t, val, birim, nt):
        ekle("Senaryo: " + ad, "TR", t, val, birim, SN, src, WPP_SAYFA, nt)
    EMEKLI = {  # 2024'teki aylık alan sayısını büyüten kural
        "emekli/55+ oranı sabit": lambda vid, t: b["TR"] * yasli(vid, t, 55) / yasli(2, 2024, 55),
        "emekli/65+ oranı sabit": lambda vid, t: b["TR"] * yasli(vid, t, 65) / yasli(2, 2024, 65),
        "emekli/65+ oranı 2050'de AB düzeyine iner": lambda vid, t: yasli(vid, t, 65) * (
            (o24 := b["TR"] / yasli(2, 2024, 65)) + (ab_oran - o24) * min(1, (t - 2024) / 26))}
    YIL = [2024, 2025, 2030, 2035, 2040, 2045, 2050]
    baz = 100 * b["TR"] / E[2024]
    yaz("100 çalışana düşen emekli, başlangıç", 2024, baz, "kişi", "spr_pns_ben OLD_SRV 2024 / lfsa_egan 15+ 2024")
    yaz("65+ kişi başına aylık alan, Türkiye (başlangıç)", 2024, b["TR"] / yasli(2, 2024, 65), "oran", "spr_pns_ben OLD_SRV / BM 65+")
    yaz("65+ kişi başına aylık alan, AB-27 (hedef)", 2024, ab_oran, "oran", "spr_pns_ben OLD_SRV / BM 65+")
    C = {}
    for vid, vad in ((2, "orta"), (4, "düşük")):
        taban = calisan(2, 2025, HEDEF["oranlar 2025'teki gibi kalırsa"])
        for t in YIL:
            for h, kural in HEDEF.items():
                w = E[2024] if t == 2024 else E[2025] * calisan(vid, t, kural) / taban
                C[(vid, t, h)] = w
                if vid == 2 or t >= 2045:
                    yaz(f"çalışan sayısı, {h} (BM {vad} doğurganlık)", t, w / 1e3, "milyon kişi",
                        "2025 yaş-cinsiyet istihdam oranı x BM nüfusu, 2025 anket düzeyine ölçekli; hedef oran 2050'de tam")
            for m, kr in EMEKLI.items():
                if vid == 4 and t < 2045:
                    continue
                N = kr(vid, t)
                if vid == 2:
                    yaz(f"aylık alan kişi, {m}", t, N / 1e3, "milyon kişi", "2024'teki yaşlılık ve dul-yetim aylığı alanlar x BM nüfus artışı")
                x0 = 100 * N / C[(vid, t, "oranlar 2025'teki gibi kalırsa")]
                for h in HEDEF:
                    x = 100 * N / C[(vid, t, h)]
                    yaz(f"100 çalışana düşen emekli, {h}; {m} (BM {vad} doğurganlık)", t, x, "kişi", "aylık alan / çalışan")
                    if t in (2035, 2050) and vid == 2 and not h.startswith("oranlar") and x0 > baz:
                        yaz(f"yük artışının hafifleyen payı, {h}; {m}", t, 100 * (x0 - x) / (x0 - baz), "%", "(oranlar sabit - senaryo) / (oranlar sabit - 2024)")
                if vid == 2 and t in (2035, 2050):
                    yaz(f"yükü 2024 düzeyinde tutmak için gereken çalışan artışı, {m}", t, 100 * (100 * N / baz / C[(2, t, "oranlar 2025'teki gibi kalırsa")] - 1),
                        "%", "istihdam oranları sabit kaldığındaki çalışan sayısına göre")


def main():
    if "--isle" not in sys.argv:
        indir()
    bm()
    bm_hiz()
    nufus()
    emeklilik()
    gelir()
    istihdam()
    oecd()
    senaryo()
    df = pd.DataFrame(satir).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df[df.duplicated(["indicator", "region", "period"], keep=False)]
    assert tekrar.empty, f"{len(tekrar)} tekrar satır\n{tekrar.head(20).to_string()}"
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Nüfus, yaşlanma ve emeklilik yükü veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby("source").size().to_string())


if __name__ == "__main__":
    main()
