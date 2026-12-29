# Enerji ve elektrik üretimi (2026-12-15)

Türkiye, takvim paketlerindeki 18 ülke, Avrupa Birliği (27) ve Dünya için elektrik üretiminin kaynaklara göre dağılımı, elektrik talebi, karbon yoğunluğu ve birincil enerji tüketimi. **1900–2025**, toplam **67.435 satır**.

Dosyalar:
- `claude-enerji-elektrik-2026-12-15.csv` ve `.json`: veri (`note`: OWID sütun adı)
- `ham/enerji_elektrik/owid_enerji_secim.csv`: OWID'den indirilen ham veri (yalnız seçilen bölge ve sütunlar)
- `../analiz/enerji_elektrik_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Kaynak

Our World in Data enerji veri seti ([owid/energy-data](https://github.com/owid/energy-data)). Elektrik üretimi 2000 sonrası **Ember**, öncesi **Energy Institute Statistical Review**; birincil enerji 1965 sonrası Energy Institute. Fosil dışı kaynakların birincil enerjisi "ikame yöntemi"yle hesaplanır.

## Göstergeler

| Tema | Göstergeler | Bölge | Dönem |
|---|---|---:|---|
| Elektrik | Toplam üretim; kömür, doğal gaz, petrol, nükleer, hidro, rüzgâr, güneş, biyoenerji, diğer yenilenebilir, yenilenebilir toplam, düşük karbonlu, fosil toplam (TWh ve üretimdeki %) | 21 | 1965/1985–2025 |
| Elektrik | Talep, kişi başı talep ve üretim, net ithalat, karbon yoğunluğu (g CO2e/kWh), elektrik sektörü sera gazı | 20–21 | 1990/2000–2025 |
| Birincil enerji | Toplam ve kaynaklara göre tüketim (TWh ve %), kişi başı tüketim, GSYH başına enerji, elektriğin payı | 20–21 | 1965–2024 |
| Üretim | Kömür, petrol, doğal gaz üretimi (TWh) | 21 | 1900–2024 (petrol, gaz 2016'da bitiyor) |

## Öne çıkanlar (veri, yorum değil)

| Türkiye | 2000 | 2010 | 2020 | 2024 | 2025 |
|---|---:|---:|---:|---:|---:|
| Elektrik üretimi (TWh) | 124,4 | 211,2 | 302,0 | 341,2 | 353,9 |
| Kömür payı (%) | 30,7 | 26,1 | 35,2 | 35,6 | 34,3 |
| Doğal gaz payı (%) | 37,4 | 46,5 | 22,5 | 18,5 | 22,1 |
| Hidro payı (%) | 24,8 | 24,5 | 25,8 | 21,9 | 16,2 |
| Rüzgâr payı (%) | 0,0 | 1,4 | 8,1 | 10,7 | 11,1 |
| Güneş payı (%) | 0,0 | 0,0 | 3,7 | 7,5 | 10,5 |
| Yenilenebilir payı (%) | 25,1 | 26,4 | 42,2 | 45,6 | 43,3 |
| Karbon yoğunluğu (g CO2e/kWh) | 574 | 525 | 482 | 470 | 475 |

- 2025'te hidro payı 5,7 puan düştü; rüzgâr ve güneşteki artışa rağmen yenilenebilir payı geriledi, yerini gaz aldı.
- 2025 karbon yoğunluğu: Türkiye 475, Dünya 458, AB 210, Almanya 330, Çin 525 g CO2e/kWh.
- Kişi başı elektrik talebi 2025: Türkiye 4.014 kWh, AB 6.180 kWh.
- Birincil enerjide fosil payı 2024'te %80,2 (2000'de %89,9).

## Kontroller

- **Kaynak toplamı = toplam üretim:** kömür + gaz + petrol + nükleer + hidro + rüzgâr + güneş + diğer yenilenebilir, 2004 sonrası bütün bölge-yıllarda toplamla %1 içinde. 1985–2003 arasında bazı bölgelerde (AB, ABD, Japonya, Güney Afrika vb.) kaynak kırılımı eksik olduğu için toplam daha büyük.
- **Birincil enerji:** fosil + düşük karbonlu = toplam; en büyük fark %2,6.
- **`main` ile karşılaştırma:** Dünya Bankası'nın yenilenebilir elektrik payı (EG.ELC.RNEW.ZS, Türkiye, 22 yıl) ile en büyük fark 0,31 puan. Eurostat brüt elektrik üretimi (PR #15) Türkiye 2024'te 354,6 TWh, burada 341,2 TWh (%3,8 fark; Ember ile Eurostat'ın tanım ve kaynak farkı).
- **Çakışma:** `main` ve açık PR #10–#36 ile çakışma yok (`git merge-tree`).

## Dikkat

- Euro Bölgesi yerine Avrupa Birliği (27) var; OWID'de Euro Bölgesi toplamı yok.
- 2025 elektrik verisi Ember'in ilk tahminidir; birincil enerji 2024'te bitiyor.
- "Birincil enerjideki pay, sıvı biyoyakıt" yalnız ulaştırma yakıtlarıdır; elektrikteki "biyoenerji" katı biyokütleyi de kapsar.
