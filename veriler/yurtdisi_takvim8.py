"""Yurt dışı takvim göstergeleri, 3. paket (sanayi üretimi, tüketici güveni).

Kullanım: python3 yurtdisi_takvim8.py ham8.txt cikti.csv cikti.json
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
    "IP": ("Sanayi üretimi, yıllık % değişim", "%", "Sanayi", "OECD (DF_KEI)",
           OECD + "OECD.SDD.STES,DSD_KEI@DF_KEI,4.0/{i}.A.PRVM..BTE..GY?startPeriod={p}&endPeriod={p}",
           "OECD ana ekonomik göstergeler: madencilik, imalat, elektrik-gaz-su (BTE) üretim hacmi endeksinin yıllık ortalamasının bir önceki yıla göre yüzde değişimi."),
    "CC": ("Tüketici güveni, OECD bileşik endeksi (uzun dönem ort.=100)", "endeks", "Güven", "OECD (DF_CLI)",
           OECD + "OECD.SDD.STES,DSD_STES@DF_CLI,4.1/{i}.M.CCICP.IX._Z.AA.IX._Z.H?startPeriod={p}&endPeriod={p}",
           "OECD'nin uyumlaştırdığı bileşik tüketici güveni göstergesi, genlik ayarlı; 100 üstü iyimser, altı kötümser. Ulusal manşet endekslerden (Michigan, Conference Board, GfK vb.) farklıdır."),
}
SERI_NOT = {
    ("IP", "JP"): "Japonya yıllık serisi OECD KEI'de yok; OECD DF_INDSERV yıllık üretim endeksinden (2015=100) bu çalışmada hesaplandı, 2023'e kadar.",
    ("IP", "GB"): "OECD KEI serisi ONS manşet rakamlarından ayrışabilir (örneğin 2020 için -1,13%).",
}
DONEM_NOT = {}
IP_JP = OECD + "OECD.SDD.STES,DSD_STES@DF_INDSERV,4.0/JPN.A.......?startPeriod={p}&endPeriod={p}"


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
        if kod == "IP" and geo == "JP":
            u = IP_JP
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
