#!/usr/bin/env python3
"""Hanelerin ve küçük işletmelerin finansal erişimi veri paketi.

Kullanım: python analiz/finansal_erisim_veri.py          (indir + işle)
          python analiz/finansal_erisim_veri.py --isle   (yalnız veriler/ham/finansal_erisim/ altındaki ham dosyalardan üret)
          tarih: VERI_TARIHI=YYYY-AA-GG (varsayılan 2026-12-21)
Çıktı: veriler/finansal-erisim-<tarih>.csv / .json  (şema: indicator,region,period,value,unit,status,source,source_url,note,tema)
Ham:   veriler/ham/finansal_erisim/

Kaynaklar (hepsi Dünya Bankası, CC BY 4.0; lisans alanı üst veriden ham klasöre yazılır):
  - Global Findex Database 2025, ülke düzeyi veri dosyası (2011, 2014, 2017, 2021/22, 2024 dalgaları)
    Ham klasöre yalnız seçilen ülke/toplam ve göstergeler yazılır (özgün dosya 17,6 MB).
  - WDI API (kaynak 2): FB.* (IMF Financial Access Survey kökenli) ve IC.FRM.* (Enterprise Surveys kökenli) seriler
IMF Financial Access Survey doğrudan alınmadı: IMF koşulu ticari yeniden kullanım için ayrıca izin istiyor.
"""
import csv
import io
import json
import os
import pathlib
import sys
import time
import urllib.request

import pandas as pd

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "finansal_erisim"
TARIH = os.environ.get("VERI_TARIHI", "2026-12-21")
CIKTI = KOK / "veriler" / f"finansal-erisim-{TARIH}"
UA = {"User-Agent": "veri-indir/1.0"}
TEMA = "Finansal erişim"

BOLGE = {"TUR": "TR", "POL": "PL", "ROU": "RO", "HUN": "HU", "MEX": "MX", "BRA": "BR", "ZAF": "ZA", "IDN": "ID",
         "DEU": "DE", "IND": "IN", "WLD": "WLD", "UMC": "UMC", "ECA": "ECA"}
TOPLAM = {"WLD", "UMC", "ECA"}

FX_URL = ("https://thedocs.worldbank.org/en/doc/be6615202d1f08a25855c8ac2d615122-0050012025/related/"
          "GlobalFindexDatabase2025.csv")
FX_SAYFA = "https://www.worldbank.org/en/publication/globalfindex/download-data"
FX_KAYNAK = "Dünya Bankası Global Findex Database 2025"
FX_META = "https://api.worldbank.org/v2/sources/28/series/account.t.d/metadata?format=json"

# Kırılım kodları (Findex group2 -> Türkçe)
GRUP = {"all": "", "women": "kadın", "men": "erkek", "ages 15-24": "15-24 yaş", "age 25+": "25+ yaş",
        "prim edu or less": "ilköğretim ve altı", "secondary edu or more": "ortaöğretim ve üstü",
        "poorest 40%": "en yoksul %40", "richest 60%": "en zengin %60", "rural": "kır", "urban": "kent",
        "out of laborforce": "işgücü dışında", "in laborforce": "işgücünde"}
# Yüzde puan farkları: (etiket, birinci, ikinci) = birinci - ikinci
FARK = [("erkek − kadın farkı", "men", "women"), ("en zengin %60 − en yoksul %40 farkı", "richest 60%", "poorest 40%")]
FARK_HESAP = FARK + [("25+ yaş − 15-24 yaş farkı", "age 25+", "ages 15-24"),
                     ("ortaöğretim ve üstü − ilköğretim ve altı farkı", "secondary edu or more", "prim edu or less"),
                     ("kent − kır farkı", "urban", "rural"),
                     ("işgücünde − işgücü dışında farkı", "in laborforce", "out of laborforce")]

