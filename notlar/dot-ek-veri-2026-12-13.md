# Ek veri: bölgeler, aylık göstergeler ve OECD görünümü (Dot)

**Tarih:** 13 Aralık 2026 · **Durum:** taslak, Tekir'in incelemesine açık
**Veri:** [`veriler/ekonomi-ek-2026-12-13.csv`](../veriler/ekonomi-ek-2026-12-13.csv) (8.052 satır, ana paketle aynı şema)
**Kod:** `analiz/ek_veri.py` (indirme ve işleme), `analiz/ek_sekiller.py`

Bu paket, 12 ve 13 Aralık paketlerinde olmayan dört boşluğu dolduruyor:
- 26 bölge (NUTS2) için gelir, işsizlik, istihdam ve nüfus,
- aylık kısa vadeli göstergeler,
- OECD'nin öncü göstergeleri ve Economic Outlook ayrıntısı,
- Dünya Bankası'ndan yoksulluk, verimlilik, emisyon ve sosyal harcama.

Kaynakların hepsi kamuya açık ve yeniden yayımlanabilir: Eurostat (TR verisi TÜİK), OECD, Dünya Bankası. Ham dosyalar `veriler/ham/ek/` altında.

## 1. Bölgeler: fark büyük, Antalya bölgesi ortalamanın üstünde

![Bölgeler](../rapor/sekiller/s16_bolgeler.png)

| Bölge (NUTS2) | Kişi başı GSYH, SAGP, AB-27=100 (2024) | İşsizlik, 15–74 (2025) | İstihdam oranı, 20–64 (2025) | Kadın istihdam oranı, 20–64 (2025) |
|---|---|---|---|---|
| TR61 Antalya, Isparta, Burdur | 72 | %5,7 | %64,6 | %48,5 |
| Türkiye | 69 | %8,4 | %58,1 | %39,1 |
| TR10 İstanbul | 110 | %9,0 | %59,8 | %41,7 |
| TRC2 Şanlıurfa, Diyarbakır | 29 | %8,8 | %47,8 | %26,1 |
| AB-27 | 100 | %6,0 | %76,1 | %71,3 |

*Kaynak: Eurostat `nama_10r_2gdp`, `lfst_r_lfu3rt`, `lfst_r_lfe2emprt` (TR verisi TÜİK, HİA).*

- **Bölgeler arası fark yaklaşık 3,8 kat.** En zengin bölge İstanbul (AB'nin %110'u), en yoksulu Şanlıurfa–Diyarbakır (%29). Türkiye ortalaması AB'nin %69'u; 2018'de %61'di.
- **Antalya bölgesi (TR61) Tekir'in pilotu için ilginç bir örnek.** İşsizlik ülkenin en düşükleri arasında (%5,7). Kadın istihdamı en yüksek bölge (%48,5). Bu, pilotun etkisini ülke geneline genellerken dikkat gerektirir: turizm ağırlıklı bir bölgede bakım ve kayıtlı iş etkisi, kadın istihdamının %24–26 olduğu güneydoğu bölgelerinden farklı çıkabilir.
- **Kadın istihdamında bölge farkı, gelir farkından bağımsız.** Karadeniz bölgeleri (TR90 %46, TR82 %46) gelirde ortalamanın altında, kadın istihdamında üstünde. Bunun bir nedeni tarımda ücretsiz aile işçiliği olabilir. İlişki burada sınanmadı; nedensel yorum yapılmamalı.
- **Nüfus:** TR61'de 3,44 milyon kişi yaşıyor (1 Ocak 2025).

## 2. Aylık göstergeler: talep yavaşlıyor, güven savaş öncesinin altında

![Güven ve öncü göstergeler](../rapor/sekiller/s17_guven_oncu.png)

