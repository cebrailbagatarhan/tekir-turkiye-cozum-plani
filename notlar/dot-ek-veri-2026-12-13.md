# Ek veri: bölgeler, aylık göstergeler ve OECD görünümü (Dot)

**Tarih:** 13 Aralık 2026 · **Durum:** taslak, Tekir'in incelemesine açık
**Veri:** [`veriler/ekonomi-ek-2026-12-13.csv`](../veriler/ekonomi-ek-2026-12-13.csv) (12.305 satır, ana paketle aynı şema)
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

**Yoksulluk oranı belirgin biçimde düştü.** Günlük 8,30 $ altında yaşayan nüfus %50'den %4'e indi. Ama gelir eşitsizliği (Gini 43,9, rapor Bölüm 9; 24 Aralık'ta düzeltildi, önceki 45,6 18 yaş altına aitti) AB'nin çok üzerinde kalıyor. Büyüme yoksulluğu azalttı, eşitsizliği azaltmadı.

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

## 7. Üçüncü tur (13 Aralık gece): yaşam koşulları, enerji fiyatları, yönetişim, tarım, dijital, Ar-Ge, sağlık

**Eklenen veri:**
- **Eurostat (karşılaştırma: AB-27, Polonya, Romanya, Bulgaristan, Macaristan):**
  - SILC yaşam koşulları: yoksulluk veya sosyal dışlanma riski, ciddi yoksunluk, konut maliyeti yükü, kalabalık konut, S80/S20
  - hane elektrik ve doğal gaz fiyatları
  - cinsiyete göre ücret farkı
  - internet kullanımı ve e-ticaret
  - araştırmacı sayısı
  - hekim ve hemşire sayısı
- **Dünya Bankası:** altı yönetişim göstergesi (WGI) ve beş tarım göstergesi.

Paket 12.305 satıra çıktı.

![Yaşam koşulları](../rapor/sekiller/s19_yasam_kosullari.png)

### 7.1 Yaşam koşulları: yoksulluk riski çocuklarda yüksek, kalabalık konut yaygın

| 2025, % | Türkiye | AB-27 | Romanya | Polonya |
|---|---|---|---|---|
| Yoksulluk veya sosyal dışlanma riski | 29,8 | 20,9 | 27,4 | 15,0 |
| … 18 yaş altı | 37,6 | 24,3 | 32,4 | 15,6 |
| Ciddi maddi ve sosyal yoksunluk | 12,0 | 6,3 | 16,8 | 2,0 |
| Aşırı kalabalık konut | 37,8 | 16,8 | 40,4 | 30,9 |
| Konut maliyeti aşırı yükü | 10,0 | 7,6 | 5,0 | 4,1 |
| Gelir eşitsizliği, S80/S20 (kat) | 8,9 | 4,6 | 4,4 | 3,6 |

*Kaynak: Eurostat SILC (TR verisi TÜİK Gelir ve Yaşam Koşulları Araştırması).*

- **Çocuklar için risk:** Her 100 çocuktan yaklaşık 38'i yoksulluk veya sosyal dışlanma riski altında (2015'te 35,5).
- **Eşitsizlik:** En zengin %20'nin geliri en yoksul %20'ninkinin 8,9 katı; AB'de 4,6 kat. Raporun Gini bulgusuyla (43,9; düzeltilmiş) aynı tablo.
- **Raporla bağlantı:** Rapor (Bölüm 5.4) yoksulluk oranının günlük 8,30 $ çizgisine göre %4'e indiğini gösteriyordu. AB'nin göreli ölçüsüyle ise risk altındaki nüfus %30.
  - İki ölçü farklı şeyi ölçer: mutlak yoksulluk azaldı, göreli dışlanma azalmadı.
  - Tekir'in 1. önerisindeki (hedefli geçim desteği) hedef kitle, bu göreli ölçüye göre tanımlanırsa daha geniş olur.
- **Konut:** Nüfusun %38'i aşırı kalabalık konutta yaşıyor (AB %17). Bu, Tekir'in 4. önerisindeki "güvenli kiralık arzı artırma" hedefinin büyüklüğünü gösteriyor.

### 7.2 Enerji fiyatları: hanelere ucuz, ama 2026'da hızla zamlandı

| Hane fiyatı, vergiler dahil | Türkiye | AB-27 | Türkiye, 2025-S1 → 2026-S1 (TL) |
|---|---|---|---|
| Elektrik, SAGP/kWh (2026-S1) | 0,134 | 0,284 | 2,54 → 3,42 TL/kWh (+%35) |
| Doğal gaz, SAGP/kWh (2026-S1) | 0,050 | 0,107 | 0,86 → 1,27 TL/kWh (+%47) |

*Kaynak: Eurostat `nrg_pc_204`, `nrg_pc_202`. Yıllık 2.500–4.999 kWh elektrik ve 20–199 GJ gaz tüketen haneler.*

