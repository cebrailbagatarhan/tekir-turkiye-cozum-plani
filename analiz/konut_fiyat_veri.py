#!/usr/bin/env python3
"""Konut fiyatları: BIS seçilmiş konut fiyat endeksleri (14 Aralık 2026).

Çıktı: veriler/dot-konut-fiyatlari-2026-12-14.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/konut_fiyat_veri.py          (BIS'ten indirir)
          python3 analiz/konut_fiyat_veri.py --isle   (yalnız veriler/ham/konut_fiyat/ içeriğinden)

Kapsam: Türkiye, takvim paketlerindeki 18 ülke ve Euro Bölgesi.
Kaynak: BIS WS_SPP (seçilmiş konut fiyatları, ulusal kaynaklar; Türkiye için TCMB konut fiyat endeksi), çeyreklik:
nominal ve reel (TÜFE ile arındırılmış) endeks (2010=100) ve yıllık değişim.
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "konut_fiyat"
CIKTI = KOK / "veriler" / "dot-konut-fiyatlari-2026-12-14"
AD2 = {"TR": "Türkiye", "US": "ABD", "XM": "Euro Bölgesi", "DE": "Almanya", "FR": "Fransa", "IT": "İtalya", "ES": "İspanya",
       "GB": "Birleşik Krallık", "JP": "Japonya", "CN": "Çin", "CA": "Kanada", "AU": "Avustralya", "CH": "İsviçre",
       "NZ": "Yeni Zelanda", "KR": "Güney Kore", "IN": "Hindistan", "BR": "Brezilya", "MX": "Meksika", "ZA": "Güney Afrika",
       "RU": "Rusya"}
DEG = {"N": "nominal", "R": "reel"}
BIRIM = {"628": ("endeks", "endeks (2010=100)"), "771": ("yıllık değişim", "%")}


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    subprocess.run(["curl", "-sS", "-m", "400", "-o", str(HAM / "bis_spp.json"),
                    f"https://stats.bis.org/api/v1/data/WS_SPP/Q.{'+'.join(AD2)}.N+R.628+771/all?detail=dataonly&format=sdmx-json"],
                   check=True)


def main():
    b = json.loads((HAM / "bis_spp.json").read_text())
    dims = b["data"]["structure"]["dimensions"]
    sd = {d["id"]: (i, d["values"]) for i, d in enumerate(dims["series"])}
    tv = [v["id"] for v in dims["observation"][0]["values"]]
    rows = []

    def al(k, dim):
        return sd[dim][1][int(k[sd[dim][0]])]["id"]

    for key, s in b["data"]["dataSets"][0]["series"].items():
        k = key.split(":")
        area, val, unit = al(k, "REF_AREA"), al(k, "VALUE"), al(k, "UNIT_MEASURE")
        tur, birim = BIRIM[unit]
        for t, ob in s["observations"].items():
            if ob[0] is None:
                continue
            rows.append(dict(indicator=f"Konut fiyatları, {DEG[val]}, {tur}", region=AD2[area], period=tv[int(t)],
                             value=round(float(ob[0]), 3), unit=birim, status="gerçekleşme", source="BIS (WS_SPP)",
                             source_url="https://data.bis.org/topics/RPP", note=f"Q.{area}.{val}.{unit}", tema="Konut"))
    rows.sort(key=lambda r: (r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Konut fiyatları (BIS)", "tarih": "2026-12-14", "satir": len(rows), "sema": list(rows[0]), "veri": rows},
        ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df[df.indicator == "Konut fiyatları, reel, endeks"].groupby("region").period.agg(["min", "max"]).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