Y = "% (15+ yaş)"
# Kırılımlarıyla ve farklarıyla alınan göstergeler
CEKIRDEK = {
    "account_t_d": ("Hesap sahipliği (banka/benzeri kurum veya mobil para)", Y),
    "fiaccount_t_d": ("Banka veya benzeri kurumda hesap sahipliği", Y),
    "mobileaccount_t_d": ("Mobil para hesabı", Y),
    "dig_acc": ("Dijital kullanıma açık hesap (kart veya telefonla ödeme yapılabilen)", Y),
    "fin2_t_d": ("Banka kartı sahipliği", Y),
    "fin10": ("Kredi kartı sahipliği", Y),
    "fin22g": ("Kredi kartı kullanımı (son 12 ay)", Y),
    "inactive_t_d": ("Hareketsiz hesap", Y),
    "g20_any": ("Dijital ödeme yapan veya alan", Y),
    "g20_made": ("Dijital ödeme yapan", Y),
    "g20_received": ("Dijital ödeme alan", Y),
    "merchant_pay": ("İşyerine dijital ödeme yapan (mağaza veya internet)", Y),
    "fin31a_31b": ("Fatura ödemesini hesaptan yapan", Y),
    "fin26b": ("Telefon veya internetle alışveriş yapan", Y),
    "save_any_t_d": ("Tasarruf eden (her yöntem)", Y),
    "fin17a_17a1_d": ("Resmî tasarruf eden (banka/benzeri kurum veya mobil para)", Y),
    "fin17a": ("Bankada veya benzeri kurumda tasarruf eden", Y),
    "fin17f": ("Yaşlılık için tasarruf eden", Y),
    "borrow_any_t_d": ("Borçlanan (her kaynak)", Y),
    "fin22a_22a1_22g_d": ("Resmî borçlanan (banka/benzeri kurum, kredi kartı veya mobil para)", Y),
    "fin22a": ("Bankadan veya benzeri kurumdan borçlanan (kredi kartı hariç)", Y),
    "fin22b": ("Aile veya arkadaştan borçlanan", Y),
    "fin22d": ("Sağlık harcaması için borçlanan", Y),
    "fin22e": ("İş kurmak veya işletmek için borçlanan", Y),
    "fin24aP": ("Acil parayı 30 günde bulabilen", Y),
    "fin24aSD_ND": ("Acil parayı 30 günde hiç veya biraz zorlanarak bulabilen", Y),
    "fin24aN": ("Acil parayı 30 günde bulamayan", Y),
    "fin24fam": ("Acil para için ana kaynak: aile veya arkadaş", Y),
    "fin24sav": ("Acil para için ana kaynak: tasarruf", Y),
    "fin24work": ("Acil para için ana kaynak: çalışma", Y),
    "fin24bor": ("Acil para için ana kaynak: banka, işveren veya özel borç", Y),
    "fin32": ("Ücret alan", Y),
    "fin32_acc": ("Ücretini hesaba alan", Y),
    "fin34c": ("Ücretini yalnız nakit alan", Y),
    "fing2p": ("Devletten ödeme alan (maaş, emekli aylığı, transfer)", Y),
    "fing2p_acc": ("Devlet ödemesini hesaba alan", Y),
    "fing2p_cash": ("Devlet ödemesini yalnız nakit alan", Y),
    "fin37_38_39_acc": ("Devlet transferini veya emekli aylığını hesaba alan", Y),
    "fin11a": ("Hesabı olmama nedeni: kurum çok uzakta", Y),
    "fin11b": ("Hesabı olmama nedeni: hizmet çok pahalı", Y),
    "fin11c": ("Hesabı olmama nedeni: gerekli belge yok", Y),
    "fin11f": ("Hesabı olmama nedeni: kuruma güvenmiyor", Y),
    "fin11d": ("Hesabı olmama nedeni: yeterli para yok", Y),
    "fin11e": ("Hesabı olmama nedeni: aileden birinin hesabı var", Y),
    "fin11_2a": ("Hesabı yok; açarsa yardımsız kullanabilecek", Y),
    "con1": ("Cep telefonu sahipliği", Y),
    "con9a": ("Ana telefonu akıllı telefon olan", Y),
    "internet": ("İnternet kullanan (son 3 ay)", Y),
}
# Yalnız toplam nüfus için alınan göstergeler
EK = {
    "fin4_d": ("İlk hesabını ücret veya devlet ödemesi almak için açan", Y),
    "fin9b": ("Hesap bakiyesini telefon veya internetle izleyen", Y),
    "fin17b": ("Mobil para hesabında tasarruf eden", Y),
    "fin17c": ("Tasarruf grubunda veya aile dışı kişide tasarruf eden", Y),
    "fin20": ("Cep telefonuyla kredi başvurusu yapan", Y),
    "fin21": ("Cep telefonuyla kredi alan", Y),
    "fin22c": ("Tasarruf grubundan borçlanan", Y),
    "fin22f": ("Gıdayı veresiye alan", Y),
    "fin22h": ("Kredi kartı borcunun tamamını vadesinde ödeyen", Y),
    "fin24aVD": ("Acil parayı 30 günde çok zorlanarak bulabilen", Y),
    "fin24sell": ("Acil para için ana kaynak: varlık satışı", Y),
    "fin24ba": ("Gelir kesilirse iki haftadan az geçinebilen", Y),
    "fin24bb": ("Gelir kesilirse yaklaşık bir ay geçinebilen", Y),
    "fin24bc": ("Gelir kesilirse yaklaşık iki ay geçinebilen", Y),
    "fin24bd": ("Gelir kesilirse iki aydan uzun geçinebilen", Y),
    "fin45a": ("En çok kaygı veren mali konu: yaşlılık", Y),
    "fin45b": ("En çok kaygı veren mali konu: iş için para", Y),
    "fin45c": ("En çok kaygı veren mali konu: sağlık gideri", Y),
    "fin45d": ("En çok kaygı veren mali konu: aylık gider ve faturalar", Y),
    "fin45e": ("En çok kaygı veren mali konu: okul gideri", Y),
    "fin30": ("Fatura ödeyen", Y),
    "fin31d": ("Faturayı yalnız nakit ödeyen", Y),
    "fin42": ("Tarım ürünü satışından ödeme alan", Y),
    "fin42_acc": ("Tarım ürünü ödemesini hesaba alan", Y),
    "con9b": ("Ana telefonu basit telefon olan", Y),
    "con21": ("Para isteyen çağrı veya mesaj alan", Y),
    "con22": ("Telefon veya mesajla isteyen kişiye para gönderen", Y),
    "con26d": ("Her gün internet kullanan", Y),
    "con30g": ("Devlet hizmetine veya bilgisine internetten ulaşan (son 3 ay)", Y),
    "fin32_acc_s": ("Ücretini hesaba alanların payı", "% (ücret alan 15+ yaş)"),
    "fin34c_s": ("Ücretini yalnız nakit alanların payı", "% (ücret alan 15+ yaş)"),
    "fing2p_acc_s": ("Devlet ödemesini hesaba alanların payı", "% (devletten ödeme alan 15+ yaş)"),
    "fin37_38_39_acc_s": ("Devlet transferini veya emekli aylığını hesaba alanların payı",
                          "% (transfer/emekli aylığı alan 15+ yaş)"),
    "fin22h_s": ("Kredi kartı borcunun tamamını vadesinde ödeyenlerin payı", "% (kredi kartı kullanan 15+ yaş)"),
    "fin31a_31b_s": ("Faturayı hesaptan ödeyenlerin payı", "% (fatura ödeyen 15+ yaş)"),
    "fin11a_s": ("Hesapsızlar içinde neden: kurum çok uzakta", "% (hesabı olmayan 15+ yaş)"),
    "fin11b_s": ("Hesapsızlar içinde neden: hizmet çok pahalı", "% (hesabı olmayan 15+ yaş)"),
    "fin11d_s": ("Hesapsızlar içinde neden: yeterli para yok", "% (hesabı olmayan 15+ yaş)"),
    "fin11e_s": ("Hesapsızlar içinde neden: aileden birinin hesabı var", "% (hesabı olmayan 15+ yaş)"),
    "fin11f_s": ("Hesapsızlar içinde neden: kuruma güvenmiyor", "% (hesabı olmayan 15+ yaş)"),
}
FX_NOT = {
    "fin2_t_d": "veri dosyası sözlüğü 'kart kullandı' diyor; API adı ve soru metni kart sahipliği",
    "fin22a": "Findex 2025'te kredi kartı kullanımı tanımdan çıkarıldı; WB API'deki aynı kodlu fin22a serisi kredi kartını da içerir",
    "fin24aP": "tutar: kişi başı GSMG'nin 1/20'si; soru biçimi 2014, 2017 ve 2021 dalgalarında değişti",
    "fin24aN": "tutar: kişi başı GSMG'nin 1/20'si; bilmiyor/yanıtsız dahil; soru biçimi 2014, 2017 ve 2021 dalgalarında değişti",
    "con21": "ölçülen olay para isteyen çağrı veya mesaj; dolandırıcılık olup olmadığı sorulmuyor",
}
# Görüşme biçimi: Findex yöntem ekleri Tablo A.1 (2011, 2014, 2017, 2021-22, 2024 baskıları)
TELEFON = {("TUR", 2014), ("TUR", 2021), ("POL", 2021), ("ROU", 2021), ("HUN", 2021), ("BRA", 2021), ("HUN", 2024),
           ("DEU", 2011), ("DEU", 2014), ("DEU", 2017), ("DEU", 2021), ("DEU", 2024)}

