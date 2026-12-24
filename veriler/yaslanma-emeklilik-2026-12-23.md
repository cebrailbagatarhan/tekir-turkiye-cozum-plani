# Nüfus, yaşlanma ve emeklilik yükü veri paketi (23 Aralık 2026)

Dosyalar: `yaslanma-emeklilik-2026-12-23.csv` / `.json` (20.160 satır, tema `Nüfus, yaşlanma ve emeklilik yükü`), ham dosyalar `ham/yaslanma_emeklilik/`, betik `analiz/yaslanma_emeklilik_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölgeler: TR, PL, RO, HU, DE, ES, IT, GR, CZ, BG, AB-27; MX, BR ve OECD yalnız BM ve OECD satırlarında; KR, JP, FR, CN, TH, CL, WLD yalnız BM satırlarında; TR bölgeleri NUTS kodlarıyla (TR10, TR823 gibi, adları `note` sütununda).

Paketin sorusu: Türkiye ne hızla yaşlanıyor, çalışan başına kaç kişi emekli aylığı alıyor, aylıklar ne kadar tutuyor, istihdam artarsa yükün ne kadarı hafifler?

**2024 ve sonrası BM satırları projeksiyondur, gerçekleşme değildir.** `Senaryo:` ile başlayan satırlar bu derlemenin hesabıdır, tahmin değildir.

## Kapsam

1. **Nüfus tahmin ve projeksiyonları (BM WPP 2024).** 65+ ve 80+ payı, yaşlı bağımlılık oranı, ortanca yaş, doğurganlık, 20-64 yaş nüfus. TR yıllık 1950-2100; öteki yerlerde 65+ payı 1970-2060 arasında yıllık, kalanı beş yılda bir. TR için ayrıca düşük, yüksek ve sabit doğurganlık ile sıfır göç varyantları ve seçilmiş yılların yaş piramidi.
2. **Yaşlanma hızı.** 65+ payının %7, %10, %14, %15, %20 ve %21 eşiklerini aştığı yıl, eşikler arası süre ve %10 eşiğinden 10 ve 25 yıl sonraki pay. Süreler nüfusu 2023'te 5 milyonu aşan bütün ülkeler için hesaplandı.
3. **Nüfus sayımları (Eurostat).** 65+, 80+, ortanca yaş (2005-2025); TR'nin 26 düzey 2 bölgesi (2014-2025) ve 81 ili (2015, 2025); TR doğum, ölüm, net göç (2007-2025).
4. **Aylık alan kişiler ve harcama (Eurostat ESSPROS).** Kişi sayısı (yıl sonu, 2006-2024), harcama (% GSYH, TR 2000-2024), işlevlere göre sosyal koruma, yaşlılık harcamasının türü.
5. **Türetilen yük ölçüleri.** 100 çalışana düşen aylık alan kişi, aylık başına çalışan, ortalama aylığın kişi başına ve çalışan başına GSYH'ye oranı, reel ortalama aylık endeksi.
6. **Yaşlı geliri (Eurostat EU-SILC).** Göreli ortanca gelir, toplulaştırılmış ikame oranı, 65+ emeklilerin yoksulluğu, AROPE, hane biçimi, ortanca gelir. 65+ nüfusun yoksulluk oranları `gelir-esitsizlik-2026-12-23` paketindedir, burada tekrarlanmadı.
7. **İleri yaşta istihdam.** Yaş grubu ve cinsiyete göre istihdam oranı (TR 2006-2025), beklenen çalışma ömrü.
8. **OECD Pensions at a Glance.** Fiilî çıkış yaşı, bugünkü ve gelecekteki emeklilik yaşı, 66+ gelirinin kaynağı, kamu emeklilik harcaması ve 2050 dolayına projeksiyonu, brüt emeklilik serveti.
9. **İstihdam senaryosu.** Aşağıdaki varsayım tablosuyla.

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşul sayfası | Bu çalışmada denetim |
|---|---|---|---|
| BM World Population Prospects 2024 | CC BY 3.0 IGO | https://population.un.org/wpp/assets/Files/WPP2024_Methodology-Report_Final.pdf ("Copyright information" bölümü) | 23.12.2026'da bu PDF'te ve https://population.un.org/wpp/assets/Excel%20Files/4_Metadata/WPP2024_F01_LOCATIONS.xlsx içindeki telif notunda okundu; koşul sitenin açılış sayfasında görünmüyor |
| Eurostat (TR verisini TÜİK sağlar) | CC BY 4.0; kaynak ve değişiklik belirtilerek yeniden kullanım. Üçüncü ülke istisnası AB, EFTA ve resmî aday ülkeleri kapsamaz; TR aday ülkedir | https://ec.europa.eu/eurostat/help/copyright-notice | 23.12.2026'da okundu |
| OECD | Veri, ek kısıt yoksa atıfla her amaçla kopyalanıp dağıtılabilir | https://www.oecd.org/en/about/terms-conditions.html | Sayfa açılamadı (403); metin arama sonucunda okundu |

- BM: `https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_...csv.gz` (dört dosya, 350 MB; yalnız gereken yer, yıl ve sütunlar süzülüp saklandı, değerler değiştirilmedi).
- Eurostat: `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<tablo>?...`
- OECD: `https://sdmx.oecd.org/public/rest/data/OECD.ELS.SPD,DSD_PAG@DF_PAG,/all?...`
- Tam sorgular ve indirme zamanı `ham/yaslanma_emeklilik/KAYNAKLAR.txt` içinde.

