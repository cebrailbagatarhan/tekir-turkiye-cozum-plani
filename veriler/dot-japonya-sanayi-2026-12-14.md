# Japonya sanayi üretimi: PR #22 serisinin bugüne tamamlanması (2026-12-14)

PR #22'deki Japonya sanayi üretimi yıllık serisi 2023'te bitiyordu (kaynağı OECD DF_INDSERV yıllık endeksi; bu tablo artık güncellenmiyor, aylık seri bile 2024-03'te kalıyor). Bu paket seriyi güncel bir resmî kaynaktan Ekim 2026'ya kadar tamamlar. Toplam **1.714 satır**; şema PR #22 ile aynıdır.

Dosyalar:
- `dot-japonya-sanayi-2026-12-14.csv` ve `.json`: veri
- `ham/japonya_sanayi/oecd_kei_jpn_m_prvm_bte.csv`: OECD'den indirilen ham aylık seri
- `../analiz/japonya_sanayi_veri.py`: CSV/JSON'u üreten betik (`--isle` yalnız ham dosyadan üretir)

## Göstergeler

| Gösterge | İlk dönem | Son dönem | Satır | Durum |
|---|---|---|---:|---|
| Sanayi üretimi, yıllık % değişim | 2024 | 2025 | 2 | hesaplama (Dot); PR #22'deki 1956–2023 serisinin devamı |
| Sanayi üretimi, yıllık % değişim (aylık) | 1956-01 | 2026-10 | 850 | gerçekleşme |
| Sanayi üretim endeksi (2015=100, aylık) | 1955-01 | 2026-10 | 862 | gerçekleşme |

- **Yıllık:** 2024 −%2,85; 2025 +%0,13.
- **Aylık (son değer):** Ekim 2026 +%0,49. 2026'nın ilk 10 ayında endeks ortalaması bir önceki yılın aynı dönemine göre yaklaşık %1,8 yüksek.
- En sert aylık düşüşler: Şubat 2009 (−%33,3), Mayıs 2020 (−%23,0), Nisan 2011 (−%12,4; deprem).

## Kaynak ve yöntem

- **Kaynak:** OECD ana ekonomik göstergeler (DF_KEI), Japonya, aylık, PRVM/BTE (madencilik, imalat, elektrik-gaz-su). OECD bu seriyi Japonya Ekonomi, Ticaret ve Sanayi Bakanlığı'nın (METI) sanayi üretim endeksinden (鉱工業指数) alır. PR #22 de OECD kullanıyor.
- **METI doğrudan kullanılamadı:** METI'nin sitesi otomatik istemcilere HTTP 403 döndürüyor; engel aşılmaya çalışılmadı.
- **Yıllık 2024–2025:** KEI aylık endeksinin (mevsimsellikten arındırılmış, 2015=100) takvim yılı ortalamasının bir önceki yıla göre değişimi. PR #22'nin yöntemine en yakın hesap budur.
- **Ek kontrol (2023):** Bu yöntem 2023 için −1,51 veriyor, PR #22'deki DF_INDSERV yıllık değeri −1,41 (fark −0,10 puan). Fark, mevsimsellikten arındırılmış aylık ortalama ile yıllık ham endeks arasındaki farktan kaynaklanıyor. Daha geride fark 0,5 puana kadar çıkabiliyor (ör. 2020: −10,47'ye karşı −9,98). Bu yüzden 2024–2025 değerleri "hesaplama (Dot)" olarak işaretli.

## Dikkat edilmesi gerekenler

- **Aylık seri mevsimsellikten arındırılmış.** METI'nin manşet yıllık değişimi ham (arındırılmamış) endeksle hesaplanır; aylık değerler METI açıklamalarından birkaç puan sapabilir.
- **METI'nin mali yıl (Nisan–Mart) rakamları** takvim yılı değerlerinden farklıdır.
- **Endeks bazı 2015=100.** METI 2020=100 baza geçti; OECD seriyi 2015=100'e yeniden ölçekliyor. Değişim oranlarını etkilemez.
