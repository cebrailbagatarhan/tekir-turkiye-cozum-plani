# Yurt dışı takvim göstergeleri, 2. paket: en eski veriden bugüne (2026-12-14)

Bu paket, ekonomik takvimde öne çıkan göstergelerin Birleşik Krallık, Kanada, Avustralya, Çin, ABD, Japonya ve Euro Bölgesi için **mevcut en eski değerden** bugüne kadar olan geçmişini toplar. Tüm değerler kamuya açık resmî kaynaklardan (BIS, OECD, Dünya Bankası) alındı. Toplam **7.605 satır**.

Dosyalar:
- `claude-yurtdisi-takvim-gecmis-2-2026-12-14.csv` ve `.json`: veri (sütunlar: indicator, region, period, value, unit, status, source, source_url, note, tema)
- `ham/takvim/yurtdisi-takvim-ham7.txt`: kaynaktan okunan ham değerler
- `yurtdisi_takvim7.py` (veriler/ altında): ham dosyadan CSV/JSON üreten betik (`python3 yurtdisi_takvim7.py ham/takvim/yurtdisi-takvim-ham7.txt cikti.csv cikti.json`)

## Göstergeler ve en eski tarihler

| Gösterge | Bölge | İlk dönem | Son dönem | Satır |
|---|---|---|---|---|
| Politika faizi (BoE) | Birleşik Krallık | 1946-01 | 2026-11 | 971 |
| Politika faizi (BoJ) | Japonya | 1946-01 | 2026-11 | 855 |
| Politika faizi (Fed) | ABD | 1954-07 | 2026-11 | 869 |
| Politika faizi (BoC) | Kanada | 1960-07 | 2026-11 | 797 |
| Politika faizi (RBA) | Avustralya | 1976-04 | 2026-11 | 608 |
| Politika faizi (PBoC) | Çin | 1996-01 | 2026-11 | 371 |
| Politika faizi (ECB) | Euro Bölgesi | 1999-01 | 2026-11 | 335 |
| İşsizlik oranı | Kanada | 1955-01 | 2026-11 | 863 |
| İşsizlik oranı | Avustralya | 1978-02 | 2026-10 | 585 |
| İşsizlik oranı | Birleşik Krallık | 1983-01 | 2026-08 | 524 |
| TÜFE yıllık (yıllık ort.) | Kanada | 1915 | 2025 | 111 |
| TÜFE yıllık (yıllık ort.) | Avustralya | 1950 | 2025 | 76 |
| TÜFE yıllık (yıllık ort.) | ABD | 1956 | 2024 | 69 |
| TÜFE yıllık (yıllık ort.) | Japonya | 1956 | 2025 | 70 |
| TÜFE yıllık (yıllık ort.) | Birleşik Krallık | 1956 | 2025 | 70 |
| TÜFE yıllık (yıllık ort.) | Çin | 1985 | 2025 | 41 |
| Reel GSYH büyümesi | ABD, Japonya, Birleşik Krallık, Kanada, Avustralya, Çin | 1961 | 2025 | 6 × 65 |

## Kaynaklar

- **Politika faizi:** BIS WS_CBPOL, aylık, ay sonundaki geçerli oran. Faiz karar günleri değil, her ayın son günündeki oran yazıldı; karar ayları serideki değişim noktalarından okunabilir.
- **İşsizlik:** OECD DF_IALFS_UNE_M, 15+ yaş, mevsimsellikten arındırılmış.
- **TÜFE:** OECD DF_PRICES_ALL, ulusal TÜFE yıllık ortalamasının yıllık değişimi. Japonya 2021-2025 için OECD DF_PRICES_C2018_ALL (COICOP 2018) kullanıldı; 2019-2020 iki veri setinde aynı (0,5 ve -0,02).
- **GSYH:** Dünya Bankası WDI NY.GDP.MKTP.KD.ZG, sabit fiyatlarla büyüme, son güncelleme 2026-11-11.

## Dikkat edilmesi gerekenler

- **ABD faizi:** yaklaşık 1982 öncesi efektif federal fon oranıdır, sonrası hedef oran; 2008'den beri hedef aralığın orta noktası.
- **Japonya faizi:** BIS'te sıfır faiz ve miktarsal genişleme dönemlerinde (1999-03..2000-07, 2001-04..2006-02, 2013-05..2016-08) politika faizi yok; bu aylar boş bırakıldı, satır üretilmedi.
- **Avustralya faizi:** yaklaşık 1990 öncesi piyasa gecelik nakit oranıdır; aydan aya sıçramalar karar değil piyasa hareketidir.
- **Kanada faizi:** 1996 öncesi banka oranı, ilk yıllarda haftalık ihale oranına bağlı dalgalıdır.
- **Çin faizi:** 2019'a kadar 1 yıllık kredi faizi, sonrası 1 yıllık kredi piyasa faizi (LPR).
- **Birleşik Krallık işsizliği:** üç aylık hareketli ortalama; OECD değeri dönemin orta ayına atar.
- **Kırılmalar:** Kanada işsizliği 1975-12 ve Birleşik Krallık TÜFE'si 1988 dönemlerinde seri kırılması var (OECD bayrağı B); ilgili satırların notunda yazıyor.
- **ABD TÜFE 2025:** OECD'nin iki TÜFE veri setinde de henüz yok; satır eklenmedi.
- **Çin işsizliği:** OECD işgücü veri setinde Çin yok; bu pakette Çin işsizliği bulunmuyor.
- **TÜFE ve GSYH yıllık:** en eski veriye ulaşmak için yıllık frekans seçildi. Aylık TÜFE ve çeyreklik GSYH bu pakette yok.
- **OECD zaman sırası:** OECD JSON çıktısında dönem listesi kronolojik değil; her değer kendi dönem etiketiyle eşleştirildi ve kontrol değerleri kaynakla karşılaştırıldı (ör. ABD TÜFE 1974 = 11,05; Kanada TÜFE 1918 = 13,11; Çin GSYH 1961 = -27,27).

## Önceki paketlerle çakışma

- Önceki yurt dışı takvim paketi (PR #20) Euro Bölgesi ve AB ülkeleri ile ABD/Japonya için Eurostat kaynaklı işsizlik, HICP, sanayi üretimi, GSYH ve tüketici güveni içerir. Bu paketteki göstergeler oradaki serilerle aynı kaynak ve tanımı paylaşmıyor: ABD/Japonya için burada işsizlik yok, TÜFE tanımı (ulusal TÜFE, yıllık ortalama) Eurostat HICP'den farklıdır.
- Ana daldaki dosyalarda bu ülkeler için politika faizi geçmişi yok.

## Kalan işler

- Sanayi üretimi ve tüketici güveni: ABD, Japonya, Birleşik Krallık, Kanada, Avustralya, Çin
- Aylık TÜFE ve çeyreklik GSYH geçmişi
