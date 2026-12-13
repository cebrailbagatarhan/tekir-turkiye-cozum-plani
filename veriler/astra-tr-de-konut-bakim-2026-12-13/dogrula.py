"""Python 3.9+ ile çalıştırın. Yayımlayıcı revizyonları fark olarak raporlanır."""
import csv
import io
import json
import time
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from urllib.request import Request, urlopen

EU = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
WB = "https://api.worldbank.org/v2/country/"
OE = "https://sdmx.oecd.org/public/rest/data/OECD.ECO.MPD,DSD_AN_HOUSE_PRICES@DF_HOUSE_PRICES,1.0/"
SERIES = [
    ["konut","yuk40","ilc_lvho07c","A.PC.RENT_MKT","% kişi","EU-SILC"],
    ["konut","gider","ilc_mded01","A.TOTAL.TOTAL.PC","% gelir","EU-SILC"],
    ["konut","kira","ilc_mded02","A.TOTAL.TOTAL.PC","% gelir","EU-SILC"],
    ["konut","izin","sts_cobp_a","A.BPRM_DW.CPA_F41001_X_410014.NSA.THS","bin konut","ruhsat"],
    ["konut","izin21","sts_cobp_a","A.BPRM_DW.CPA_F41001_X_410014.NSA.I21","2021=100","ruhsat"],
    ["demografi","bakim1","tepsr_sp210","A.PC.H_GE1.Y_LT3","% 0–2 yaş","EU-SILC"],
    ["demografi","bakim30","ilc_caindformal","A.Y_LT3.H_GE30.PC","% 0–2 yaş","EU-SILC"],
    ["demografi","yas0","demo_pjan","A.NR.Y_LT1.T","kişi","1 Ocak nüfusu"],
    ["demografi","yas1","demo_pjan","A.NR.Y1.T","kişi","1 Ocak nüfusu"],
    ["demografi","yas2","demo_pjan","A.NR.Y2.T","kişi","1 Ocak nüfusu"],
    ["demografi","yas80","demo_pjanind","A.PC_Y80_MAX","% nüfus","1 Ocak nüfusu"],
]
WDI = ["SP.POP.0014.TO.ZS","SP.POP.1564.TO.ZS","SP.POP.65UP.TO.ZS","SP.POP.DPND.OL","SP.DYN.TFRT.IN"]
PRICES = ["RHP", "HPI", "RPI", "HPI_RPI"]
ISO = {"DE": "DEU", "TR": "TUR"}


def get(address):
    for attempt in range(3):
        try:
            request = Request(address, headers={"User-Agent": "tekir-veri-indir/1.0"})
            with urlopen(request, timeout=55) as response:
                return response.read().decode("utf-8-sig")
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def read_eurostat(spec):
    _, code, table, dims, _, _ = spec
    address = EU + table + "/" + dims + ".DE+TR?format=TSV"
    data = csv.reader(io.StringIO(get(address)), delimiter="\t")
    years = [s.strip() for s in next(data)[1:]]
    for row in data:
        key = row[0].split(",")
        assert ".".join(key[:-1]) == dims, key
        for year, cell in zip(years, row[1:]):
            parts = cell.split()
            if parts and parts[0] != ":":
                yield (code, key[-1], year), (parts[0], "".join(parts[1:]))


def read_wdi(pair):
    country, code = pair
    address = WB + ISO[country] + "/indicator/" + code + "?format=json&per_page=120&source=2"
    header, rows = json.loads(get(address), parse_float=str)
    assert header["pages"] == 1 and header["sourceid"] == "2"
    for r in rows:
        assert r["indicator"]["id"] == code and r["countryiso3code"] == ISO[country]
        if r["value"] is not None:
            yield (code, country, r["date"]), (str(r["value"]), r["obs_status"])


def read_oecd(country):
    address = OE + ISO[country] + ".A..?endPeriod=2025&format=csvfile"
    for r in csv.DictReader(io.StringIO(get(address))):
        if r["MEASURE"] in PRICES:
            assert r["REF_AREA"] == ISO[country] and r["FREQ"] == "A"
            assert r["BASE_PER"] == "2015" and r["UNIT_MEASURE"] == "IX"
            assert r["ADJUSTMENT"] == "S" and r["UNIT_MULT"] == "0", r
            yield (r["MEASURE"], country, r["TIME_PERIOD"]), (r["OBS_VALUE"], r["OBS_STATUS"])


