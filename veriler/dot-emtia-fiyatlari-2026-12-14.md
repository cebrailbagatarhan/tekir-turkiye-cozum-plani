# Emtia ve ürün fiyatları: en eski veriden bugüne (2026-12-14)

Depoda emtia fiyatları yoktu (yalnız birkaç dağınık Brent değeri). Bu paket dünya emtia fiyatlarını ve Türkiye'deki gıda ve enerji fiyat değişimini resmî kaynaklardan **en eski veriden bugüne** toplar. Toplam **51.691 satır**.

Dosyalar:
- `dot-emtia-fiyatlari-2026-12-14.csv` ve `.json`: veri (şema: indicator, region, period, value, unit, status, source, source_url, note, tema)
- `ham/emtia/`: kaynaklardan alınan ham dosyalar (Pink Sheet'ten yalnız seçilen sütunlar)
- `../analiz/emtia_fiyat_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyalardan)

## İçerik

| Grup | Seri sayısı | Kaynak | Dönem | Birim |
|---|---:|---|---|---|
| Enerji: ham petrol (Brent, Dubai, WTI, ortalama), doğal gaz (ABD, Avrupa), LNG Japonya, kömür | 8 | Dünya Bankası Pink Sheet | 1960-01 – 2026-11 | ABD doları |
| Tarım: buğday (2), mısır, arpa, sorgum, pirinç (2), soya, soya yağı ve küspesi, palm, ayçiçek, kolza, hindistan cevizi yağı, yer fıstığı, şeker, kahve (2), kakao, çay, pamuk, kauçuk, muz, portakal, sığır, tavuk, kuzu | 27 | Dünya Bankası Pink Sheet | 1960-01 – 2026-11 | ABD doları |
| Gübre: üre, DAP, potasyum klorür, fosfat kayası | 4 | Dünya Bankası Pink Sheet | 1960-01 – 2026-11 | ABD doları/ton |
| Metaller: alüminyum, bakır, demir cevheri, kurşun, kalay, nikel, çinko; altın, gümüş, platin | 10 | Dünya Bankası Pink Sheet | 1960-01 – 2026-11 | ABD doları |
| Emtia fiyat endeksleri (toplam, enerji, enerji dışı, tarım, içecek, gıda, hammadde, gübre, metal, baz metal, değerli metal) | 11 | Dünya Bankası Pink Sheet | 1960-01 – 2026-11 | 2010=100 |
| FAO gıda fiyat endeksi ve alt endeksleri (et, süt, tahıl, yağ, şeker) | 6 | FAO | 1990-01 – 2026-11 | 2014–2016=100 |
| Türkiye tüketici fiyatları: gıda ve 8 alt grup, elektrik, gaz, akaryakıt | 12 | Eurostat HICP (TÜİK) | 1997-01 – 2026-10 | yıllık % |

Bir serinin ilk tarihi 1960'tan sonraysa, kaynak seriyi o tarihte başlatıyor (ör. WTI 1982, ayçiçek yağı 2002).

## Öne çıkanlar (Kasım 2026, bir yıl öncesine göre)

- **Brent** 95,3 $/varil (+%50). Seri zirvesi Temmuz 2008 (133,9).
- **Avrupa doğal gazı** 28,4 $/milyon BTU (+%172). Zirve Ağustos 2022 (70,0).
- **Bakır** 13.109 $/ton (+%21); zirve Ekim 2026 (14.508).
- **Altın** 3.821 $/ons (−%6,5); zirve Şubat 2026 (5.020).
- **Buğday (ABD HRW)** 281 $/ton (+%14); zirve Mayıs 2022 (522).
- **FAO gıda fiyat endeksi** 132,0 (+%5,4); zirve Mart 2022 (160,2).
- **Türkiye gıda enflasyonu (HICP)** Ekim 2026'da yıllık %27,0.

## Dikkat edilmesi gerekenler

- **Pink Sheet fiyatları nominal ABD dolarıdır.** Reel karşılaştırma için enflasyonla düzeltmek gerekir. Bazı seriler Dünya Bankası'nca durdurulmuş: arpa ve sorgum Ağustos 2020'de bitiyor.
- **Pink Sheet'teki her ürün pakette yok.** Kereste, alt çay mezatları, AB/ABD şekeri, tütün gibi 22 seri ve beş alt endeks (yağlar ve küspeler, tahıllar, diğer gıda, kereste, diğer hammaddeler) alınmadı; ham dosyanın tamamı Dünya Bankası sayfasında.
- **Türkiye serisi HICP'dir,** TÜİK'in manşet TÜFE alt kalemleriyle aynı değildir. 2025-12'ye kadar eski sınıflama (ECOICOP), 2026'dan itibaren yeni sınıflama (COICOP 2018). İki sınıflamanın örtüştüğü 2025 aylarında fark en çok 0,5 puan; seri 2026-01'den yeni sınıflamayla devam eder.
- **Türkiye'de ürün düzeyinde fiyat (ör. kg ekmek fiyatı)** TÜİK'in madde fiyatlarındadır; TÜİK portalı otomatik erişime kapalı olduğu için alınamadı.
- **Boyut:** paket büyük (CSV 11 MB, JSON 16 MB).
- **Çakışma:** PR #18–#26 ile dosya çakışması yok.
