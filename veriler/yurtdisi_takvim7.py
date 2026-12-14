"""Yurt dışı takvim göstergeleri, 2. paket (faiz, işsizlik, yıllık TÜFE, yıllık GSYH).

Kullanım: python3 yurtdisi_takvim7.py ham7.txt cikti.csv cikti.json
Ham dosya biçimi (her satır bir seri):
  KOD|GEO|baslangic|frekans|degerler|ek
  - frekans M (YYYY-MM) ya da A (YYYY)
  - degerler virgüllü liste ya da "RLE;N=<ay sayısı>;idx:deger,..." (değişim noktaları)
  - ek alanında "bosluk=YYYY-MM..YYYY-MM,..." verilirse bu aylar atlanır (değer yok).
"""
import csv, json, sys
from collections import defaultdict

ham, out_csv, out_json = sys.argv[1:4]

BOLGE = {"US": "ABD", "JP": "Japonya", "XM": "Euro Bölgesi", "GB": "Birleşik Krallık",
         "CA": "Kanada", "AU": "Avustralya", "CN": "Çin"}
ISO3 = {"US": "USA", "JP": "JPN", "GB": "GBR", "CA": "CAN", "AU": "AUS", "CN": "CHN"}

OECD = "https://sdmx.oecd.org/public/rest/data/"
META = {
    "CBPOL": ("Merkez bankası politika faizi (ay sonu)", "%", "Faiz", "BIS (WS_CBPOL)",
              "https://stats.bis.org/api/v1/data/WS_CBPOL/M.{g}/all?detail=dataonly&format=sdmx-json&startPeriod={p}&endPeriod={p}",
              "BIS merkez bankası politika faizleri, aylık seri ay sonundaki geçerli oran. Karar günleri değil, her ayın son günündeki oran."),
    "UNE": ("İşsizlik oranı (mevsimsellikten arındırılmış)", "% işgücü", "İşgücü", "OECD (DF_IALFS_UNE_M)",
            OECD + "OECD.SDD.TPS,DSD_LFS@DF_IALFS_UNE_M,1.0/{i}..._Z.Y._T.Y_GE15..M?startPeriod={p}&endPeriod={p}",
            "OECD uluslararası karşılaştırmalı işsizlik oranı, 15 yaş ve üstü, mevsimsellikten arındırılmış."),
    "CPI": ("TÜFE yıllık değişim (yıllık ortalama)", "%", "Enflasyon", "OECD (DF_PRICES_ALL)",
            OECD + "OECD.SDD.TPS,DSD_PRICES@DF_PRICES_ALL,1.0/{i}.A.N.CPI.PA._T.N.GY?startPeriod={p}&endPeriod={p}",
            "Ulusal TÜFE'nin yıllık ortalamasının bir önceki yıla göre yüzde değişimi (aylık yıllık enflasyon değil)."),
    "GDP": ("Reel GSYH büyümesi (yıllık)", "%", "Büyüme", "Dünya Bankası (WDI NY.GDP.MKTP.KD.ZG)",
            "https://api.worldbank.org/v2/country/{i}/indicator/NY.GDP.MKTP.KD.ZG?format=json&date={p}",
            "Sabit fiyatlarla GSYH'nin bir önceki yıla göre yüzde değişimi, ulusal hesaplara dayanır."),
}
SERI_NOT = {
    ("CBPOL", "US"): "Yaklaşık 1982 öncesi efektif federal fon oranı, sonrası hedef oran (2008'den beri hedef aralığın orta noktası).",
    ("CBPOL", "XM"): "ECB ana refinansman oranı (1999-2026).",
    ("CBPOL", "JP"): "BIS'te sıfır faiz ve miktarsal genişleme dönemlerinde (1999-03..2000-07, 2001-04..2006-02, 2013-05..2016-08) politika faizi yok; bu aylar boş bırakıldı. 1995 öncesi iskonto oranı, sonrası gecelik çağrı oranı hedefi.",
    ("CBPOL", "GB"): "İngiltere Merkez Bankası (BoE) Bank Rate.",
    ("CBPOL", "CA"): "1996 öncesi banka oranı, sonrası gecelik faiz hedefi; ilk yıllarda haftalık ihale oranına bağlı dalgalıdır.",
    ("CBPOL", "AU"): "Yaklaşık 1990 öncesi piyasa gecelik nakit oranı (aylık sıçramalar olabilir), sonrası RBA nakit oranı hedefi.",
    ("CBPOL", "CN"): "Çin Halk Bankası: 2019'a kadar 1 yıllık kredi faizi, sonrası 1 yıllık kredi piyasa faizi (LPR).",
    ("UNE", "GB"): "Birleşik Krallık verisi üç aylık hareketli ortalamadır; OECD dönemin orta ayına atar.",
    ("UNE", "CA"): "1975-12'de seri kırılması var (OECD bayrağı B).",
    ("CPI", "JP"): "2021-2025 OECD'nin COICOP 2018 veri setinden; 2019-2020 iki sette aynı.",
    ("CPI", "GB"): "1988'de seri kırılması var (OECD bayrağı B); 1989 öncesi RPI tabanlı tarihî seri.",
    ("CPI", "US"): "2025 yıllık değeri OECD'de henüz yayımlanmamış.",
}
DONEM_NOT = {
    ("UNE", "CA", "1975-12"): "Seri kırılması (OECD bayrağı B).",
    ("CPI", "GB", "1988"): "Seri kırılması (OECD bayrağı B).",
}
CPI_JP_2018 = OECD + "OECD.SDD.TPS,DSD_PRICES_COICOP2018@DF_PRICES_C2018_ALL,1.0/JPN.A.N.CPI.PA._T.N.GY?startPeriod={p}&endPeriod={p}"


