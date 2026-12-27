# Perakende satış hacmi ve otomobil kayıtları (2026-12-15)

Türkiye ve takvim paketlerindeki 19 ekonomi için ekonomik takvimde izlenen iki tüketim göstergesi, **aylık, en eski veriden bugüne**. Toplam **37.707 satır**.

Dosyalar:
- `dot-perakende-otomobil-2026-12-15.csv` ve `.json`: veri (`note`: OECD seri anahtarı)
- `ham/perakende/oecd_kei_perakende_otomobil.csv`: OECD'den indirilen ham seri
- `../analiz/perakende_otomobil_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Göstergeler

Her gösterge için mevsimsellikten arındırılmış endeks (2015=100) ve geçen yılın aynı ayına göre değişim. Kaynak: OECD ana ekonomik göstergeler (DF_KEI).

| Gösterge | Ekonomi | En eski | Türkiye |
|---|---:|---|---|
| Perakende satış hacmi (NACE G47) | 16 | 1956 (ABD, Almanya, Japonya, İsviçre) | 2011-01 – 2026-09 |
| Binek otomobil kayıtları | 15 | 1947-12 (Kanada) | 1990-01 – 2026-08 |

Perakende serisi yok: Avustralya, Hindistan, Yeni Zelanda, Çin. Otomobil serisi yok: Brezilya, Fransa, Meksika, Rusya, Çin.

## Türkiye, son değerler (yıllık değişim)

- Perakende satış hacmi: Ağustos 2026 +%11,5; Eylül 2026 +%8,8.
- Binek otomobil kayıtları: Temmuz 2026 −%25,9; Ağustos 2026 −%30,3.

## Kontroller ve dikkat

- **Türkiye perakende:** `main`'deki Eurostat serisiyle (2022–2026, 57 ay) ortanca fark 1,15 puan, en büyük 3,6 puan. Fark arındırma yönteminden: OECD serisi mevsimsellikten, Eurostat serisi yalnız takvim etkisinden arındırılmış. İkisi de TÜİK verisidir.
- **Seriler biten ülkeler:** Euro Bölgesi ve İsviçre'de otomobil kayıtları 2018'de, Hindistan'da 2022'de, Yeni Zelanda'da 2021'de; Rusya'da perakende 2018'de bitiyor.
- **Boyut:** CSV 8 MB, JSON 11,5 MB.
- **Çakışma:** main ve açık PR #10–#33 ile dosya çakışması yok.
