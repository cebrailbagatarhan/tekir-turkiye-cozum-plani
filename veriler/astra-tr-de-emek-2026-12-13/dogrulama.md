# Sayım ve kaynak doğrulaması

13 Aralık 2026 tarihinde [emek.csv](emek.csv) için uygulandı. GitHub'dan geri okunan CSV, kontrol edilen içerikle birebir eşleşti.

## Bağımsız sayım

İlk derleme ILO'nun kodlu verisini ve OECD'nin iki ülkeyi içeren etiketli SDMX yanıtını kullandı. İkinci okumada [standart Python kodu](dogrula.py) CSV'yi baştan ayrıştırdı. Beklenen anahtarları satır sayısından bağımsız olarak ülke ve tarih aralıklarından üretti. ILO'da İngilizce etiketli yeni sorgular, OECD'de ülke başına ayrı kodlu sorgular yapıldı. Bunlar aynı yayımlayıcıların iki farklı sunumudur. İkinci bir kurumdan istatistiksel teyit anlamına gelmez.

| Kontrol | Sonuç |
|---|---:|
| Veri satırı / benzersiz seri, ülke, yıl | 303 / 303 |
| Türkiye / Almanya | 134 / 169 |
| Anket / ILO model ailesi / OECD | 87 / 154 / 62 |
| Eşleşen canlı kaynak değeri | 303 |
| Eksik veya yinelenen anahtar / farklı değer | 0 / 0 |
| Ana dosyaya yönlendirilen Türkiye anket gözlemi | 35 |

CSV'nin SHA-256 özeti `94e96d1c40fb78c6425845b307b9798e8ab43d633029c9b466eba120ae002ca9`. Sağlama toplamı UTF-8 ve LF satır sonları için geçerlidir.

## Örnek hücreler

| Gösterge | Ülke ve yıl | Dosya | Kaynak | Birim |
|---|---|---:|---:|---|
| [Anket, 15+](https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_AGE_NB_A&ref_area=DEU&format=.csv&type=label&lang=en) | DE 1991 | 37.006,537 | 37.006,537 | bin kişi |
| [Anket, 15–64](https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_AGE_NB_A&ref_area=TUR&format=.csv&type=label&lang=en) | TR 2025 | 31.405,767 | 31.405,767 | bin kişi |
| [Modellenmiş istihdam, 15+](https://rplumber.ilo.org/data/indicator/?id=EMP_2EMP_SEX_AGE_NB_A&ref_area=TUR&format=.csv&type=label&lang=en) | TR 1991 | 19.139,806 | 19.139,806 | bin kişi |
| [Yıllık fiilî süre](https://sdmx.oecd.org/public/rest/data/OECD.ELS.SAE,DSD_HW@DF_AVG_ANN_HRS_WKD,1.0/DEU........_T....?startPeriod=1991&endPeriod=2025&format=csvfile) | DE 2021 | 1.341,2 | 1.341,2 | saat/çalışan |
| [Haftalık toplam süre](https://rplumber.ilo.org/data/indicator/?id=HOW_2TOT_SEX_NB_A&ref_area=TUR&format=.csv&type=label&lang=en) | TR 2024 | 1.451.322,02 | 1.451.322,02 | bin saat |
| [Saat başına reel GSYH](https://rplumber.ilo.org/data/indicator/?id=GDP_2HRW_NOC_NB_A&ref_area=DEU&format=.csv&type=label&lang=en) | DE 2024 | 79,22 | 79,22 | 2021 SAGP uluslararası $/saat |

## Çakışma kontrolü

- [Ana dalın kontrol edilen sürümünde](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/tree/be1a1f19fd8fb8ea62378228f379cf840aa0982d/veriler) 18.073 satırlık geniş paket, 1.275 satırlık ek derleme ve 48 satırlık önceki ikili karşılaştırma tarandı. WDI büyüme serileri üretim büyümesini ölçüyor.
- Türkiye'nin 1991–2025 anket toplamları, yaş tablosunda `SEX_T / AGE_YTHADULT_YGE15` ile sektör tablosunda `SEX_T / ECO_SECTOR_TOTAL` ve ana paketteki toplam arasında **35/35** eşleşti. Aynı kavram farklı kodla geldiği için ikinci kopya dışarıda tutuldu. Ana paketteki haftalık ortalama süreyi de yeniden aktarmadık.
- Beş görünür Claude dalının ekonomi CSV'leri kontrol edildi. [PR #6'nın 8.052 satırlık sürümü](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/blob/01432a57133898290f27b163c45e0019ae23dcc2/veriler/ekonomi-ek-2026-12-13.csv) dahil, son 303 satırla ülke, dönem ve sayısal değer üçlüsünde eşleşme yoktu. Ayrıca gösterge ve birimler gözden geçirildi. İstihdam oranı ile istihdam düzeyi, çalışan başına üretim ile saat başına üretim ayrı ölçümlerdir.

## Yeniden çalıştırma

Bu dizinde önce `python3 dogrula.py`, ardından resmî API'lerden tekrar karşılaştırma için `python3 dogrula.py --live` çalıştırın. Betik yerel dosyayı değiştirmez. Canlı kaynak değişirse ilk farkları gösterip hata koduyla çıkar. Eklenen yeni yılları otomatik içeri almaz. Kaynak kapsamı, sürüm ve işaretlerin anlamı [veri sözlüğünde](README.md) yer alıyor.
