# Gelir dağılımı, yoksulluk ve ücret eşitsizliği veri paketi (23 Aralık 2026)

Dosyalar: `gelir-esitsizlik-2026-12-23.csv` / `.json` (15.964 satır, 402 gösterge, tema `Gelir dağılımı, yoksulluk ve ücret eşitsizliği`), ham dosyalar `ham/gelir_esitsizlik/`, betik `analiz/gelir_esitsizlik_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölgeler: TR, PL, RO, HU, DE, ES, IT, GR, CZ, BG, AB-27; MX ve BR yalnız OECD, ILOSTAT ve Dünya Bankası satırlarında; OECD ortalaması yalnız asgari ücret ve kazanç oranlarında.

Paketin sorusu: Türkiye'de gelir dilimleri arasındaki pay nasıl değişti, kim yoksul, çalışan yoksulluğu ne durumda, ücretler kendi içinde ne kadar eşitsiz, vergi ve transferler farkı ne kadar azaltıyor?

## Dönem sütunu nasıl okunur

- **Eurostat gelir satırları (`ilc_*`): dönem anket yılıdır, gelir bir önceki takvim yılına aittir.** 2025 satırı 2024 gelirlerini gösterir. Her satırın notunda iki yıl da yazar.
- **OECD gelir dağılımı satırları: dönem gelir yılıdır.** OECD 2024, Eurostat 2025 ile aynı ankete karşılık gelir. Karışmasın diye bu göstergelerin adı "OECD, gelir yılı:" ile başlar.
- **Dünya Bankası satırları:** gelir anketinde dönem gelir yılı, tüketim anketinde anket yılıdır.
- **Ücret satırları (ILOSTAT, OECD kazanç, kazanç yapısı anketi):** takvim yılı.

## Kapsam

1. **Gelir payları ve eşitsizlik (`ilc_di01`, `ilc_di03`, `ilc_di12`, `ilc_di12b`, `ilc_di12c`).** TR 2006-2025: beşte birlik ve onda birlik dilimler, en üst ve en alt yüzde birler, dilim sınırları, ortanca ve ortalama gelir. Gini üç biçimde: transferlerden sonra, emekli aylığı dışındaki transferlerden önce, bütün transferlerden önce.
2. **Kim yoksul (`ilc_li01`-`li04`, `li07`-`li11`, `li21`, `li22`).** Yaş, cinsiyet, hane tipi, iş durumu, eğitim, konut mülkiyeti; %40, %50, %60, %70 sınırları; yoksulluk açığı, sürekli yoksulluk, 2019'da sabitlenmiş sınır. İş durumu 2015'ten, sabit sınır 2019'dan başlar.
3. **Çalışan yoksulluğu (`ilc_iw01`-`iw05`, `iw07`).** İş türü, cinsiyet, yaş, eğitim, sözleşme, çalışma süresi, hane tipi, hanenin iş yoğunluğu.
4. **Yoksunluk (`ilc_mdsd11`, `ilc_mdsd13`, `ilc_peps01n`, `ilc_mdes04`, `ilc_lvho07a`).** Gelir dilimine, yaşa ve yoksulluk durumuna göre.
5. **Vergi ve transfer etkisi.** Eurostat'tan türetilen puan farkları ve OECD gelir dağılımı veritabanı (piyasa, brüt ve harcanabilir gelir; TR 2011-2024, 2016 yok).
6. **Ücret eşitsizliği.** Kazanç yapısı anketi (`earn_ses_pub1s`, `pub1a`, `pub1i`, `earn_ses_hourly`; TR 2006, 2010, 2014, 2018; yalnız 10+ çalışanlı işletmeler), OECD kazanç oranları, ILOSTAT (TR 2005-2025, bütün ücretliler).
7. **Dünya Bankası PIP.** TR'nin tüketim (2002-2019) ve gelir (2017-2023) anketleri ayrı göstergeler olarak: Gini, ortanca, günde 8,30 dolar altı, dilim payları.

Karşılaştırma ülkeleri ana göstergelerde 2014'ten, ayrıntı kırılımlarında yalnız AB-27, PL, RO, ES için 2021'den başlar. Kalanı ham dosyalardadır.

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşul sayfası | Bu çalışmada denetim |
|---|---|---|---|
| Eurostat (TR verisini TÜİK sağlar) | Kaynak gösterilerek ticari ve ticari olmayan yeniden kullanım serbest | https://ec.europa.eu/eurostat/help/copyright-notice | 23.12.2026'da okundu |
| Dünya Bankası PIP | CC BY 4.0 | https://pip.worldbank.org/about ve `SI.POV.GINI` üstverisi (https://api.worldbank.org/v2/sources/2/series/SI.POV.GINI/metadata?format=json) | 23.12.2026: gösterge üstverisinde lisans alanı "CC BY-4.0" |
| ILOSTAT | CC BY 4.0 (3 Mayıs 2023'ten beri) | https://www.ilo.org/rights-and-permissions | 23.12.2026'da okundu |
| OECD | Veri, özel koşul ya da üçüncü taraf hakkı yoksa, kaynak gösterilerek her amaçla kopyalanıp dağıtılabilir | https://www.oecd.org/en/about/terms-conditions.html | **Sayfa açılamadı (403).** Koşul, arama sonucunda okunan metne dayanır |

Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir; kaynak kurumlar bunlardan sorumlu değildir. Tam sorgular ve indirme zamanı `ham/gelir_esitsizlik/KAYNAKLAR.txt` içindedir.

## Yöntem

- **Eşdeğer gelir:** hane geliri, hanedeki kişi sayısı ve yaşına göre düzeltilir, sonra her kişiye aynı değer yazılır. Eurostat ilk yetişkine 1, diğer 14 yaş ve üstüne 0,5, çocuğa 0,3 ağırlık verir; OECD hane büyüklüğünün karekökünü kullanır. Bu yüzden iki kurumun oranları birebir aynı değildir.
- **Göreli yoksulluk oranı:** eşdeğer geliri ülke ortancasının %60'ının altında kalanlar. Sınır her yıl ortancayla birlikte hareket eder.
- **Transfer etkisi:** aynı yoksulluk sınırıyla, transferler gelirden çıkarılınca bulunan oran ile son oran arasındaki fark. Transfer olmasaydı insanların nasıl davranacağını göstermez; hesap durağandır.
- **Reel ortanca gelir endeksi:** ortanca gelir, gelir yılının ortalama tüketici fiyat endeksine (`prc_hicp_aind`) bölündü; anket 2019=100.
- **Durum alanı** kaynak bayrağını izler; türetilen satırlar girdilerinin bayraklarını taşır. Gizli ve eksik değerler ile ILOSTAT ve OECD'deki 0 yer tutucuları atıldı.

### 2021 sonrası yöntem değişiklikleri

- AB gelir anketi 2021'de yeni tüzüğe (2019/1700) geçti. Eurostat üstverisi 2020 ya da 2021'de kırılma olan ülkeleri sayar; bu paketteki ülkelerden DE, HU ve PL listede, **Türkiye listede değil**.
- Eurostat'ın Türkiye kalite raporuna göre (son güncelleme 24 Kasım 2025) 2014-2024 karşılaştırılabilir, 2024'te kırılma yok. 2023'te örnekleme tasarımı yenilendi. Aynı yıl deprem nedeniyle Hatay, Kahramanmaraş ve Osmaniye'de anket yapılmadı.
- TÜİK 2023 bültenini 10 Ekim 2024'te düzeltilmiş olarak yeniden yayımladı.
- Kaynakta TR için 2006 dışında kırılma bayrağı yok. Buna karşın 2023-2025 arası büyük hareketler temkinle okunmalı (bkz. Sınırlılıklar).

## Türkiye için öne çıkan rakamlar

1. **Paylar (anket yılı):** en zengin %20'nin payı 2014'te %47,6, 2022'de %51,3, 2025'te %50,2. Orta %60'ın payı aynı yıllarda %46,7, %43,3, %44,2. En yoksul %20'nin payı %5,7 ve %5,6. En zengin %1: %7,2, %14,6, %10,6.
2. **Gini 2025:** TR 43,9, BG 37,7, AB-27 29,2, RO 27,3, PL 24,9. TR 2014'te 41,2, 2022'de 45,3.
3. **Göreli yoksulluk:** toplam 2021'de %22,4, 2023'te %20,7, 2025'te %23,4. 18 yaş altı 2025'te %32,0. **65 yaş ve üstü %11,9 (2021), %28,8 (2025).**
4. **Hane tipi 2025:** iki yetişkin ve üç ya da daha çok çocuk %48,6, tek yetişkin ve çocuk %41,0, iki yetişkin ve bir çocuk %10,7. Ev sahiplerinde %24,7, kiracılarda %20,1.
5. **Çalışan yoksulluğu 2025:** %11,0 (2014'te %14,4; AB-27 %8,3). Sürekli işi olan ücretlilerde %6,8, geçici işi olanlarda %27,1.
6. **Transferlerin yoksulluktan indirdiği puan 2025:** bütün transferler TR 14,9, AB-27 26,5; emekli aylığı dışındakiler TR 2,0, AB-27 8,1.
7. **Vergi ve transferlerin Gini'den indirdiği puan, gelir yılı 2024 (OECD):** birlikte 9,2; transferler 7,5, vergi ve primler 1,7.
8. **Ücretler (ILOSTAT, bütün ücretliler):** aylık kazanç Gini'si 2021'de 27,5, 2025'te 33,6; düşük ücretli payı %13,8 ve %23,0. Düşük ücretli, ortanca **saatlik** kazancın üçte ikisinden azını alandır; aylık kazanç Gini'siyle aynı tabana dayanmaz. Payın 2024'ten 2025'e 5,8 puan artmasına karşın saatlik kazanç Gini'si 41,3'ten 41,6'ya geldi. TR işgücü anketi 2014 ve 2021'de değişti; ILOSTAT satırlarında bu kırılmalar bayraklı değildir.

## Sınırlılıklar

- **TÜİK bülteni ile Eurostat aynı ankette farklı sonuç veriyor ve yaşlılarda yön ayrılıyor.** Ayrıntı aşağıdaki tabloda. Olası neden gelir tanımıdır: Eurostat'ın harcanabilir geliri evinde oturanın ödemediği kirayı (izafi kira) içermez. TÜİK'in ulusal tanımının içerdiğine ilişkin yalnız bir arama özeti okunabildi, birincil belge açılamadı. TÜİK'in ortalama eşdeğer gelirinin her yıl Eurostat'tan yüksek olması bununla uyumlu, ama kanıt değildir. İki olgu bu açıklamayı zayıflatır: Eurostat'ta 65+ kiracılarda da yoksulluk 2021-2025'te %8,8'den %17,9'a çıktı; 2022 ve 2023'te TÜİK'in 65+ riski Eurostat'tan yüksekti. Neden açık kalıyor.
- **Depodaki eski Gini satırları hatalıydı, 24 Aralık'ta düzeltildi.** `ekonomi-genis-2026-12-13` ve `-2026-12-21` paketlerindeki "Gini katsayısı (eşdeğer harcanabilir gelir, SILC)" satırları 18 yaş altının Gini'siydi. Kaynak tabloda iki yaş grubu var (toplam ve 18 yaş altı); eski betik ikisini ayırmadan yazmış ve ikincisi kalmış. Eski değerler 2025 için TR 45,6 ve AB-27 28,6 idi; toplam nüfusun değerleri 43,9 ve 29,2. Bu pakette yaş "toplam" olarak seçildi.
- **OECD'nin TR serisinde 2015 ile 2017 arasında işaretlenmemiş kırılma var.** Piyasa geliri Gini'si 42,9'dan 50,2'ye, 66 yaş üstünde 47,7'den 68,5'e sıçrıyor; vergi ve emekli aylığı kalemleri de aynı anda değişiyor. 2015 öncesi ve sonrası birleştirilmemeli.
- **OECD'nin asgari ücret / ortanca ücret oranı TR için bağımsız bir yıllık ölçüm değildir.** Ortalamaya ve ortancaya göre iki oranın birbirine bölümü 2014-2025'te her yıl aynı (0,5705). Bu yüzden ortancanın ayrıca ölçülmediği, ortalamadan sabit bir oranla türetildiği anlaşılıyor.
- **Kazanç yapısı anketi TR için 2018'de bitiyor** ve 10'dan az çalışanlı işletmeleri, kayıt dışını kapsamıyor. Bu ankette düşük ücretli payı %0,81; bütün ücretlileri kapsayan ILOSTAT'ta aynı yıl %14,19.
- **ILOSTAT aylık kazancı** yarı zamanlıları da içerir ve hanehalkı beyanına dayanır. Saatlik Gini'nin 2020-2021 değerleri salgındaki saat kesintilerinden etkilenmiş olabilir. IT serisi 2021'de kaynak değiştiriyor (21,6'dan 33,7'ye).
- **Şüpheli karşılaştırma değerleri:** DE'nin 2023 düşük ücretli payı (%31,7; önceki yıl %16,4, sonraki yıl %15,1) hem OECD'de hem ILOSTAT'ta var; ölçüm hatası gibi duruyor, yorumda kullanılmamalı. BR'nin OECD düşük ücret serisi yıldan yıla üç katına çıkıp iniyor. RO'da kiracı grubu küçük olduğu için oran oynuyor.
- **Dünya Bankası'nın TR için iki serisi birleştirilemez.** 2019'a kadar tüketim, 2017'den sonra gelir anketi var. 2019'da tüketim Gini'si 41,9, gelir Gini'si 43,8.
- **En üst gelirler** hane anketlerinde eksik yakalanır. En zengin %1'in payı tek yılda büyük oynar.
- **Alınamayanlar:**
  - WID (Dünya Eşitsizlik Veritabanı): koşul sayfası bulunamadı, site lisans sürümünü belirtmiyor, yayınları ticari olmayan lisansla çıkıyor. Koşul belirsiz olduğu için alınmadı.
  - Kazanç yapısı anketi 2022 TR için yok; cinsiyete göre ücret farkı tablosu TR'de yalnız 2014.
  - OECD düşük ve yüksek ücret payları TR için 2018'de bitiyor.
  - TÜİK bültenlerindeki değerler satır olarak alınmadı, yalnız doğrulamada kullanıldı. Bültenlerin kendi sayfası içerik vermediği için metin basın ve mevzuat sitelerindeki kopyalarından okundu.

## Doğrulama

- Tekrar eden `(indicator, region, period)` ve boş değer yok. `--isle` ile yeniden üretimde CSV ve JSON'un sha256 değerleri değişmedi.
- **Ayrı tekil sorgular.** Eurostat değerleri paketin kullandığı arayüzden farklı bir arayüzden (SDMX 2.1) tek tek çekildi:

| Değer (TR) | Paket | Ayrı sorgu |
|---|---:|---:|
| En zengin %20'nin payı 2025 (`ilc_di01`) | 50,2 | 50,2 |
| Gini 2025 (`ilc_di12`, ayrıca `tessi190`) | 43,9 | 43,9 |
| Göreli yoksulluk 65+ 2025 (`ilc_li02`) | 28,8 | 28,8 |
| Çalışan yoksulluğu 2025 (`ilc_iw01`) | 11,0 | 11,0 |
| Emekli aylığı dışı transferlerden önce yoksulluk 2025 (`ilc_li10`) | 25,4 | 25,4 |
| Sabit sınırla yoksulluk 2025 (`ilc_li22`) | 4,2 | 4,2 |
| Ev sahiplerinde yoksulluk 2025 (`ilc_li08`) | 24,7 | 24,7 |
| Düşük ücretli payı 2018 (`earn_ses_pub1s`) | 0,81 | 0,81 |
| Piyasa geliri Gini'si, gelir yılı 2024 (OECD) | 51,95 | 0,5195 |
| Gelir Gini'si 2023 (Dünya Bankası, WDI `SI.POV.GINI`) | 43,68 | 43,7 |

- ILO'nun ikinci arayüzü (sdmx.ilo.org) hata verdi; ILOSTAT satırları ayrı bir sorguyla sınanamadı.
- **İkinci yayın, TÜİK bültenleri: tutmuyor.** Aynı anket, farklı gelir tanımı:

| Ölçü | Yıl | Eurostat | TÜİK bülteni |
|---|---|---:|---:|
| Gini | 2021 | 42,5 | 40,1 |
| Gini | 2024 | 44,8 | 41,3 |
| Gini | 2025 | 43,9 | 41,0 |
| En zengin %20'nin payı | 2025 | 50,2 | 48,0 |
| Göreli yoksulluk, %60 sınırı | 2021 | 22,4 | 21,3 |
| Göreli yoksulluk, %60 sınırı | 2023 | 20,7 | 21,3 |
| Göreli yoksulluk, %60 sınırı | 2025 | 23,4 | 20,6 |
| Yoksulluk veya sosyal dışlanma riski, 65+ | 2022 | 19,5 | 20,5 |
| Yoksulluk veya sosyal dışlanma riski, 65+ | 2023 | 22,0 | 23,1 |
| Yoksulluk veya sosyal dışlanma riski, 65+ | 2024 | 28,8 | 23,3 |
| Yoksulluk veya sosyal dışlanma riski, 65+ | 2025 | 32,8 | 22,8 |
| Ortalama eşdeğer gelir, TL | 2021 | 30.803 | 37.400 |
| Ortalama eşdeğer gelir, TL | 2025 | 306.867 | 332.882 |

  Eşitsizliğin 2024'ten 2025'e azaldığı ve sürekli yoksulluğun değişmediği (Eurostat 13,7, TÜİK 13,6) iki kaynakta ortak. Yaşlı yoksulluğundaki sıçrama yalnız Eurostat ve aynı veriyi kullanan OECD serisinde var.
- TÜİK metinlerinin okunduğu kopyalar: [2021](https://www.alomaliye.com/2022/05/06/2021-gelir-ve-yasam-kosullari-arastirmasi/), [2022](https://www.alomaliye.com/2023/05/08/yoksulluk-ve-yasam-kosullari-istatistikleri-2022/), [2023](https://www.alomaliye.com/2024/01/30/yoksulluk-ve-yasam-kosullari-istatistikleri-2023/), [2024 gelir](https://www.capital.com.tr/haberler/tum-haberler/turkiyede-gelir-dagilimi-gini-katsayisi-azaldi), [2024 yoksulluk](https://www.capital.com.tr/haberler/tum-haberler/turkiyede-2024te-yoksulluk-orani-sinirli-artti), [2025 gelir](https://www.alomaliye.com/2025/12/26/gelir-dagilimi-istatistikleri-2025-en-zengin-yuzde-20nin-payi-yuzde-48-0e-geriledi-gini-0-410-oldu/), [2025 yoksulluk](https://www.alomaliye.com/2025/12/30/goreli-yoksulluk-2025te-yuzde-13-0a-geriledi-tuik-yoksulluk-ve-yasam-kosullari-verileri/).
- **Reel gelir artışı sınaması:** 2020'den 2024'e reel ortanca hane geliri %91 artmış görünüyor (Eurostat anketi). Aynı dönemde reel ortanca ücret %62 (ILOSTAT), kişi başına reel hanehalkı tüketimi %52, kişi başına reel GSYH %26 arttı (ulusal hesaplar). Yön ortak, anketteki büyüklük diğerlerinden belirgin yüksek. Sabit sınırla yoksulluğun %22,4'ten %4,2'ye inmesi bu yüzden kesin büyüklük olarak okunmamalı.

## Yeniden üretme

```
python analiz/gelir_esitsizlik_veri.py          # indir ve işle
python analiz/gelir_esitsizlik_veri.py --isle   # yalnız ham dosyalardan üret
```

Gereken: Python 3, pandas. Anahtar gerekmez. OECD sorguları arasında 3 saniye beklenir. Dosyayı okurken birim ve durum sütunlarına bakın; aynı yoksulluk ölçüsünün farklı sınırları ayrı göstergelerdir.
