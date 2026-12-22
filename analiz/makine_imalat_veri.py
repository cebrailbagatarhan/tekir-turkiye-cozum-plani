#!/usr/bin/env python3
"""Makine yatırımı ve imalat saatleri veri paketi.

Kullanım: python analiz/makine_imalat_veri.py          (indir + işle)
          python analiz/makine_imalat_veri.py --isle   (yalnız veriler/ham/makine_imalat/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-21)
Çıktı: veriler/makine-imalat-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/makine_imalat/

Kaynaklar (hepsi kamuya açık):
  - Eurostat: namq_10_an6, nama_10_an6 (varlık türüne göre sabit yatırım), nama_10_a64_p5 (imalatın yatırımı),
    sts_inlb_q, sts_inlb_a (imalatta saat, istihdam, ücret), sts_inpr_q (üretim), namq_10_a10_e (ulusal hesap saatleri),
    lfsq_ewhan2 / lfsq_ewhan21 / lfsa_ewhan2 (haftalık fiilî saat), lfsq_egan2 / lfsq_egan21 (istihdam),
    ei_bsin_q_r2 (kapasite anketi), lc_lci_r2_q (işgücü maliyeti endeksi)
  - OECD: DSD_NAMAIN1@DF_QNA_EXPENDITURE_GFCF_ASSET (çeyreklik; TR'nin 2026-Q3 değeri ve MX buradan),
    DSD_SDBSBSC_ISIC4@DF_SDBS_ISIC4 (imalat işletmelerinin makine yatırımı)
  - ILOSTAT: HOW_TEMP_SEX_ECO_NB_A / _Q (haftalık fiilî saat, imalat)
"""
import csv
import json
import os
import pathlib
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "makine_imalat"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-21")
CIKTI = KOK / "veriler" / f"makine-imalat-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Makine yatırımı ve imalat saatleri"

ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ES_SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
OECD = "https://sdmx.oecd.org/public/rest/data/"
QNA_SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_NAMAIN1%40DF_QNA_EXPENDITURE_GFCF_ASSET&df[ag]=OECD.SDD.NAD"
SDBS_SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_SDBSBSC_ISIC4%40DF_SDBS_ISIC4&df[ag]=OECD.SDD.TPS"
ILO = "https://rplumber.ilo.org/data/indicator/?id={}&ref_area={}&sex=SEX_T&classif1=ECO_ISIC4_C&timefrom=2015&format=.csv"
ILO_SAYFA = "https://ilostat.ilo.org/data/"

GEO = ["TR", "PL", "RO", "HU", "DE", "IT", "ES", "CZ", "EU27_2020"]
G = "&".join("geo=" + g for g in GEO)
BOLGE = {"EU27_2020": "AB-27", "TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "DEU": "DE", "ITA": "IT", "ESP": "ES",
         "CZE": "CZ", "MEX": "MX"}
PARA = {"TR": "TRY", "PL": "PLN", "RO": "RON", "HU": "HUF", "DE": "EUR", "IT": "EUR", "ES": "EUR", "CZ": "CZK",
        "AB-27": "EUR", "MX": "MXN"}


def p(ad, *deger):
    return "".join(f"&{ad}={d}" for d in deger)


VARLIK = {"N11G": "Toplam sabit yatırım", "N11MG": "Makine-teçhizat yatırımı (silah sistemleri dahil)",
          "N1131G": "Ulaştırma ekipmanı yatırımı", "N1132G": "BİT ekipmanı yatırımı",
          "N11OG": "Diğer makine-teçhizat yatırımı (silah sistemleri dahil)", "N11KG": "İnşaat yatırımı"}
V = p("asset10", *VARLIK)
QNA_KEY = ("OECD.SDD.NAD,DSD_NAMAIN1@DF_QNA_EXPENDITURE_GFCF_ASSET,/Q.N.TUR+MEX.S1..P51G."
           "N11G+N11MG+N111G+N112G+N117G+N1131G+N11OG...XDC.L+V+Q.N.?startPeriod={}&format=csv")
SDBS_KEY = ("OECD.SDD.TPS,DSD_SDBSBSC_ISIC4@DF_SDBS_ISIC4,/A.TUR+POL+ROU+HUN+DEU+ITA+ESP+CZE"
            ".GITG+GFEQ+VAFC.C._T.?startPeriod=2009&format=csv")
