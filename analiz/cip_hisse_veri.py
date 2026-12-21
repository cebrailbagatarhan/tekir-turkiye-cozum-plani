#!/usr/bin/env python3
"""Çip / yarı iletken şirketleri: hisse fiyatları ve temel mali göstergeler.

Kullanım:
  python analiz/cip_hisse_veri.py            # indir + işle
  python analiz/cip_hisse_veri.py --isle     # yalnız veriler/ham/hisse/ altındaki ham dosyalardan üret
  VERI_TARIHI=2026-12-21 python analiz/cip_hisse_veri.py --isle

Kaynaklar:
  - Yahoo Finance grafik uç noktası (günlük fiyat, düzeltilmiş kapanış). Ham dosyalar ve günlük seri
    yeniden yayım koşulları belirsiz olduğu için depoya konmaz (veriler/ham/hisse/, .gitignore);
    depoda yalnızca türetilmiş satırlar (aylık kapanış, özet göstergeler) bulunur.
  - SEC EDGAR XBRL companyfacts (data.sec.gov; ABD kamu malı): ABD'de rapor veren şirketlerin
    yıllık gelir, net kâr, brüt kâr, Ar-Ge gideri ve dolaşımdaki hisse sayısı.
Çıktı (veriler/cip-hisse-<tarih>/):
  cip-hisse-<tarih>.csv/.json   ortak şema: indicator, region, period, value, unit, status, source, source_url, note, tema
  ozet.csv                      şirket başına tek satır: son kapanış, getiriler, 52 hafta aralığı, piyasa değeri, son yıl gelir/kâr
  gunluk-<tarih>.csv            günlük düzeltilmiş kapanış (yalnız yerel; .gitignore)
"""
import csv
import datetime as dt
import json
import os
import pathlib
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "hisse"
TARIH = os.environ.get("VERI_TARIHI", dt.date.today().isoformat())
CIKTI = KOK / "veriler" / f"cip-hisse-{TARIH}"
UA = {"User-Agent": "Mozilla/5.0 (tekir-veri-indir; research)"}

# sembol: (şirket, ülke, alt alan, SEC CIK ya da None)
SIRKETLER = {
    "NVDA": ("NVIDIA", "ABD", "GPU / hızlandırıcı tasarımı", 1045810),
    "AMD": ("Advanced Micro Devices", "ABD", "CPU / GPU tasarımı", 2488),
    "INTC": ("Intel", "ABD", "CPU, dökümhane", 50863),
    "AVGO": ("Broadcom", "ABD", "ağ, özel çip (ASIC)", 1730168),
    "QCOM": ("Qualcomm", "ABD", "mobil işlemci, modem", 804328),
    "MU": ("Micron Technology", "ABD", "bellek (DRAM, NAND, HBM)", 723125),
    "TXN": ("Texas Instruments", "ABD", "analog ve gömülü", 97476),
    "ADI": ("Analog Devices", "ABD", "analog ve karma sinyal", 6281),
    "MRVL": ("Marvell Technology", "ABD", "veri merkezi, özel çip", 1835632),
    "ARM": ("Arm Holdings", "Birleşik Krallık", "işlemci mimarisi lisansı", 1973239),
    "AMAT": ("Applied Materials", "ABD", "üretim ekipmanı", 6951),
    "LRCX": ("Lam Research", "ABD", "üretim ekipmanı", 707549),
    "KLAC": ("KLA", "ABD", "ölçüm ve denetim ekipmanı", 319201),
    "TSM": ("TSMC (ABD depo sertifikası)", "Tayvan", "dökümhane", 1046179),
    "ASML": ("ASML (ABD listesi)", "Hollanda", "litografi ekipmanı", 937966),
    "005930.KS": ("Samsung Electronics", "Güney Kore", "bellek, dökümhane, cihaz", None),
    "000660.KS": ("SK hynix", "Güney Kore", "bellek (DRAM, HBM)", None),
    "8035.T": ("Tokyo Electron", "Japonya", "üretim ekipmanı", None),
    "^SOX": ("PHLX Semiconductor Index (SOX)", "ABD", "endeks", None),
}

