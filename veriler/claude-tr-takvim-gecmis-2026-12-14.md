# Türkiye ekonomik takvim göstergeleri: en eski veriden bugüne (14.12.2026)

Bu paket, ekonomik takvimlerde (ör. investing.com) Türkiye için yayımlanan ana göstergelerin **mümkün olan en eski tarihten bugüne** tam geçmişini resmî kaynaktan toplar. Takvim sitesinden toplu veri çekilmedi; aynı göstergelerin resmî yayıncısı kullanıldı (Eurostat'ın TÜİK'ten aldığı TR serileri).

Dosyalar: `claude-tr-takvim-gecmis-2026-12-14.csv` ve `.json` (1.533 satır). Sütunlar diğer paketlerle aynı: indicator, region, period, value, unit, status, source, source_url, note, tema.

## Göstergeler

| Takvimdeki olay | Bu paketteki seri | Kaynak | İlk dönem | Son dönem | Gözlem |
|---|---|---|---|---|---|
| TÜFE (yıllık) | Uyumlaştırılmış TÜFE (HICP), yıllık değişim | Eurostat prc_hicp_manr + prc_hicp_minr | 1997-01 | 2026-10 | 358 |
| İşsizlik oranı | İşsizlik oranı, mevsimsellikten arındırılmış | Eurostat une_rt_m | 2005-01 | 2026-09 | 261 |
| Sanayi üretimi (yıllık) | Sanayi üretimi B-D, takvim etkisinden arındırılmış, yıllık değişim | Eurostat sts_inpr_m | 1987-01 | 2026-09 | 477 |
| GSYH (yıllık) | Reel GSYH, önceki yılın aynı çeyreğine göre | Eurostat namq_10_gdp | 1996-Q1 | 2026-Q2 | 122 |
| Tüketici güveni | Tüketici güven göstergesi (AB ölçeği, denge) | Eurostat ei_bsco_m | 2007-05 | 2026-11 | 235 |
| Kapasite kullanım oranı | İmalat KKO (çeyreklik) | Eurostat ei_bsin_q_r2 | 2007-Q1 | 2026-Q4 | 80 |
| TCMB faiz kararı | 1 hafta repo, karar tarihleri | TCMB | 20.05.2010 | 23.10.2026 | ana dalda zaten var |

## Dikkat edilecekler

- **HICP ulusal TÜFE değil.** Eurostat'ın TR için HICP'si TÜİK'in manşet TÜFE'sinden yöntem olarak ayrılır (Eurostat "tanım farklı" bayrağı). Değerler yakındır ama aynı değildir. 2025-12'ye kadar eski set (prc_hicp_manr), 2026 ayları yeni ECOICOP 2 setinden (prc_hicp_minr); 2025-12 iki sette de 30,9 olduğu için seri kesintisiz uzar.
- **İşsizlik** Eurostat tanımıyla 15-74 yaştır; TÜİK manşeti 15+ yaştır. 2007-01 ve 2014-01'de seride kırılma var (notta işaretli).
- **Tüketici güveni** AB Komisyonu ölçeğinde net dengedir (0 nötr). Takvim sitelerinde görülen TÜİK endeksi 100 tabanlıdır; seviyeler doğrudan karşılaştırılamaz, yön benzerdir.
- **KKO** çeyrekliktir; TCMB'nin aylık KKO'su sıklık bakımından farklıdır.
- Sanayi üretiminde 2005 Ekim-Aralık değerleri (27,5 / 26,8 / 23,8) kaynakta böyle yayımlandığı için aynen aktarıldı.

## Çakışma kontrolü (ana dal, 74de1ce)

- TCMB repo karar tarihleri (58 karar) `ekonomi-genis-2026-12-13.csv` içinde birebir mevcut, bu yüzden bu pakete **eklenmedi**.
- Kısa pencereli eş seriler var ve değerler tutuyor: HICP genel 2024-01–2026-10 (34 dönem), reel GSYH 2018-Q1–2026-Q2 (34), sanayi üretimi B-D 2022-01–2026-09 (57), tüketici güveni 2022-01–2026-11 (59). Hepsinde çakışan dönemlerde fark **0**. Bu paket aynı serilerin en eski tarihten başlayan uzun halini getirir.
- Aylık işsizlik ana dalda ILOSTAT'tan 15+ yaş, 2014-01'den beri var; buradaki Eurostat 15-74 yaş serisi 2005'e iner ve tanım olarak farklıdır.

## Henüz toplanmayanlar

Ulusal TÜFE'nin uzun geçmişi (TÜİK/EVDS), ÜFE, cari işlemler dengesi, dış ticaret dengesi, ihracat ve ithalat, bütçe dengesi, konut satışları, turist sayısı, TCMB rezervleri, piyasa katılımcıları enflasyon beklentisi, reel kesim güven endeksi. İSO imalat PMI özel bir yayındır, resmî kaynakta tam geçmişi yok.

Üretim betiği: `tr_takvim5.py` (ham satırlar Eurostat JSON API'den okunup sayı kontrolüyle doğrulandı).
