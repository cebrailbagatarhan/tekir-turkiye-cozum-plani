# Makine yatırımı ve imalat saatleri veri paketi (21 Aralık 2026)

Dosyalar: `makine-imalat-2026-12-21.csv` / `.json` (29.111 satır, tema `Makine yatırımı ve imalat saatleri`), ham dosyalar `ham/makine_imalat/`, betik `analiz/makine_imalat_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölgeler: TR, PL, RO, HU, DE, IT, ES, CZ, AB-27; MX yalnız OECD ve ILOSTAT satırlarında.

Paketin amacı şu koşulun ölçümünü kurmak: "Hizmet enflasyonu ve beklentiler birlikte düşerken makine yatırımı ve imalatta çalışılan saatler de artarsa daha iyimser olurum." Burada yalnız koşulun ikinci yarısı (makine yatırımı ve imalat saatleri) ölçülür. Hizmet enflasyonu ve beklentiler bu pakette yoktur.

## Koşulun bugünkü durumu (yalnız ölçüm)

Türkiye, reel makine-teçhizat yatırımı ve imalatta çalışılan saat, yıllık % değişim:

| Çeyrek | Makine yatırımı (arındırılmamış) | Makine yatırımı, dört çeyrek toplamı | İmalatta çalışılan saat (takvim düzeltmeli) | Saat, önceki çeyreğe göre (mevsim ve takvim düzeltmeli) |
|---|---:|---:|---:|---:|
| 2025-Q3 | 11,6 | 5,1 | −4,7 | −0,5 |
| 2025-Q4 | 3,3 | 5,5 | −3,0 | 1,8 |
| 2026-Q1 | 2,7 | 6,7 | −5,6 | −2,2 |
| 2026-Q2 | 1,4 | 4,7 | −0,1 | 0,6 |
| 2026-Q3 | −1,6 | 1,5 | −2,7 | −3,1 |

- **Son çeyrekte (2026-Q3) iki gösterge de yıllık olarak azaldı.** Koşulun bu yarısı ölçüme göre sağlanmıyor.
- Makine yatırımının yıllık artışı 2025-Q3'ten beri her çeyrek küçüldü ve 2026-Q3'te eksiye döndü. Dört çeyreklik toplam hâlâ bir önceki dört çeyreğin %1,5 üstünde.
- Takvim düzeltmeli imalat saatleri 2023-Q4'ten beri 12 çeyrektir yıllık bazda azalıyor. Takvim düzeltmeli saat serisine göre bu dönemde iki göstergenin birlikte arttığı çeyrek yok.
- **Düzeltme bir çeyrekte sonucu değiştiriyor.** Arındırılmamış endekste saatler 2026-Q2'de %0,1 arttı (takvim düzeltmeli −%0,1) ve aynı çeyrekte makine yatırımı da arttı. Diğer 11 çeyrekte arındırılmamış saatler de azaldı. 2026-Q3'te iki seri de −%2,7.
- Makine sütunları OECD tablosundan türetildi; OECD, TR makine hacminin 2009-Q1'den beri bütün çeyreklerini "tahmin" (E) bayrağıyla yayımlıyor; bayrak 2026-Q3'e özgü değildir. Eurostat'ın Türkiye varlık kırılımı henüz 2026-Q2'de bitiyor ve ilk iki çeyrek için revizyon öncesi değerleri veriyor (%3,0 ve %1,6).

## Kapsam

1. **Varlık türüne göre sabit yatırım, çeyreklik ve yıllık (Eurostat `namq_10_an6`, `nama_10_an6`).** Toplam, makine-teçhizat (N11MG), ulaştırma (N1131G), BİT (N1132G), diğer makine (N11OG), inşaat (N11KG). Ölçüler: reel hacim endeksi (2020=100), reel yıllık ve çeyreklik değişim, GSYH payı, cari değer. Çeyreklik seriler 2015'ten, TR 2009'dan; yıllıklar 2009'dan başlar.
2. **Aynı kırılım, OECD Quarterly National Accounts.** TR 2009-Q1–2026-Q3, MX 2009-Q1–2026-Q2. Türetilenler: yıllık reel değişim ve dört çeyrek toplamının yıllık değişimi.
3. **İmalatta çalışılan saat, istihdam ve ücret (Eurostat `sts_inlb_q`, `sts_inlb_a`).** 2021=100 endeksleri ile yıllık ve çeyreklik değişim; 2015-Q1–2026-Q3. TR için 24 imalat alt sektörü ve sermaye malı grubu 2019'dan alındı (kaynakta 2005-Q1'den beri var).
4. **Üretim ve türetilen verimlilik (`sts_inpr_q`).** Saat başına üretim ve istihdam başına saat endeksleri.
5. **Haftalık fiilî saat.** Eurostat hanehalkı işgücü anketi (yıllık 2008–2025; çeyreklik 2015'ten). Çeyreklik NACE Rev. 2 serisi TR ve AB-27'de 2025-Q4'te bitiyor, CZ, DE, ES, HU, PL ve RO'da 2026-Q3'e uzanıyor; IT'de 2026'nın yalnız üçüncü çeyreği var. NACE Rev. 2.1 serisi 2026-Q1'de başlıyor (TR'de son çeyrek 2026-Q2). Ek kaynak: ILOSTAT (2015–2025, MX dahil). Türetilen: istihdam × ortalama saat. Ulusal hesaplarda imalat saatleri (`namq_10_a10_e`) TR için yok.
6. **Kapasite ve kısıtlar (`ei_bsin_q_r2`), saatlik işgücü maliyeti (`lc_lci_r2_q`).** Kapasite anketi 2026-Q4'e kadar.
7. **İmalat sektörünün kendi yatırımı.** Ulusal hesaplar (`nama_10_a64_p5`, TR yok) ve işletme istatistikleri (OECD SDBS; TR yalnız 2009–2015).

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşul sayfası | Bu çalışmada denetim |
|---|---|---|---|
| Eurostat (TR verisini TÜİK sağlar; iş anketleri Avrupa Komisyonu'nun ortak programıdır) | Kaynak gösterilerek ticari ve ticari olmayan yeniden kullanım serbest. Üçüncü ülke istisnası AB, EFTA ve resmî aday ülkeleri kapsamaz; TR aday ülkedir. | https://ec.europa.eu/eurostat/help/copyright-notice | 21.12.2026'da okundu |
| ILOSTAT | CC BY 4.0 (3 Mayıs 2023'ten beri yayımlanan veri setleri) | https://www.ilo.org/rights-and-permissions | 21.12.2026'da okundu |
| OECD | OECD Koşulları: veri, özel koşul ya da üçüncü taraf hakkı yoksa, atıfla her amaçla kopyalanıp dağıtılabilir. CC BY 4.0, bu lisansın yazılı olduğu içerik içindir. | https://www.oecd.org/en/about/terms-conditions.html | Metin arama sonucunda okundu, sayfa doğrudan açılamadı (403) |

- Eurostat: `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<tablo>?...`
- OECD: `https://sdmx.oecd.org/public/rest/data/OECD.SDD.NAD,DSD_NAMAIN1@DF_QNA_EXPENDITURE_GFCF_ASSET,/...` ve `.../OECD.SDD.TPS,DSD_SDBSBSC_ISIC4@DF_SDBS_ISIC4,/...`
- ILOSTAT: `https://rplumber.ilo.org/data/indicator/?id=HOW_TEMP_SEX_ECO_NB_A&...`
- Tam sorgular ve indirme zamanı `ham/makine_imalat/KAYNAKLAR.txt` içinde.

Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir; kaynak kurumlar bunlardan sorumlu değildir.

