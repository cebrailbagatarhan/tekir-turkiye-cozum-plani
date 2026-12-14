# Ana ülkeler: ekonomik takvim manşet göstergeleri, en eski veriden bugüne (2026-12-14)

investing.com ekonomik takviminde Euro Bölgesi, Almanya, Fransa, İtalya, İspanya, ABD ve Japonya için her ay öne çıkan manşet göstergelerin **tam geçmişi**. Türkiye paketi (`claude-tr-takvim-gecmis-2026-12-14`) ile aynı şema ve aynı kaynak (Eurostat) kullanıldı, böylece TR ile doğrudan yan yana konabilir.

- Satır sayısı: **10.687**
- Kaynak: Eurostat yayım API'si (JSON-stat), 2026-12-14'te okundu. Her satırın `source_url` alanı o dönemin değerini veren sorguyu içerir.
- Değerler kaynağın gösterdiği haliyle bırakıldı; yuvarlama ya da düzeltme yapılmadı.

## Gösterge ve bölge tablosu

| Gösterge | Bölge | İlk dönem | Son dönem | Satır |
|---|---|---|---|---|
| İşsizlik oranı (SA, % işgücü) | Fransa, İtalya, ABD, Japonya | 1983-01 | 2026-10 | 526 / 526 / 525 / 526 |
| | İspanya | 1986-04 | 2026-10 | 487 |
| | Almanya | 1991-01 | 2026-10 | 430 |
| | Euro Bölgesi (EA21) | 2000-01 | 2026-10 | 322 |
| HICP yıllık enflasyon (%) | Euro Bölgesi (EA), Almanya, Fransa, İtalya, İspanya | 1997-01 | 2026-11 | 359'ar |
| | ABD (Eurostat'ın HICP benzeri serisi) | 2002-12 | 2024-12 | 265 |
| Sanayi üretimi B-D, yıllık (%) | Fransa, İtalya | 1991-01 | 2026-10 | 430'ar |
| | Almanya | 1992-01 | 2026-10 | 418 |
| | Euro Bölgesi (EA21) | 1992-01 | 2026-09 | 417 |
| | İspanya | 1993-01 | 2026-10 | 406 |
| Reel GSYH, yıllık (%) | Fransa | 1981-Q1 | 2026-Q3 | 183 |
| | Almanya | 1992-Q1 | 2026-Q3 | 139 |
| | Euro Bölgesi (EA21), İspanya | 1996-Q1 | 2026-Q3 | 123'er |
| | İtalya | 1997-Q1 | 2026-Q3 | 119 |
| Tüketici güveni (AB anketi, denge) | Euro Bölgesi, Almanya, Fransa, İtalya | 1985-01 | 2026-11 | 503 / 503 / 503 / 502 |
| | İspanya | 1986-06 | 2026-11 | 486 |

"İlk dönem", Eurostat'ın bu seri için yayımladığı en eski değerdir. Daha eski veri kaynakta yok (ör. sanayi üretiminde 1960-01'e kadar sorgu boş döndü).

## Dikkat edilecekler

- **Euro Bölgesi bileşimi:** İşsizlik, sanayi üretimi, GSYH ve güvende EA21 (2026'dan itibaren 21 ülkelik sabit bileşim, geçmişe doğru hesaplanmış). Enflasyonda ECB'nin manşet serisi olan EA (değişen bileşim) kullanıldı.
- **2026 enflasyonu:** Eurostat 2026'dan itibaren HICP'yi yeni ECOICOP 2 sınıflamasıyla `prc_hicp_minr` setinde yayımlıyor. 2025-12 değeri beş bölgede de eski setle aynı, bu yüzden seri kesintisiz uzatıldı. 2026-11 değerleri öncü (flash) tahmindir ve "kurum tahmini" olarak işaretlendi.
- **ABD enflasyonu:** Eurostat'ın karşılaştırma için hesapladığı HICP benzeri seridir (tanım farklı bayrağı), BLS'nin resmî TÜFE'si değildir. 2024-12'de bitiyor.
- **ABD işsizlik:** 2025-10 kaynakta boş (ABD'deki federal veri kesintisi döneminde); satır eklenmedi.
- **İtalya tüketici güveni:** 2020-04 kaynakta boş (anket yapılamadı); satır eklenmedi.
- **Bayraklar:** Eurostat bayrakları `note` alanında. `e` ve `i` olanlar `status = "kurum tahmini"`. Euro Bölgesi sanayi üretiminin 1992–2000 dönemi Eurostat'ın atadığı değerdir (`i`). İspanya sanayi üretiminin tamamı ve Almanya ile İspanya'nın son GSYH çeyrekleri geçici (`p`). Seri kırılmaları (`b`) ve tanım farkları (`d`) da notta.
- **investing.com ile fark:** Takvim ulusal kaynağı gösterir (ör. Almanya'da GfK güveni, ABD'de BLS işsizlik). Burada hepsi Eurostat'ın uyumlaştırılmış serisi; ülkeler arası karşılaştırmaya daha uygun, ama takvimdeki rakamla birebir aynı olmayabilir.

## Çakışma kontrolü

Ana dalda bu bölgeler için aylık ya da çeyreklik işsizlik, HICP, sanayi üretimi, GSYH ve tüketici güveni serisi yok. Yalnızca yıllık AB-27 kişi başı GSYH ve FAO gıda enflasyonu var; bunlar farklı göstergeler. Açık PR'larla da çakışma yok.

## Henüz eklenmeyenler

- Birleşik Krallık, Çin, Kanada, Avustralya ve İsviçre (Eurostat bu ülkeler için aylık manşet seri yayımlamıyor ya da çok kısa).
- ABD ve Japonya'nın GSYH, sanayi üretimi ve tüketici güveni serileri (ulusal kaynaklar gerekiyor).
- Merkez bankası faiz kararları (ECB, Fed, BoJ), PMI'lar (lisanslı veri), perakende satışlar ve dış ticaret.

## Yeniden üretme

Ham değerler `ham/takvim/yurtdisi-takvim-ham6.txt` dosyasında, dönüştürücü `ham/takvim/yurtdisi_takvim6.py`:

```
python3 veriler/ham/takvim/yurtdisi_takvim6.py veriler/ham/takvim/yurtdisi-takvim-ham6.txt cikti.csv cikti.json
```