Seçim, süzme, Türkçe adlar, türetilen satırlar ve senaryo bu derlemeye aittir; Birleşmiş Milletler, Eurostat, TÜİK ve OECD bunlardan sorumlu değildir.

## Yöntem

- **Durum alanı:** BM'de 2023'e kadar "kurum tahmini", 2024'ten sonra "projeksiyon (senaryo adı)". Eurostat bayrakları izlendi; türetilen satır girdilerin bayrağını taşır. Aylık alan sayısındaki 0'lar yayımlanmayan alt türün yer tutucusudur, atıldı.
- **100 çalışana düşen aylık alan:** `spr_pns_ben` (yıl sonu) / `lfsa_egan` (15+, yıllık ortalama). Birden çok aylık alan kişi bir kez sayılır. "Yaşlılık ve dul-yetim" toplamı (OLD_SRV) TR'de tahmin bayraklıdır.
- **Ortalama aylığın kişi başına GSYH'ye oranı:** harcama payı x ortalama nüfus / aylık alan kişi. GSYH ve fiyat endeksi gerektirmez.
- **Reel ortalama aylık:** cari harcama / aylık alan / yıllık ortalama TÜFE (`prc_hicp_aind`), 2015=100.
- **Yaşlanma hızı:** eşiğin ilk aşıldığı takvim yılı. 1950'de eşiğin üstünde olan ülke hesap dışıdır.

### Senaryo varsayımları

| Öğe | Varsayım | Kaynak ya da gerekçe |
|---|---|---|
| Nüfus | BM orta doğurganlık; 2045 ve 2050 için düşük doğurganlık da verildi | WPP 2024 |
| Çalışan sayısı | 2025 yaş-cinsiyet istihdam oranları x BM nüfusu, 2025 anket düzeyine (32,57 milyon) ölçekli | `lfsa_ergan`, `lfsa_egan` |
| İstihdam artışı | Seçilen grubun oranı 2025'ten 2050'ye doğrusal olarak AB-27'nin 2025 oranına çıkar; TR oranı zaten yüksekse değişmez; 65+ oranı sabit | `lfsa_ergan` |
| Aylık alan sayısı | 2024'teki 16,63 milyon kişi (yaşlılık ve dul-yetim) üç ayrı kuralla büyür | `spr_pns_ben` |
| Kural 1 | Aylık alan / 55+ nüfus oranı sabit | 2006-2022'de oran 0,82-0,94 arasında kaldı, 2024'te 0,93 |
| Kural 2 | Aylık alan / 65+ nüfus oranı sabit (1,85) | Üst sınır |
| Kural 3 | Aylık alan / 65+ oranı 2050'de AB-27 düzeyine (1,10) iner | Emeklilik yaşının yükselmesinin kaba karşılığı |
| Yük | 100 çalışana düşen aylık alan kişi. Aylığın tutarı, prim, vergi ve kayıt dışılık hesapta yok | |
| Hafifleyen pay | (oranlar sabit − senaryo) / (oranlar sabit − 2024) | |

