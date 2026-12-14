# ABD teknoloji istihdamı ve işgücü akışları, 1976–2026

**Tekir · 14 Aralık 2026.** 24 resmî BLS serisinde **9.489 aylık gözlem** ve bu gözlemlerden türetilmiş **805 seri-yıl satırı**. Son ay seriye göre Ekim veya Kasım 2026; 2026 tam yıl değildir.

| Dosya | İçerik |
|---|---|
| [Excel](Tekir%20-%20ABD%20Teknoloji%20Istihdami%201976-2026.xlsx) | Özet, çizgi grafiği, yıllık ve aylık veriler, kapsam |
| [Aylık CSV](abd-teknoloji-aylik-1976-2026.csv) | BLS değerleri, birim, mevsimsellik, durum, kaynak dipnotu ve her seri için bağlantı |
| [Yıllık CSV](abd-teknoloji-yillik-1976-2026.csv) | Mevcut ayların ortalaması veya toplamı; ay sayısı ayrıca verilir |
| [Kapsam CSV](kapsam.csv) | İlk ve son ay, gözlem sayısı ve seri içi boşluklar |
| [İndirme betiği](fetch_tech50.py) | BLS API’den yeniden çekim: `python fetch_tech50.py hedef_klasor` |

## Bulgular

- Bilgi sektörü bordro istihdamı 1976’da ortalama 2,112 milyon, 2000’de 3,630 milyon, 2025’te 2,861 milyondu. Bu sektör yazılım ve teknoloji mesleklerinin tamamı değildir; örneğin bilgisayar sistem tasarımı (NAICS 5415) ayrı seridir.
- 2025’te bilgi sektöründe **447 bin işten çıkarma ve fesih olayı**; BLS’nin [resmî yıllık tablosundaki](https://www.bls.gov/news.release/jolts.t23.htm) mevsimsellikten arındırılmamış toplamla eşleşir. Ocak–Ekim 2025’te 365 bin, Ocak–Ekim 2026’da 519 bin olay (%42,2 artış); işe alım 775 binden 837 bine çıktı. Bu veriler tekil kişi sayısı, net istihdam değişimi veya yapay zekânın nedensel etkisi değildir.

## Yöntem ve eksikler

- [BLS CES](https://www.bls.gov/ces/) tarım dışı **bordro işlerini**; [CPS](https://www.bls.gov/cps/) anketle işsizliği ölçer. Bilgi sektörü CPS serisi arındırılmamıştır. Ekim 2025 CPS gözlemi [toplanmadı](https://www.bls.gov/cps/methods/2025-federal-government-shutdown-impact-cps.htm); boş bırakıldı. Kısmi yıllar için yıllık tahmin yapılmadı. Aylık oranların basit ortalaması resmî yıllık ağırlıklı CPS oranı yerine geçmez.
- [BLS JOLTS](https://www.bls.gov/jlt/jltfaq.htm) **Aralık 2000’den** başlar. 2000 tam yıl değildir. İşe alım, istifa ve fesih aylık akıştır, toplanır. Açık işler ay sonuna yakın bir stok ölçüsüdür, toplanmaz. Tam takvim yılı ve eş ay karşılaştırmalarında arındırılmamış (NSA) seri kullanıldı; arındırılmış (SA) seri ayrı tutuldu.
- Yarı iletken/elektronik bileşenler 1985, ayrıntılı CES serilerinin çoğu 1990, bilgi sektörü CPS 2000’de başlar. 3341 ve 3344, 334 alt gruplarıdır; toplam genişliği ölçerken yeniden eklenmez.
- Layoffs.fyi duyuru sayımları ve küresel senaryo çarpanları bu pakete alınmadı. 50 yıllık küresel teknoloji işten çıkarma veya AI kaynaklı işten çıkarma serisi gibi sunulamazlar. Gönderilen referans dosyanın kendisi yayımlanmadı.

Kaynak: U.S. Bureau of Labor Statistics, [Public Data API](https://www.bls.gov/developers/), erişim 14.12.2026. Paket seçilmiş kamu istatistikleri ve bu derlemenin hesaplarını içerir; kaynak değerler revize edilebilir.
