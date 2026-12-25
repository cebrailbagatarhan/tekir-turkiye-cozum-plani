#!/usr/bin/env python3
"""Yedi kısa veri paketi: fiyat düzeyi, hizmet ticareti, açık işler, çalışma biçimleri, yetişkin eğitimi,
hane harcaması, yabancı nüfus.

Kullanım: python analiz/yeni_konular_2_veri.py --isle    (yalnız veriler/ham/ altındaki tablolardan üret)
          python analiz/yeni_konular_2_veri.py --denetle (tabloların iç tutarlılığını ve ikinci okumayı sına)
          python analiz/yeni_konular_2_veri.py --indir   (Eurostat tablolarını yeniden indir, farkları yaz, sonra işle)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-25)
Çıktı: veriler/<konu>-<tarih>.csv / .json (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)

Ham tablolar 25.12.2026'da Eurostat API yanıtlarından ve TÜİK bültenlerinden ELLE aktarıldı; hazırlayan ortamın
kabuğundan kaynaklara erişim yoktu. Bütün hücreler aynı gün ayrı sorgularla ikinci kez okundu (yeni_konular_2_ikinci_okuma.csv). Bu yüzden --indir kaynağa karşı hiç çalıştırılmadı; yalnız yapay JSON-stat yanıtıyla sınandı.
TÜİK bültenleri (tuik_*.csv) indirilmez.
"""
import csv
import itertools
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request

KOK = pathlib.Path(__file__).resolve().parent.parent
VERI = KOK / "veriler"
HAM = VERI / "ham"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-25")
SEMA = ["indicator", "region", "period", "value", "unit", "status", "source", "source_url", "note", "tema"]
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
# Kaynak bayrakları (ikinci okumada ülke ve yıl olarak çıkarıldı; listede olmayan hücre bayraksızdır)
JVS_GECICI = {("BG", "2024"), ("BG", "2025"), ("ES", "2025"), ("IT", "2025"), ("HU", "2019"), ("HU", "2022"), ("HU", "2024"), ("HU", "2025")}
EV_KIRILMA_2019 = {"BG", "PL"}      # lfsa_ehomp: 2021'e ek olarak
UZUN_KIRILMA_2019 = {"PL"}          # lfsa_qoe_3a2: 2021'e ek olarak
PT_KIRILMASIZ = {"EU27_2020"}       # lfsi_pt_a: AB toplamında 2021 bayrağı yok
BOLGE = {"EU27_2020": "AB-27", "EL": "GR"}
GER, GEC, KIR, TUR = "gerçekleşme", "geçici", "gerçekleşme (seri kırılması)", " (türetilmiş)"

