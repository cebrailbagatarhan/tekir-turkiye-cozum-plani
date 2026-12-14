#!/usr/bin/env python3
"""Türkiye ekonomik takvim göstergeleri, PR #19'da kalanlar: en eski veriden bugüne (14 Aralık 2026).

Çıktı: veriler/dot-tr-takvim-kalan-2026-12-14.csv / .json (PR #19 şeması: indicator, region, period, value, unit,
status, source, source_url, note, tema)
Kullanım: python3 analiz/tr_takvim_kalan_veri.py   (veriler/ham/tr_takvim_kalan/ içeriğinden üretir)

Kaynaklar (hepsi kamuya açık):
- Ulusal TÜFE (TÜİK): IMF CPI veri seti (api.imf.org, IMF.STA:CPI), Türkiye, aylık, 1955–.
- Yurt içi ÜFE (TÜİK): Eurostat sts_inppd_m, sanayi (B–E36), yurt içi üretici fiyatları, aylık, 1975–.
- Cari denge (TCMB): IMF BOP veri seti, çeyreklik, 1984–; son aylar TCMB "Ödemeler Dengesi İstatistikleri"
  dosyası (Tablo 1, analitik sunum).
- Dış ticaret (TÜİK): IMF IMTS (eski adıyla DOTS), dünya toplamı, aylık, 1960–.
- Rezervler (TCMB): IMF Uluslararası Likidite (IL) veri seti, aylık, 1950–.
- Yabancı ziyaretçi (Kültür ve Turizm Bakanlığı): sınır istatistikleri yıllık bülteni 2025 (2016–2025) ve
  Ekim 2026 aylık bülteni.
TCMB EVDS API anahtarı olmadan erişilemiyor; TÜİK veri portalı otomatik istemcilere kapalı. Bu yüzden bütçe dengesi,
konut satışları ve piyasa katılımcıları enflasyon beklentisi bu pakette yok (bkz. .md).
"""
import csv
import json
import pathlib

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "tr_takvim_kalan"
CIKTI = KOK / "veriler" / "dot-tr-takvim-kalan-2026-12-14"
IMF = "https://api.imf.org/external/sdmx/2.1/data/"
ES = "https://ec.europa.eu/eurostat/databrowser/view/sts_inppd_m/default/table"
TCMB_BOP = ("https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/"
            "Odemeler+Dengesi+ve+Ilgili+Istatistikler/Odemeler+Dengesi+Istatistikleri/")
KTB = "https://yigm.ktb.gov.tr/TR-9851/turizm-istatistikleri.html"
rows = []


def ekle(ind, per, val, unit, status, src, url, note, tema):
    if pd.isna(val):
        return
    rows.append(dict(indicator=ind, region="TR", period=per, value=round(float(val), 2), unit=unit, status=status,
                     source=src, source_url=url, note=note, tema=tema))


def ay(p):  # "2026-M10" -> "2026-10"
    return p.replace("-M", "-")