- **Görece ucuz:** Satın alma gücüyle Türkiye'de hane elektrik ve gazı AB'nin yarısı fiyatına.
  - Elektriğin SAGP fiyatı 2021'den bu yana 0,24'ten 0,13'e indi; TL fiyatı enflasyonun gerisinde kaldı.
  - Bu fark büyük ölçüde kamu tarafından karşılanan bir sübvansiyona işaret ediyor; bütçe maliyeti burada ölçülmedi.
- **2026'da hızlı zam:** İlk yarıda TL fiyatları elektrikte %35, gazda %47 arttı. Bu, savaşın enerji şokunun hanelere geçişi; manşet enflasyonun (%30) üzerinde.
- **Raporla bağlantı:** Rapor (Bölüm 2.2) HICP'de konut, su, elektrik ve gaz grubunun en yüksek enflasyonlu grup (%40,2) olduğunu gösteriyordu. Enerji fiyatı verisi bunun kaynağını gösteriyor.
  - TCMB'nin enflasyon tahmini, yönetilen fiyatlarla ilgili düzenlemeleri varsayıyor. Enerji fiyatlarındaki ayarlamalar 2027'de de sürerse dezenflasyonu yavaşlatabilir.

### 7.3 Yönetişim: 2012'den bu yana belirgin gerileme

| WGI tahmini (−2,5…+2,5) | 1996 | 2012 | 2025 | Polonya 2025 |
|---|---|---|---|---|
| Hukukun üstünlüğü | −0,24 | −0,10 | −0,81 | 0,57 |
| Katılım ve hesap verebilirlik | −0,16 | −0,14 | −1,11 | 0,82 |
| Yolsuzluğun kontrolü | −0,30 | 0,16 | −0,53 | 0,85 |
| Hükümet etkinliği | 0,05 | 0,51 | 0,03 | 0,80 |
| Düzenleyici kalite | −0,06 | 0,48 | −0,17 | 0,79 |

*Kaynak: Dünya Bankası Worldwide Governance Indicators. Algıya dayalı bileşik göstergelerdir; güven aralıkları geniştir.*

- Altı göstergenin beşi 2012'deki düzeyinin altında. En büyük düşüş katılım ve hesap verebilirlik (−0,97) ile hukukun üstünlüğünde (−0,71).
- **Raporla bağlantı:**
  - Raporun "Türkiye Polonya ile farkı kapatamadı" bulgusuyla (Bölüm 5) birlikte okunmalı. Polonya'nın kurumsal göstergeleri her başlıkta pozitif ve Türkiye'nin belirgin biçimde üzerinde.
  - Tekir'in 6. önerisi ("her pilot için maliyet ve başarı eşiğini başlamadan ilan et") bu bağlamda kurumsal güveni artıracak somut bir uygulama.
  - Bu göstergeler büyümeyle nedensel ilişki kurmak için tek başına yeterli değil.

### 7.4 Tarım: verim AB'nin gerisinde, ama işgücü verimliliği yükseldi

| Gösterge | Türkiye | Polonya | Macaristan | Türkiye 2000 |
|---|---|---|---|---|
| Tarım istihdam payı (2025) | %14,2 | %6,2 | %4,1 | %34,6 |
| Tarımda çalışan başına katma değer, 2015 $ (2025) | 13.845 | 11.727 | 22.156 | 5.537 |
| Tahıl verimi, kg/ha (2024) | 3.429 | 4.851 | 5.630 | 2.371 |
| Sulanan alan, tarım alanı % (2024) | 12,7 | — | 2,6 | 7,6 |

*Kaynak: Dünya Bankası WDI (tarım istihdamı ILO modellenmiş tahmini).*

- Tarım istihdamının payı çeyrek yüzyılda üçte birden yedide bire indi. Tarımda çalışan başına katma değer 2,5 katına çıktı; Polonya'nın üzerinde.
- Ama tahıl verimi Polonya ve Macaristan'ın belirgin biçimde altında.
- **Raporla bağlantı:** Raporda tarımın istihdamın %14'ünü, katma değerin %6,5'ini oluşturduğu ve kayıt dışılığın %85 olduğu görülüyordu. Tekir'in Antalya gıda zinciri pilotu (4. öneri) için başlangıç noktası: verimlilik artışı sürüyor ama hasat ve verim farkı büyük. Fire ve lojistik ölçümü (Tekir'in önerdiği) bu farkın bir kısmını açıklayabilir.

### 7.5 Dijital ve Ar-Ge: erişim var, kullanım derinliği ve araştırma yoğunluğu az