# ---------------------------------------------------------------- Eurostat sorguları (dosya başına)
# satir: tablodaki sütun -> Eurostat boyutu; ust: üst satırdaki kodların boyutu; esle: tablo kodu -> kaynak kodu
SORGU = {
    "fiyat_duzeyi/pli_tr_yillar.csv": [dict(ds="prc_ppp_ind_1", sabit={"geo": "TR", "indic_ppp": "PLI_EU27_2020"}, satir={"kod": "ppp_cat18"}, ust="time")],
    "fiyat_duzeyi/pli_ulkeler_2025.csv": [dict(ds="prc_ppp_ind_1", sabit={"time": "2025", "indic_ppp": "PLI_EU27_2020"}, satir={"kod": "ppp_cat18"}, ust="geo")],
    "fiyat_duzeyi/tr_2025_tum_kalemler.csv": [dict(ds="prc_ppp_ind_1", sabit={"geo": "TR", "time": "2025"}, satir={"kod": "ppp_cat18"}, ust="indic_ppp",
                                                   esle={"PLI": "PLI_EU27_2020", "PAY": "EXP_NAC_PC_GDP", "HACIM": "VI_PPS_EU27_2020_HAB"})],
    "fiyat_duzeyi/pli_tr_coicop1999.csv": [dict(ds="prc_ppp_ind", sabit={"geo": "TR", "na_item": "PLI_EU27_2020"}, satir={"kod": "ppp_cat"}, ust="time")],
    "hizmet_ticareti/tr_kalemler.csv": [dict(ds="bop_its6_det", sabit={"geo": "TR", "partner": "WRL_REST", "currency": "MIO_EUR"}, satir={"kod": "bop_item", "yon": "stk_flow"}, ust="time")],
    "hizmet_ticareti/ulkeler.csv": [dict(ds="bop_its6_det", sabit={"partner": "WRL_REST", "currency": "MIO_EUR"}, satir={"kod": "bop_item", "yon": "stk_flow", "geo": "geo"}, ust="time")],
    "hizmet_ticareti/tr_ortaklar_2024.csv": [dict(ds="bop_its6_det", sabit={"geo": "TR", "time": "2024", "stk_flow": "CRE", "currency": "MIO_EUR"}, satir={"kod": "bop_item", "ortak": "partner"}, ust=None)],
    "acik_isler/tr_ceyreklik.csv": [
        dict(ds="jvs_q_r21", sabit={"geo": "TR", "s_adj": "NSA"}, satir={"kod": "nace_r2_1", "boyut": "sizeclas", "gosterge": "indic_em"}, ust="time",
             esle={"B-S": "B-T"}, kod=("B-S", "C", "F")),
        dict(ds="jvs_q_nace2", sabit={"geo": "TR", "s_adj": "NSA"}, satir={"kod": "nace_r2", "boyut": "sizeclas", "gosterge": "indic_em"}, ust="time",
             kod=("B-N",), donem=lambda d: d < "2026"),
        dict(ds="jvs_q_r21", sabit={"geo": "TR", "s_adj": "NSA"}, satir={"kod": "nace_r2_1", "boyut": "sizeclas", "gosterge": "indic_em"}, ust="time",
             esle={"B-N": "B-O"}, kod=("B-N",), donem=lambda d: d >= "2026")],
    "acik_isler/tr_sektor_2026.csv": [dict(ds="jvs_q_r21", sabit={"geo": "TR", "s_adj": "NSA", "sizeclas": "TOTAL", "time": "2026-Q3"}, satir={"kod": "nace_r2_1"}, ust="indic_em")],
    "acik_isler/tr_yillik_10arti.csv": [dict(ds="jvs_a_rate_r2", sabit={"geo": "TR", "sizeclas": "GE10", "unit": "AVG_A"}, satir={"kod": "nace_r2"}, ust="time")],
    "acik_isler/ulkeler_yillik.csv": [dict(ds="jvs_a_rate_r2", sabit={"unit": "AVG_A"}, satir={"kod": "nace_r2", "boyut": "sizeclas", "geo": "geo"}, ust="time")],
    "calisma_bicimleri/evden_tr.csv": [dict(ds="lfsa_ehomp", sabit={"geo": "TR", "age": "Y15-64", "wstatus": "EMP"}, satir={"cins": "sex", "siklik": "frequenc"}, ust="time")],
    "calisma_bicimleri/evden_ulkeler.csv": [dict(ds="lfsa_ehomp", sabit={"sex": "T", "age": "Y15-64", "wstatus": "EMP"}, satir={"siklik": "frequenc", "geo": "geo"}, ust="time")],
    "calisma_bicimleri/uzun_saat.csv": [dict(ds="lfsa_qoe_3a2", sabit={"age": "Y20-64", "isco08": "TOTAL"}, satir={"durum": "wstatus", "cins": "sex", "geo": "geo"}, ust="time")],
    "calisma_bicimleri/yari_zamanli_gecici.csv": [dict(ds="lfsi_pt_a", sabit={"age": "Y15-64"}, satir={"durum": "wstatus", "birim": "unit", "cins": "sex", "geo": "geo"}, ust="time")],
    "yetiskin_egitimi/son4hafta.csv": [dict(ds="trng_lfse_01", sabit={"age": "Y25-64", "unit": "PC"}, satir={"cins": "sex", "geo": "geo"}, ust="time")],
    "hane_harcamasi/tr_gelir_dilimi.csv": [dict(ds="hbs_str_t223", sabit={"geo": "TR", "unit": "PM"}, satir={"dilim": "quant_inc", "yil": "time"}, ust="coicop")],
    "hane_harcamasi/ulkeler.csv": [dict(ds="hbs_str_t211", sabit={"unit": "PM"}, satir={"geo": "geo", "yil": "time"}, ust="coicop")],
    "yabanci_nufus/tr_uyruk.csv": [dict(ds="migr_pop1ctz", sabit={"geo": "TR", "age": "TOTAL", "sex": "T", "unit": "NR"}, satir={"uyruk": "citizen"}, ust="time")],
}


def oku(ad):
    """Ham tabloyu (yorum satırları, başlık, satırlar) olarak döndürür."""
    ham = (HAM / ad).read_text(encoding="utf-8").splitlines()
    yorum = [s for s in ham if s.startswith("#")]
    r = list(csv.reader(s for s in ham if s and not s.startswith("#")))
    return yorum, r[0], [dict(zip(r[0], x)) for x in r[1:]]


def hucreler(ad):
    """(tablo, satır, sütun, sorgu, boyut->kod) sözlükleri; her hücre tam bir kaynak gözlemini gösterir."""
    _, bas, satirlar = oku(ad)
    for s, q in itertools.product(satirlar, SORGU[ad]):
        if q.get("kod") and s["kod"] not in q["kod"]:
            continue
        es = q.get("esle", {})
        taban = dict(q["sabit"], **{b: es.get(s[k], s[k]) for k, b in q["satir"].items()})
        for u in [b for b in bas if b not in q["satir"]]:
            if q.get("donem") and not q["donem"](u):
                continue
            yield s, u, q, dict(taban, **({q["ust"]: es.get(u, u)} if q["ust"] else {}))


def jsonstat(j):
    """JSON-stat yanıtını {frozenset((boyut, kod)): değer} sözlüğüne çevirir."""
    ids, boy = j["id"], j["size"]
    kod = [sorted(j["dimension"][d]["category"]["index"], key=j["dimension"][d]["category"]["index"].get) for d in ids]
    out = {}
    for i, v in j["value"].items():
        i, yer = int(i), []
        for n in reversed(boy):
            yer.append(i % n)
            i //= n
        out[frozenset((d, k[p]) for d, k, p in zip(ids, kod, reversed(yer)))] = v
    return out