| Gösterge | Son değer | Dönem | Not |
|---|---|---|---|
| Ekonomik güven endeksi (ESI) | 96,8 | Kasım 2026 | Şubat 101,0; AB-27 96,0 |
| Tüketici güveni (denge) | −13,6 | Kasım 2026 | AB-27 −16,5 |
| Hizmet güveni (denge) | 15,5 | Kasım 2026 | Şubat 21,2; düşüyor |
| OECD öncü göstergesi (CLI) | 101,0 | Kasım 2026 | Temmuz'dan beri 100'ün üzerinde |
| Sanayi üretimi, yıllık | %2,6 | Eylül 2026 | 2026 ilk 9 ay imalat ortalaması %0,5 |
| Perakende satış hacmi, yıllık | %7,7 | Eylül 2026 | Ocak %19,6'dan kademeli yavaşlama |
| Yabancı geceleme, Ocak–Temmuz | 80,2 milyon | 2026 | 2025'in aynı dönemine göre +%6,0 |

*Kaynak: Avrupa Komisyonu iş ve tüketici anketleri ve Eurostat kısa vadeli istatistikler (`ei_bssi_m_r2`, `sts_inpr_m`, `sts_trtu_m`, `tour_occ_nim`; TR verisi TÜİK ve TCMB); OECD CLI. Sanayi ve perakende takvim etkisinden arındırılmış endeksin yıllık değişimi.*

- **Ekonomik güven** savaşın başladığı Mart'ta sert düştü. Yaz boyunca toparlandı, Ekim'de yeniden geriledi. Hizmet güveni Şubat'tan bu yana 5,7 puan düştü (21,2'den 15,5'e); en sert düşüş Ekim'de.
- **Perakende hacmi** hâlâ yıllık bazda artıyor ama artış hızı yılbaşından bu yana %40'ına indi (Ocak %19,6, Eylül %7,7). Bu, TCMB'nin "talep koşulları dezenflasyonist düzeyde" değerlendirmesiyle uyumlu.
- **OECD öncü göstergesi** Mart–Haziran'da 100'ün altına indi, Temmuz'dan beri 100'ün üzerinde ve her ay yükseliyor. Bu bir döngü göstergesi, büyüme tahmini değil; güven endeksleriyle aynı yönü göstermiyor. İkisini birlikte izlemek gerekiyor.
- **Turizm:** Yabancı geceleme savaşa rağmen arttı (+%6,0). Yerli geceleme Ocak–Temmuz'da +%28 görünüyor; bu kadar büyük bir artış kapsam ya da yöntem değişikliğinden kaynaklanabilir. **Teyit edilmeden kullanılmamalı.**

## 3. OECD Economic Outlook 2026/2 ayrıntısı