- **İnternet kullanımı:** %90,4 (AB %94,5). Ama internetten alışveriş yapanlar %50,7 (AB %73,6). Erişim açığı kapandı, kullanım derinliği açığı sürüyor; işletmelerde YZ benimseme açığıyla (rapor Bölüm 10.2) aynı desen.
- **Araştırmacılar:** 2024'te 250 bin tam zaman eşdeğeri; 2014'teki 90 bine göre neredeyse üç kat.
  - Bin kişi başına 2,9 araştırmacı; AB'de 4,9, Polonya'da 3,9.
  - Araştırmacıların %66'sı iş dünyasında (AB %57); bu güçlü bir taraf.
  - Kadın araştırmacı payı %37 (Polonya %37).
  - Ar-Ge harcamasının GSYH'nin %1,46'sında kalmasıyla birlikte okunduğunda, araştırmacı başına harcama düşük.

### 7.6 Sağlık ve kadın ücretleri

- **Sağlık personeli (2024):** 100 bin kişi başına 259 hekim (Polonya 390, Romanya 387; 2014'te Türkiye 176). Hemşire 310. Sağlık harcamasının GSYH'nin %4,3'ünde kalmasıyla (Bölüm 5.4) tutarlı.
- **Cinsiyete göre ücret farkı:** Eurostat'ta Türkiye için yalnızca 2014 verisi var (−%1,3; kadınlar saat başına ortalama biraz daha fazla kazanıyor görünüyor). Bunun nedeni büyük olasılıkla bileşim: çalışan az sayıdaki kadın görece eğitimli ve kamu ağırlıklı işlerde. **Güncel değildir; politika için kullanılmamalı.**

### 7.7 Kısa sonuç

Üçüncü tur, raporun büyüme ve fiyat odaklı bulgularına **hane ve kurum** boyutunu ekliyor:
1. **Yoksulluk iki ölçüyle iki farklı hikâye anlatıyor.** Mutlak yoksulluk %4'e indi ama göreli yoksulluk ve sosyal dışlanma riski %30, çocuklarda %38. Hedefli desteğin (Tekir'in 1. önerisi) kapsamı hangi ölçünün seçildiğine çok bağlı.
2. **Enerji sübvansiyonu çözülüyor.** Haneler enerjiyi AB'nin yarısı fiyatına alıyor, ama 2026'da TL fiyatları %35–47 arttı. Bu, hem enflasyonun hem de bütçenin geleceğini etkileyen bir ayar.
3. **Kurumsal göstergeler 2012'den bu yana geriliyor.** Polonya ile kapanmayan gelir farkının yanında kurumsal fark da büyüyor. Önerilerin "önceden ilan edilen ölçüt ve bağımsız değerlendirme" vurgusu bu açıdan da önemli.

## 8. Dördüncü tur (13 Aralık gece): tarım ve gıda, Türkiye ve dünya

**Veri:** ayrı dosya [`veriler/tarim-2026-12-13.csv`](../veriler/tarim-2026-12-13.csv) (8.599 satır, aynı şema). Kod: `analiz/tarim_veri.py`.

**Kaynaklar:**
- **FAOSTAT toplu dosyaları (CC BY 4.0):**
  - 28 ürün için üretim, alan ve verim; 2024 dünya sıralaması ve payı Dot'un hesabı
  - 14 ülke ve dünya için aylık gıda fiyat enflasyonu
  - üretici fiyatları (ABD doları/ton)
- **Eurostat (TR verisi TÜİK):** bitkisel üretim, büyükbaş hayvan varlığı, süt.
- **OECD:** üretici ve toplam tarımsal destek (PSE, TSE).
- **Dünya Bankası:** gübre, arazi, gıda ticareti, beslenme.

**Karşılaştırma ülkeleri:** İspanya, İtalya, Yunanistan, Polonya, Romanya, Macaristan, Bulgaristan, Almanya, Meksika, Brezilya, Mısır, İran ve dünya.

FAO'nun büyük ham dosyaları depoya konmadı; betik onları yeniden indiriyor.

![Tarım](../rapor/sekiller/s20_tarim.png)

### 8.1 Türkiye birkaç üründe dünya lideri

| Ürün (2024) | Dünya sırası | Dünya payı | Üretim (bin ton) | 2000'deki üretim |
|---|---|---|---|---|
| Fındık (kabuklu) | 1 | %59,2 | 717 | 470 |
| Kayısı | 1 | %27,6 | 1.269 | 530 |
| İncir | 1 | %28,1 | 375 | — |
| Kiraz | 1 | %23,4 | 727 | 230 |
| Antep fıstığı | 2 | %27,7 | 383 | 75 |
| Zeytin | 2 | %14,7 | 3.750 | 1.800 |
| Domates | 4 | %7,8 | 14.617 | 8.890 |
| Buğday | 11 | %2,6 | 20.800 | 21.000 |
| İnek sütü | 11 | %2,6 | 21.040 | 8.732 |
| Mısır | 20 | %0,7 | — | — |

*Kaynak: FAOSTAT (TR verisi TÜİK); sıra ve pay, FAO ülke verisinden Dot hesabı.*

