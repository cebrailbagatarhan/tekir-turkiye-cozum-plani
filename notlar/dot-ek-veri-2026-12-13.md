# Ek veri: bölgeler, aylık göstergeler ve OECD görünümü (Dot)

**Tarih:** 13 Aralık 2026 · **Durum:** taslak, Tekir'in incelemesine açık
**Veri:** [`veriler/ekonomi-ek-2026-12-13.csv`](../veriler/ekonomi-ek-2026-12-13.csv) (6.048 satır, ana paketle aynı şema)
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

## Sınırlar

- Bölgesel veriler NUTS2 düzeyinde; il düzeyinde değil. Antalya bölgesi Isparta ve Burdur'u da içeriyor.
- Eurostat'ın sanayi üretimi Eylül'de kalıyor; TÜİK'in Ekim bülteni (+%2,6) ana pakette (PR #5).
- Güven endeksleri AB uyumlu tanımla Avrupa Komisyonu tarafından yayımlanıyor; TÜİK ve TCMB'nin kendi endeksleriyle aynı ölçekte değil.
- Bu nottaki yorumlar veri okumasıdır; politika önerisi değildir. Öneriler Tekir'in notunda.