## Yöntem

- **Düzeltme durumu gösterge adında yazar:** arındırılmamış; takvim etkisinden; mevsim ve takvim etkisinden arındırılmış.
- **Makine yatırımının yıllık değişimi (OECD):** hacim(t) / hacim(t−4 çeyrek) − 1. Dört çeyrek toplamı: son dört çeyreğin hacmi / önceki dört çeyreğin hacmi − 1.
- **Saat başına üretim:** üretim endeksi / çalışılan saat endeksi × 100 (ikisi de 2021=100). Düzeyde mevsim ve takvim düzeltmeli, yıllık değişimde takvim düzeltmeli seriler kullanıldı. Katma değer değil üretim hacmi ölçülür.
- **OECD'nin TR varlık kodları:** N111G (konut) kodundaki TR serisi aslında toplam inşaattır. 2009–2025 yıllık toplamları Eurostat'ın toplam inşaat serisiyle (N11KG) %0,0001'den küçük farkla aynı. N117G kodundaki seri ise makine ve inşaat dışındaki tüm varlıkların kalanıdır. Satırlar bu içeriğe göre adlandırıldı.
- **Durum alanı** kaynak bayrağını izler (geçici, tahmin, kurum tahmini, seri kırılması, tanım farklı). Türetilen satırlar girdilerin bayraklarını taşır. Gizli ve eksik bayraklı değerler atılır.
- **İş anketi kaynağı:** Kapasite anketi satırları "Eurostat (Avrupa Komisyonu iş anketi)" olarak etiketlendi. Komisyon üstverisi anketleri ulusal ortak kurumların yaptığını ve TR'nin kapsandığını yazıyor, ama TR ortağının adını vermiyor; bu yüzden kurum adı yazılmadı ([üstveri](https://ec.europa.eu/eurostat/cache/metadata/en/ei_bcs_esms.htm)).
- Dosya boyutu için TR dışındaki ülkelerin bazı arındırılmamış serileri CSV'ye alınmadı; bir kısmı ham dosyadadır.