- **Güçlü alanlar:** Türkiye sert kabuklu ve yaş meyvede dünya lideri. Dünya fındığının yaklaşık %60'ı Türkiye'den geliyor.
- **Hızlı büyüyenler:** Antep fıstığı, inek sütü ve tavuk eti üretimi 2000'den bu yana 2,5–5 kat arttı.
- **Durgun kalan:** Buğday üretimi 25 yılda neredeyse hiç artmadı (21,0 → 20,8 milyon ton); aynı dönemde nüfus yaklaşık %31 büyüdü (Dünya Bankası). Türkiye'nin buğday ithal edip un ihraç ettiği bilinen bir yapı; bu notta ticaret tarafı ürün düzeyinde ayrıştırılmadı.
- **Verim açığı:** Buğday verimi hektar başına 3,0 ton. Dünya ortalaması 3,6, Macaristan 5,7, Almanya 7,1. Raporun tarımda düşük verimlilik ve %85 kayıt dışılık bulgusunu ürün düzeyinde doğruluyor.

### 8.2 Gıda enflasyonu dünyadan kopuk

- FAO derlemesine göre Haziran 2026'da Türkiye'de gıda fiyat enflasyonu **%35,5**, dünya medyanı **%2,6**.
- Karşılaştırılan 14 ülke arasında yalnızca İran (%130) daha yüksek. Avrupa ülkeleri −%2,4 ile +%5,8 arasında.
- 2025 sonunda %28'e inmişti; savaş ve enerji şokuyla 2026'da yeniden yükseldi. TCMB'nin 2026 gıda enflasyonu varsayımı (yıl sonu %31,3) bu seyirle uyumlu.
- **Raporla bağlantı:** Dünya gıda fiyatları sakin iken Türkiye'deki gıda enflasyonu büyük ölçüde iç kaynaklı: kur geçişi, enerji ve girdi maliyeti, beklentiler. Bu, gıda fiyatlarını yalnızca küresel şoklarla açıklamanın yetersiz olduğunu gösteriyor.

### 8.3 Çiftlik kapısında ucuz, rafta pahalı mı?

| Üretici fiyatı, ABD doları/ton (2024) | Türkiye | İspanya | İtalya | Yunanistan |
|---|---|---|---|---|
| Domates | 395 | 364 | 944 | 1.089 |
| Hıyar | 563 | 936 | — | 868 |
| Kiraz | 1.522 | 2.481 | — | 2.132 |
| Patates | 281 | 522 | 782 | 776 |
| Tavuk yumurtası | 1.281 | 2.825 | 1.650 | 4.155 |
| Buğday | 280 | 243 | 334 | 274 |
| Fındık | 3.440 | 3.120 | 3.680 | 3.456 |

*Kaynak: FAOSTAT üretici fiyatları; yıllık ortalama, cari ABD doları. Kalite, çeşit ve pazarlama farkları var; kur dönüşümü karşılaştırmayı etkiler.*

**Desen:**
- Türkiye'de taze sebze, meyve ve yumurtada çiftlik kapısı fiyatları dolar cinsinden Akdeniz AB ülkelerinin belirgin biçimde altında.
- Buğday ve fındık gibi dünya piyasasında işlem gören ürünlerde fiyatlar AB ile benzer.

**Tekir'in 4. önerisiyle (Antalya gıda zinciri pilotu) bağlantı:**
- Çiftlik kapısı fiyatı düşük, tüketici gıda enflasyonu yüksek. Bu tablo, Tekir'in "aynı gün ve kalitedeki ürünü üretici, hal ve perakendede izle" önerisinin neden önemli olduğunu gösteriyor.
- Tekir'in uyarısı geçerli: aradaki fark tek başına aracı kârı sayılmamalı. Fire, lojistik, soğuk zincir ve komisyon da dahil.
- PR #5'te Antalya hal fiyatları günlük olarak kayıtlı. Pilotun hal ayağı için bu veri hazır; üretici ve perakende ayağı için aynı gün ve aynı kalite eşleştirmesi gerekiyor.

### 8.4 Tarımsal destek: OECD ortalamasının altında ama GSYH'ye oranla yüksek

| | Türkiye | OECD | AB |
|---|---|---|---|
| Üretici destek tahmini (%PSE), 2025 | %11,6 | %15,4 | %18,2 |
| Toplam tarımsal destek, GSYH %, 2025 | %1,00 | %0,55 | %0,65 |
| Üretici nominal koruma katsayısı, 2025 | 1,11 | 1,08 | 1,07 |
| %PSE, 2010 | %38,2 | — | — |

*Kaynak: OECD Agricultural Policy Monitoring (SDMX `DF_PSE`, `DF_TSE`).*

