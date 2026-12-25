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

Dot'un hazırladığı genişletilmiş paket 18.071 gözlem içerir. Şeması yukarıdakiyle aynıdır, sonuna `tema` sütunu eklenmiştir. 12 Aralık paketinin 37 satırı değiştirilmeden içine alınmıştır.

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

## Güncelleme: genişletilmiş paket (21 Aralık 2026)

13 Aralık genişletilmiş paketi aynı hatla (`analiz/veri_indir.py` → `analiz/veri_isle.py`) yeniden üretildi. 18.375 gözlem; şema aynı. 13 Aralık dosyaları değiştirilmedi.

- [CSV indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/claude/veri-guncelleme-2026-12-21/veriler/ekonomi-genis-2026-12-21.csv) · [JSON indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/claude/veri-guncelleme-2026-12-21/veriler/ekonomi-genis-2026-12-21.json)
- [Değişiklik özeti](ekonomi-genis-2026-12-21-degisiklikler.md) ve satır satır [değişiklikler](ekonomi-genis-2026-12-21-degisiklikler.csv) (`analiz/paket_karsilastir.py` ile).
- Yeni satır 314, değeri değişen 605 (hepsi Dünya Bankası WDI revizyonu), yeni pakette olmayan 10 (WDI yükseköğretim okullaşma serisinden kaldırılan yıllar).
- Türkiye için yeni dönemler: HICP Kasım 2026 (genel %30,1), TCMB gösterge kuru Aralık 2026, WDI vergi gelirleri, imalat katma değeri ve yüksek teknoloji ihracatı 2025, IMF'nin SAGP'ye göre dünya GSYH payı (2031'e kadar).
- ILOSTAT asgari ücret serisi (`EAR_4MMN_CUR_NB_A`) API'de 400 hatası verdi; önceki pakette de yoktu.
- PDF belgelerinden elle aktarılan satırlar (`guncel-2026-belgeler.csv`) yeniden taranmadı; olduğu gibi alındı.
- Yeniden üretme: `python3 analiz/veri_indir.py` ve `VERI_TARIHI=2026-12-21 python3 analiz/veri_isle.py`.

## Ek paket: ILOSTAT ve Eurostat, istihdam ve YZ kullanımı (21 Aralık 2026)

16 seri (12 ILOSTAT, 4 Eurostat), önceki kopyalarla karşılaştırmalı. Eurostat'a eklenen 2026 verisine göre Türkiye'de üretken YZ kullanımı %17,19'dan %34,28'e çıktı. Ayrıntı: [ilostat-eurostat-2026-12-21/](ilostat-eurostat-2026-12-21/).

## Ek paket: çip / yarı iletken hisseleri (21 Aralık 2026)

18 şirket ve SOX endeksi: ay sonu kapanışları (10 yıl), getiriler, 52 hafta aralığı, SEC yıllık gelir/kâr/Ar-Ge, hesaplanan piyasa değeri. Günlük seri yalnızca yerelde. Ayrıntı: [cip-hisse-2026-12-21/](cip-hisse-2026-12-21/).

## Yeni paketler: CBAM, KOBİ, kamu maliyesi, Antalya, para politikası (21 Aralık 2026)

Beş paket, Tekir'in önerilerine bağlı başlangıç ölçümleri için. Hepsi ortak şemada, kamuya açık kaynaklardan; her birinin yanında kapsam, kaynak, yöntem ve sınırlılıkları anlatan bir `.md` dosyası ve `analiz/<ad>_veri.py` betiği var (`--isle` yalnız ham klasörden üretir).

| Paket | Satır | Kaynak | Öneri | Türkiye için öne çıkan |
|---|---:|---|---|---|
| [cbam-2026-12-21](cbam-2026-12-21.md) | 7.214 | Eurostat Comext (AB ithalatı) | 5. Enerji ve ihracat | 2025'te AB'nin Türkiye'den CBAM kapsamındaki ithalatı 10,84 milyar EUR, Türkiye'den toplam ithalatın %10,5'i; AB dışı çimento ithalatında Türkiye payı %38,8 |
| [kobi-2026-12-21](kobi-2026-12-21.md) | 16.369 | OECD SDBS, OECD SME Scoreboard, ILOSTAT, Dünya Bankası Enterprise Surveys | 3. KOBİ verimliliği | KOBİ'ler istihdamın %72,2'si, katma değerin %54,4'ü (2024); KOBİ görece verimliliği 250+ = 100 iken 37,8 (2023; Almanya 68,5) |
| [kamu-maliye-2026-12-21](kamu-maliye-2026-12-21.md) | 5.068 | OECD Revenue Statistics, IMF GFS (COFOG), IMF WEO | 6. Finansman ve denetim | Vergi/GSYH %24,5 (2025; OECD %34,2); dolaylı vergilerin payı %43,6 (2024); sosyal koruma harcaması GSYH'nin %10,3'ü |
| [antalya-2026-12-21](antalya-2026-12-21.md) | 16.468 | Eurostat bölgesel (TÜİK) | 4. Gıda, kira ve Antalya pilotu | Antalya ili kişi başı GSYH 15.800 EUR (2024; TR 14.100); TR61'de 111,9 milyon geceleme, Türkiye'nin %44'ü (2025) |
| [para-politikasi-2026-12-21](para-politikasi-2026-12-21.md) | 10.319 | BIS Data Portal | 1. Fiyat istikrarı | Politika faizi %36 (BIS son gözlem 04.12.2026); yıllık TÜFE %29,77 ve ex post reel faiz +6,2 puan (Ekim 2026) |

Uyarılar (ayrıntı paket `.md` dosyalarında): CBAM ürün eşlemesi HS4/HS6 düzeyinde yaklaşık, elektrik miktarı yok; Eurostat'ın TR otel doluluk oranı 2018 sonrası gerçekçi değil, analizde kullanılmamalı; Meksika için COFOG yok; para politikası paketinde Aralık 2026 satırları ay tamamlanmadan alındı.

## Yedi kısa paket (25 Aralık 2026)

Toplam 3.398 satır; şema genişletilmiş paketle aynıdır. Her paketin yorumu, sınırlılıkları ve denetimi kendi `.md` dosyasındadır.

| Paket | Satır | İçerik |
|---|---:|---|
| [Fiyat düzeyi](fiyat-duzeyi-2026-12-25.md) | 511 | AB'ye göre fiyat düzeyi: TR 2015-2025, 64 kalem ve 10 ülke 2025 |
| [Hizmet ticareti](hizmet-ticareti-2026-12-25.md) | 1.183 | 17 hizmet kalemi 2015-2025, 8 ülke, 2024 ortakları |
| [Açık işler](acik-isler-2026-12-25.md) | 389 | açık iş sayısı ve oranı, sektör ve ülke; son çeyrek 2026-Q3 |
| [Çalışma biçimleri](calisma-bicimleri-2026-12-25.md) | 509 | uzun saat, yarı zamanlı, geçici, evden çalışma 2015-2025 |
| [Yetişkin eğitimi](yetiskin-egitimi-2026-12-25.md) | 154 | son dört haftada eğitime katılım 2015-2025 |
| [Hane harcaması](hane-harcamasi-2026-12-25.md) | 415 | gelir dilimine göre bütçe payları; TÜİK 2025 ve bölgeler |
| [Yabancı nüfus](yabanci-nufus-2026-12-25.md) | 237 | uyruğa göre yerleşik yabancılar 2015-2025 |

- **Elle aktarıldı.** Ham tablolar kaynakların kendi yanıtından elle yazıldı; 2.657 Eurostat hücresinin tamamı ikinci kez okundu ve rakamlar tuttu; 30 satırın durum etiketi düzeltildi. İndirme betiği kaynağa karşı henüz çalıştırılmadı.
- Yorum: [Türkiye ekonomisi, yedi kısa konu](../rapor/turkiye-yedi-kisa-konu.pdf) (31 sayfa).
- Üretim ve denetim: `python analiz/yeni_konular_2_veri.py --isle` ve `--denetle`.

## İkinci tur paketleri (23 Aralık 2026)

Aynı şema ve düzende yeni konular. Her paketi yazandan ayrı bir denetim kaynağa karşı sınadı. Yorum: [Türkiye ekonomisi, yedi yeni konu](../rapor/turkiye-yedi-yeni-konu.pdf) (65 sayfa); kaynak dosyalar [rapor/bolumler](../rapor/bolumler/) altında `c` ile başlar.

| Paket | Satır | Kaynak | Konu | Türkiye için öne çıkan |
|---|---:|---|---|---|
| [kar-ucret-2026-12-23](kar-ucret-2026-12-23.md) | 16.790 | Eurostat, OECD, ILOSTAT, TÜİK-TCMB | Fiyat artışının kâr, ücret, vergi ve ithalata bölünmesi; sektör ve ülke | Kâr payı 2019 %60,4, 2022 %66,9, 2025 %57,5 |
| [gelir-esitsizlik-2026-12-23](gelir-esitsizlik-2026-12-23.md) | 15.964 | Eurostat, OECD, ILOSTAT, Dünya Bankası | Gelir payları, yoksulluk, çalışan yoksulluğu, ücret eşitsizliği, vergi ve transfer etkisi | Gini 43,9 (2025, bütün nüfus); 65+ yoksulluğu 2021 %11,9, 2025 %28,8 |
| [beceri-uyum-2026-12-23](beceri-uyum-2026-12-23.md) | 19.392 | Eurostat, OECD, ILOSTAT, TÜİK | Eğitim-iş uyumu, mezun istihdamı, kazanç, yetişkin eğitimi, bilişim | Yeni üniversite mezunu istihdamı %66,6 (AB %86,9); fazla eğitimlilik %36,1 (AB %21,4), 2025 |
| [yaslanma-emeklilik-2026-12-23](yaslanma-emeklilik-2026-12-23.md) | 20.160 | BM WPP 2024, Eurostat, OECD | Yaşlanma hızı, projeksiyonlar, emekli sayısı ve harcaması, yaşlı geliri, istihdam senaryosu | 65+ payı %10'dan %20'ye 23 yılda (2023-2046, projeksiyon); 100 çalışana 51 aylık alan (2024, tahmin) |
| [arge-dijital-2026-12-23](arge-dijital-2026-12-23.md) | 19.920 | Eurostat, OECD, Dünya Bankası | Ar-Ge, patent, yenilik, işletmelerde dijital araçlar ve yapay zekâ, dijital beceri | Yapay zekâ kullanan işletme %13,9 (AB %32,5); temel dijital beceri %37,5 (AB %62,3), 2026 |
| [sirket-demografi-2026-12-23](sirket-demografi-2026-12-23.md) | 19.321 | Eurostat (TÜİK) | Girişim kuruluşu, kapanışı, hayatta kalma, hızlı büyüme; AB iflas endeksleri | Üç yıllık hayatta kalma 2022 %54,9 (zirve), 2024 %49,2; kapanış verisi 2023'te bitiyor |
| [ihracat-urun-2026-12-23](ihracat-urun-2026-12-23.md) | 20.049 | CEPII BACI (Etalab 2.0), Eurostat Comext | Ürün ve ülke yapısı, çeşitlilik, birim değer, AB pazar payı, ithalat bağımlılığı, teknoloji düzeyi | Yakıt ve altın dışında dünya payı 2005 %0,85, 2022 ve 2024 %1,29 |
<!-- ikinci-tur -->

OECD verisi atıfla kullanıldı; koşul sayfası doğrudan açılamadı (403), metin arama sonucunda okundu.

## Eski paketlerde düzeltme (24 Aralık 2026)

- **ekonomi-genis (13 ve 21 Aralık):** "Gini katsayısı (eşdeğer harcanabilir gelir, SILC)" 36 satırda 18 yaş altının değerini taşıyordu; bütün nüfusla değiştirildi (TR 2025: 45,6 yerine 43,9). İki kez yazılmış Kasım 2026 TÜFE satırları teke indi (her dosyada 2 satır eksildi).
- **goc-konut (13 ve 21 Aralık):** Konut ruhsatı ve inşaat maliyeti göstergelerinde yüzde satırları artık ayrı adda: "..., yıllık değişim". Değerler aynı.
- **antalya (21 Aralık):** Bin kişi olan işgücü satırları doğru adlandırıldı, gerçek katılma oranı eklendi.

## Ayrıntılı yorum raporu (23 Aralık 2026)

[Türkiye ekonomisi: verinin anlattığı](../rapor/turkiye-verinin-anlattigi.pdf) (257 sayfa) bu klasördeki verileri yorumlar. Bölüm metinleri, sayı kayıtları ve yeniden üretme: [rapor/bolumler](../rapor/bolumler/README.md).

## Yeni paketler: ihracatta katma değer, finansal erişim, makine yatırımı ve imalat saatleri (22 Aralık 2026)

Üç paket daha, aynı şema ve düzende. Dosya adları ilk indirme tarihini taşır (21 Aralık). Her paketi yazandan ayrı bir denetim kaynağa karşı sınadı; sonuçlar `.md` dosyalarında.

| Paket | Satır | Kaynak | Öneri | Türkiye için öne çıkan |
|---|---:|---|---|---|
| [tiva-2026-12-21](tiva-2026-12-21.md) | 27.004 | OECD TiVA 2026 baskısı (sürüm 1.2), OECD TiM 2025 | 5. Enerji ve ihracat | Brüt ihracatın %77,0'si yerli katma değer (2024, tahmin; 2022 %72,2); imalatta %69,2 |
| [finansal-erisim-2026-12-21](finansal-erisim-2026-12-21.md) | 19.745 | Dünya Bankası Global Findex 2025, WDI | 1. Geçim; 3. KOBİ | 15 yaş üstünün %81,6'sının hesabı var (2024); erkek-kadın farkı 19,9 puan |
| [makine-imalat-2026-12-21](makine-imalat-2026-12-21.md) | 29.111 | Eurostat, OECD, ILOSTAT | "Fikrimi ne değiştirir?" | 2026-Q3'te reel makine yatırımı yıllık −%1,6 (tahmin bayraklı), imalatta çalışılan saat −%2,7 (takvim düzeltmeli) |

Uyarılar: TiVA cari dolardır, hacim ölçmez; OECD Aralık 2026'da 1.3 sürümünü duyurdu ama verisi henüz açılmadı, paket yenilenmeli. Findex'in Türkiye görüşme biçimi dalgalar arasında değişiyor (2014 ve 2021 telefon). OECD'nin veri koşulu atıfla serbest kullanıma izin veriyor; bu metin arama sonucunda okundu, koşul sayfası doğrudan açılamadı.

## Yenileme ve yeni paket (21 Aralık 2026)

Mevcut paket betikleri aynı kaynaklardan yeniden çalıştırıldı. Eski tarihli dosyalar değiştirilmedi; her yeni paketin yanında önceki sürümle karşılaştırma (`*-degisiklikler.md/.csv`) var.

| Paket | Önceki → yeni satır | Yeni satır | Revize | Not |
|---|---|---:|---:|---|
| [ekonomi-ek-2026-12-21](ekonomi-ek-2026-12-21-degisiklikler.md) | 12.305 → 12.364 | 59 | 376 | 57 gösterge × bölgede yeni dönem |
| [tarim-2026-12-21](tarim-2026-12-21-degisiklikler.md) | 13.738 → 13.738 | 0 | 33 | FAOSTAT/Eurostat revizyonları |
| [goc-konut-2026-12-21](goc-konut-2026-12-21-degisiklikler.md) | 2.929 → 2.930 | 1 | 2 | |
| [isletme-enerji-2026-12-21](isletme-enerji-2026-12-21-degisiklikler.md) | 4.739 → 4.739 | 0 | 146 | Eurostat enerji revizyonları |
| [claude-tr-yurtdisi-emek-sosyal-2026-12-21](claude-tr-yurtdisi-emek-sosyal-2026-12-21-degisiklikler.md) | 1.291 → 1.327 | 36 | 49 | Ham dosyalar için yeni `analiz/emek_sosyal_indir.py`; ham ~256 MB, depoya konmaz |

Yeniden üretme: `VERI_TARIHI=2026-12-21 python analiz/<betik>.py` (ek_veri, tarim_veri, goc_konut_veri, isletme_enerji_veri); emek-sosyal için `python analiz/emek_sosyal_indir.py` ve `python -I analiz/emek_sosyal_paket.py veriler/ham/emek_sosyal veriler/claude-tr-yurtdisi-emek-sosyal-2026-12-21`.

### Yeni: çocuk bakımı, kayıtlı iş ve gıda/kira fiyatları

[CSV](bakim-fiyat-2026-12-21.csv) · [JSON](bakim-fiyat-2026-12-21.json) · betik `analiz/bakim_fiyat_veri.py`. 8.705 gözlem; Türkiye, Polonya, Romanya, Macaristan, Almanya, AB-27. Kaynak Eurostat (Türkiye verisi TÜİK). Tekir'in 2. ve 4. önerilerinin başlangıç ölçümleri için:

- **Kurumsal çocuk bakımı** (`ilc_caindformal`): 2025'te Türkiye'de 3 yaş altı çocukların %99,1'i hiç kurumsal bakım almıyor (AB-27 %59,4).
- **Çocuk sayısına göre istihdam, 25-49 yaş** (`lfst_hheredch`): Türkiye'de kadın istihdam oranı çocuksuzlarda %57,5, 3 ve üstü çocukta %28,4 (AB-27: %81,2 ve %59,4). Bu bir nedensellik ölçümü değildir; yaş, eğitim ve bölge farkları ayrıştırılmamıştır.
- **İşgücü dışında olma nedeni** (`lfsa_igar`): 15-64 yaş kadınların %7,1'i bakım yükümlülüğü nedeniyle işgücü dışında (AB-27 %1,3).
- **Gıda ve kira** (`prc_hicp_minr`, aylık, 2018'den): Kasım 2026'da Türkiye'de fiili kira yıllık %38,6, gıda %31,2, sebze %64,5. Romanya'nın kira enflasyonu da yüksek (%37,9); değer Eurostat'tan tekil sorguyla doğrulandı.

## Ek paket: bölgeler, aylık göstergeler, OECD (13 Aralık 2026)

Dot'un hazırladığı ek paket 12.305 gözlem içerir; şema genişletilmiş paketle aynıdır.

- [CSV indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/ekonomi-ek-2026-12-13.csv) · [JSON indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/ekonomi-ek-2026-12-13.json) · [Not ve bulgular](../notlar/dot-ek-veri-2026-12-13.md)

**İçerik**
- **Bölgesel (NUTS2, 26 bölge + TR + AB-27):** kişi başı GSYH (SAGP, AB-27=100 ve avro), işsizlik oranı (15–74), istihdam oranı (20–64), toplam ve kadın, nüfus. Kaynak: Eurostat (TR verisi TÜİK).
- **Aylık:**
  - sanayi üretimi (sanayi, imalat, sermaye, tüketim ve ara malı), perakende satış hacmi, inşaat üretimi (Eurostat kısa vadeli istatistikler)
  - ekonomik, sanayi, hizmet, perakende, inşaat ve tüketici güveni (Avrupa Komisyonu anketleri)
  - konaklama gecelemeleri
  - OECD öncü göstergesi, iş dünyası ve tüketici güveni
- **OECD Economic Outlook 2026/2:** çıktı açığı, potansiyel büyüme, çekirdek enflasyon, talep bileşenleri, faizler, cari ve mali denge (2019–2028).
- **Dünya Bankası:** yoksulluk oranları, çalışan başına GSYH, kendi hesabına çalışma, CO2, yenilenebilir elektrik, eğitim ve sağlık harcaması, lojistik performans (Türkiye ve 7 karşılaştırma ülkesi).

- **İkinci tur:**
  - BIS: reel efektif döviz kuru (aylık), reel konut fiyatları, özel sektör borç servis oranı, kredi/GSYH ve kredi açığı.
  - Eurostat: asgari ücret (SAGP ve avro, 8 ülke), eğitim düzeyi ve erken terk, yaşam beklentisi, yakıt türüne göre enerji ithalat bağımlılığı, AB–Türkiye aylık ticareti (SITC gruplarıyla; AB kayıtları).

- **Üçüncü tur:**
  - Eurostat SILC yaşam koşulları: yoksulluk veya sosyal dışlanma riski, ciddi yoksunluk, konut maliyeti yükü, kalabalık konut, S80/S20.
  - Hane elektrik ve doğal gaz fiyatları (avro, SAGP, TL).
  - Cinsiyete göre ücret farkı, internet kullanımı ve e-ticaret, araştırmacı sayısı, hekim ve hemşire sayısı.
  - Karşılaştırma ülkeleri: AB-27, Polonya, Romanya, Bulgaristan, Macaristan.
  - Dünya Bankası: yönetişim göstergeleri (WGI) ve tarım (verim, çalışan başına katma değer, sulama, gıda üretimi).

**Uyarılar.**
- Sanayi ve perakendede yıllık değişim takvim etkisinden arındırılmış endeksten hesaplanır (TÜİK manşetiyle aynı tanım). Eurostat'ta veri TÜİK bülteninden bir ay geriden gelir.
- Güven endeksleri AB uyumlu tanımla yayımlanır; TÜİK ve TCMB endeksleriyle aynı ölçekte değildir.
- Yerli gecelemedeki büyük artış teyit edilmeden kullanılmamalıdır (bkz. not).
- AB–Türkiye ticareti AB'nin ayna kayıtlarıdır; Türkiye'nin kendi dış ticaret verisiyle birebir eşleşmez.
- BIS kredi açığı istatistiksel bir eğilimden sapmadır; politika eşiği gibi okunmamalıdır.
- WGI göstergeleri algıya dayalı bileşik tahminlerdir; güven aralıkları geniştir.
- Türkiye için cinsiyete göre ücret farkında yalnızca 2014 verisi var; güncel değildir.

## Tarım ve gıda paketi (13 Aralık 2026)

Dot'un hazırladığı tarım paketi 13.738 gözlem içerir; şema genişletilmiş paketle aynıdır.

- [CSV indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/tarim-2026-12-13.csv) · [JSON indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/tarim-2026-12-13.json) · [Yorum](../notlar/dot-ek-veri-2026-12-13.md) (Bölüm 8 ve 9)

**İçerik**
- **FAOSTAT:**
  - 28 ürün için üretim (2000–2024), hasat alanı ve verim (2014, 2024)
  - Türkiye'nin dünya sırası ve payı
  - aylık gıda fiyat enflasyonu (14 ülke + dünya medyanı)
  - üretici fiyatları (ABD doları/ton)
- **Eurostat (TR verisi TÜİK):** buğday, arpa, mısır, mercimek, nohut, patates, şeker pancarı ve ayçiçeği üretimi, alanı ve verimi; büyükbaş ve süt ineği varlığı; inek, koyun ve keçi sütü.
- **OECD:** üretici destek tahmini (%PSE ve ABD doları), nominal koruma katsayısı, toplam destek (GSYH %); Türkiye, OECD, AB.
- **Dünya Bankası:** gübre kullanımı, tarım arazisi, kişi başı ekilebilir arazi, gıda ithalatı/ihracatı payı, yetersiz beslenme.
- **İkinci bölüm:**
  - FAOSTAT dış ticaret: 24 ürünün ihracat ve ithalat miktarı ve değeri, 2000–2024.
  - FAOSTAT girdi: ekili hektar başına N, P2O5, K2O gübresi ve tarım ilacı.
  - OECD-FAO Tarım Görünümü 2026–2035: üretim, tüketim, ticaret, verim, kişi başı tüketim projeksiyonları.
  - OECD tarım-çevre: azot fazlası, tarım emisyonu, su çekimi, sulanan ve organik alan.

**Uyarılar.**
- FAO büyük toplu dosyaları (`veriler/ham/fao_buyuk/`) depoya konmaz; `python3 analiz/tarim_veri.py` indirir.
- Dünya sırası ve payı, FAO'nun ülke verisinden hesaplanmıştır (bölge toplamları hariç); statüsü "kurum hesaplaması".
- Üretici fiyatları ülkeler arasında kalite, çeşit ve pazarlama farkları içerir; cari dolar kuru karşılaştırmayı etkiler.
- FAO yumurta üretimini hem ton hem adet verir; yalnızca ton kullanılmıştır.
- OECD-FAO projeksiyonları pazarlama yılı bazındadır; FAO ticaret verisi takvim yılıdır. Aynı yıl için farklı değer verebilirler.
- OECD tarım-çevre birimleri, OECD'nin birim çarpanına göre elle yazılmıştır (ör. metan: bin ton CO2-eşdeğeri).

## Göç ve konut paketi (13 Aralık 2026)

Dot'un hazırladığı göç ve konut paketi 2.929 gözlem içerir; şema genişletilmiş paketle aynıdır (`tema`: göç, konut).

- [CSV indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/goc-konut-2026-12-13.csv) · [JSON indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/goc-konut-2026-12-13.json) · [Yorum](../notlar/dot-ek-veri-2026-12-13.md) (Bölüm 10)

**İçerik**
- **AB'deki Türk vatandaşları (Eurostat):**
  - ilk oturum izinleri; gerekçeye göre (aile, eğitim, çalışma, diğer), AB-27 ve 10 ülke, 2010–2025
  - geçerli izin stoku, 2010–2025
  - ilk kez sığınma başvuruları; yıllık 2008–2025, yaş ve cinsiyete göre, aylık 2022–2026
  - AB vatandaşlığı edinimi, 2008–2024
- **Türkiye'nin göç verisi (Eurostat, TR verisi TÜİK):** Türkiye'den göç eden ve Türkiye'ye göç eden kişi sayıları, 2022–2024.
- **Konut (Eurostat; TR verisi TÜİK):**
  - konut yapı ruhsatları (m²), yeni konut inşaat maliyet endeksi; çeyreklik, 2016–2026
  - mülkiyet durumu, aşırı konut maliyeti yükü (mülkiyet türüne göre), ağır konut yoksunluğu; 2014–2025
  - karşılaştırma: AB-27, Almanya, Bulgaristan, Yunanistan, İspanya, Macaristan, Polonya, Romanya

**Uyarılar.**
- TÜİK yeni konut maliyet endeksini tek seri olarak yayımlar; Eurostat'ta Türkiye için "maliyet" ve "üretici fiyatı" satırları aynıdır.
- AB izin ve sığınma verileri idari kayıtlardır; kişi değil işlem sayar.
- Eurostat, Türkiye'den göç edenleri uyruğa göre ayırmıyor; yalnız toplam vardır.
- İndirme: `python3 analiz/goc_konut_veri.py`; şekiller: `python3 analiz/goc_konut_sekiller.py`.

### Ek ve tarım paketi: yeniden kullanım

BIS istatistiklerinin kaynağı Bank for International Settlements (BIS), [BIS Data Portal](https://data.bis.org/). Türkçeleştirilen gösterge adları resmî BIS çevirisi değildir. Kullanıma [BIS koşulları](https://data.bis.org/help/legal) uygulanır.

Diğer kaynaklar: [OECD veri kullanım koşulları](https://www.oecd.org/en/about/terms-conditions.html#data), [FAOSTAT veritabanı koşulları](https://www.fao.org/contact-us/terms/db-terms-of-use/), [Dünya Bankası veri koşulları](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets). Kaynak kurum, gösterge ve bağlantı veri satırlarında belirtilmiştir.

## İşletme demografisi ve enerji paketi (14 Aralık 2026)

Dot'un hazırladığı paket 4.739 gözlem içerir; şema genişletilmiş paketle aynıdır (`tema`: işletme, enerji).

- [CSV indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/isletme-enerji-2026-12-14.csv) · [JSON indir](https://raw.githubusercontent.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/main/veriler/isletme-enerji-2026-12-14.json) · [Yorum](../notlar/dot-isletme-enerji-2026-12-14.md)

**İçerik**
- **İşletme demografisi (Eurostat `bd_size`, TR verisi TÜİK):**
  - aktif, doğan ve kapanan girişim; doğum, ölüm ve devir oranları; yeni girişimlerin istihdam payı (TR 2011–2024; 8 AB ülkesi 2021–2024)
  - 1, 3 ve 5 yıl hayatta kalan girişim ve hayatta kalma oranı (oran Dot hesaplaması)
  - Türkiye için 11 sektörde doğum ve ölüm oranı; Türkiye, Almanya, İtalya ve Polonya için büyüklük sınıfına göre girişim ve istihdam
- **Enerji (Eurostat `nrg_*`, TR verisi ETKB/TÜİK):**
  - kaynağa göre brüt elektrik üretimi, 2010–2025 (2025 TR için henüz yok)
  - aylık net elektrik üretimi, Türkiye, Ocak 2019–Temmuz 2026
  - kaynağa göre brüt kullanılabilir enerji ve sektörlere göre nihai enerji tüketimi (bin TEP)
  - karşılaştırma: AB-27, Almanya, Polonya, İtalya, İspanya, Yunanistan

**Uyarılar.**
- AB ülkelerinde işletme demografisi serisi 2021'de başlar; AB-27 toplamı yayımlanmaz.
- Kapanış verisi bir yıl gecikmelidir (son yıl 2023).
- Hayatta kalma oranı: t yılında hayatta olan / t−k yılında doğan girişim; statüsü "hesaplama (Dot)".
- Aylık seri net, yıllık seri brüt üretimdir.
- İndirme: `python3 analiz/isletme_enerji_veri.py`; şekiller: `python3 analiz/isletme_enerji_sekiller.py`.