def main():
    # 1. Ulusal TÜFE
    c = pd.read_csv(HAM / "imf_cpi_tur.csv")
    for tr, ind, unit in [("YOY_PCH_PA_PT", "TÜFE (ulusal), yıllık değişim", "%"),
                          ("POP_PCH_PA_PT", "TÜFE (ulusal), aylık değişim", "%"),
                          ("IX", "TÜFE (ulusal), endeks", "endeks (2025=100)")]:
        for _, r in c[c.TYPE_OF_TRANSFORMATION == tr].iterrows():
            ekle(ind, ay(r.TIME_PERIOD), r.OBS_VALUE, unit, "gerçekleşme", "IMF CPI (kaynak: TÜİK)",
                 f"{IMF}IMF.STA,CPI/TUR.CPI._T.{tr}.M",
                 "TÜİK tüketici fiyat endeksi, genel; IMF'nin bağladığı uzun seri (farklı baz yılları zincirlenmiş).",
                 "Fiyatlar")
    # 2. Yurt içi ÜFE (Eurostat JSON-stat)
    d = json.loads((HAM / "eurostat_sts_inppd_m_tr.json").read_text())
    ids, size = d["id"], d["size"]
    kat = [{v: k for k, v in d["dimension"][i]["category"]["index"].items()} for i in ids]
    for flat, v in d["value"].items():
        flat, idx = int(flat), []
        for s in reversed(size):
            idx.append(flat % s)
            flat //= s
        rec = {ids[j]: kat[j][i] for j, i in enumerate(reversed(idx))}
        ind, unit = {"PCH_SM": ("Yurt içi ÜFE (sanayi), yıllık değişim", "%"),
                     "I21": ("Yurt içi ÜFE (sanayi), endeks", "endeks (2021=100)")}[rec["unit"]]
        ekle(ind, rec["time"], v, unit, "gerçekleşme", "Eurostat sts_inppd_m (kaynak: TÜİK)", ES,
             "Sanayi (madencilik, imalat, elektrik-gaz; B–E36), yurt içi piyasa üretici fiyatları; TÜİK Yİ-ÜFE'nin "
             "Eurostat kopyası.", "Fiyatlar")
    # 3. Cari denge ve dış ticaret dengesi (BOP), çeyreklik
    b = pd.read_csv(HAM / "imf_bop_tur_q.csv")
    ad = {"CAB": "Cari işlemler dengesi (çeyreklik)", "G": "Mal dengesi, ödemeler dengesi tanımlı (çeyreklik)",
          "GS": "Mal ve hizmet dengesi (çeyreklik)"}
    for _, r in b.iterrows():
        ekle(ad[r.INDICATOR], r.TIME_PERIOD, r.OBS_VALUE / 1e6, "milyon ABD doları", "gerçekleşme",
             "IMF BOP (kaynak: TCMB)", f"{IMF}IMF.STA,BOP/TUR.NETCD_T.{r.INDICATOR}.USD.Q",
             "Ödemeler dengesi, BPM6, net (alacak − borç).", "Dış denge")
    # 3b. Son aylar: TCMB
    t = pd.read_csv(HAM / "tcmb_odemeler_dengesi_son13ay.csv")
    aylar = {a: i + 1 for i, a in enumerate(["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos",
                                             "Eylül", "Ekim", "Kasım", "Aralık"])}
    tad = {"CARİ İŞLEMLER HESABI": "Cari işlemler dengesi (aylık)", "Mal Dengesi": "Mal dengesi, ödemeler dengesi tanımlı (aylık)"}
    for _, r in t[t.kalem.isin(tad)].iterrows():
        y, a = r.donem.split()
        ekle(tad[r.kalem], f"{y}-{aylar[a]:02d}", r.milyon_usd, "milyon ABD doları", "gerçekleşme", "TCMB", TCMB_BOP,
             "TCMB Ödemeler Dengesi İstatistikleri, Tablo 1 (analitik sunum), Ekim 2026 sayısı.", "Dış denge")
    # 4. Dış ticaret (IMTS)
    m = pd.read_csv(HAM / "imf_imts_tur_m.csv")
    tad = {"XG_FOB_USD": "Mal ihracatı, FOB (aylık)", "MG_CIF_USD": "Mal ithalatı, CIF (aylık)",
           "TBG_USD": "Dış ticaret dengesi (aylık)"}
    for _, r in m.iterrows():
        ekle(tad[r.INDICATOR], ay(r.TIME_PERIOD), r.OBS_VALUE / 1e6, "milyon ABD doları", "gerçekleşme",
             "IMF IMTS (kaynak: TÜİK)", f"{IMF}IMF.STA,IMTS/TUR.{r.INDICATOR}.G001.M",
             "Genel ticaret sistemi, dünya toplamı. IMF seri türü 'karma' (M): çoğunlukla ülke bildirimi.", "Dış denge")
    # 5. Rezervler (IL)
    r_ = pd.read_csv(HAM / "imf_il_tur_m.csv")
    tad = {"TRGMV_REVS": "Toplam rezervler, altın dahil (piyasa değeri)", "RXF11FX_REVS": "Döviz rezervleri"}
    for _, r in r_.iterrows():
        ekle(tad[r.INDICATOR], ay(r.TIME_PERIOD), r.OBS_VALUE / 1e6, "milyon ABD doları", "gerçekleşme",
             "IMF IL (kaynak: TCMB)", f"{IMF}IMF.STA,IL/TUR.{r.INDICATOR}.USD.M",
             "Ay sonu brüt uluslararası rezervler (resmî rezerv varlıkları).", "Dış denge")
    # 6. Yabancı ziyaretçi
    k = pd.read_csv(HAM / "ktb_yabanci_ziyaretci_aylik.csv").set_index("donem")
    for p, r in k.iterrows():
        ekle("Yabancı ziyaretçi sayısı (aylık)", p, r.yabanci_ziyaretci, "kişi", "gerçekleşme", "Kültür ve Turizm Bakanlığı",
             KTB, f"Sınır istatistikleri, gelen yabancı ziyaretçi; {r.kaynak}.", "Turizm")
        onceki = f"{int(p[:4]) - 1}{p[4:]}"
        if onceki in k.index:
            ekle("Yabancı ziyaretçi sayısı, yıllık değişim", p, 100 * (r.yabanci_ziyaretci / k.loc[onceki, "yabanci_ziyaretci"] - 1),
                 "%", "hesaplama (Dot)", "Kültür ve Turizm Bakanlığı", KTB, "Geçen yılın aynı ayına göre.", "Turizm")

    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Türkiye ekonomik takvim göstergeleri, kalanlar", "tarih": "2026-12-14", "satir": len(rows),
         "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby("indicator").period.agg(["min", "max", "size"]).to_string())


if __name__ == "__main__":
    main()
