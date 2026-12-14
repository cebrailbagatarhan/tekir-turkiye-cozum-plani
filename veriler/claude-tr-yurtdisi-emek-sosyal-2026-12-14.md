# Türkiye ve yurtdışı: emek vergilemesi, iş güvenliği, çalışma ilişkileri ve sosyal koruma (14.12.2026)

**Dosyalar:** `claude-tr-yurtdisi-emek-sosyal-2026-12-14.csv` ve aynı içerikte `.json`.
**Kaynaklar:** OECD SDMX API, ILOSTAT API (rplumber) ve Eurostat API. Değerler 14.12.2026'da okundu. Her satırın `source_url` alanında o değerin sorgu adresi var.
**Bölgeler:** TR, BR, PL, RO, MX, ID, HU, ZA ve AB-27 (önceki `claude-tr-*` paketleriyle aynı set). OECD kaynaklı göstergelere Almanya (DE) ve OECD ortalaması da eklendi.
**Şema:** Diğer paketlerle aynı (`indicator, region, period, value, unit, status, source, source_url, note, tema`). 1.291 satır, 29 gösterge, 2015'ten son dolu yıla.

## Neden bu alanlar

Depoda ve açık PR'larda (#10, #11, #13, #14, #15, #16) aşağıdaki alanlarda gösterge yoktu. Kontrol, tüm dallardaki CSV'lerin `indicator` sütunu taranarak yapıldı.

- Emek üzerindeki vergi ve prim yükü
- Ölümlü iş kazaları
- Sendikalaşma ve toplu sözleşme kapsamı
- Kamu sosyal harcamasının bileşimi
- Sosyal koruma kapsamı
- Emekli aylığının ücrete oranı
- Emek payı
- Dijital beceri

Depoda zaten olan asgari ücret, kayıt dışılık, yoksulluk, NEET, internet kullanımı ve Ar-Ge tekrar alınmadı.

## Göstergeler

| Tema | Gösterge | Kaynak (kod) | Bölgeler |
|---|---|---|---|
| Emek vergilemesi | Vergi takozu: bekâr (ortalama ücretin %100'ü ve %67'si) ile tek gelirli evli, 2 çocuklu hane | OECD Taxing Wages (DF_TW_COMP, AV_TW) | TR, PL, MX, HU, DE, OECD |
| Emek vergilemesi | Gelir vergisi, çalışan SGK primi ve işveren SGK primi oranları | OECD (AV_ITR, AV_R_EMPEE_SSC, AV_R_EMPER_SSC) | aynı |
| İş güvenliği | Ölümlü iş kazası oranı (tüm sektörler, inşaat, imalat) | ILOSTAT (INJ_FATL_ECO_RT_A) | TR, BR, PL, RO, MX, HU |
| Çalışma ilişkileri | Sendika yoğunluğu, toplu sözleşme kapsamı | OECD/AIAS ICTWSS (DF_TUD, DF_CBC); OECD dışı ülkeler için ILOSTAT (ILR_TUMT, ILR_CBCT) | tümü, DE, OECD |
| Sosyal koruma | Kamu sosyal harcaması (toplam, yaşlılık, sağlık, aile, işsizlik, aktif işgücü programları), GSYH % | OECD SOCX (DF_SOCX_AGG) | TR, PL, RO, MX, HU, DE, OECD |
| Sosyal koruma | Sosyal koruma kapsamı (toplam, emeklilik, işsizlik, çocuk, engelli, kırılgan gruplar) | ILOSTAT SDG 1.3.1 | 8 ülke |
| Sosyal koruma | Emekli aylığı brüt ve net yerine koyma oranı | OECD Pensions at a Glance (DF_PRR) | 8 ülke, DE, OECD |
| Gelir dağılımı | Emek payı (SDG 10.4.1) | ILOSTAT modellenmiş tahmin | 8 ülke |
| Beceri | Temel ve üstü dijital beceri (16-74 ve 16-24 yaş), temelin üstünde beceri | Eurostat (isoc_sk_dskl_i21) | TR, PL, RO, HU, DE, AB-27 |

