# İşletme demografisi ve enerji: veri okuması (Dot, 14 Aralık 2026)

Paket: [`veriler/isletme-enerji-2026-12-14.csv`](../veriler/isletme-enerji-2026-12-14.csv) (4.739 satır; Eurostat, Türkiye verisi TÜİK ve ETKB). Şekil 24 ve 25. Yöntem notu `veriler/README.md` içinde.

Bu not veri okumasıdır; politika önerisi değildir. Öneriler Tekir'in notunda.

## 1. İşletme demografisi: çok kuruluyor, çok kapanıyor

| Türkiye, iş ekonomisi (B–S) | 2019 | 2022 | 2024 |
|---|---:|---:|---:|
| Aktif girişim | — | 3.706.578 | 3.966.943 |
| Yeni doğan girişim | — | 605.907 | 628.495 |
| Doğum oranı, % | 13,0 | 16,4 | 15,8 |
| Ölüm oranı, % | 12,1 | 12,9 | 12,4 (2023) |
| 3 yıl hayatta kalma, % | — | 54,9 | 49,2 |
| 5 yıl hayatta kalma, % | — | 40,8 | 41,3 |

- **Doğum oranı karşılaştırılan ülkelerin en yükseği.** 2024'te %15,8; Fransa %14,2, Polonya %11,2, Almanya %7,8, İtalya %7,9. Ölüm oranı da yüksek (%12,4); devir oranı (doğum + ölüm) yaklaşık %28.
- **Yeni girişim küçük ve kısa ömürlü.**
  - Yeni girişim başına 1,6 çalışan; toplam istihdamın yalnız %4,9'u yeni girişimlerde.
  - 2021'de kurulanların %49'u 2024'te hâlâ faal. Bu oran Almanya'da %58, İtalya'da %61, Fransa'da %49.
  - Beş yıl sonunda ayakta kalan oran %41.
- **Sektörler (2024 doğum oranı):** inşaat %20,8 (2019: %10,4), gayrimenkul %19,9, bilgi-iletişim %19,6, konaklama %19,1, ulaştırma %17,7 (2019: %9,7). İmalatta doğum (%12,4) ve ölüm (%10,8) oranları 2019'dan bu yana neredeyse değişmedi.
  - İnşaat ve ulaştırmada doğum oranının 2019'dan bu yana ikiye katlanması deprem sonrası yeniden yapım ve e-ticaret lojistiğiyle uyumlu; neden sınanmadı.
- **Büyüklük yapısı (2024):**
  - Girişimlerin %41'i 1–4 çalışanlı, %48'i çalışansız.
  - İstihdamın %64'ü 10+ çalışanlı girişimlerde. Almanya %81, Polonya %62, İtalya %58.
  - Türkiye bu açıdan Almanya'dan çok İtalya ve Polonya'ya benziyor.

![İşletme](../rapor/sekiller/s24_isletme.png)

## 2. Enerji: kömür ağırlığı sürüyor, 2026'da su geldi

### 2.1 Elektrik üretim karışımı (brüt, %)

| Kaynak | TR 2015 | TR 2024 | AB-27 2024 |
|---|---:|---:|---:|
| Kömür ve linyit | 28,3 | 33,9 | 9,6 |
| Doğal gaz | 37,9 | 18,9 | 15,6 |
| Hidroelektrik | 25,6 | 21,1 | 13,1 |
| Rüzgâr | 4,5 | 10,4 | 17,4 |
| Güneş | 0,1 | 8,7 | 11,0 |
| Jeotermal ve biyokütle | 1,3 | 4,1 | 3,0 |
| Nükleer | 0 | 0 | 23,0 |

