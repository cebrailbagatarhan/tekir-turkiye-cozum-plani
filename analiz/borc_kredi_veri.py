#!/usr/bin/env python3
"""Borç, kredi ve para arzı paketi (14 Aralık 2026).

Çıktı: veriler/dot-borc-kredi-2026-12-14.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/borc_kredi_veri.py          (kaynaklardan indirir)
          python3 analiz/borc_kredi_veri.py --isle   (yalnız veriler/ham/borc_kredi/ içeriğinden)

Kapsam: Türkiye ve takvim paketlerindeki 19 ekonomi.
Kaynaklar (kamuya açık):
- IMF Küresel Borç Veritabanı (GDD), yıllık, GSYH %: merkezi yönetim, genel yönetim, kamu sektörü, hanehalkı,
  finansal olmayan şirketler, özel sektör borcu. 1950–2024.
- BIS toplam kredi istatistikleri (WS_TC), çeyreklik, GSYH %: finansal olmayan özel sektör, hanehalkı,
  finansal olmayan şirketler, genel yönetim, finansal olmayan sektörler toplamı (tüm kreditörler, piyasa değeri).
- IMF parasal istatistikler (MFS_MA), geniş para, aylık; yıllık büyüme bu çalışmada hesaplanır.
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "borc_kredi"
CIKTI = KOK / "veriler" / "dot-borc-kredi-2026-12-14"
AD3 = {"TUR": "Türkiye", "USA": "ABD", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya", "ESP": "İspanya",
       "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya", "CHE": "İsviçre",
       "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya"}
AD2 = {"TR": "Türkiye", "US": "ABD", "XM": "Euro Bölgesi", "DE": "Almanya", "FR": "Fransa", "IT": "İtalya", "ES": "İspanya",
       "GB": "Birleşik Krallık", "JP": "Japonya", "CN": "Çin", "CA": "Kanada", "AU": "Avustralya", "CH": "İsviçre",
       "NZ": "Yeni Zelanda", "KR": "Güney Kore", "IN": "Hindistan", "BR": "Brezilya", "MX": "Meksika", "ZA": "Güney Afrika",
       "RU": "Rusya"}
GDD = {"FL_S1311MIXED_POGDP_PT": "Merkezi yönetim borcu", "FL_S13_POGDP_PT": "Genel yönetim borcu",
       "FL_S1ZS_POGDP_PT": "Kamu sektörü borcu", "FL_S14_POGDP_PT": "Hanehalkı borcu",
       "FL_S11_POGDP_PT": "Finansal olmayan şirket borcu", "FL_PS_POGDP_PT": "Özel sektör borcu"}
TC = {"P": "finansal olmayan özel sektör", "H": "hanehalkı", "N": "finansal olmayan şirketler", "G": "genel yönetim",
      "C": "finansal olmayan sektörler toplamı"}
IMF = "https://api.imf.org/external/sdmx/2.1/data/"
ACCEPT = "Accept: application/vnd.sdmx.data+csv;version=1.0.0"


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    c3 = "+".join(AD3)
    subprocess.run(["curl", "-sS", "-m", "600", "-H", ACCEPT, "-o", str(HAM / "gdd.tam.csv"),
                    f"{IMF}IMF.FAD,GDD/{c3}.{'+'.join(GDD)}.A"], check=True)
    d = pd.read_csv(HAM / "gdd.tam.csv", low_memory=False).dropna(subset=["TIME_PERIOD", "OBS_VALUE"])
    d[["COUNTRY", "INDICATOR", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "imf_gdd.csv", index=False)
    (HAM / "gdd.tam.csv").unlink()
    subprocess.run(["curl", "-sS", "-m", "600", "-H", ACCEPT, "-o", str(HAM / "ma.tam.csv"),
                    f"{IMF}IMF.STA,MFS_MA/{c3}.BM_MAI..M"], check=True)
    d = pd.read_csv(HAM / "ma.tam.csv", low_memory=False).dropna(subset=["TIME_PERIOD", "OBS_VALUE"])
    d[["COUNTRY", "INDICATOR", "UNIT", "TIME_PERIOD", "OBS_VALUE"]].to_csv(HAM / "imf_mfs_ma.csv", index=False)
    (HAM / "ma.tam.csv").unlink()
    subprocess.run(["curl", "-sS", "-m", "600", "-o", str(HAM / "bis_tc.json"),
                    f"https://stats.bis.org/api/v1/data/WS_TC/Q.{'+'.join(AD2)}.{'+'.join(TC)}.A.M.770.A/all"
                    "?detail=dataonly&format=sdmx-json"], check=True)


rows = []


def ekle(ind, reg, per, val, unit, status, src, url, note, tema):
    if val is None or pd.isna(val):
        return
    rows.append(dict(indicator=ind, region=reg, period=str(per), value=round(float(val), 3), unit=unit, status=status,
                     source=src, source_url=url, note=note, tema=tema))


def main():
    g = pd.read_csv(HAM / "imf_gdd.csv")
    for _, r in g.iterrows():
        ekle(f"{GDD[r.INDICATOR]}, GSYH %", AD3[r.COUNTRY], int(r.TIME_PERIOD), r.OBS_VALUE, "% GSYH", "gerçekleşme",
             "IMF Küresel Borç Veritabanı (GDD)", "https://data.imf.org/ (GDD)", r.INDICATOR, "Borç")
    b = json.loads((HAM / "bis_tc.json").read_text())
    dims = b["data"]["structure"]["dimensions"]
    sd = {d["id"]: (i, d["values"]) for i, d in enumerate(dims["series"])}
    tv = [v["id"] for v in dims["observation"][0]["values"]]
    for key, s in b["data"]["dataSets"][0]["series"].items():
        k = key.split(":")
        area = sd["BORROWERS_CTY"][1][int(k[sd["BORROWERS_CTY"][0]])]["id"]
        brw = sd["TC_BORROWERS"][1][int(k[sd["TC_BORROWERS"][0]])]["id"]
        for t, ob in s["observations"].items():
            ekle(f"Toplam kredi, {TC[brw]}, GSYH %", AD2[area], tv[int(t)], ob[0], "% GSYH", "gerçekleşme",
                 "BIS (WS_TC)", "https://data.bis.org/topics/TOTAL_CREDIT", f"Q.{area}.{brw}.A.M.770.A", "Kredi")
    m = pd.read_csv(HAM / "imf_mfs_ma.csv")
    m = m[m.UNIT == "XDC"]
    for c, x in m.groupby("COUNTRY"):
        s = x.assign(p=x.TIME_PERIOD.str.replace("-M", "-")).set_index("p").OBS_VALUE.sort_index()
        s.index = pd.PeriodIndex(s.index, freq="M")
        yoy = (s / s.shift(12, freq="M").reindex(s.index) - 1) * 100
        for p, v in yoy.dropna().items():
            ekle("Geniş para, yıllık değişim", AD3[c], str(p), v, "%", "hesaplama (Dot)", "IMF MFS_MA",
                 "https://data.imf.org/ (MFS_MA)", f"{c}.BM_MAI.XDC.M; ulusal para cinsinden stokun 12 aylık değişimi", "Para")

    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Borç, kredi ve para arzı", "tarih": "2026-12-14", "satir": len(rows), "sema": list(rows[0]), "veri": rows},
        ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby(["indicator"]).agg(bolge=("region", "nunique"), ilk=("period", "min"), son=("period", "max"),
                                        n=("value", "size")).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
