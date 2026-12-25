# Para politikası ve aktarım veri paketi (21 Aralık 2026)

**Dosyalar:** `para-politikasi-2026-12-21.csv` / `.json` (10.319 satır). Şema ekonomi-ek paketiyle aynı:
`indicator,region,period,value,unit,status,source,source_url,note,tema`. Tema: "Para politikası ve aktarım".
Ham veri: `veriler/ham/para_politikasi/` (yaklaşık 1,3 MB, indirme zamanı ve adresler `INDIRME.txt` içinde).
Betik: `analiz/para_politikasi_veri.py`.

## Kapsam

Bölgeler (ISO-2): TR, BR, MX, PL, HU, ZA, CO, CL, ID, IN, US, XM (Euro Bölgesi). Dönem: 2015-01'den BIS'teki son gözleme kadar.

| Gösterge | Sıklık | Son dönem | Not |
|---|---|---|---|
| Merkez bankası politika faizi (ay sonu) | aylık (günlükten) | 2026-12 (ay tamamlanmadı) | 12 bölge |
| TÜFE yıllık enflasyon | aylık | 2026-10 (IN: 2026-09) | 12 bölge |
| Reel politika faizi (ex post) | aylık | 2026-10 | kurum hesaplaması |
| Nominal döviz kuru, ulusal para / ABD doları (aylık ortalama) | aylık | 2026-11 | US hariç (USD/USD) |
| Merkez bankası toplam varlıkları, ulusal para / ABD doları | aylık | 2026-07 ile 2026-10 arası | CO yok |
| Merkez bankası toplam varlıkları, GSYH % | çeyreklik (YYYY-Qn) | 2026-Q2 / Q3 | CO yok |

## Kaynak

