#!/usr/bin/env python3
"""KOBİ'ler ve işletme büyüklüğüne göre verimlilik veri paketi.

Kullanım: python analiz/kobi_veri.py          (indir + işle)
          python analiz/kobi_veri.py --isle   (yalnız veriler/ham/kobi/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-21)
Çıktı: veriler/kobi-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/kobi/

Kaynaklar (hepsi kamuya açık, CC BY 4.0):
  - OECD SDBS, Structural business statistics by size class and economic activity (ISIC Rev. 4)
    akış OECD.SDD.TPS,DSD_SDBSBSC_ISIC4@DF_SDBS_ISIC4 (Türkiye verisi TÜİK Yıllık Sanayi ve Hizmet İstatistikleri)
  - OECD Financing SMEs and Entrepreneurs Scoreboard, akış OECD.CFE.SMEE,DSD_SMEE_FINANCING@DF_SMEE_SCOREBOARD
  - ILOSTAT EMP_TEMP_SEX_ECO_EST_NB_A (işyeri büyüklüğüne göre istihdam, hanehalkı işgücü anketleri)
  - Dünya Bankası WDI API, kaynak 13 (Enterprise Surveys ülke düzeyi göstergeleri)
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
HAM = KOK / "veriler" / "ham" / "kobi"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-21")
CIKTI = KOK / "veriler" / f"kobi-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
TEMA = "KOBİ ve verimlilik"

OECD = "https://sdmx.oecd.org/public/rest/data/"
SDBS_AKIS = "OECD.SDD.TPS,DSD_SDBSBSC_ISIC4@DF_SDBS_ISIC4,"
SMEE_AKIS = "OECD.CFE.SMEE,DSD_SMEE_FINANCING@DF_SMEE_SCOREBOARD,"
SDBS_EXP = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_SDBSBSC_ISIC4%40DF_SDBS_ISIC4&df[ag]=OECD.SDD.TPS"
SMEE_EXP = "https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_SMEE_FINANCING%40DF_SMEE_SCOREBOARD&df[ag]=OECD.CFE.SMEE"
ILO_ID = "EMP_TEMP_SEX_ECO_EST_NB_A"
ILO_URL = "https://rplumber.ilo.org/data/indicator/?id={}&ref_area={}&sex=SEX_T&timefrom=2010&format=.csv"
ILO_SAYFA = "https://ilostat.ilo.org/data/"
WB_URL = "https://api.worldbank.org/v2/country/{}/indicator/{}?source=13&format=json&per_page=20000&date=2005:2026"
WB_SAYFA = "https://www.enterprisesurveys.org/en/data"

ULKE3 = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "DEU": "DE", "ITA": "IT", "ESP": "ES", "MEX": "MX"}
PARA = {"TUR": "TRY", "POL": "PLN", "ROU": "RON", "HUN": "HUF", "DEU": "EUR", "ITA": "EUR", "ESP": "EUR", "MEX": "MXN"}
SDBS_ULKE = ["TUR", "POL", "ROU", "HUN", "DEU", "ITA", "ESP"]  # SDBS'de MEX ve OECD toplamı yok
SDBS_OLCU = ["ENTR", "EMPN", "VAFC"]
FAALIYET = {
    "BTNXK": "İş ekonomisi (B-N, finans hariç)",
    "BTSXK": "Sanayi, inşaat ve hizmetler (B-S, finans hariç)",
    "BTE": "Sanayi (B-E)",
    "C": "İmalat (C)",
    "F": "İnşaat (F)",
    "G": "Toptan ve perakende ticaret (G)",
    "H": "Ulaştırma ve depolama (H)",
    "I": "Konaklama ve yiyecek hizmetleri (I)",
    "J": "Bilgi ve iletişim (J)",
    "M": "Mesleki, bilimsel ve teknik faaliyetler (M)",
    "N": "İdari ve destek hizmetleri (N)",
    "GTNXK": "İş ekonomisi hizmetleri (G-N, finans hariç)",
}
CEKIRDEK = {"BTNXK", "BTSXK", "C"}  # tüm göstergeler bu faaliyetler için üretilir
SEKTOR_BASLANGIC = 2018
BUYUKLUK = {
    "_T": "tüm büyüklükler", "S1T9": "1-9 çalışan", "S10T19": "10-19 çalışan", "S20T49": "20-49 çalışan",
    "S10T49": "10-49 çalışan", "S50T249": "50-249 çalışan", "S_GE250": "250+ çalışan", "S1T249": "KOBİ (1-249 çalışan)",
}
DURUM = {"A": "gerçekleşme", "B": "gerçekleşme (seri kırılması)", "E": "tahmin", "I": "kurum tahmini (atfedilmiş)",
         "P": "geçici", "U": "düşük güvenilirlik"}
EKSIK = {"Q", "M", "L", "O", "H"}
SDBS_URL = (OECD + SDBS_AKIS + "/A." + "+".join(SDBS_ULKE) + "." + "+".join(SDBS_OLCU) + "." + "+".join(FAALIYET)
            + "." + "+".join(BUYUKLUK) + ".?startPeriod=2015&format=csv")
SMEE_ULKE = ["TUR", "MEX", "POL", "HUN", "DEU", "ITA", "ESP"]  # Romanya Scoreboard'da yok
SMEE_URL = OECD + SMEE_AKIS + "/" + "+".join(SMEE_ULKE) + "......?startPeriod=2012&format=csv"
SMEE_OLCU = {
    "LOAN": "İşletme kredilerinde KOBİ payı", "NPL": "Takipteki krediler", "LOAN_ST": "KOBİ kredilerinde kısa vade payı",
    "INTEREST_RATE": "Kredi faizi", "INTEREST_RATE_SPREAD": "Faiz farkı (KOBİ - büyük işletme)",
    "LOAN_COLLATERAL": "Teminat istenen KOBİ kredileri", "LOAN_REJECTION": "KOBİ kredi başvurusu ret oranı",
    "LOAN_APPLICATIONS": "Kredi başvurusu yapan KOBİ'ler", "LOAN_UTILISATION": "Kredi kullanım oranı",
    "PAYMENT_DELAYS": "İşletmeler arası ödeme gecikmesi", "BANKRUPTCIES": "İflaslar",
}
SMEE_BIRIM = {"PT_LOAN_OUT": "% (toplam işletme kredisi stoku)", "PT_LOAN_NEW": "% (yeni işletme kredileri)",
              "PT_LOAN_SME": "% (KOBİ kredileri)", "PT_LOAN_REQ": "% (kredi başvuruları)", "PT_ENT": "% (işletmeler)",
              "PA": "% (yıllık)", "PD": "yüzde puan", "D": "gün", "GR": "% (yıllık değişim)"}
BOY_SMEE = {"SME": "KOBİ", "LRG": "büyük işletme", "T": "tüm işletmeler"}
ISLEM = {"OUTSTANDING": "stok", "NEW": "yeni", "_Z": ""}
ILO_ULKE = ["TUR", "MEX", "POL", "ROU", "HUN", "DEU", "ITA", "ESP"]
ILO_EST = {"EST_AGGREGATE_TOTAL": "toplam", "EST_AGGREGATE_S1-4": "1-4 kişi", "EST_AGGREGATE_S5-49": "5-49 kişi",
           "EST_AGGREGATE_SGE50": "50+ kişi"}
ILO_ECO = {"ECO_SECTOR_TOTAL": "tüm sektörler", "ECO_SECTOR_NAG": "tarım dışı"}
WB_ULKE = ["TUR", "MEX", "POL", "ROU", "HUN", "DEU", "ITA", "ESP"]
WB_GOSTERGE = {
    "IC.FRM.FIN.FIN14": ("Banka kredisi/kredi limiti olan firmalar", "% (firmalar)"),
    "IC.FRM.FIN.FIN16": ("Finansmana erişimi önemli engel gören firmalar", "% (firmalar)"),
    "IC.FRM.FIN.FIN21": ("Son kredi başvurusu reddedilen firmalar", "% (firmalar)"),
    "IC.FRM.FIN.FIN10": ("Kredi için istenen teminat", "% (kredi tutarı)"),
    "IC.FRM.OBS.OBST1": ("Finansmana erişimi en büyük engel seçen firmalar", "% (firmalar)"),
    "IC.FRM.INNOV.T1": ("Uluslararası kalite sertifikası olan firmalar", "% (firmalar)"),
    "IC.FRM.INNOV.T2": ("Mali tabloları dış denetimden geçen firmalar", "% (firmalar)"),
    "IC.FRM.INNOV.T3": ("Kapasite kullanımı", "%"),
    "IC.FRM.INNOV.T5": ("Kendi web sitesi olan firmalar", "% (firmalar)"),
    "IC.FRM.INNOV.T7": ("Yeni ürün/hizmet sunan firmalar", "% (firmalar)"),
    "IC.FRM.INNOV.T10": ("Ar-Ge harcaması yapan firmalar", "% (firmalar)"),
    "IC.FRM.TRD.TR16": ("Doğrudan ihracat yapan firmalar (satışların en az %10'u)", "% (firmalar)"),
    "IC.FRM.WRKF.WK1": ("Resmi eğitim veren firmalar", "% (firmalar)"),
    "IC.FRM.WRKF.WK14": ("Ortalama çalışan sayısı (anket firmaları)", "kişi"),
    "IC.FRM.INFOR.INFOR1": ("Kayıtdışı firmalarla rekabet eden firmalar", "% (firmalar)"),
    "IC.FRM.INFOR.INFOR2": ("Kayıtdışı rakip uygulamalarını önemli engel gören firmalar", "% (firmalar)"),
    "IC.FRM.PROD.GROW.PEFT3": ("Reel yıllık emek verimliliği büyümesi", "% (yıllık)"),
    "IC.FRM.SLS.GROW.PEFT1": ("Reel yıllık satış büyümesi", "% (yıllık)"),
    "IC.FRM.EMP.GROW.PEFT2": ("Yıllık istihdam büyümesi", "% (yıllık)"),
}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:120]} ({e})", file=sys.stderr)
            time.sleep(5 * (i + 1))
    return None


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    isler = [
        ("oecd_sdbs.csv", SDBS_URL, True),
        ("oecd_smee.csv", SMEE_URL, True),
        ("ilostat_est.csv", ILO_URL.format(ILO_ID, "+".join(ILO_ULKE)), False),
        ("wb_es.json", WB_URL.format(";".join(WB_ULKE), ";".join(WB_GOSTERGE)), False),
    ]
    for ad, url, oecd in isler:
        b = getir(url)
        if b:
            (HAM / ad).write_bytes(b)
            print("indirildi", ad, len(b))
        else:
            print("ALINAMADI", ad, file=sys.stderr)
        if oecd:
            time.sleep(3)  # OECD hız sınırı
    (HAM / "KAYNAKLAR.txt").write_text(
        time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime())
        + "\n".join(f"{ad}: {url}" for ad, url, _ in isler) + "\n", encoding="utf-8")


satir = []


def ekle(ind, ulke3, per, val, unit, status, source, url, note):
    satir.append(dict(indicator=ind, region=ULKE3[ulke3], period=str(per), value=round(float(val), 4), unit=unit,
                      status=status, source=source, source_url=url, note=note, tema=TEMA))


def isle_sdbs():
    d = pd.read_csv(HAM / "oecd_sdbs.csv", encoding="utf-8")
    # Q/M/L/O/H = eksik veya gizli (OECD 0 yer tutucu koyuyor): at
    d = d[d["OBS_VALUE"].notna() & ~d["OBS_STATUS"].isin(EKSIK)].copy()
    d["UNIT_MULT"] = d["UNIT_MULT"].fillna(0).astype(int)
    d["OBS_STATUS"] = d["OBS_STATUS"].fillna("A")
    # katma değeri milyon ulusal para birimine çevir
    v = d["MEASURE"] == "VAFC"
    d.loc[v, "OBS_VALUE"] = d.loc[v, "OBS_VALUE"] * 10.0 ** (d.loc[v, "UNIT_MULT"] - 6)
    src = "OECD SDBS (TR verisi TÜİK)"
    key = ["REF_AREA", "ACTIVITY", "SIZE_CLASS", "TIME_PERIOD"]
    tab = d.pivot_table(index=key, columns="MEASURE", values="OBS_VALUE", aggfunc="first")
    st = d.pivot_table(index=key, columns="MEASURE", values="OBS_STATUS", aggfunc="first")
    ad = {"ENTR": ("İşletme sayısı", "adet"), "EMPN": ("İstihdam (çalışan kişi)", "kişi"),
          "VAFC": ("Faktör maliyetiyle katma değer", "milyon {para}")}

    def durum(kodlar, turet=False):
        kodlar = [k for k in kodlar if isinstance(k, str)]
        kotu = [k for k in kodlar if k != "A"]
        s = DURUM.get(kotu[0], kotu[0]) if kotu else "gerçekleşme"
        return s + (" (türetilmiş)" if turet else "")

    for (geo, act, sz, yil), r in tab.iterrows():
        tam = act in CEKIRDEK  # diğer sektörlerde yalnız istihdam payı + görece verimlilik, 2018+
        if not tam and int(yil) < SEKTOR_BASLANGIC:
            continue
        etk = f"{FAALIYET[act]} — {BUYUKLUK[sz]}"
        s = st.loc[(geo, act, sz, yil)]
        not_ = f"OECD SDBS {act}/{sz}"
        for m, (isim, birim) in (ad.items() if tam else []):
            if pd.notna(r.get(m)):
                ekle(f"{isim}: {etk}", geo, yil, r[m], birim.format(para=PARA[geo]), durum([s.get(m)]), src, SDBS_EXP,
                     not_ + f"; ölçü {m}")
        # türetilmiş: ortalama büyüklük, kişi başı katma değer
        if tam and pd.notna(r.get("ENTR")) and pd.notna(r.get("EMPN")) and r["ENTR"] > 0:
            ekle(f"Ortalama işletme büyüklüğü: {etk}", geo, yil, r["EMPN"] / r["ENTR"], "kişi/işletme",
                 durum([s.get("ENTR"), s.get("EMPN")], True), src, SDBS_EXP, not_ + "; EMPN/ENTR")
        if tam and pd.notna(r.get("VAFC")) and pd.notna(r.get("EMPN")) and r["EMPN"] > 0:
            ekle(f"Çalışan başına katma değer: {etk}", geo, yil, r["VAFC"] * 1000 / r["EMPN"], f"bin {PARA[geo]}/kişi",
                 durum([s.get("VAFC"), s.get("EMPN")], True), src, SDBS_EXP, not_ + "; VAFC/EMPN, cari fiyat")
        # paylar ve görece verimlilik
        if sz == "_T":
            continue
        try:
            t = tab.loc[(geo, act, "_T", yil)]
            ts = st.loc[(geo, act, "_T", yil)]
        except KeyError:
            t = None
        if t is not None:
            for m, isim in (("ENTR", "İşletme sayısında pay"), ("EMPN", "İstihdamda pay"), ("VAFC", "Katma değerde pay")):
                if (tam or m == "EMPN") and pd.notna(r.get(m)) and pd.notna(t.get(m)) and t[m] > 0:
                    ekle(f"{isim}: {etk}", geo, yil, 100 * r[m] / t[m], "% (sektör toplamı)",
                         durum([s.get(m), ts.get(m)], True), src, SDBS_EXP, not_ + f"; {m} büyüklük sınıfı / toplam")
        if sz != "S_GE250":
            try:
                b = tab.loc[(geo, act, "S_GE250", yil)]
                bs = st.loc[(geo, act, "S_GE250", yil)]
            except KeyError:
                continue
            if all(pd.notna(x) for x in (r.get("VAFC"), r.get("EMPN"), b.get("VAFC"), b.get("EMPN"))) \
                    and r["EMPN"] > 0 and b["EMPN"] > 0 and b["VAFC"] > 0:
                ekle(f"Görece emek verimliliği (250+ = 100): {etk}", geo, yil,
                     100 * (r["VAFC"] / r["EMPN"]) / (b["VAFC"] / b["EMPN"]), "endeks (250+ çalışan = 100)",
                     durum([s.get("VAFC"), s.get("EMPN"), bs.get("VAFC"), bs.get("EMPN")], True), src, SDBS_EXP,
                     not_ + "; çalışan başına katma değer / 250+ sınıfının çalışan başına katma değeri")


def isle_smee():
    d = pd.read_csv(HAM / "oecd_smee.csv", encoding="utf-8")
    d = d[d["OBS_VALUE"].notna() & ~d["OBS_STATUS"].isin(EKSIK) & d["UNIT_MEASURE"].isin(SMEE_BIRIM) & d["MEASURE"].isin(SMEE_OLCU)]
    for _, r in d.iterrows():
        if r["MEASURE"] == "BANKRUPTCIES" and r["UNIT_MEASURE"] != "GR":
            continue
        islem = ISLEM.get(r["TRANSACTION_TYPE"], "")
        ind = f"KOBİ finansmanı: {SMEE_OLCU[r['MEASURE']]} ({BOY_SMEE.get(r['ENTR_SIZE'], r['ENTR_SIZE'])}" \
              + (f", {islem}" if islem else "") + ")"
        ekle(ind, r["REF_AREA"], int(r["TIME_PERIOD"]), r["OBS_VALUE"], SMEE_BIRIM[r["UNIT_MEASURE"]],
             DURUM.get(r.get("OBS_STATUS") if isinstance(r.get("OBS_STATUS"), str) else "A", "gerçekleşme"),
             "OECD Financing SMEs and Entrepreneurs Scoreboard", SMEE_EXP,
             f"OECD SMEE {r['MEASURE']}/{r['ENTR_SIZE']}/{r['TRANSACTION_TYPE']}/{r['UNIT_MEASURE']}; ülke tanımları farklı olabilir")


def kirilma(r):
    # TR serisinde 2020->2021 arasında 50+ sınıfı yarıya, 5-49 sınıfı iki katına çıkıyor (HİA 2021 yenilemesi); kaynakta bayrak yok
    if r["ref_area"] == "TUR":
        return "; DİKKAT: 2020-2021 arasında belirgin seri kırılması (kaynakta bayrak yok), dönemler arası karşılaştırmayın"
    return ""


def isle_ilo():
    d = pd.read_csv(HAM / "ilostat_est.csv", encoding="utf-8")
    d = d[d["classif1"].isin(ILO_ECO) & d["classif2"].isin(ILO_EST) & d["obs_value"].notna()]
    for _, r in d.iterrows():
        u = isinstance(r["obs_status"], str) and r["obs_status"] == "U"
        ekle(f"İşyeri büyüklüğüne göre istihdam ({ILO_ECO[r['classif1']]}): {ILO_EST[r['classif2']]}", r["ref_area"],
             int(r["time"]), r["obs_value"], "bin kişi", "düşük güvenilirlik" if u else "gerçekleşme", "ILOSTAT",
             ILO_SAYFA, f"ILOSTAT {ILO_ID}; kaynak {r['source']} (hanehalkı işgücü anketi; kayıtdışı ve tarım dahil)"
             + kirilma(r))
    tot = d[d["classif2"] == "EST_AGGREGATE_TOTAL"].set_index(["ref_area", "classif1", "time"])["obs_value"]
    for _, r in d[d["classif2"] != "EST_AGGREGATE_TOTAL"].iterrows():
        k = (r["ref_area"], r["classif1"], r["time"])
        if k in tot.index and tot[k] > 0:
            ekle(f"İşyeri büyüklüğüne göre istihdam payı ({ILO_ECO[r['classif1']]}): {ILO_EST[r['classif2']]}",
                 r["ref_area"], int(r["time"]), 100 * r["obs_value"] / tot[k], "% (toplam istihdam)",
                 "gerçekleşme (türetilmiş)", "ILOSTAT", ILO_SAYFA,
                 f"ILOSTAT {ILO_ID}; sınıf / toplam (bilinmeyen büyüklük dahil toplam)" + kirilma(r))


def isle_wb():
    j = json.loads((HAM / "wb_es.json").read_text(encoding="utf-8"))
    for x in j[1] or []:
        if x["value"] is None or x["indicator"]["id"] not in WB_GOSTERGE:
            continue
        isim, birim = WB_GOSTERGE[x["indicator"]["id"]]
        ekle(f"İşletme anketi: {isim}", x["countryiso3code"], x["date"], x["value"], birim, "gerçekleşme",
             "Dünya Bankası Enterprise Surveys (WDI kaynak 13)", WB_SAYFA,
             f"WB {x['indicator']['id']}; tüm firmalar (büyüklük kırılımı yok); örneklem: 5+ çalışanlı kayıtlı özel firmalar")


def main():
    if "--isle" not in sys.argv:
        indir()
    isle_sdbs()
    isle_smee()
    isle_ilo()
    isle_wb()
    df = pd.DataFrame(satir)
    df = df.sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    assert tekrar == 0, f"{tekrar} tekrar satır"
    assert not df.isna().any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "KOBİ'ler ve işletme büyüklüğüne göre verimlilik veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source", "region"]).size())


if __name__ == "__main__":
    main()
