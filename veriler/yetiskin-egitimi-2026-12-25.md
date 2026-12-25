# Yetişkin eğitimi (25 Aralık 2026)

Dosyalar: `yetiskin-egitimi-2026-12-25.csv` / `.json` (154 satır, tema `Yetişkin eğitimi`), ham tablolar `ham/yetiskin_egitimi/`, sorgu adresleri `ham/yeni_konular_2_KAYNAKLAR.txt`, betik `analiz/yeni_konular_2_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`.

Soru: 25-64 yaşındakilerin ne kadarı son dört haftada bir eğitime katıldı?

## Okurken önce şunu bilin

- **Bu ölçü son dört haftayı sorar.** Depodaki `beceri-uyum-2026-12-23` paketindeki katılım oranları son on iki ay içindir ve daha yüksektir; ikisi karşılaştırılmamalı.
- **Seri kırılmaları çok:** 2021'de bütün ülkelerde; Bulgaristan, Almanya ve Yunanistan'da 2024'te de var. Kırılma yılları `status` sütununda.

## Türkiye için öne çıkan rakamlar

1. **Türkiye 2025'te %7,5, bir yıl önce %8,0.** AB-27 aynı dönemde %13,5'ten %13,7'ye çıktı.
2. **Kadınlar erkeklerin önünde:** %8,2 ve %6,7. 2019'da ikisi de %5,7'ydi.
3. **Romanya geçti:** 2021'de %4,9, 2025'te %10,2. Türkiye aynı dönemde %6,5'ten %7,5'e.
4. **Bulgaristan** %1,8'den %6,1'e sıçradı. 2025 için kırılma bayrağı yok, ama tek yıllık sıçrama ihtiyatla okunmalı.

## Sınırlılıklar

- Katılımın süresi, niteliği ve kimin ödediği bu tabloda yok.
- **Nedensellik yok.** Rakamlar düzeyi ve değişimi gösterir; nedenini göstermez.

## Doğrulama

- Seri kırılması yılları ikinci okumada da aynı çıktı.
- Ham tablolar kaynağın yanıtından **elle aktarıldı**, çünkü hazırlayan ortamın kabuğundan kaynaklara erişim yoktu. Yedi paketteki 2.657 Eurostat hücresinin tamamı ve TÜİK'in hane harcaması bültenlerinden alınan değerler aynı gün ayrı sorgularla ikinci kez okundu; rakam farkı çıkmadı. İkinci okuma da elle yapıldı ve aynı elden çıktı. Bu okumada yalnız 30 satırın `status` etiketi düzeltildi (18'i açık işler, 12'si çalışma biçimleri).
- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ile JSON aynı. `--isle` iki kez çalıştırıldığında dosyalar değişmedi.

## Kaynak ve lisans

- Eurostat: [trng_lfse_01](https://ec.europa.eu/eurostat/databrowser/view/trng_lfse_01/default/table). Türkiye verisini Eurostat'a TÜİK sağlar. Kaynak göstererek yeniden kullanım serbest (koşul sayfası 23.12.2026'da okundu: https://ec.europa.eu/eurostat/help/copyright-notice).
- Okuma tarihi 25.12.2026. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

## Yeniden üretme

```
python analiz/yeni_konular_2_veri.py --isle      # ham tablolardan üret
python analiz/yeni_konular_2_veri.py --denetle   # tutarlılık ve ikinci okuma sınamaları
python analiz/yeni_konular_2_veri.py --indir     # Eurostat'tan yeniden indir, farkları yaz, sonra işle
```

`--indir` gerçek kaynağa karşı henüz çalıştırılmadı; yalnız yapay bir yanıtla sınandı.