STS = "&nace_r2=C&" + G + "&sinceTimePeriod=2015-Q1"
LFS = "&" + G + "&sex=T&age=Y_GE15"
ISLER = {
    "es_namq_an6.json": ES + "namq_10_an6?" + G + V + p("unit", "CLV_I20", "CLV_PCH_SM", "CLV_PCH_PRE", "PC_GDP", "CP_MNAC")
    + p("s_adj", "NSA", "SCA") + "&sinceTimePeriod=2015-Q1",
    "es_namq_an6_tr.json": ES + "namq_10_an6?geo=TR" + V + p("unit", "CLV_I20", "CLV_PCH_SM", "CLV_PCH_PRE", "PC_GDP", "CP_MNAC")
    + p("s_adj", "NSA", "SCA") + "&sinceTimePeriod=2009-Q1&untilTimePeriod=2014-Q4",
    "es_nama_an6.json": ES + "nama_10_an6?" + G + V + p("unit", "CLV_I20", "CLV_PCH_PRE", "PC_GDP", "CP_MNAC") + "&sinceTimePeriod=2009",
    "es_nama_a64_p5.json": ES + "nama_10_a64_p5?nace_r2=C&" + G + p("asset10", "N11G", "N11MG", "N11OG")
    + p("unit", "CP_MNAC", "CLV_PCH_PRE") + "&na_item=P51G&sinceTimePeriod=2010",
    "es_inlb_q.json": ES + "sts_inlb_q?" + STS[1:] + p("unit", "I21", "PCH_SM", "PCH_PRE"),
    "es_inlb_q_tr.json": ES + "sts_inlb_q?geo=TR&indic_bt=HW&indic_bt=EMP" + p("unit", "I21", "PCH_SM", "PCH_PRE")
    + "&sinceTimePeriod=2015-Q1",
    "es_inlb_a.json": ES + "sts_inlb_a?nace_r2=C&" + G + p("unit", "I21", "PCH_SM") + "&sinceTimePeriod=2009",
    "es_inpr_q.json": ES + "sts_inpr_q?" + STS[1:] + p("unit", "I21", "PCH_SM", "PCH_PRE"),
    "es_a10_e.json": ES + "namq_10_a10_e?nace_r2=C&" + G + "&unit=THS_HW&na_item=EMP_DC&sinceTimePeriod=2015-Q1",
    "es_ewhan2_q.json": ES + "lfsq_ewhan2?nace_r2=C" + LFS + p("wstatus", "EMP", "SAL") + "&worktime=TOTAL&sinceTimePeriod=2015-Q1",
    "es_ewhan21_q.json": ES + "lfsq_ewhan21?nace_r2_1=C" + LFS + p("wstatus", "EMP", "SAL") + "&worktime=TOTAL",
    "es_ewhan2_a.json": ES + "lfsa_ewhan2?nace_r2=C" + LFS + p("wstatus", "EMP", "SAL") + "&worktime=TOTAL",
    "es_egan2_q.json": ES + "lfsq_egan2?nace_r2=C" + LFS + "&sinceTimePeriod=2015-Q1",
    "es_egan21_q.json": ES + "lfsq_egan21?nace_r2_1=C" + LFS,
    "es_bsin_q.json": ES + "ei_bsin_q_r2?" + G + p("indic", "BS-ICU-PC", "BS-ICPC-BAL", "BS-FLP2-PC", "BS-FLP3-PC", "BS-FLP4-PC", "BS-FLP6-PC")
    + "&s_adj=SA&sinceTimePeriod=2015-Q1",
    "es_lci_q.json": ES + "lc_lci_r2_q?nace_r2=C&" + G + p("lcstruct", "D1_D4_MD5", "D11") + p("unit", "I20", "PCH_SM")
    + "&s_adj=CA&sinceTimePeriod=2015-Q1",
    "oecd_qna_gfcf.csv": OECD + QNA_KEY.format("2009-Q1"),
    "oecd_sdbs_imalat_yatirim.csv": OECD + SDBS_KEY,
    "ilo_saat_yillik.csv": ILO.format("HOW_TEMP_SEX_ECO_NB_A", "TUR+MEX+POL+ROU+HUN+DEU+ITA+ESP+CZE"),
    "ilo_saat_ceyrek.csv": ILO.format("HOW_TEMP_SEX_ECO_NB_Q", "TUR+MEX"),
}
DUZ = {"NSA": "arındırılmamış", "CA": "takvim etkisinden arındırılmış", "SCA": "mevsim ve takvim etkisinden arındırılmış",
       "SA": "mevsim etkisinden arındırılmış"}
