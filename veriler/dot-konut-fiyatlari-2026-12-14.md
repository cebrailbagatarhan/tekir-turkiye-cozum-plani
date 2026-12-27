# Konut fiyatları: BIS seçilmiş konut fiyat endeksleri (2026-12-14)

Depoda konut fiyatı olarak yalnız Türkiye'nin reel endeksi (BIS, 2010–) ve TCMB KFE'nin birkaç güncel değeri vardı. Bu paket Türkiye, takvim paketlerindeki 18 ülke ve Euro Bölgesi için **nominal ve reel konut fiyatlarını en eski veriden bugüne çeyreklik** verir. Toplam **15.340 satır**.

Dosyalar:
- `dot-konut-fiyatlari-2026-12-14.csv` ve `.json`: veri (`note`: BIS seri anahtarı)
- `ham/konut_fiyat/bis_spp.json`: BIS'ten indirilen ham veri
- `../analiz/konut_fiyat_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Göstergeler

Her bölge için dört seri: nominal ve reel (TÜFE ile arındırılmış) endeks (2010=100) ile nominal ve reel yıllık değişim.

En eski veri: İtalya 1947, Japonya 1955 (2025-Q4'te bitiyor), Yeni Zelanda 1962, Güney Afrika 1966, Birleşik Krallık 1968, ABD/Almanya/Fransa/Kanada/Avustralya/İsviçre 1970, Euro Bölgesi 1975, Türkiye 2010. Son çeyrek çoğunlukla 2026-Q2.

## 2026-Q2, yıllık değişim

| | Nominal % | Reel % |
|---|---:|---:|
| Türkiye | 25,1 | −5,5 |
| İspanya | 12,1 | 8,6 |
| Rusya | 14,4 | 8,3 |
| Euro Bölgesi | 4,0 | 1,0 |
| ABD | 1,2 | −2,6 |
| Almanya | 0,6 | −2,0 |
| Kanada | −4,0 | −6,7 |
| Çin | −5,9 | −7,0 |

Türkiye'de konut fiyatları nominal olarak yükselirken enflasyonun gerisinde kaldı; reel olarak bir yılda %5,5 geriledi.

## Kontroller ve dikkat

- **Türkiye reel endeksi:** `main`'deki `ekonomi-ek-2026-12-13.csv` serisiyle (BIS, 66 çeyrek) en büyük fark 0,001.
- **BIS endeksleri** ulusal kaynaklardan derlenir; kapsam (yeni/ikinci el, kent/ülke) ülkeden ülkeye değişir. Ülkeler arası seviye değil, değişim karşılaştırılmalı. Türkiye'nin kaynağı TCMB konut fiyat endeksidir.
- **Reel seriler** BIS'in TÜFE ile arındırdığı değerlerdir.
- **Çakışma:** PR #18–#31 ile dosya çakışması yok.