# range=max verilirse Yahoo aralığı aylık/üç aylık veriye düşürüyor; tarih aralığı açıkça verilir
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{}?period1=0&period2={}&interval=1d&events=split%2Cdiv"
SEC = "https://data.sec.gov/api/xbrl/companyfacts/CIK{:010d}.json"

# XBRL etiketleri: ilk bulunan kullanılır
ETIKET = {
    "Gelir": [("us-gaap", "Revenues"), ("us-gaap", "RevenueFromContractWithCustomerExcludingAssessedTax"),
              ("us-gaap", "SalesRevenueNet"), ("ifrs-full", "Revenue")],
    "Net kâr": [("us-gaap", "NetIncomeLoss"), ("ifrs-full", "ProfitLossAttributableToOwnersOfParent"), ("ifrs-full", "ProfitLoss")],
    "Brüt kâr": [("us-gaap", "GrossProfit"), ("ifrs-full", "GrossProfit")],
    "Ar-Ge gideri": [("us-gaap", "ResearchAndDevelopmentExpense"), ("ifrs-full", "ResearchAndDevelopmentExpense")],
}


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                b = r.read()
            json.loads(b)
            return b
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url} ({e})", file=sys.stderr)
            time.sleep(3 * (i + 1))
    return None


def dosya_adi(sembol):
    return sembol.replace("^", "IDX_").replace(".", "_")


def indir():
    for s, (_, _, _, cik) in SIRKETLER.items():
        v = getir(YAHOO.format(urllib.request.quote(s), int(time.time())))
        if v:
            (HAM / "yahoo").mkdir(parents=True, exist_ok=True)
            (HAM / "yahoo" / f"{dosya_adi(s)}.json").write_bytes(v)
            print("fiyat", s, len(v))
        else:
            print("fiyat yok:", s)
        if cik:
            v = getir(SEC.format(cik))
            if v:
                (HAM / "sec").mkdir(parents=True, exist_ok=True)
                (HAM / "sec" / f"{cik}.json").write_bytes(v)
                print("sec", s, len(v))
            else:
                print("sec yok:", s)
            time.sleep(0.3)  # SEC: saniyede 10 istekten az
    (HAM / "INDIRME_TARIHI.txt").write_text(time.strftime("%Y-%m-%d %H:%M UTC\n", time.gmtime()), encoding="utf-8")


def fiyat(sembol):
    f = HAM / "yahoo" / f"{dosya_adi(sembol)}.json"
    if not f.exists():
        return None, None
    r = json.loads(f.read_text(encoding="utf-8"))["chart"]["result"][0]
    if r["meta"].get("dataGranularity") != "1d":
        raise ValueError(f"{sembol}: günlük değil ({r['meta'].get('dataGranularity')}); yeniden indirin")
    q = r["indicators"]["quote"][0]
    adj = r["indicators"].get("adjclose", [{}])[0].get("adjclose") or q["close"]
    d = pd.DataFrame({"tarih": pd.to_datetime(r["timestamp"], unit="s").normalize(), "kapanis": q["close"], "duz_kapanis": adj,
                      "hacim": q.get("volume")}).dropna(subset=["kapanis"])
    d = d.drop_duplicates("tarih", keep="last").set_index("tarih").sort_index()
    return d, r["meta"]


