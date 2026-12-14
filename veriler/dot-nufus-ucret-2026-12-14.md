# Nüfus, demografi ve ücretler (2026-12-14)

Türkiye, takvim paketlerindeki 18 ülke ve Euro Bölgesi için demografik göstergeler (1960–2025) ve OECD ülkelerinde ortalama ücretler (1990–2025). Toplam **18.835 satır**.

Dosyalar:
- `dot-nufus-ucret-2026-12-14.csv` ve `.json`: veri (`note` sütununda WDI gösterge kodu var)
- `ham/nufus_ucret/`: kaynaklardan indirilen ham seriler
- `../analiz/nufus_ucret_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyalardan)

## Göstergeler

| Gösterge | Kaynak | Bölge | Dönem |
|---|---|---:|---|
| Nüfus, nüfus artış hızı | Dünya Bankası WDI | 20 | 1960–2025 |
| 0–14, 15–64, 65+ yaş nüfus payı; yaş ve yaşlı bağımlılık oranı | WDI | 20 | 1960–2025 |
| Toplam doğurganlık hızı, kaba doğum ve ölüm hızı, bebek ölüm hızı | WDI | 20 | 1960–2024 |
| Doğuşta yaşam beklentisi | WDI | 20 | 1960–2024 |
| Kentsel nüfus payı, net göç | WDI | 20 | 1960–2025 |
| Ortalama yıllık ücret, 2025 sabit fiyatları, SAGP ile ABD doları | OECD AV_AN_WAGE | 14 ülke + OECD ort. | 1990–2025 |

WDI'ın demografik verisi BM Nüfus Bölümü'nün Dünya Nüfus Beklentileri'ne ve ulusal istatistik kurumlarına dayanır. OECD ücret verisi yalnız OECD üyelerini kapsar (Çin, Hindistan, Brezilya, Güney Afrika, Rusya yok).

## Öne çıkanlar

- **Türkiye:** nüfus 1960'ta 28,3 milyon, 2025'te 85,9 milyon. Doğurganlık 6,38'den 1,48'e düştü (2024; yenilenme düzeyi 2,1). 65+ yaş payı %10,6; yaşam beklentisi 77,4 yıl.
- **Güney Kore'de doğurganlık 0,75** (2024), Almanya'da 1,36, Hindistan'da 1,96.
- **Ortalama yıllık ücret (SAGP, 2025 fiyatları):** Türkiye 1990'da 24.979 $, 2024'te 57.275 $; OECD ortalaması 64.040 $ (2024).

## Kontroller

- `main`'deki Türkiye nüfusu (66 yıl), doğurganlık (65 yıl) ve 65+ yaş payı (66 yıl) serileri bu paketle birebir aynı; en büyük fark 0,0005.
- **Çakışma:** PR #18–#29 ile dosya çakışması yok.

## Dikkat edilmesi gerekenler

- **WDI'ın son yılı** bazı göstergelerde BM tahminidir (ör. 2025 nüfusu); ulusal kayıtlarla (ör. TÜİK ADNKS) küçük farklar olabilir.
- **OECD ücreti** tam zamanlı eşdeğer çalışan başına milli hesaplar ücret toplamından hesaplanır; asgari ücret ya da medyan ücret değildir. Türkiye serisi 2024'te bitiyor.
- **Euro Bölgesi** WDI'daki EMU toplamıdır (güncel üyelik).