Kurallar geleceği öngörmez. Ek çalışanların ileride emekli olması, istihdamın aylık bağlama kurallarına etkisi ve üretkenlik hesaba katılmadı.

## Türkiye için öne çıkan rakamlar

1. **Hız:** 65+ payı %10'u 2023'te aştı. BM orta senaryosunda %20'yi 2046'da aşar; 23 yıl. Aynı geçiş İtalya'da 43, Polonya'da 46, İspanya'da 49, Almanya'da 54 yıl sürdü; Kore'de 17, Japonya'da 21 yıl. Bu geçişi TR'ye kadar tamamlayan 37 ülkeden 7'si TR'den hızlıdır.
2. **Varyant:** 2050'de 65+ payı orta senaryoda %22,1, düşükte %23,9, yüksekte %20,6. 20-64 yaş nüfus orta senaryoda 2039'da 56,2 milyonla zirve yapar.
3. **Doğum:** Gerçekleşen doğum 2025'te 895 bin. BM orta senaryosu 1.053 bin, düşük senaryosu 891 bin varsayıyordu.
4. **Aylık alan:** 2024 sonunda 17,48 milyon kişi (yaşlılık ve dul-yetim 16,63 milyon). 2023'te yaşlılık aylığı alanlar 2,01 milyon arttı; 2007-2022'de en büyük yıllık artış 0,42 milyondu.
5. **Yük:** 100 çalışana 51,0 yaşlılık ya da dul-yetim aylığı alan kişi düşüyor (2024); AB-27'de 52,7. Yalnız yaşlılık aylığı alanlar sayılırsa 39,7 ve 48,0. Dul-yetim aylığı alanların TR'de %12'si, AB-27'de %62'si yaşlılık aylığı da alıyor görünüyor; TR toplamı tahmin bayraklıdır. TR'de 65+ payı %10,2, AB-27'de bunun iki katından fazla.
6. **Harcama:** Bütün aylıklar 2016'da GSYH'nin %7,61'i, 2022'de %4,65'i, 2024'te %6,13'ü. Ortalama aylık kişi başına GSYH'nin 2016'da %46,8'i, 2024'te %30,0'ı.
7. **Göreli gelir:** 65+ ortanca geliri 65 yaş altının 1,15 katıydı (2021 anketi), 2025'te 0,82 katı. Aynı dönemde toplulaştırılmış ikame oranı 1,06'dan 0,67'ye indi.
8. **Senaryo:** İstihdam oranları sabit kalırsa ve aylık alan / 55+ oranı değişmezse 100 çalışana düşen aylık alan kişi 2050'de 95,6 olur. Kadın istihdamı AB düzeyine çıkarsa 75,6; artışın %44,8'i hafifler. Kadın ve erkek birlikte %51,7.

## Sınırlılıklar

- **BM orta senaryosu TR doğumlarında geride kaldı.** 2023'ten sonra doğurganlığı 1,62 dolayında varsayar; Eurostat'ta gerçekleşen 2024 değeri 1,48. BM nüfusu ayrıca Eurostat'tan yaklaşık %2 büyüktür (2025: 87,7 ve 85,7 milyon); olası neden kapsam farkıdır, doğrulanmadı.
- **%10 eşiği kıl payı:** 2023 değeri %10,001. Küçük bir revizyon eşik yılını 2024'e, süreyi 22 yıla kaydırır.
- **Tarihsel karşılaştırma:** Eşiği TR'den sonra tamamlayacak ülkeler (MX gibi) hız sıralamasında yok. KR, JP, CN, TH, BR sürelerinin bir bölümü projeksiyondur.
- **Aylık alan sayısı yalnız 65+ değildir;** genç emekliler, dul ve yetimler, gelir testine bağlı aylıklar içindedir. Bağımlılık oranıyla karıştırılmamalı.
- **2023 ortalaması aşağı sapmalı:** Yıl içinde aylığa başlayanlar yıl sonu sayısına tam, harcamaya kısmi girer.
- **2017'de tür ayrımı değişti:** erken yaşlılık aylığı ayrı yayımlanmaya başladı. Zaman karşılaştırması için "yaşlılık (erken dahil)" kullanılmalı.
- **EYT:** Paket düzenlemenin etkisini ölçmez. Yalnız aylık alan sayısındaki 2023 basamağını gösterir.
- **EU-SILC geliri anketten bir önceki yıla aittir.** Yaşlı yoksulluğundaki artışı TÜİK bülteni aynı büyüklükte göstermiyor; ayrıntı `gelir-esitsizlik-2026-12-23.md` içinde.
- **İşgücü anketinde 2014 ve 2021'de seri kırılması var** (`status` sütununda).
- **OECD'nin 2050 emeklilik harcaması projeksiyonu** ülke kaynaklarından gelir; varsayımları tabloda verilmez ve bu paketin senaryosuyla uyumlu değildir.
- **Alınmadı:** SGK bültenleri ve TÜİK nüfus projeksiyonu (yeniden yayımlama izni doğrulanmadı), EUROPOP (TR yok), engellilik ve bakım ihtiyacı `hlth_silc_20` (TR yok). ILO sosyal koruma kapsamı ve OECD ikame oranları `claude-tr-yurtdisi-emek-sosyal-2026-12-21` paketinde var, tekrarlanmadı.