def ay_ileri(y, m):
    m += 1
    return (y + 1, 1) if m > 12 else (y, m)


def aylar(start, n, gaps):
    y, m = map(int, start.split("-"))
    out = []
    while len(out) < n:
        p = f"{y}-{m:02d}"
        if not any(a <= p <= b for a, b in gaps):
            out.append(p)
        y, m = ay_ileri(y, m)
    return out


def rle(s):
    parts = s.split(";")
    n = int(parts[1][2:])
    pts = [(int(a), b) for a, b in (x.split(":") for x in parts[2].split(","))]
    assert pts[0][0] == 0
    out, j = [], 0
    for i in range(n):
        if j + 1 < len(pts) and pts[j + 1][0] == i:
            j += 1
        out.append(pts[j][1])
    return out


rows = []
for line in open(ham, encoding="utf-8"):
    if line.startswith("#") or not line.strip():
        continue
    p = line.rstrip("\n").split("|")
    kod, geo, start, freq, vals = p[:5]
    ek = p[5] if len(p) > 5 else ""
    gaps = []
    if ek.startswith("bosluk="):
        gaps = [tuple(x.split("..")) for x in ek[7:].split(",")]
    vs = rle(vals) if vals.startswith("RLE;") else vals.split(",")
    if freq == "M":
        pers = aylar(start, len(vs), gaps)
    else:
        pers = [str(int(start) + i) for i in range(len(vs))]
    ad, birim, tema, src, url, not0 = META[kod]
    for per, v in zip(pers, vs):
        if v == "":
            continue
        u = url
        if kod == "CPI" and geo == "JP" and int(per) >= 2021:
            u = CPI_JP_2018
        notes = [n for n in (not0, SERI_NOT.get((kod, geo), ""), DONEM_NOT.get((kod, geo, per), "")) if n]
        rows.append({"indicator": ad, "region": BOLGE[geo], "period": per, "value": float(v), "unit": birim,
                     "status": "gerçekleşme", "source": src,
                     "source_url": u.format(g=geo, i=ISO3.get(geo, geo), p=per),
                     "note": " ".join(notes), "tema": tema, "_k": kod})

order = list(META)
ro = list(BOLGE.values())
rows.sort(key=lambda r: (order.index(r["_k"]), ro.index(r["region"]), r["period"]))
for r in rows:
    del r["_k"]
cols = ["indicator", "region", "period", "value", "unit", "status", "source", "source_url", "note", "tema"]
with open(out_csv, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(rows)
json.dump(rows, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
s = defaultdict(list)
for r in rows:
    s[(r["indicator"], r["region"])].append(r["period"])
for k, v in s.items():
    print(len(v), v[0], v[-1], k)
print(len(rows))