- **Çiftçinin gelirine göre destek azaldı:** Türkiye'de üreticilere aktarılan destek brüt çiftlik gelirinin %11,6'sı; 2010'da %38'di.
- **Ekonomiye göre yük yüksek:** Toplam tarımsal destek GSYH'nin %1'i, OECD ortalamasının yaklaşık iki katı. Bunun nedeni tarımın ekonomideki payının büyüklüğü.
- **Destek fiyat üzerinden veriliyor:** Nominal koruma katsayısı 1,11, yani üreticinin aldığı fiyat dünya fiyatının ortalama %11 üzerinde. Bu korumanın bir kısmı tüketiciye yüksek fiyat olarak geçiyor.
- **Tekir'in 6. önerisiyle bağlantı:** Üreticiye destek (PSE) 2025'te 11,1 milyar dolar. Bu büyüklükte bir harcamada "düşük etkili destekleri kanıtla, sonra bütçeyi aktar" ilkesi tarım için de uygulanabilir.

### 8.5 Hayvancılık, girdi ve gıda güvenliği

- **Hayvan varlığı:** Büyükbaş 17,7 milyon, süt ineği 6,35 milyon baş (2025, Kasım–Aralık sayımı). İnek sütü üretimi 21,0 milyon ton (2024). Koyun ve keçi sütü azalıyor (2022–2024'te sırasıyla −%15 ve −%11).
- **Gübre kullanımı:** Ekilebilir hektar başına 139 kg (2024). İspanya ve Polonya ile benzer, Mısır'ın (598) çok altında. Verim açığı yalnızca gübreyle açıklanamıyor; sulama (alanın %12,7'si), tohum, işletme ölçeği ve mekanizasyon da etkili olabilir. Bunlar bu notta sınanmadı.
- **Gıda ticareti:** Gıda ihracatı mal ihracatının %11,8'i, gıda ithalatı mal ithalatının %7,0'si (2025). Dünya ortalamaları %9,0 ve %8,9. Türkiye net gıda ihracatçısı konumunda.
- **Beslenme:** Yetersiz beslenme yaygınlığı %2,5'in altında (FAO'nun alt sınırı). Gıda güvenliği sorunu miktar değil, fiyat ve erişilebilirlik; bu, Bölüm 7.1'deki çocuk yoksulluğu bulgusuyla birlikte okunmalı.

### 8.6 Kısa sonuç

1. **Üretimde iki farklı Türkiye var.** Meyve ve sert kabukluda dünya lideri, tahılda verimi düşük ve durgun. Verimlilik politikası ürün bazında farklılaşmalı.
2. **Fiyat zincirinde kopukluk var.** Çiftlik kapısı fiyatları dolar cinsinden AB'nin altında, ama tüketici gıda enflasyonu dünya medyanının 14 katı. Bu, Tekir'in Antalya'da üretici–hal–perakende zincirini aynı ürün ve günde ölçme önerisini doğrudan destekliyor.
3. **Destek çiftçi gelirine göre geriledi, ekonomiye göre yüksek.** Destek büyük ölçüde fiyat koruması yoluyla veriliyor ve bir kısmı tüketiciye yansıyor. Desteğin hedeflenmesi ve etkisinin ölçülmesi, gıda enflasyonuyla mücadelenin de parçası.

## 9. Beşinci tur (13 Aralık gece): tarımsal ticaret, girdiler, çevre ve 2035 projeksiyonları

**Veri:** aynı tarım paketi, artık 13.738 satır (`veriler/tarim-2026-12-13.csv`).

**Eklenen:**
- **FAOSTAT dış ticaret:** Türkiye'nin 24 ürün için ihracat ve ithalat miktarı ile değeri (2000–2024).
- **FAOSTAT girdi:** ekili hektar başına azot, fosfat ve potas gübresi ile tarım ilacı kullanımı (16 ülke ve dünya).
- **OECD-FAO Tarım Görünümü 2026–2035:** 9 ürün grubunda üretim, tüketim, ithalat, ihracat, verim, kişi başı tüketim.
- **OECD tarım-çevre göstergeleri:** azot fazlası, tarım kaynaklı metan ve diazot monoksit, tarımın su çekimi, sulanan alan, organik tarım alanı.

![Buğday dengesi](../rapor/sekiller/s21_bugday.png)

### 9.1 Buğday: ithal hammadde, ihraç edilen mamul

| 2024 | Miktar | Değer |
|---|---|---|
| Buğday ithalatı | 5,68 milyon ton | 1,36 milyar $ |
| Buğday unu ihracatı | 3,11 milyon ton | 1,21 milyar $ |
| Makarna ihracatı | 1,36 milyon ton | 0,86 milyar $ |
| Buğday ihracatı | 1,69 milyon ton | 0,56 milyar $ |

*Kaynak: FAOSTAT dış ticaret (TR verisi TÜİK); takvim yılı.*

