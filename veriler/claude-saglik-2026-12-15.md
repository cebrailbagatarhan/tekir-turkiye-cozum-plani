# Sağlık: harcama, kapasite, ölüm hızları ve risk etkenleri (2026-12-15)

Türkiye, takvim paketlerindeki 18 ülke, Euro Bölgesi, OECD üyeleri ve Dünya için 26 sağlık göstergesi. **1960–2024**, toplam **16.771 satır**. Doğuşta yaşam beklentisi ve bebek ölüm hızı PR #30'da olduğu için alınmadı.

Dosyalar:
- `claude-saglik-2026-12-15.csv` ve `.json`: veri (`note`: WDI kodu)
- `ham/saglik/wdi_saglik.csv`: Dünya Bankası'ndan indirilen ham seri
- `../analiz/saglik_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Kaynak

Dünya Bankası WDI (toplu CSV). Alt kaynaklar: WHO Küresel Sağlık Harcamaları veri tabanı, WHO GHO, BM IGME (çocuk ölümleri), MMEIG (anne ölümleri), WHO/UNICEF aşılama tahminleri, IDF (diyabet).

## Göstergeler

| Tema | Göstergeler | Dönem |
|---|---|---|
| Harcama | Cari sağlık harcaması (GSYH %, kişi başı $, kişi başı SAGP $); kamu payı (cari sağlık harcaması %, kamu harcaması %); cepten harcama payı | 2000–2024 |
| Kapasite | Hekim, hemşire ve ebe, hastane yatağı (1.000 kişi başına); sağlık personeli eşliğinde doğum; DTP3 ve kızamık aşılama | 1960/1980–2024 |
| Sonuçlar | Beş yaş altı ve yenidoğan ölüm hızı; anne ölüm oranı; yetişkin ölüm hızı (kadın, erkek); bulaşıcı olmayan hastalıklardan erken ölüm; intihar, trafik, hava kirliliği ölüm hızı; tüberküloz; HIV | 1960–2024 |
| Risk etkenleri | Tütün kullanımı, alkol tüketimi, diyabet yaygınlığı | 2000–2024 |

## Öne çıkanlar (veri, yorum değil)

| Türkiye | İlk yıl | Son yıl | OECD üyeleri (son) |
|---|---:|---:|---:|
| Cari sağlık harcaması, GSYH % | 4,6 (2000) | 4,3 (2023) | 12,7 |
| Kişi başı sağlık harcaması, SAGP $ | 428 (2000) | 1.769 (2023) | 6.929 |
| Cepten harcama payı (%) | 28,6 (2000) | 19,0 (2023) | 13,4 |
| Hekim (1.000 kişi) | 0,3 (1960) | 2,2 (2022) | 3,4 |
| Hemşire ve ebe (1.000 kişi) | 1,5 (1993) | 3,5 (2022) | 9,5 |
| Hastane yatağı (1.000 kişi) | 1,7 (1960) | 3,1 (2023) | 4,6 (2022) |
| Beş yaş altı ölüm (1.000 doğum) | 254,7 (1960) | 9,6 (2024) | 6,7 |
| Anne ölüm oranı (100.000 doğum) | 56 (1985) | 15 (2023) | 17 |
| Tütün kullanımı, 15+ (%) | 32,8 (2000) | 31,1 (2024) | 19,4 |
| Diyabet, 20–79 yaş (%) | 7,9 (2011) | 16,5 (2024) | 10,5 |

## Kontroller

- **`main` ile karşılaştırma:** Türkiye cari sağlık harcaması (GSYH %, 24 yıl) `main`'deki WDI serisiyle aynı; en büyük fark 0,001.
- **Ölçek kontrolü:** UHC hizmet kapsama endeksi (SH.UHC.SRVS.CV.XD) indirilen dosyada 0–100 ölçeği dışında (Türkiye 1.292–4.668) çıktı; pakete alınmadı.
- **Çakışma:** `main` ve açık PR #10–#36 ile çakışma yok.

## Dikkat

- OECD üyeleri, Dünya Bankası'nın OECD toplamıdır (nüfus ya da GSYH ağırlıklı); OECD Health Statistics'teki basit ortalamadan farklı olabilir.
- Eurostat'ın Türkiye hastane yatağı ve sağlık personeli serileri (PR #9, #14) farklı tanımlıdır.
- Hava kirliliğine bağlı ölüm yalnız 2019, trafik ölümleri 2019'da, alkol 2020'de bitiyor.
