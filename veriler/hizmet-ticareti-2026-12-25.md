# Hizmet ticareti (25 Aralık 2026)

Dosyalar: `hizmet-ticareti-2026-12-25.csv` / `.json` (1.183 satır, tema `Hizmet ticareti`), ham tablolar `ham/hizmet_ticareti/`, sorgu adresleri `ham/yeni_konular_2_KAYNAKLAR.txt`, betik `analiz/yeni_konular_2_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`.

Soru: Türkiye'nin hizmet fazlası hangi kalemlerden geliyor? Turizm ve taşımacılık dışında bir ihracat tabanı var mı?

## Okurken önce şunu bilin

- **Tutarlar cari milyon avrodur;** fiyat ve kur etkisi ayrılmadı.
- **2018 ile 2019 arasını karşılaştırmayın.** 2019'da yazılım ve bilgi, diğer iş hizmetleri, fikri mülkiyet ve onarım kalemleri birden katlanıyor. Bu, gerçek bir artıştan çok kapsam ya da yöntem değişikliğini düşündürür. Okunan üstveride açıklaması yok; bu bir çıkarımdır.
- **2025 Türkiye değerleri geçicidir.** Alt kalemlerin (deniz, hava, sağlık, eğitim) son yılı 2024.

## Türkiye için öne çıkan rakamlar

1. **2025'te ihracat 107,9, ithalat 52,3, fazla 55,6 milyar avro.** 2024'te fazla 56,3 milyar avroydu.
2. **İhracatın %83,5'i turizm ve taşımacılık.** Oran Yunanistan'da %82,9, İspanya'da %57,0, Polonya'da %38,0, Romanya'da %36,4.
3. **Fazlanın kaynağı bu iki kalem:** seyahat 44,7, taşımacılık 20,1 milyar avro fazla veriyor. Geri kalanların toplamı açık.
4. **Telekom, bilgisayar ve bilgi hizmetleri ihracatın %4,5'i** (4,9 milyar avro). Pay Polonya'da %17,0, Romanya'da %26,1, Bulgaristan'da %26,2. Türkiye bu kalemde 2025'te 0,9 milyar avro açık verdi.
5. **Bu kalemin 2024 ihracatında ABD'nin payı %47,2,** AB-27'nin %23,1.
6. **Fikri mülkiyet:** 0,5 milyar avro gelire karşı 4,4 milyar avro ödeme.
7. **Sağlık turizmi** ihracatı 2019'da 1,4, 2024'te 3,5 milyar avro.

## Sınırlılıklar

- Fason imalat ve inşaat ithalatı 2023 ve 2024'te kaynakta yok; toplamla alt kalemlerin farkı 374 ve 662 milyon avro.
- Seyahat ihracatında ortak ülke kırılımı kaynakta yalnız AB ve AB dışı olarak var.
- Ülke karşılaştırması sekiz ülkeyi ve seçili kalemleri kapsar.
- **Nedensellik yok.** Rakamlar düzeyi ve değişimi gösterir; nedenini göstermez.

## Doğrulama

- Alt kalemlerin toplamı, eksik iki kalem dışında, her yıl toplamla 3 milyon avro içinde tutuyor.
- Ham tablolar kaynağın yanıtından **elle aktarıldı**, çünkü hazırlayan ortamın kabuğundan kaynaklara erişim yoktu. Yedi paketteki 2.657 Eurostat hücresinin tamamı ve TÜİK'in hane harcaması bültenlerinden alınan değerler aynı gün ayrı sorgularla ikinci kez okundu; rakam farkı çıkmadı. İkinci okuma da elle yapıldı ve aynı elden çıktı. Bu okumada yalnız 30 satırın `status` etiketi düzeltildi (18'i açık işler, 12'si çalışma biçimleri).
- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ile JSON aynı. `--isle` iki kez çalıştırıldığında dosyalar değişmedi.

## Kaynak ve lisans

- Eurostat: [bop_its6_det](https://ec.europa.eu/eurostat/databrowser/view/bop_its6_det/default/table). Türkiye verisini Eurostat'a TÜİK sağlar. Kaynak göstererek yeniden kullanım serbest (koşul sayfası 23.12.2026'da okundu: https://ec.europa.eu/eurostat/help/copyright-notice).
- Okuma tarihi 25.12.2026. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

## Yeniden üretme

```
python analiz/yeni_konular_2_veri.py --isle      # ham tablolardan üret
python analiz/yeni_konular_2_veri.py --denetle   # tutarlılık ve ikinci okuma sınamaları
python analiz/yeni_konular_2_veri.py --indir     # Eurostat'tan yeniden indir, farkları yaz, sonra işle
```

`--indir` gerçek kaynağa karşı henüz çalıştırılmadı; yalnız yapay bir yanıtla sınandı.