BAYRAK = {"b": "seri kırılması", "p": "geçici", "e": "tahmin", "i": "kurum tahmini", "d": "tanım farklı", "u": "düşük güvenilirlik",
          "s": "Eurostat tahmini", "r": "revize"}
OECD_DURUM = {"A": "", "B": "seri kırılması", "E": "tahmin", "P": "geçici", "I": "kurum tahmini", "U": "düşük güvenilirlik"}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:140]} ({e})", file=sys.stderr)
            time.sleep(4 * (i + 1))
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)

    def yaz(ad):
        b = getir(ISLER[ad])
        if b is None:
            raise SystemExit(f"ALINAMADI {ad}")
        (HAM / ad).write_bytes(b)
        print("indirildi", ad, len(b))
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(yaz, [a for a in ISLER if not a.startswith("oecd")]))
    for ad in [a for a in ISLER if a.startswith("oecd")]:
        yaz(ad)
        time.sleep(3)  # OECD hız sınırı
    (HAM / "KAYNAKLAR.txt").write_text(time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime())
                                       + "\n".join(f"{a}: {u}" for a, u in ISLER.items()) + "\n", encoding="utf-8")


def oku(ad):
    """JSON-stat 2.0 dosyasını uzun tabloya çevirir; gizli/eksik bayraklı (c, n) değerleri atar."""
    j = json.loads((HAM / ad).read_text(encoding="utf-8"))
    ids, boy = j["id"], j["size"]
    kod = [sorted(j["dimension"][d]["category"]["index"], key=j["dimension"][d]["category"]["index"].get) for d in ids]
    R = []
    for i, v in j["value"].items():
        n, t = int(i), {}
        for d in range(len(boy) - 1, -1, -1):
            t[ids[d]] = kod[d][n % boy[d]]
            n //= boy[d]
        f = j.get("status", {}).get(i, "")
        if v is None or "c" in f or "n" in f:
            continue
        t.update(value=v, flag=f, bolge=BOLGE.get(t["geo"], t["geo"]))
        R.append(t)
    return pd.DataFrame(R)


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


def es_ekle(r, ind, unit, veri, note):
    src = "Eurostat (TR verisi TÜİK)" if r.bolge == "TR" else "Eurostat"
    if veri == "ei_bsin_q_r2":  # anketi TÜİK değil, Komisyon'un ulusal ortakları yapar
        src = "Eurostat (Avrupa Komisyonu iş anketi)"
    ekle(ind, r.bolge, r.time, r.value, unit, durum(r.flag), src, ES_SAYFA.format(veri), f"{veri}; {note}")


def yatirim():
    olcu = {"CLV_I20": ("reel hacim endeksi", "endeks (2020=100)"), "CLV_PCH_SM": ("reel yıllık değişim", "%"),
            "CLV_PCH_PRE": ("reel çeyreklik değişim", "%"), "PC_GDP": ("GSYH payı", "% (GSYH)"), "CP_MNAC": ("cari değer", None)}
    d = pd.concat([oku("es_namq_an6.json"), oku("es_namq_an6_tr.json")])
    for r in d.itertuples():
        # AB ülkelerinde satır sayısını sınırla: endeks ve GSYH payı yalnız arındırılmış, cari değer yalnız TR
        if r.bolge != "TR" and (r.unit == "CP_MNAC" or (r.unit in ("CLV_I20", "PC_GDP") and r.s_adj == "NSA")):
            continue
        # makine dışındaki kalemlerde AB ülkeleri için yalnız arındırılmış seri
        if r.bolge != "TR" and r.asset10 != "N11MG" and (r.s_adj == "NSA" or (r.unit == "PC_GDP" and r.asset10 != "N11G")):
            continue
        isim, birim = olcu[r.unit]
        es_ekle(r, f"{VARLIK[r.asset10]}, çeyreklik: {isim} ({DUZ[r.s_adj]})", birim or f"milyon {PARA[r.bolge]}", "namq_10_an6",
                f"{r.asset10}/{r.unit}/{r.s_adj}")
    olcu["CLV_PCH_PRE"] = ("reel yıllık değişim", "%")
    for r in oku("es_nama_an6.json").itertuples():
        isim, birim = olcu[r.unit]
        es_ekle(r, f"{VARLIK[r.asset10]}, yıllık: {isim}", birim or f"milyon {PARA[r.bolge]}", "nama_10_an6", f"{r.asset10}/{r.unit}")
    for r in oku("es_nama_a64_p5.json").itertuples():
        isim, birim = olcu[r.unit]
        es_ekle(r, f"İmalat sektörünün yatırımı — {VARLIK[r.asset10]}: {isim}", birim or f"milyon {PARA[r.bolge]}", "nama_10_a64_p5",
                f"NACE C/{r.asset10}/{r.unit}; TR bu tabloda yok")