## Doğrulama

- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ve JSON satır sayıları eşit; `--isle` ile yeniden üretimde sha256 değerleri değişmedi.
- **Ayrı tekil sorgular (23.12.2026), hepsi tuttu:**

| Değer | Sonuç |
|---|---:|
| TR yaşlılık ve dul-yetim aylığı alan, 2024 | 16.628.711 (tahmin) |
| AB-27 aynı sayı, 2024 | 109.318.988 (geçici) |
| TR aylık harcaması, 2024 | GSYH'nin %6,13'ü |
| TR 65+ göreli ortanca gelir, 2025 | 0,82 |
| TR toplulaştırılmış ikame oranı, 2021 | 1,06 |
| TR 65+ emekli yoksulluğu, 2025 | %22,4 |
| TR kadın istihdam oranı 20-64, 2025 | %39,1 |
| TR doğum sayısı, 2025 | 895.374 |
| Sinop 65+ payı, 2025 | %20,8 |
| OECD: TR bugün emekli olabilme yaşı, erkek / kadın, 2024 | 52 / 49 |
| OECD: TR kamu emeklilik harcaması, 2021 | %6,1 |

- **İkinci yayın, nüfus:** Dünya Bankası WDI'nın 65+ payı (depodaki dal paketi, 11 ülke, 588 ülke-yıl) ile en büyük fark 0,0005 puan. WDI aynı BM verisine dayandığı için bu bir işleme denetimidir, bağımsız kaynak değildir. Eurostat 1 Ocak 2025 için %10,6, BM 2025 yıl ortası için %10,57 veriyor.
- **İkinci yayın, aylık alan:** [Çalışma Bakanlığı bülteni](https://csgb.gov.tr/Media/m4uoyc33/calisma-hayati-istatistikleri-aylik-e-bulten-aralik-2024.pdf) Eylül 2024 için SGK'dan 11,91 milyon yaşlılık, 4,30 milyon ölüm aylığı kişisi bildiriyor. ESSPROS'un 2024 sonu değerleri, gelir testine bağlı aylıklar çıkınca 12,13 ve 4,10 milyon. Bültendeki aktif/pasif oranı 1,65; buradaki "aylık başına çalışan" 1,96, çünkü çalışan sayısı kayıt dışı çalışanları da içerir.
- **İkinci yayın, harcama:** OECD SOCX'te TR'nin yaşlılık ve dul-yetim harcaması 2015'te %7,07, 2020'de %7,42, 2021'de %6,11 (ayni dahil). ESSPROS aylık toplamı (malullük dahil) aynı yıllarda %7,04, %7,20, %5,90. 2022 düşüşü OECD serisinde henüz doğrulanamıyor; OECD 2021'de bitiyor.

## Yeniden üretme

```
python analiz/yaslanma_emeklilik_veri.py          # indir + işle (BM dosyaları 350 MB)
WPP_KLASOR=/yol python analiz/yaslanma_emeklilik_veri.py   # daha önce indirilmiş BM dosyalarıyla
python analiz/yaslanma_emeklilik_veri.py --isle   # yalnız ham/yaslanma_emeklilik/ dosyalarından üret
```
