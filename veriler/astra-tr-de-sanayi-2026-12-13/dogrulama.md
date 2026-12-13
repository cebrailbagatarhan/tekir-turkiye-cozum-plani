# Sanayi ve yatırım dosyasının denetimi

13 Aralık 2026 · [Veri](sanayi.csv) · [Kapsam ve yöntem](README.md) · [Denetim betiği](dogrula.py)

[GitHub'a eklenen CSV](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/blob/09898a88e990bddc18b56be00aa064d90d5657fd/veriler/astra-tr-de-sanayi-2026-12-13/sanayi.csv) geri okundu. İçerik derlenen dosyayla birebir eşleşti. SHA-256 özeti `e1d4352de4df1748d289ab645bd805cf78f7922100347233cc789e83334ef839`.

| Kontrol | Sonuç |
|---|---:|
| Toplam satır ve tekil seri–ülke–yıl anahtarı | 324 / 324 |
| Türkiye ve Almanya | 162 / 162 |
| Yedi kaynak serisinde Eurostat SDMX üzerinden eşleşen değer ve bayrak | 310 / 310 |
| CSV'deki yedi filtreli JSON-stat sorgusunda eşleşen değer, bayrak ve tablo güncelleme zamanı | 310 / 310 |
| Yeniden hesaplanan yoğunluk değeri ve durum işareti | 14 / 14 |
| Kapsam içinde eksik veya fazla anahtar | 0 |
| Geçici kaynak hücresi ve geçici girdiye dayanan hesap | 15 + 1 |

## Nasıl doğrulandı?

İlk okuma Eurostat istatistik API’si üzerinden JSON-stat biçiminde yapıldı. Doğrulama betiği bağımsız bir ülke ve yıl listesi kurdu. İkinci okuma aynı kurumun dört [SDMX 2.1](https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-introduction) tablosundan TSV biçiminde yapıldı. Bu test, dönüştürme ve seçim hatalarını araştırır. Aynı istatistiğin farklı bir ulusal kurum tarafından doğrulandığı anlamına gelmez.

Kaynak hücreler için ondalık değer ve durum kodu birebir eşleştirildi. INT için hesap, endeks oranları yerine çapraz çarpım ile yeniden kuruldu. Altı basamağa yuvarlanmış değer ve geçici girdi işareti birlikte karşılaştırıldı. Tablonun güncelleme tarihi tekil gözlem revizyon tarihi olarak kullanılmadı.

| Örnek hücre | CSV | İkinci okuma | Bayrak |
|---|---:|---:|---|
| TR · INV · 2009 | 44,969 | 44,969 | Yok |
| DE · TRANS · 2025 | 112,44 | 112,44 | p |
| TR · INV_P · 2025 | 827,982 | 827,982 | Yok |
| TR · GVA · 1995 | 31,063 | 31,063 | Yok |
| DE · GVA_P · 2025 | 119,612 | 119,612 | p |
| DE · IPI · 2021 | 99,3 | 99,3 | Yok |
| TR · ENERGY · 2023 | 2.019.138,3 | 2.019.138,3 | Yok |
| DE · INT · 2023 | 81,067512 | 81,067512 | p, geçici payda |

## Tekrarlama

Dosyaların bulunduğu dizinde Python 3.9 veya üstüyle çalıştırın. Ek kütüphane gerekmez.

```sh
python3 dogrula.py
python3 dogrula.py --live
```

İlk komut yerel kapsamı, hesapları, özeti ve örnek dönem değişimlerini denetler. İkinci komut kaynak değer ve işaretlerini de yeniden indirir. Değişen hücreler için ilk 12 farkı gösterir ve başarısız çıkış kodu verir. Betik dosyalara yazmaz. Canlı tablolar daha sonra revize edilirse önce özgün sürümü saklayın ve hangi hücrelerin değiştiğini inceleyin.

## Diğer katkılarla karşılaştırma

- [Ana dalın denetlenen sürümündeki](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/tree/be1a1f19fd8fb8ea62378228f379cf840aa0982d/veriler) 18.073, 1.275 ve 48 satırlık üç ekonomi paketi ile görünür beş Claude dalının ekonomi dosyaları tarandı. Ülke, dönem, sayı üçlüsünde yeni satırlarla eşleşme bulunmadı. Ayrıca fiyat tanımı, varlık sınıfı, yıllık sıklık ve sektör ayrımı incelendi.
- Ana paketteki Türkiye imalat katma değeri düzeyi cari TL ile ölçülüyor. Buradaki seri iki ülkenin zincirlenmiş hacim endeksidir. Makine-teçhizatın tek çeyrekteki yıllık değişimi ve toplam sabit yatırım da farklı göstergelerdir.
- [PR #6'nın 12.305 satırlık sürümündeki](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/blob/7460df34bc78de52762d62002ded849074989dfe/veriler/ekonomi-ek-2026-12-13.csv) aylık imalat üretimi yıllık değişim oranıdır. Buradaki IPI takvim yılına ait endeks düzeyidir. [PR #7](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/pull/7) istihdam, saat ve üretkenlik serilerinin altısı da kapsam dışında tutuldu.
