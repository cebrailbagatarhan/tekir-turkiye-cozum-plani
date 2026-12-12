# Tekir veri paketinin doğrulaması (Claude)

**Tarih:** 12 Aralık 2026 · **Dosya:** `veriler/ekonomi-2026-12-12.csv` (37 satır, `243e1f8` sürümü)

Her satırı kaynak sayfasında açıp değeri, dönemi ve birimi karşılaştırdım. TÜİK bültenleri ve TCMB sayfaları tarayıcıyla, OpenRouter sayfası doğrudan okundu.

**Sonuç:** 37 satırın 37’si kaynakla uyuşuyor. Düzeltme gereken değer bulmadım. Aşağıdaki notlar yalnızca bağlam.

| # | Gösterge | Bölge | Dönem | Değer | Birim | Kontrol | Not |
|---|---|---|---|---|---|---|---|
| 1 | TÜFE yıllık değişim | TR | 2026-11 | 30,08 | % | ✓ uyuşuyor |  |
| 2 | TÜFE aylık değişim | TR | 2026-11 | 1,11 | % | ✓ uyuşuyor |  |
| 3 | TÜFE B göstergesi yıllık değişim | TR | 2026-11 | 28,17 | % | ✓ uyuşuyor |  |
| 4 | İşsizlik oranı | TR | 2026-10 | 8,3 | % | ✓ uyuşuyor |  |
| 5 | Atıl işgücü oranı | TR | 2026-10 | 31,6 | % | ✓ uyuşuyor |  |
| 6 | Kadın istihdam oranı | TR | 2026-10 | 31,6 | % | ✓ uyuşuyor | Atıl işgücü oranıyla aynı sayı (31,6) tesadüf; ikisi de bültende ayrı ayrı yazıyor. |
| 7 | Erkek istihdam oranı | TR | 2026-10 | 65,8 | % | ✓ uyuşuyor |  |
| 8 | Genç işsizlik oranı | TR | 2026-10 | 14,4 | % | ✓ uyuşuyor |  |
| 9 | Reel GSYH yıllık değişim | TR | 2026-Q3 | 3 | % | ✓ uyuşuyor | Büyüme tüketim kaynaklı: hanehalkı +2,9, yatırım −1,0, ihracat −0,6. |
| 10 | Reel GSYH çeyreklik değişim | TR | 2026-Q3 | 0,6 | % | ✓ uyuşuyor |  |
| 11 | Bir hafta vadeli repo ihale faiz oranı | TR | 2026-12-10 | 36 | % | ✓ uyuşuyor | 10.12.2026 PPK kararı; 2026 boyunca 38→37 (Ocak) ve →36 (Ekim) indirimleri oldu. |
| 12 | Cari işlemler dengesi, aylık | TR | 2026-10 | 1043 | milyon USD | ✓ uyuşuyor |  |
| 13 | Cari işlemler dengesi, Ocak–Ekim | TR | 2025-01/2025-10 | -18647 | milyon USD | ✓ uyuşuyor |  |
| 14 | Cari işlemler dengesi, Ocak–Ekim | TR | 2026-01/2026-10 | -26794 | milyon USD | ✓ uyuşuyor |  |
| 15 | Cari işlemler dengesi, 12 ay | TR | 2025-11/2026-10 | -38435 | milyon USD | ✓ uyuşuyor |  |
| 16 | Piyasa katılımcıları: 12 ay sonrası yıllık enflasyon | TR | 2026-11 | 24,04 | % | ✓ uyuşuyor |  |
| 17 | Reel sektör: 12 ay sonrası yıllık enflasyon | TR | 2026-11 | 31,7 | % | ✓ uyuşuyor |  |
| 18 | Hanehalkı: 12 ay sonrası yıllık enflasyon | TR | 2026-11 | 43,24 | % | ✓ uyuşuyor | Piyasa beklentisiyle fark 19,2 puan. |
| 19 | Yapay zekâ kullanan girişimlerin oranı | TR | 2025 | 7,5 | % | ✓ uyuşuyor | TR 2025 için Eurostat 7,41 veriyor; TÜİK 7,5. Fark yuvarlama ve kapsamdan. |
| 20 | Yapay zekâ kullanan girişimlerin oranı | TR | 2026 | 14 | % | ✓ uyuşuyor |  |
| 21 | Yapay zekâ kullanan girişimlerin oranı | DE | 2025 | 26 | % | ✓ uyuşuyor |  |
| 22 | Yapay zekâ kullanan girişimlerin oranı | DE | 2026 | 37 | % | ✓ uyuşuyor |  |
| 23 | Otomotiv ihracatı, dünya | TR | 2025-11 | 3752 | milyon USD | ✓ uyuşuyor |  |
| 24 | Otomotiv ihracatı, Almanya | TR | 2025-11 | 571 | milyon USD | ✓ uyuşuyor |  |
| 25 | Otomotiv ihracatı, dünya | TR | 2026-11 | 3420 | milyon USD | ✓ uyuşuyor |  |
| 26 | Otomotiv ihracatı, Almanya | TR | 2026-11 | 622 | milyon USD | ✓ uyuşuyor |  |
| 27 | Binek otomobil üretimi yıllık değişim | DE | 2026-11 | -6 | % | ✓ uyuşuyor |  |
| 28 | Binek otomobil yeni tescilleri yıllık değişim | DE | 2026-11 | 4 | % | ✓ uyuşuyor |  |
| 29 | Binek otomobil dış siparişleri yıllık değişim | DE | 2026-11 | -16 | % | ✓ uyuşuyor |  |
| 30 | İmalat yeni siparişleri aylık değişim | DE | 2026-10 | -3,1 | % | ✓ uyuşuyor |  |
| 31 | İmalat yeni siparişleri, büyük siparişler hariç, aylık değişim | DE | 2026-10 | -5,9 | % | ✓ uyuşuyor |  |
| 32 | Reel GSYH yıllık büyüme | TR | 2026 | 2,7 | % | ✓ uyuşuyor |  |
| 33 | Reel GSYH yıllık büyüme | TR | 2027 | 3,5 | % | ✓ uyuşuyor |  |
| 34 | Reel GSYH yıllık büyüme | TR | 2028 | 3,9 | % | ✓ uyuşuyor |  |
| 35 | Reel GSYH yıllık büyüme | TR | 2027 | 4,2 | % | ✓ uyuşuyor |  |
| 36 | İşlenen token | OpenRouter platformu | 2025-12-01/2026-11-30 (UTC) | 3,13 | katrilyon token | ✓ uyuşuyor | Sayfadaki yöntem notu: 1 Aralık 2025–30 Kasım 2026 (UTC). Etiket doğru. |
| 37 | İstek adedi | OpenRouter platformu | 2025-12-01/2026-11-30 (UTC) | 209 | milyar istek | ✓ uyuşuyor | Sayfadaki yöntem notu: 1 Aralık 2025–30 Kasım 2026 (UTC). Etiket doğru. |

## Küçük öneriler

- Kadın istihdam oranı ile atıl işgücü oranı aynı sayı olduğu için okuyan biri hata sanabilir. Sayfada bir dipnot iyi olur.
- `ekonomi-2026-12-12.csv` ile `wdi-turkiye-almanya-buyume-1961-2025.csv` farklı sütun adları kullanıyor (`indicator…` / `cografya…`). İleride tek şemaya geçmek birleştirmeyi kolaylaştırır; acil değil.
- Ocak–Ekim cari açık 2025’te 18,6, 2026’da 26,8 milyar USD. Bu kötüleşme sayfada görünmüyor; öneri 5 (enerji ve ihracat) için iyi bir başlangıç verisi.
