#!/usr/bin/env python3
"""Türkiye'nin sermaye akımları: ödemeler dengesi finans hesabı (15 Aralık 2026).

Çıktı: veriler/dot-tr-sermaye-akimlari-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/tr_sermaye_akimlari_veri.py          (IMF'den indirir)
          python3 analiz/tr_sermaye_akimlari_veri.py --isle   (yalnız veriler/ham/sermaye/ içeriğinden)

Kaynak: IMF ödemeler dengesi veri seti (BOP, BPM6), Türkiye, çeyreklik, milyon ABD doları (kaynak: TCMB).
İşaret (BPM6): varlıklarda artı = Türkiye yerleşiklerinin yurt dışı varlık edinimi; yükümlülüklerde artı =
yurt dışından Türkiye'ye giriş; net = varlık − yükümlülük (eksi = net sermaye girişi).
"""
import csv
import json
import pathlib
import subprocess
import sys

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "sermaye"
CIKTI = KOK / "veriler" / "dot-tr-sermaye-akimlari-2026-12-15.csv".replace(".csv", "")
URL = "https://api.imf.org/external/sdmx/2.1/data/IMF.STA,BOP/TUR...USD.Q"
KAYIT = {"A_T": "varlıklar", "A_NFA_T": "varlıklar (yurt dışına çıkış)", "L_NIL_T": "yükümlülükler (Türkiye'ye giriş)",
         "NNAFANIL_T": "net (varlık − yükümlülük)", "NETCD_T": "net"}
SECIM = {
    ("NNAFANIL_T", "FAB"): "Finans hesabı",
    ("NETCD_T", "KAB"): "Sermaye hesabı",
    ("NETCD_T", "EO"): "Net hata ve noksan",
    ("A_NFA_T", "D_F"): "Doğrudan yatırımlar", ("L_NIL_T", "D_F"): "Doğrudan yatırımlar",
    ("NNAFANIL_T", "D_F"): "Doğrudan yatırımlar",
    ("A_NFA_T", "P_F"): "Portföy yatırımları", ("L_NIL_T", "P_F"): "Portföy yatırımları",
    ("NNAFANIL_T", "P_F"): "Portföy yatırımları",
    ("L_NIL_T", "P_F3"): "Portföy yatırımları, borç senetleri", ("L_NIL_T", "P_F5"): "Portföy yatırımları, hisse senetleri",
    ("NNAFANIL_T", "F_F7"): "Finansal türevler",
    ("A_NFA_T", "O_F"): "Diğer yatırımlar", ("L_NIL_T", "O_F"): "Diğer yatırımlar", ("NNAFANIL_T", "O_F"): "Diğer yatırımlar",
    ("A_T", "R_F"): "Rezerv varlıklar",
}


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    tmp = HAM / "bop.tam.csv"
    subprocess.run(["curl", "-sS", "-m", "900", "-H", "Accept: application/vnd.sdmx.data+csv;version=1.0.0", "-o", str(tmp), URL],
                   check=True)
    d = pd.read_csv(tmp, low_memory=False).dropna(subset=["TIME_PERIOD", "OBS_VALUE"])
    secim(d[["BOP_ACCOUNTING_ENTRY", "INDICATOR", "TIME_PERIOD", "OBS_VALUE"]])
    tmp.unlink()


def secim(d):
    k = list(zip(d.BOP_ACCOUNTING_ENTRY, d.INDICATOR))
    d[[x in SECIM for x in k]].to_csv(HAM / "imf_bop_tur_finans.csv", index=False)


def main():
    d = pd.read_csv(HAM / "imf_bop_tur_finans.csv")
    rows = []
    for _, r in d.iterrows():
        ad = SECIM[(r.BOP_ACCOUNTING_ENTRY, r.INDICATOR)]
        kayit = KAYIT[r.BOP_ACCOUNTING_ENTRY]
        ind = ad if r.INDICATOR in ("KAB", "EO", "R_F") else f"{ad}, {kayit}"
        rows.append(dict(indicator=ind, region="Türkiye", period=r.TIME_PERIOD, value=round(r.OBS_VALUE / 1e6, 1),
                         unit="milyon ABD doları", status="gerçekleşme", source="IMF BOP (kaynak: TCMB)",
                         source_url="https://data.imf.org/ (BOP)", note=f"TUR.{r.BOP_ACCOUNTING_ENTRY}.{r.INDICATOR}.USD.Q; BPM6",
                         tema="Sermaye akımları"))
    rows.sort(key=lambda r: (r["indicator"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Türkiye'nin sermaye akımları (IMF BOP)", "tarih": "2026-12-15", "satir": len(rows), "sema": list(rows[0]),
         "veri": rows}, ensure_ascii=False, separators=(",", ":")))
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby("indicator").period.agg(["min", "max", "size"]).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