- Toplam brüt üretim 2015'te 262, 2024'te 355 TWh (+%35). AB-27'de üretim aynı dönemde %3 azaldı.
- **Gaz payı yarıya indi, yerini kömür ve yenilenebilir aldı.** Kömür payı 2015'ten bu yana 5,6 puan arttı; AB'de 14,7 puan düştü. Karşılaştırılan ülkelerde kömür payı Polonya'da %54, Almanya'da %21; diğerlerinde %6'nın altında.
- **Yenilenebilir payı AB ile aynı düzeyde.** Hidro + rüzgâr + güneş + jeotermal + biyokütle 2024'te üretimin %44'ü (AB-27 %45; Dot hesaplaması, AB direktifi normalleştirmesi yok). Fark kaynağın türünde: Türkiye'de hidro, AB'de rüzgâr ve nükleer.
- **2026'nın ilk yedi ayı (aylık net üretim):**
  - Toplam üretim yerinde saydı (−%0,2).
  - Hidroelektrik +%67; yağışlı bir yıl.
  - Doğal gaz −%46, kömür −%22.
  - Yenilenebilir pay %48'den %64'e çıktı.
  - Bu, gaz ithalat faturası ve cari açık için olumlu bir etki. Ama hidroya bağlı olduğundan kalıcı değil; kuru bir yılda tersine döner.

![Elektrik](../rapor/sekiller/s25_elektrik.png)

### 2.2 Birincil enerji ve nihai tüketim

- **Birincil arz 2010–2024'te +%62** (106 → 171 milyon TEP); AB-27'de −%16.
  - Fosil yakıtların payı %82 (petrol %31, gaz %26, kömür %25), yenilenebilir %18.
  - AB'de fosil payı %66; nükleer ve yenilenebilir %33.
- **Nihai tüketim 2024'te 117 milyon TEP** (2010: 71). Dağılım: sanayi %30, ulaştırma %29, konut %25, ticaret-kamu %11, tarım %5.
- **En hızlı büyüyen kalem ulaştırma.** 2010'dan bu yana 2,3 kat; AB'de yatay. Ulaştırma neredeyse tamamen ithal petrole dayandığından dış ticaret açığının yapısal kalemi.

## 3. Tekir'in önerileriyle bağlantı

- **KOBİ ve kayıtlı iş:** Yeni girişimlerin yarısı üç yılda kapanıyor ve çoğu tek-iki kişilik. Destek programları kuruluşa değil, kuruluştan sonraki ilk üç yıla (büyüme, kayıtlı istihdam) odaklanırsa etki daha ölçülebilir olur. Hayatta kalma oranı izlenecek bir başarı göstergesi olabilir.
- **Enerji ve cari açık:** 2026'daki gaz tasarrufu hava koşuluna bağlı. Kalıcı etki için rüzgâr-güneş kapasitesi ve ulaştırmada petrol talebi belirleyici. Ulaştırma enerji tüketimi 14 yılda 2,3 katına çıktı.

## 4. Kısa sonuç

1. **Girişim kuruluyor ama büyümüyor.** Doğum oranı karşılaştırılan ülkelerin en yükseği (%15,8). Üç yıl hayatta kalma %49 ile en düşükler arasında. Yeni girişim başına 1,6 çalışan.
2. **Elektrikte kömür payı AB'nin üç katından fazla.** 2024'te %34; AB %10. Yenilenebilir pay ise AB ile aynı (%44); fark hidro ağırlığında.
3. **2026 su yılı oldu.** İlk yedi ayda hidro +%67, gaz −%46. Cari açık için olumlu ama hava koşuluna bağlı.

## Sınırlar

- İşletme demografisi Eurostat'ın yeni `bd_size` tablosundan; AB ülkelerinde seri 2021'de başlıyor. Türkiye 2011'den beri var. AB-27 toplamı yayımlanmıyor; karşılaştırma tek tek ülkelerle.
- Hayatta kalma oranı Dot hesaplaması: t yılında hayatta olan girişim / t−k yılında doğan girişim. Eurostat'ın kendi oranıyla küçük farklar olabilir.
- Ölüm verisi bir yıl gecikmeli (son yıl 2023), çünkü kapanış ancak iki yıl faaliyetsizlikten sonra kesinleşiyor.
- Elektrik paylarında "diğer" (~%2,5) çoğunlukla imalat gazları (kok fırını, yüksek fırın gazı) gibi listelenmeyen kaynaklardır.
- Aylık seri net üretimdir; yıllık brüt üretimle doğrudan karşılaştırılmamalı.
- Yapısal işletme istatistikleri (ciro, katma değer) Eurostat'ta Türkiye için yok; alınamadı.