## Türkiye için öne çıkan rakamlar

1. **Makine yatırımının GSYH payı:** 2019'da %10,0, 2023'te %16,0, 2025'te %12,8. Mevsim ve takvim düzeltmeli çeyreklik pay 2026-Q2'de %11,9; bu, 2026-Q3 yayımıyla gelen revizyondan önceki Eurostat değeridir. 2025'te karşılaştırma: CZ %8,8, HU %8,7, RO %7,8, IT %7,7, PL %7,2, AB-27 %6,3, DE %6,0, ES %5,6 (en düşük).
2. **Reel makine yatırımı:** 2024'te %2,0 azaldı, 2025'te %5,5 arttı. 2025'te ulaştırma ekipmanı %11,5 arttı.
3. **İmalatta çalışılan saat endeksi (2021=100, mevsim ve takvim düzeltmeli):** 2022-Q4'te 109,2 ile zirve, 2026-Q3'te 96,1; zirvenin %12,0 altında ve 2020-Q4'ten beri en düşük düzey. 2026-Q3'te yıllık değişim TR −%2,7, AB-27 −%0,9, DE −%2,9, RO −%2,9, HU −%1,3, CZ %0,6, ES %0,3. IT ve PL serileri 2026-Q2'de bitiyor (yıllık %0,1 ve −%0,8).
4. **Saat başına üretim:** 2026-Q3'te yıllık %3,0 arttı. Aynı çeyrekte üretim hacmi %0,2 arttı, saatler %2,7 azaldı.
5. **Haftalık fiilî saat, imalat:** 2015'te 48,6, 2025'te 43,3 (2021'de seri kırılması var). 2025'te AB-27 37,2.
6. **Alt sektörler, 2026-Q3, saatlerde yıllık değişim:** giyim −%7,4, tekstil −%5,8, motorlu kara taşıtı −%3,3; makine imalatı %0,5, diğer ulaşım araçları %14,2.
7. **Kapasite kullanımı (mevsim düzeltmeli):** 2025-Q4'te %74,2, 2026-Q4'te %74,5.

## Sınırlılıklar

- **Makine yatırımı tüm ekonomiyi kapsar.** İmalat fabrikalarının makine alımı değildir; ulaştırma ekipmanı ve silah sistemlerini de içerir. TR için bunları ayıran çeyreklik seri yok, ulaştırma yalnız yıllıktır. BİT ve diğer makine TR için hiç yayımlanmıyor.
- **TR makine hacminin mevsim düzeltmeli serisi yok.** Bu nedenle çeyrekten çeyreğe reel değişim verilmedi; önceki yılın aynı çeyreği ve dört çeyrek toplamı kullanıldı. İnşaatın düzeltilmiş Eurostat serisi 2024-Q4'te bitiyor.
- **Takvim etkisi:** Makine yatırımı arındırılmamış, saatler takvim düzeltmeli. İki yıllık değişim bu yönden tam eş değildir.
- **Revizyon:** 2026-Q1 ve Q2 makine değişimi Eurostat'ta %3,0 ve %1,6, daha yeni OECD verisinde %2,7 ve %1,4. Aradaki 44 çeyrekte (2015-Q1–2025-Q4) iki kaynak yuvarlamada aynı.
- **Saat endeksi** yalnız ücretli çalışanları kapsar. İstihdam yıllık değişimi arındırılmamıştır. TR'de nominal ücret endeksinin arındırılmamış ve takvim düzeltmeli hâlleri kaynakta aynıdır; yayımlanan yıllık değişimler ise iki serinin birlikte bulunduğu 27 çeyreğin (2015-Q1–2021-Q3) 12'sinde 0,1–0,2 puan farklıdır.
- **Baz yılı:** Kısa dönem endeksleri 2021=100, ulusal hesaplar ve işgücü maliyeti 2020=100. 2015 ve 2010 bazlı seriler Eurostat'ta daha erken bittiği için alınmadı.
- **NACE Rev. 2.1:** Hanehalkı anketi 2026'dan itibaren TR için yalnız yeni sınıflamada var. Bu yüzden 2025 (Rev. 2) ile 2026 (Rev. 2.1) haftalık saatleri ayrı göstergelerdir ve doğrudan karşılaştırılmamalı. Kısa dönem endeksleri hâlâ Rev. 2'dir.
- **Hanehalkı anketinden türetilen toplam saat** yaklaşık bir ölçüdür. İşbaşında olmayanlar istihdamda sayıldığı için toplamı yukarı saptırır.
- **Ücret ve işgücü maliyeti** nominaldir; TR değerleri yüksek enflasyon içerir.
- **Alınamayanlar:**
  - TR imalatının makine yatırımı 2015 sonrası için bulunamadı (OECD SDBS 2015'te, Eurostat `sbs_na_ind_r2` 2014'te bitiyor; `nama_10_a64_p5` ve `sbs_ovw_iep` TR içermiyor).
  - Avrupa Komisyonu yatırım anketi Eurostat'ta `ei_bsiv` adıyla yayımlanmıyor.
  - Aylık imalat saatleri (`sts_inlb_m`) TR için boş.
  - TÜİK ve Strateji ve Bütçe Başkanlığı bültenleri veri olarak alınmadı, yalnız doğrulamada kullanıldı.

## Doğrulama

- Tekrar eden `(indicator, region, period)` ve boş değer yok. CSV ve JSON satır sayıları eşit. `--isle` ile yeniden üretimde iki dosyanın sha256 değerleri değişmedi.
- **Ayrı tekil sorgular:** On değer karşılaştırıldı, hepsi tuttu.

| Değer | Sonuç |
|---|---:|
| TR makine yatırımı reel yıllık değişim 2026-Q2 (Eurostat) | %1,6 |
| TR imalat saatleri yıllık değişim 2026-Q3 | −%2,7 |
| DE imalat saat endeksi 2026-Q3 | 95,0 |
| TR makine yatırımı GSYH payı 2023 | %16,0 |
| TR kapasite kullanımı 2026-Q4 | %74,5 |
| TR haftalık saat 2025 (Eurostat ve ILOSTAT ayrı ayrı) | 43,3 |
| TR imalat üretim endeksi 2026-Q3 | 110,2 |
| MX reel makine yatırımı 2026-Q2 (milyon MXN, 2018 fiyatları) | 699.873,7 |
| TR imalat işletmelerinin makine yatırımı 2014 (milyon TRY) | 38.724,7 |

- **İkinci yayın, yatırım:** [Strateji ve Bütçe Başkanlığı](https://www.sbb.gov.tr/2026-yili-3-ceyrek-buyume-verileri-aciklandi/) 2026-Q3 için makine yatırımında %1,6, inşaatta %1,9 azalış bildiriyor. OECD'den türetilen değerler −1,56 ve −1,87.
- **İkinci yayın, saat:** Depodaki TÜİK bülteni kaydında sanayi saatleri 2026-Q3'te yıllık −%2,6, çeyreklik −%3,2. Eurostat'ın sanayi toplamı (B-E36) aynı. İmalat satırları (−2,7 ve −3,1) bu toplamdan farklı bir kapsamdır.
- **Önceki paketler:** `astra-tr-de-sanayi-2026-12-13` ile ortak 68 satır (makine ve ulaştırma hacim endeksi, TR ve DE, 2009–2025) birebir aynı. `astra-tr-de-emek-2026-12-13` toplam ekonomi saatlerini içeriyor, ortak satır yok. `ekonomi-genis-2026-12-21` ile ortak 77 satır (imalat haftalık saati, çeyreklik ve yıllık toplam yatırım değişimi) aynı.

## Yeniden üretme

```
python analiz/makine_imalat_veri.py          # indir + işle
python analiz/makine_imalat_veri.py --isle   # yalnız ham/makine_imalat/ dosyalarından üret
```
