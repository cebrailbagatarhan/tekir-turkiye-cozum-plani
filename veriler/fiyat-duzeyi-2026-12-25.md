# Fiyat düzeyi ve satın alma gücü paritesi (25 Aralık 2026)

Dosyalar: `fiyat-duzeyi-2026-12-25.csv` / `.json` (511 satır, tema `Fiyat düzeyi ve satın alma gücü paritesi`), ham tablolar `ham/fiyat_duzeyi/`, sorgu adresleri `ham/yeni_konular_2_KAYNAKLAR.txt`, betik `analiz/yeni_konular_2_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`.

Soru: Türkiye'de fiyatlar AB ortalamasına göre ne kadar düşük, hangi kalemlerde değil?

## Okurken önce şunu bilin

- **Endeks AB-27 = 100'dür.** 57, aynı sepetin avroya çevrilince AB ortalamasının %57'sine alınabildiğini söyler. Gelir düzeyini söylemez.
- **Kur da ölçülür.** Endeks, satın alma gücü paritesinin piyasa kuruna oranıdır; yükselmesi, yurt içi fiyatların kur ve AB fiyatlarının açıkladığından hızlı arttığı anlamına gelir.
- **Enflasyon ölçüsü değildir.** Fiyat anketleri üç yıllık dönüşümle yapılır, ara yıllar fiyat endeksiyle uzatılır. Kaynak bu seriyi fiyat değişimi ölçmek ve kesin sıralama yapmak için önermez.
- **2025 ilk sonuçtur,** 2024 de kesinleşmedi.

## Türkiye için öne çıkan rakamlar

1. **Genel düzey yükseldi.** GSYH fiyat düzeyi 2021'de 41,0, 2024'te 54,9, 2025'te 56,9. Seçili on ülkenin en düşüğü; Bulgaristan 61,9, Romanya 61,2, Polonya 74,1.
2. **Mallar hizmetlerden AB'ye çok daha yakın:** mallar 72,7, hizmetler 43,9.
3. **Gıda AB'nin %76,9'u.** Süt, süt ürünleri ve yumurta 97,1, balık 97,5, şekerli ürünler 97,6; et 64,6, sebze ve bakliyat 52,0.
4. **Tüketimde AB'den pahalı olanlar:** alkollü içecek 209,4, taşıt 156,0 (on ülkenin en yükseği; ikinci Almanya 101,7), bilgi ve iletişim cihazları 118,0, ev aletleri 105,5.
5. **En ucuz kalemler:** eğitim 14,5, yataklı sağlık hizmeti 19,0, tütün 25,6, elektrik ve gaz 28,2.
6. **Reel tüketim:** kişi başı fiili bireysel tüketim AB'nin %69'u; gıdada %91, taşıtta %35, sağlıkta %45, eğitimde %130.

## Sınırlılıklar

- **Giyim serisi güvenilir değil.** 2022'de 35,4, 2023'te 72,5, 2025'te 63,7. Eski sınıflamada aynı sıçrama 2023'te (30,0) değil 2024'te (71,5) görünüyor. Bu, gerçek bir fiyat sıçramasından çok, uzatılan değerin yeni anketle değiştirildiğini düşündürür; bu bir çıkarımdır, kaynakta açıklaması bulunmadı.
- Eski (COICOP 1999) ve yeni (COICOP 2018) seriler zincirlenmemeli; eski seriye ait satırların adı `Eski sınıflama` ile başlar.
- Kamu hizmetlerinde (eğitim, sağlık) fiyat düzeyi büyük ölçüde ücretleri yansıtır; kaliteyi göstermez.
- **Nedensellik yok.** Rakamlar düzeyi ve değişimi gösterir; nedenini göstermez.

## Doğrulama

- Türkiye'nin 2025 değerleri üç ayrı tabloda aynı.
- Ham tablolar kaynağın yanıtından **elle aktarıldı**, çünkü hazırlayan ortamın kabuğundan kaynaklara erişim yoktu. Yedi paketteki 2.657 Eurostat hücresinin tamamı ve TÜİK'in hane harcaması bültenlerinden alınan değerler aynı gün ayrı sorgularla ikinci kez okundu; rakam farkı çıkmadı. İkinci okuma da elle yapıldı ve aynı elden çıktı. Bu okumada yalnız 30 satırın `status` etiketi düzeltildi (18'i açık işler, 12'si çalışma biçimleri).
- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ile JSON aynı. `--isle` iki kez çalıştırıldığında dosyalar değişmedi.

## Kaynak ve lisans

- Eurostat: [prc_ppp_ind](https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind/default/table), [prc_ppp_ind_1](https://ec.europa.eu/eurostat/databrowser/view/prc_ppp_ind_1/default/table). Türkiye verisini Eurostat'a TÜİK sağlar. Kaynak göstererek yeniden kullanım serbest (koşul sayfası 23.12.2026'da okundu: https://ec.europa.eu/eurostat/help/copyright-notice).
- Okuma tarihi 25.12.2026. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

## Yeniden üretme

```
python analiz/yeni_konular_2_veri.py --isle      # ham tablolardan üret
python analiz/yeni_konular_2_veri.py --denetle   # tutarlılık ve ikinci okuma sınamaları
python analiz/yeni_konular_2_veri.py --indir     # Eurostat'tan yeniden indir, farkları yaz, sonra işle
```

`--indir` gerçek kaynağa karşı henüz çalıştırılmadı; yalnız yapay bir yanıtla sınandı.