Bank for International Settlements, BIS Data Portal (https://data.bis.org), SDMX REST API v2
(`https://stats.bis.org/api/v2/data/dataflow/BIS/{akış}/1.0/{anahtar}?...&format=csv`). BIS kullanım koşulları
(https://www.bis.org/terms_conditions.htm) kaynak gösterilerek yeniden kullanıma izin verir. BIS bu serileri ulusal merkez bankaları ve istatistik kurumlarından derler.

- Politika faizi: `WS_CBPOL/1.0/D.{bölgeler}` (günlük). Çapraz kontrol için `M.{bölgeler}` (BIS ay sonu) de indirilir.
- TÜFE: `WS_LONG_CPI/1.0/M.{bölgeler}.771` (771 = bir önceki yılın aynı ayına göre % değişim).
- Kur: `WS_XRU/1.0/M.{bölgeler}..A` (A = dönem içi ortalama; 1 USD karşılığı ulusal para).
- Merkez bankası varlıkları: `WS_CBTA/1.0/M.{bölgeler}.B.XDC+USD..N` ve `Q.{bölgeler}.B.XDF_R_B1GQ..N` (BIS-spliced, kırılma düzeltmesiz).

Satır bazında `source_url` alanı ilgili bölgenin tekil API sorgusunu verir.

## Yöntem

- **Ay sonu politika faizi:** BIS günlük serisinde her ayın son geçerli gözlemi. BIS'in kendi aylık ay sonu serisiyle örtüşen bütün aylarda değerler aynı çıktı (betik bunu her çalışmada kontrol eder). BIS aylık serisinde henüz yer almayan aylar (tüm bölgelerde 2026-12, Hindistan'da 2026-10) ay tamamlanmadan alınmış olabilir. Bu satırların `note` alanı "AY TAMAMLANMAMIŞ OLABİLİR" diye başlar ve son gözlem tarihini verir. Her ülkenin faiz tanımı (örneğin TR için 1 hafta vadeli repo, XM için 18.09.2024'ten beri mevduat faizi) `note` alanında BIS'ten alındığı gibi yer alır.
- **Reel politika faizi (ex post):** ay sonu politika faizi eksi aynı ayın yıllık TÜFE'si, basit fark (Fisher düzeltmesi yok). `status = "kurum hesaplaması"`. Beklenen enflasyon yerine gerçekleşen geçmiş 12 aylık enflasyon kullanıldığından, enflasyonun hızla düştüğü dönemlerde ileriye dönük (ex ante) reel faizi olduğundan düşük gösterir.
- Diğer bütün satırlar BIS'te yayımlandığı gibi alındı (`status = "gerçekleşme"`). Yalnızca yuvarlama yapıldı (4–6 ondalık).

## Türkiye için öne çıkan rakamlar

- **Son politika faizi:** %36. Bu, 2026-11 ay sonu değeri ve BIS günlük serisinin 2026-12-04 tarihli son gözlemi. 2026-10'da %37'den %36'ya inmiş. Zirve %50 (2024-03 – 2024-11 dönemi).
- **Son yıllık TÜFE:** %29,77 (2026-10). Zirve %85,51 (2022-10).
- **Ex post reel politika faizi:** +6,23 puan (2026-10). En düşük değer −75,39 puan (2022-11). 2023 sıkılaşmasından sonra ilk pozitif değer 2024-09'da, en yüksek değer +10,95 puan (2025-06). 2026-10'da karşılaştırma grubunda Türkiye'nin üstünde yalnızca Brezilya var (+9,12).
- **TRY/USD (aylık ortalama):** 2015-01'de 2,34, 2026-11'de 50,37. Yaklaşık 21,6 kat. Son 12 ayda %19,1 değer kaybı (2025-11 → 2026-11).
- **TCMB toplam varlıkları:** GSYH'nin %16,8'i (2026-Q2). Zirve %33,8 (2021-Q4). Ayrıca 14.200,8 milyar TL, yani 284,3 milyar USD (2026-10).

## Sınırlılıklar ve alınamayanlar

- **Kolombiya (CO) merkez bankası toplam varlıkları alınamadı:** BIS `WS_CBTA` akışında CO serisi yok.
- **ABD TÜFE'sinde 2025-10 ve 2026-10 alınamadı:** BIS serisinde bu aylar boş. Bu aylarda ABD için reel faiz de hesaplanmadı.
- **Hindistan:** politika faizinin BIS günlük serisi 2026-10-19'da, TÜFE serisi 2026-09'da bitiyor.
- **Türkiye 2026-12 politika faizi:** BIS günlük serisinin son gözlemi 2026-12-04. Bu tarihten sonra alınan PPK kararları pakete yansımıyor. Diğer bölgelerin 2026-12 değerleri de ay içi son gözlemdir.
- ABD için nominal kur satırı yok (USD/USD = 1). Euro Bölgesi kuru EUR/USD değil, USD başına EUR olarak verilir (1 USD = x EUR).
- Merkez bankası bilanço serileri BIS'in birleştirdiği (spliced) seriler. Ulusal kaynaklardaki tanım ve kapsam değişiklikleri seviyelerde kırılma yaratabilir; kırılma düzeltmeli (TRANSFORMATION=B) sürümler alınmadı.
- BIS TÜFE serileri ulusal tanımlara dayanır (TR: TÜİK TÜFE). Baz yılı ve sepet farkları ülkeler arası karşılaştırmayı sınırlar.
- Bu pakette BIS borç servis oranı, konut fiyatı, kredi ve reel efektif kur yok; bunlar ekonomi-ek paketinde (`veriler/ham/ek/bis_*.csv`) yer alıyor.

## Yeniden üretme

```
python analiz/para_politikasi_veri.py          # BIS'ten indir + işle
python analiz/para_politikasi_veri.py --isle   # yalnız veriler/ham/para_politikasi/ altından üret
```

Doğrulama: (indicator, region, period) tekrarı yok, zorunlu alanlarda boş değer yok, CSV ile JSON satır sayıları eşit (10.319). Tekil BIS sorgularıyla altı değer kontrol edildi ve hepsi eşleşti: TR TÜFE 2022-10 = 85,5148, TR TÜFE 2026-10 = 29,7687, TRY/USD 2026-11 = 50,374194, TR politika faizi 2024-03 = 50, TCMB varlıkları/GSYH 2026-Q2 = 16,784, TR günlük politika faizi 2026-12-04 = 36. `--isle` modu aynı dosyaları bayt bayt yeniden üretiyor.