def yatirim_oecd():
    d = pd.read_csv(HAM / "oecd_qna_gfcf.csv")
    d = d[d.OBS_VALUE.notna()].copy()
    assert (d.UNIT_MULT == 6).all()
    # OECD tablosunda TR'nin üç alt kalemi var; N111G ve N117G kodlarının içeriği kod adından farklı (md'de kanıtı var)
    tr = {"N11G": VARLIK["N11G"], "N11MG": VARLIK["N11MG"], "N111G": "İnşaat yatırımı", "N117G": "Diğer sabit yatırım (makine ve inşaat dışı)"}
    mx = {k: VARLIK[k] for k in ("N11G", "N11MG", "N1131G", "N11OG")}
    for (ulke, varlik, fiyat), g in d.groupby(["REF_AREA", "INSTR_ASSET", "PRICE_BASE"]):
        ad = (tr if ulke == "TUR" else mx).get(varlik)
        if not ad:
            continue
        b = BOLGE[ulke]
        assert not g.TIME_PERIOD.duplicated().any()
        s, f = g.set_index("TIME_PERIOD").OBS_VALUE, g.set_index("TIME_PERIOD").OBS_STATUS
        src = "OECD Quarterly National Accounts" + (" (TR verisi TÜİK)" if b == "TR" else "")
        nt = f"OECD DF_QNA_EXPENDITURE_GFCF_ASSET {varlik}/{fiyat}; mevsim ve takvim etkisinden arındırılmamış"
        if b == "TR" and varlik in ("N111G", "N117G"):
            nt += f"; OECD kodu {varlik}, içerik kod adından farklı (Eurostat ile eşleştirildi, bkz. md)"

        def yaz(isim, per, v, birim, durumlar, turet, ek=""):
            ekle(f"{ad}, OECD çeyreklik: {isim} (arındırılmamış)", b, per, v, birim, durum(*durumlar, sozluk=OECD_DURUM, turet=turet),
                 src, QNA_SAYFA, nt + ek)
        hacim = fiyat in ("L", "Q")
        for per, v in s.items():
            if hacim:
                yil = g.REF_YEAR_PRICE.dropna().astype(int).unique()
                birim = f"milyon {PARA[b]}, " + ("zincirlenmiş hacim" if fiyat == "L" else "sabit fiyat") \
                    + (f" (referans {yil[0]})" if len(yil) == 1 else "")
                yaz("reel hacim", per, v, birim, [f[per]], False)
            else:
                yaz("cari değer", per, v, f"milyon {PARA[b]}", [f[per]], False)
            y, q = int(per[:4]), per[4:]
            once = f"{y - 1}{q}"
            if hacim and once in s:
                yaz("reel yıllık değişim", per, 100 * (v / s[once] - 1), "%", [f[per], f[once]], True, "; hacim(t)/hacim(t-4)")
            if hacim:
                i = pd.period_range(end=pd.Period(per.replace("-", ""), "Q"), periods=8, freq="Q")
                k = [f"{x.year}-Q{x.quarter}" for x in i]
                if all(x in s for x in k):
                    yaz("reel yıllık değişim, dört çeyrek toplamı", per, 100 * (s[k[4:]].sum() / s[k[:4]].sum() - 1), "%",
                        list(f[k]), True, "; son dört çeyrek toplamı / önceki dört çeyrek toplamı")


