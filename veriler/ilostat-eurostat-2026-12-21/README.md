# ILOSTAT ve Eurostat: Türkiye istihdamı ve yapay zekâ kullanımı (21 Aralık 2026)

16 kamuya açık seri yeniden indirildi ve aynı serilerin Haziran–Kasım 2026'da indirilmiş önceki kopyalarıyla karşılaştırıldı.

- **ILOSTAT (TÜİK Hanehalkı İşgücü Araştırması kaynaklı), 12 seri:** meslek (ISCO-08 2 hane), sektör × meslek, işyeri büyüklüğü, istihdamdaki durum, meslek bazında ortalama kazanç, NEET, kayıt dışı istihdam (toplam, yaş, sektör, meslek), yaş × meslek istihdamı.
- **Eurostat, 4 sorgu:** `nama_10_a10` (brüt katma değer ve çalışanlara ödenen, cari TL), `isoc_eb_ai` (işletmelerde YZ kullanımı; TR ve AB-27), `isoc_ai_iaiu` (bireylerin üretken YZ kullanımı; TR ve AB-27).

## Öne çıkan

Eurostat `isoc_ai_iaiu` tablosuna 17.12.2026'da 2026 verisi eklendi:

| Gösterge | Bölge | 2025 | 2026 |
|---|---|---:|---:|
| 16-74 yaş bireylerde üretken YZ kullanımı | TR | %17,19 | %34,28 |
| 16-74 yaş bireylerde üretken YZ kullanımı | AB-27 | %32,66 | %47,85 |
| Çalışanlarda iş amaçlı üretken YZ kullanımı | TR | %10,53 | %23,73 |
| Çalışanlarda iş amaçlı üretken YZ kullanımı | AB-27 | %21,80 | %32,69 |
| İş amaçlı kullanım, ISCO 0-5 meslekler | TR | %17,16 | %34,50 |
| İş amaçlı kullanım, ISCO 6-9 meslekler | TR | %1,96 | %8,30 |

Diğer 15 seride son dönem 2025; değerler önceki kopyalarla aynı (ör. istihdam 32,57 milyon, 1-4 kişilik işyerlerinin payı %48,3, D1/B1G %36,6). ILOSTAT'ın 2026 yıllık verisi genellikle Mart ayında yayımlanır.

Uyarı: Basında TÜİK bülteni için verilen 2026 üretken YZ kullanımı %37,6; Eurostat'taki Türkiye değeri %34,28. 2025'te de benzer fark vardı (%19,2'ye karşı %17,19). Muhtemel neden tanım farkı; kullanırken hangi değerin alındığı belirtilmeli. AB-27'nin 2025 değerlerinden 32'si (eğitim düzeyi kırılımları) revize edildi; Türkiye'nin 2025 değerleri değişmedi.

## Dosyalar

- `ham/`: 16 ham dosya, kaynağın döndürdüğü biçimde.
- `temel_degerler.csv`: 25 temel gösterge; önceki ve güncel değer, dönem, durum.
- `seri_durumu.csv`: her seri için kaynak güncelleme tarihi, son dönem, satır sayısı, revize değer sayısı, indirme adresi.
- `yeni_donemler.csv`: önceki kopyada olmayan dönemlerin satırları (2.583 satır; hepsi `isoc_ai_iaiu` 2026).
- `revizyonlar.csv`: ortak dönemlerde değeri değişen satırlar (32).

Yeniden indirme: `python3 analiz/ilostat_eurostat_indir.py 2026-12-21`.

Koşullar: ILOSTAT CC BY 4.0; Eurostat kaynak gösterilerek serbest yeniden kullanım (Komisyon Kararı 2011/833/AB).
