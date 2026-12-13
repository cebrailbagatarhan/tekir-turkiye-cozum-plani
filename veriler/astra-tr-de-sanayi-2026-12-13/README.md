# Türkiye ve Almanya | Sanayi üretimi, yatırım ve enerji yoğunluğu

13 Aralık 2026 · [Yıllık CSV](sanayi.csv) · [Doğrulama sonuçları](dogrulama.md) · [Kontrol kodu](dogrula.py)

**Türkiye’de 2017–2023 arasında imalatın enerji yoğunluğu düştü ama toplam enerji kullanımı arttı.** Reel katma değer %30,86 artarken net enerji kullanımı %11,10 yükseldi. Çıktı başına enerji ihtiyacı ile toplam enerji talebi bu dönemde farklı yönlerde ilerledi. Enerji planlamasında her ikisini izlemek gerekiyor.

## Üç bulgu

| Dönemsel değişim | Türkiye | Almanya |
|---|---:|---:|
| Geniş makine-teçhizat sınıfında reel yatırım, 2024–2025 | +%5,48 | −%1,30¹ |
| İmalatta reel brüt katma değer, 2019–2025 | +%35,89 | −%4,47¹ |
| Takvim etkisinden arındırılmış imalat üretimi, 2019–2025 | +%32,93 | −%11,31 |
| İmalatın net enerji yoğunluğu, 2017–2023 | −%15,10 | −%19,15¹ |

¹ Almanya ulusal hesaplarında 2023–2025 değerleri geçici. Yoğunluğun 2023 paydası da bundan etkileniyor.