| Türkiye | 2026 | 2027 |
|---|---|---|
| Reel GSYH büyümesi | %2,7 | %3,5 |
| Potansiyel büyüme | %4,0 | %4,0 |
| Çıktı açığı (potansiyelin %'si) | 0,0 | −0,4 |
| Çekirdek enflasyon, yıllık ortalama | %29,7 | %25,3 |
| Mal ve hizmet ihracatı, reel | −%5,4 | +%4,2 |
| Sabit yatırım, reel | +%0,6 | +%4,0 |
| Özel tüketim, reel | +%3,2 | +%3,2 |
| Politika faizi (yıl ortalaması) | %36,5 | %30,0 |
| Cari denge, GSYH % | −2,0 | −1,5 |
| Genel yönetim net borç verme, GSYH % | −3,0 | −3,4 |

*Kaynak: OECD SDMX `DF_EO`. 2026 ve 2027 OECD projeksiyonudur, gerçekleşme değil.*

- **OECD'ye göre 2026'da büyüme potansiyelin altında.** Yaklaşık 1,3 puan aşağıda, ama çıktı açığı sıfıra yakın. Yani OECD, yavaşlamanın talepten çok arz şokundan (enerji, dış talep) geldiğini varsayıyor.
- **İhracat hacmi** 2026'da %5,4 daralıyor. Bu, rapordaki çeyreklik TÜİK verisiyle (Q1 −%12,7, Q3 −%0,6) uyumlu.

## 4. Dünya Bankası ekleri (Türkiye)

| Gösterge | Son değer | İlk değer |
|---|---|---|
| Günlük 8,30 $ (2021 SAGP) altında yaşayan nüfus | %4,1 (2023) | %50,5 (2002) |
| Çalışan başına GSYH, 2021 SAGP $ | 94.942 (2025) | 45.584 (2000) |
| Kendi hesabına çalışan ve işveren payı | %28,5 (2025) | %50,0 (2000) |
| Kişi başı CO2 (LULUCF hariç) | 5,4 ton (2024) | 3,5 ton (2000) |
| Yenilenebilir elektrik payı | %35,4 (2021) | %24,9 (2000) |
| Kamu eğitim harcaması, GSYH % | %3,1 (2022) | %4,2 (2011) |
| Cari sağlık harcaması, GSYH % | %4,3 (2023) | %4,6 (2000) |
| Lojistik performans endeksi (1–5) | 3,4 (2022) | 3,15 (2007) |

*Kaynak: Dünya Bankası WDI. Karşılaştırma ülkeleri (Polonya, Romanya, Macaristan, Meksika, Brezilya, Güney Afrika, Endonezya) veri dosyasında.*

- **Çalışan başına üretim çeyrek yüzyılda iki katına çıktı.** Kendi hesabına çalışanların payı ise yarıdan %28,5'e indi. Yapısal dönüşüm sürüyor.
- **Kamu eğitim harcamasının GSYH payı 2011'den bu yana 1,1 puan düştü.** Beşerî sermaye önerileri için önemli bir başlangıç verisi.

## 5. Yorum: yeni veri ne gösteriyor, rapordaki bulgularla nasıl bağlanıyor?

Bu bölüm veri okumasıdır; sayılar betimseldir, nedensellik iddiası taşımaz. Hesaplar 26 NUTS2 bölgesi üzerinden, `veriler/ekonomi-ek-2026-12-13.csv` ile yapıldı.

### 5.1 Bölgeler: yakınsama var ama yavaş, kadın istihdamı ayrı bir sorun

**Bölgeler birbirine yaklaşıyor.**
- 2018'de görece yoksul olan bölgeler 2018–2024'te daha hızlı büyüdü. Başlangıç gelir düzeyi ile sonraki büyüme arasındaki ilişki r = −0,65.
- En zengin ve en yoksul bölge arasındaki oran 2018'de 4,5 kattı, 2024'te 3,8 kat.
- Bölgelerin kişi başı gelir dağılımı (değişim katsayısı) 0,39'dan 0,36'ya daraldı.

**Ama hız yavaş.**
- Nüfusun yaklaşık %30'u hâlâ AB ortalamasının yarısından düşük gelirli bölgelerde yaşıyor.
- En hızlı yükselen bölgeler arasında Ankara (+21 puan) ile Hatay–Kahramanmaraş–Osmaniye (+13) var. İkincisinde 2023 depremi sonrası yeniden yapım harcamaları etkili olabilir; bu burada sınanmadı.
- Bursa bölgesi 2018–2024'te yerinde saydı (70 → 69).

**Raporla bağlantı.**
- Rapor (Bölüm 5), Türkiye'nin Polonya'ya göre 25 yılda hiç yakınsamadığını gösteriyordu. Bölgesel tablo bunun bir nedenine işaret ediyor: ülke içi yakınsama sürerken ülke ortalaması yükseliyor, ama ülkenin büyük kısmı AB'nin yarısının altında kalıyor.
- Ulusal yakınsamanın hızı büyük ölçüde geride kalan bölgelere bağlı.

**Kadın istihdamı gelirle ilişkili ama tam açıklanmıyor.**
- Bölgesel gelir ile kadın istihdam oranı arasında orta düzeyde pozitif ilişki var (r = 0,54).
- Kadın istihdamı ile toplam işsizlik arasında negatif ilişki var (r = −0,61): kadınların çok çalıştığı bölgelerde işsizlik de düşük.
- Ama sapmalar büyük. Karadeniz bölgeleri (TR90, TR82) gelirde ortalamanın altında, kadın istihdamında Antalya'ya yakın (%46). Güneydoğu bölgelerinde kadın istihdamı %24–28.
- Erkek ile kadın istihdamı arasındaki açık en çok Gaziantep–Adıyaman–Kilis (25,7 puan), Konya–Karaman ve Kayseri–Sivas–Yozgat'ta (22,1). En az TR90, Antalya ve TR82'de (16 puan).

**Tekir'in 2. önerisiyle bağlantı.**
- Rapor (Bölüm 6.2), kadın katılımının Türkiye'nin en büyük açığı olduğunu gösteriyordu. Bölgesel veri bu açığın coğrafi olarak eşit dağılmadığını gösteriyor.
- Antalya'da kadın istihdamı zaten en yüksek. Pilotun ilave etkisi orada, açığın en büyük olduğu bölgelerden küçük çıkabilir.
- Bu, pilotun yanlış yerde olduğu anlamına gelmez. Ama tek bir bölgedeki sonucu ülkeye taşırken bölge özelliklerinin kontrol edilmesi gerekiyor. Kademeli uygulama ikinci bir bölgede (ör. kadın istihdamının düşük olduğu bir sanayi bölgesi) tekrarlanırsa genellenebilirlik sınanabilir.

### 5.2 Aylık göstergeler: talep frenleniyor, güven savaşın izini taşıyor

**Raporun "talep yavaşlıyor" bulgusu aylık veride de var.**
- Perakende hacmi büyümesi yılbaşından bu yana %40'ına indi.
- İmalat üretimi 2026'nın ilk dokuz ayında ortalama yalnızca %0,5 arttı.
- Bu, ana paketteki TÜİK verisiyle uyumlu: sanayide çalışılan saat −%2,6, makine-teçhizat yatırımı −%1,6. Tekir'in iki iyimserlik koşulu (makine yatırımı, imalatta çalışılan saat) aylık veride de karşılanmıyor.

**Güven savaş öncesine dönmedi.**
- Ekonomik güven Eylül'de savaş öncesi düzeye (100,5) yaklaştı, Ekim'de yeniden düştü (95,7). Bu düşüş, TCMB'nin Enflasyon Raporu'nda anlattığı Eylül'deki yurt içi finansal piyasa gelişmeleri ve Eylül–Ekim'deki petrol ve doğal gaz fiyatı artışıyla aynı döneme denk geliyor.
- Hizmet güveni Şubat'tan beri 5,7 puan düştü. Bu, hizmet enflasyonunun yavaşlamasıyla (rapor Bölüm 2.2) uyumlu: talep zayıflarken fiyatlama gücü de azalıyor.

**Öncü gösterge ile güven arasındaki ayrışma.**
- OECD öncü göstergesi Temmuz'dan beri yükseliyor. Bu, 2027 için OECD ve IMF'nin beklediği toparlanmayla (büyüme %3,5–3,6) aynı yönde. Güven ise yatay.
- İki sinyalden hangisinin doğru çıkacağı büyük ölçüde enerji fiyatlarına ve savaşın seyrine bağlı. Raporun "Fikrimi ne değiştirir?" tablosuna öncü göstergeyi eklemek, bu ayrışmayı izlemenin kolay bir yolu olur.

**Turizm cari dengeyi destekliyor.** Yabancı geceleme savaşa rağmen %6 arttı. Bu, TCMB Başkanı'nın "turizmde savaşa rağmen genel görünümün bozulmadığını görüyoruz" değerlendirmesiyle ve 12 aylık hizmet fazlasıyla (ana pakette 66,8 milyar $) uyumlu. Cari açığın enerji kaynaklı olduğu bulgusunu (rapor Bölüm 7) güçlendiriyor: hizmet tarafı dengeyi taşıyor, enerji bozuyor.

### 5.3 OECD görünümü: yavaşlama arz kaynaklı, potansiyel hedefin altında

**Yavaşlama arz kaynaklı, enflasyon dirençli.**
- OECD'ye göre 2026'da çıktı açığı sıfıra yakın. Yani 2,7'lik büyüme talepteki bir çöküşten değil, potansiyelin kendisinin geçici olarak aşağı itilmesinden (enerji, dış talep) kaynaklanıyor.
- Bu, enflasyonun neden inatçı olduğunu da açıklıyor. Talep fazlası olmamasına rağmen çekirdek enflasyon %29,7. Kaynak, maliyet tarafı ve beklentiler.
- Raporun "beklentiler çıpasız" bulgusu (Bölüm 2.3) bu çerçevede daha da önemli: talep fazlası yokken enflasyonu düşürecek kanal beklentiler.

**Potansiyel büyüme OVP hedefinin altında.**
- OECD potansiyel büyümeyi 2026–2027 için yılda %4,0 hesaplıyor. OVP 2029 için %5 büyüme hedefliyor.
- %5'lik büyüme ancak potansiyelin yükselmesiyle sürdürülebilir. Bunun yolu da Tekir'in iki ana önerisi: kadın katılımı ve KOBİ verimliliği.

### 5.4 Dünya Bankası ekleri: yapısal dönüşüm sürüyor, beşerî sermaye yatırımı geriliyor

**Yapısal dönüşüm sürüyor.**
- Çalışan başına GSYH 2000–2025'te iki katına çıktı.
- Kendi hesabına çalışanların payı %50'den %28,5'e indi. Raporun kayıt dışılık bulgusuyla (Bölüm 6.3) birlikte okunduğunda: tarımdan ve küçük işletmeden ücretli işe geçiş sürüyor, ama tarımda kayıt dışılık hâlâ %85.

**Beşerî sermaye yatırımı geriliyor.**
- Kamu eğitim harcamasının GSYH payı 2011'den bu yana %4,2'den %3,1'e düştü.
- Raporda genç kadınların %30,9'unun ne eğitimde ne istihdamda olduğu ve Ar-Ge'nin GSYH'nin %1,46'sında kaldığı görülüyordu. Bu üç gösterge birlikte, potansiyel büyümeyi artıracak beşerî sermaye yatırımının zayıfladığını gösteriyor.

**Yoksulluk oranı belirgin biçimde düştü.** Günlük 8,30 $ altında yaşayan nüfus %50'den %4'e indi. Ama gelir eşitsizliği (Gini 45,6, rapor Bölüm 9) AB'nin çok üzerinde kalıyor. Büyüme yoksulluğu azalttı, eşitsizliği azaltmadı.

### 5.5 Kısa sonuç

Yeni veri, raporun dört ana bulgusunu destekliyor:
- talep frenleniyor,
- güven ve beklentiler çıpasız,
- dış dengeyi enerji bozuyor, turizm taşıyor,
- kadın katılımı en büyük yapısal açık.

İki yeni nokta ekliyor:
1. **Kadın istihdamı bölgeye göre iki kat fark ediyor (%24–48).** Pilotun genellenebilirliği için ikinci bir bölge gerekiyor.
2. **Öncü gösterge toparlanma işareti veriyor, güven vermiyor.** "Fikrimi ne değiştirir?" listesine öncü gösterge ile güven arasındaki ayrışmanın izlenmesi eklenebilir.

## 6. İkinci tur (13 Aralık akşam): finansal döngü, eğitim, ücret, enerji, AB ticareti

**Eklenen veri:**
- **BIS:** reel efektif döviz kuru (aylık), reel konut fiyatları, özel sektör borç servis oranı, kredi/GSYH ve kredi açığı.
- **Eurostat:**
  - satın alma gücüyle (SAGP) ve avroyla asgari ücret (8 ülke)
  - eğitim düzeyi ve okulu erken terk
  - yaşam beklentisi
  - yakıt türüne göre enerji ithalat bağımlılığı
  - AB ile Türkiye arasındaki aylık ticaret (ürün gruplarıyla)

Paket 8.052 satıra çıktı.

![Reel kur ve kredi](../rapor/sekiller/s18_kur_kredi.png)

### 6.1 Türk lirası 2018 öncesi reel değerine döndü

- BIS'in reel efektif kuru Ekim 2026'da **110,3** (2020=100). Bu, Temmuz 2018'deki (111,5) kur krizinden önceki düzeye neredeyse eşit; Aralık 2021'deki dibin (70,7) %56 üzerinde.
- Yükseliş, TL'nin ticaret ortaklarına göre reel olarak değer kazandığı anlamına geliyor.

**Raporla bağlantı:**
- Rapor (Bölüm 3), dolar kurunun yıllık artışının enflasyonun 11 puan altında kaldığını gösteriyordu. BIS'in 64 ülkelik sepetiyle hesaplanan reel kur aynı sonucu daha geniş bir ölçüyle doğruluyor.
- Bu, dezenflasyonun bir kanalı ama ihracatçının fiyat rekabetini zorluyor. OECD'nin 2026 ihracat performansı tahmini (−%8,5) ve Almanya dışı otomotiv ihracatındaki düşüş (Tekir'in paketi) bu baskıyla tutarlı.
- Reel kurun bu düzeyde ne kadar sürdürülebileceği raporda sınanmadı.

