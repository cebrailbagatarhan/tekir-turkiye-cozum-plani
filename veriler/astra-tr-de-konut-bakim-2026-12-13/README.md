# Türkiye ve Almanya’da konut bütçesi, yaş yapısı ve bakım

13 Aralık 2026’da erişilen kaynaklardan 20 göstergenin yıllık serilerinde **1.455 yeni ülke-yıl gözlemi**. Her seri için iki ülkede de değer bulunan yıllar kullanıldı. Türkiye’nin ana paketteki 131 gözlemi bu sayı dışında. İki dosyada da anahtar `series,region,period`. TR Türkiye’yi, DE Almanya’yı gösterir.

## Öne çıkan sonuçlar

- **Konut** · 2025’te piyasa kirası ödeyen hanelerde yaşayanların Türkiye’de %34,4’ü, Almanya’da %13,2’si gelirlerinin %40’ını aşan konut gideri olan hanelerdeydi. Fark **21,2 yüzde puan**. Aynı yıl kira/gelir göstergeleri sırasıyla %30 ve %20. İlk karşılaştırma belirli bir eşiği aşan kişilerin payını, ikincisi kiranın bütçedeki ağırlığını ölçer.
- **Fiyatlar** · 2024’ten 2025’e yıllık reel konut fiyat endeksi Türkiye’de %3,81 düştü, Almanya’da %0,72 yükseldi. Hesap `100 × (RHP₂₀₂₅ / RHP₂₀₂₄ − 1)`. Ülkelerin fiyat seviyeleri veya konut satın almak için gereken gelir buradan çıkarılamaz.
- **Bakım** · 2025’te üç yaş altındaki çocukların haftada en az bir saat formel bakım veya eğitime katılımı Türkiye’de %0,9 ve Almanya’da %26,2. Fark **25,3 puan**. Eşik 30 saate çıktığında oranlar %0,7 ve %16,3. Bunlar anket tahminleri. Aile içi bakım, karşılanamayan talep ve boş kontenjan bu serilerle ölçülemiyor.
- **Yaş yapısı** · 2025’te 15–64 yaşındaki her 100 kişiye Türkiye’de 65 yaş ve üzeri 15,45 kişi, Almanya’da ise 37,98 kişi düşüyor. 1 Ocak’ta üç yaş altındaki nüfus ise Türkiye’de 2.891.851, Almanya’da 2.118.482 kişi. Bu toplamlar üç tek yaşın toplamı. Yıl başı nüfusunu anket yüzdesiyle çarparak kesin hizmet açığı hesaplanamaz.

## [Konut ve hane bütçesi](konut.csv) · 398 satır

| Kod | Ölçü ve kaynak tablosu | Ortak yıllar | Satır |
|---|---|---|---:|
| HPI / RHP | OECD nominal / reel konut fiyatı | 2010–2025 | 32 + 32 |
| RPI | OECD kira fiyat endeksi | 1982–2025 | 88 |
| HPI_RPI | OECD konut fiyatı / kira endeksi | 2010–2025 | 32 |
| gider / kira | Eurostat ilc_mded01 / ilc_mded02, toplam konut gideri / oturulan konutun kirası, her biri harcanabilir hane gelirinin yüzdesi | 2006–2009, 2011–2025 | 38 + 38 |
| yuk40 | Eurostat ilc_lvho07c, piyasa kirası ödeyenlerde aşırı konut maliyeti yükü | 2010–2025 | 32 |
| izin21 / izin | Eurostat sts_cobp_a, ruhsat verilen konut sayısı endeksi / bin konut | 1994–2025 / 2005–2025 | 64 + 42 |

