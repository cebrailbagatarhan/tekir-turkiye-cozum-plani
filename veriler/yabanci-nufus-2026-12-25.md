# Türkiye'de yabancı nüfus (25 Aralık 2026)

Dosyalar: `yabanci-nufus-2026-12-25.csv` / `.json` (237 satır, tema `Türkiye'de yabancı nüfus`), ham tablolar `ham/yabanci_nufus/`, sorgu adresleri `ham/yeni_konular_2_KAYNAKLAR.txt`, betik `analiz/yeni_konular_2_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`.

Soru: Türkiye'de yerleşik yabancı nüfus kaç kişi, hangi ülkelerden, artıyor mu azalıyor mu?

## Okurken önce şunu bilin

- **Geçici koruma altındaki Suriyeliler dahil değildir.** TÜİK tanımı geçerli oturma ya da çalışma izni olanları, uluslararası koruma kimliği taşıyanları ve Türk vatandaşlığından çıkanlardan adres beyanı olanları sayar. Buradaki Suriyeli sayısı ülkedeki bütün Suriyeliler değildir.
- **Tarih farkı:** Eurostat 1 Ocak nüfusunu verir; TÜİK'in 31 Aralık 2024 değeri Eurostat'ta 1 Ocak 2025'tir.
- **2021 ve 2022 kaynakta yok.** 2023, eldeki yılların en yükseğidir; gerçek zirvenin yılı bu veriden kesin söylenemez.

## Türkiye için öne çıkan rakamlar

1. **Yabancı nüfus 2023'ten 2025'e azaldı:** 1.823.836'dan 1.480.547'ye; nüfusun %2,14'ünden %1,73'üne.
2. **2025 içinde yeniden arttı:** 31 Aralık 2025'te 1.519.515, bir yılda 38.968 kişi artış (TÜİK).
3. **On yılda neredeyse üç kat:** 1 Ocak 2015'te 518.279.
4. **En kalabalık gruplar (2025):** Irak 177.988 (%12,0), Afganistan 139.251 (%9,4), Almanya 115.958 (%7,8), Türkmenistan 113.762 (%7,7).
5. **2023'ten 2025'e en büyük düşüşler:** Irak 97.317, Rusya 65.297, Afganistan 46.909 kişi. Azerbaycan ve Almanya uyruklular arttı.

## Sınırlılıklar

- Uyruk kırılımı seçili 11 ülkeyi kapsar. Vatansız ve uyruğu bilinmeyenler toplamın içindedir (2025'te 539 kişi).
- Azalışın ne kadarının ülkeden ayrılma, ne kadarının vatandaşlığa geçiş ya da izin süresinin bitmesi olduğu bu veriden anlaşılmaz.
- Kayıtsız göçmenler kapsam dışıdır.
- **Nedensellik yok.** Rakamlar düzeyi ve değişimi gösterir; nedenini göstermez.

## Doğrulama

- **İkinci kurum:** Eurostat'tan hesaplanan 1 Ocak 2025 değeri (1.480.547), TÜİK bülteninden geri hesaplanan 31 Aralık 2024 değeriyle birebir aynı.
- Ham tablolar kaynağın yanıtından **elle aktarıldı**, çünkü hazırlayan ortamın kabuğundan kaynaklara erişim yoktu. Yedi paketteki 2.657 Eurostat hücresinin tamamı ve TÜİK'in hane harcaması bültenlerinden alınan değerler aynı gün ayrı sorgularla ikinci kez okundu; rakam farkı çıkmadı. İkinci okuma da elle yapıldı ve aynı elden çıktı. Bu okumada yalnız 30 satırın `status` etiketi düzeltildi (18'i açık işler, 12'si çalışma biçimleri).
- Tekrar eden `(indicator, region, period)` ve boş değer yok; CSV ile JSON aynı. `--isle` iki kez çalıştırıldığında dosyalar değişmedi.

## Kaynak ve lisans

- Eurostat: [migr_pop1ctz](https://ec.europa.eu/eurostat/databrowser/view/migr_pop1ctz/default/table). Türkiye verisini Eurostat'a TÜİK sağlar. Kaynak göstererek yeniden kullanım serbest (koşul sayfası 23.12.2026'da okundu: https://ec.europa.eu/eurostat/help/copyright-notice).
- TÜİK: Adrese Dayalı Nüfus Kayıt Sistemi Sonuçları 2025, [bülten 53899](https://veriportali.tuik.gov.tr/en/press/53899) (09.02.2026). Kaynak göstererek yeniden kullanım serbest (https://www.tuik.gov.tr/Kurumsal/Yasal_Uyari).
- Okuma tarihi 25.12.2026. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

## Yeniden üretme

```
python analiz/yeni_konular_2_veri.py --isle      # ham tablolardan üret
python analiz/yeni_konular_2_veri.py --denetle   # tutarlılık ve ikinci okuma sınamaları
python analiz/yeni_konular_2_veri.py --indir     # Eurostat'tan yeniden indir, farkları yaz, sonra işle
```

`--indir` gerçek kaynağa karşı henüz çalıştırılmadı; yalnız yapay bir yanıtla sınandı.