1. **Yatırımın bileşimi önemli.** 2025’te Türkiye’de ulaştırma ekipmanı yatırımı %11,47 artarken Almanya’da %2,87 azaldı. Bu alt grup geniş yatırım sınıfının içinde. Tüm ekonomiyi kapsayan yatırım akışından imalat fabrikalarının makine parkını, sermaye stokunu veya kapasite artışını doğrudan çıkaramayız. [Eurostat varlık bazında yatırım](https://doi.org/10.2908/nama_10_an6)
2. **Üretim ve katma değer farklı hızlarda değişti.** 2019–2025 döneminde Almanya’da imalat üretim endeksindeki düşüş, reel katma değerdeki düşüşten yaklaşık 6,84 yüzde puan daha büyüktü. Üretim endeksi kısa dönemli üretim hacmini, brüt katma değer ise ulusal hesaplarda üretimden ara tüketim düşüldükten sonraki katkıyı izler. Kapsam, ağırlık, fiyat ve takvim işlemleri farklıdır. Aradaki fark kâr marjını ölçmez. [İmalat katma değeri](https://doi.org/10.2908/nama_10_a10) · [Üretim endeksi](https://doi.org/10.2908/sts_inpr_a)
3. **Yoğunluk düşüşü farklı bileşimlerden geldi.** Türkiye’de katma değer enerji kullanımından daha hızlı arttı. Almanya’da aynı dönemde net enerji kullanımı %20,44, reel katma değer %1,59 azaldı. Ürün bileşimi, kapasite kullanımı ve üretim süreçleri ayrıştırılmadan teknik verimlilik veya yatırımın nedensel etkisi belirlenemez. [Enerji akış hesapları](https://doi.org/10.2908/env_ac_pefa04)

## Sekiz seri, 324 benzersiz satır

Her seri için iki ülkenin ortak yılları alındı. Sütunlardaki satır sayıları iki ülkenin toplamıdır. Her iki ülke için 162’şer satır var.

| Kod | Ölçüm | Ortak yıllar | Birim veya referans | Satır |
|---|---|---|---|---:|
| INV | Makine, teçhizat ve silah sistemleri yatırımı, N11MG | 2009–2025 | Zincirlenmiş hacim, 2020=100 | 34 |
| TRANS | Ulaştırma ekipmanı yatırımı, N1131G | 2009–2025 | Zincirlenmiş hacim, 2020=100 | 34 |
| INV_P | N11MG örtük yatırım deflatörü | 2009–2025 | Ulusal para bazında, 2020=100 | 34 |
| GVA | İmalat brüt katma değeri, NACE C, B1G | 1995–2025 | Zincirlenmiş hacim, 2020=100 | 62 |
| GVA_P | NACE C, B1G örtük deflatörü | 1995–2025 | Ulusal para bazında, 2020=100 | 62 |
| IPI | İmalatta üretim hacmi, NACE C, PRD | 1991–2025 | Takvim düzeltilmiş, 2021=100 | 70 |
| ENERGY | İmalatta net yurt içi enerji kullanımı, NACE C | 2017–2023 | Terajul (TJ) | 14 |
| INT | Hesaplanan imalat enerji yoğunluğu | 2017–2023 | Ülke içinde 2020=100 | 14 |

### Yatırım sınırı ve fiyatlar

Eurostat’ın [brüt sabit sermaye oluşumu](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary%3AGFCF) üreticilerin sabit varlık edinimlerinden elden çıkarmaları düşer. İki ülkenin paylaştığı N11MG sınıfı savunma sistemlerini ve ulaştırma ekipmanını da içeriyor. Ortak, daha dar bir saf makine serisi doğrulanamadı. Türkiye’de bu sınıfın 2009 öncesi yılları için toplam sabit yatırımı ikame etmedik. [OECD yıllık varlık tablosunda](https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.SDD.NAD&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_NAMAIN10%40DF_TABLE1_EXPENDITURE_GFCF_ASSET&df%5Bvs%5D=2.0) da Türkiye için daha erken ortak hacim verisi bulunmadı. [Sektör ve varlık kırılımında](https://doi.org/10.2908/nama_10_a64_p5) Türkiye'nin imalat satırı boştu.

- **CLV_I20** zincirlenmiş hacimdir. 2020 ortak referans yılıdır. Endeksler ülkenin kendi başlangıcına göre değişimi ölçer. Endeks seviyelerinden yatırımların parasal büyüklük oranı bulunamaz. Zincirlenmiş endeksler toplanmaz veya birbirinden çıkarılarak yeni bir alt sınıf türetilmez.
- **PD20_NAC** her serinin kendi örtük fiyat endeksidir. Ulusal para cinsinden cari değer ile hacim arasındaki fiyat bileşimini yansıtır. Ülkelerin fiyat düzeylerini veya ortak para cinsinden maliyetlerini karşılaştırmaz. Hacim endeksleri zaten fiyat etkisinden arındırıldığı için bu deflatörlere tekrar bölünmez.
- **IPI** için iki tarafta da `A.PRD.C.CA.I21` seçildi. Takvim düzeltmesi var, mevsimsel düzeltme yok. Almanya’da 2021 düzeltilmiş değer 99,3, düzeltilmemiş karşılığı 100. Yayımlanmış değere müdahale edilmedi. Diğer tablolarda ayrı bir düzeltme boyutu bulunmuyor.

### İmalatın enerji yoğunluğu

[Eurostat net yurt içi enerji kullanımı](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary%3ANet_domestic_energy_use) yerleşik ekonomik birimlerin kullandığı ve yeniden enerji olarak kullanılamayan miktarı kapsar. Enerji dışı ürünlere bağlanan kısım da dahildir. Hem pay hem payda NACE Rev. 2 imalat sektörüne aittir. Hane dışı elektrik fiyatları imalat dışındaki tüketicileri de kapsadığı için buraya sanayi tarifesi olarak eklenmedi.

Her ülke için aynı hesap uygulanır.

```text
INT(t) = 100 × [ENERGY(t) / ENERGY(2020)] / [GVA(t) / GVA(2020)]
Değişim (%) = 100 × [son gözlem / ilk gözlem − 1]
```

Yoğunluk altı ondalığa yuvarlandı. Her iki ülkenin kendi 2020 değeri 100’dür. Bu nedenle iki ülkeyi mutlak TJ/avro düzeyinde sıralamayın. Enerji verisi 2023’te biter. Sonraki yıllara değer taşınmadı. Hesapta 2025’te güncellenen enerji tablosu ve 2026’da güncellenen katma değer tablosu kullanıldı. Ortak referans yıllarına rağmen revizyon takvimleri farklıdır.

## Veri sözlüğü ve kullanım

- CSV UTF-8 kodlu, virgül ayırıcılı ve noktalı ondalıklıdır. `series,region,period` benzersiz anahtardır. `period` takvim yılını, `value` ölçümü, `unit` birimi, `adjustment` düzeltme durumunu verir. `indicator` Türkçe gösterge adıdır.
- `source_url` iki ülkenin canlı Eurostat sorgusudur. `dataset` tabloyu, `selection` ülke öncesindeki SDMX boyutlarını veya hesap formülünü belirtir. INT için `second_source_url` payda sorgusudur. `updated` kaynaktaki tablo güncelleme zamanıdır. INT satırında önce pay, sonra payda yazılıdır. `accessed` derleme günüdür.
- `flag=p` geçici değeri, türetilen satırda geçici girdiyi gösterir. Boş bayrak kaynağın o hücreye özel bir durum işareti vermediği anlamındadır. `status` bu ayrımı Türkçe belirtir. Tablolar geçmişe dönük revize edilebilir. Ulusal hesapların 2025 değerleri yayımlanmış yıllık sonuçlardır. 2026 kısmi yılları eklenmedi.

**Kaynak ve yeniden kullanım.** Eurostat, [nama_10_an6](https://doi.org/10.2908/nama_10_an6), [nama_10_a10](https://doi.org/10.2908/nama_10_a10), [sts_inpr_a](https://doi.org/10.2908/sts_inpr_a), [env_ac_pefa04](https://doi.org/10.2908/env_ac_pefa04). © Avrupa Birliği, 2026. Erişim 13 Aralık 2026. [Eurostat’ın yeniden kullanım koşulları](https://ec.europa.eu/eurostat/help/copyright-notice) kapsamında kaynak ve değişiklikler belirtilmelidir. Almanya AB üyesi, Türkiye [resmî aday ülkedir](https://enlargement.ec.europa.eu/countries/turkiye_en). Seçim, Türkçe adlar, dosya düzeni, yoğunluk hesabı ve yorumlar bu derlemeye aittir. Eurostat yapılan değişikliklerden, hesaplardan ve çıkarımlardan sorumlu değildir.
