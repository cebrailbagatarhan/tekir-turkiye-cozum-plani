#!/usr/bin/env python3
"""Fiyat artışının kâr, ücret ve vergi payına ayrılması ("satıcı enflasyonu" tartışması) veri paketi.

Kullanım: python analiz/kar_ucret_veri.py          (indir + işle)
          python analiz/kar_ucret_veri.py --isle   (yalnız veriler/ham/kar_ucret/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-23)
Çıktı: veriler/kar-ucret-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/kar_ucret/

Kaynaklar (hepsi kamuya açık):
  - Eurostat: nasa_10_ki (hazır şirket kâr payı), nama_10_gdp (GSYH, gelir bileşenleri, deflatörler), nama_10_a10 / nama_10_a64 (sektöre göre katma değer ve
    işgücü ödemesi), nasa_10_nf_tr (kurumsal sektör hesapları: şirketler, hanehalkı karma geliri, amortisman),
    namq_10_gdp (çeyreklik), lfsa_egaps, lfsa_egan2, lfsa_eegan2 (istihdam ve ücretli sayısı)
  - OECD: DF_TABLE1_INCOME (geniş ülke kümesi, MX, BR), DF_TABLE1_EXPENDITURE (MX, BR hacim),
    DF_QNA_INCOME ve DF_QNA_EXPENDITURE_NATIO_CURR (TR ve MX; TR'nin 2026-Q3 değeri buradan)
  - ILOSTAT: EMP_TEMP_SEX_STE_NB_A (MX, BR ücretli/istihdam)
  - TÜİK-TCMB Sektör Bilançoları: toplam satırlar (tuik_sektor_bilancolari.csv elle derlenmiş küçük tablodur, indirilmez)

Ayrıştırma: P = cari GSYH / zincirlenmiş hacim (2020=100). Birim bileşen u_i = X_i / hacim. Bileşenin deflatör artışındaki
payı = Δu_i / ΔP. Bu bir muhasebe özdeşliğidir; nedensellik göstermez.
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
HAM = KOK / "veriler" / "ham" / "kar_ucret"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-23")
CIKTI = KOK / "veriler" / f"kar-ucret-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Kâr, ücret ve vergi payı"

ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ES_SAYFA = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"
OECD = "https://sdmx.oecd.org/public/rest/data/OECD.SDD.NAD,"
OECD_SAYFA = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]={}&df[ag]=OECD.SDD.NAD"
INC = "DSD_NAMAIN10%40DF_TABLE1_INCOME"
EXP = "DSD_NAMAIN10%40DF_TABLE1_EXPENDITURE"
QINC = "DSD_NAMAIN1%40DF_QNA_INCOME"
ILO = "https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_STE_NB_A&ref_area=MEX+BRA&sex=SEX_T&timefrom=2015&format=.csv"
ILO_SAYFA = "https://ilostat.ilo.org/data/"

GEO = ["TR", "PL", "RO", "HU", "DE", "ES", "IT", "EL", "CZ", "BG", "EU27_2020"]
G = "&".join("geo=" + g for g in GEO)
BOLGE = {"EU27_2020": "AB-27", "EL": "GR"}
PARA = {"TR": "TRY", "PL": "PLN", "RO": "RON", "HU": "HUF", "CZ": "CZK", "BG": "EUR", "MX": "MXN", "BR": "BRL"}
# Geniş küme: OECD ve AB üyeleri, AB adayları (tabloda olanlar), Brezilya ve Güney Afrika
ISO = {"AUS": "AU", "AUT": "AT", "BEL": "BE", "CAN": "CA", "CHL": "CL", "COL": "CO", "CRI": "CR", "CZE": "CZ", "DNK": "DK", "EST": "EE",
       "FIN": "FI", "FRA": "FR", "DEU": "DE", "GRC": "GR", "HUN": "HU", "ISL": "IS", "IRL": "IE", "ISR": "IL", "ITA": "IT", "JPN": "JP",
       "KOR": "KR", "LVA": "LV", "LTU": "LT", "LUX": "LU", "MEX": "MX", "NLD": "NL", "NZL": "NZ", "NOR": "NO", "POL": "PL", "PRT": "PT",
       "SVK": "SK", "SVN": "SI", "ESP": "ES", "SWE": "SE", "CHE": "CH", "TUR": "TR", "GBR": "GB", "USA": "US",
       "BGR": "BG", "HRV": "HR", "CYP": "CY", "MLT": "MT", "ROU": "RO", "SRB": "RS", "MKD": "MK", "ALB": "AL", "GEO": "GE",
       "BRA": "BR", "ZAF": "ZA"}
# Kümenin dışında kalıp 2019-2022 kâr payı artışı TR'den büyük olan tek ülke; sıralama kümesine katılmaz, ayrı gösterge adı taşır.
# Tablonun bütün ülkeleri 23.12.2026'da ayrıca tarandı.
KUME_DISI = {"SGP": "SG"}


def p(ad, *deger):
    return "".join(f"&{ad}={d}" for d in deger)


GELIR = ["B1GQ", "D1", "B2A3G", "D2X3"]
NS = "&sinceTimePeriod=2015"
ISLER = {
    "es_gdp_cari.json": ES + "nama_10_gdp?" + G + p("na_item", "B1GQ", "B1G", "D1", "B2A3G", "D2X3", "D2", "D3", "P7") + "&unit=CP_MNAC" + NS,
    "es_gdp_hacim.json": ES + "nama_10_gdp?" + G + p("na_item", "B1GQ", "P7") + "&unit=CLV20_MNAC" + NS,
    "es_gdp_deflator.json": ES + "nama_10_gdp?" + G + p("na_item", "B1GQ", "P6", "P7", "P31_S14_S15") + "&unit=PD20_NAC" + NS,
    "es_gdp_deflator_eur.json": ES + "nama_10_gdp?geo=TR" + p("na_item", "B1GQ", "P6", "P7") + "&unit=PD20_EUR" + NS,
    "es_a10_cari.json": ES + "nama_10_a10?" + G + p("na_item", "B1G", "D1") + "&unit=CP_MNAC" + NS,
    "es_a10_deflator.json": ES + "nama_10_a10?" + G + "&na_item=B1G&unit=PD20_NAC" + NS,
    "es_a10_hacim_tr.json": ES + "nama_10_a10?geo=TR&na_item=B1G&unit=CLV20_MNAC" + NS,
    "es_a64_tr.json": ES + "nama_10_a64?geo=TR" + p("na_item", "B1G", "D1", "D29X39", "B2A3N", "P51C") + "&unit=CP_MNAC" + NS,
    "es_sektor.json": ES + "nasa_10_nf_tr?" + G + p("na_item", "B1G", "D1", "B2A3G", "B2G", "B3G", "P51C", "B2A3N")
    + p("sector", "S1", "S11", "S12", "S14_S15") + "&unit=CP_MNAC" + NS,
    "es_oran_tr.json": ES + "nasa_10_ki?geo=TR&na_item=B2G_B3G_RAT_S11&sector=S11" + NS,
    "es_gdp_ceyrek.json": ES + "namq_10_gdp?" + G + p("na_item", *GELIR) + "&unit=CP_MNAC&s_adj=NSA&sinceTimePeriod=2018-Q1",
    "es_lfs_statu.json": ES + "lfsa_egaps?" + G + p("wstatus", "EMP", "SAL", "SELF", "CFAM") + "&sex=T&age=Y_GE15" + NS,
    "es_lfs_istihdam_tr.json": ES + "lfsa_egan2?geo=TR&sex=T&age=Y_GE15" + NS,
    "es_lfs_ucretli_tr.json": ES + "lfsa_eegan2?geo=TR&sex=T&age=Y_GE15" + NS,
    "ilo_statu.csv": ILO,
    "oecd_gelir.csv": OECD + "DSD_NAMAIN10@DF_TABLE1_INCOME,/A." + "+".join(ISO)
    + ".S1.S1.B1GQ+D1+B2A3G+D2X3._Z._Z+_T._Z.XDC.V.N.?startPeriod=2015&format=csv",
    "oecd_gelir_kume_disi.csv": OECD + "DSD_NAMAIN10@DF_TABLE1_INCOME,/A." + "+".join(KUME_DISI)
    + ".S1.S1.B1GQ+D1+B2A3G+D2X3._Z._Z+_T._Z.XDC.V.N.?startPeriod=2015&format=csv",
    "oecd_harcama_mx_br.csv": OECD + "DSD_NAMAIN10@DF_TABLE1_EXPENDITURE,/A.MEX+BRA.S1.S1.B1GQ+P7._Z._Z._Z.XDC.L+V.N."
    "?startPeriod=2015&format=csv",
    "oecd_gelir_ceyrek.csv": OECD + "DSD_NAMAIN1@DF_QNA_INCOME,/Q.N.TUR+MEX.S1.S1.B1GQ+D1+B2A3G+D2X3._Z._Z+_T._Z.XDC.V.N."
    "?startPeriod=2015-Q1&format=csv",
    "oecd_hacim_ceyrek_tr.csv": OECD + "DSD_NAMAIN1@DF_QNA_EXPENDITURE_NATIO_CURR,/Q.N.TUR.S1..B1GQ....XDC.L+LR+Q.N."
    "?startPeriod=2015-Q1&format=csv",
}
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
    (HAM / "KAYNAKLAR.txt").write_text(
        time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime()) + "\n".join(f"{a}: {u}" for a, u in ISLER.items())
        + "\ntuik_sektor_bilancolari.csv: elle derlendi; her satırın bülten adresi dosyanın source_url sütununda\n", encoding="utf-8")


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


def durum(*bayraklar, turet=False):
    """Bayraklar OECD için sözlük metni ('geçici') ya da Eurostat harfleridir; hepsi Türkçe ada çevrilmiş gelir."""
    ad = []
    for b in bayraklar:
        for a in b:
            if a and a not in ad:
                ad.append(a)
    ana = next((x for x in ("geçici", "tahmin", "Eurostat tahmini", "kurum tahmini", "düşük güvenilirlik") if x in ad), "gerçekleşme")
    ek = [x for x in ad if x != ana]
    return ana + (f" ({', '.join(ek)})" if ek else "") + (" (türetilmiş)" if turet else "")


def eb(f):
    return [BAYRAK[h] for h in f]  # tanınmayan bayrak hata versin


def ob(f):
    return [OECD_DURUM[f]]


def ekle(ind, bolge, per, val, unit, status, source, url, note):
    satir.append(dict(indicator=ind, region=bolge, period=str(per), value=round(float(val), 6), unit=unit, status=status,
                      source=source, source_url=url, note=note, tema=TEMA))


def es_kaynak(b):
    return "Eurostat (TR verisi TÜİK)" if b == "TR" else "Eurostat"


def oecd_kaynak(b):
    return "OECD National Accounts" + (" (TR verisi TÜİK)" if b == "TR" else "")


def para(b):
    return f"milyon {PARA.get(b, 'EUR')}"


AD = {"B1GQ": "GSYH", "B1G": "Gayrisafi katma değer", "D1": "İşgücü ödemeleri", "B2A3G": "Gayrisafi işletme artığı ve karma gelir (kâr)",
      "D2X3": "Üretim ve ithalat vergileri eksi sübvansiyonlar (net vergi)", "D2": "Üretim ve ithalat vergileri", "D3": "Sübvansiyonlar",
      "P6": "Mal ve hizmet ihracatı", "P7": "Mal ve hizmet ithalatı", "P31_S14_S15": "Hanehalkı tüketimi"}
KISA = {"D1": "ücret", "B2A3G": "kâr", "D2X3": "net vergi", "P7": "ithalat"}
DONEM = [(2015, 2019), (2019, 2022), (2022, 2024), (2022, 2025), (2024, 2025), (2019, 2024), (2019, 2025), (2015, 2025)]


def tablo(d, sut):
    """(bolge, yıl) dizinli değer ve bayrak tabloları."""
    d = d.assign(time=d.time.astype(str))
    assert not d.duplicated(["bolge", "time", sut]).any()
    return (d.pivot(index=["bolge", "time"], columns=sut, values="value"), d.pivot(index=["bolge", "time"], columns=sut, values="bayrak"))


def ayristir(V, F, H, HF, kaynak, url, veri):
    """V: cari değerler (B1GQ, D1, B2A3G, D2X3, P7); H: hacim (B1GQ, P7), 2020 zincir."""
    for b in V.index.get_level_values(0).unique():
        v, f = V.loc[b].dropna(subset=GELIR), F.loc[b]
        h = H.loc[b].dropna(subset=["B1GQ"])
        yil = [y for y in v.index if y in h.index]
        bay = {y: sum((list(f.loc[y, k]) for k in GELIR), []) + list(HF.loc[(b, y), "B1GQ"]) for y in yil}
        P = {y: v.B1GQ[y] / h.B1GQ[y] for y in yil}
        u = {k: {y: v[k][y] / h.B1GQ[y] for y in yil} for k in GELIR[1:]}
        s, nt = kaynak(b), f"{veri}; birim bileşen = cari bileşen / zincirlenmiş GSYH hacmi"
        for y in yil:
            for k in GELIR[1:]:
                ekle(f"GSYH payı: {KISA[k]}", b, y, 100 * v[k][y] / v.B1GQ[y], "% (GSYH)", durum(bay[y], turet=True), s, url, f"{veri}; {k}/B1GQ")
                ekle(f"Birim GSYH başına {KISA[k]} endeksi", b, y, 100 * u[k][y] / u[k]["2020"], "endeks (2020=100)",
                     durum(bay[y], turet=True), s, url, nt)
            o = str(int(y) - 1)
            if o in P:
                for k in GELIR[1:]:
                    ekle(f"GSYH deflatörünün yıllık artışına katkı: {KISA[k]}", b, y, 100 * (u[k][y] - u[k][o]) / P[o], "puan",
                         durum(bay[y], bay[o], turet=True), s, url, nt + "; Δu/P(t-1)")
                ekle("GSYH deflatörü, yıllık artış", b, y, 100 * (P[y] / P[o] - 1), "%", durum(bay[y], bay[o], turet=True), s, url, nt)
        for a, c in DONEM:
            a, c = str(a), str(c)
            if a not in P or c not in P:
                continue
            dn, st = f"{a}-{c}", durum(bay[a], bay[c], turet=True)
            ekle(f"GSYH deflatörü, dönem artışı {dn}", b, c, 100 * (P[c] / P[a] - 1), "%", st, s, url, nt)
            for k in GELIR[1:]:
                bas = 100 * v[k][a] / v.B1GQ[a]
                ekle(f"Deflatör artışına katkı {dn}: {KISA[k]}", b, c, 100 * (u[k][c] - u[k][a]) / P[a], "puan", st, s, url, nt + f"; Δu/P({a})")
                ekle(f"GSYH payındaki değişim {dn}: {KISA[k]}", b, c, 100 * v[k][c] / v.B1GQ[c] - bas, "yüzde puan", st, s, url, veri)
                if P[c] / P[a] - 1 >= 0.03:  # artış çok küçükse oran anlamsız büyür
                    q = 100 * (u[k][c] - u[k][a]) / (P[c] - P[a])
                    ekle(f"Deflatör artışındaki pay {dn}: {KISA[k]}", b, c, q, "% (deflatör artışı)", st, s, url,
                         nt + f"; Δu/ΔP; {a} yılındaki GSYH payı orantılı katkıdır")
                    ekle(f"Deflatör artışındaki pay eksi başlangıç payı {dn}: {KISA[k]}", b, c, q - bas, "yüzde puan", st, s, url,
                         nt + "; sıfır: bileşen fiyatla orantılı arttı")
        # nihai talep (GSYH + ithalat) fiyatı: yıllık zincirleme, GSYH ve ithalat hacim artışlarının önceki yıl cari ağırlıklı ortalaması
        if "P7" not in V or v.P7.isna().any() or "P7" not in h or h.P7.isna().any():
            continue
        T = {y: v.B1GQ[y] + v.P7[y] for y in yil}
        Q = {yil[0]: T[yil[0]]}
        for o, y in zip(yil, yil[1:]):
            Q[y] = Q[o] * (v.B1GQ[o] * h.B1GQ[y] / h.B1GQ[o] + v.P7[o] * h.P7[y] / h.P7[o]) / T[o]
        PT = {y: T[y] / Q[y] for y in yil}
        nt2 = f"{veri}; nihai talep = GSYH + ithalat; hacim önceki yıl cari ağırlıklarıyla zincirlendi"
        bay2 = {y: bay[y] + list(f.loc[y, "P7"]) for y in yil}
        for y in yil:
            for k in ("D1", "B2A3G", "D2X3", "P7"):
                ekle(f"Nihai talepteki pay: {KISA[k]}", b, y, 100 * v[k][y] / T[y], "% (GSYH + ithalat)", durum(bay2[y], turet=True), s, url, nt2)
        for o, y in zip(yil, yil[1:]):
            st = durum(bay2[y], bay2[o], turet=True)
            ekle("Nihai talep fiyatı, yıllık artış", b, y, 100 * (PT[y] / PT[o] - 1), "%", st, s, url, nt2)
            for k in ("D1", "B2A3G", "D2X3", "P7"):
                ekle(f"Nihai talep fiyatının yıllık artışına katkı: {KISA[k]}", b, y, 100 * (v[k][y] / Q[y] - v[k][o] / Q[o]) / PT[o], "puan",
                     st, s, url, nt2)
        for a, c in DONEM:
            a, c = str(a), str(c)
            if a not in PT or c not in PT:
                continue
            st = durum(bay2[a], bay2[c], turet=True)
            ekle(f"Nihai talep fiyatı, dönem artışı {a}-{c}", b, c, 100 * (PT[c] / PT[a] - 1), "%", st, s, url, nt2)
            for k in ("D1", "B2A3G", "D2X3", "P7"):
                if PT[c] / PT[a] - 1 >= 0.03:
                    ekle(f"Nihai talep fiyatı artışındaki pay {a}-{c}: {KISA[k]}", b, c, 100 * (v[k][c] / Q[c] - v[k][a] / Q[a]) / (PT[c] - PT[a]),
                         "% (nihai talep fiyatı artışı)", st, s, url, nt2)


def gsyh():
    c, h = oku("es_gdp_cari.json"), oku("es_gdp_hacim.json")
    for d in (c, h):
        d["bayrak"] = d.flag.map(eb)
    url = ES_SAYFA.format("nama_10_gdp")
    for r in c.itertuples():
        ekle(f"{AD[r.na_item]}, cari", r.bolge, r.time, r.value, para(r.bolge), durum(r.bayrak), es_kaynak(r.bolge), url, f"nama_10_gdp; {r.na_item}/CP_MNAC")
    for r in h.itertuples():
        ekle(f"{AD[r.na_item]}, zincirlenmiş hacim", r.bolge, r.time, r.value, para(r.bolge) + " (2020 fiyatları)", durum(r.bayrak),
             es_kaynak(r.bolge), url, f"nama_10_gdp; {r.na_item}/CLV20_MNAC")
    for ad, ek, b in (("es_gdp_deflator.json", "", "PD20_NAC"), ("es_gdp_deflator_eur.json", " (avro cinsinden)", "PD20_EUR")):
        for r in oku(ad).itertuples():
            ekle(f"{AD[r.na_item]} deflatörü{ek}", r.bolge, r.time, r.value, "endeks (2020=100)", durum(eb(r.flag)), es_kaynak(r.bolge), url,
                 f"nama_10_gdp; {r.na_item}/{b}")
    V, F = tablo(c, "na_item")
    H, HF = tablo(h, "na_item")
    ayristir(V, F, H, HF, es_kaynak, url, "nama_10_gdp")


def oecd_oku(ad):
    d = pd.read_csv(HAM / ad)
    d = d[d.OBS_VALUE.notna()].copy()
    d["value"] = d.OBS_VALUE * 10.0 ** (d.UNIT_MULT - 6)
    d["bayrak"] = d.OBS_STATUS.map(ob)
    d["bolge"], d["time"] = d.REF_AREA.map({**ISO, **KUME_DISI}), d.TIME_PERIOD.astype(str)
    return d


def oecd_genis():
    d = oecd_oku("oecd_gelir.csv")
    url = OECD_SAYFA.format(INC)
    V, F = tablo(d, "TRANSACTION")
    V = V.dropna(subset=GELIR)
    s1 = "Geniş ülke kümesi (OECD): GSYH payı, "
    for (b, y), v in V.iterrows():
        st = durum(*[F.loc[(b, y), k] for k in GELIR], turet=True)
        for k in GELIR[1:]:
            ekle(s1 + KISA[k], b, y, 100 * v[k] / v.B1GQ, "% (GSYH)", st, oecd_kaynak(b), url, f"DF_TABLE1_INCOME; {k}/B1GQ")
    for b in V.index.get_level_values(0).unique():
        for a, c in ((2015, 2019), (2019, 2022), (2022, 2024), (2022, 2025), (2019, 2024), (2019, 2025)):
            a, c = str(a), str(c)
            if (b, a) in V.index and (b, c) in V.index:
                st = durum(F.loc[(b, a), "B2A3G"], F.loc[(b, c), "B2A3G"], turet=True)
                x, y = V.loc[(b, a)], V.loc[(b, c)]
                for k in ("B2A3G", "D1"):
                    ekle(f"Geniş ülke kümesi (OECD): GSYH payındaki değişim {a}-{c}, {KISA[k]}", b, c, 100 * (y[k] / y.B1GQ - x[k] / x.B1GQ),
                         "yüzde puan", st, oecd_kaynak(b), url, f"DF_TABLE1_INCOME; {k}/B1GQ")
    V, F = tablo(oecd_oku("oecd_gelir_kume_disi.csv"), "TRANSACTION")
    for (b, y), v in V.iterrows():
        ekle("Küme dışı ülke (OECD): GSYH payı, kâr", b, y, 100 * v.B2A3G / v.B1GQ, "% (GSYH)", durum(F.loc[(b, y), "B2A3G"], F.loc[(b, y), "B1GQ"], turet=True),
             oecd_kaynak(b), url, "DF_TABLE1_INCOME; B2A3G/B1GQ; geniş ülke kümesine katılmadı")
    for b in V.index.get_level_values(0).unique():
        for a, c in (("2019", "2022"), ("2022", "2024")):
            x, y = V.loc[(b, a)], V.loc[(b, c)]
            ekle(f"Küme dışı ülke (OECD): GSYH payındaki değişim {a}-{c}, kâr", b, c, 100 * (y.B2A3G / y.B1GQ - x.B2A3G / x.B1GQ), "yüzde puan",
                 durum(F.loc[(b, a), "B2A3G"], F.loc[(b, c), "B2A3G"], turet=True), oecd_kaynak(b), url, "DF_TABLE1_INCOME; B2A3G/B1GQ; geniş ülke kümesine katılmadı")
    # MX ve BR için ayrıştırma
    e = oecd_oku("oecd_harcama_mx_br.csv")
    c = pd.concat([d[d.bolge.isin(["MX", "BR"])], e[(e.PRICE_BASE == "V") & (e.TRANSACTION == "P7")]])
    V, F = tablo(c, "TRANSACTION")
    h = e[e.PRICE_BASE == "L"]
    H, HF = tablo(h, "TRANSACTION")
    for r in c.itertuples():
        ekle(f"{AD[r.TRANSACTION]}, cari", r.bolge, r.time, r.value, para(r.bolge), durum(r.bayrak), oecd_kaynak(r.bolge), url, f"OECD {r.TRANSACTION}/V")
    for r in h.itertuples():
        ekle(f"{AD[r.TRANSACTION]}, zincirlenmiş hacim", r.bolge, r.time, r.value, para(r.bolge) + f" ({int(r.REF_YEAR_PRICE)} fiyatları)",
             durum(r.bayrak), oecd_kaynak(r.bolge), OECD_SAYFA.format(EXP), f"OECD {r.TRANSACTION}/L")
    ayristir(V, F, H, HF, oecd_kaynak, url, "OECD DF_TABLE1_INCOME ve DF_TABLE1_EXPENDITURE")


NACE = {"TOTAL": "Toplam ekonomi", "A": "Tarım", "B-E": "Sanayi", "C": "İmalat", "F": "İnşaat", "G-I": "Ticaret, ulaştırma, konaklama",
        "J": "Bilgi ve iletişim", "K": "Finans ve sigorta", "L": "Gayrimenkul", "M_N": "Mesleki ve idari hizmetler",
        "O-Q": "Kamu, eğitim, sağlık", "R-U": "Diğer hizmetler"}
NACE64 = {"B": "Madencilik", "D": "Elektrik ve gaz", "E": "Su ve atık", "G": "Ticaret", "H": "Ulaştırma ve depolama", "I": "Konaklama ve yiyecek",
          "M": "Mesleki hizmetler", "N": "İdari ve destek hizmetler", "O": "Kamu yönetimi", "P": "Eğitim", "Q": "Sağlık ve sosyal hizmet",
          "R": "Kültür, eğlence, spor", "S": "Diğer kişisel hizmetler"}
ANA = [k for k in NACE if k not in ("TOTAL", "C")]
DIGER = "kâr ve diğer (katma değer eksi işgücü ödemesi)"


def sektor():
    c = oku("es_a10_cari.json")
    url = ES_SAYFA.format("nama_10_a10")
    c["bayrak"] = c.flag.map(eb)
    x = c.set_index(["bolge", "nace_r2", "time", "na_item"])
    assert x.index.is_unique
    deger, bayrak = x.value.to_dict(), x.bayrak.to_dict()
    for (b, n, y, k), v in deger.items():
        if b == "TR" or n in ("TOTAL", "C", "G-I"):  # diğer ülkelerde satır sayısını sınırla, kalanı ham dosyada
            ekle(f"Sektör — {NACE[n]}: {AD[k].lower()}, cari", b, y, v, para(b), durum(bayrak[(b, n, y, k)]), es_kaynak(b), url, f"nama_10_a10; {n}/{k}")
        if k == "D1" and (b, n, y, "B1G") in deger:
            ekle(f"Sektör — {NACE[n]}: işgücü ödemesinin katma değerdeki payı", b, y, 100 * v / deger[(b, n, y, "B1G")], "% (katma değer)",
                 durum(bayrak[(b, n, y, k)], bayrak[(b, n, y, "B1G")], turet=True), es_kaynak(b), url, f"nama_10_a10; {n}/D1/B1G")
    for r in oku("es_a10_deflator.json").itertuples():
        ekle(f"Sektör — {NACE[r.nace_r2]}: katma değer deflatörü", r.bolge, r.time, r.value, "endeks (2020=100)", durum(eb(r.flag)), es_kaynak(r.bolge),
             url, f"nama_10_a10; {r.nace_r2}/B1G/PD20_NAC")
    # piyasa ağırlıklı kesit: tarım, gayrimenkul (izafi kira) ve kamu ağırlıklı O-Q dışarıda
    piyasa = ["B-E", "F", "G-I", "J", "K", "M_N", "R-U"]
    for b in sorted({k[0] for k in deger}):
        for y in sorted({k[2] for k in deger if k[0] == b}):
            if all((b, n, y, k) in deger for n in piyasa for k in ("B1G", "D1")):
                t = {k: sum(deger[(b, n, y, k)] for n in piyasa) for k in ("B1G", "D1")}
                st = durum(*[bayrak[(b, n, y, k)] for n in piyasa for k in ("B1G", "D1")], turet=True)
                ekle("İşgücü ödemesinin katma değerdeki payı: tarım, gayrimenkul ve kamu ağırlıklı hizmetler hariç", b, y, 100 * t["D1"] / t["B1G"],
                     "% (katma değer)", st, es_kaynak(b), url, "nama_10_a10; B-E, F, G-I, J, K, M_N, R-U toplamı")
    # TR: sektörün kendi deflatöründe ve toplam katma değer fiyatında ayrıştırma
    h = oku("es_a10_hacim_tr.json").set_index(["nace_r2", "time"]).value.to_dict()
    kay, vt = es_kaynak("TR"), "nama_10_a10"
    for a, z in DONEM:
        a, z = str(a), str(z)
        dn = f"{a}-{z}"
        d_ = lambda n, k, y: deger[("TR", n, y, k)]  # noqa: E731
        Q = {y: h[("TOTAL", y)] for y in (a, z)}
        dP = d_("TOTAL", "B1G", z) / Q[z] - d_("TOTAL", "B1G", a) / Q[a]
        for n in NACE:
            hn = {y: h[(n, y)] for y in (a, z)}
            pa, pz = (d_(n, "B1G", y) / hn[y] for y in (a, z))
            ua, uz = (d_(n, "D1", y) / hn[y] for y in (a, z))
            st = durum(turet=True)
            if a != "2015" or z == "2019":
                ekle(f"Sektör — {NACE[n]}: katma değer deflatörü, dönem artışı {dn}", "TR", z, 100 * (pz / pa - 1), "%", st, kay, url, f"{vt}; {n}")
                ekle(f"Sektör — {NACE[n]}: kendi deflatör artışında işgücü payı {dn}", "TR", z, 100 * (uz - ua) / (pz - pa),
                     "% (deflatör artışı)", st, kay, url, f"{vt}; {n}; Δ(D1/hacim)/Δ(B1G/hacim)")
            if n in ("TOTAL",):
                continue
            for ad, fn in (("işgücü ödemesi", lambda y: d_(n, "D1", y)), (DIGER, lambda y: d_(n, "B1G", y) - d_(n, "D1", y))):
                ekle(f"Toplam katma değer fiyatı artışındaki pay {dn}: {NACE[n]}, {ad}", "TR", z, 100 * (fn(z) / Q[z] - fn(a) / Q[a]) / dP,
                     "% (toplam artış)", st, kay, url, f"{vt}; {n}; Δ(bileşen/toplam hacim)/ΔP; İmalat, Sanayi'nin içindedir")
    for n in [k for k in NACE if k != "TOTAL"]:
        for y in map(str, range(2015, 2026)):
            t, v, w = (deger[("TR", z, y, k)] for z, k in (("TOTAL", "B1G"), (n, "B1G"), (n, "D1")))
            for ad, q in (("işgücü ödemesi", w), (DIGER, v - w)):
                ekle(f"Toplam katma değerdeki pay: {NACE[n]}, {ad}", "TR", y, 100 * q / t, "% (toplam katma değer)", durum(turet=True), kay, url, f"{vt}; {n}")
    # a64: harf düzeyi ve net kâr/amortisman
    m = oku("es_a64_tr.json")
    m = m.set_index(["nace_r2", "time", "na_item"]).value.to_dict()
    u64 = ES_SAYFA.format("nama_10_a64")
    for n, ad in NACE64.items():
        for y in map(str, range(2015, 2026)):
            v, w = m[(n, y, "B1G")], m[(n, y, "D1")]
            ekle(f"Sektör — {ad}: gayrisafi katma değer, cari", "TR", y, v, "milyon TRY", durum(), kay, u64, f"nama_10_a64; {n}/B1G")
            ekle(f"Sektör — {ad}: işgücü ödemeleri, cari", "TR", y, w, "milyon TRY", durum(), kay, u64, f"nama_10_a64; {n}/D1")
            ekle(f"Sektör — {ad}: işgücü ödemesinin katma değerdeki payı", "TR", y, 100 * w / v, "% (katma değer)", durum(turet=True), kay, u64,
                 f"nama_10_a64; {n}/D1/B1G")
    g = {(r.bolge, r.time): r.value for r in oku("es_gdp_cari.json").itertuples() if r.na_item == "B1GQ"}
    for y in map(str, range(2015, 2026)):
        for k, ad in (("P51C", "amortisman (sabit sermaye tüketimi)"), ("B2A3N", "net kâr (amortisman düşülmüş işletme artığı ve karma gelir)")):
            ekle(f"GSYH payı: {ad}", "TR", y, 100 * m[("TOTAL", y, k)] / g[("TR", y)], "% (GSYH)", durum(turet=True), kay, u64, f"nama_10_a64; TOTAL/{k}")


def kurumsal():
    """Kurumsal sektör hesapları: şirketler (S11), finans (S12), hanehalkı (S14_S15)."""
    d = oku("es_sektor.json")
    url = ES_SAYFA.format("nasa_10_nf_tr")
    d["bayrak"] = d.flag.map(eb)
    # aynı kalem ödenen ve alınan yönde verilir; katma değer ve artıkta iki yön eşittir, işgücü ödemesinde şirketin ödediği alınır
    yon = d.pivot_table(index=["bolge", "sector", "na_item", "time"], columns="direct", values="value")
    ayni = yon[yon.index.get_level_values("na_item") != "D1"].dropna()
    assert ((ayni.PAID - ayni.RECV).abs() <= 1e-4 * ayni.PAID.abs()).all()
    d = d[d.direct == "PAID"]
    x = d.set_index(["bolge", "sector", "na_item", "time"])
    v, f = x.value.to_dict(), x.bayrak.to_dict()
    sek = {"S1": "Toplam ekonomi", "S11": "Finansal olmayan şirketler", "S12": "Finansal şirketler", "S14_S15": "Hanehalkı"}
    kal = {"B1G": "gayrisafi katma değer", "D1": "ödenen işgücü ödemesi", "B2A3G": "gayrisafi işletme artığı ve karma gelir", "B2G": "gayrisafi işletme artığı",
           "B3G": "gayrisafi karma gelir", "P51C": "amortisman", "B2A3N": "net işletme artığı ve karma gelir"}
    for (b, s, k, y), z in v.items():
        if b == "TR" or (s == "S11" and k in ("B1G", "D1", "B2A3G")) or (s == "S1" and k in ("B3G", "P51C")):
            ekle(f"Kurumsal hesap — {sek[s]}: {kal[k]}, cari", b, y, z, para(b), durum(f[(b, s, k, y)]), es_kaynak(b), url, f"nasa_10_nf_tr; {s}/{k}/PAID")
    cari = oku("es_gdp_cari.json")
    cari["bayrak"] = cari.flag.map(eb)
    c = {(r.bolge, r.time, r.na_item): (r.value, r.bayrak) for r in cari.itertuples()}
    lfs = {(r.bolge, r.time, r.wstatus): (r.value, eb(r.flag)) for r in oku("es_lfs_statu.json").itertuples()}
    for b in sorted({k[0] for k in v}):
        kay = es_kaynak(b)
        for y in map(str, range(2015, 2026)):
            if (b, "S11", "B1G", y) in v and (b, "S11", "D1", y) in v:
                kv, st = v[(b, "S11", "B1G", y)], [f[(b, "S11", k, y)] for k in ("B1G", "D1", "B2A3G")]
                for k, ad in (("B2A3G", "gayrisafi kâr payı"), ("D1", "işgücü payı")):
                    ekle(f"Finansal olmayan şirketler: {ad}", b, y, 100 * v[(b, "S11", k, y)] / kv, "% (şirket katma değeri)", durum(*st, turet=True), kay, url,
                         f"nasa_10_nf_tr; S11 {k}/B1G; esnaf ve çiftçinin karma geliri ile ev sahibi kirası dışarıda")
            g, w, t = (c.get((b, y, k)) for k in ("B1GQ", "D1", "B1G"))
            if (b, "S1", "B3G", y) in v:
                kg = v[(b, "S1", "B3G", y)]
                st = durum(f[(b, "S1", "B3G", y)], g[1], w[1], turet=True)
                ekle("GSYH payı: karma gelir (esnaf, çiftçi, kendi hesabına çalışan)", b, y, 100 * kg / g[0], "% (GSYH)", st, kay, url, "nasa_10_nf_tr S1/B3G ve nama_10_gdp B1GQ")
                ekle("Düzeltilmiş emek payı: karma gelir dışı katma değere göre", b, y, 100 * w[0] / (t[0] - kg), "% (karma gelir dışı katma değer)", st, kay, url,
                     "D1/(B1G - B3G); karma gelir emek ve sermayeye ekonominin kalanı gibi bölünür varsayımı")
            if (b, "S14_S15", "B2G", y) in v and b == "TR":
                ekle("GSYH payı: hanehalkı işletme artığı (ev sahibi izafi kirası dahil)", b, y, 100 * v[(b, "S14_S15", "B2G", y)] / g[0], "% (GSYH)",
                     durum(f[(b, "S14_S15", "B2G", y)], turet=True), kay, url, "nasa_10_nf_tr S14_S15/B2G")
            if (b, "S1", "P51C", y) in v and b != "TR":
                ekle("GSYH payı: amortisman (sabit sermaye tüketimi)", b, y, 100 * v[(b, "S1", "P51C", y)] / g[0], "% (GSYH)",
                     durum(f[(b, "S1", "P51C", y)], g[1], turet=True), kay, url, "nasa_10_nf_tr S1/P51C")
            e, s = lfs.get((b, y, "EMP")), lfs.get((b, y, "SAL"))
            if e and s and w:
                ul = ES_SAYFA.format("lfsa_egaps")
                st = durum(e[1], s[1], turet=True)
                ekle("Ücretlilerin istihdamdaki payı", b, y, 100 * s[0] / e[0], "% (istihdam)", st, kay, ul, "lfsa_egaps; SAL/EMP, 15+")
                ekle("Düzeltilmiş emek payı: ücretli/istihdam oranıyla", b, y, 100 * w[0] / t[0] * e[0] / s[0], "% (katma değer)", durum(e[1], s[1], w[1], turet=True), kay, ul,
                     "D1/B1G × istihdam/ücretli; kendi hesabına çalışana ve ücretsiz aile işçisine ortalama ücret yazılır")
    for r in oku("es_oran_tr.json").itertuples():
        ekle("Finansal olmayan şirketler: gayrisafi kâr payı (Eurostat'ın hazır oranı)", "TR", r.time, r.value, "% (şirket katma değeri)", durum(eb(r.flag)), es_kaynak("TR"),
             ES_SAYFA.format("nasa_10_ki"), "nasa_10_ki; B2G_B3G_RAT_S11; TR'de nasa_10_nf_tr'den hesaplanan orandan farklı (bkz. md)")
    # TR: tarım dışı ve sektör düzeyinde düzeltme
    e = {(r.nace_r2, r.time): (r.value, eb(r.flag)) for r in oku("es_lfs_istihdam_tr.json").itertuples()}
    s = {(r.nace_r2, r.time): (r.value, eb(r.flag)) for r in oku("es_lfs_ucretli_tr.json").itertuples()}
    a = {(r.nace_r2, r.time, r.na_item): r.value for r in oku("es_a10_cari.json").itertuples() if r.bolge == "TR"}
    a64 = {(r.nace_r2, r.time, r.na_item): r.value for r in oku("es_a64_tr.json").itertuples()}
    kay, ul = es_kaynak("TR"), ES_SAYFA.format("lfsa_eegan2")
    ad = {"A": "Tarım", "C": "İmalat", "F": "İnşaat", **{k: NACE64[k] for k in "GHI"}}
    for y in map(str, range(2015, 2026)):
        for n, isim in ad.items():
            z = a if n in ("A", "C", "F") else a64
            (ev, eb_), (sv, sb) = e[(n, y)], s[(n, y)]
            st = durum(eb_, sb, turet=True)
            ekle(f"Sektör — {isim}: ücretlilerin istihdamdaki payı", "TR", y, 100 * sv / ev, "% (istihdam)", st, kay, ul, f"lfsa_eegan2/lfsa_egan2; {n}, 15+")
            ekle(f"Sektör — {isim}: düzeltilmiş emek payı (ücretli/istihdam oranıyla)", "TR", y, 100 * z[(n, y, "D1")] / z[(n, y, "B1G")] * ev / sv, "% (katma değer)", st,
                 kay, ul, f"D1/B1G × istihdam/ücretli; {n}")
        (ev, eb_), (sv, sb), (ea, _), (sa, _) = e[("TOTAL", y)], s[("TOTAL", y)], e[("A", y)], s[("A", y)]
        ga, wa = (a[("TOTAL", y, k)] - a[("A", y, k)] for k in ("B1G", "D1"))
        ekle("Düzeltilmiş emek payı: tarım dışı, ücretli/istihdam oranıyla", "TR", y, 100 * wa / ga * (ev - ea) / (sv - sa), "% (tarım dışı katma değer)", durum(eb_, sb, turet=True),
             kay, ul, "tarım hariç D1/B1G × istihdam/ücretli")
        for k, isim, st in ((ev, "İstihdam (hanehalkı anketi)", durum(eb_)), (sv, "Ücretli çalışan (hanehalkı anketi)", durum(sb))):
            ekle(isim, "TR", y, k, "bin kişi", st, kay, ul, "15+")
    i = pd.read_csv(HAM / "ilo_statu.csv")
    i = i[i.classif1.isin(["STE_AGGREGATE_TOTAL", "STE_AGGREGATE_EES"]) & i.obs_value.notna()].copy()
    i["b"] = i.ref_area.map(ISO)
    od = oecd_oku("oecd_gelir.csv")
    od = {(r.bolge, r.time, r.TRANSACTION): r.value for r in od.itertuples()}
    for (b, y), q in i.groupby(["b", "time"]):
        q = q.set_index("classif1")
        if len(q) == 2:
            bay = [OECD_DURUM.get(z if isinstance(z, str) else "A", str(z)) for z in q.obs_status]
            r_ = q.obs_value["STE_AGGREGATE_EES"] / q.obs_value["STE_AGGREGATE_TOTAL"]
            ekle("Ücretlilerin istihdamdaki payı", b, y, 100 * r_, "% (istihdam)", durum(bay, turet=True), "ILOSTAT", ILO_SAYFA, "EMP_TEMP_SEX_STE_NB_A")
            if (b, str(y), "D1") in od:
                g, w, t = (od[(b, str(y), k)] for k in ("B1GQ", "D1", "D2X3"))
                ekle("Düzeltilmiş emek payı (faktör gelirine göre): ücretli/istihdam oranıyla", b, y, 100 * w / (g - t) / r_, "% (GSYH eksi net vergi)", durum(bay, turet=True),
                     "OECD ve ILOSTAT", ILO_SAYFA, "D1/(B1GQ - D2X3) × istihdam/ücretli; Eurostat satırlarındaki katma değer paydasından farklı")


def ceyrek():
    """Çeyreklik gelir payları: dört çeyrek toplamı. TR ve MX için OECD (TR 2026-Q3 dahil), diğerleri Eurostat."""
    d = oecd_oku("oecd_gelir_ceyrek.csv").rename(columns={"TRANSACTION": "na_item"})
    d["kay"] = d.bolge.map(oecd_kaynak)
    d["url"], d["nt"] = OECD_SAYFA.format(QINC), "DF_QNA_INCOME; arındırılmamış"
    # OECD tablosunda TR'nin 2026 net vergisi yenilenmemiş (Q1, Q2 önceki yayımla aynı, Q3 yok); diğer üç kalem yenilenmiş.
    # Bu çeyreklerde net vergi = GSYH - işgücü ödemesi - işletme artığı. Önceki bütün çeyreklerde özdeşlik tutar.
    t = d[d.bolge == "TR"].pivot(index="time", columns="na_item", values="value")
    art = t.B1GQ - t.D1 - t.B2A3G
    bozuk = list(t.index[~((art - t.D2X3).abs() / t.B1GQ < 1e-5)])
    assert bozuk == ["2026-Q1", "2026-Q2", "2026-Q3"], bozuk
    d = d[~((d.bolge == "TR") & (d.na_item == "D2X3") & d.time.isin(bozuk))]
    d = pd.concat([d, pd.DataFrame([dict(bolge="TR", time=per, na_item="D2X3", value=art[per], bayrak=[], kay=oecd_kaynak("TR"), url=OECD_SAYFA.format(QINC),
                                         nt="B1GQ - D1 - B2A3G olarak hesaplandı; OECD tablosunda bu kalem 2026 için yenilenmemiş") for per in bozuk])])
    e = oku("es_gdp_ceyrek.json")
    e["bayrak"] = e.flag.map(eb)
    eski = e[e.bolge == "TR"].pivot(index="time", columns="na_item", values="value")  # Eurostat'ta TR 2026-Q3 öncesi yayımda kalmış
    e = e[e.bolge != "TR"].assign(kay=lambda t: t.bolge.map(es_kaynak), url=ES_SAYFA.format("namq_10_gdp"), nt="namq_10_gdp; arındırılmamış")
    x = pd.concat([d, e])[["bolge", "time", "na_item", "value", "bayrak", "kay", "url", "nt"]]
    for r in x[x.bolge == "TR"].itertuples():
        ekle(f"Çeyreklik: {AD[r.na_item]}, cari (arındırılmamış)", r.bolge, r.time, r.value, para(r.bolge), durum(r.bayrak, turet="hesaplandı" in r.nt), r.kay, r.url, r.nt)
    V, F = tablo(x, "na_item")
    V = V.dropna()
    meta = x.drop_duplicates("bolge").set_index("bolge")
    q4 = {}
    for b in V.index.get_level_values(0).unique():
        v = V.loc[b]
        for per in v.index:
            i = [f"{t.year}-Q{t.quarter}" for t in pd.period_range(end=pd.Period(per.replace("-", ""), "Q"), periods=4, freq="Q")]
            m = meta.loc[b]
            for k in GELIR[1:]:
                if b == "TR":
                    ekle(f"Çeyreklik GSYH payı: {KISA[k]} (arındırılmamış)", b, per, 100 * v[k][per] / v.B1GQ[per], "% (GSYH)", durum(F.loc[(b, per), k], turet=True), m.kay, m.url, m.nt)
                if all(t in v.index for t in i):
                    ekle(f"GSYH payı, son dört çeyrek: {KISA[k]}", b, per, 100 * v[k][i].sum() / v.B1GQ[i].sum(), "% (GSYH)",
                         durum(*[F.loc[(b, t), k] for t in i], turet=True), m.kay, m.url, m.nt + "; dört çeyrek toplamı")
            if b == "TR" and all(t in v.index for t in i):
                q4[per] = v.loc[i].sum()
    h = pd.read_csv(HAM / "oecd_hacim_ceyrek_tr.csv")
    h = h[(h.PRICE_BASE == "L") & h.OBS_VALUE.notna() & (h.TRANSACTION == "B1GQ")]
    assert not h.TIME_PERIOD.duplicated().any()
    hh = h.set_index("TIME_PERIOD").OBS_VALUE
    m, url = meta.loc["TR"], OECD_SAYFA.format("DSD_NAMAIN1%40DF_QNA_EXPENDITURE_NATIO_CURR")
    st = durum(*[ob(z) for z in h.OBS_STATUS.unique()], turet=True)
    u = {}
    for per, v in q4.items():
        i = [f"{t.year}-Q{t.quarter}" for t in pd.period_range(end=pd.Period(per.replace("-", ""), "Q"), periods=4, freq="Q")]
        if all(t in hh.index for t in i):
            u[per] = v / hh[i].sum()
    for per, v in u.items():
        o = f"{int(per[:4]) - 1}{per[4:]}"
        if o in u:
            dP = v.B1GQ - u[o].B1GQ
            ekle("GSYH deflatörü, son dört çeyrek, yıllık artış", "TR", per, 100 * dP / u[o].B1GQ, "%", st, m.kay, url, "dört çeyrek cari toplam / dört çeyrek hacim toplamı")
            for k in GELIR[1:]:
                ekle(f"GSYH deflatörünün artışına katkı, son dört çeyrek: {KISA[k]}", "TR", per, 100 * (v[k] - u[o][k]) / u[o].B1GQ, "puan", st, m.kay, url, "Δu/P(t-4)")
                ekle(f"GSYH deflatörü artışındaki pay, son dört çeyrek: {KISA[k]}", "TR", per, 100 * (v[k] - u[o][k]) / dP, "% (deflatör artışı)", st, m.kay, url, "Δu/ΔP")
    # Revizyonun etkisi: aynı ölçüler, Eurostat'ta duran önceki yayımın cari tutarlarıyla (hacim güncel yayımdan)
    yeni = V.loc["TR"]
    fark = [t for t in eski.index if abs(eski.B1GQ[t] / yeni.B1GQ[t] - 1) > 1e-7 or abs(eski.B2A3G[t] / yeni.B2A3G[t] - 1) > 1e-7]
    assert fark == ["2026-Q1", "2026-Q2"] and eski.index.max() == "2026-Q2", fark
    for per in fark:
        i = [f"{t.year}-Q{t.quarter}" for t in pd.period_range(end=pd.Period(per.replace("-", ""), "Q"), periods=4, freq="Q")]
        v, o = eski.loc[i].sum(), u[f"{int(per[:4]) - 1}{per[4:]}"]
        w = v / hh[i].sum()
        for k in GELIR[1:]:
            ekle(f"Önceki yayım: GSYH payı, son dört çeyrek: {KISA[k]}", "TR", per, 100 * v[k] / v.B1GQ, "% (GSYH)", "gerçekleşme (revize edildi) (türetilmiş)",
                 es_kaynak("TR"), ES_SAYFA.format("namq_10_gdp"), "namq_10_gdp; 2026-Q3 ile gelen revizyondan önceki tutarlar; dört çeyrek toplamı")
            ekle(f"Önceki yayım: GSYH deflatörü artışındaki pay, son dört çeyrek: {KISA[k]}", "TR", per, 100 * (w[k] - o[k]) / (w.B1GQ - o.B1GQ), "% (deflatör artışı)",
                 "gerçekleşme (revize edildi) (türetilmiş)", es_kaynak("TR") + ", OECD hacim", ES_SAYFA.format("namq_10_gdp"),
                 "Δu/ΔP; cari tutarlar 2026-Q3 ile gelen revizyondan önceki yayım, hacim güncel yayım")


def bilanco():
    d = pd.read_csv(HAM / "tuik_sektor_bilancolari.csv", dtype={"period": str})
    for r in d.itertuples():
        ekle(r.indicator, "TR", r.period, r.value, "milyar TL", "gerçekleşme", "TÜİK-TCMB Sektör Bilançoları", r.source_url, r.note)
    x = d.set_index(["indicator", "period"])
    for ek, yy in (("", range(2020, 2026)), (" (2025 bülteni serisi)", range(2023, 2026))):
        for y in map(str, yy):
            ns, fk = (x.loc[(f"Sektör Bilançoları, tüm sektörler: {k}{ek}", y)] for k in ("Net satışlar", "Faaliyet kârı"))
            ekle(f"Sektör Bilançoları, tüm sektörler: Faaliyet kâr marjı{ek or ' (ilk yayımlar)'}", "TR", y, 100 * fk.value / ns.value, "% (net satış)", "gerçekleşme (türetilmiş)",
                 "TÜİK-TCMB Sektör Bilançoları", fk.source_url, "faaliyet kârı / net satış" + ("; enflasyon düzeltmeli yıl" if y in ("2024", "2025") else ""))


def main():
    if "--isle" not in sys.argv:
        indir()
    gsyh()
    oecd_genis()
    sektor()
    kurumsal()
    ceyrek()
    bilanco()
    df = pd.DataFrame(satir).sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    t = df[df.duplicated(["indicator", "region", "period"], keep=False)]
    assert t.empty, t.head(10).to_string()
    assert not df.isna().any().any() and not (df == "").any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Kâr, ücret ve vergi payı veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source", "region"]).size().to_string())


if __name__ == "__main__":
    main()
