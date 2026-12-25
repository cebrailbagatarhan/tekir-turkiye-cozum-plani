#!/usr/bin/env python3
"""Japonya sanayi üretimi: PR #22'de 2023'te biten serinin bugüne tamamlanması (14 Aralık 2026).

Çıktı: veriler/dot-japonya-sanayi-2026-12-14.csv / .json (PR #22 şeması)
Kullanım: python3 analiz/japonya_sanayi_veri.py          (OECD'den yeniden indirir)
          python3 analiz/japonya_sanayi_veri.py --isle   (yalnız veriler/ham/japonya_sanayi/ içeriğinden üretir)

Kaynak: OECD ana ekonomik göstergeler (DF_KEI), Japonya, aylık, ölçü PRVM, faaliyet BTE (madencilik, imalat,
elektrik-gaz-su), mevsimsellikten arındırılmış endeks (2015=100) ve OECD'nin hesapladığı yıllık % değişim (GY).
OECD bu seriyi Japonya Ekonomi, Ticaret ve Sanayi Bakanlığı'nın (METI) sanayi üretim endeksinden alır.
METI'nin sitesi otomatik istemcilere 403 döndürdüğü için doğrudan kullanılamadı; engel aşılmaya çalışılmadı.

PR #22'nin yıllık Japonya serisi OECD DF_INDSERV yıllık endeksinden geliyor ve 2023'te bitiyor; DF_INDSERV
güncellenmiyor (aylık 2024-03'te kalıyor). 2024 ve 2025 yıllık değişimi burada KEI aylık endeksinin takvim yılı
ortalamasından hesaplanır; 2023 için iki yöntem arasındaki fark notta verilir.
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "japonya_sanayi" / "oecd_kei_jpn_m_prvm_bte.csv"
CIKTI = KOK / "veriler" / "dot-japonya-sanayi-2026-12-14"
API = "https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_KEI@DF_KEI,4.0/JPN.M.PRVM..BTE.."
SRC = "OECD (DF_KEI), kaynak: METI"
PR22_2023 = -1.41  # PR #22'deki Japonya 2023 değeri (DF_INDSERV yıllık endeksinden)


def indir():
    HAM.parent.mkdir(parents=True, exist_ok=True)
    tmp = HAM.with_suffix(".tam.csv")
    subprocess.run(["curl", "-sS", "-m", "180", "-o", str(tmp), API + "?format=csvfilewithlabels"], check=True)
    d = pd.read_csv(tmp)
    cols = ["UNIT_MEASURE", "ADJUSTMENT", "TRANSFORMATION", "BASE_PER", "TIME_PERIOD", "OBS_VALUE", "OBS_STATUS"]
    d[cols].sort_values(["TRANSFORMATION", "TIME_PERIOD"]).to_csv(HAM, index=False)
    tmp.unlink()


def main():
    d = pd.read_csv(HAM, dtype={"TIME_PERIOD": str})
    assert set(d.ADJUSTMENT) == {"Y"}, "beklenen: mevsimsellikten arındırılmış"
    ix = d[d.UNIT_MEASURE == "IX"].set_index("TIME_PERIOD").OBS_VALUE.sort_index()
    gy = d[d.TRANSFORMATION == "GY"].set_index("TIME_PERIOD").OBS_VALUE.sort_index()
    rows = []

    def ekle(ind, per, val, unit, status, url, note):
        rows.append(dict(indicator=ind, region="Japonya", period=per, value=round(float(val), 2), unit=unit, status=status,
                         source=SRC, source_url=url, note=note, tema="Sanayi"))

    yil = ix.groupby(ix.index.str[:4]).agg(["mean", "size"])
    yil = yil[yil["size"] == 12]["mean"]
    yoy = yil.pct_change() * 100
    fark23 = round(yoy["2023"] - PR22_2023, 2)
    for y in [y for y in yoy.index if y >= "2024"]:
        ekle("Sanayi üretimi, yıllık % değişim", y, yoy[y], "%", "hesaplama (Dot)",
             f"{API}?startPeriod={int(y) - 1}-01&endPeriod={y}-12",
             "OECD KEI aylık mevsimsellikten arındırılmış endeksin (2015=100) takvim yılı ortalamasının bir önceki yıla göre "
             f"değişimi. PR #22'deki 2023'e kadarki seriyi sürdürür; 2023 için bu yöntem {yoy['2023']:.2f}, PR #22 "
             f"{PR22_2023:.2f} veriyor (fark {fark23:+.2f} puan).")
    for p, v in gy.items():
        ekle("Sanayi üretimi, yıllık % değişim (aylık)", p, v, "%", "gerçekleşme", f"{API}?startPeriod={p}&endPeriod={p}",
             "OECD KEI: madencilik, imalat, elektrik-gaz-su (BTE) üretim hacmi, geçen yılın aynı ayına göre % değişim (GY), "
             "mevsimsellikten arındırılmış.")
    for p, v in ix.items():
        ekle("Sanayi üretim endeksi (2015=100, aylık)", p, v, "endeks (2015=100)", "gerçekleşme",
             f"{API}?startPeriod={p}&endPeriod={p}", "OECD KEI: BTE üretim hacmi endeksi, mevsimsellikten arındırılmış.")
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Japonya sanayi üretimi (PR #22 tamamlaması)", "tarih": "2026-12-14", "satir": len(rows),
         "sema": list(rows[0]), "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    print(len(rows), "satır; yıllık:", {y: round(yoy[y], 2) for y in yoy.index if y >= "2023"}, "2023 farkı", fark23)


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
