# The Economist: "Is AI putting graduates out of work already?" grafiğinin kaynakları (2026-12-23)

Dosyalar:
- `economist-yz-mezun-2026-12-23-kaynaklar.csv`: kaynak listesi (kurum, dönem, bağlantı, koşul, desteklediği iddia).
- `economist-yz-mezun-2026-12-23.csv` / `.json`: Anthropic'in açık maruziyet verisinden 64 meslek, ortak şemada.

## Gönderi ne diyor?

[The Economist'in X gönderisi](https://x.com/TheEconomist/status/2135631590625567076), 23 Aralık 2026. Gönderide "kodlama okuyorsanız kötü haberimiz olabilir" deniyor ve bir grafik var.

- **Dikey eksen:** ABD'de yeni üniversite mezunlarının tam zamanlı istihdam oranındaki değişim, 2022-24, yüzde puan. Mezuniyetten altı ay sonra ölçülmüş.
- **Yatay eksen:** Bölümün yapay zekâya maruziyeti (düşükten yükseğe).
- **Daire büyüklüğü:** Mezun sayısı.
- **Görünen örüntü:** Maruziyet arttıkça istihdam değişimi kötüleşiyor. Bu bir ilişkidir; tek başına nedensellik göstermez.

Grafiğin kendi kaynak satırı: **Anthropic; National Association of Colleges and Employers (NACE); The Economist.**

## Okunamayan kısım

Gönderinin bağlandığı yazı açılamadı. Bu yüzden yazıda adı geçen başka kaynaklar varsa bu listede yoktur. Liste, grafiğin kaynak satırına ve o kurumların kendi sayfalarına dayanır.

## Kaynaklar

| Kaynak | Neyi destekliyor | Kim gösterdi | Koşul |
|---|---|---|---|
| NACE First-Destination, [2024](https://www.naceweb.org/job-market/graduate-outcomes/first-destination/class-of-2024) ve [2022](https://www.naceweb.org/job-market/graduate-outcomes/first-destination/class-of-2022) mezunları | Bölüme göre tam zamanlı istihdam oranı | Kurumu The Economist yazıyor; hangi panel olduğu bizim eşlememiz | Telifli, izinsiz dağıtılamaz. Veri depoya konmadı |
| Anthropic [labor_market_impacts](https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/main/labor_market_impacts) | Mesleklerin yapay zekâya maruziyeti | Kurumu The Economist yazıyor; hangi dosya olduğu bizim eşlememiz | CC BY |
| Anthropic [Aralık 2026 raporu](https://www.anthropic.com/research/economic-index-december-2026-report), Şekil 11 ve dipnot 24 | Maruziyetin mesleklerden bölümlere taşınması | Çıkarım | Bağlantı |
| Anthropic [Mart 2026 çalışması](https://www.anthropic.com/research/labor-market-impacts) | Maruziyet ölçüsünün tanımı | Çıkarım | Bağlantı |
| [ACS mikro verisi](https://www.census.gov/programs-surveys/acs/microdata.html) 2021-22 ve [O*NET](https://www.onetcenter.org/database.html) | Anthropic'in ölçüsünün altındaki veriler | Çıkarım (Anthropic'in belgelerinden) | Ayrıntı kaynak listesinde |

"The Economist" ibaresi, derginin iki veriyi kendisinin birleştirdiğini düşündürüyor. Kullandığı yöntemi ve Anthropic verisinin Mart mı Aralık mı sürümünü aldığını doğrulayamadık.

## Doğrulama: NACE panelleri

Lisans mezunları, "Standard Employment Full-time" göstergesi, 23 Aralık 2026'da panellerden okundu. Fark bizim hesabımız.

| Bölüm (CIP) | 2022 | 2024 | Fark (puan) | Grafikte yaklaşık | Sonuç |
|---|---|---|---|---|---|
| Computer Science (11.07) | %67,1 | %58,2 | -8,9 | -9 | Tutuyor |
| Information Science/Studies (11.04) | %73,1 | %62,0 | -11,1 | -14 | Tutmuyor |
| Tüm lisans mezunları | %55,6 | %51,2 | -4,4 | Grafikte yok | - |

- Grafik değerleri görselden gözle okundu, kesin değildir.
- "Information sciences" için dergi başka bir bölüm kodu ya da birleştirme kullanmış olabilir. Bu bölümde 2022 kapsamı da küçük: 487 mezun (2024'te 2.039).
- Diğer bölümler tek tek denetlenmedi.
- NACE'in 2024 PDF raporu lisans genelini %54,8 veriyor, panel %51,2. Farkın nedenini doğrulamadık; karşılaştırmada iki yıl için de panel kullanıldı.
- Panelde sonucu bilinen mezun oranı 2022'de %56,7, 2024'te %55,0. Oranlar tüm mezunları temsil etmeyebilir.

## Depodaki veri

`observed_exposure` 0 ile 1 arasındadır. Bir mesleğin görevlerinin ne kadarında Claude'un işle ilgili ve otomasyona yakın kullanımının görüldüğünü özetler; iş kaybı ölçüsü değildir.

- **Kapsam:** Grafikte adı geçen bölümlere yakın SOC grupları: finans (13-2), bilgisayar ve matematik (15), mühendisler (17-2), psikologlar (19-303), medya ve iletişim (27-30). Seçim bizim; bölüm-meslek eşlemesi değildir.
- **Tam dosya:** Kaynak sayfada `2026_12/job_exposure.csv`. Mart 2026 sürümü `2026_03/` klasöründedir.
- **Atıf:** Anthropic Economic Index, CC BY. O*NET 20.1 ve 27.2 verisi (USDOL/ETA, CC BY 4.0) içerir; Anthropic değiştirmiştir, USDOL/ETA onaylamamıştır. Bu depoda satırlar seçildi ve ortak şemaya çevrildi, değerler değiştirilmedi.

The Economist'in yazı metni ve grafik görseli ile NACE veri tabloları telif nedeniyle depoya konmadı.
