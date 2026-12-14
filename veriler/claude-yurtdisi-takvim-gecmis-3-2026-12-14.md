# Yurt dışı takvim göstergeleri, 3. paket: sanayi üretimi ve tüketici güveni (2026-12-14)

Bu paket, ekonomik takvimde öne çıkan iki göstergenin ABD, Japonya, Birleşik Krallık, Kanada, Avustralya ve Çin için **mevcut en eski değerden** bugüne kadar olan geçmişini toplar. Tüm değerler OECD'nin kamuya açık veri servisinden alındı. Toplam **3.969 satır**.

Dosyalar:
- `claude-yurtdisi-takvim-gecmis-3-2026-12-14.csv` ve `.json`: veri (sütunlar: indicator, region, period, value, unit, status, source, source_url, note, tema)
- `ham/takvim/yurtdisi-takvim-ham8.txt`: kaynaktan okunan ham değerler
- `yurtdisi_takvim8.py`: ham dosyadan CSV/JSON üreten betik (`python3 yurtdisi_takvim8.py ham/takvim/yurtdisi-takvim-ham8.txt cikti.csv cikti.json`)

## Göstergeler ve en eski tarihler

| Gösterge | Bölge | İlk dönem | Son dönem | Satır |
|---|---|---|---|---|
| Sanayi üretimi, yıllık % | ABD | 1920 | 2025 | 106 |
| Sanayi üretimi, yıllık % | Birleşik Krallık | 1949 | 2025 | 77 |
| Sanayi üretimi, yıllık % | Japonya | 1956 | 2023 | 68 |
| Sanayi üretimi, yıllık % | Kanada | 1962 | 2025 | 64 |
| Sanayi üretimi, yıllık % | Avustralya | 1976 | 2025 | 50 |
| Tüketici güveni (aylık endeks) | ABD | 1960-01 | 2026-11 | 803 |
| Tüketici güveni (aylık endeks) | Birleşik Krallık | 1974-01 | 2026-11 | 635 |
| Tüketici güveni (aylık endeks) | Avustralya | 1974-09 | 2026-11 | 627 |
| Tüketici güveni (aylık endeks) | Kanada | 1980-01 | 2026-11 | 563 |
| Tüketici güveni (aylık endeks) | Japonya | 1982-04 | 2026-10 | 535 |
| Tüketici güveni (aylık endeks) | Çin | 1990-01 | 2026-09 | 441 |

## Kaynaklar

- **Sanayi üretimi:** OECD ana ekonomik göstergeler (DF_KEI), ölçü PRVM, faaliyet BTE (madencilik, imalat, enerji), dönüşüm GY. Endeksin yıllık ortalamasının bir önceki yıla göre yüzde değişimi.
- **Japonya sanayi üretimi:** KEI'de Japonya'nın yıllık serisi yok. OECD DF_INDSERV yıllık üretim endeksi (2015=100, 1955-2023) alınıp yıllık değişim bu çalışmada hesaplandı.
- **Tüketici güveni:** OECD DF_CLI, ölçü CCICP, genlik ayarlı (AA), OECD uyumlaştırılmış bileşik gösterge. Uzun dönem ortalaması 100; 100 üstü ortalamadan iyimser, altı kötümser.

## Dikkat edilmesi gerekenler

- **Çin sanayi üretimi yok:** OECD KEI'de Çin yok, DF_INDSERV yıllık sorgusu da boş döndü.
- **Japonya sanayi üretimi 2023'te bitiyor:** OECD endeksi 2023'e kadar; değişim takvim yılı ortalamasıyla hesaplandı, METI'nin mali yıl rakamlarından farklı olabilir.
- **Birleşik Krallık sanayi üretimi:** OECD KEI serisi ONS manşet rakamlarından ayrışabilir (örneğin 2020 için OECD -1,13%). OECD içinde tutarlı, ancak ulusal manşetle birebir karşılaştırmadan önce kontrol edilmeli.
- **Tüketici güveni bir OECD endeksidir:** Michigan, Conference Board, GfK, Westpac gibi takvimde görünen ulusal manşet endekslerle aynı ölçek değildir. Ülkeler arası karşılaştırma için uyumlaştırılmıştır; 2 ondalığa yuvarlandı.
- **Frekans:** sanayi üretimi en eski veriye ulaşmak için yıllık, tüketici güveni aylık.
- **Son değerler (tüketici güveni):** ABD 96,28 (2026-11), Japonya 98,37 (2026-10), Birleşik Krallık 98,35 (2026-11), Kanada 96,59 (2026-11), Avustralya 97,65 (2026-11), Çin 95,44 (2026-09). Altısı da uzun dönem ortalamasının altında.
- **Kontrol değerleri:** ABD sanayi 2009 = -11,40, 2020 = -7,07; Japonya sanayi 1975 = -10,99, 2009 = -21,03; Kanada sanayi 2009 = -10,99. Tüketici güveni serilerinde her ülke için başlangıç, orta ve son değerler kaynakla karşılaştırıldı.

## Önceki paketlerle çakışma

- PR #20'deki Eurostat kaynaklı sanayi üretimi ve tüketici güveni, Euro Bölgesi ve AB ülkeleri içindir; ABD/Japonya için oradaki seriler Eurostat tanımıyla gelir. Bu paketteki OECD serileri farklı kaynak ve tanım kullanır, aynı ülke için iki seri yan yana konursa karıştırılmamalı.
- Ana daldaki dosyalarda bu altı ülke için sanayi üretimi ve tüketici güveni geçmişi yok.

## Kalan işler

- Çin sanayi üretimi için OECD dışı resmî kaynak (Çin İstatistik Bürosu)
- Japonya sanayi üretiminin 2024-2025 değerleri
- Aylık TÜFE ve çeyreklik GSYH geçmişi