WDI = {
    "FB.CBK.BRCH.P5": ("Ticari banka şubesi", "adet (100.000 yetişkin başına)"),
    "FB.ATM.TOTL.P5": ("ATM", "adet (100.000 yetişkin başına)"),
    "FB.CBK.BRWR.P3": ("Ticari bankalardan kredi kullananlar", "kişi/hesap (1.000 yetişkin başına)"),
    "FB.CBK.DPTR.P3": ("Ticari bankalarda mevduat sahipleri", "kişi/hesap (1.000 yetişkin başına)"),
    "IC.FRM.BNKL.ZS": ("İşletme: banka kredisi veya kredi limiti olan", "% (firmalar)"),
    "IC.FRM.BNKS.ZS": ("İşletme: yatırımını banka kredisiyle finanse eden", "% (firmalar)"),
    "IC.FRM.CRDC.FL.ZS": ("İşletme: krediye tamamen kısıtlı", "% (firmalar)"),
    "IC.FRM.CRDC.PT.ZS": ("İşletme: krediye kısmen kısıtlı", "% (firmalar)"),
}
IC_NOT = {
    "IC.FRM.CRDC.FL.ZS": "; tanım: dış finansmanı yok ve başvurusu reddedilmiş ya da ihtiyaç yokluğu dışında bir nedenle "
                         "başvurmamış",
    "IC.FRM.CRDC.PT.ZS": "; tanım: başvurusu kısmen onaylanmış; ya da dış finansmanı var ama başvurusu reddedilmiş veya "
                         "ihtiyaç yokluğu dışında bir nedenle başvurmamış",
}
# Bir önceki yıla göre 1,6 kattan fazla artan veya 0,7'nin altına inen ülke serileri (kaynakta bayrak yok)
SICRAMA = {("TUR", "FB.CBK.DPTR.P3"): 2010, ("HUN", "FB.CBK.BRCH.P5"): 2019, ("IDN", "FB.CBK.BRCH.P5"): 2011,
           ("IDN", "FB.ATM.TOTL.P5"): 2012, ("IDN", "FB.CBK.BRWR.P3"): 2018, ("DEU", "FB.ATM.TOTL.P5"): 2016}