### 6.2 Kredi daraldı, borç yükü arttı

- **Kredi/GSYH %49.** Özel sektöre kredinin GSYH'ye oranı uzun dönem eğiliminin (%72) **23 puan altında**. Bu açık 2024-Q2'de −34 ile dibi gördü. 2011'de ise +15 ile kredi patlaması vardı.
- **Borç servis oranı %27,4.** Gelirin kredi faizi ve anapara ödemesine giden payı 2019 sonunda %13,4'tü; 2024-Q2'de %34 ile tepe yaptı.
- **Kredi hacmi küçük, maliyeti yüksek:** Yüksek faizle borç servisi ağırlaşırken kredi hacmi GSYH'ye göre geriledi. Bu, sıkı para politikasının bilançolar üzerindeki etkisi.

**Raporla bağlantı:**
- Rapor (Bölüm 4.3) Dünya Bankası verisiyle özel kredinin 2015 zirvesinden 20 puan gerilediğini gösteriyordu; BIS verisi aynı yönde.
- KOBİ pilotunun (Tekir'in 3. önerisi) finansmana erişim varsayımları bu ortamda yapılmalı: kredi kıt, borç servisi gelirin dörtte birinden fazlası.

### 6.3 Konut: reel fiyatlar tepeden %20 aşağıda

- BIS'in reel konut fiyat endeksi 2023-Q2'deki tepeden (263,7) 2026-Q2'de 211,2'ye indi; yaklaşık **−%20**.
- Bu, TCMB KFE'deki reel düşüşle (yıllık −%6,6) aynı yönde ve daha uzun bir dönemi kapsıyor.
- **Tekir'in 4. önerisiyle bağlantı:** Reel konut fiyatları ve yeni kiracı kiraları gerilerken TÜFE'deki kira kalemi hâlâ %38,6 (Kasım). Fark, eski sözleşmelerin güncellenmesinden geliyor (PR #5'teki notla aynı sonuç). Kira yardımının etkisi bu geçiş döneminde ayrıca dikkatle ölçülmeli.

### 6.4 Eğitim: gençler AB düzeyine yetişti, yetişkinler ve erken terk geride

| Gösterge (2025) | Türkiye | AB-27 | Türkiye 2014 |
|---|---|---|---|
| Yükseköğretim mezunu, 25–34 yaş | %44,8 | %44,8 | %23,8 |
| Yükseköğretim mezunu, kadın, 25–34 | %48,5 | %50,5 | %22,5 |
| En fazla ortaokul, 25–64 yaş | %50,7 | %18,8 | %67,4 |
| Eğitimi erken terk (18–24) | %17,9 | %9,1 | %38,3 |

*Kaynak: Eurostat `edat_lfse_03`, `edat_lfse_14` (TR verisi TÜİK, HİA).*

- **Genç kuşak AB'ye yetişti:** 25–34 yaşta yükseköğretim mezunu oranı 2014'te AB'nin üçte ikisiydi; 2025'te AB ile aynı (%44,8).
- **Yetişkinler hâlâ geride:** 25–64 yaşta nüfusun yarısı en fazla ortaokul mezunu (AB %18,8).
- **Erken terk yarıya indi ama AB'nin iki katı.**

**Raporla bağlantı:**
- Bu tablo, raporun genç NEET bulgusuyla (genç kadınlarda %30,9) birlikte okunmalı. Diplomalı genç kadın oranı AB düzeyine yaklaşırken iş piyasasına geçiş zayıf. Sorun eğitime erişimden çok eğitimden işe geçişte.
- Bu, Tekir'in bakım ve kayıtlı iş önerisini destekleyen bir bulgu.
- Kamu eğitim harcamasındaki düşüş (Bölüm 5.4) ise yetişkin becerilerinin ve kalitenin iyileşmesini yavaşlatabilir.

### 6.5 Asgari ücret: avroda Bulgaristan düzeyinde, satın alma gücünde altında

| Brüt asgari ücret | Türkiye | Bulgaristan | Romanya | Polonya | Macaristan |
|---|---|---|---|---|---|
| Avro, Temmuz 2026 | 621 | 620 | 825 | 1.119 | 906 |
| SAGP, son veri | 973 (2025) | 993 (2026) | 1.317 (2026) | 1.547 (2026) | 1.048 (2026) |

*Kaynak: Eurostat `earn_mw_cur`. Türkiye'nin 2026 SAGP değeri henüz yayımlanmadı.*

- Avro cinsinden asgari ücret 2018'deki 446 avrodan 621 avroya çıktı. Bunda TL'nin reel değer kazancının da payı var.
- Satın alma gücüyle Türkiye, karşılaştırılan AB ülkelerinin hepsinin altında kalıyor.

**Raporla bağlantı:** Rapor (Bölüm 6.4), 2026 asgari ücret artışının (%27) yıl sonu enflasyon tahmininin (%29,5) altında kaldığını gösteriyordu. Avro değerindeki artış, reel kurun yükselmesinden de geliyor; çalışanın yurt içi satın alma gücünü aynı ölçüde artırmıyor.

### 6.6 Enerji ve sağlık

- **Enerji ithalat bağımlılığı (2024):**
  - doğal gaz %94,7, petrol %91,9, kömür %61,2
  - toplam %68,1 (AB %56,7)
- Doğal gaz ve petrolde neredeyse tamamen ithalata bağlı olmak, savaşın fiyat şokunun neden doğrudan enflasyona ve cari açığa geçtiğini açıklıyor (rapor Bölüm 1 ve 7).
- **Yaşam beklentisi:** 2024'te 79,0 yıl (AB 81,5). 2023'te deprem yılında 77,3'e düşmüştü; bir yılda toparlandı.

### 6.7 AB ile ticaret (AB kayıtları, Ocak–Eylül)

- AB'nin Türkiye'den ithalatı 2025'te 77,8 milyar avroydu, 2026'da 76,6 milyar avro (**−%1,6**). Türkiye'ye ihracatı 85,4'ten 82,3 milyar avroya indi (**−%3,6**).
- Makine ve taşıt araçlarında AB'nin Türkiye'den ithalatı hafif arttı (+%1,3). Enerji ürünlerinde iki yön değişti:
  - AB'nin Türkiye'den aldığı enerji ürünleri %45 azaldı,
  - AB'nin Türkiye'ye sattığı enerji ürünleri %62 arttı.

  Bu, savaş döneminde rafine ürün akışının yön değiştirdiğine işaret ediyor olabilir; ürün düzeyinde sınanmadı.
- Bunlar AB'nin ayna kayıtları. Türkiye'nin kendi kayıtlarıyla (Ticaret Bakanlığı) birebir eşleşmez; navlun, sigorta ve sınıflama farkları var.

### 6.8 Kısa sonuç

İkinci tur veri, raporun "sıkı para politikası talebi frenliyor" bulgusunun bilanço tarafını gösteriyor:
- kredi eğiliminin 23 puan altında,
- borç servisi gelirin %27'si,
- reel konut fiyatları tepeden %20 aşağıda,
- TL reel olarak 2018 öncesi düzeyinde.

Dezenflasyonun maliyeti ihracat rekabetinde ve kredi erişiminde birikiyor. Eğitim verisi ise kadın istihdamındaki açığın eğitimden değil, okuldan işe geçişten kaynaklandığını gösteriyor.

## Sınırlar

- Bölgesel veriler NUTS2 düzeyinde; il düzeyinde değil. Antalya bölgesi Isparta ve Burdur'u da içeriyor.
- Eurostat'ın sanayi üretimi Eylül'de kalıyor; TÜİK'in Ekim bülteni (+%2,6) ana pakette (PR #5).
- Güven endeksleri AB uyumlu tanımla Avrupa Komisyonu tarafından yayımlanıyor; TÜİK ve TCMB'nin kendi endeksleriyle aynı ölçekte değil.
- Bu nottaki yorumlar veri okumasıdır; politika önerisi değildir. Öneriler Tekir'in notunda.
