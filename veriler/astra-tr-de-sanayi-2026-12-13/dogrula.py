"""Python 3.9+ ile bu dizinde python3 dogrula.py [--live] çalıştırın."""
import argparse
import csv
import hashlib
import io
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path
from urllib.request import Request, urlopen

# İlk derleme Eurostat JSON-stat. Bu denetim SDMX-TSV verisini bağımsız okur.
streams = {
    "nama_10_an6": "A.CLV_I20+PD20_NAC.N11MG+N1131G.DE+TR",
    "nama_10_a10": "A.CLV_I20+PD20_NAC.C.B1G.DE+TR",
    "sts_inpr_a": "A.PRD.C.CA.I21.DE+TR",
    "env_ac_pefa04": "A.C.NETDOM_EUSE.TJ.DE+TR",
}
config = {
    "INV": ("nama_10_an6", "A.CLV_I20.N11MG", 2009, 2025),
    "TRANS": ("nama_10_an6", "A.CLV_I20.N1131G", 2009, 2025),
    "INV_P": ("nama_10_an6", "A.PD20_NAC.N11MG", 2009, 2025),
    "GVA": ("nama_10_a10", "A.CLV_I20.C.B1G", 1995, 2025),
    "GVA_P": ("nama_10_a10", "A.PD20_NAC.C.B1G", 1995, 2025),
    "IPI": ("sts_inpr_a", "A.PRD.C.CA.I21", 1991, 2025),
    "ENERGY": ("env_ac_pefa04", "A.C.NETDOM_EUSE.TJ", 2017, 2023),
    "INT": (None, None, 2017, 2023),
}
parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true", help="Dört resmî tabloyu yeniden oku")
parser.add_argument("--stdin", action="store_true", help="CSV içeriğini standart girdiden oku")
args = parser.parse_args()
raw = sys.stdin.buffer.read() if args.stdin else Path(__file__).with_name("sanayi.csv").read_bytes()
expected = {(s,c,y) for s,(_,_,a,b) in config.items()
            for c in ["TR","DE"] for y in range(a,b+1)}
obs = {}
for r in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
    k = s,c,y = r["series"], r["region"], int(r["period"])
    if k in obs or k not in expected:
        raise ValueError(("Yinelenen veya beklenmeyen satır", k))
    if not all(r[n] for n in ("value","indicator","unit","source","source_url","status",
                              "updated","adjustment","selection","accessed","dataset")):
        raise ValueError(("Eksik alan", k))
    if s != "INT" and (r["dataset"],r["selection"]) != config[s][:2]:
        raise ValueError(("Boyutlar", k))
    v = Decimal(r["value"])
    if not v.is_finite() or v <= 0 or r["flag"] not in ("","p"):
        raise ValueError(("Değer/bayrak", k))
    if s == "INT" and not r["second_source_url"]:
        raise ValueError(("Payda kaynağı eksik", k))
    obs[k] = (v,r["flag"])
if expected != set(obs):
    raise ValueError(("Eksik hücre", expected-set(obs)))
print("SHA256", hashlib.sha256(raw).hexdigest())
print("Tekil", len(obs), "seri", dict(Counter(k[0] for k in obs)))
print("Ülke", dict(Counter(k[1] for k in obs)), "bayrak", dict(Counter(v[1] for v in obs.values())))
def value(s,c,y):
    return obs[s,c,y][0]

for c in ("TR","DE"):
    for y in range(2017,2024):
        num = value("ENERGY",c,y) * value("GVA",c,2020)
        den = value("GVA",c,y) * value("ENERGY",c,2020)
        calculated = (100*num/den).quantize(Decimal("0.000001"))
        source_flags = {obs[a,c,t][1] for a in ("ENERGY","GVA") for t in (2020,y)}
        if (calculated,"p" if "p" in source_flags else "") != obs["INT",c,y]:
            raise ValueError(("Türetilen satırda fark",c,y))
    for s,a,b in [("INV",2019,2025),("INV",2024,2025),("TRANS",2024,2025),
                  ("GVA",2019,2025),("IPI",2019,2025),
                  ("ENERGY",2017,2023),("GVA",2017,2023),("INT",2017,2023)]:
        print(c,s,a,b,f"{100*(value(s,c,b)/value(s,c,a)-1):.2f}%")
print("Türetilen 14 değer ve bayrak doğrulandı.")

if args.live:
    index = {(t,code):s for s,(t,code,_,_) in config.items() if t}
    ref = {}
    for table,dims in streams.items():
        addr = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
                + table + "/" + dims + "?format=TSV")
        request = Request(addr, headers={"User-Agent":"tekir-veri-indir/1.0"})
        with urlopen(request,timeout=90) as response:
            body = response.read().decode("utf-8-sig")
        tab = csv.reader(io.StringIO(body), delimiter="\t")
        header = next(tab)
        years = [int(x.strip()) for x in header[1:]]
        for row in tab:
            if not row:
                continue
            *parts,c = row[0].strip().split(",")
            s = index.get((table,".".join(parts)))
            if not s:
                continue
            for year,cell in zip(years,row[1:]):
                k = s,c,year
                tokens = cell.split()
                if k not in expected or not tokens or tokens[0] == ":":
                    continue
                if k in ref:
                    raise ValueError(("Kaynakta tekrar",k))
                ref[k] = (Decimal(tokens[0])," ".join(tokens[1:]))
    diff = [(k,v,ref.get(k)) for k,v in obs.items() if k[0]!="INT" and ref.get(k)!=v]
    print("SDMX hücre",len(ref),"değer veya bayrak farkı",len(diff))
    if diff:
        print(diff[:12])
        sys.exit(1)