def sec_yillik(cik):
    f = HAM / "sec" / f"{cik}.json"
    if not f.exists():
        return None, {}, None
    d = json.loads(f.read_text(encoding="utf-8"))
    out = {}
    for ad, adaylar in ETIKET.items():
        # Şirketler etiketi zamanla değiştirebiliyor (ör. Revenues -> RevenueFromContract...): bütün adaylar birleştirilir,
        # her mali yıl sonu için en son dosyalanan kayıt alınır; eşitlikte listedeki sıra önceliklidir.
        y, birim_sec = {}, None
        for oncelik, (ns, tag) in enumerate(adaylar):
            x = d["facts"].get(ns, {}).get(tag)
            if not x:
                continue
            for birim, kayitlar in x["units"].items():
                if birim_sec and birim != birim_sec:
                    continue
                for k in kayitlar:
                    if k.get("form") not in ("10-K", "20-F", "10-K/A", "20-F/A") or "start" not in k:
                        continue
                    gun = (pd.Timestamp(k["end"]) - pd.Timestamp(k["start"])).days
                    if not 350 <= gun <= 380:
                        continue
                    aday = (k["filed"], -oncelik)
                    if k["end"] not in y or aday > y[k["end"]][3]:
                        y[k["end"]] = (float(k["val"]), k["filed"], f"{ns}:{tag}", aday)
                birim_sec = birim_sec or birim
        if y:
            out[ad] = (birim_sec, {e: v[:3] for e, v in y.items()})
    hisse = None
    dei = d["facts"].get("dei", {}).get("EntityCommonStockSharesOutstanding")
    if dei:
        k = max((k for v in dei["units"].values() for k in v), key=lambda k: k["end"])
        hisse = (float(k["val"]), k["end"])
    return d.get("entityName"), out, hisse