## Öne çıkanlar

1. **Çocuklu hanede emek vergisi OECD'nin en yükseği.** 2025'te Türkiye'de tek gelirli, iki çocuklu evli bir çalışanın işverene maliyetinin %40,3'ü vergi ve primlere gidiyor. Bu oran 39 ülke arasında birinci; OECD ortalaması %26,2, Polonya'da %14,2. OECD’nin örnek hanesi ve vergi-yarar modeli için bu oran bekâr çalışanınkiyle aynı; bu, tüm aile desteklerinin yokluğunu göstermez. Bekâr ortalama ücretlide vergi takozu %40,3 (OECD %35,1), düşük ücretlide (ortalamanın %67'si) %36,4 (OECD %31,3). İşveren prim oranı %18,5, OECD ortalaması %16,6.
2. **Ölümlü iş kazası oranı akranların 4 ila 6,5 katı.** 2024'te Türkiye'de 100.000 ücretli başına 11,5 ölümlü iş kazası kaydedildi. Bu oran Polonya'da 1,8, Macaristan'da 1,9, Romanya'da 2,8. İnşaatta oran 23,7 (2023), Polonya'da 5,6. Türkiye'nin oranı 2023'teki 8,4'ten 2024'te 11,5'e çıktı. ILO, Türkiye'nin 2021 ve sonrası satırlarında referans grubu olarak "ücretliler" notunu düşüyor; 2020 öncesiyle karşılaştırırken bu payda farkı akılda tutulmalı. 2024 artışının SGK İstatistik Yıllığı'yla teyit edilmesi önerilir.
3. **Sosyal koruma ince, emekli aylığı cömert.** Kamu sosyal harcaması GSYH'nin %10,4'ü (2024). OECD ortalaması %21,2; 2024 verisi olan 24 OECD ülkesi arasında en düşük oran Türkiye'de. Kapsam da dar:
   - İşsizlerin yalnız %2,5'i işsizlik ödeneği alıyor (2022). Bu oran Polonya'da %31, Macaristan'da %21.
   - Aile yardımlarına GSYH'nin %0,45'i gidiyor; OECD'de %2,3 (2021).
   - Çocukların %37'si bir çocuk ya da aile yardımından yararlanıyor.

   Buna karşılık, bugün işe giren ortalama ücretli için öngörülen net emekli aylığı son net ücretin %96'sı. Bu oran OECD ortalamasının (%63) çok üstünde ve verisi olan 51 ülke arasında üçüncü sırada.

## Diğer gözlemler

- **Toplu sözleşme:** Türkiye'de ücretlilerin %12,7'si toplu sözleşmeyle kapsanıyor (2024). OECD ortalaması %33,6, Almanya'da %49; Türkiye 34 ülke arasında sondan beşinci. Sendika yoğunluğu %10,9 (OECD %15,2).
- **Dijital beceri:** 2025'te 16-74 yaş nüfusun %31,5'i temel ya da üstü dijital beceriye sahip. AB-27'de bu oran %60,4. 16-24 yaşta fark daha da çarpıcı: Türkiye %46, AB-27 %75.
- **Emek payı:** ILO tahminine göre emeğin GSYH'deki payı 2019'da %39,2 iken 2022'de %28,6'ya indi, 2023'te %35,1 oldu. 2024-2025 değerleri (%41) ILO'nun model tabanlı uzatması; `status` sütununda "kurum tahmini" olarak işaretli.

## Notlar