def adres(ds, boyutlar):
    par = [(b, k) for b, ks in boyutlar.items() for k in ks]
    return API + ds + "?" + urllib.parse.urlencode(par) + "&lang=en"


def getir(url):
    ist = urllib.request.Request(url, headers={"User-Agent": "veri-indir/1.0"})
    with urllib.request.urlopen(ist, timeout=120) as y:
        return json.load(y)


def indir(getir=getir):
    """Her tabloyu kaynaktan yeniden okur; farkları yazdırır ve tabloyu günceller."""
    fark = 0
    for ad in SORGU:
        yorum, bas, satirlar = oku(ad)
        yeni = [dict(s) for s in satirlar]
        for q in SORGU[ad]:
            hu = [(s, u, k) for s, u, qq, k in hucreler(ad) if qq is q]
            boyutlar = {b: list(dict.fromkeys(k[b] for _, _, k in hu)) for b in hu[0][2]}
            deger = jsonstat(getir(adres(q["ds"], boyutlar)))
            # freq gibi sorguda verilmeyen tek değerli boyutları at
            deger = {frozenset(x for x in a if x[0] in boyutlar): v for a, v in deger.items()}
            for s, u, k in hu:
                v = deger.get(frozenset(k.items()))
                v = "" if v is None else str(v)
                eski = s[u]
                if (float(eski) if eski else None) != (float(v) if v else None):
                    fark += 1
                    print(f"FARK {ad} {k}: {eski or 'boş'} -> {v or 'boş'}")
                    yeni[satirlar.index(s)][u] = v
        with open(HAM / ad, "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(yorum) + "\n")
            w = csv.writer(f, lineterminator="\n")
            w.writerow(bas)
            w.writerows([s[b] for b in bas] for s in yeni)
    print("toplam fark:", fark)


# ---------------------------------------------------------------- satır üretimi
class Paket:
    def __init__(self, ad, tema):
        self.ad, self.tema, self.r = ad, tema, []

    def ekle(self, g, bolge, donem, deger, birim, durum, ds, notu, kaynak=None, url=None):
        if deger in ("", None):
            return
        kaynak = kaynak or ("Eurostat (TR verisi TÜİK)" if bolge == "TR" else "Eurostat")
        self.r.append(dict(zip(SEMA, [g, BOLGE.get(bolge, bolge), donem, round(float(deger), 6), birim, durum, kaynak,
                                      url or SAYFA.format(ds), notu, self.tema])))

    def yaz(self):
        self.r.sort(key=lambda x: (x["indicator"], x["region"], x["period"]))
        an = [(x["indicator"], x["region"], x["period"]) for x in self.r]
        assert len(an) == len(set(an)), [a for a in an if an.count(a) > 1][:3]
        yol = VERI / f"{self.ad}-{TARIH}"
        with open(f"{yol}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, SEMA, quoting=csv.QUOTE_NONNUMERIC, lineterminator="\n")
            w.writeheader()
            w.writerows(self.r)
        with open(f"{yol}.json", "w", encoding="utf-8") as f:
            json.dump({"baslik": self.tema, "tarih": TARIH, "satir": len(self.r), "sema": SEMA, "veri": self.r}, f, ensure_ascii=False, indent=1)
        print(f"{self.ad}: {len(self.r)} satır, {len({x['indicator'] for x in self.r})} gösterge")


KALEM = {
    "GDP": "GSYH", "A01": "Fiili bireysel tüketim", "E011": "Hanehalkı nihai tüketim harcaması", "E01": "Nihai tüketim harcaması",
    "A0101": "Gıda ve alkolsüz içecek", "A010101": "Gıda", "A01010101": "Ekmek ve tahıl", "A01010102": "Et", "A01010103": "Balık ve deniz ürünleri",
    "A01010104": "Süt, süt ürünleri ve yumurta", "A01010105": "Katı ve sıvı yağ", "A01010106": "Meyve ve kuruyemiş", "A01010107": "Sebze, patates ve bakliyat",
    "A01010108": "Şeker, şekerleme ve tatlı", "A01010109": "Hazır gıda ve diğer gıda", "A010102": "Alkolsüz içecek",
    "A0102": "Alkollü içecek ve tütün", "A010201": "Alkollü içecek", "A010203": "Tütün", "A0103": "Giyim ve ayakkabı", "A010301": "Giyim", "A010302": "Ayakkabı",
    "A0104": "Konut, su, elektrik, gaz", "A010405": "Elektrik, gaz ve diğer yakıt", "A0105": "Mobilya, ev eşyası ve bakım", "A010501": "Mobilya ve ev tekstili",
    "A010503": "Ev aletleri", "A0106": "Sağlık", "A010603": "Yataklı sağlık hizmeti", "A0107": "Ulaştırma", "A010701": "Taşıt alımı", "A010702": "Taşıt yakıtı ve yağı",
    "A010703": "Yolcu taşımacılığı", "A0108": "Bilgi ve iletişim", "A010801": "Bilgi ve iletişim cihazları", "A0109": "Eğlence, spor ve kültür", "A0110": "Eğitim",
    "A0111": "Lokanta ve konaklama", "A0112": "Kişisel bakım, sigorta, finans ve diğer", "A04": "Toplu tüketim", "A05": "Gayrisafi sabit sermaye oluşumu",
    "A0501": "Makine ve teçhizat", "A050101": "Metal ürünler ve teçhizat", "A050102": "Elektrikli ve optik teçhizat", "A050103": "Ulaşım araçları (yatırım)",
    "A0502": "İnşaat", "A050201": "Konut inşaatı", "A050202": "Konut dışı bina inşaatı", "A050203": "Bina dışı inşaat", "A0503": "Yazılım",
    "E012": "Devletin nihai tüketim harcaması", "E0121": "Devletin toplu tüketim harcaması", "E0122": "Devletin bireysel tüketim harcaması",
    "P01": "Mallar", "P0101": "Tüketim malları", "P010101": "Dayanıksız tüketim malları", "P010102": "Yarı dayanıklı tüketim malları", "P010103": "Dayanıklı tüketim malları",
    "P0102": "Sermaye malları", "P02": "Hizmetler", "P0201": "Tüketici hizmetleri", "P0202": "Devlet hizmetleri", "P020201": "Toplu devlet hizmetleri",
    "P020202": "Bireysel devlet hizmetleri",
}


def fiyat_duzeyi():
    p = Paket("fiyat-duzeyi", "Fiyat düzeyi ve satın alma gücü paritesi")
    g, b = "Fiyat düzeyi endeksi: ", "AB-27=100"
    n = "prc_ppp_ind_1 (COICOP 2018); kod {}; güncelleme 2026-12-17; 2025 ilk sonuç, 2024 de kesin değil"
    d = lambda y: GEC if y >= "2024" else GER
    gor = {}
    for ad in ("pli_tr_yillar", "pli_ulkeler_2025", "tr_2025_tum_kalemler"):
        _, bas, rr = oku(f"fiyat_duzeyi/{ad}.csv")
        for s in rr:
            for u in bas[1:]:
                geo, y = (u, "2025") if ad == "pli_ulkeler_2025" else ("TR", u if ad == "pli_tr_yillar" else "2025")
                if u in ("PAY", "HACIM"):
                    p.ekle({"PAY": "Harcamanın GSYH içindeki payı: ", "HACIM": "Kişi başı reel harcama (hacim endeksi): "}[u] + KALEM[s["kod"]], "TR", "2025", s[u],
                           {"PAY": "% (GSYH)", "HACIM": b}[u], GEC, "prc_ppp_ind_1", n.format(s["kod"]))
                    continue
                an = (s["kod"], geo, y)
                if an in gor:
                    assert gor[an] == s[u], an
                    continue
                gor[an] = s[u]
                p.ekle(g + KALEM[s["kod"]], geo, y, s[u], b, d(y), "prc_ppp_ind_1", n.format(s["kod"]))
    _, bas, rr = oku("fiyat_duzeyi/pli_tr_coicop1999.csv")
    for s, y in itertools.product(rr, bas[1:]):
        p.ekle(f"Eski sınıflama (COICOP 1999), fiyat düzeyi endeksi: {ESKI[s['kod']]}", "TR", y, s[y], b, GEC if y == "2024" else GER, "prc_ppp_ind",
               f"prc_ppp_ind; kod {s['kod']}; son güncelleme 2025-07-10; yeni seriyle zincirlenmemeli")
    return p


ESKI = {"A0101": "Gıda ve alkolsüz içecek", "A0103": "Giyim ve ayakkabı", "A0104": "Konut, su, elektrik, gaz", "A0105": "Mobilya, ev eşyası ve bakım", "A0106": "Sağlık",
        "A0107": "Ulaştırma", "A0108": "Haberleşme", "A0109": "Eğlence ve kültür", "A0110": "Eğitim"}
HIZMET = {"S": "Toplam hizmetler", "SA": "Fason imalat", "SB": "Bakım ve onarım", "SC": "Taşımacılık", "SC1": "Deniz taşımacılığı", "SC2": "Hava taşımacılığı", "SD": "Seyahat (turizm)",
          "SDB1": "Seyahat: sağlık", "SDB2": "Seyahat: eğitim", "SE": "İnşaat", "SF": "Sigorta ve emeklilik", "SG": "Finansal hizmetler", "SH": "Fikri mülkiyet kullanım ücretleri",
          "SI": "Telekomünikasyon, bilgisayar ve bilgi", "SJ": "Diğer iş hizmetleri", "SK": "Kişisel, kültürel ve eğlence", "SL": "Resmî hizmetler"}
YON = {"CRE": "ihracatı", "DEB": "ithalatı"}
ORTAK = {"EU27_2020": "AB-27", "DE": "Almanya", "FR": "Fransa", "IT": "İtalya", "NL": "Hollanda", "CH": "İsviçre", "UK": "Birleşik Krallık", "RU": "Rusya", "US": "ABD", "IE": "İrlanda"}


def hizmet_ticareti():
    p = Paket("hizmet-ticareti", "Hizmet ticareti")
    n = "bop_its6_det; kod {}; ortak: dünya; güncelleme 2026-12-18"
    v = {}
    for ad in ("tr_kalemler", "ulkeler"):
        _, bas, rr = oku(f"hizmet_ticareti/{ad}.csv")
        for s in rr:
            geo = s.get("geo", "TR")
            for y in [b for b in bas if b.isdigit()]:
                an = (s["kod"], s["yon"], geo, y)
                if an in v:
                    assert v[an] == s[y], an
                elif s[y]:
                    v[an] = s[y]
                    p.ekle(f"Hizmet {YON[s['yon']]}: {HIZMET[s['kod']]}", geo, y, s[y], "milyon avro", GEC if (geo, y) == ("TR", "2025") else GER, "bop_its6_det", n.format(s["kod"]))
    v = {k: float(x) for k, x in v.items()}
    for (k, yon, geo, y), x in v.items():
        d = (GEC if (geo, y) == ("TR", "2025") else GER) + TUR
        if yon == "CRE" and (k, "DEB", geo, y) in v:
            p.ekle(f"Hizmet ticareti dengesi: {HIZMET[k]}", geo, y, x - v[k, "DEB", geo, y], "milyon avro", d, "bop_its6_det", f"ihracat eksi ithalat; kod {k}")
        if yon == "CRE" and k != "S":
            p.ekle(f"Hizmet ihracatındaki pay: {HIZMET[k]}", geo, y, 100 * x / v["S", "CRE", geo, y], "% (hizmet ihracatı)", d, "bop_its6_det", f"{k} / S")
    _, _, rr = oku("hizmet_ticareti/tr_ortaklar_2024.csv")
    top = {s["kod"]: float(s["deger"]) for s in rr if s["ortak"] == "WRL_REST"}
    for s in rr:
        if s["ortak"] == "WRL_REST":
            assert top[s["kod"]] == v[s["kod"], "CRE", "TR", "2024"]
            continue
        ad = f"{HIZMET[s['kod']]}, ortak {ORTAK[s['ortak']]}"
        p.ekle(f"Hizmet ihracatı: {ad}", "TR", "2024", s["deger"], "milyon avro", GER, "bop_its6_det", f"kod {s['kod']}; ortak {s['ortak']}")
        p.ekle(f"Ortağın kalem ihracatındaki payı: {ad}", "TR", "2024", 100 * float(s["deger"]) / top[s["kod"]], "% (kalem ihracatı)", GER + TUR, "bop_its6_det", f"kod {s['kod']}; ortak {s['ortak']}")
    return p


SEKTOR = {"B-S": "tüm sektörler", "B-T": "tüm sektörler", "B-N": "sanayi, inşaat ve piyasa hizmetleri", "B-O": "sanayi, inşaat ve piyasa hizmetleri", "B": "madencilik", "C": "imalat", "D": "elektrik ve gaz",
          "E": "su ve atık", "F": "inşaat", "G": "ticaret", "H": "ulaştırma ve depolama", "I": "konaklama ve yiyecek"}
S2 = dict(SEKTOR, J="bilgi ve iletişim", K="finans ve sigorta", M="mesleki, bilimsel ve teknik", P="eğitim", Q="sağlık ve sosyal hizmet")
S21 = dict(SEKTOR, J="yayıncılık ve içerik", K="telekomünikasyon ve bilgi işlem", L="finans ve sigorta", M="gayrimenkul", N="mesleki, bilimsel ve teknik", O="idari ve destek", Q="eğitim",
           R="sağlık ve sosyal hizmet", S_T="sanat, eğlence ve diğer hizmetler")
ACIK = {"JOBVAC": ("Açık iş sayısı", "adet"), "JVR": ("Açık iş oranı", "% (dolu + açık iş)")}


def acik_isler():
    p = Paket("acik-isler", "Açık işler")
    _, bas, rr = oku("acik_isler/tr_ceyreklik.csv")
    for s in rr:
        g, b = ACIK[s["gosterge"]]
        for c in bas[3:]:
            eski = s["kod"] == "B-N" and c < "2026"
            ds = "jvs_q_nace2" if eski else "jvs_q_r21"
            kod = s["kod"] if eski else {"B-S": "B-T", "B-N": "B-O"}.get(s["kod"], s["kod"])
            p.ekle(f"{g}, çeyreklik: {SEKTOR[s['kod']]}", "TR", c, s[c], b, GER + (" (tanım farklı)" if s["kod"] == "B-S" else ""), ds,
                   f"{ds}; kod {kod}; bütün işyeri büyüklükleri; mevsim etkisinden arındırılmamış")
    _, _, rr = oku("acik_isler/tr_sektor_2026.csv")
    for s in rr:
        if s["kod"] in ("B-T", "B-O", "C", "F"):
            continue
        for k, (g, b) in ACIK.items():
            p.ekle(f"{g}, çeyreklik: {S21[s['kod']]}", "TR", "2026-Q3", s[k], b, GER, "jvs_q_r21", f"jvs_q_r21; NACE Rev. 2.1 kodu {s['kod']}; bütün işyeri büyüklükleri")
    n = "jvs_a_rate_r2; NACE Rev. 2 kodu {}; dört çeyreğin ortalaması; güncelleme 2026-03-20"
    gor = {}
    for ad in ("tr_yillik_10arti", "ulkeler_yillik"):
        _, bas, rr = oku(f"acik_isler/{ad}.csv")
        for s in rr:
            geo, boy = s.get("geo", "TR"), s.get("boyut", "GE10")
            for y in [b for b in bas if b.isdigit()]:
                an = (s["kod"], boy, geo, y)
                if an in gor:
                    assert gor[an] == s[y], an
                    continue
                gor[an] = s[y]
                d = KIR if (geo, y) == ("CZ", "2025") else GEC if (geo, y) in JVS_GECICI else GER + " (tanım farklı)" if (geo, boy) == ("TR", "TOTAL") else GER
                p.ekle(f"Açık iş oranı, yıllık, {'10+ çalışan' if boy == 'GE10' else 'bütün büyüklükler'}: {S2[s['kod']]}", geo, y, s[y], ACIK["JVR"][1], d, "jvs_a_rate_r2", n.format(s["kod"]))
    return p


CINS = {"T": "toplam", "M": "erkek", "F": "kadın"}


def calisma_bicimleri():
    p = Paket("calisma-bicimleri", "Çalışma biçimleri ve süreleri")
    d = lambda y: KIR if y == "2021" else GER
    gor = {}
    for ad in ("evden_tr", "evden_ulkeler"):
        _, bas, rr = oku(f"calisma_bicimleri/{ad}.csv")
        for s in rr:
            geo, c = s.get("geo", "TR"), s.get("cins", "T")
            for y in [b for b in bas if b.isdigit()]:
                an = (s["siklik"], c, geo, y)
                if an in gor:
                    assert gor[an] == s[y], an
                    continue
                gor[an] = s[y]
                p.ekle(f"Evden çalışanlar, {'genellikle' if s['siklik'] == 'USU' else 'bazen'}: {CINS[c]}", geo, y, s[y], "% (istihdam)",
                       (KIR if y == "2019" and geo in EV_KIRILMA_2019 else d(y)) if geo != "ES" or y < "2021" else ("gerçekleşme (seri kırılması, tanım farklı)" if y == "2021" else GER + " (tanım farklı)"),
                       "lfsa_ehomp", "lfsa_ehomp; 15-64 yaş; güncelleme 2026-12-10")
    ST = {"EMP": "tüm çalışanlar", "SAL": "ücretli", "SELF_S": "işveren", "SELF_NS": "kendi hesabına çalışan", "CFAM": "ücretsiz aile işçisi"}
    _, bas, rr = oku("calisma_bicimleri/uzun_saat.csv")
    for s, y in itertools.product(rr, bas[3:]):
        p.ekle(f"Haftada uzun çalışanlar (49+ saat): {ST[s['durum']]}, {CINS[s['cins']]}", s["geo"], y, s[y], "% (grup istihdamı)", KIR if y == "2019" and s["geo"] in UZUN_KIRILMA_2019 else d(y), "lfsa_qoe_3a2",
               "lfsa_qoe_3a2; ana iş; 20-64 yaş; eşik üstveriye göre genellikle 49 saat ve üzeri; güncelleme 2026-12-10")
    AD = {("EMP_PT", "PC_EMP"): ("Yarı zamanlı çalışanlar", "% (istihdam)"), ("EMP_PT", "THS_PER"): ("Yarı zamanlı çalışan sayısı", "bin kişi"),
          ("EMP_TEMP", "PC_SAL"): ("Geçici sözleşmeliler", "% (ücretli)"), ("EMP_TEMP", "THS_PER"): ("Geçici sözleşmeli sayısı", "bin kişi")}
    _, bas, rr = oku("calisma_bicimleri/yari_zamanli_gecici.csv")
    for s, y in itertools.product(rr, bas[4:]):
        g, b = AD[s["durum"], s["birim"]]
        p.ekle(f"{g}: {CINS[s['cins']]}", s["geo"], y, s[y], b, GER if s["geo"] in PT_KIRILMASIZ else d(y), "lfsi_pt_a", "lfsi_pt_a; 15-64 yaş; güncelleme 2026-12-10")
    return p


def yetiskin_egitimi():
    p = Paket("yetiskin-egitimi", "Yetişkin eğitimi")
    kir = {(s["geo"], y) for s in oku("yetiskin_egitimi/kirilma.csv")[2] for y in s["yillar"].split()}
    _, bas, rr = oku("yetiskin_egitimi/son4hafta.csv")
    for s, y in itertools.product(rr, bas[2:]):
        p.ekle(f"Son 4 haftada eğitime katılım, 25-64 yaş: {CINS[s['cins']]}", s["geo"], y, s[y], "% (25-64 yaş nüfus)", KIR if (s["geo"], y) in kir else GER, "trng_lfse_01",
               "trng_lfse_01; örgün ve yaygın eğitim; güncelleme 2026-12-10")
    return p


CP = {"CP01": "gıda ve alkolsüz içecek", "CP02": "alkol ve tütün", "CP03": "giyim ve ayakkabı", "CP04": "konut, su, elektrik, gaz", "CP05": "mobilya ve ev eşyası", "CP06": "sağlık", "CP07": "ulaştırma",
      "CP08": "haberleşme", "CP09": "eğlence ve kültür", "CP10": "eğitim", "CP11": "lokanta ve otel", "CP12": "diğer mal ve hizmetler"}
TKALEM = {"konut": "konut ve kira", "gida": "gıda ve alkolsüz içecek", "ulastirma": "ulaştırma", "saglik": "sağlık", "egitim": "eğitim", "sigorta_finans": "sigorta ve finans"}
TGRUP = {"toplam": "bütün haneler", "en_dusuk_20": "en düşük gelirli %20", "en_yuksek_20": "en yüksek gelirli %20", "ucret_maas_geliri": "temel geliri maaş ve ücret", "mutesebbis_geliri": "temel geliri müteşebbis geliri",
         "tek_kisilik": "tek kişilik hane", "alti_ve_fazla_kisi": "6 ve daha fazla kişilik hane"}


def hane_harcamasi():
    p = Paket("hane-harcamasi", "Hane harcamasının yapısı")
    b = "% (hane tüketim harcaması)"
    _, bas, rr = oku("hane_harcamasi/tr_gelir_dilimi.csv")
    for s, k in itertools.product(rr, bas[2:]):
        p.ekle(f"Harcama payı, {s['dilim'][2]}. gelir dilimi (Eurostat): {CP[k]}", "TR", s["yil"], int(s[k]) / 10, b, "düşük güvenilirlik" if (k, s["yil"]) == ("CP10", "2005") else GER, "hbs_str_t223",
               "hbs_str_t223; COICOP 1999; binde olarak yayımlanır; 1 en yoksul, 5 en zengin %20; güncelleme 2025-10-22")
    _, bas, rr = oku("hane_harcamasi/ulkeler.csv")
    for s, k in itertools.product(rr, bas[2:]):
        p.ekle(f"Harcama payı, bütün haneler (Eurostat): {CP[k]}", s["geo"], s["yil"], int(s[k]) / 10, b, "tahmin" if (s["geo"], s["yil"]) == ("EU27_2020", "2020") else GER, "hbs_str_t211",
               "hbs_str_t211; COICOP 1999; binde olarak yayımlanır; izafi kira ülkeden ülkeye farklı işlenir")
    u = "https://veriportali.tuik.gov.tr/tr/press/58010"
    _, bas, rr = oku("hane_harcamasi/tuik_2025.csv")
    for s, k in itertools.product(rr, bas[1:]):
        p.ekle(f"Harcama payı, {TGRUP[s['grup']]} (TÜİK): {TKALEM[k]}", "TR", "2025", s[k], b, GER, None, "TÜİK bülteni 58010, 02.06.2026; Eurostat serisiyle zincirlenmemeli", "TÜİK", u)
    u = "https://veriportali.tuik.gov.tr/tr/press/53958"
    for s in oku("hane_harcamasi/tuik_bolge_2025.csv")[2]:
        g, bb = ("Bölgenin ülke tüketim harcamasındaki payı (TÜİK)", "% (Türkiye toplamı)") if s["olcu"] == "ulke_payi" else (f"Bölgede harcama payı (TÜİK): {TKALEM[s['olcu']]}", b)
        p.ekle(g, s["bolge"], "2025", s["deger"], bb, GER, None, "TÜİK bölgesel bülteni 53958, 16.10.2026; 2023-2025 birleştirilmiş örnek; yalnız bülten metninde geçen bölgeler", "TÜİK", u)
    return p


UYRUK = {"DE": "Almanya", "UA": "Ukrayna", "RU": "Rusya", "KZ": "Kazakistan", "TM": "Türkmenistan", "UZ": "Özbekistan", "AF": "Afganistan", "IR": "İran", "AZ": "Azerbaycan", "IQ": "Irak", "SY": "Suriye"}


def yabanci_nufus():
    p = Paket("yabanci-nufus", "Türkiye'de yabancı nüfus")
    _, bas, rr = oku("yabanci_nufus/tr_uyruk.csv")
    v = {(s["uyruk"], y): int(s[y]) for s in rr for y in bas[1:]}
    n = "migr_pop1ctz; 1 Ocak nüfusu; güncelleme 2026-12-10; geçici koruma altındaki Suriyeliler kapsam dışı (TÜİK tanımı)"
    for (u, y), x in v.items():
        if u in ("TOTAL", "NAT"):
            p.ekle({"TOTAL": "Toplam nüfus, 1 Ocak", "NAT": "Türkiye vatandaşı nüfus, 1 Ocak"}[u], "TR", y, x, "kişi", GER, "migr_pop1ctz", n)
            continue
        yab = v["TOTAL", y] - v["NAT", y]
        p.ekle(f"Yabancı nüfus, uyruk: {UYRUK[u]}", "TR", y, x, "kişi", GER, "migr_pop1ctz", n)
        p.ekle(f"Yabancı nüfustaki pay, uyruk: {UYRUK[u]}", "TR", y, 100 * x / yab, "% (yabancı nüfus)", GER + TUR, "migr_pop1ctz", n)
    for y in bas[1:]:
        yab = v["TOTAL", y] - v["NAT", y]
        nn = "toplam eksi Türkiye vatandaşı; vatansız ve uyruğu bilinmeyenler dahil; " + n
        p.ekle("Yabancı nüfus, 1 Ocak", "TR", y, yab, "kişi", GER + TUR, "migr_pop1ctz", nn)
        p.ekle("Yabancı nüfusun toplam nüfustaki payı, 1 Ocak", "TR", y, 100 * yab / v["TOTAL", y], "% (nüfus)", GER + TUR, "migr_pop1ctz", nn)
    t = {(s["olcu"], s["yil"]): s["deger"] for s in oku("yabanci_nufus/tuik_adnks.csv")[2]}
    u, nn = "https://veriportali.tuik.gov.tr/en/press/53899", "TÜİK ADNKS bülteni 53899, 09.02.2026; 31 Aralık"
    p.ekle("Yabancı nüfus, 31 Aralık (TÜİK ADNKS)", "TR", "2025", t["yabanci_nufus", "2025"], "kişi", GER, None, nn, "TÜİK", u)
    p.ekle("Yabancı nüfus, 31 Aralık (TÜİK ADNKS)", "TR", "2024", t["yabanci_nufus", "2024"], "kişi", GER + TUR, None, nn + "; 2025 değerinden bültendeki artış çıkarıldı", "TÜİK", u)
    p.ekle("Toplam nüfus, 31 Aralık (TÜİK ADNKS)", "TR", "2025", t["toplam_nufus", "2025"], "kişi", GER, None, nn, "TÜİK", u)
    return p


# ---------------------------------------------------------------- denetim
def denetle():
    say = lambda x: float(x) if x else 0.0
    # 1) hizmet kalemleri toplamı
    r = {(s["kod"], s["yon"]): s for s in oku("hizmet_ticareti/tr_kalemler.csv")[2]}
    for yon in ("CRE", "DEB"):
        for y in map(str, range(2015, 2026)):
            alt = [r[k, yon][y] for k in "SA SB SC SD SE SF SG SH SI SJ SK SL".split()]
            f = say(r["S", yon][y]) - sum(map(say, alt))
            eksik = alt.count("")
            assert abs(f) < 3 or (eksik and f > 0), (yon, y, f)
            if eksik:
                print(f"hizmet {yon} {y}: {eksik} kalem kaynakta yok, açıklanmayan {f:.1f} milyon avro")
    # 2) harcama payları binde 1000
    for s in oku("hane_harcamasi/tr_gelir_dilimi.csv")[2]:
        assert 997 <= sum(int(v) for k, v in s.items() if k.startswith("CP")) <= 1003, s
    # 3) erkek + kadın = toplam
    r = {(s["durum"], s["cins"]): s for s in oku("calisma_bicimleri/yari_zamanli_gecici.csv")[2] if s["birim"] == "THS_PER"}
    for d, y in itertools.product(("EMP_PT", "EMP_TEMP"), map(str, range(2015, 2026))):
        assert abs(int(r[d, "T"][y]) - int(r[d, "M"][y]) - int(r[d, "F"][y])) <= 1, (d, y)
    # 4) açık işler: bölümler toplamı aşmamalı (J ve K gizli); B-T ile B-O farkı Q, R, S_T (yuvarlama payı 5)
    s = {x["kod"]: x for x in oku("acik_isler/tr_sektor_2026.csv")[2]}
    f = int(s["B-O"]["JOBVAC"]) - sum(int(s[k]["JOBVAC"]) for k in "BCDEFGHILMNO")
    assert f > 0 and abs(int(s["B-T"]["JOBVAC"]) - int(s["B-O"]["JOBVAC"]) - sum(int(s[k]["JOBVAC"]) for k in ("Q", "R", "S_T"))) <= 5, f
    # 5) yabancı nüfus: TÜİK ile Eurostat
    v = {s["uyruk"]: s for s in oku("yabanci_nufus/tr_uyruk.csv")[2]}
    t = {(x["olcu"], x["yil"]): x["deger"] for x in oku("yabanci_nufus/tuik_adnks.csv")[2]}
    assert int(v["TOTAL"]["2025"]) - int(v["NAT"]["2025"]) == int(t["yabanci_nufus", "2024"])
    # 6) ikinci, ayrı sorguyla okunan hücreler
    _, _, rr = oku("yeni_konular_2_ikinci_okuma.csv")
    kaynak = {}
    for ad in SORGU:
        for s, u, q, k in hucreler(ad):
            kaynak[ad, q["ds"], frozenset(k.items())] = s[u]
    tutan = 0
    for x in rr:
        k = frozenset(tuple(p.split("=")) for p in x["anahtar"].split(";"))
        eslesen = [v for (ad, ds, kk), v in kaynak.items() if ds == x["tablo"] and kk == k]
        assert eslesen and all(float(v) == float(x["deger"]) for v in eslesen), (x, eslesen)
        tutan += 1
    dolu = {(ds, k) for (ad, ds, k), v in kaynak.items() if v}
    okunan = {(x["tablo"], frozenset(tuple(p.split("=")) for p in x["anahtar"].split(";"))) for x in rr}
    assert dolu <= okunan, f"{len(dolu - okunan)} hücre ikinci kez okunmamış"
    print(f"ikinci okuma: {tutan} hücrenin hepsi tuttu ({len({(ds, k) for (ad, ds, k), v in kaynak.items() if v})} ayrı ve dolu Eurostat hücresi içinde)")
    print("denetim tamam")


KONULAR = [fiyat_duzeyi, hizmet_ticareti, acik_isler, calisma_bicimleri, yetiskin_egitimi, hane_harcamasi, yabanci_nufus]

if __name__ == "__main__":
    if "--denetle" in sys.argv:
        denetle()
    else:
        if "--isle" not in sys.argv:
            if "--indir" not in sys.argv:
                sys.exit(__doc__)
            indir()
        for k in KONULAR:
            k().yaz()
