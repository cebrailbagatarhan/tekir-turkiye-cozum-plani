# Çalışma biçimleri ve süreleri (25 Aralık 2026)

Dosyalar: `calisma-bicimleri-2026-12-25.csv` / `.json` (509 satır, tema `Çalışma biçimleri ve süreleri`), ham tablolar `ham/calisma_bicimleri/`, sorgu adresleri `ham/yeni_konular_2_KAYNAKLAR.txt`, betik `analiz/yeni_konular_2_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`.

Soru: Türkiye'de ne kadar uzun çalışılıyor; yarı zamanlı, geçici ve evden çalışma ne kadar yaygın?

## Okurken önce şunu bilin

- **2021'de seri kırılması var** (AB işgücü anketinin yeni kuralları). Türkiye'nin bütün serilerinde bayraklı; AB toplamının yarı zamanlı ve geçici çalışma serisinde bayrak yok. Bulgaristan (evden çalışma) ve Polonya'da 2019'da da kırılma var. 2020 ile 2021 arasındaki fark gerçek değişim sayılmamalı.
- **Uzun çalışma,** ana işte genellikle haftada 49 saat ve üzeridir; 20-64 yaşı kapsar. Diğer göstergeler 15-64 yaşındır.

## Türkiye için öne çıkan rakamlar

1. **Her dört çalışandan biri uzun çalışıyor:** 2025'te %26,2, AB-27'de %6,3. 2015'te %38,9'du.
2. **Ücretlilerde fark daha da büyük:** %22,6'ya karşı AB-27'de %3,2, Yunanistan'da %3,0.
3. **Yarı zamanlı çalışma üç yılda hızla arttı:** 2022'de %9,2, 2025'te %13,0; 2,7 milyondan 4,1 milyon kişiye. AB-27'de %17,7.
4. **Evden çalışma sınırlı:** genellikle evden çalışanlar %4,1 (AB-27 %8,8); kadınlarda %8,7, erkeklerde %1,7.
5. **Geçici sözleşmeliler** ücretlilerin %12,1'i, AB-27'de %12,6.

## Sınırlılıklar

- Yarı zamanlı artışın istekli mi zorunlu mu olduğu bu pakette yok.
- Kadınlarda evden çalışma, eve iş verme esasına dayalı üretimi de içerebilir; tablo ayırt etmez.
- İspanya'nın evden çalışma verisinde 2021'den sonra kaynağın "tanım farklı" bayrağı var.
- **Nedensellik yok.** Rakamlar düzeyi ve değişimi gösterir; nedenini göstermez.

## Doğrulama

- Yarı zamanlı ve geçici çalışan sayılarında erkek ile kadın toplamı her yıl toplamla 1 bin kişi içinde tutuyor.
- Ham tablolar kaynağın yanıtından **elle aktarıldı**, çünkü hazırlayan ortamın kabuğundan kaynaklara erişim yoktu. Yedi paketteki 2.657 Eurostat hücresinin tamamı ve TÜİK'in hane harcaması bültenlerinden alınan değerler aynı gün ayrı sorgularla ikinci kez okundu; rakam farkı çıkmadı. İkinci okuma da elle yapıldı ve aynı elden çıktı. Bu okumada yalnız 30 satırın `status` etiketi düzeltildi (18'i açık işler, 12'si çalışma biçimleri).
- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ile JSON aynı. `--isle` iki kez çalıştırıldığında dosyalar değişmedi.

## Kaynak ve lisans

- Eurostat: [lfsa_ehomp](https://ec.europa.eu/eurostat/databrowser/view/lfsa_ehomp/default/table), [lfsa_qoe_3a2](https://ec.europa.eu/eurostat/databrowser/view/lfsa_qoe_3a2/default/table), [lfsi_pt_a](https://ec.europa.eu/eurostat/databrowser/view/lfsi_pt_a/default/table). Türkiye verisini Eurostat'a TÜİK sağlar. Kaynak göstererek yeniden kullanım serbest (koşul sayfası 23.12.2026'da okundu: https://ec.europa.eu/eurostat/help/copyright-notice).
- Okuma tarihi 25.12.2026. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

## Yeniden üretme

```
python analiz/yeni_konular_2_veri.py --isle      # ham tablolardan üret
python analiz/yeni_konular_2_veri.py --denetle   # tutarlılık ve ikinci okuma sınamaları
python analiz/yeni_konular_2_veri.py --indir     # Eurostat'tan yeniden indir, farkları yaz, sonra işle
```

`--indir` gerçek kaynağa karşı henüz çalıştırılmadı; yalnız yapay bir yanıtla sınandı.
