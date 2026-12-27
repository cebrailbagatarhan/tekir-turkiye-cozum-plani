# Finansal piyasalar: döviz kurları, faizler, tahvil getirileri ve borsa endeksleri (2026-12-14)

Depoda döviz kurları yalnız Türkiye için (TCMB, 2018–) ve uzun vadeli faiz yalnız yıllık olarak vardı. Bu paket Türkiye ve takvim paketlerindeki 19 ekonominin piyasa serilerini **en eski veriden bugüne aylık** olarak toplar. Toplam **54.256 satır**.

Dosyalar:
- `dot-finansal-piyasalar-2026-12-14.csv` ve `.json`: veri (`note` sütununda kaynaktaki seri anahtarı var)
- `ham/finansal/`: kaynaklardan indirilen ham seriler (yalnız kullanılan sütunlar)
- `../analiz/finansal_piyasa_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyalardan)

Kapsam: Türkiye, ABD, Euro Bölgesi, Almanya, Fransa, İtalya, İspanya, Birleşik Krallık, Japonya, Çin, Kanada, Avustralya, İsviçre, Yeni Zelanda, Güney Kore, Hindistan, Brezilya, Meksika, Güney Afrika, Rusya.

## Göstergeler

| Gösterge | Kaynak | En eski | Son |
|---|---|---|---|
| Döviz kuru, ulusal para / ABD doları (aylık ortalama) | BIS WS_XRU | 1791-01 (Birleşik Krallık); Türkiye 1950-01 | 2026-11 |
| Uzun vadeli faiz (devlet tahvili getirisi, çoğunlukla 10 yıl) | OECD DF_FINMARK | 1953-04 (ABD) | 2026-11 |
| Kısa vadeli faiz (3 aylık piyasa faizi) | OECD DF_FINMARK | 1956-01 (Kanada) | 2026-11 |
| Hisse senedi fiyat endeksi (2015=100) | OECD DF_FINMARK | 1955-01 (Fransa, İsviçre); Türkiye 1988-01 | 2026-11 |
| Türkiye: reeskont faizi, mevduat faizi, para politikasıyla ilişkili faiz | IMF MFS_IR (TCMB) | 1964-01 / 1978-12 / 1986-04 | 2026-10 |

## Son değerler (Kasım 2026)

- **Kurlar (1 ABD doları):** 50,37 TL; 0,904 avro; 159,0 yen.
- **10 yıllık tahvil:** ABD %4,97, Almanya %3,30, Japonya %2,64, Brezilya %9,29.
- **Türkiye (Ekim 2026):** para politikası faizi %34,5, ortalama mevduat faizi %42,6.

## Kontroller

- **TRY/USD:** `main`'deki TCMB gösterge kuruyla (2018-01 – 2026-11, 107 ay) karşılaştırıldı. Ortanca fark %0,34. En büyük farklar (%7, Kasım–Aralık 2021) dalgalı aylarda; TCMB serisi ayın 15'inden sonraki ilk iş gününün kuru, BIS serisi ay ortalaması.
- **Çakışma:** PR #18–#27 ile dosya çakışması yok.

## Dikkat edilmesi gerekenler

- **Döviz kurları** 1 ABD doları karşılığı ulusal paradır; ABD için kur yoktur. Euro ülkelerinde 1999 öncesi ulusal para sabit dönüşüm kuruyla avroya, Türkiye'de 2005 öncesi değerler yeni TL'ye çevrilmiştir (BIS uygulaması). Euro Bölgesi serisi 1974'e uzanır; 1999 öncesi değerler BIS'in geriye doğru hesapladığı değerlerdir.
- **Türkiye'nin tahvil getirisi ve kısa vadeli piyasa faizi** OECD'de yok. TCMB'de var ama EVDS API anahtarı gerekiyor. Yıllık uzun vadeli faiz `ekonomi-ek-2026-12-13.csv` içinde (OECD EO).
- **Rusya:** OECD serileri 2018–2022'de bitiyor; kur (BIS) güncel.
- **Hisse senedi endeksleri** OECD'nin genel endeksleridir (ör. Türkiye için BIST tüm), ülke içinde dönemler arası karşılaştırma içindir; ülkeler arası seviye karşılaştırması anlamlı değildir.
- **Para politikası faizi:** IMF'nin "para politikasıyla ilişkili faiz" serisi TCMB'nin politika faizidir; `main`'deki repo faizi serisiyle kavram olarak örtüşür ama ay sonu/ortalama farkı olabilir.
- **Boyut:** CSV 10 MB, JSON 15 MB.
