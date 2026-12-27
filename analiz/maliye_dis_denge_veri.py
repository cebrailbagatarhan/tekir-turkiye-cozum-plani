#!/usr/bin/env python3
"""Maliye ve dış denge: IMF Dünya Ekonomik Görünüm (WEO) paketi (14 Aralık 2026).

Çıktı: veriler/dot-maliye-dis-denge-2026-12-14.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/maliye_dis_denge_veri.py          (IMF'den indirir)
          python3 analiz/maliye_dis_denge_veri.py --isle   (yalnız veriler/ham/maliye_dis/ içeriğinden)

Kapsam: Türkiye, takvim paketlerindeki 18 ülke ve Euro Bölgesi.
Kaynak: IMF WEO veri seti (api.imf.org, IMF.RES:WEO), yıllık, en eski yıldan 2031'e. Ülkenin "son gerçekleşme yılı"
(LATEST_ACTUAL_ANNUAL_DATA) sonrasındaki yıllar IMF tahminidir ve `status` sütununda öyle işaretlenir.
"""
import csv
import json
import pathlib
import subprocess
import sys

import re

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "maliye_dis"
CIKTI = KOK / "veriler" / "dot-maliye-dis-denge-2026-12-14"
AD3 = {"TUR": "Türkiye", "USA": "ABD", "EURO": "Euro Bölgesi", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
       "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
       "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya"}
GOS = {"GGR_NGDP": ("Genel yönetim gelirleri", "Maliye"), "GGX_NGDP": ("Genel yönetim giderleri", "Maliye"),
       "GGXCNL_NGDP": ("Genel yönetim net borç verme/alma (bütçe dengesi)", "Maliye"),
       "GGXONLB_NGDP": ("Genel yönetim faiz dışı denge", "Maliye"),
       "GGSB_NPGDP": ("Genel yönetim yapısal denge", "Maliye"),
       "GGXWDG_NGDP": ("Genel yönetim brüt borcu", "Maliye"), "GGXWDN_NGDP": ("Genel yönetim net borcu", "Maliye"),
       "BCA_NGDPD": ("Cari işlemler dengesi", "Dış denge")}
URL = "https://api.imf.org/external/sdmx/2.1/data/IMF.RES,WEO/{c}.{i}.A"


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "weo.tam.csv"
    subprocess.run(["curl", "-sS", "-m", "600", "-H", "Accept: application/vnd.sdmx.data+csv;version=1.0.0", "-o", str(tmp),
                    URL.format(c="+".join(AD3), i="+".join(GOS))], check=True)
    d = pd.read_csv(tmp, low_memory=False).dropna(subset=["TIME_PERIOD", "OBS_VALUE"])
    d[["COUNTRY", "INDICATOR", "TIME_PERIOD", "OBS_VALUE", "LATEST_ACTUAL_ANNUAL_DATA"]].to_csv(HAM / "imf_weo.csv", index=False)
    tmp.unlink()


def main():
    d = pd.read_csv(HAM / "imf_weo.csv")
    rows = []
    for _, r in d.iterrows():
        ad, tema = GOS[r.INDICATOR]
        yil = int(r.TIME_PERIOD)
        son = r.LATEST_ACTUAL_ANNUAL_DATA
        m = re.search(r"\d{4}", str(son)) if pd.notna(son) else None  # "2025" ya da mali yıl "FY2025/26"
        tahmin = m is not None and yil > int(m.group(0))
        rows.append(dict(indicator=f"{ad}, GSYH %", region=AD3[r.COUNTRY], period=str(yil), value=round(float(r.OBS_VALUE), 3),
                         unit="% GSYH", status="IMF tahmini" if tahmin else "gerçekleşme", source="IMF WEO",
                         source_url="https://www.imf.org/en/Publications/WEO",
                         note=f"{r.COUNTRY}.{r.INDICATOR}; son gerçekleşme {son if pd.notna(son) else 'belirtilmemiş'}",
                         tema=tema))
    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Maliye ve dış denge (IMF WEO)", "tarih": "2026-12-14", "satir": len(rows), "sema": list(rows[0]),
         "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır;", df.status.value_counts().to_dict())
    print(df.groupby("indicator").agg(bolge=("region", "nunique"), ilk=("period", "min"), son=("period", "max")).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