WDI_URL = ("https://api.worldbank.org/v2/country/" + ";".join(BOLGE) + "/indicator/" + ";".join(WDI)
           + "?source=2&format=json&per_page=20000&date=2004:2026")
WDI_META = "https://api.worldbank.org/v2/sources/2/series/{}/metadata?format=json"


def getir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  deneme {i + 1}: {url[:120]} ({e})", file=sys.stderr)
            time.sleep(3 * (i + 1))
    return None


def ust_veri(b):
    v = json.loads(b)["source"][0]["concept"][0]["variable"][0]
    m = {x["id"]: x["value"] for x in v["metatype"]}
    return v["id"], {k: m[k] for k in ("License_Type", "License_URL", "Source", "Aggregationmethod", "Longdefinition",
                                       "Limitationsandexceptions") if k in m}


def indir():
    HAM.mkdir(parents=True, exist_ok=True)
    kayit = []
    b = getir(FX_URL)
    if b:
        d = pd.read_csv(io.BytesIO(b), encoding="utf-8", low_memory=False)
        d = d[d["codewb"].isin(BOLGE)]
        d = d[["countrynewwb", "codewb", "year", "group", "group2", *CEKIRDEK, *EK]]
        d.to_csv(HAM / "findex2025_secili.csv", index=False, encoding="utf-8")
        kayit.append(f"findex2025_secili.csv: {FX_URL} (süzülmüş: {len(d)} satır, {len(CEKIRDEK) + len(EK)} gösterge; "
                     "değerler 0-1 arası pay, değiştirilmedi)")
    b = getir(WDI_URL)
    if b:
        (HAM / "wdi.json").write_bytes(b)
        kayit.append(f"wdi.json: {WDI_URL}")
    meta = {}
    for url in [FX_META] + [WDI_META.format(k) for k in WDI]:
        b = getir(url)
        if b:
            k, m = ust_veri(b)
            meta[k] = m
            kayit.append(f"ust_veri.json [{k}]: {url}")
    (HAM / "ust_veri.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HAM / "KAYNAKLAR.txt").write_text(time.strftime("İndirme: %Y-%m-%d %H:%M UTC\n", time.gmtime())
                                       + "\n".join(kayit) + "\n", encoding="utf-8")
    print("\n".join(kayit))


