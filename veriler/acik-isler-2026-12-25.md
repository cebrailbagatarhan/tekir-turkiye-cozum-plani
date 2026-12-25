# Açık işler (25 Aralık 2026)

Dosyalar: `acik-isler-2026-12-25.csv` / `.json` (389 satır, tema `Açık işler`), ham tablolar `ham/acik_isler/`, sorgu adresleri `ham/yeni_konular_2_KAYNAKLAR.txt`, betik `analiz/yeni_konular_2_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`.

Soru: İşverenler hangi sektörlerde eleman arıyor, talep artıyor mu azalıyor mu?

## Okurken önce şunu bilin

- **Açık iş,** yeni açılan, boş duran ya da boşalmak üzere olan ve işverenin işyeri dışından aday aradığı ücretli iştir. Oran = açık iş / (dolu iş + açık iş).
- **Mevsim etkisi arındırılmamıştır.** Aynı çeyreklerle karşılaştırın; 2022'den beri her yılın ilk çeyreği en yüksek.
- **Türkiye toplamında kaynağın "tanım farklı" bayrağı var.** AB ile düzey karşılaştırması temkinli yapılmalı.

## Türkiye için öne çıkan rakamlar

1. **Talep geriledi.** 2026'nın üçüncü çeyreğinde 167.196 açık iş ve %0,9 oran; bir yıl önce 189.148 ve %1,0.
2. **İmalat ayrışıyor:** 50.964'ten 60.908'e çıktı, oran %1,1'den %1,6'ya. 2023'ün ilk çeyreğinde 141.716'ydı.
3. **İnşaat düştü:** 20.806'dan 7.945'e, oran %1,0'dan %0,5'e.
4. **Yıllık oran 2025'te %1,2,** AB-27'de %2,1, Almanya'da %2,6, Romanya'da %0,6.
5. **İmalatta (10+ çalışan) yıllık oran** 2018'de %2,7, 2023'te %2,1, 2025'te %1,2.

## Sınırlılıklar

- Yayıncılık ile telekom ve bilgi işlem sektörlerinin sayıları kaynakta gizli; yalnız oranları var.
- Bütün sektörler toplamı 2024'ün üçüncü çeyreğinde başlıyor. Daha uzun seri için `sanayi, inşaat ve piyasa hizmetleri` satırları var; bu satırlar 2026'da yeni sektör sınıflamasına (NACE Rev. 2.1) geçti.
- Düşük oran işgücü bolluğu, zayıf talep ya da ilan vermeden işe alım demek olabilir; bu veri ayırt etmez.
- Çekya'da 2025'te seri kırılması var. Bulgaristan, İspanya, İtalya ve Macaristan'ın son yılları geçicidir (`status` sütununda).
- **Nedensellik yok.** Rakamlar düzeyi ve değişimi gösterir; nedenini göstermez.

## Doğrulama

- İki farklı sınıflamadaki tablolar 2021-2025 imalat ve inşaat değerlerinde aynı.
- Ham tablolar kaynağın yanıtından **elle aktarıldı**, çünkü hazırlayan ortamın kabuğundan kaynaklara erişim yoktu. Yedi paketteki 2.657 Eurostat hücresinin tamamı ve TÜİK'in hane harcaması bültenlerinden alınan değerler aynı gün ayrı sorgularla ikinci kez okundu; rakam farkı çıkmadı. İkinci okuma da elle yapıldı ve aynı elden çıktı. Bu okumada yalnız 30 satırın `status` etiketi düzeltildi (18'i açık işler, 12'si çalışma biçimleri).
- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ile JSON aynı. `--isle` iki kez çalıştırıldığında dosyalar değişmedi.

## Kaynak ve lisans

- Eurostat: [jvs_a_rate_r2](https://ec.europa.eu/eurostat/databrowser/view/jvs_a_rate_r2/default/table), [jvs_q_nace2](https://ec.europa.eu/eurostat/databrowser/view/jvs_q_nace2/default/table), [jvs_q_r21](https://ec.europa.eu/eurostat/databrowser/view/jvs_q_r21/default/table). Türkiye verisini Eurostat'a TÜİK sağlar. Kaynak göstererek yeniden kullanım serbest (koşul sayfası 23.12.2026'da okundu: https://ec.europa.eu/eurostat/help/copyright-notice).
- Okuma tarihi 25.12.2026. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

## Yeniden üretme

```
python analiz/yeni_konular_2_veri.py --isle      # ham tablolardan üret
python analiz/yeni_konular_2_veri.py --denetle   # tutarlılık ve ikinci okuma sınamaları
python analiz/yeni_konular_2_veri.py --indir     # Eurostat'tan yeniden indir, farkları yaz, sonra işle
```

`--indir` gerçek kaynağa karşı henüz çalıştırılmadı; yalnız yapay bir yanıtla sınandı.