def yatirim_sdbs():
    d = pd.read_csv(HAM / "oecd_sdbs_imalat_yatirim.csv")
    d = d[d.OBS_VALUE.notna() & ~d.OBS_STATUS.isin(["Q", "M", "L", "O", "H"])].copy()
    d["v"] = d.OBS_VALUE * 10.0 ** (d.UNIT_MULT.fillna(0) - 6)
    ad = {"GITG": "maddi mallara brüt yatırım", "GFEQ": "makine-teçhizata brüt yatırım"}
    t = d.set_index(["REF_AREA", "TIME_PERIOD", "MEASURE"])
    assert t.index.is_unique
    for (u, y, m), r in t.iterrows():
        if m not in ad:
            continue
        b = BOLGE[u]
        src = "OECD SDBS" + (" (TR verisi TÜİK)" if b == "TR" else "")
        ekle(f"İmalat işletmeleri: {ad[m]}, cari", b, y, r.v, f"milyon {PARA[b]}", durum(r.OBS_STATUS, sozluk=OECD_DURUM), src,
             SDBS_SAYFA, f"OECD SDBS {m}/C/_T; işletme istatistiği (ulusal hesap değil)")
        if (u, y, "VAFC") in t.index:
            va = t.loc[(u, y, "VAFC")]
            if va.v > 0:
                ekle(f"İmalat işletmeleri: {ad[m]}, katma değere oranı", b, y, 100 * r.v / va.v, "% (faktör maliyetiyle katma değer)",
                     durum(r.OBS_STATUS, va.OBS_STATUS, sozluk=OECD_DURUM, turet=True), src, SDBS_SAYFA, f"OECD SDBS {m}/VAFC, imalat (C)")


NACE = {"C": "İmalat", "C10": "Gıda", "C11": "İçecek", "C12": "Tütün", "C13": "Tekstil", "C14": "Giyim", "C15": "Deri", "C16": "Ağaç ürünleri",
        "C17": "Kâğıt", "C18": "Basım", "C19": "Kok ve rafine petrol", "C20": "Kimya", "C21": "Eczacılık", "C22": "Kauçuk ve plastik",
        "C23": "Metal dışı mineral", "C24": "Ana metal", "C25": "Metal ürünleri", "C26": "Bilgisayar, elektronik, optik",
        "C27": "Elektrikli teçhizat", "C28": "Makine imalatı", "C29": "Motorlu kara taşıtı", "C30": "Diğer ulaşım araçları",
        "C31": "Mobilya", "C32": "Diğer imalat", "C33": "Makine kurulum ve onarımı", "MIG_CAG": "Sermaye malı"}
STS_AD = {"HW": "çalışılan saat", "EMP": "istihdam", "WAGE": "brüt ücret-maaş toplamı (nominal)", "PRD": "üretim hacmi"}
STS_OLCU = {"I21": ("endeksi", "endeks (2021=100)"), "PCH_SM": ("yıllık değişim", "%"), "PCH_PRE": ("çeyreklik değişim", "%")}


