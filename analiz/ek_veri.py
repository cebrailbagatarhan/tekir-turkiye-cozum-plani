#!/usr/bin/env python3
"""Ek veri paketi (13 Aralık 2026): bölgesel, aylık öncü göstergeler, OECD ve Dünya Bankası ekleri.

Çıktı: veriler/ekonomi-ek-2026-12-13.csv / .json  (şema: ekonomi-genis ile aynı, `tema` dahil)
Ham dosyalar: veriler/ham/ek/
Kullanım: python3 analiz/ek_veri.py   (indirme + işleme; yalnız işleme için: --isle)

Kaynaklar yalnızca kamuya açık ve yeniden yayımlanabilir API'ler:
  Eurostat (bölgesel ve kısa vadeli istatistikler; TR verisi TÜİK), OECD SDMX, Dünya Bankası WDI.
"""
import csv
import io
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "ek"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-13")  # yeni paket: VERI_TARIHI=YYYY-AA-GG
CIKTI = KOK / "veriler" / f"ekonomi-ek-{TARIH}"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ES_API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
ES_VIEW = "https://ec.europa.eu/eurostat/databrowser/view/{}/default/table"

NUTS2_TR = ["TR10", "TR21", "TR22", "TR31", "TR32", "TR33", "TR41", "TR42", "TR51", "TR52", "TR61", "TR62", "TR63",
            "TR71", "TR72", "TR81", "TR82", "TR83", "TR90", "TRA1", "TRA2", "TRB1", "TRB2", "TRC1", "TRC2", "TRC3"]
GEO_Q = "&".join(f"geo={g}" for g in NUTS2_TR + ["TR", "EU27_2020"])

