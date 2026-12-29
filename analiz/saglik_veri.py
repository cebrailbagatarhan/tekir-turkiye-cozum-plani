#!/usr/bin/env python3
"""Sağlık paketi (15 Aralık 2026).

Çıktı: veriler/claude-saglik-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/saglik_veri.py          (Dünya Bankası'ndan indirir)
          python3 analiz/saglik_veri.py --isle   (yalnız veriler/ham/saglik/ içeriğinden)

Kapsam: Türkiye, takvim paketlerindeki 18 ülke, Euro Bölgesi, OECD üyeleri ve Dünya.
Kaynak: Dünya Bankası WDI (WHO Küresel Sağlık Harcamaları veri tabanı, WHO GHO, BM IGME, MMEIG, WHO/UNICEF
aşılama tahminleri kaynaklı). Doğuşta yaşam beklentisi ve bebek ölüm hızı PR #30'da olduğu için alınmadı.
UHC hizmet kapsama endeksi (SH.UHC.SRVS.CV.XD) alınmadı: 15.12.2026 indirmesinde 0–100 ölçeği dışında (1.292–4.668).
"""
import csv
import io
import json
import pathlib
import subprocess
import sys
import time
import zipfile

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "saglik"
CIKTI = KOK / "veriler" / "claude-saglik-2026-12-15"
AD3 = {"TUR": "Türkiye", "USA": "ABD", "EMU": "Euro Bölgesi", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
       "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
       "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya", "OED": "OECD üyeleri", "WLD": "Dünya"}
WDI = {
    "SH.XPD.CHEX.GD.ZS": ("Cari sağlık harcaması, GSYH %", "% GSYH", "Harcama"),
    "SH.XPD.CHEX.PC.CD": ("Kişi başı cari sağlık harcaması", "ABD doları (cari)", "Harcama"),
    "SH.XPD.CHEX.PP.CD": ("Kişi başı cari sağlık harcaması, SAGP", "uluslararası $ (cari SAGP)", "Harcama"),
    "SH.XPD.GHED.CH.ZS": ("Kamu sağlık harcaması, cari sağlık harcamasının %", "%", "Harcama"),
    "SH.XPD.GHED.GE.ZS": ("Kamu sağlık harcaması, toplam kamu harcamasının %", "%", "Harcama"),
    "SH.XPD.OOPC.CH.ZS": ("Cepten sağlık harcaması, cari sağlık harcamasının %", "%", "Harcama"),
    "SH.MED.PHYS.ZS": ("Hekim sayısı", "1.000 kişi başına", "Kapasite"),
    "SH.MED.NUMW.P3": ("Hemşire ve ebe sayısı", "1.000 kişi başına", "Kapasite"),
    "SH.MED.BEDS.ZS": ("Hastane yatağı", "1.000 kişi başına", "Kapasite"),
    "SH.STA.BRTC.ZS": ("Sağlık personeli eşliğinde doğum", "% doğum", "Kapasite"),
    "SH.IMM.IDPT": ("DTP3 aşılama oranı, 12–23 ay", "%", "Kapasite"),
    "SH.IMM.MEAS": ("Kızamık aşılama oranı, 12–23 ay", "%", "Kapasite"),
    "SH.DYN.MORT": ("Beş yaş altı ölüm hızı", "1.000 canlı doğumda", "Sonuçlar"),
    "SH.DYN.NMRT": ("Yenidoğan ölüm hızı", "1.000 canlı doğumda", "Sonuçlar"),
    "SH.STA.MMRT": ("Anne ölüm oranı (model tahmini)", "100.000 canlı doğumda", "Sonuçlar"),
    "SP.DYN.AMRT.MA": ("Yetişkin ölüm hızı, erkek (15–60 yaş)", "1.000 yetişkinde", "Sonuçlar"),
    "SP.DYN.AMRT.FE": ("Yetişkin ölüm hızı, kadın (15–60 yaş)", "1.000 yetişkinde", "Sonuçlar"),
    "SH.DYN.NCOM.ZS": ("Bulaşıcı olmayan hastalıklardan erken ölüm olasılığı (30–70 yaş)", "%", "Sonuçlar"),
    "SH.STA.SUIC.P5": ("İntihar ölüm hızı", "100.000 kişide", "Sonuçlar"),
    "SH.STA.TRAF.P5": ("Trafik kazası ölüm hızı", "100.000 kişide", "Sonuçlar"),
    "SH.STA.AIRP.P5": ("Hava kirliliğine bağlı ölüm hızı (yaşa göre standart)", "100.000 kişide", "Sonuçlar"),
    "SH.TBS.INCD": ("Tüberküloz insidansı", "100.000 kişide", "Sonuçlar"),
    "SH.HIV.INCD.TL.P3": ("Yeni HIV enfeksiyonu, 15–49 yaş", "1.000 enfekte olmayan kişide", "Sonuçlar"),
    "SH.PRV.SMOK": ("Tütün kullanımı yaygınlığı, 15+ yaş", "%", "Risk etkenleri"),
    "SH.ALC.PCAP.LI": ("Kişi başı alkol tüketimi, 15+ yaş", "litre saf alkol", "Risk etkenleri"),
    "SH.STA.DIAB.ZS": ("Diyabet yaygınlığı, 20–79 yaş", "%", "Risk etkenleri"),
}
WB = "https://api.worldbank.org/v2/en/indicator/{i}?downloadformat=csv"


def wb_toplu(kod, ulkeler, deneme=4):
    """WDI göstergesini toplu CSV (zip) olarak indirir; uzun biçim döndürür. (JSON API sık zaman aşımına düşüyor.)"""
    for k in range(deneme):
        try:
            zb = subprocess.run(["curl", "-sS", "-L", "-m", "120", WB.format(i=kod)], capture_output=True, check=True).stdout
            with zipfile.ZipFile(io.BytesIO(zb)) as z:
                ad = next(n for n in z.namelist() if n.startswith("API_"))
                d = pd.read_csv(z.open(ad), skiprows=4)
            break
        except Exception:
            if k == deneme - 1:
                raise
            time.sleep(10 * (k + 1))
    d = d[d["Country Code"].isin(ulkeler)]
    yil = [c for c in d.columns if c.isdigit()]
    u = d.melt(id_vars=["Country Code"], value_vars=yil, var_name="yil", value_name="deger").dropna()
    u = u.rename(columns={"Country Code": "ulke"})
    u.insert(1, "gosterge", kod)
    return u[["ulke", "gosterge", "yil", "deger"]].sort_values(["ulke", "yil"])


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    pd.concat([wb_toplu(i, AD3) for i in WDI]).to_csv(HAM / "wdi_saglik.csv", index=False)


def main():
    rows = []
    w = pd.read_csv(HAM / "wdi_saglik.csv")
    for r in w.itertuples(index=False):
        ad, unit, tema = WDI[r.gosterge]
        rows.append(dict(indicator=ad, region=AD3[r.ulke], period=str(int(r.yil)), value=round(float(r.deger), 3), unit=unit,
                         status="gerçekleşme", source="Dünya Bankası (WDI)", source_url="https://data.worldbank.org/",
                         note=r.gosterge, tema=tema))
    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        wr.writeheader()
        wr.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Sağlık: harcama, kapasite, ölüm hızları ve risk etkenleri (WDI)", "tarih": "2026-12-15", "satir": len(rows), "sema": list(rows[0]), "veri": rows},
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby(["tema", "indicator"]).agg(bolge=("region", "nunique"), ilk=("period", "min"),
                                                 son=("period", "max")).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