def saat():
    d = oku("es_inlb_q.json")
    t = oku("es_inlb_q_tr.json")
    t = t[t.nace_r2.isin(set(NACE) - {"C"}) & (t.time >= "2019-Q1")]
    # alt sektörler: arındırılmış endeks + yıllık değişim
    t = t[((t.unit == "I21") & (t.s_adj == "SCA")) | (t.unit == "PCH_SM")]
    # TR dışındaki ülkelerde satır sayısını sınırla (kalanı ham dosyada): endekste yalnız arındırılmış seri, ücrette yalnız yıllık değişim
    g = d[(d.bolge == "TR") | (((d.unit != "I21") | (d.s_adj == "SCA")) & (d.indic_bt != "WAGE"))
          | ((d.indic_bt == "WAGE") & (d.unit == "PCH_SM") & (d.s_adj == "CA"))]
    for r in pd.concat([g, t]).itertuples():
        isim, birim = STS_OLCU[r.unit]
        es_ekle(r, f"{NACE[r.nace_r2]}, çeyreklik: {STS_AD[r.indic_bt]} {isim} ({DUZ[r.s_adj]})", birim, "sts_inlb_q",
                f"NACE Rev. 2 {r.nace_r2}/{r.indic_bt}/{r.unit}/{r.s_adj}")
    for r in oku("es_inlb_a.json").itertuples():
        if r.indic_bt != "EMP" and r.s_adj == "NSA":
            continue
        isim, birim = STS_OLCU[r.unit]
        es_ekle(r, f"{NACE[r.nace_r2]}, yıllık: {STS_AD[r.indic_bt]} {isim} ({DUZ[r.s_adj]})", birim, "sts_inlb_a",
                f"NACE Rev. 2 C/{r.indic_bt}/{r.unit}/{r.s_adj}")
    u = oku("es_inpr_q.json")
    for r in u.itertuples():
        if (r.unit == "I21" and r.s_adj == "NSA") or (r.bolge != "TR" and (r.unit == "PCH_PRE" or (r.unit == "I21" and r.s_adj == "CA"))):
            continue
        isim, birim = STS_OLCU[r.unit]
        es_ekle(r, f"İmalat, çeyreklik: {STS_AD['PRD']} {isim} ({DUZ[r.s_adj]})", birim, "sts_inpr_q", f"NACE Rev. 2 C/PRD/{r.unit}/{r.s_adj}")
    # türetilen: saat başına üretim ve çalışan başına saat (2021=100 endekslerin oranı)
    k = ["bolge", "s_adj", "time"]
    x = pd.concat([d, u])
    x = x[x.unit == "I21"].pivot(index=k, columns="indic_bt", values=["value", "flag"])

    def oran(pay, payda, isim, src_id):
        z = {}
        for i, r in x.iterrows():
            if pd.notna(r[("value", pay)]) and pd.notna(r[("value", payda)]):
                z[i] = (100 * r[("value", pay)] / r[("value", payda)], r[("flag", pay)] + r[("flag", payda)])
        for (b, a, per), (v, f) in z.items():
            src = "Eurostat (TR verisi TÜİK)" if b == "TR" else "Eurostat"
            nt = f"{src_id}; {pay}/{payda} endeks oranı (2021=100), {a}"
            if a == "SCA":
                ekle(f"İmalat, çeyreklik: {isim} endeksi ({DUZ[a]})", b, per, v, "endeks (2021=100)", durum(f, turet=True), src,
                     ES_SAYFA.format("sts_inlb_q"), nt)
            if a == "CA":
                o = (b, a, f"{int(per[:4]) - 1}{per[4:]}")
                if o in z:
                    ekle(f"İmalat, çeyreklik: {isim} yıllık değişim ({DUZ[a]})", b, per, 100 * (v / z[o][0] - 1), "%",
                         durum(f, z[o][1], turet=True), src, ES_SAYFA.format("sts_inlb_q"), nt + "; yıllık değişim")
    oran("PRD", "HW", "çalışılan saat başına üretim", "sts_inpr_q ve sts_inlb_q")
    oran("HW", "EMP", "istihdam başına çalışılan saat", "sts_inlb_q")
    for r in oku("es_a10_e.json").itertuples():
        if r.s_adj == "SCA":
            es_ekle(r, f"İmalat, çeyreklik: çalışılan toplam saat, ulusal hesaplar ({DUZ[r.s_adj]})", "bin saat", "namq_10_a10_e",
                    f"C/THS_HW/EMP_DC/{r.s_adj}; TR bu tabloda yok")


