# Hane harcamasının yapısı (25 Aralık 2026)

Dosyalar: `hane-harcamasi-2026-12-25.csv` / `.json` (415 satır, tema `Hane harcamasının yapısı`), ham tablolar `ham/hane_harcamasi/`, sorgu adresleri `ham/yeni_konular_2_KAYNAKLAR.txt`, betik `analiz/yeni_konular_2_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`.

Soru: Haneler parasını neye harcıyor; yoksul ve varlıklı hanelerin bütçesi ne kadar farklı?

## Okurken önce şunu bilin

- **İki ayrı seri var ve zincirlenmemeli.** Eurostat satırları 2005-2020 dalgalarıdır (COICOP 1999); TÜİK satırları 2025 bülteninden gelir. Satır adları kaynağı söyler.
- **Pay, harcama tutarı değildir.** Payın düşmesi harcamanın azaldığını göstermez.
- **Eurostat'ta konut kalemi izafi kirayı içerir** (ev sahibinin oturduğu evin tahmini kirası). Ülkeler bunu farklı işler; ülke karşılaştırmasındaki en büyük yöntem farkı budur.

## Türkiye için öne çıkan rakamlar

1. **2025'te bütçenin %29,3'ü konut ve kiraya, %20,5'i ulaştırmaya, %17,3'ü gıdaya gitti** (TÜİK).
2. **En düşük gelirli %20'de gıda ve konut bütçenin üçte ikisi:** %29,2 ve %38,7. En yüksek gelirli %20'de %12,4 ve %25,7.
3. **Ulaştırma payı** en düşük gelirli %20'de %8,6, en yüksekte %25,0.
4. **Gıdanın yoksul bütçesindeki payı uzun dönemde azaldı:** en yoksul %20'de 2005'te %41,0, 2020'de %30,0 (Eurostat).
5. **Bölge farkı:** gıda payı İstanbul'da %14,2, Şanlıurfa ve Diyarbakır bölgesinde (TRC2) %29,6. Ülke harcamasının %25,6'sı İstanbul'da.
6. **AB ile (2020):** gıda %20,4'e karşı %16,9; ulaştırma %17,9'a karşı %10,9; konut %24,4'e karşı %32,9.

## Sınırlılıklar

- Bölge satırları yalnız TÜİK bülteninin metninde geçen bölgeleri kapsar; tam bölge tablosu alınmadı.
- Bölge payları 2023-2025 birleştirilmiş örnekten gelir, tek yıl değildir.
- AB-27'nin 2020 değerleri kaynakta tahmin bayraklı.
- **Nedensellik yok.** Rakamlar düzeyi ve değişimi gösterir; nedenini göstermez.

## Doğrulama

- Eurostat gelir dilimi paylarının toplamı 20 satırın hepsinde binde 998 ile 1002 arasında.
- TÜİK 2025 Türkiye değerleri bültenin kendi sayfasından okundu ve bültenin alomaliye.com'daki metniyle aynı. Bölge değerleri TÜİK sayfasından iki kez okundu.
- Ham tablolar kaynağın yanıtından **elle aktarıldı**, çünkü hazırlayan ortamın kabuğundan kaynaklara erişim yoktu. Yedi paketteki 2.657 Eurostat hücresinin tamamı ve TÜİK'in hane harcaması bültenlerinden alınan değerler aynı gün ayrı sorgularla ikinci kez okundu; rakam farkı çıkmadı. İkinci okuma da elle yapıldı ve aynı elden çıktı. Bu okumada yalnız 30 satırın `status` etiketi düzeltildi (18'i açık işler, 12'si çalışma biçimleri).
- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ile JSON aynı. `--isle` iki kez çalıştırıldığında dosyalar değişmedi.

## Kaynak ve lisans

- Eurostat: [hbs_str_t211](https://ec.europa.eu/eurostat/databrowser/view/hbs_str_t211/default/table), [hbs_str_t223](https://ec.europa.eu/eurostat/databrowser/view/hbs_str_t223/default/table). Türkiye verisini Eurostat'a TÜİK sağlar. Kaynak göstererek yeniden kullanım serbest (koşul sayfası 23.12.2026'da okundu: https://ec.europa.eu/eurostat/help/copyright-notice).
- TÜİK: Hanehalkı Tüketim Harcaması 2025, [bülten 58010](https://veriportali.tuik.gov.tr/tr/press/58010) (02.06.2026) ve bölgesel sonuçlar, [bülten 53958](https://veriportali.tuik.gov.tr/tr/press/53958) (16.10.2026). Kaynak göstererek yeniden kullanım serbest (https://www.tuik.gov.tr/Kurumsal/Yasal_Uyari).
- Okuma tarihi 25.12.2026. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

## Yeniden üretme

```
python analiz/yeni_konular_2_veri.py --isle      # ham tablolardan üret
python analiz/yeni_konular_2_veri.py --denetle   # tutarlılık ve ikinci okuma sınamaları
python analiz/yeni_konular_2_veri.py --indir     # Eurostat'tan yeniden indir, farkları yaz, sonra işle
```

`--indir` gerçek kaynağa karşı henüz çalıştırılmadı; yalnız yapay bir yanıtla sınandı.