EUROSTAT = {
    # ad: (tablo, sorgu)
    "bolge_gsyh": ("nama_10r_2gdp", f"{GEO_Q}&unit=PPS_HAB_EU27_2020&unit=EUR_HAB&sinceTimePeriod=2014"),
    "bolge_issizlik": ("lfst_r_lfu3rt", f"{GEO_Q}&age=Y15-74&sex=T&sex=F&isced11=TOTAL&sinceTimePeriod=2015"),
    "bolge_istihdam": ("lfst_r_lfe2emprt", f"{GEO_Q}&age=Y20-64&sex=T&sex=F&sinceTimePeriod=2015"),
    "bolge_nufus": ("demo_r_d2jan", f"{GEO_Q}&sex=T&age=TOTAL&sinceTimePeriod=2015"),
    "sanayi_uretimi": ("sts_inpr_m", "geo=TR&geo=EU27_2020&indic_bt=PRD&s_adj=CA&unit=PCH_SM&nace_r2=B-D&nace_r2=C&nace_r2=MIG_CAG&nace_r2=MIG_COG&nace_r2=MIG_ING&sinceTimePeriod=2022-01"),
    "perakende": ("sts_trtu_m", "geo=TR&geo=EU27_2020&indic_bt=VOL_SLS&nace_r2=G47&s_adj=CA&unit=PCH_SM&sinceTimePeriod=2022-01"),
    "insaat": ("sts_copr_m", "geo=TR&indic_bt=PRD&nace_r2=F&s_adj=CA&unit=PCH_SM&sinceTimePeriod=2022-01"),
    "guven": ("ei_bssi_m_r2", "geo=TR&geo=EU27_2020&s_adj=SA&sinceTimePeriod=2022-01"),
    "turizm": ("tour_occ_nim", "geo=TR&nace_r2=I551-I553&unit=NR&sinceTimePeriod=2019-01"),
    # İkinci tur (13 Aralık akşam)
    "asgari_ucret": ("earn_mw_cur", "geo=TR&geo=PL&geo=RO&geo=HU&geo=BG&geo=ES&geo=PT&geo=DE&currency=PPS&currency=EUR&sinceTimePeriod=2018-S1"),
    "egitim_duzey": ("edat_lfse_03", "geo=TR&geo=EU27_2020&sex=T&sex=F&age=Y25-34&age=Y25-64&isced11=ED0-2&isced11=ED5-8&sinceTimePeriod=2014"),
    "erken_terk": ("edat_lfse_14", "geo=TR&geo=EU27_2020&sex=T&sex=F&sex=M&wstatus=POP&sinceTimePeriod=2014"),
    "yasam_beklentisi": ("demo_mlexpec", "geo=TR&geo=EU27_2020&sex=T&sex=M&sex=F&age=Y_LT1&sinceTimePeriod=2014"),
    "enerji_yakit": ("nrg_ind_id", "geo=TR&geo=EU27_2020&siec=TOTAL&siec=C0000X0350-0370&siec=O4000XBIO&siec=G3000&sinceTimePeriod=2014"),
    # Üçüncü tur (13 Aralık gece)
    "silc_arope": ("ilc_peps01n", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&unit=PC&age=TOTAL&age=Y_LT18&sex=T&sinceTimePeriod=2015"),
    "silc_yoksunluk": ("ilc_mdsd11", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&unit=PC&age=TOTAL&age=Y_LT18&sex=T&sinceTimePeriod=2015"),
    "silc_konut_yuk": ("ilc_lvho07a", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&age=TOTAL&sex=T&rskpovth=TOTAL&rskpovth=B_60&sinceTimePeriod=2015"),
    "silc_kalabalik": ("ilc_lvho05a", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&age=TOTAL&sex=T&rskpovth=TOTAL&sinceTimePeriod=2015"),
    "silc_s80s20": ("ilc_di11", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&age=TOTAL&sex=T&sinceTimePeriod=2015"),
    "elektrik_fiyat": ("nrg_pc_204", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&nrg_cons=KWH2500-4999&tax=I_TAX&currency=EUR&currency=PPS&currency=NAC&sinceTimePeriod=2019-S1"),
    "gaz_fiyat": ("nrg_pc_202", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&nrg_cons=GJ20-199&unit=KWH&tax=I_TAX&currency=EUR&currency=PPS&currency=NAC&sinceTimePeriod=2019-S1"),
    "ucret_farki": ("earn_gr_gpgr2", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&nace_r2=B-S_X_O&sinceTimePeriod=2014"),
    "internet": ("isoc_ci_ifp_iu", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&indic_is=I_ILT12&unit=PC_IND&ind_type=IND_TOTAL&ind_type=F_Y16_74&ind_type=Y65_74&sinceTimePeriod=2015"),
    "eticaret": ("isoc_ec_ib20", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&indic_is=I_BLT12&unit=PC_IND&ind_type=IND_TOTAL&sinceTimePeriod=2015"),
    "arastirmaci": ("rd_p_persocc", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&prof_pos=RSE&sectperf=TOTAL&sectperf=BES&sex=T&sex=F&unit=FTE&unit=HC&sinceTimePeriod=2014"),
    "saglik_personel": ("hlth_rs_prs2", "geo=TR&geo=EU27_2020&geo=PL&geo=RO&geo=BG&geo=HU&med_spec=PHYS&med_spec=NRS&unit=P_HTHAB&sinceTimePeriod=2014"),
    "ab_ticaret": ("ext_st_eu27_2020sitc", "geo=EU27_2020&partner=TR&stk_flow=IMP&stk_flow=EXP&indic_et=TRD_VAL&sitc06=TOTAL&sitc06=SITC0_1&sitc06=SITC2_4&sitc06=SITC3&sitc06=SITC5&sitc06=SITC6_8&sitc06=SITC7&sinceTimePeriod=2023-01"),
}

BIS = {
    "bis_reer": ("WS_EER", "M.R.B.TR", "Reel efektif döviz kuru (BIS, geniş sepet)", "endeks (2020=100)", "fiyatlar"),
    "bis_konut": ("WS_SPP", "Q.TR.R.628", "Reel konut fiyat endeksi (BIS)", "endeks (2010=100)", "konut"),
    "bis_dsr": ("WS_DSR", "Q.TR.P", "Özel finans dışı sektör borç servis oranı (BIS)", "% gelir", "finans"),
    "bis_kredi": ("WS_CREDIT_GAP", "Q.TR.P.A.A+B+C", "Özel sektöre kredi, GSYH % (BIS)", "% GSYH", "finans"),
}

OECD = {
    "oecd_cli": "https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI,/TUR.M.LI+BCICP+CCICP...AA.IX..?startPeriod=2018-01&format=csvfilewithlabels",
    "oecd_eo": "https://sdmx.oecd.org/public/rest/data/OECD.ECO.MAD,DSD_EO@DF_EO,/TUR.GAP+GDPVTR_ANNPCT+PCORE_YTYPCT+CBGDPR+NLGQ+IRCB+IRL+CPV_ANNPCT+ITV_ANNPCT+XGSV_ANNPCT+MGSV_ANNPCT+XPERF_ANNPCT+LFPR1574+ET_ANNPCT+UNR+CPI_YTYPCT+GDPV_ANNPCT.A?startPeriod=2019&format=csvfilewithlabels",
}

WB = {
    "SI.POV.UMIC": ("Günlük 8,30 $ (2021 SAGP) altında yaşayan nüfus", "%", "gelir dağılımı"),
    "SI.POV.LMIC": ("Günlük 4,20 $ (2021 SAGP) altında yaşayan nüfus", "%", "gelir dağılımı"),
    "SL.GDP.PCAP.EM.KD": ("Çalışan başına GSYH, 2021 SAGP $", "uluslararası $ (2021)", "üretim yapısı"),
    "EN.GHG.CO2.PC.CE.AR5": ("Kişi başı CO2 emisyonu (LULUCF hariç)", "ton CO2e", "enerji"),
    "EG.ELC.RNEW.ZS": ("Yenilenebilir elektrik üretim payı", "%", "enerji"),
    "LP.LPI.OVRL.XQ": ("Lojistik performans endeksi (1–5)", "endeks", "dış denge"),
    "SE.XPD.TOTL.GD.ZS": ("Kamu eğitim harcaması, GSYH %", "%", "teknoloji ve beceri"),
    "SH.XPD.CHEX.GD.ZS": ("Cari sağlık harcaması, GSYH %", "%", "kamu maliyesi"),
    "SL.EMP.SELF.ZS": ("Kendi hesabına çalışan ve işveren payı (istihdam %)", "%", "işgücü"),
    "SL.TLF.TOTL.IN": ("İşgücü, toplam (ILO modellenmiş)", "kişi", "işgücü"),
}
WB_EK = {
    "GOV_WGI_GE.EST": ("Yönetişim: hükümet etkinliği (WGI tahmini, −2,5…+2,5)", "endeks", "yönetişim"),
    "GOV_WGI_RL.EST": ("Yönetişim: hukukun üstünlüğü (WGI tahmini)", "endeks", "yönetişim"),
    "GOV_WGI_CC.EST": ("Yönetişim: yolsuzluğun kontrolü (WGI tahmini)", "endeks", "yönetişim"),
    "GOV_WGI_RQ.EST": ("Yönetişim: düzenleyici kalite (WGI tahmini)", "endeks", "yönetişim"),
    "GOV_WGI_VA.EST": ("Yönetişim: katılım ve hesap verebilirlik (WGI tahmini)", "endeks", "yönetişim"),
    "GOV_WGI_PV.EST": ("Yönetişim: siyasi istikrar ve şiddetin yokluğu (WGI tahmini)", "endeks", "yönetişim"),
}
WB_TARIM = {
    "AG.YLD.CREL.KG": ("Tahıl verimi", "kg/hektar", "tarım"),
    "NV.AGR.EMPL.KD": ("Tarımda çalışan başına katma değer, 2015 sabit $", "ABD doları (2015)", "tarım"),
    "SL.AGR.EMPL.ZS": ("Tarım istihdamının toplam istihdamdaki payı (ILO modellenmiş)", "%", "tarım"),
    "AG.LND.IRIG.AG.ZS": ("Sulanan tarım alanı, tarım alanı %", "%", "tarım"),
    "AG.PRD.FOOD.XD": ("Gıda üretim endeksi", "endeks (2014-2016=100)", "tarım"),
}
WB.update(WB_TARIM)
ULKELER = ["TUR", "POL", "ROU", "HUN", "MEX", "BRA", "ZAF", "IDN"]
ISO3_2 = {"TUR": "TR", "POL": "PL", "MEX": "MX", "BRA": "BR", "ROU": "RO", "ZAF": "ZA", "IDN": "ID", "HUN": "HU"}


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
    for ad, url in OECD.items():
        v = getir(url)
        if v:
            (HAM / f"{ad}.csv").write_bytes(v)
            print("OECD", ad, len(v))
    for ad, (akis, anahtar, *_ ) in BIS.items():
        v = getir(f"https://stats.bis.org/api/v2/data/dataflow/BIS/{akis}/1.0/{anahtar}?startPeriod=2005&format=csv")
        if v and v.startswith(b"FREQ"):
            (HAM / f"{ad}.csv").write_bytes(v)
            print("BIS", ad, len(v))
    for kod in WB_EK:
        v = getir(f"https://api.worldbank.org/v2/country/{';'.join(ULKELER)}/indicator/{kod}?source=3&format=json&per_page=2000&date=1996:2026")
        if v:
            (HAM / f"wb_{kod}.json").write_bytes(v)
            print("WB-WGI", kod, len(v))
    for kod in WB:
        url = f"https://api.worldbank.org/v2/country/{';'.join(ULKELER)}/indicator/{kod}?format=json&per_page=2000&date=2000:2026"
        v = getir(url)
        if v:
            (HAM / f"wb_{kod}.json").write_bytes(v)
            print("WB", kod, len(v))


satirlar = []


def ekle(indicator, region, period, value, unit, status, source, url, note, tema):
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return
    satirlar.append(dict(indicator=indicator, region=region, period=str(period), value=round(float(value), 4), unit=unit,
                         status=status, source=source, source_url=url, note=note, tema=tema))


def jsonstat(f):
    d = json.loads(f.read_text(encoding="utf-8"))
    ids, size = d["id"], d["size"]
    kat = [{v: k for k, v in d["dimension"][i]["category"]["index"].items()} for i in ids]
    lab = [d["dimension"][i]["category"].get("label", {}) for i in ids]
    out = []
    for flat, v in d["value"].items():
        flat = int(flat)
        idx = []
        for s in reversed(size):
            idx.append(flat % s)
            flat //= s
        idx = list(reversed(idx))
        rec = {ids[j]: kat[j][idx[j]] for j in range(len(ids))}
        rec["_lab"] = {ids[j]: lab[j].get(kat[j][idx[j]], "") for j in range(len(ids))}
        rec["value"] = v
        out.append(rec)
    return out, d.get("updated", "")[:10]


def bolge(rec):
    g = rec["geo"]
    if g == "EU27_2020":
        return "AB-27"
    if g == "TR":
        return "TR"
    return f"{g} {rec['_lab']['geo']}"


def isle():
    src = "Eurostat (TR verisi TÜİK)"
    f = HAM / "bolge_gsyh.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ad, birim = {"PPS_HAB_EU27_2020": ("Kişi başı GSYH, SAGP, AB-27=100", "endeks (AB-27=100)"),
                         "EUR_HAB": ("Kişi başı GSYH, cari avro", "avro")}[r["unit"]]
            ekle(ad, bolge(r), r["time"], r["value"], birim, "gerçekleşme", src, ES_VIEW.format("nama_10r_2gdp"),
                 f"NUTS2; güncelleme {upd}", "bölgesel")
    for ad_, tablo, gosterge, yas in [("bolge_issizlik", "lfst_r_lfu3rt", "İşsizlik oranı", "15-74"),
                                     ("bolge_istihdam", "lfst_r_lfe2emprt", "İstihdam oranı", "20-64")]:
        f = HAM / f"{ad_}.json"
        if f.exists():
            recs, upd = jsonstat(f)
            for r in recs:
                cins = {"T": "toplam", "F": "kadın"}[r["sex"]]
                ekle(f"{gosterge}, {cins}, {yas}", bolge(r), r["time"], r["value"], "%", "gerçekleşme", src,
                     ES_VIEW.format(tablo), f"NUTS2; HİA; güncelleme {upd}", "bölgesel")
    f = HAM / "bolge_nufus.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Nüfus, 1 Ocak", bolge(r), r["time"], r["value"], "kişi", "gerçekleşme", src,
                 ES_VIEW.format("demo_r_d2jan"), f"NUTS2; ADNKS; güncelleme {upd}", "bölgesel")

    ad_map = {"B-D": "sanayi (B-D)", "C": "imalat", "MIG_CAG": "sermaye malı", "MIG_COG": "tüketim malı", "MIG_ING": "ara malı"}
    for ad_, tablo, kisa in [("sanayi_uretimi", "sts_inpr_m", "Sanayi üretimi"), ("insaat", "sts_copr_m", "İnşaat üretimi")]:
        f = HAM / f"{ad_}.json"
        if f.exists():
            recs, upd = jsonstat(f)
            for r in recs:
                alt = ad_map.get(r["nace_r2"], "inşaat (F)")
                ekle(f"{kisa}, yıllık değişim, {alt}", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], "%",
                     "gerçekleşme", src, ES_VIEW.format(tablo),
                     f"Hacim; {'mevsim ve takvim' if r['s_adj'] == 'SCA' else 'takvim'} etkisinden arındırılmış endeksin yıllık değişimi; güncelleme {upd}",
                     "kısa vadeli göstergeler")
    f = HAM / "perakende.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Perakende satış hacmi, yıllık değişim", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], "%",
                 "gerçekleşme", src, ES_VIEW.format("sts_trtu_m"),
                 f"NACE G47; takvim etkisinden arındırılmış endeksin yıllık değişimi; güncelleme {upd}", "kısa vadeli göstergeler")
    f = HAM / "guven.json"
    if f.exists():
        recs, upd = jsonstat(f)
        ad_g = {"BS-ESI-I": ("Ekonomik güven endeksi (ESI)", "endeks (uzun dönem ort.=100)"),
                "BS-ICI-BAL": ("Sanayi güven göstergesi", "denge (net %)"),
                "BS-SCI-BAL": ("Hizmet güven göstergesi", "denge (net %)"),
                "BS-RCI-BAL": ("Perakende güven göstergesi", "denge (net %)"),
                "BS-CCI-BAL": ("İnşaat güven göstergesi", "denge (net %)"),
                "BS-CSMCI-BAL": ("Tüketici güven göstergesi", "denge (net %)")}
        for r in recs:
            if r["indic"] not in ad_g:
                continue
            a, b = ad_g[r["indic"]]
            ekle(a, "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], b, "anket gerçekleşmesi",
                 "Avrupa Komisyonu iş ve tüketici anketleri (Eurostat)", ES_VIEW.format("ei_bssi_m_r2"),
                 f"Mevsimsellikten arındırılmış; TR anketleri TCMB/TÜİK; AB uyumlu tanım; güncelleme {upd}", "kısa vadeli göstergeler")
    f = HAM / "turizm.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            kim = {"TOTAL": "toplam", "DOM": "yerli", "FOR": "yabancı"}[r["c_resid"]]
            ekle(f"Konaklama tesislerinde geceleme, {kim}", "TR", r["time"], r["value"], "geceleme", "gerçekleşme", src,
                 ES_VIEW.format("tour_occ_nim"), f"Oteller, tatil ve kamp yerleri (I551-I553); güncelleme {upd}", "kısa vadeli göstergeler")

    f = HAM / "asgari_ucret.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            b = {"PPS": "SAGP (ayda)", "EUR": "avro (ayda)"}.get(r["currency"])
            if b:
                ekle(f"Aylık brüt asgari ücret, {'SAGP' if r['currency'] == 'PPS' else 'avro'}", r["geo"], r["time"], r["value"], b, "yasal düzenleme", "Eurostat (TR verisi ÇSGB/TÜİK)",
                     ES_VIEW.format("earn_mw_cur"), f"Yarıyıl başı (S1: Ocak, S2: Temmuz); güncelleme {upd}", "işgücü")
    f = HAM / "egitim_duzey.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            duzey = {"ED0-2": "en fazla ortaokul (ISCED 0-2)", "ED5-8": "yükseköğretim (ISCED 5-8)"}[r["isced11"]]
            cins = {"T": "toplam", "F": "kadın"}[r["sex"]]
            ekle(f"Nüfusun eğitim düzeyi: {duzey}, {cins}, {r['age'][1:].replace('-', '–')} yaş", "AB-27" if r["geo"] == "EU27_2020" else r["geo"],
                 r["time"], r["value"], "%", "gerçekleşme", src, ES_VIEW.format("edat_lfse_03"), f"HİA; güncelleme {upd}", "teknoloji ve beceri")
    f = HAM / "erken_terk.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            cins = {"T": "toplam", "F": "kadın", "M": "erkek"}[r["sex"]]
            ekle(f"Eğitimi erken terk eden gençler (18–24), {cins}", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], "%",
                 "gerçekleşme", src, ES_VIEW.format("edat_lfse_14"), f"En fazla ortaokul mezunu ve eğitimde olmayan; güncelleme {upd}", "teknoloji ve beceri")
    f = HAM / "yasam_beklentisi.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            cins = {"T": "toplam", "F": "kadın", "M": "erkek"}[r["sex"]]
            ekle(f"Doğuşta yaşam beklentisi, {cins}", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], "yıl",
                 "gerçekleşme", src, ES_VIEW.format("demo_mlexpec"), f"güncelleme {upd}", "demografi")
    f = HAM / "enerji_yakit.json"
    if f.exists():
        recs, upd = jsonstat(f)
        yakit = {"TOTAL": "toplam", "C0000X0350-0370": "katı fosil (kömür)", "O4000XBIO": "petrol ürünleri", "G3000": "doğal gaz"}
        for r in recs:
            ekle(f"Enerji ithalat bağımlılığı, {yakit[r['siec']]}", "AB-27" if r["geo"] == "EU27_2020" else r["geo"], r["time"], r["value"], "%",
                 "gerçekleşme", "Eurostat (TR verisi TÜİK/ETKB)", ES_VIEW.format("nrg_ind_id"), f"Net ithalat / brüt kullanılabilir; güncelleme {upd}", "enerji")
    f = HAM / "ab_ticaret.json"
    if f.exists():
        recs, upd = jsonstat(f)
        sitc = {"TOTAL": "toplam", "SITC0_1": "gıda, içecek, tütün", "SITC2_4": "hammadde", "SITC3": "enerji (mineral yakıtlar)",
                "SITC5": "kimyasallar", "SITC6_8": "diğer mamul mallar", "SITC7": "makine ve taşıt araçları"}
        for r in recs:
            yon = {"IMP": "AB'nin Türkiye'den ithalatı", "EXP": "AB'nin Türkiye'ye ihracatı"}[r["stk_flow"]]
            ekle(f"{yon}, {sitc[r['sitc06']]}", "AB-27", r["time"], r["value"], "milyon avro",
                 "gerçekleşme", "Eurostat (AB dış ticaret istatistikleri)", ES_VIEW.format("ext_st_eu27_2020sitc"),
                 f"AB tarafının kaydı (ayna veri); Türkiye kaydıyla birebir eşleşmez; güncelleme {upd}", "dış denge")
    GEOAD = lambda g: "AB-27" if g == "EU27_2020" else g  # noqa: E731
    silc = {"silc_arope": ("Yoksulluk veya sosyal dışlanma riski (AROPE)", "ilc_peps01n"),
            "silc_yoksunluk": ("Ciddi maddi ve sosyal yoksunluk", "ilc_mdsd11")}
    for ad, (gosterge, tablo) in silc.items():
        f = HAM / f"{ad}.json"
        if f.exists():
            recs, upd = jsonstat(f)
            for r in recs:
                yas = {"TOTAL": "tüm nüfus", "Y_LT18": "18 yaş altı"}[r["age"]]
                ekle(f"{gosterge}, {yas}", GEOAD(r["geo"]), r["time"], r["value"], "%", "anket gerçekleşmesi", "Eurostat (TR verisi TÜİK GYKA)",
                     ES_VIEW.format(tablo), f"SILC; güncelleme {upd}", "yaşam koşulları")
    for ad, gosterge, tablo in [("silc_konut_yuk", "Konut maliyeti aşırı yükü (harcanabilir gelirin %40'ından fazlası)", "ilc_lvho07a"),
                                ("silc_kalabalik", "Aşırı kalabalık konutta yaşayanlar", "ilc_lvho05a")]:
        f = HAM / f"{ad}.json"
        if f.exists():
            recs, upd = jsonstat(f)
            for r in recs:
                grup = {"TOTAL": "tüm nüfus", "B_60": "yoksulluk sınırı altı", "A_60": "yoksulluk sınırı üstü"}[r["rskpovth"]]
                ekle(f"{gosterge}, {grup}", GEOAD(r["geo"]), r["time"], r["value"], "%", "anket gerçekleşmesi", "Eurostat (TR verisi TÜİK GYKA)",
                     ES_VIEW.format(tablo), f"SILC; güncelleme {upd}", "yaşam koşulları")
    f = HAM / "silc_s80s20.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Gelir eşitsizliği: en zengin %20'nin en yoksul %20'ye oranı (S80/S20)", GEOAD(r["geo"]), r["time"], r["value"], "kat",
                 "anket gerçekleşmesi", "Eurostat (TR verisi TÜİK GYKA)", ES_VIEW.format("ilc_di11"), f"SILC; güncelleme {upd}", "gelir dağılımı")
    for ad, gosterge, tablo, birim_tr in [("elektrik_fiyat", "Hane elektrik fiyatı (2.500–4.999 kWh/yıl, vergiler dahil)", "nrg_pc_204", "kWh"),
                                          ("gaz_fiyat", "Hane doğal gaz fiyatı (20–199 GJ/yıl, vergiler dahil)", "nrg_pc_202", "kWh")]:
        f = HAM / f"{ad}.json"
        if f.exists():
            recs, upd = jsonstat(f)
            for r in recs:
                para = {"EUR": "avro", "PPS": "SAGP", "NAC": "ulusal para"}[r["currency"]]
                ekle(f"{gosterge}, {para}", GEOAD(r["geo"]), r["time"], r["value"], f"{para}/{birim_tr}", "gerçekleşme",
                     "Eurostat (TR verisi ETKB/EPDK)", ES_VIEW.format(tablo), f"Yarıyıl ortalaması; güncelleme {upd}", "enerji")
    f = HAM / "ucret_farki.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            ekle("Cinsiyete göre ücret farkı (düzeltilmemiş)", GEOAD(r["geo"]), r["time"], r["value"], "% (erkek saatlik ücretinin)",
                 "anket gerçekleşmesi", "Eurostat (TR verisi TÜİK)", ES_VIEW.format("earn_gr_gpgr2"),
                 f"Kamu yönetimi hariç sanayi, inşaat ve hizmetler; brüt saatlik ücret; güncelleme {upd}", "işgücü")
    for ad, gosterge, tablo in [("internet", "Son 12 ayda internet kullanan bireyler", "isoc_ci_ifp_iu"),
                                ("eticaret", "Son 12 ayda internetten alışveriş yapan bireyler", "isoc_ec_ib20")]:
        f = HAM / f"{ad}.json"
        if f.exists():
            recs, upd = jsonstat(f)
            for r in recs:
                grup = {"IND_TOTAL": "16–74 yaş", "F_Y16_74": "kadın, 16–74 yaş", "Y65_74": "65–74 yaş"}.get(r["ind_type"], r["ind_type"])
                ekle(f"{gosterge}, {grup}", GEOAD(r["geo"]), r["time"], r["value"], "% birey", "anket gerçekleşmesi",
                     "Eurostat (TR verisi TÜİK)", ES_VIEW.format(tablo), f"Hanehalkı BT kullanım araştırması; güncelleme {upd}", "teknoloji ve beceri")
    f = HAM / "arastirmaci.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            sektor = {"TOTAL": "tüm sektörler", "BES": "iş dünyası"}[r["sectperf"]]
            cins = {"T": "toplam", "F": "kadın"}[r["sex"]]
            birim_ = {"FTE": "tam zaman eşdeğeri", "HC": "kişi"}[r["unit"]]
            ekle(f"Araştırmacı sayısı, {sektor}, {cins}, {birim_}", GEOAD(r["geo"]), r["time"], r["value"], birim_, "gerçekleşme",
                 "Eurostat (TR verisi TÜİK)", ES_VIEW.format("rd_p_persocc"), f"Ar-Ge personeli; güncelleme {upd}", "teknoloji ve beceri")
    f = HAM / "saglik_personel.json"
    if f.exists():
        recs, upd = jsonstat(f)
        for r in recs:
            meslek = {"PHYS": "hekim", "NRS": "hemşire"}[r["med_spec"]]
            durum = {"PRACT": "fiilen çalışan", "PACT": "mesleki olarak aktif", "LIC": "lisanslı"}[r["wstatus"]]
            ekle(f"Sağlık personeli, {meslek}, {durum}", GEOAD(r["geo"]), r["time"], r["value"], "100 bin kişi başına", "gerçekleşme",
                 "Eurostat (TR verisi Sağlık Bakanlığı)", ES_VIEW.format("hlth_rs_prs2"), f"güncelleme {upd}", "sağlık")

    for ad, (akis, anahtar, gosterge, birim, tema) in BIS.items():
        f = HAM / f"{ad}.csv"
        if not f.exists():
            continue
        d = pd.read_csv(f)
        for _, r in d.iterrows():
            ind = gosterge
            if ad == "bis_kredi":
                ind = {"A": "Özel sektöre kredi, GSYH % (BIS)", "B": "Özel sektöre kredi, GSYH %, uzun dönem eğilim (BIS)",
                       "C": "Kredi açığı: kredi/GSYH oranının eğilimden farkı (BIS)"}[r.CG_DTYPE]
                birim_ = "puan" if r.CG_DTYPE == "C" else birim
            else:
                birim_ = birim
            ekle(ind, "TR", str(r.TIME_PERIOD), r.OBS_VALUE, birim_, "kurum hesaplaması", "BIS",
                 f"https://data.bis.org/topics/{ {'WS_EER':'EER','WS_SPP':'RPP','WS_DSR':'DSR','WS_CREDIT_GAP':'CREDIT_GAP'}[akis] }/BIS,{akis},1.0/{anahtar.split('+')[0]}",
                 f"BIS veri akışı {akis}, anahtar {anahtar}", tema)

    f = HAM / "oecd_cli.csv"
    if f.exists():
        d = pd.read_csv(f)
        ad_o = {"LI": "OECD öncü göstergesi (CLI), genlik ayarlı", "BCICP": "OECD bileşik iş dünyası güveni, genlik ayarlı",
                "CCICP": "OECD bileşik tüketici güveni, genlik ayarlı"}
        for _, r in d.iterrows():
            if r.MEASURE in ad_o:
                ekle(ad_o[r.MEASURE], "TR", r.TIME_PERIOD, r.OBS_VALUE, "endeks (uzun dönem ort.=100)", "kurum hesaplaması", "OECD",
                     OECD["oecd_cli"], "100 üzeri: uzun dönem eğilimin üstünde; döngü göstergesi, büyüme tahmini değildir", "kısa vadeli göstergeler")
    f = HAM / "oecd_eo.csv"
    if f.exists():
        d = pd.read_csv(f)
        ad_e = {"GAP": ("Çıktı açığı, potansiyel GSYH %", "%"), "GDPVTR_ANNPCT": ("Potansiyel büyüme", "%"),
                "PCORE_YTYPCT": ("Çekirdek enflasyon", "%"), "CBGDPR": ("Cari denge, GSYH %", "%"),
                "NLGQ": ("Genel yönetim net borç verme, GSYH %", "%"), "IRCB": ("Merkez bankası politika faizi", "%"),
                "IRL": ("Uzun vadeli tahvil faizi", "%"), "CPV_ANNPCT": ("Özel tüketim, reel büyüme", "%"),
                "ITV_ANNPCT": ("Sabit yatırım, reel büyüme", "%"), "XGSV_ANNPCT": ("Mal ve hizmet ihracatı, reel büyüme", "%"),
                "MGSV_ANNPCT": ("Mal ve hizmet ithalatı, reel büyüme", "%"), "XPERF_ANNPCT": ("İhracat performansı, hacim", "%"),
                "LFPR1574": ("İşgücüne katılım oranı, 15-74", "%"), "ET_ANNPCT": ("İstihdam büyümesi", "%"),
                "EXCHER": ("Reel efektif döviz kuru endeksi", "endeks"), "UNR": ("İşsizlik oranı", "%"),
                "CPI_YTYPCT": ("TÜFE, yıllık ortalama", "%"), "GDPV_ANNPCT": ("Reel GSYH büyümesi", "%")}
        for _, r in d.iterrows():
            if r.MEASURE not in ad_e:
                continue
            a, b = ad_e[r.MEASURE]
            yil = int(r.TIME_PERIOD)
            ekle(f"{a} (OECD EO)", "TR", yil, r.OBS_VALUE, b, "kurum tahmini" if yil >= 2026 else "gerçekleşme (OECD derlemesi)",
                 "OECD Economic Outlook 2026/2", OECD["oecd_eo"], "2026 ve sonrası OECD projeksiyonu" if yil >= 2026 else "", "OECD görünümü")

    for kod, (ad_, birim, tema) in list(WB.items()) + list(WB_EK.items()):
        f = HAM / f"wb_{kod}.json"
        if not f.exists():
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if len(d) < 2 or not d[1]:
            continue
        for x in d[1]:
            if x["countryiso3code"] in ISO3_2:
                ekle(ad_, ISO3_2[x["countryiso3code"]], x["date"], x["value"], birim,
                     "modellenmiş tahmin (ILO)" if kod.startswith("SL.") else "gerçekleşme", "Dünya Bankası WDI",
                     f"https://data.worldbank.org/indicator/{kod}?locations=TR", f"WDI kodu {kod}; güncelleme {d[0].get('lastupdated', '')}", tema)

    df = pd.DataFrame(satirlar).drop_duplicates(subset=["indicator", "region", "period", "source"])
    df = df.sort_values(["tema", "indicator", "region", "period"]).reset_index(drop=True)
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Türkiye ekonomisi ek veri paketi", "tarih": TARIH, "satir": len(df), "sema": list(df.columns),
         "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby("tema").size().to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    isle()