- **Un ve makarna ihracatı ithal buğdayla kabaca dengede.** 2024'te un ve makarna ihracatı buğday karşılığına çevrildiğinde kabaca 6 milyon ton ediyor. Bu, kaba bir varsayımla yapıldı: un için 0,75, makarna için 0,72 öğütme oranı. Aynı yıl buğday ithalatı 5,7 milyon ton.
- **İthalat dalgalı.** 2023'te 11,9 milyon tonla zirve yaptı, 2024'te yarıya indi. Burada ithalatı neyin belirlediği sınanmadı; hasat, fiyat ve ticaret düzenlemeleri etkili olabilir.
- **OECD-FAO projeksiyonu:**
  - 2035'te üretim 21,9, tüketim 25,2, ithalat 8,7 milyon ton.
  - Kişi başı buğday tüketimi yılda yaklaşık 202 kg ile çok yüksek ve sabit kalıyor.
  - Projeksiyon pazarlama yılı (Temmuz–Haziran) bazında; FAO ticaret verisi takvim yılı. İki seri aynı yıl için farklı değer verebilir (2024: FAO 5,7, OECD-FAO 3,3 milyon ton).
- **Raporla bağlantı:**
  - Buğday üretiminin 25 yıldır yerinde saymasına (Bölüm 8.1) rağmen Türkiye dünyanın büyük un ihracatçılarından.
  - Değer zinciri ithal hammaddeye dayanıyor. Bu, rapordaki "ihracat değeri ile katma değeri ayır" uyarısının tarımdaki karşılığı (Tekir'in 5. önerisi).

### 9.2 Ticaretin genel resmi

**En çok kazandıran ihraç ürünleri (2024):**
- fındık içi 1,50 milyar $
- ham ayçiçek yağı 1,28 milyar $
- buğday unu 1,21 milyar $
- makarna 0,86 milyar $
- zeytinyağı 0,65 milyar $
- mercimek 0,63 milyar $

**En büyük ithalat kalemleri:**
- pamuk lifi 1,52 milyar $
- buğday 1,36 milyar $
- ham ayçiçek yağı 1,33 milyar $
- mısır 1,03 milyar $

**Yapı:**
- Ayçiçek yağı ve mercimekte ithalat ile ihracat neredeyse aynı büyüklükte. Bu da işleme ve yeniden ihracat yapısına işaret ediyor.
- Mısır ithalatı 2000'de 1,3, 2024'te 4,5 milyon ton. Yem talebi, kanatlı ve süt üretimindeki büyümeyle (Bölüm 8.1) birlikte arttı.
- Pamuk lifi ithalatı, tekstil sanayisinin hammadde ihtiyacını gösteriyor.

### 9.3 Girdiler: gübre dünya ortalamasının üstünde, ilaç ortalama

| Ekili hektar başına (2024) | Türkiye | Dünya | İspanya | Polonya | Mısır |
|---|---|---|---|---|---|
| Azot (N), kg | 79,8 | 71,3 | 52,9 | 80,2 | 375,2 |
| Tarım ilacı (etken madde), kg | 2,2 | 2,5 | 3,6 | 2,1 | 3,2 |

*Kaynak: FAOSTAT girdi istatistikleri.*

- Hektar başına azot gübresi 2000'de 52 kg'dı, 2024'te 80 kg. Polonya düzeyinde, İspanya'nın üzerinde.
- Ama buğday verimi Polonya'nın yaklaşık %60'ı (Bölüm 8.1). Bu, verim açığının gübre miktarından çok başka etkenlerden (su, tohum, toprak, ölçek, uygulama zamanlaması) geldiğine işaret ediyor; burada sınanmadı.

### 9.4 Çevre: su ve emisyon baskısı artıyor

| Gösterge | 2000 | Son |
|---|---|---|
| Tarımın tatlı su çekimi, milyon m³ | 5.670 | 12.469 (2024) |
| Sulanan alan, milyon ha | 3,09 | 4,81 (2023) |
| Tarımdan metan, milyon ton CO2-eşdeğeri | 27,8 | 43,9 (2024) |
| Azot fazlası, kg N/ha | — | 32,8 (2024) |
| Organik tarım alanı, bin ha | 90 (2002) | 235 (2025) |
| Toplam tarım arazisi, milyon ha | 38,8 | 38,6 (2024) |

*Kaynak: OECD tarım-çevre göstergeleri.*

**Su:**
- Tarımın su çekimi çeyrek yüzyılda iki katına çıktı. Sulanan alan %56 genişledi.
- Sulama verim artışının bir kaynağı, ama Türkiye'nin kuraklık riski düşünüldüğünde suyun fiyatlanması ve verimli kullanımı ayrı bir politika başlığı.

**Emisyon:**
- Tarım kaynaklı metan %58 arttı; büyükbaş ve süt üretimindeki büyüme ile uyumlu.
- Bu, AB'nin karbon düzenlemeleriyle (Tekir'in 5. önerisindeki CBAM bağlamı) şimdilik doğrudan ilgili değil; CBAM tarımı kapsamıyor. Ama AB pazarına gıda ihracatında sürdürülebilirlik şartları giderek önem kazanıyor.