satir = []


def ekle(ind, ulke3, per, val, unit, status, source, url, note):
    satir.append(dict(indicator=ind, region=BOLGE[ulke3], period=str(per), value=round(float(val), 4), unit=unit,
                      status=status, source=source, source_url=url, note=note, tema=TEMA))


def fx_not(kod, u, yil):
    n = f"Findex {kod}"
    if u in TOPLAM:
        n += "; nüfus ağırlıklı toplam"
        if u == "ECA":
            n += ", yüksek gelirli ülkeler hariç"
    else:
        n += "; görüşme: " + ("telefon" if (u, yil) in TELEFON else "yüz yüze")
    if (u, yil) == ("TUR", 2024):
        n += "; deprem nedeniyle Gaziantep, Şanlıurfa ve üç ilin bir bölümü örneklem dışı"
    return n + (f"; {FX_NOT[kod]}" if kod in FX_NOT else "")


def isle_findex():
    d = pd.read_csv(HAM / "findex2025_secili.csv", encoding="utf-8")
    assert not d.duplicated(["codewb", "year", "group2"]).any()
    assert set(d["group2"]) <= set(GRUP), set(d["group2"]) - set(GRUP)
    for (u, yil), g in d.groupby(["codewb", "year"]):
        t = g.set_index("group2")
        for kod, (isim, birim) in {**CEKIRDEK, **EK}.items():
            # Tam 0'lar atılır (28): 22'si toplam nüfusta, soru sorulmamış görünüyor (ör. DE/HU 2024: "bulabilen" ve
            # "bulamayan" birlikte 0); 6'sı küçük alt grupta, gerçek örneklem sıfırı olabilir (nüfus payı gibi okunmamalı)
            v = t[kod].dropna() * 100
            v = v[v != 0]
            assert v.between(0, 100).all(), (u, yil, kod)
            not_ = fx_not(kod, u, yil)
            if kod in EK:
                v = v[v.index == "all"]
            for grp, x in v.items():
                ekle(f"{isim}: {GRUP[grp]}" if grp != "all" else isim, u, yil, x,
                     birim if grp == "all" else "% (grup içi, 15+ yaş)" if "yaş" not in GRUP[grp] else "% (grup içi)",
                     "gerçekleşme", FX_KAYNAK, FX_SAYFA, not_)
            if kod in CEKIRDEK:
                for etiket, a, b in (FARK_HESAP if kod == "account_t_d" else FARK):
                    if a in v.index and b in v.index:
                        ekle(f"{isim}: {etiket}", u, yil, v[a] - v[b], "yüzde puan", "gerçekleşme (türetilmiş)", FX_KAYNAK,
                             FX_SAYFA, not_ + f"; {GRUP[a]} eksi {GRUP[b]}")


