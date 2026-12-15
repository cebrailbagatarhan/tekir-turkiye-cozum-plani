#!/usr/bin/env python3
"""Eğitim paketi (15 Aralık 2026).

Çıktı: veriler/claude-egitim-2026-12-15.csv / .json (takvim paketleriyle aynı şema)
Kullanım: python3 analiz/egitim_veri.py          (kaynaklardan indirir)
          python3 analiz/egitim_veri.py --isle   (yalnız veriler/ham/egitim/ içeriğinden)

Kapsam: Türkiye, takvim paketlerindeki 18 ülke, Euro Bölgesi, OECD üyeleri ve Dünya (kaynakta varsa).
Kaynaklar (kamuya açık):
- Dünya Bankası WDI (UNESCO İstatistik Enstitüsü kaynaklı): okullaşma, tamamlama, öğretmen başına öğrenci,
  eğitim harcaması, okur-yazarlık, okul dışı çocuk, eğitim düzeyi, zorunlu eğitim süresi.
- Our World in Data grapher: PISA ortalama puanları (OECD), ortalama ve beklenen okullaşma yılı (UNDP İGE),
  uzun dönem ortalama okullaşma yılı (Barro-Lee 2015; Lee-Lee 2016), öğrenmeye göre düzeltilmiş okullaşma yılı
  (Dünya Bankası İnsan Sermayesi Endeksi).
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
HAM = KOK / "veriler" / "ham" / "egitim"
CIKTI = KOK / "veriler" / "claude-egitim-2026-12-15"
AD3 = {"TUR": "Türkiye", "USA": "ABD", "EMU": "Euro Bölgesi", "DEU": "Almanya", "FRA": "Fransa", "ITA": "İtalya",
       "ESP": "İspanya", "GBR": "Birleşik Krallık", "JPN": "Japonya", "CHN": "Çin", "CAN": "Kanada", "AUS": "Avustralya",
       "CHE": "İsviçre", "NZL": "Yeni Zelanda", "KOR": "Güney Kore", "IND": "Hindistan", "BRA": "Brezilya", "MEX": "Meksika",
       "ZAF": "Güney Afrika", "RUS": "Rusya", "OED": "OECD üyeleri", "WLD": "Dünya"}
AD_OWID = {"Turkey": "TUR", "United States": "USA", "Germany": "DEU", "France": "FRA", "Italy": "ITA", "Spain": "ESP",
           "United Kingdom": "GBR", "Japan": "JPN", "China": "CHN", "Canada": "CAN", "Australia": "AUS", "Switzerland": "CHE",
           "New Zealand": "NZL", "South Korea": "KOR", "India": "IND", "Brazil": "BRA", "Mexico": "MEX",
           "South Africa": "ZAF", "Russia": "RUS", "World": "WLD", "OECD countries": "OED"}
WDI = {
    "SE.PRE.ENRR": ("Okul öncesi brüt okullaşma oranı", "%", "Okullaşma"),
    "SE.PRM.ENRR": ("İlkokul brüt okullaşma oranı", "%", "Okullaşma"),
    "SE.PRM.NENR": ("İlkokul net okullaşma oranı", "%", "Okullaşma"),
    "SE.SEC.ENRR": ("Ortaöğretim brüt okullaşma oranı", "%", "Okullaşma"),
    "SE.SEC.NENR": ("Ortaöğretim net okullaşma oranı", "%", "Okullaşma"),
    "SE.TER.ENRR": ("Yükseköğretim brüt okullaşma oranı", "%", "Okullaşma"),
    "SE.ENR.PRSC.FM.ZS": ("Cinsiyet eşitliği endeksi, ilk ve ortaöğretim brüt okullaşma (kız/erkek)", "oran", "Okullaşma"),
    "SE.PRM.UNER.ZS": ("Okul dışındaki ilkokul çağı çocuklar", "% ilgili yaş grubu", "Okullaşma"),
    "SE.PRM.CMPT.ZS": ("İlkokul tamamlama oranı", "% ilgili yaş grubu", "Tamamlama ve eğitim düzeyi"),
    "SE.SEC.CMPT.LO.ZS": ("Ortaokul (alt ortaöğretim) tamamlama oranı", "% ilgili yaş grubu", "Tamamlama ve eğitim düzeyi"),
    "SE.SEC.CUAT.UP.ZS": ("En az lise mezunu nüfus, 25+ yaş", "%", "Tamamlama ve eğitim düzeyi"),
    "SE.TER.CUAT.BA.ZS": ("En az lisans mezunu nüfus, 25+ yaş", "%", "Tamamlama ve eğitim düzeyi"),
    "SE.ADT.LITR.ZS": ("Yetişkin okur-yazarlık oranı, 15+ yaş", "%", "Tamamlama ve eğitim düzeyi"),
    "SE.COM.DURS": ("Zorunlu eğitim süresi", "yıl", "Tamamlama ve eğitim düzeyi"),
    "SE.PRM.ENRL.TC.ZS": ("Öğretmen başına öğrenci, ilkokul", "öğrenci", "Kaynaklar"),
    "SE.SEC.ENRL.TC.ZS": ("Öğretmen başına öğrenci, ortaöğretim", "öğrenci", "Kaynaklar"),
    "SE.XPD.TOTL.GD.ZS": ("Kamu eğitim harcaması, GSYH %", "% GSYH", "Kaynaklar"),
    "SE.XPD.TOTL.GB.ZS": ("Kamu eğitim harcaması, toplam kamu harcamasının %", "%", "Kaynaklar"),
}
OWID_G = "https://ourworldindata.org/grapher/{q}&csvType=full&useColumnShortNames=false"
GRAF = {  # dosya: (sorgu, gösterge, birim, kaynak, tema)
    "pisa_matematik.csv": ("academic-performance.csv?sex=both&subject=mathematics", "PISA ortalama puanı, matematik", "puan",
                           "OECD PISA (Our World in Data üzerinden)", "Öğrenme düzeyi"),
    "pisa_okuma.csv": ("academic-performance.csv?sex=both&subject=reading", "PISA ortalama puanı, okuma", "puan",
                       "OECD PISA (Our World in Data üzerinden)", "Öğrenme düzeyi"),
    "pisa_fen.csv": ("academic-performance.csv?sex=both&subject=science", "PISA ortalama puanı, fen", "puan",
                     "OECD PISA (Our World in Data üzerinden)", "Öğrenme düzeyi"),
    "lays.csv": ("years-of-schooling.csv?level=all&metric_type=learning_adjusted_years_schooling&sex=both",
                 "Öğrenmeye göre düzeltilmiş okullaşma yılı (LAYS)", "yıl",
                 "Dünya Bankası İnsan Sermayesi Endeksi (Our World in Data üzerinden)", "Öğrenme düzeyi"),
    "undp_ortalama_okul_yili.csv": ("years-of-schooling.csv?level=all&metric_type=average_years_schooling&sex=both",
                                    "Ortalama okullaşma yılı, 25+ yaş", "yıl", "UNDP İnsani Gelişme Raporu (Our World in Data üzerinden)",
                                    "Okullaşma yılı"),
    "undp_beklenen_okul_yili.csv": ("years-of-schooling.csv?level=all&metric_type=expected_years_schooling&sex=both",
                                    "Beklenen okullaşma yılı (okula başlayan çocuk için)", "yıl",
                                    "UNDP İnsani Gelişme Raporu (Our World in Data üzerinden)", "Okullaşma yılı"),
    "barro_lee_uzun_donem.csv": ("mean-years-of-schooling-long-run.csv?v=1", "Ortalama okullaşma yılı, 15–64 yaş (uzun dönem)", "yıl",
                                 "Barro-Lee (2015), Lee-Lee (2016) (Our World in Data üzerinden)", "Okullaşma yılı"),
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
    pd.concat([wb_toplu(i, AD3) for i in WDI]).to_csv(HAM / "wdi_egitim.csv", index=False)
    for f, (q, *_) in GRAF.items():
        out = subprocess.run(["curl", "-sS", "-L", "-m", "120", OWID_G.format(q=q)], capture_output=True, check=True).stdout
        d = pd.read_csv(io.BytesIO(out))
        d[d.Entity.isin(AD_OWID)].to_csv(HAM / f, index=False)
        time.sleep(3)


def main():
    rows = []
    w = pd.read_csv(HAM / "wdi_egitim.csv")
    for r in w.itertuples(index=False):
        ad, unit, tema = WDI[r.gosterge]
        rows.append(dict(indicator=ad, region=AD3[r.ulke], period=str(int(r.yil)), value=round(float(r.deger), 3), unit=unit,
                         status="gerçekleşme", source="Dünya Bankası (WDI)", source_url="https://data.worldbank.org/",
                         note=r.gosterge, tema=tema))
    for f, (q, ad, unit, src, tema) in GRAF.items():
        d = pd.read_csv(HAM / f)
        col = d.columns[3]
        for r in d.dropna(subset=[col]).itertuples(index=False):
            yil = int(r.Year)
            # Barro-Lee/Lee-Lee: 2010 sonrası projeksiyondur
            st = "projeksiyon" if f.startswith("barro_lee") and yil > 2010 else "gerçekleşme"
            rows.append(dict(indicator=ad, region=AD3[AD_OWID[r.Entity]], period=str(yil), value=round(float(r[3]), 3),
                             unit=unit, status=st, source=src, source_url="https://ourworldindata.org/grapher/" + q.split(".csv")[0],
                             note=q.split("?")[0].replace(".csv", "") + (" " + q.split("?")[1] if "?" in q and "v=1" not in q else ""),
                             tema=tema))
    rows.sort(key=lambda r: (r["tema"], r["indicator"], r["region"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]), quoting=csv.QUOTE_NONNUMERIC)
        wr.writeheader()
        wr.writerows(rows)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Eğitim: okullaşma, tamamlama, PISA, okullaşma yılı, eğitim harcaması", "tarih": "2026-12-15", "satir": len(rows), "sema": list(rows[0]), "veri": rows},
        ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    df = pd.DataFrame(rows)
    print(len(df), "satır")
    print(df.groupby(["tema", "indicator"]).agg(bolge=("region", "nunique"), ilk=("period", "min"),
                                                 son=("period", "max")).to_string())


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        indir()
    main()