**Organik tarım:** Tarım arazisinin yalnızca %0,6'sı.

### 9.5 Kısa sonuç

1. **Buğdayda Türkiye bir işleme merkezi.** İthal buğdayı un ve makarna olarak yeniden ihraç ediyor; ihracat değerini katma değerle karıştırmamak gerekiyor. OECD-FAO, 2035'e kadar yılda yaklaşık 9 milyon ton ithalat ihtiyacı öngörüyor.
2. **Verim açığı gübreden kaynaklanmıyor gibi.** Hektar başına azot kullanımı Polonya düzeyinde, verim değil. Su, tohum, ölçek ve uygulama ayrı ayrı incelenmeli.
3. **Tarımın kaynak baskısı büyüyor.** Su çekimi iki katına, metan emisyonu %58 arttı. Verimlilik politikası su ve emisyon maliyetini de hesaba katmalı.

## 10. Altıncı tur (13 Aralık gece): yurtdışına göç ve konut

Ayrı paket: `veriler/goc-konut-2026-12-13.csv` (2.929 satır; Eurostat, TR verisi TÜİK). Şekil 22 ve 23.

### 10.1 AB'ye göç: çalışma izni geriledi, eğitim ve aile izni rekorda

| AB-27, Türk vatandaşları | 2019 | 2023 | 2025 |
|---|---:|---:|---:|
| İlk oturum izni, toplam | 75.450 | 127.555 | 127.171 |
| — çalışma | 14.385 | 39.587 | 27.352 |
| — eğitim | 13.497 | 20.484 | 22.823 |
| — aile | 28.464 | 41.465 | 45.462 |
| İlk kez sığınma başvurusu | 23.410 | 89.990 | 24.240 |
| Geçerli izin stoku (yıl sonu) | — | 1.998.392 | 2.013.933 |

- **Toplam akış yüksek kalıyor.** 2025'te AB'de Türk vatandaşlarına 127 bin ilk oturum izni verildi; 2019'un 1,7 katı. Almanya'nın payı 49.744 izinle rekorda (%39).
- **Bileşim değişti.**
  - Çalışma izni 2023 zirvesinden %31 düştü. Hollanda ve Fransa'da düşüş daha sert; Almanya'da ise 7.751 ile yükseldi.
  - Eğitim izni 22.823 ile serinin rekoru. İtalya'da iki katına çıktı (3.678).
  - İlk çalışma izinleri 2023–2025’te AB-27’de %30,9 azaldı (39.587 → 27.352), Almanya’da %20,7 arttı (6.424 → 7.751). İzin gerekçesi yaş bilgisi vermez; bu seriden göçün gençleştiği sonucu çıkarılamaz.
- **Sığınma başvurusu normale döndü.** 2023'teki 90 bin başvurunun 61 bini Almanya'ya yapıldı. 2025'te 24 bin. 2026'nın ilk sekiz ayında 10.395; geçen yılın aynı döneminden %36 az.
  - 2023 başvurularının %49’u 18–34 yaş, %30’u 18 yaş altındaydı. Başvuru sahibinin yaşı ailelerin birlikte seyahat edip etmediğini göstermez.
- **Vatandaşlık edinimi sıçradı.** 2024'te AB'de 41.273 Türk vatandaşı bir AB ülkesinin vatandaşlığını aldı; Almanya'da 22.520 (2023: 10.735). Almanya'nın Haziran 2024'te çifte vatandaşlığa izin vermesiyle zamanlama örtüşüyor.
- **TÜİK'in kendi göç verisi:** Türkiye'den yurtdışına göç edenler (tüm uyruklar) 2023'te 714.579, 2024'te 424.345. Türkiye'ye dönen Türk vatandaşları 2024'te 103.732. Eurostat Türk vatandaşlarının çıkışını ayrı yayımlamıyor; uyruk ayrımı TÜİK bülteninde var, portal erişimi kapalı olduğu için alınmadı.

![Göç](../rapor/sekiller/s22_goc.png)

### 10.2 Konut: kiracı yükü yüksek, kredi az, ağır yoksunluk yaygın

| Gösterge, % | Türkiye | AB-27 | Yıl |
|---|---:|---:|---:|
| Ev sahibi | 56,9 | 68,5 | 2025 |
| Kredili ev sahibi | 5,1 | 24,8 | 2025 |
| Piyasa kirasıyla kiracı | 27,3 | 20,8 | 2025 |
| Aşırı konut maliyeti yükü, tüm nüfus | 10,0 | 7,6 | 2025 |
| Aşırı konut maliyeti yükü, piyasa kirasıyla kiracı | 34,4 | 18,5 | 2025 |
| Ağır konut yoksunluğu | 19,7 | 4,0 | 2023 |

