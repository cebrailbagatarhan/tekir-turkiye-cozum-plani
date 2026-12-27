# Yurt dışı takvim göstergeleri: yeni ülkeler (2026-12-14)

PR #20–#24 Euro Bölgesi, Almanya, Fransa, İtalya, İspanya, ABD, Japonya, Birleşik Krallık, Çin, Kanada ve Avustralya'yı topladı. Bu paket ekonomik takvimde izlenen sekiz ülkeyi daha ekler: **İsviçre, Yeni Zelanda, Güney Kore, Hindistan, Brezilya, Meksika, Güney Afrika, Rusya**. Göstergeler, kaynaklar ve şema PR #21–#22 ile aynıdır. Toplam **10.496 satır**.

Dosyalar:
- `dot-yurtdisi-takvim-ulkeler-2026-12-14.csv` ve `.json`: veri
- `ham/takvim_ulkeler/`: kaynaklardan indirilen ham seriler (yalnız kullanılan sütunlar)
- `../analiz/yurtdisi_takvim_ulkeler.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyalardan)

## Göstergeler ve en eski tarihler

| Gösterge | Kaynak | İsviçre | Yeni Zelanda | G. Kore | Hindistan | Brezilya | Meksika | G. Afrika | Rusya |
|---|---|---|---|---|---|---|---|---|---|
| Politika faizi (ay sonu) | BIS | 1946-01 | 1985-01 | 1999-05 | 1946-01 | 1986-06 | 1998-11 | 1980-12 | 1992-01 |
| TÜFE (yıllık ort.) | OECD | 1956 | 1916 | 1965 | 1958 | 1981 | 1969 | 1958 | 1993 |
| İşsizlik | OECD / ILOSTAT | 1999-Q2 | 1986-Q1 | 1990-01 | 2017-Q3* | 2012-Q1* | 1987-01 | 2000-Q1* | 1998-Q1* |
| Reel GSYH (yıllık) | Dünya Bankası | 1961 | 1961 | 1961 | 1961 | 1961 | 1961 | 1961 | 1990 |
| Sanayi üretimi (yıllık %) | OECD | 1960 | 1979 | 1991** | 1996 | 1976 | 1981** | 1991*** | 1994 |
| Tüketici güveni (aylık) | OECD | 1972-08 | 1988-06 | 1998-12 | 2012-08 | 1994-06 | 2001-04 | 1982-06 | 1998-11 |

\* ILOSTAT çeyreklik, mevsimsellikten arındırılmamış (ayrı gösterge adıyla). \** Yıllık endeksten hesaplandı. \*** Yalnız imalat sanayi.

## Kaynaklar

- **Politika faizi:** BIS WS_CBPOL, ay sonundaki geçerli oran (karar günleri değil). İsviçre ve Hindistan'ın erken dönemi o zamanki politika oranıdır (reeskont/banka oranı); BIS seriyi zincirler.
- **İşsizlik:** OECD DF_IALFS_UNE_M, 15+, mevsimsellikten arındırılmış; Güney Kore ve Meksika aylık, İsviçre ve Yeni Zelanda çeyreklik (OECD'de aylık yok). Brezilya, Güney Afrika, Rusya ve Hindistan OECD serisinde yok; ILOSTAT'ın ulusal işgücü anketlerine dayanan çeyreklik serisi alındı (UNE_DEAP_SEX_AGE_RT_Q, 15+, arındırılmamış).
- **TÜFE:** OECD DF_PRICES_ALL, yıllık ortalamanın bir önceki yıla göre değişimi.
- **GSYH:** Dünya Bankası WDI NY.GDP.MKTP.KD.ZG.
- **Sanayi üretimi:** OECD DF_KEI yıllık GY. Güney Kore ve Meksika için OECD yıllık değişim yayımlamıyor; yıllık endeksten hesaplandı ("hesaplama (Dot)"). Güney Afrika'da toplam sanayi serisi yok; imalat (C) alındı.
- **Tüketici güveni:** OECD DF_CLI CCICP, genlik ayarlı, uzun dönem ortalaması 100.

## Son değerler (özet)

- **Politika faizi (Kasım 2026):** İsviçre %0, Yeni Zelanda %2,75, Brezilya %13,75, Meksika %6,25, Güney Afrika %7,25, Rusya %14; Güney Kore %3 (Ekim), Hindistan %5,25 (Eylül).
- **2022 enflasyonu (yıllık ort.):** İsviçre %2,8, Güney Kore %5,1, Hindistan %5,9, Yeni Zelanda %7,2, Güney Afrika %7,0, Meksika %7,9, Brezilya %9,3.

## Dikkat edilmesi gerekenler

- **Rusya:** OECD 2022'den sonra Rusya verisini güncellemiyor; TÜFE ve sanayi üretimi 2021'de, tüketici güveni Mayıs 2023'te bitiyor. Politika faizi (BIS), işsizlik (ILOSTAT) ve GSYH (Dünya Bankası) güncel.
- **Meksika TÜFE** OECD'de 2023'te, **Güney Afrika TÜFE** 2024'te bitiyor.
- **ILOSTAT işsizliği** mevsimsellikten arındırılmamış ve ulusal tanımlara dayanıyor; OECD serisiyle doğrudan karşılaştırılmamalı. Hindistan serisi 2017'de başlayan dönemsel işgücü anketidir.
- **Tüketici güveni** OECD'nin uyumlaştırılmış endeksidir; takvimde görünen ulusal endekslerden (ör. ZEW, Westpac) farklıdır.
- **Çakışma:** PR #18–#25 ile dosya çakışması yok; bu paket yalnız yeni dosyalar ekliyor, ülkeler önceki paketlerde yok.
