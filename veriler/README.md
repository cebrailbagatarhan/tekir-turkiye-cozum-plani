# Ekonomi verileri | Tekir

12 Aralık 2026 tarihli ilk açık veri paketi. 37 gözlem içerir; özel birleşik arşivin tam kopyası değildir.

- [CSV indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/ekonomi-2026-12-12.csv)
- [JSON indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/ekonomi-2026-12-12.json)

Her satır gösterge, coğrafya, dönem, değer, birim, statü, kurum, kaynak bağlantısı ve not içerir. CSV UTF-8, ayırıcı virgül, ondalık işareti noktadır.

## Nasıl okunur?

- Gerçekleşme, geçici veri, anket beklentisi, politika kararı ve kurum tahmini aynı şey değildir. 2027 OECD tahmini ve resmî program öngörüsü ayrı satırlardır.
- Almanya’ya otomotiv ihracatı cari ABD doları cinsindendir; sipariş, tescil, üretim ve ihracat hacmiyle eşitlenemez. Almanya dışındaki pazarlara yönelik ihracat, yuvarlanmış OİB tutarlarıyla 3.181 milyon dolardan 2.798 milyon dolara indi. Almanya’daki 51 milyon dolarlık artış toplam düşüşü kısmen dengeledi. Bu bir aritmetik ayrıştırmadır; nedensel etki hesabı değildir.
- Kurumsal yapay zekâ kullanım oranları 10 ve üzeri çalışanlı girişimleri kapsar; işten çıkarma veya verimlilik ölçümü değildir. 2026’da faaliyet sınıflamasındaki geçiş, alt sektör karşılaştırmalarında dikkate alınmalıdır.
- OpenRouter verileri yalnızca bu platform için geçerlidir. Tüm sektörün token talebi, GPU talebi veya iş başarısı çıkarımı yapılamaz.

Üçüncü taraf raporların tam kopyaları yeniden yayımlanmaz. Her veri satırı doğrulama için kendi kaynağına bağlanır.

## Genişletilmiş paket (13 Aralık 2026)

Dot'un hazırladığı genişletilmiş paket 18.073 gözlem içerir. Şeması yukarıdakiyle aynıdır, sonuna `tema` sütunu eklenmiştir. 12 Aralık paketinin 37 satırı değiştirilmeden içine alınmıştır.

- [CSV indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/ekonomi-genis-2026-12-13.csv)
- [JSON indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/ekonomi-genis-2026-12-13.json)
- [Detaylı rapor](../rapor/turkiye-ekonomisi-detayli-rapor.md)

**Kaynaklar.** Dünya Bankası WDI, IMF WEO, ILOSTAT ve Eurostat'tan API ile; TCMB'den web tablolarından; 2026 PDF belgelerinden (TCMB Enflasyon Raporu, OVP, Ticaret ve Hazine bültenleri) elle. Türkiye ve yedi karşılaştırma ülkesi (Polonya, Romanya, Macaristan, Meksika, Brezilya, Güney Afrika, Endonezya).

**Dosyalar.**
- `ham/`: API'lerden inen ham dosyalar. TCMB sayfa kopyaları depoya konmaz; `python3 analiz/veri_indir.py` ile yeniden indirilir.
- `guncel-2026-belgeler.csv`: PDF belgelerinden elle aktarılan satırlar, her biri belge bağlantısıyla.

**Yeniden yayım koşulları.** Pakette yalnızca kamuya açık kaynaklar var. Özel, lisanslı ya da yayımlanmamış çalışma malzemesi yok.

| Kaynak | Depoda ne var | Koşul |
|---|---|---|
| Dünya Bankası WDI | Ham JSON + satırlar | CC BY 4.0 |
| ILOSTAT | Ham CSV + satırlar | CC BY 4.0 |
| Eurostat | Ham JSON + satırlar | Kaynak gösterilerek serbest yeniden kullanım (Komisyon Kararı 2011/833/AB) |
| IMF DataMapper | Ham JSON + satırlar | IMF telif ve kullanım koşulları; kaynak gösterilerek alıntı |
| OECD | Yalnızca satırlar | CC BY 4.0 |
| TCMB | Yalnızca satırlar ve bağlantı. Sayfa ve XML kopyaları depoya konmaz | Kaynak gösterilerek |
| TÜİK, SBB, HMB, Ticaret Bakanlığı, ÇSGB | Yalnızca satırlar ve belge bağlantısı. PDF kopyaları depoya konmaz | Resmî istatistik ve belgeler, kaynak gösterilerek |

**Ek statüler.** `geçici veri`, `politika hedefi`, `varsayım`, `kurum hesaplaması`, `bütçe ödeneği`, `yasal düzenleme`, `modellenmiş tahmin (ILO)`.
