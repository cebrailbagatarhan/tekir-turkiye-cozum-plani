# CO2, sera gazı ve hava kirliliği (2026-12-15)

Türkiye, takvim paketlerindeki 18 ülke, Avrupa Birliği (27) ve Dünya için fosil CO2 (yakıt kırılımıyla), tüketim bazlı CO2, metan, N2O, toplam sera gazı, küresel ısınmaya katkı, PM2.5 maruziyeti, orman ve su stresi. **1750–2025**, toplam **85.463 satır**.

Dosyalar:
- `claude-iklim-emisyon-2026-12-15.csv` ve `.json`: veri (`note`: OWID sütun adı ya da WDI kodu)
- `ham/iklim_emisyon/`: `owid_co2_secim.csv` (seçilen bölge ve sütunlar), `wdi_cevre.csv`
- `../analiz/iklim_emisyon_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyalardan)

## Kaynaklar

- **Our World in Data CO2 veri seti** ([owid/co2-data](https://github.com/owid/co2-data)): fosil CO2 ve yakıt kırılımı, tüketim bazlı CO2 ve arazi kullanımı **Global Carbon Project**; metan, N2O, toplam sera gazı ve sıcaklık katkısı **Jones vd. (2024)**.
- **Dünya Bankası WDI:** PM2.5, orman alanı, su stresi, korunan alanlar (toplu CSV).

## Göstergeler

| Tema | Göstergeler | Bölge | Dönem |
|---|---|---:|---|
| CO2 | Fosil CO2 (toplam, kişi başı, kömür, petrol, gaz, çimento, flaring, diğer sanayi), arazi kullanımı dahil CO2, birikimli CO2, dünya payı, GSYH ve enerji başına CO2 | 21 | 1750–2025 |
| CO2 | Tüketim bazlı CO2 (toplam, kişi başı), ticarete gömülü net CO2 | 21 | 1990–2024 |
| Sera gazı | Toplam (arazi dahil/hariç), kişi başı, metan, N2O, küresel ısınmaya katkı (°C ve %) | 21 | 1850–2024 |
| Çevre | PM2.5 maruziyeti, WHO sınırını aşan maruziyet, orman alanı, su stresi, korunan alanlar | 19–21 | 1970/1990–2025 |

## Öne çıkanlar (veri, yorum değil)

| Türkiye | 1950 | 1990 | 2000 | 2024 | 2025 |
|---|---:|---:|---:|---:|---:|
| Fosil CO2 (milyon ton) | 9,4 | 155,1 | 233,4 | 467,8 | 485,9 |
| Kişi başı (ton) | 0,45 | 2,77 | 3,57 | 5,35 | 5,54 |
| Dünya payı (%) | 0,16 | 0,68 | 0,92 | 1,21 | 1,25 |
| Toplam sera gazı (milyon ton CO2e) | 100,6 | 233,4 | 320,6 | 680,0 | – |

- 2025 kişi başı fosil CO2: Türkiye 5,5, AB 5,4, Almanya 6,8, Çin 8,8, ABD 14,5, Dünya 4,7 ton.
- Türkiye 2024'te tüketim bazlı CO2 (478,1 Mt) üretim bazlıdan %2,2 fazla; yani net CO2 ithal ediyor.
- 2025'te kömürden CO2 172,8 Mt (fosil CO2'nin %36'sı). Birikimli dünya payı %0,70.
- PM2.5 ortalama maruziyet 2023: Türkiye 26,4, AB 11,0, Dünya 32,9 µg/m³ (WHO kılavuzu 5). Orman alanı %25,7'den (1990) %29,5'e (2024). Su stresi %47,9 (2022).

## Kontroller

- **Yakıt toplamı = fosil CO2:** kömür + petrol + gaz + çimento + flaring + diğer sanayi, 3.627 bölge-yılda en büyük fark 0,005 Mt.
- **`main` ile karşılaştırma:** Dünya Bankası kişi başı CO2 (EN.GHG.CO2.PC.CE.AR5, Türkiye, 25 yıl) ile en büyük fark 0,31 ton; Dünya Bankası serisi EDGAR, bu paket GCP kaynaklı.
- **Çakışma:** `main` ve açık PR #10–#36 ile çakışma yok.

## Dikkat

- 2025 CO2 değerleri Global Carbon Budget'ın ön tahminidir. Sera gazı ve tüketim bazlı CO2 2024'te bitiyor.
- 1750–1850 arası çoğu ülke için sıfır ya da çok küçük değerlerdir.
- Euro Bölgesi yerine Avrupa Birliği (27) var.
- Tarımdan metan ve N2O (PR #6 tarım paketi) FAOSTAT kaynaklı; buradaki toplamlarla tanım farkı var.