def isle_wdi():
    j = json.loads((HAM / "wdi.json").read_text(encoding="utf-8"))
    for x in j[1]:
        if x["value"] is None:
            continue
        kod = x["indicator"]["id"]
        # WDI API üst-orta gelir toplamında ISO3 alanını boş bırakıyor (id XT)
        u = x["countryiso3code"] or {"XT": "UMC"}[x["country"]["id"]]
        isim, birim = WDI[kod]
        not_ = f"WDI {kod}"
        if kod.startswith("FB."):
            kaynak = "Dünya Bankası WDI (kökeni IMF Financial Access Survey)"
            if u in TOPLAM:
                not_ += "; ülkelerin medyanı, kapsanan ülke sayısı yıldan yıla değişebilir"
            if kod in ("FB.CBK.BRWR.P3", "FB.CBK.DPTR.P3"):
                not_ += "; birçok ülkede kişi değil hesap sayısı, tüzel kişiler dahil"
            if (u, kod) in SICRAMA:
                not_ += f"; DİKKAT: {SICRAMA[u, kod]} yılında belirgin sıçrama var (API'de açıklama yok)"
        else:
            kaynak = "Dünya Bankası WDI (kökeni Enterprise Surveys)"
            if u in TOPLAM:
                not_ += "; ülkelerin ağırlıksız ortalaması, yıl yayım yılıdır"
            elif int(x["date"]) <= 2005:
                not_ += "; DİKKAT: eski anket düzeni, sonraki yıllarla karşılaştırmada dikkat"
            else:
                not_ += "; 5+ çalışanlı kayıtlı özel firmalar, tüm büyüklükler"
            not_ += IC_NOT.get(kod, "")
        ekle(isim, u, x["date"], x["value"], birim, "gerçekleşme", kaynak,
             f"https://data.worldbank.org/indicator/{kod}", not_)


def main():
    if "--isle" not in sys.argv:
        indir()
    meta = json.loads((HAM / "ust_veri.json").read_text(encoding="utf-8"))
    for k in ["account.t.d", *WDI]:
        assert meta[k]["License_Type"].replace("-", " ").startswith("CC BY 4.0"), (k, meta[k])
    isle_findex()
    isle_wdi()
    df = pd.DataFrame(satir)
    df = df.sort_values(["indicator", "region", "period"]).reset_index(drop=True)
    tekrar = df.duplicated(["indicator", "region", "period"]).sum()
    assert tekrar == 0, f"{tekrar} tekrar satır"
    assert not df.isna().any().any(), "boş değer var"
    df.to_csv(f"{CIKTI}.csv", index=False, quoting=csv.QUOTE_NONNUMERIC, encoding="utf-8")
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Hanelerin ve küçük işletmelerin finansal erişimi veri paketi", "tarih": TARIH, "satir": len(df),
         "sema": list(df.columns), "veri": df.to_dict(orient="records")}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8")
    print(len(df), "satır")
    print(df.groupby(["source", "region"]).size())


if __name__ == "__main__":
    main()