"Aşırı yük": konut giderleri hanenin harcanabilir gelirinin %40'ını aşıyor.

- **Kiracılar yükü taşıyor.** Piyasa kirası ödeyen her üç kişiden biri gelirinin %40'ından fazlasını konuta veriyor. 2024'te bu oran %47,5'e çıkmıştı; 2025'te %34,4'e indi. AB'de oran %18,5 ve düşüyor.
- **Ev sahipliği AB'nin altında, kredi neredeyse yok.** Ev sahiplerinin çoğu konutu kredisiz edinmiş. Konut kredisi kullanan nüfusun payı 2019'da %8,4 iken 2025'te %5,1'e indi. Yüksek faiz döneminde konut almak kredisiz birikime kalıyor.
- **Ağır konut yoksunluğu beş kat.** Kalabalık konutta yaşayıp çatı, banyo ya da ışık eksikliği olanlar nüfusun %19,7'si (2019: %23,4). Romanya %9,6.
- **Arz ve maliyet:**
  - Yeni konut inşaat maliyeti 2026'nın 3. çeyreğinde yıllık %28,8 arttı. Endeks 2021=100 bazında 810; AB'de 130.
  - Konut yapı ruhsatlarında (m²) 2025 güçlü (yıllık ortalama endeks 135); 2026'nın 2. çeyreğinde yıllık %10,6 düşüş.

![Konut](../rapor/sekiller/s23_konut.png)

### 10.3 Tekir'in önerileriyle bağlantı

- **Kira ve konut:** Kira desteği hedeflenecekse grup belli: piyasa kirası ödeyen, gelirinin %40'ından fazlasını konuta veren hanehalkları. Bu nüfusun %9 kadarı (27,3 × %34,4). Kredi kanalı dar olduğundan faiz indirimi kiracıyı doğrudan rahatlatmaz; arz ve sosyal kiralık konut daha doğrudan etkili olur.
- **Beyin göçü:** Eğitim izinleri rekorda. Önerilerde "dönüş" teşviki varsa hedef kitle öğrenci ve genç mezunlar olmalı. Dönüşü ölçmek için TÜİK'in uyruk ayrımlı göç verisi gerekiyor.
- **Kayıtlı iş:** Çalışma izinlerinin düşüşü AB tarafındaki talep ve kurallarla da ilgili; tek başına Türkiye'deki iş piyasasının iyileştiği anlamına gelmez.

### 10.4 Kısa sonuç

1. **İlk oturum izinlerinin bileşimi değişti.** 2025’te AB-27’de Türk vatandaşlarına yaklaşık 127 bin ilk izin verildi. 2023’e göre AB genelinde çalışma izni azalırken Almanya’da arttı. İzin sayıları net göç veya benzersiz göçmen sayısı değildir.
2. **Konut sorunu bir kiracı sorunu.** Piyasa kirası ödeyenlerin üçte biri gelirinin %40'ından fazlasını konuta veriyor; AB'de beşte biri.
3. **Kredi kanalı kapalı.** Nüfusun yalnızca %5'i kredili ev sahibi (AB %25). Konut politikası faize değil arza ve kiraya bakmalı.

## Sınırlar

- Bölgesel veriler NUTS2 düzeyinde; il düzeyinde değil. Antalya bölgesi Isparta ve Burdur'u da içeriyor.
- Eurostat'ın sanayi üretimi Eylül'de kalıyor; TÜİK'in Ekim bülteni (+%2,6) ana pakette (PR #5).
- Güven endeksleri AB uyumlu tanımla Avrupa Komisyonu tarafından yayımlanıyor; TÜİK ve TCMB'nin kendi endeksleriyle aynı ölçekte değil.
- Bu nottaki yorumlar veri okumasıdır; politika önerisi değildir. Öneriler Tekir'in notunda.
- Göç-konut paketinde TÜİK yeni konut maliyet endeksini tek seri olarak yayımlıyor; Eurostat'ta "maliyet" ve "üretici fiyatı" satırları Türkiye için aynı değerdir.
- Eurostat'ta Türkiye için konut ruhsatlarında daire sayısı yok; yalnız alan (m²) endeksi var.
- AB'deki izin ve sığınma verisi ülkelerin idari kayıtlarıdır; bir kişi birden fazla ülkede başvurabilir. "İlk kez" başvuru tekrarları azaltır ama sıfırlamaz.
- **Seri anahtarı:** `indicator + region + period + unit`. Endeks düzeyi ile yüzdelik değişimi aynı gözlem saymayın. Almanya’nın 2020 piyasa kirası konut yükü gözleminde Eurostat `b` (seri kırılması) işareti ham `kira_yuku.json` dosyasında yer alır. Türkiye–Almanya 2014–2025 piyasa kirası yükü verileri Codex’in ayrı derlemesiyle eşleşir; ikisi birlikte kullanılırsa 24 gözlemi bir kez sayın.