def hia():
    kim = {"EMP": "istihdam edilenler", "SAL": "ücretliler"}
    for ad, veri, siklik, nace in (("es_ewhan2_q.json", "lfsq_ewhan2", "çeyreklik", "NACE Rev. 2"),
                                   ("es_ewhan21_q.json", "lfsq_ewhan21", "çeyreklik", "NACE Rev. 2.1"),
                                   ("es_ewhan2_a.json", "lfsa_ewhan2", "yıllık", "NACE Rev. 2")):
        d = oku(ad)
        for r in d.itertuples():
            if siklik == "çeyreklik" and r.bolge != "TR" and r.wstatus == "SAL":
                continue
            es_ekle(r, f"İmalat, {siklik}: haftalık fiilî çalışma saati, {kim[r.wstatus]} ({nace})", "saat/hafta", veri,
                    f"{nace} C/{r.wstatus}/15+/toplam; hanehalkı işgücü anketi, arındırılmamış")
        if siklik == "yıllık":
            continue
        ev = veri.replace("ewhan", "egan")
        e = oku(ad.replace("ewhan", "egan"))
        for r in e.itertuples():
            es_ekle(r, f"İmalat, çeyreklik: istihdam, hanehalkı anketi ({nace})", "bin kişi", ev,
                    f"{nace} C/15+; hanehalkı işgücü anketi, arındırılmamış")
        m = d[d.wstatus == "EMP"].merge(e, on=["bolge", "time"], suffixes=("", "_e"))
        for r in m.itertuples():
            ekle(f"İmalat, çeyreklik: toplam haftalık fiilî saat, hanehalkı anketi ({nace})", r.bolge, r.time, r.value * r.value_e / 1000,
                 "milyon saat/hafta", durum(r.flag, r.flag_e, turet=True),
                 "Eurostat (TR verisi TÜİK)" if r.bolge == "TR" else "Eurostat", ES_SAYFA.format(veri),
                 f"{ev} istihdam × {veri} ortalama saat; işbaşında olmayanlar istihdamda sayıldığı için üst sınıra yakındır")
    for ad, kod, siklik in (("ilo_saat_yillik.csv", "HOW_TEMP_SEX_ECO_NB_A", "yıllık"), ("ilo_saat_ceyrek.csv", "HOW_TEMP_SEX_ECO_NB_Q", "çeyreklik")):
        d = pd.read_csv(HAM / ad)
        for r in d[d.obs_value.notna()].itertuples():
            f = r.obs_status if isinstance(r.obs_status, str) else "A"
            ekle(f"İmalat, {siklik}: haftalık fiilî çalışma saati, istihdam edilenler (ILOSTAT)", BOLGE[r.ref_area],
                 str(r.time).replace("Q", "-Q"), r.obs_value, "saat/hafta", durum(f, sozluk=OECD_DURUM), "ILOSTAT", ILO_SAYFA,
                 f"{kod} ECO_ISIC4_C; kaynak {r.source}; hanehalkı işgücü anketi")


def anket_maliyet():
    a = {"BS-ICU-PC": ("kapasite kullanım oranı", "%"), "BS-ICPC-BAL": ("mevcut üretim kapasitesi değerlendirmesi", "denge (yüzde puan)"),
         "BS-FLP2-PC": ("üretimi sınırlayan etken: talep yetersizliği", "% (firmalar)"),
         "BS-FLP3-PC": ("üretimi sınırlayan etken: işgücü eksikliği", "% (firmalar)"),
         "BS-FLP4-PC": ("üretimi sınırlayan etken: teçhizat/malzeme eksikliği", "% (firmalar)"),
         "BS-FLP6-PC": ("üretimi sınırlayan etken: mali kısıtlar", "% (firmalar)")}
    for r in oku("es_bsin_q.json").itertuples():
        isim, birim = a[r.indic]
        es_ekle(r, f"İmalat anketi, çeyreklik: {isim} (mevsim etkisinden arındırılmış)", birim, "ei_bsin_q_r2",
                f"{r.indic}/SA; Avrupa Komisyonu işletme anketi, çeyreğin ilk ayında yapılır")
    m = {"D1_D4_MD5": "saatlik işgücü maliyeti (nominal)", "D11": "saatlik ücret-maaş (nominal)"}
    for r in oku("es_lci_q.json").itertuples():
        if r.bolge != "TR" and r.lcstruct == "D11":
            continue
        isim, birim = (("endeksi", "endeks (2020=100)") if r.unit == "I20" else ("yıllık değişim", "%"))
        es_ekle(r, f"İmalat, çeyreklik: {m[r.lcstruct]} {isim} ({DUZ['CA']})", birim, "lc_lci_r2_q", f"NACE Rev. 2 C/{r.lcstruct}/{r.unit}/CA")


def main():
    if "--isle" not in sys.argv:
        indir()
    yatirim()
    yatirim_oecd()
    yatirim_sdbs()
    saat()
    hia()
    anket_maliyet()
    df = pd.DataFrame(satir).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    assert tekrar == 0, f"{tekrar} tekrar satır"
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Makine yatırımı ve imalat saatleri veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source", "region"]).size().to_string())


if __name__ == "__main__":
    main()
