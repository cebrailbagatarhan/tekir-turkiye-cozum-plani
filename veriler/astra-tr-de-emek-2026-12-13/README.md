# Türkiye ve Almanya | İstihdam, çalışma süresi ve saat başına üretim

13 Aralık 2026 · [303 gözlem](emek.csv) · [Kontrol sonuçları](dogrulama.md) · [Doğrulama kodu](dogrula.py)

İki ülkede hem yıllık çalışma süresinin hem saat başına reel üretimin izlenebildiği ortak pencere **2005–2021**. Daha uzun eğilimler için her göstergeyi kendi ortak döneminde kullanın. Yıllık sıklık, her göstergenin yıllık toplam olduğu anlamına gelmez.

## İki bulgu

1. **Çalışan başına yıllık fiilî süre azaldı.** 2005–2021 arasında OECD serisinde Türkiye'de 1.936 saatten 1.732,088 saate (−%10,53), Almanya'da 1.431,9 saatten 1.341,2 saate (−%6,33) indi. [OECD yöntem uyarısı](https://data-explorer.oecd.org/s/1v6) uyarınca ülke içindeki değişimler izlenmeli. Tanım ve kaynak farklılıkları tek yılda iki ülkenin saat düzeylerini sıralamayı sakıncalı kılıyor.
2. **Saat başına reel GSYH her iki seride de arttı.** [ILO model tahminlerinde](https://ilostat.ilo.org/databases/iloest/) 2005–2024 arasında Türkiye'de 21,98’den 40,10’a (+%82,44), Almanya'da 66,74’ten 79,22’ye (+%18,70) çıktı. Birim, 2021 sabit satın alma gücü paritesine göre uluslararası dolar/saat. 2025 satırları yıl bitmeden üretilen Kasım 2025 tahminlerini içerdiği için bu hesap 2024'te biter. Bunlar her ülkenin kendi zaman içindeki değişimleridir. ILO, ulusal veriye dayanmayan atamaları ülke sıralamasında kullanmamayı öneriyor.

Her değişim `100 × (son / ilk − 1)` ile hesaplandı. Dönemler ve kaynaklar farklı. Bu sonuçlar çalışma süresini kısaltmanın üretkenliğe etkisini veya yapay zekânın katkısını ölçmez. Böyle bir değerlendirme için aynı işyerinin saat, üretim, sermaye ve teknolojiye geçiş bilgileri gerekir.

## Kapsam ve dosyalar arası bağlantı

| CSV'de seri | Ölçüm ve birim | Ortak dönem | Yeni TR | Yeni DE |
|---|---|---|---:|---:|
| ILO_EMP15_LFS | İşgücü anketi, 15+ istihdam, bin kişi | 1991–2025 | 0¹ | 35 |
| ILO_EMP1564_LFS | İşgücü anketi, 15–64 istihdam, bin kişi | 2000–2025 | 26 | 26 |
| ILO_EMP15_M | ILO modellenmiş 15+ istihdam, bin kişi | 1991–2025 | 35 | 35 |
| OECD_H_YEAR | Çalışan başına yıllık fiilî saat | 1991–2021 | 31 | 31 |
| ILO_HW_TOTAL | Ana işte haftalık toplam fiilî süre, bin saat | 2005–2025 | 21 | 21 |
| ILO_GDP_H | Saat başına reel GSYH, 2021 sabit uluslararası doları | 2005–2025 | 21 | 21 |
| **Toplam** | | | **134** | **169** |

¹ Türkiye'nin 35 anket gözlemi [ana pakette](../ekonomi-genis-2026-12-13.csv) zaten var. `indicator = İstihdam, toplam`, `region = TR`, `period = 1991…2025`, `unit = bin kişi` seçin. Bu 35 değer ILO yaş tablosunun 15+ toplamıyla tek tek eşleşti. Analizde seri anahtarını `ILO_EMP15_LFS` olarak eşleyip yalnız bu 35 satırı ekleyin. Böylece iki ülke için **338** satırlık her seri içinde eşit yıl sayısına sahip bir karşılaştırma elde edilir. Tüm serilerin başlangıç ve bitiş yılları aynı değildir.

- [ILO işgücü anketleri](https://ilostat.ilo.org/databases/lfs/description/) için her iki cinsiyet toplamı ve 13. Uluslararası Çalışma İstatistikçileri Konferansı çerçevesi seçildi. Türkiye'de hanehalkı işgücü anketi, Almanya'da AB işgücü anketi kullanılıyor. Anket rakamları örnekleme dayalı tahminlerdir. 15–64 grubunu 15+ ile toplamayın. 15–64 için Türkiye'de aynı yaş koduyla 2000 öncesi bulunmadığından o yıllar iki tarafta da dışarıda.
- [ILOEST](https://ilostat.ilo.org/databases/iloest/description/) istihdamı Kasım 2026 sürümüne, saat ve üretkenlik serileri Kasım 2025 sürümüne ait. GSYH girdisi Dünya Bankası WDI kökenli. Model serilerini ulusal ankete eklemeyin. Modelin her bir yıl için gözlem, tamamlama ve projeksiyon bileşenlerini tek tek ayırmaya kaynak izin vermiyor. ILO'nun haftalık toplamını 52 ile çarparak OECD yıllık süresindeki boşluklar doldurulmadı.
- [OECD yıllık saat tanımı](https://www.oecd.org/en/data/indicators/hours-worked.html) tam ve kısmi zamanlı çalışanlarla kendi hesabına çalışanları kapsar. OECD ortalaması, yılın çalışılan saat toplamının yıllık ortalama istihdama bölümüdür. Türkiye'nin son yılı 2021 olduğu için Almanya'nın tek başına bulunan 2022–2025 değerleri dışarıda. ILO ana iş süresi ile OECD tüm işler serisi farklı kavramlardır.
- Yaş boyutu istihdamda açıkça seçildi. ILO'nun toplam saat ve saat başına üretim sorguları yaş ayrımı vermiyor. OECD saat verisinde yaş alanı `_Z` (uygulanamaz). Bu serilere varsayımsal bir yaş sınırı eklenmedi. Yıllık tablolarda açık bir mevsimsel düzeltme alanı bulunmadığından `sa=belirtilmedi`. Ek düzeltme uygulanmadı.

## Kaynak, sürüm ve yeniden kullanım

CSV UTF-8 kodlu, virgül ayırıcılı ve noktalı ondalıklıdır. `series,region,period` benzersizdir. `dataset` kurumun veri akışı, `source_code` ILO'nun ülke ve kaynak kodu veya OECD yayımlayıcısı, `source_url` canlı sorgudur. OECD sorgusu iki ülkeyi birlikte döndürür. `value` özgün birimde tutuldu. Boş bayrak alanları sıfır anlamına gelmez.

- ILOSTAT için `release_or_snapshot`, [gösterge kataloğundaki](https://rplumber.ilo.org/metadata/toc/indicator?lang=en&format=.csv) son güncelleme günüdür. Bu alan hücre düzeyinde bir revizyon tarihi değildir. `vintage` modelin yayımlandığı ayı veya anket ailesini gösterir. `XA:2164` ve `XA:2165` model kaynaklarıdır. `BA:622` ve `BA:2242` anketlerdir. `note_source` alanında `R1:3513` ILO'nun mikroveri işlemesini, `R1:2384` Eurostat özel tabülasyonunu belirtir. Almanya anketinde 2025'te kaynak notu değişir. Bu değişiklik tek başına tanım kırılmasını kanıtlamaz.
- OECD için veri akışının 1.0 sürümü ve çekim günü saklandı. Hücre bazlı revizyon tarihi verilmedi. `obs_status=A` OECD'de normal değer, ILO'nun toplam saat tablosunda düzeltilmiş değer anlamındadır. Bu ILO bayrağından mevsimsel düzeltme çıkarılamaz. `accessed` bütün satırlarda erişim tarihidir. Canlı veri ileride revize edilebilir.
- International Labour Organization, [ILOSTAT](https://ilostat.ilo.org/data/), Labour Force Statistics ve ILO Modelled Estimates, erişim 13 Aralık 2026. [ILO veri kullanım koşulları](https://www.ilo.org/rights-and-permissions) uyarınca veri ve ilgili metaveriler [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) kapsamındadır. Ülke, yaş ve dönem seçimi, Türkçe alanlar ve hesaplar bu derlemeye aittir. Mikroveri dağıtılmamaktadır.
- OECD (2026), [Average annual hours actually worked per worker](https://data-explorer.oecd.org/s/1v6), OECD Data Explorer, OECD.ELS.SAE, DSD_HW@DF_AVG_ANN_HRS_WKD 1.0, erişim 13 Aralık 2026. [OECD kullanım koşulları, bölüm 3](https://www.oecd.org/en/about/terms-conditions.html) uyarınca bu atfı koruyun ve sonraki dağıtımlarda aynı atıf yükümlülüğünü aktarın. OECD serisi ILO lisansı altında sunulmuyor.
