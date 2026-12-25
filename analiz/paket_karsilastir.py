#!/usr/bin/env python3
"""İki ekonomi-genis paketini karşılaştırır: yeni dönemler, revizyonlar, kaybolan satırlar.

Kullanım: python3 analiz/paket_karsilastir.py veriler/ekonomi-genis-2026-12-13.csv veriler/ekonomi-genis-2026-12-21.csv
Çıktı (yeni paketin yanına): <yeni>-degisiklikler.csv ve <yeni>-degisiklikler.md
"""
import csv
import pathlib
import sys

import pandas as pd

ANAHTAR = ["indicator", "region", "period", "unit", "source"]


def oku(yol):
    d = pd.read_csv(yol, dtype={"period": str})
    d["value"] = pd.to_numeric(d["value"], errors="coerce")
    return d.drop_duplicates(ANAHTAR, keep="last")


def main(eski_yol, yeni_yol):
    e, y = oku(eski_yol), oku(yeni_yol)
    m = e.merge(y, on=ANAHTAR, how="outer", suffixes=("_eski", "_yeni"), indicator=True)
    eklenen = m[m._merge == "right_only"]
    kaybolan = m[m._merge == "left_only"]
    ortak = m[m._merge == "both"]
    rev = ortak[(ortak.value_eski - ortak.value_yeni).abs() > 1e-9 * (1 + ortak.value_eski.abs())]

    kayit = pd.concat([
        eklenen.assign(degisiklik="yeni satır"),
        rev.assign(degisiklik="revize"),
        kaybolan.assign(degisiklik="kaynakta yok"),
    ])[["degisiklik"] + ANAHTAR + ["value_eski", "value_yeni", "tema_yeni", "source_url_yeni"]]
    cikti = pathlib.Path(yeni_yol).with_suffix("")
    kayit.to_csv(f"{cikti}-degisiklikler.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")

    # gösterge × bölge için son dönem karşılaştırması
    def son(d):
        d = d.dropna(subset=["value"]).sort_values("period")
        return d.groupby(["indicator", "region", "source"]).tail(1).set_index(["indicator", "region", "source"])

    se, sy = son(e), son(y)
    j = se[["period", "value"]].join(sy[["period", "value"]], how="outer", lsuffix="_eski", rsuffix="_yeni")
    ilerleyen = j[j.period_yeni.fillna("") > j.period_eski.fillna("")].reset_index()

    L = [f"# Paket karşılaştırması: `{pathlib.Path(eski_yol).name}` → `{pathlib.Path(yeni_yol).name}`", "",
         f"- Satır: {len(e):,} → {len(y):,}".replace(",", "."),
         f"- Yeni satır: {len(eklenen):,}".replace(",", "."),
         f"- Değeri değişen (revize) satır: {len(rev):,}".replace(",", "."),
         f"- Yeni pakette olmayan satır: {len(kaybolan):,}".replace(",", "."),
         f"- Son dönemi ilerleyen gösterge × bölge: {len(ilerleyen):,}".replace(",", "."), "",
         "## Kaynağa göre", "", "| Kaynak | Yeni satır | Revize | Yeni pakette yok |", "|---|---:|---:|---:|"]
    for s in sorted(set(kayit.source)):
        k = kayit[kayit.source == s]
        L.append(f"| {s} | {(k.degisiklik == 'yeni satır').sum()} | {(k.degisiklik == 'revize').sum()} | {(k.degisiklik == 'kaynakta yok').sum()} |")
    L += ["", "## Türkiye: son dönemi ilerleyen göstergeler", "",
          "| Gösterge | Kaynak | Eski dönem | Eski değer | Yeni dönem | Yeni değer |", "|---|---|---|---:|---|---:|"]
    tr = ilerleyen[ilerleyen.region.isin(["TR", "TUR", "Türkiye"])].sort_values(["source", "indicator"])
    for r in tr.itertuples():
        L.append(f"| {r.indicator} | {r.source} | {r.period_eski if isinstance(r.period_eski, str) else '—'} | "
                 f"{'' if pd.isna(r.value_eski) else f'{r.value_eski:g}'} | {r.period_yeni} | {r.value_yeni:g} |")
    L += ["", f"Ayrıntı: `{cikti.name}-degisiklikler.csv`.", ""]
    pathlib.Path(f"{cikti}-degisiklikler.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L[:8]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