[OECD tanımları](https://www.oecd.org/en/data/indicators/housing-prices.html) uyarınca 2015=100. RHP için nominal konut endeksi ülkenin ulusal hesaplarındaki tüketim harcamaları deflatörüyle düzeltilir. S kodu mevsim düzeltmesi yapıldığını, takvim düzeltmesi yapılmadığını gösterir. HPI_RPI doğrudan OECD’den alındı. Yıllık ortalamaların birbirine bölünmesi aynı sonucu vermeyebilir. Türkiye için ortak fiyat/gelir endeksi bulunamadı. RPI, TCMB Yeni Kiracı Kira Endeksi veya TÜİK TÜFE kira alt kalemiyle birleştirilmedi. Yeni sözleşmeler ile devam eden kira ilişkilerini kapsayan fiyatlar farklı hareket edebilir.

EU-SILC tablolarında dönem anket yılıdır. Gelirin referans dönemi farklı olabilir. Gider ve kira serilerinde gelir grubu ve hane tipi için TOTAL seçildi. Kira göstergesi kiraya ilişkin bütçe payıdır. Konut gideri göstergesi daha geniş bir gider ve hane kapsamı kullanır. İkisi birbirinden çıkarılamaz. Türkiye’de 2010 için iki pay da eksik. [Aşırı yük](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary:Housing_cost_overburden_rate) için konut yardımları düşüldükten sonra toplam konut masrafı harcanabilir gelirin **%40’ından büyük** olmalı. Payda RENT_MKT grubundaki kişilerdir.

Ruhsatlar BPRM_DW, toplu yaşam binaları hariç konut binalarındaki birimlerdir (CPA_F41001_X_410014). NSA mevsim ve takvim düzeltmesi yapılmadığını gösterir. Aynı faaliyetin 2021=100 endeksi daha erken yıllara uzanır. Bin konut serisiyle toplanamaz. Almanya’nın 1994–1999 endeks değerleri tahmin. Ruhsat sayısı tamamlanan veya satışa çıkan konut sayısını vermez.

## [Demografi ve bakım](demografi.csv) · 1.057 satır

| Kod | Ölçü | Ortak yıllar | Yeni satır |
|---|---|---|---:|
| SP.POP.0014.TO.ZS / SP.POP.1564.TO.ZS | WDI, 0–14 ve 15–64 yaşların toplam nüfustaki payı | 1960–2025 | 132 + 132 |
| SP.POP.65UP.TO.ZS | WDI, 65+ nüfus payı | 1960–2025 | 66 DE |
| SP.POP.DPND.OL | WDI, 100 × (65+ / 15–64) | 1960–2025 | 132 |
| SP.DYN.TFRT.IN | WDI, dönem toplam doğurganlık hızı | 1960–2024 | 65 DE |
| yas0 / yas1 / yas2 | Eurostat demo_pjan, 1 Ocak’ta bir yaşından küçükler, bir ve iki yaşındakiler, her iki cinsiyet toplamı | 1960–2000, 2008–2025 | 3 × 118 |
| yas80 | Eurostat demo_pjanind, 1 Ocak’ta 80+ nüfus payı | 1960–1990, 2008–2021, 2023–2025 | 96 |
| bakim1 / bakim30 | Eurostat tepsr_sp210 / ilc_caindformal, Y_LT3 yaş grubunda haftada en az 1 / 30 saat formel bakım veya eğitim | 2006–2025 | 40 + 40 |

Türkiye’nin 65+ payı ve doğurganlığı [ana dosyada](../ekonomi-genis-2026-12-13.csv). `region=TR` ve `source_url` içindeki WDI koduyla seçilir. 66 + 65 değer dört ondalık basamak hassasiyetinde doğrulandı. Ana dosyadaki toplam yaş bağımlılığının payına çocuklar da girer. Buradaki yaşlı bağımlılığı yalnızca 65+ nüfusu sayar. Emekli veya çalışan sayısı kullanılmaz.

WDI yaş dağılımı [BM nüfus tahminlerini](https://population.un.org/wpp/) içerir. Son yıllar model veya projeksiyon girdisi içerebilir. API her yıl için bu ayrımı vermediğinden bu değerlerin tümü nüfus tahmini olarak işaretlendi. Eurostat yıl başı nüfusu ayrı tutuldu. Geleceğe ilişkin senaryo üretilmedi. Yaş, tek başına bakıma muhtaçlığı göstermez. Y_LT3 tam 0–2 yaştır. Üç yaşını dolduranlar dışarıdadır. 30 saat grubu en az bir saat grubunun alt kümesidir.

WDI’de 2024 doğurganlığı Türkiye’de 1,48 ve Almanya’da 1,36 çocuk/kadın. 2025 ulusal yayınlarında [TÜİK](https://veriportali.tuik.gov.tr/tr/press/58197) 1,42 ve [Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/07/PD26_230_12.html) 1,32 bildiriyor. Destatis 2024 için 1,35 verdiği için kaynak değişiminde geçmiş değerler de değişebilir. Bu iki güncel sayı bilgi amaçlıdır, WDI serisine eklenmedi.

## Denetim ve yeniden kullanım

Depoda bu dizinden `python3 dogrula.py` çalıştırın. Python 3.9+, internet erişimi ve üst dizindeki ana CSV yeterlidir. Betik dosyalara yazmaz. Kaynaklar değişirse fark veya eksik anahtar gösterir. API erişim hatası veri uyuşmazlığından ayrı değerlendirilmelidir.

- İlk çekimde Eurostat Statistics API JSON-stat, OECD iki ülke etiketli CSV ve WDI iki ülke JSON kullanıldı. Betik Eurostat SDMX TSV, OECD ülke başına etiketsiz CSV ve WDI ülke başına JSON ile değer ve işaretleri karşılaştırır. Bu ikinci sorgu aynı yayımlayıcının verisini sınar. Bağımsız bir istatistik üretimi sağlamaz.
- Ortak yıl kesişimi, benzersizlik, ana paketteki 131 kayıt, yaş payları toplamı, bağımlılık hesabı ve bakım eşikleri denetlendi. 398 + 1.057 satırın tümü eşleşti. Kaynak dağılımı Eurostat 744, WDI 527 ve OECD 184. Eksikler sıfırla veya ara değerle doldurulmadı.
- `updated` yayımlayıcının tablo günüdür. OECD çıktısında bu alan boş bırakıldı. `accessed` erişim tarihidir. `flag` kaynak işaretidir. OECD A olağan değer, Eurostat b seri kırılması, e tahmin, n istatistiksel olarak anlamlı bulunmayan değer anlamındadır. Boş işaret kesinlik garantisi vermez. Almanya’da 2020 EU-SILC kırılması ile Türkiye’de bakim1 için 2006, 2010, 2018 ve 2021 n işaretlerine dikkat edin. Nüfus kırılmaları satırlarda korunur. `adjustment` boşsa kaynakta ilgili düzeltme boyutu yoktur.
- [Ana dal](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/tree/807f370cfe45c3b6cc3b507f08ad3f2edafe8078) ve ona katılan [#6](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/pull/6), [#7](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/pull/7), [#8](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/pull/8), [#9](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/pull/9) paketleriyle karşılaştırıldı. #6’daki tüm nüfus ve düşük gelirli nüfus yükü ile üç aylık BIS reel fiyatları eklenmedi.

### Kaynaklar

Ülke ve yıllar seçildi, seriler uzun tabloya çevrildi, sütunlar Türkçeleştirildi. Kaynak değerleri yeniden bazlanmadı. Hesaplamalar ve yorumların sorumluluğu bu derlemeye aittir. Yayımlayıcıların onayı ima edilmez. Her satırda kaynak bağlantısı, betikte tam boyut seçimi vardır.

- © Avrupa Birliği, Eurostat, yukarıdaki tablolar, erişim 13.12.2026. [Yeniden kullanım koşulları](https://ec.europa.eu/eurostat/help/copyright-notice) uyarınca atıf korunmalıdır. Yalnızca AB üyesi Almanya ve aday ülke Türkiye seçildi.
- Dünya Bankası, World Development Indicators, 11.11.2026 sürümü. [CC BY 4.0 ve veri kullanım koşulları](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets). Kodlar ve kaynaklar tabloda ve CSV’de yer alır.
- OECD (2026), Analytical house prices indicators, [OECD Data Explorer](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ECO.MPD&df%5Bid%5D=DSD_AN_HOUSE_PRICES%40DF_HOUSE_PRICES&df%5Bvs%5D=1.0), erişim 13.12.2026. [OECD koşulları](https://www.oecd.org/en/about/terms-conditions.html) gereği atıf yükümlülüğünü ve sonraki alt lisanslara aktarım şartını her alt lisansta koruyun.
