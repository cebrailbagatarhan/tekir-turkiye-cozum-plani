# Eğitim: okullaşma, tamamlama, PISA ve okullaşma yılı (2026-12-15)

Türkiye, takvim paketlerindeki 18 ülke, Euro Bölgesi, OECD üyeleri ve Dünya için eğitim göstergeleri (kaynakta varsa). **1870–2025**, toplam **12.111 satır**.

Dosyalar:
- `claude-egitim-2026-12-15.csv` ve `.json`: veri (`note`: WDI kodu ya da OWID grafik adı)
- `ham/egitim/`: `wdi_egitim.csv` ve OWID'den indirilen yedi dosya (PISA, UNDP, Barro-Lee, LAYS)
- `../analiz/egitim_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyalardan)

## Kaynaklar ve göstergeler

| Tema | Göstergeler | Kaynak | Bölge | Dönem |
|---|---|---|---:|---|
| Okullaşma | Okul öncesi, ilkokul, ortaöğretim, yükseköğretim brüt; ilkokul ve ortaöğretim net; cinsiyet eşitliği endeksi; okul dışındaki çocuklar | WDI (UNESCO UIS) | 19–22 | 1970–2025 |
| Tamamlama ve eğitim düzeyi | İlkokul ve ortaokul tamamlama; 25+ yaşta en az lise, en az lisans; okur-yazarlık; zorunlu eğitim süresi | WDI (UNESCO UIS) | 12–22 | 1970–2025 |
| Kaynaklar | Öğretmen başına öğrenci (ilk, orta); kamu eğitim harcaması (GSYH %, kamu harcaması %) | WDI | 21–22 | 1970–2025 |
| Öğrenme düzeyi | PISA ortalama puanı (matematik, okuma, fen); öğrenmeye göre düzeltilmiş okullaşma yılı (LAYS) | OECD PISA; Dünya Bankası HCI (OWID üzerinden) | 16–19 | 2000–2025 |
| Okullaşma yılı | Ortalama (25+) ve beklenen okullaşma yılı; uzun dönem ortalama okullaşma yılı (15–64) | UNDP İGE; Barro-Lee, Lee-Lee (OWID üzerinden) | 20 | 1870–2025 |

PISA'da Çin, Hindistan, Güney Afrika, Euro Bölgesi ve Dünya yok.

## Öne çıkanlar (veri, yorum değil)

| Türkiye, PISA | 2003 | 2012 | 2015 | 2018 | 2022 | 2025 | OECD 2025 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Matematik | 423 | 448 | 420 | 454 | 453 | 462 | 463 |
| Okuma | 441 | 475 | 428 | 466 | 456 | 472 | 461 |
| Fen (2006–) | 424 | 463 | 425 | 468 | 476 | 494 | 482 |

- Ortalama okullaşma yılı (25+): 1990'da 4,5, 2025'te 9,4. Beklenen okullaşma yılı 8,6'dan 18,8'e.
- Yükseköğretim brüt okullaşma %105,9 (2023); 25+ yaşta en az lisans mezunu %21,9 (2023).
- Okul öncesi brüt okullaşma 1971'de %0,2, 2020'de %39,7. İlkokulda öğretmen başına öğrenci 37,8'den (1971) 17,0'a (2017).

## Kontroller

- **`main` ile karşılaştırma:** Türkiye yükseköğretim brüt okullaşma (51 yıl) ve kamu eğitim harcaması (12 yıl) `main`'deki WDI serileriyle aynı; en büyük fark 0,001 (yuvarlama).
- **Çakışma:** `main` ve açık PR #10–#36 ile çakışma yok. PR #11'deki Türkiye–Almanya PISA gözlemleri alt kırılımlı (cinsiyet, yeterlik düzeyi); burada yalnız ortalamalar var.

## Dikkat

- **Barro-Lee/Lee-Lee** serisinde 2010 sonrası (2015, 2020) projeksiyondur; `status` sütununda "projeksiyon" yazar.
- **UNDP 2025** değerleri Türkiye'de 2024 ile aynı; UNDP güncellemesi tahmine dayalı olabilir.
- Brüt okullaşma, yaş dışı öğrenciler nedeniyle %100'ü aşabilir.
- Dünya Bankası'nın EdStats (Barro-Lee, PISA, HCI) uç noktası indirme sırasında zaman aşımına düştüğü için bu seriler OWID üzerinden alındı.