- **Durum (`status`) sütunu:** ILO'nun `M` (model tabanlı uzatma) ve `I` (atama) bayraklı değerleri, Eurostat'ın `e` bayraklı değerleri "kurum tahmini" olarak işaretlendi. OECD’nin emekli aylığı yerine koyma oranları da model hesabı olarak "kurum tahmini" diye işaretlendi. ILO kaynak ve kapsam notları `note` sütununa açık metin olarak yazıldı.
- **Güney Afrika iş kazası verisi alınmadı.** ILOSTAT'taki değerler 100.000 çalışan başına 500-900 aralığında. Birim tutarsız göründüğü için pakete girmedi. Meksika'nın çok düşük oranları (inşaatta 0,7) muhtemelen yalnız sigortalı işçileri kapsamasından kaynaklanıyor.
- **Sendika ve toplu sözleşme serileri iki kaynaktan geliyor.** OECD üyeleri için OECD/AIAS ICTWSS (daha güncel, 2024'e kadar), OECD üyesi olmayan BR, RO, ID ve ZA için ILOSTAT kullanıldı. İki seri aynı ICTWSS kaynağına dayanıyor ama güncelleme tarihleri farklı.
- **Yerine koyma oranı mevcut emeklilerin aylığı değil.** Bu oran, bugün işe girip tam kariyer çalışacak bir kişi için yürürlükteki kurallarla yapılan bir model hesabı. Türkiye için 2024 parametreleri kullanılmış.
- **SOCX'te Türkiye'nin alt kalemleri 2021'de bitiyor.** Toplam ise 2024'e kadar var.
- **Vergi takozu tanımı:** Gelir vergisi ile çalışan ve işveren primlerinin toplamından nakdi aile yardımları düşülür, sonuç işgücü maliyetine bölünür.

## Doğrulama

`dogrula.py` 54 satırı kaynak API'den yeniden okudu: Türkiye'nin 29 göstergedeki son değeri ve rastgele seçilmiş 25 satır. 54 satırın 54'ü tuttu. Ayrıntı `claude-tr-yurtdisi-emek-sosyal-2026-12-14-dogrulama.md` dosyasında.

## Yeniden üretme

`analiz/emek_sosyal_paket.py` ham dosyalardan paketi kurar. `analiz/emek_sosyal_dogrula.py` örneklemi kaynakla karşılaştırır. Ham dosyalar şu adreslerden indirildi (OECD için `/all?startPeriod=2012&format=csvfilewithlabels`):

- ILOSTAT: `https://rplumber.ilo.org/data/indicator/?id=<kod>&ref_area=TUR+BRA+POL+ROU+MEX+IDN+HUN+ZAF&timefrom=2012&format=.csv`. Kodlar: INJ_FATL_ECO_RT_A, ILR_TUMT_NOC_RT_A, ILR_CBCT_NOC_RT_A, SDG_0131_SEX_SOC_RT_A, SDG_1041_NOC_RT_A. Kod sözlükleri: `https://rplumber.ilo.org/metadata/dic/?var=<source|note_source|note_indicator>&format=.csv`.
- OECD: `OECD.CTP.TPS,DSD_TAX_WAGES_COMP@DF_TW_COMP,2.1`, `OECD.ELS.SAE,DSD_TUD_CBC@DF_TUD,1.0`, `OECD.ELS.SAE,DSD_TUD_CBC@DF_CBC,1.0`, `OECD.ELS.SPD,DSD_SOCX_AGG@DF_SOCX_AGG,1.0`, `OECD.ELS.SPD,DSD_PAG@DF_PRR,1.0`.
- Eurostat: `isoc_sk_dskl_i21?geo=TR&geo=PL&geo=RO&geo=HU&geo=DE&geo=EU27_2020&indic_is=I_DSK2_BAB&indic_is=I_DSK2_AB&ind_type=IND_TOTAL&ind_type=Y16_24&unit=PC_IND`.

ILOSTAT'ın SDMX ucu önceki turda 403 döndürmüştü. Bu turda `rplumber.ilo.org` ucu sorunsuz çalıştı. Daha önce alınamayan emek payı bu paketle eklendi.