def fetch(job):
    fn, args = job
    return list(fn(args))


jobs = [(read_eurostat, s) for s in SERIES]
jobs += [(read_wdi, (g, c)) for g in ISO for c in WDI]
jobs += [(read_oecd, g) for g in ISO]


def verify():
    if not __debug__:
        raise RuntimeError("Python -O kullanmayın.")
    root = Path(__file__).resolve().parent
    actual = {}
    counts = {}
    for topic in ("konut", "demografi"):
        data = (root / (topic + ".csv")).read_text(encoding="utf-8")
        rows = list(csv.DictReader(io.StringIO(data)))
        counts[topic] = len(rows)
        for row in rows:
            code, g, year = row["series"], row["region"], row["period"]
            key = code, g, year
            assert key not in actual and g in ISO and int(year) <= 2025, key
            assert row["accessed"] == "2026-12-13"
            value = Decimal(row["value"])
            assert value.is_finite() and value >= 0, key
            if code in PRICES:
                assert topic == "konut" and row["source"] == "OECD"
                assert row["source_url"].startswith(OE)
                assert row["adjustment"] == "S" and row["unit"] == "2015=100"
            elif code in WDI:
                assert topic == "demografi" and row["source"] == "WDI"
                assert row["source_url"].endswith("/" + code)
                assert row["updated"] == "2026-11-11"
            else:
                group, _, table, dims, unit, status = next(s for s in SERIES if s[1] == code)
                assert group == topic and row["unit"] == unit and row["source"] == "Eurostat"
                assert "/" + table + "/" in row["source_url"]
                assert row["adjustment"] == ("NSA" if ".NSA." in dims else "")
                assert row["status"] == ("tahmin" if row["flag"] == "e" else status)
            actual[key] = value, row["flag"]

    assert counts == {"konut": 398, "demografi": 1057}, counts
    source = {}
    with ThreadPoolExecutor(5) as pool:
        for result in pool.map(fetch, jobs):
            for key, (v, f) in result:
                assert key not in source, key
                source[key] = Decimal(v), f

    # Kaynakların ortak yıllarını CSV'den bağımsız kur.
    skip = {(WDI[2], "TR"), (WDI[4], "TR")}
    common = {k for k in source if int(k[2]) <= 2025
              and all((k[0], g, k[2]) in source for g in ISO)}
    expected = {k for k in common if k[:2] not in skip}
    assert expected == actual.keys(), sorted(expected ^ actual.keys())[:12]
    errors = [k for k in sorted(actual) if source[k] != actual[k]]
    if errors:
        for k in errors[:12]:
            print(k, "CSV", actual[k], "kaynak", source[k])
        raise ValueError(f"{len(errors)} değer veya işaret değişti. Revizyonu kontrol edin.")

    base = (root.parent / "ekonomi-genis-2026-12-13.csv").read_text(encoding="utf-8-sig")
    linked = set()
    for row in csv.DictReader(io.StringIO(base)):
        for code, g in skip:
            if row["region"] == g and "/" + code + "?" in row["source_url"]:
                key = code, g, row["period"]
                assert key not in actual and key not in linked
                assert abs(Decimal(row["value"]) - source[key][0]) <= Decimal("0.00005"), key
                linked.add(key)
    assert linked == common - expected and len(linked) == 131

    def val(code, g, y):
        return source[code, g, str(y)][0]

    for g in ISO:
        for y in range(1960, 2026):
            young, mid, old, ratio = (val(c, g, y) for c in WDI[:4])
            assert abs(young + mid + old - 100) < Decimal("0.0001"), (g, y)
            assert abs(old * 100 / mid - ratio) < Decimal("0.0001"), (g, y)
        for y in range(2006, 2026):
            assert val("bakim30", g, y) <= val("bakim1", g, y), (g, y)
        print(g, "2024–25 reel fiyat değişimi (%)", round(
            (val("RHP", g, 2025) / val("RHP", g, 2024) - 1) * 100, 2))
        print(g, "2025 başında 0–2 yaş", sum(val("yas" + str(i), g, 2025) for i in range(3)))
    for code in ("yuk40", "bakim1", "bakim30"):
        print(code, "2025 TR − DE (puan)", val(code, "TR", 2025) - val(code, "DE", 2025))
    print(counts, len(actual), "eşleşme,", len(linked), "ana paket bağlantısı")


if __name__ == "__main__":
    verify()