def main():
    if "--isle" not in sys.argv:
        indir()
    CIKTI.mkdir(parents=True, exist_ok=True)
    satir, ozet, gunluk = [], [], []

    def ekle(ind, reg, per, val, unit, status, src, url, note, tema):
        satir.append(dict(indicator=ind, region=reg, period=str(per), value=round(float(val), 4), unit=unit,
                          status=status, source=src, source_url=url, note=note, tema=tema))

    for s, (ad, ulke, alan, cik) in SIRKETLER.items():
        d, meta = fiyat(s)
        o = {"sembol": s, "sirket": ad, "ulke": ulke, "alan": alan}
        url = f"https://finance.yahoo.com/quote/{urllib.request.quote(s)}/history"
        if d is not None and len(d):
            para = meta.get("currency", "")
            son_t, son = d.index[-1], d.kapanis.iloc[-1]

            def once(gun):
                x = d.duz_kapanis[d.index <= son_t - pd.Timedelta(days=gun)]
                return x.iloc[-1] if len(x) else None

            yil_sonu = d.duz_kapanis[d.index < pd.Timestamp(son_t.year, 1, 1)]
            son_adj = d.duz_kapanis.iloc[-1]
            son52 = d[d.index > son_t - pd.Timedelta(days=365)]
            o.update(para_birimi=para, son_tarih=son_t.date().isoformat(), son_kapanis=round(son, 4),
                     getiri_1ay=None, getiri_yilbasi=None, getiri_1yil=None, getiri_5yil=None,
                     yuksek_52h=round(son52.kapanis.max(), 4), dusuk_52h=round(son52.kapanis.min(), 4),
                     ilk_tarih=d.index[0].date().isoformat())
            for k, gun in (("getiri_1ay", 30), ("getiri_1yil", 365), ("getiri_5yil", 1826)):
                p = once(gun)
                if p:
                    o[k] = round(100 * (son_adj / p - 1), 2)
            if len(yil_sonu):
                o["getiri_yilbasi"] = round(100 * (son_adj / yil_sonu.iloc[-1] - 1), 2)
            # aylık son kapanış (düzeltilmiş), son 10 yıl
            ay = d.duz_kapanis[d.index >= son_t - pd.DateOffset(years=10)].resample("ME").last().dropna()
            for t, v in ay.items():
                durum = "ay içi son gözlem (ay tamamlanmadı)" if t.to_period("M") == son_t.to_period("M") else "gerçekleşme"
                ekle(f"Hisse kapanışı, ay sonu, düzeltilmiş: {ad}", s, t.strftime("%Y-%m"), v, para, durum,
                     "Yahoo Finance", url, "Bölünme ve temettüye göre düzeltilmiş kapanış", "çip hisseleri")
            for k, etiket, birim in (("son_kapanis", "Hisse kapanışı, son işlem günü", para),
                                     ("getiri_yilbasi", "Yılbaşından bu yana getiri (düzeltilmiş)", "%"),
                                     ("getiri_1yil", "Son 1 yıl getiri (düzeltilmiş)", "%"),
                                     ("getiri_5yil", "Son 5 yıl getiri (düzeltilmiş)", "%"),
                                     ("yuksek_52h", "52 hafta en yüksek kapanış", para),
                                     ("dusuk_52h", "52 hafta en düşük kapanış", para)):
                if o.get(k) is not None:
                    ekle(f"{etiket}: {ad}", s, o["son_tarih"], o[k], birim, "gerçekleşme", "Yahoo Finance", url,
                         f"Son işlem günü {o['son_tarih']}", "çip hisseleri")
            gunluk.append(d.assign(sembol=s, sirket=ad, para_birimi=para).reset_index())
        else:
            o["not"] = "fiyat verisi alınamadı"

        if cik:
            isim, yillik, hisse = sec_yillik(cik)
            o["sec_adi"] = isim
            surl = f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={cik}&type=10-K"
            for gad, (birim, y) in yillik.items():
                for son_gun, (val, filed, tag) in sorted(y.items())[-6:]:
                    ekle(f"{gad}, yıllık: {ad}", s, f"MY{son_gun[:4]}",
                         val / 1e6, f"milyon {birim}", "gerçekleşme", "SEC EDGAR (XBRL)", surl,
                         f"Mali yıl sonu {son_gun}; {tag}; dosyalama {filed}", "çip şirketleri mali")
                son_gun, (val, _, _) = sorted(y.items())[-1]
                o[f"{gad.lower().replace(' ', '_').replace('â', 'a')}_son_yil_milyon"] = round(val / 1e6, 1)
                o[f"{gad.lower().replace(' ', '_').replace('â', 'a')}_donem"] = son_gun
            if hisse and o.get("son_kapanis") and o.get("para_birimi") == "USD" and s not in ("TSM", "ASML"):
                o["piyasa_degeri_milyar_usd"] = round(hisse[0] * o["son_kapanis"] / 1e9, 1)
                o["hisse_sayisi_tarihi"] = hisse[1]
                ekle(f"Piyasa değeri (hesaplanan): {ad}", s, o["son_tarih"], o["piyasa_degeri_milyar_usd"], "milyar USD",
                     "kurum hesaplaması", "SEC EDGAR + Yahoo Finance", surl,
                     f"Dolaşımdaki hisse ({hisse[1]}, SEC dei) × son kapanış", "çip hisseleri")
        ozet.append(o)

    df = pd.DataFrame(satir)
    df.to_csv(CIKTI / f"cip-hisse-{TARIH}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    meta = {"baslik": "Çip / yarı iletken şirketleri: hisse fiyatları ve temel mali göstergeler", "tarih": TARIH,
            "satir": len(df), "sema": list(df.columns), "veri": df.to_dict("records")}
    (CIKTI / f"cip-hisse-{TARIH}.json").write_text(json.dumps(meta, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    pd.DataFrame(ozet).to_csv(CIKTI / "ozet.csv", index=False, encoding="utf-8")
    if gunluk:
        pd.concat(gunluk).to_csv(CIKTI / f"gunluk-{TARIH}.csv", index=False, encoding="utf-8")
    print(len(df), "satır;", pd.DataFrame(ozet).to_string(columns=[c for c in ("sembol", "son_tarih", "son_kapanis", "para_birimi",
          "getiri_yilbasi", "piyasa_degeri_milyar_usd", "sec_adi") if c in pd.DataFrame(ozet)], index=False))


if __name__ == "__main__":
    main()
