# Öncü göstergeler ve iş dünyası güveni (2026-12-15)

Türkiye ve takvim paketlerindeki 19 ekonomi için OECD bileşik öncü göstergesi (CLI) ve bileşik iş dünyası güven göstergesi (BCI), **aylık, en eski veriden Kasım 2026'ya**. Toplam **21.615 satır**.

Dosyalar:
- `dot-oncu-gostergeler-2026-12-15.csv` ve `.json`: veri (`note`: OECD seri anahtarı)
- `ham/oncu/oecd_cli_bci.csv`: OECD'den indirilen ham seri
- `../analiz/oncu_gosterge_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Göstergeler

| Gösterge | Kaynak | En eski | Kapsam |
|---|---|---|---|
| Bileşik öncü gösterge (CLI), uzun dönem ort.=100 | OECD DF_CLI | 1955-01 (ABD); Türkiye 1987-12 | 16 ekonomi (İsviçre, Yeni Zelanda, Rusya ve Euro Bölgesi'nde yok) |
| İş dünyası güven göstergesi, OECD bileşik endeksi | OECD DF_CLI | 1950-01 (ABD); Türkiye 1991-01 | 20 ekonomi (Rusya 2022-01'de bitiyor) |

Tüketici güveni bu pakette yok; PR #22 ve #26'da.

## Okuma

- 100'ün üstü: uzun dönem ortalamasının üstünde (genişleme), altı: altında. CLI'de 100'ün üstünde ve yükselen değer, 6–9 ay sonrası için büyüme işaretidir.
- **Kasım 2026:** Türkiye CLI 101,0, BCI 99,6. CLI'si en yüksek ekonomiler Meksika (102,2), Brezilya ve Hindistan (102,1); en düşük Çin (96,5).

## Kontroller ve dikkat

- **Türkiye CLI:** `main`'deki `ekonomi-ek-2026-12-13.csv` serisiyle (2018–2026, 107 ay) en büyük fark 0,001.
- **Genlik ayarlı seriler** her yayında geriye doğru revize edilir; değerler 15 Aralık 2026 indirmesidir.
- **BCI** ulusal iş anketlerinden (Türkiye'de TCMB İktisadi Yönelim Anketi) OECD'nin uyumlaştırdığı endekstir; ulusal manşet endekslerle aynı ölçekte değildir.
- **Çakışma:** main ve açık PR #10–#32 ile dosya çakışması yok.
