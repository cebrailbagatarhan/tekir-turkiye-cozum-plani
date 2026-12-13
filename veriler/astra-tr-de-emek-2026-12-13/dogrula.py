"""Standart Python 3 ile yerel kontrol. --live resmî kaynakları yeniden sorgular."""
import argparse
import csv
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from io import StringIO
from pathlib import Path
import sys
from urllib.request import Request, urlopen

spans = {
    "ILO_EMP15_LFS": (1991, 2025, ["DE"]),
    "ILO_EMP1564_LFS": (2000, 2025, ["TR", "DE"]),
    "ILO_EMP15_M": (1991, 2025, ["TR", "DE"]),
    "OECD_H_YEAR": (1991, 2021, ["TR", "DE"]),
    "ILO_HW_TOTAL": (2005, 2025, ["TR", "DE"]),
    "ILO_GDP_H": (2005, 2025, ["TR", "DE"]),
}
codes = {
    "ILO_EMP15_LFS": "EMP_TEMP_SEX_AGE_NB_A",
    "ILO_EMP1564_LFS": "EMP_TEMP_SEX_AGE_NB_A",
    "ILO_EMP15_M": "EMP_2EMP_SEX_AGE_NB_A",
    "ILO_HW_TOTAL": "HOW_2TOT_SEX_NB_A",
    "ILO_GDP_H": "GDP_2HRW_NOC_NB_A",
    "OECD_H_YEAR": "DF_AVG_ANN_HRS_WKD",
}
iso = {"TR": "TUR", "DE": "DEU"}
parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
parser.add_argument("--stdin", action="store_true")
args = parser.parse_args()
raw = sys.stdin.buffer.read() if args.stdin else Path(__file__).with_name("emek.csv").read_bytes()
rows = list(csv.DictReader(StringIO(raw.decode("utf-8-sig"))))
expected = {(s, c, str(y)) for s, (lo, hi, cs) in spans.items()
            for c in cs for y in range(lo, hi + 1)}
values = {}
for r in rows:
    key = r["series"], r["region"], r["period"]
    if key in values or key not in expected:
        raise ValueError(("Yinelenen veya kapsam dışı anahtar", key))
    if not all(r[k] for k in ("unit", "status", "source", "source_url", "age", "sa",
                              "vintage", "release_or_snapshot", "accessed", "source_code")):
        raise ValueError(("Eksik alan", key))
    number = Decimal(r["value"])
    if not number.is_finite() or number <= 0 or codes[key[0]] != r["dataset"]:
        raise ValueError(("Değer veya kaynak kodu", key))
    values[key] = number
if set(values) != expected:
    raise ValueError(("Eksik gözlem", expected - set(values)))
print("SHA256", sha256(raw).hexdigest())
print("Satır", len(rows), "tekil anahtar", len(values))
print("Ülkeler", dict(Counter(k[1] for k in values)))
print("Seriler", dict(Counter(k[0] for k in values)))
for s, c, year in sorted(values):
    if s in ("ILO_GDP_H", "OECD_H_YEAR") and year == "2005":
        end = "2024" if s == "ILO_GDP_H" else "2021"
        a, b = values[s, c, year], values[s, c, end]
        print(s, c, year, a, end, b, f"{(b/a-1)*100:.2f}%")

def fetch(address):
    request = Request(address, headers={"User-Agent": "tekir-veri-indir/1.0"})
    with urlopen(request, timeout=70) as response:
        return list(csv.DictReader(StringIO(response.read().decode("utf-8-sig"))))

if args.live:
    # Kodlu ILO sorgusunu İngilizce etiketlerle, OECD sorgusunu ülke bazında denetle.
    other = {}
    for cc, country in iso.items():
        for dataset in sorted(set(codes.values())):
            if dataset == "DF_AVG_ANN_HRS_WKD":
                url = ("https://sdmx.oecd.org/public/rest/data/OECD.ELS.SAE,"
                       "DSD_HW@DF_AVG_ANN_HRS_WKD,1.0/" + country +
                       "........_T....?startPeriod=1991&endPeriod=2025&format=csvfile")
                for r in fetch(url):
                    if r["REF_AREA"] != country or r["WORKER_STATUS"] != "_T":
                        continue
                    key = "OECD_H_YEAR", cc, r["TIME_PERIOD"]
                    if key in expected:
                        if key in other:
                            raise ValueError(("Kaynakta yinelenen anahtar", key))
                        other[key] = Decimal(r["OBS_VALUE"])
                continue
            url = ("https://rplumber.ilo.org/data/indicator/?id=" + dataset +
                   "&ref_area=" + country + "&format=.csv&type=label&lang=en")
            for r in fetch(url):
                if r.get("sex.label", "Total") != "Total":
                    continue
                for series, code in codes.items():
                    if code != dataset:
                        continue
                    if series.startswith("ILO_EMP"):
                        age = "15-64" if series == "ILO_EMP1564_LFS" else "15+"
                        if r["classif1.label"] != "Age (Youth, adults): " + age:
                            continue
                    key = series, cc, r["time"]
                    if key in expected:
                        if key in other:
                            raise ValueError(("Kaynakta yinelenen anahtar", key))
                        other[key] = Decimal(r["obs_value"])
    diff = [(k, v, other.get(k)) for k, v in values.items() if v != other.get(k)]
    print("Canlı kaynak", len(other), "fark", len(diff))
    if diff:
        print("İlk farklar", diff[:10])
        sys.exit(1)
