#!/usr/bin/env python3
"""Şirket demografisi veri paketi: kuruluş, kapanış, hayatta kalma, iflas, hızlı büyüme.

Kullanım: python analiz/sirket_demografi_veri.py          (indir + işle)
          python analiz/sirket_demografi_veri.py --isle   (yalnız veriler/ham/sirket_demografi/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-23)
Çıktı: veriler/sirket-demografi-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/sirket_demografi/

Kaynak: Eurostat (TR verisini TÜİK sağlar)
  - bd_size, bd_l_form: girişim demografisi (büyüklük, sektör, hukuki biçim)
  - bd_salge1_size: en az bir ücretlisi olan girişimlerin demografisi
  - bd_hg: hızlı büyüyen girişimler (10+ ücretli, üç yılda yıllık ortalama %10'dan fazla ücretli artışı)
  - bd_9bd_sz_cl_r2: 2020'de biten eski tablo (kırılma sınaması için)
  - sts_rb_q, sts_rb_a: iflas ve kayıt endeksleri (TR yok; yalnız karşılaştırma)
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
HAM = KOK / "veriler" / "ham" / "sirket_demografi"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-23")
CIKTI = KOK / "veriler" / f"sirket-demografi-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Şirket demografisi"
ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
BOLGE = {"EU27_2020": "AB-27", "EL": "GR"}
T = "B-S_X_O_S94"  # sanayi, inşaat ve piyasa hizmetleri toplamı

# Türkçe adlar; kodlar Eurostat kod listesinden (NACE Rev. 2)
BOLUM = {"B": "madencilik", "C": "imalat", "D": "elektrik ve gaz", "E": "su ve atık", "F": "inşaat", "G": "ticaret",
         "H": "ulaştırma ve depolama", "I": "konaklama ve yiyecek", "J": "bilgi ve iletişim", "K": "finans ve sigorta",
         "L": "gayrimenkul", "M": "mesleki, bilimsel, teknik", "N": "idari ve destek", "P": "eğitim (özel)", "Q": "sağlık (özel)",
         "R": "kültür, eğlence, spor", "S95": "bilgisayar ve ev eşyası onarımı", "S96": "diğer kişisel hizmetler"}
ALT = {"C10-C12": "gıda, içecek, tütün", "C13_C14": "tekstil ve giyim", "C15": "deri", "C16": "ağaç ürünleri", "C17_C18": "kâğıt ve basım",
       "C20": "kimya", "C21": "eczacılık", "C22": "kauçuk ve plastik", "C23": "metal dışı mineral", "C24_C25": "ana metal ve metal ürünleri",
       "C26": "bilgisayar, elektronik, optik", "C27": "elektrikli teçhizat", "C28": "makine", "C29_C30": "ulaşım araçları",
       "C31_C32": "mobilya ve diğer imalat", "C33": "makine kurulum ve onarımı", "G45": "motorlu taşıt ticareti ve onarımı",
       "G46": "toptan ticaret", "G47": "perakende ticaret", "G471": "belirli bir mala tahsis edilmemiş perakende (bakkal, market)",
       "G472": "gıda perakendesi", "G477": "diğer uzman perakende",
       "G478": "tezgâh ve pazar perakendesi", "G479": "mağaza dışı perakende (internet dahil)", "H49": "kara taşımacılığı",
       "H52": "depolama ve destek", "H53": "posta ve kurye", "I55": "konaklama", "I56": "yiyecek ve içecek", "J62": "yazılım ve bilişim danışmanlığı",
       "M69": "hukuk ve muhasebe", "M691": "hukuk", "M70": "yönetim danışmanlığı", "M71": "mimarlık ve mühendislik", "M73": "reklam ve araştırma",
       "N77": "kiralama", "N79": "seyahat acentesi", "N82": "büro ve iş desteği", "Q86": "insan sağlığı", "R93": "spor ve eğlence"}
SEKTOR = {T: "toplam", **BOLUM, **ALT}
BUYUK = {"0": "çalışanı (ücretlisi) olmayan", "1-4": "1-4 ücretli", "5-9": "5-9 ücretli", "GE10": "10+ ücretli"}
BICIM = {"ENT_SOLE": "şahıs işletmesi", "ENT_PA": "ortaklık, kooperatif, dernek vb.", "ENT_LL": "sınırlı sorumlu şirket (limited, anonim)"}

# gösterge kodu: (ad, birim)
G1 = {"ENT_NR": ("faal girişim sayısı", "girişim"), "ENT_BRTH_NR": ("doğan girişim sayısı", "girişim"),
      "ENT_DTH_NR": ("kapanan girişim sayısı", "girişim"), "ENT_BRTHR_PC": ("doğum oranı", "% (faal girişim)"),
      "ENT_DTHR_PC": ("kapanış oranı", "% (faal girişim)"), "EMP_NR": ("çalışan kişi", "kişi"),
      "EMP_BRTH_NR": ("doğan girişimlerde çalışan kişi", "kişi"), "EMP_DTH_NR": ("kapanan girişimlerde çalışan kişi", "kişi"),
      "EMP_BRTHR_PC": ("doğan girişimlerin istihdam payı", "% (çalışan kişi)"), "EMP_DTHR_PC": ("kapanan girişimlerin istihdam payı", "% (çalışan kişi)"),
      "ENT_BRTH_EMPSIZE_NR": ("doğan girişim başına çalışan", "kişi")}
YAS = {"ENT_SRVL_NR": ("{} yaşındaki girişim sayısı", "girişim"), "ENT_SRVLR_BRTH_PC": ("{} yıllık hayatta kalma oranı", "% (aynı yıl doğan girişim)"),
       "EMP_SRVL_NR": ("{} yaşındaki girişimlerde çalışan kişi", "kişi"),
       "EMP_SRVL_YBRTH_NR": ("{} yaşındaki girişimlerin doğduğu yıldaki çalışanı", "kişi"),
       "EMP_SRVLR_PC": ("{} yaşındaki girişimlerin istihdam payı", "% (çalışan kişi)")}
G2 = {"ENT_SALGE1_NR": ("faal girişim sayısı", "girişim"), "ENT_SALGE1_BRTH_NR": ("ilk ücretlisini alan girişim sayısı", "girişim"),
      "ENT_SALGE1_DTH_NR": ("ücretlisi kalmayan ya da kapanan girişim sayısı", "girişim"), "ENT_SALGE1_BRTHR_PC": ("doğum oranı", "% (işveren girişim)"),
      "ENT_SALGE1_DTHR_PC": ("kapanış oranı", "% (işveren girişim)"), "EMP_SALGE1_NR": ("çalışan kişi", "kişi")}
YAS2 = {"ENT_SALGE1_SRVLR_BRTH_PC": ("{} yıllık hayatta kalma oranı", "% (aynı yıl doğan işveren girişim)")}
HG = {"ENT_HGRW_NR": ("hızlı büyüyen girişim sayısı", "girişim"), "ENT_HGRWR_PC": ("hızlı büyüyen girişim payı", "% (10+ ücretlili girişim)"),
      "SAL_HGRW_NR": ("hızlı büyüyen girişimlerin ücretlileri", "kişi"), "SAL_HGRWR_PC": ("hızlı büyüyen girişimlerin ücretli payı", "% (10+ ücretlili girişimlerin ücretlileri)"),
      "ENT_HGRWR_YNG_PC": ("hızlı büyüyen genç girişim payı", "% (10+ ücretlili girişim)"),
      "SAL_HGRWR_YNG_PC": ("hızlı büyüyen genç girişimlerin ücretli payı", "% (10+ ücretlili girişimlerin ücretlileri)")}
ESKI = {"V11910": ("faal girişim sayısı", "girişim"), "V11920": ("doğan girişim sayısı", "girişim"), "V11930": ("kapanan girişim sayısı", "girişim"),
        "V97020": ("doğum oranı", "% (faal girişim)"), "V97030": ("kapanış oranı", "% (faal girişim)"),
        "V97041": ("1 yıllık hayatta kalma oranı", "% (aynı yıl doğan girişim)"), "V97043": ("3 yıllık hayatta kalma oranı", "% (aynı yıl doğan girişim)"),
        "V97045": ("5 yıllık hayatta kalma oranı", "% (aynı yıl doğan girişim)")}
ESKI_S = {"B-S_X_K642": "toplam (B-S)", "B-N_X_K642": "sanayi, inşaat ve iş hizmetleri (B-N)", "C": "imalat", "F": "inşaat"}
STS = {"BKRT": "iflas ilanları", "REG": "yeni işletme kayıtları"}
STS_S = {T: "toplam", "B-E": "sanayi", "F": "inşaat", "G": "ticaret", "I": "konaklama ve yiyecek"}
AYRI = ["F", "H53", "G479"]  # ayrıca dışarıda bırakılan faaliyetler
YASLAR = ["Y1", "Y2", "Y3", "Y4", "Y5"]


def p(ad, degerler):
    return "".join(f"&{ad}={d}" for d in degerler)


GEO = p("geo", ["TR", "PL", "RO", "HU", "DE", "ES", "IT", "EL", "CZ", "BG", "FR", "PT", "EU27_2020"])[1:]
ISLER = {
    "tr_toplam.json": "bd_size?geo=TR&nace_r2=" + T + p("indic_sbs", [*G1, *YAS]),
    "tr_sektor.json": "bd_size?geo=TR&sizeclas=TOTAL" + p("nace_r2", list(SEKTOR)[1:]) + p("indic_sbs", [
        "ENT_NR", "ENT_BRTH_NR", "ENT_DTH_NR", "ENT_BRTHR_PC", "ENT_DTHR_PC", "EMP_NR", "ENT_SRVL_NR", "ENT_SRVLR_BRTH_PC"]),
    "tr_boy_sektor.json": "bd_size?geo=TR" + p("nace_r2", "CFGI") + p("sizeclas", BUYUK) + p("indic_sbs", [
        "ENT_NR", "ENT_BRTH_NR", "ENT_DTH_NR", "ENT_BRTHR_PC", "ENT_DTHR_PC", "ENT_SRVLR_BRTH_PC"]) + "&sinceTimePeriod=2015",
    "tr_bicim.json": "bd_l_form?geo=TR" + p("nace_r2", [T, "C", "F", "G", "H53", "G479"]) + p("leg_form", BICIM)
    + p("indic_sbs", ["ENT_NR", "ENT_BRTH_NR", "ENT_DTH_NR", "ENT_BRTHR_PC", "ENT_DTHR_PC", "EMP_NR"]),
    "tr_isveren.json": "bd_salge1_size?geo=TR&sizeclas=TOTAL" + p("nace_r2", [T, "C", "F", "G", "H53", "I"]) + p("indic_sbs", [*G2, *YAS2]),
    "tr_hizli.json": "bd_hg?geo=TR" + p("nace_r2", SEKTOR) + p("nace_r2", ["C10", "C13", "C14", "C24", "C25", "C29"]) + p("indic_sbs", HG),
    "ulke_toplam.json": "bd_size?" + GEO + "&sizeclas=TOTAL" + p("nace_r2", [T, "C", "F", "G", "I"]) + p("indic_sbs", [
        "ENT_NR", "ENT_BRTHR_PC", "ENT_DTHR_PC", "EMP_BRTHR_PC", "EMP_DTHR_PC", "ENT_BRTH_EMPSIZE_NR", "ENT_SRVLR_BRTH_PC", "EMP_SRVLR_PC"]),
    "ulke_isveren.json": "bd_salge1_size?" + GEO + "&sizeclas=TOTAL&nace_r2=" + T + p("indic_sbs", [
        "ENT_SALGE1_BRTHR_PC", "ENT_SALGE1_DTHR_PC", *YAS2]),
    "ulke_hizli.json": "bd_hg?" + GEO + p("nace_r2", [T, "C"]) + p("indic_sbs", ["ENT_HGRWR_PC", "SAL_HGRWR_PC", "ENT_HGRWR_YNG_PC"]),
    "eski.json": "bd_9bd_sz_cl_r2?" + GEO + "&sizeclas=TOTAL" + p("nace_r2", ESKI_S) + p("indic_sb", ESKI),
    "sts_q.json": "sts_rb_q?" + GEO.replace("geo=TR&", "") + p("nace_r2", STS_S) + "&unit=I21&s_adj=SCA&sinceTimePeriod=2015-Q1",
    "sts_a.json": "sts_rb_a?" + GEO.replace("geo=TR&", "") + "&nace_r2=" + T + "&unit=I21&sinceTimePeriod=2015",
}
BAYRAK = {"b": "seri kırılması", "p": "geçici", "e": "tahmin", "i": "kurum tahmini", "d": "tanım farklı", "u": "düşük güvenilirlik"}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:140]} ({e})", file=sys.stderr)
            time.sleep(4 * (i + 1))
    raise SystemExit(f"ALINAMADI {url}")


def indir():
    HAM.mkdir(parents=True, exist_ok=True)

    def yaz(ad):
        b = getir(ES + ISLER[ad])
        (HAM / ad).write_bytes(b)
        print("indirildi", ad, len(b))
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(yaz, ISLER))
    (HAM / "KAYNAKLAR.txt").write_text(time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime())
                                       + "\n".join(f"{a}: {ES}{u}" for a, u in ISLER.items()) + "\n", encoding="utf-8")


def oku(ad):
    """JSON-stat 2.0 dosyasını uzun tabloya çevirir; gizli (C) ve eksik değerleri atar."""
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
        if v is None or "C" in f or "c" in f or "n" in f:
            continue
        t.update(value=v, flag=f, bolge=BOLGE.get(t["geo"], t["geo"]))
        R.append(t)
    return pd.DataFrame(R)


satir = {}


def durum(flag, turet=False):
    ad = [BAYRAK[h] for h in flag]  # tanınmayan bayrak hata versin
    ana = next((x for x in ("geçici", "tahmin", "kurum tahmini", "düşük güvenilirlik") if x in ad), "gerçekleşme")
    ek = [x for x in ad if x != ana]
    return ana + (f" ({', '.join(ek)})" if ek else "") + (" (türetilmiş)" if turet else "")


def ekle(ind, bolge, per, val, unit, status, veri, note):
    k = (ind, bolge, str(per))
    v = round(float(val), 4)
    if k in satir:  # aynı hücre iki sorguda gelirse değerler aynı olmalı
        assert satir[k]["value"] == v, k
        return
    satir[k] = dict(indicator=ind, region=bolge, period=str(per), value=v, unit=unit, status=status,
                    source="Eurostat (TR verisi TÜİK)" if bolge == "TR" else "Eurostat", source_url=SAYFA.format(veri), note=note, tema=TEMA)


def yaz(r, on, sozluk, yas, veri, not_):
    """Bir satırı gösterge sözlüğüne göre ekler; yaş süzgeci göstergeye uymuyorsa hata verir."""
    k = r.indic_sbs
    if k in yas:
        assert r.age in YASLAR, (k, r.age)
        ad, birim = yas[k]
        ad = ad.format(r.age[1])
    else:
        assert getattr(r, "age", "TOTAL") == "TOTAL", (k, r.age)
        ad, birim = sozluk[k]
    ekle(f"{on}: {ad}", r.bolge, r.time, r.value, birim, durum(r.flag), veri, f"{veri} {k}; {not_}")


def turkiye():
    d = oku("tr_toplam.json")
    for r in d.itertuples():
        if r.sizeclas == "TOTAL":
            yaz(r, "Girişim, toplam", G1, YAS, "bd_size", T)
        elif r.indic_sbs in ("ENT_NR", "ENT_BRTH_NR", "ENT_DTH_NR", "ENT_BRTHR_PC", "ENT_DTHR_PC", "EMP_NR", "EMP_BRTH_NR", "EMP_DTH_NR") \
                or (r.indic_sbs == "ENT_SRVLR_BRTH_PC" and r.age in ("Y1", "Y3", "Y5")):
            yaz(r, f"Girişim, {BUYUK[r.sizeclas]}", G1, YAS, "bd_size", f"{T}/{r.sizeclas}")
    for r in oku("tr_sektor.json").itertuples():
        if r.indic_sbs == "ENT_SRVL_NR" and not (r.nace_r2 in AYRI and r.age in ("Y1", "Y3", "Y5")):
            continue
        if r.indic_sbs == "ENT_SRVLR_BRTH_PC" and r.age not in ("Y1", "Y3", "Y5"):
            continue
        if r.nace_r2 not in BOLUM and r.nace_r2 not in AYRI and (r.time < "2015" or r.age == "Y5"):
            continue  # alt sektörlerde 2015 sonrası
        yaz(r, f"Girişim, {SEKTOR[r.nace_r2]} ({r.nace_r2})", G1, YAS, "bd_size", f"{r.nace_r2}/TOTAL")
    for r in oku("tr_boy_sektor.json").itertuples():
        if r.indic_sbs == "ENT_SRVLR_BRTH_PC" and r.age not in ("Y1", "Y3"):
            continue
        yaz(r, f"Girişim, {SEKTOR[r.nace_r2]} ({r.nace_r2}), {BUYUK[r.sizeclas]}", G1, YAS, "bd_size", f"{r.nace_r2}/{r.sizeclas}")
    for r in oku("tr_bicim.json").itertuples():
        yaz(r, f"Girişim, {SEKTOR[r.nace_r2]}{'' if r.nace_r2 == T else f' ({r.nace_r2})'}, {BICIM[r.leg_form]}", G1, {}, "bd_l_form",
            f"{r.nace_r2}/{r.leg_form}")
    for r in oku("tr_isveren.json").itertuples():
        if r.indic_sbs in YAS2 and r.age not in ("Y1", "Y3", "Y5"):
            continue
        yaz(r, f"İşveren girişim (en az 1 ücretli), {SEKTOR[r.nace_r2]}{'' if r.nace_r2 == T else f' ({r.nace_r2})'}", G2, YAS2, "bd_salge1_size",
            f"{r.nace_r2}/TOTAL")
    ek = {"C10": "gıda", "C13": "tekstil", "C14": "giyim", "C24": "ana metal", "C25": "metal ürünleri", "C29": "motorlu kara taşıtı"}
    for r in oku("tr_hizli.json").itertuples():
        yaz(r, f"Hızlı büyüme, {({**SEKTOR, **ek})[r.nace_r2]}{'' if r.nace_r2 == T else f' ({r.nace_r2})'}", HG, {}, "bd_hg", r.nace_r2)


def ulkeler():
    for r in oku("ulke_toplam.json").itertuples():
        if r.nace_r2 != T and (r.indic_sbs not in ("ENT_BRTHR_PC", "ENT_DTHR_PC", "ENT_SRVLR_BRTH_PC") or r.age not in ("TOTAL", "Y1", "Y3")):
            continue
        yaz(r, "Girişim, toplam" if r.nace_r2 == T else f"Girişim, {SEKTOR[r.nace_r2]} ({r.nace_r2})", G1, YAS, "bd_size",
            T if r.nace_r2 == T else f"{r.nace_r2}/TOTAL")
    for r in oku("ulke_isveren.json").itertuples():
        if r.indic_sbs in YAS2 and r.age not in ("Y1", "Y3", "Y5"):
            continue
        yaz(r, "İşveren girişim (en az 1 ücretli), toplam", G2, YAS2, "bd_salge1_size", f"{T}/TOTAL")
    for r in oku("ulke_hizli.json").itertuples():
        yaz(r, f"Hızlı büyüme, {SEKTOR[r.nace_r2]}{'' if r.nace_r2 == T else f' ({r.nace_r2})'}", HG, {}, "bd_hg", r.nace_r2)
    for r in oku("eski.json").itertuples():
        # eski tablo: TR'de sınama için dört kapsam, öbür ülkelerde yalnız B-N oranları
        if r.bolge != "TR" and (r.nace_r2 != "B-N_X_K642" or not r.indic_sb.startswith("V97") or r.time < "2012"):
            continue
        ad, birim = ESKI[r.indic_sb]
        ekle(f"Girişim (2020'de biten eski tablo), {ESKI_S[r.nace_r2]}: {ad}", r.bolge, r.time, r.value, birim, durum(r.flag), "bd_9bd_sz_cl_r2",
             f"bd_9bd_sz_cl_r2 {r.indic_sb}; {r.nace_r2}/TOTAL; bd_size ile kapsamı farklı")


def iflas():
    for r in oku("sts_q.json").itertuples():
        if r.indic_bt == "REG" and r.nace_r2 != T:
            continue
        ekle(f"İşletme kaydı ve iflas, çeyreklik, {STS_S[r.nace_r2]}: {STS[r.indic_bt]} endeksi (mevsim ve takvim etkisinden arındırılmış)",
             r.bolge, r.time, r.value, "endeks (2021=100)", durum(r.flag), "sts_rb_q", f"sts_rb_q {r.indic_bt}/{r.nace_r2}/I21/SCA; TR yok")
    for r in oku("sts_a.json").itertuples():
        ekle(f"İşletme kaydı ve iflas, yıllık, toplam: {STS[r.indic_bt]} endeksi (arındırılmamış)", r.bolge, r.time, r.value, "endeks (2021=100)",
             durum(r.flag), "sts_rb_a", f"sts_rb_a {r.indic_bt}/{T}/I21; TR yok")


def turetilen():
    """TR: (1) istihdam değişiminin firma yaşına göre ayrıştırması, (2) seçilmiş faaliyetler dışarıda bırakılarak oranlar."""
    d = pd.concat([oku("tr_toplam.json"), oku("tr_sektor.json")])
    d = d[d.sizeclas == "TOTAL"]
    assert (d.flag == "").all()

    def s(kod, yas="TOTAL", nace=T):
        x = d[(d.indic_sbs == kod) & (d.age == yas) & (d.nace_r2 == nace)]
        return x.set_index(x.time.astype(int)).value.sort_index()
    emp, dogan, olen = s("EMP_NR"), s("EMP_BRTH_NR"), s("EMP_DTH_NR")
    yas = {y: s("EMP_SRVL_NR", y) for y in YASLAR}
    on = "İstihdam değişimi, toplam: "
    nt = "bd_size'dan hesaplandı; "

    def yazt(ad, y, v, birim, n):
        if pd.notna(v):
            ekle(ad, "TR", y, v, birim, durum("", True), "bd_size", nt + n)
    for y in range(2012, 2025):
        fark = emp[y] - emp[y - 1]
        yazt(on + "yıllık net", y, fark, "kişi", "EMP_NR(t)-EMP_NR(t-1)")
        yazt(on + "önceki yıl kapanan girişimlerin payı", y, -olen[y - 1], "kişi", "-EMP_DTH_NR(t-1)")
        yazt(on + "yaşamayı sürdüren girişimlerin net payı", y, fark - dogan[y] + olen[y - 1], "kişi", "net - doğan(t) + kapanan(t-1)")
        y1 = yas["Y1"].get(y) - dogan[y - 1]
        yazt(on + "1 yaşındaki girişimler (kapananlar dahil net)", y, y1, "kişi", "EMP_SRVL Y1(t) - EMP_BRTH(t-1)")
        if y >= 2017:
            g = sum(yas[a][y] for a in YASLAR[1:]) - sum(yas[a][y - 1] for a in YASLAR[:-1])
            yazt(on + "2-5 yaşındaki girişimler (kapananlar dahil net)", y, g, "kişi", "aynı doğum yıllarının t ve t-1 istihdam farkı")
            yazt(on + "6+ yaşındaki girişimler (kapananlar dahil net)", y, fark - dogan[y] - y1 - g, "kişi", "kalan")
            pay = 100 * (dogan[y] + sum(yas[a][y] for a in YASLAR)) / emp[y]
            yazt("Girişim, toplam: 6+ yaşındaki girişimlerin istihdam payı", y, 100 - pay, "% (çalışan kişi)", "100 - (0-5 yaş)")
    for ad, dis in (("inşaat hariç", ["F"]), ("kurye ve mağaza dışı perakende hariç", ["H53", "G479"]),
                    ("inşaat, kurye ve mağaza dışı perakende hariç", AYRI)):
        def h(kod, a="TOTAL", dis=dis):
            return s(kod, a) - sum(s(kod, a, n) for n in dis)
        stok, b, o = h("ENT_NR"), h("ENT_BRTH_NR"), h("ENT_DTH_NR")
        n = "toplam eksi " + ", ".join(dis)
        for y in stok.index:
            yazt(f"Girişim, {ad}: faal girişim sayısı", y, stok[y], "girişim", n)
            yazt(f"Girişim, {ad}: kapanan girişim sayısı", y, o.get(y), "girişim", n)
            yazt(f"Girişim, {ad}: doğan girişim sayısı", y, b.get(y), "girişim", n)
            if y in b.index and pd.notna(b[y]):
                yazt(f"Girişim, {ad}: doğum oranı", y, 100 * b[y] / stok[y], "% (faal girişim)", n)
            if y in o.index and pd.notna(o[y]):
                yazt(f"Girişim, {ad}: kapanış oranı", y, 100 * o[y] / stok[y], "% (faal girişim)", n)
            for k in (1, 3, 5):
                q = h("ENT_SRVL_NR", f"Y{k}")
                if y in q.index and pd.notna(q[y]) and y - k in b.index:
                    yazt(f"Girişim, {ad}: {k} yıllık hayatta kalma oranı", y, 100 * q[y] / b[y - k], "% (aynı yıl doğan girişim)", n)


def main():
    if "--isle" not in sys.argv:
        indir()
    turkiye()
    ulkeler()
    iflas()
    turetilen()
    df = pd.DataFrame(satir.values()).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    assert not df.duplicated(["indicator", "region", "period"]).any()
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Şirket demografisi veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır", df.indicator.nunique(), "gösterge")
    print(df.groupby("source_url").size().to_string())


if __name__ == "__main__":
    main()
