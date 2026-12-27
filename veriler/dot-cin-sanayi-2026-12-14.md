# Çin sanayi üretimi geçmişi, NBS kaynaklı (2026-12-14)

PR #22'deki yurt dışı takvim paketinde Çin'in sanayi üretimi yoktu; OECD bu seriyi yayımlamıyor. Bu paket, seriyi Çin Ulusal İstatistik Bürosu'nun (NBS) kendi yayınlarından toplar. Toplam **149 satır**; şema PR #22 ile aynıdır.

Dosyalar:
- `dot-cin-sanayi-2026-12-14.csv` ve `.json`: veri (sütunlar: indicator, region, period, value, unit, status, source, source_url, note, tema)
- `ham/cin_sanayi/`: elle okunan yıllık tablo, bülten listesi ve bülten metinlerinden okunan değerler
- `../analiz/cin_sanayi_veri.py`: CSV/JSON'u üreten betik (`python3 analiz/cin_sanayi_veri.py --isle` yalnız ham dosyalardan üretir)

## Göstergeler

| Gösterge | İlk dönem | Son dönem | Satır | Kaynak |
|---|---|---|---:|---|
| Sanayi üretimi, yıllık % değişim | 1978 | 2025 | 48 | İstatistik Yıllığı 2025, tablo 3-4; 2025 için İstatistik Bülteni (ön veri) |
| Sanayi katma değeri hacim endeksi (1978=100) | 1978 | 2024 | 47 | İstatistik Yıllığı 2025, tablo 3-5 |
| Sanayi katma değeri, büyük ölçekli işletmeler, yıllık % (aylık) | 2021-12 | 2026-10 | 54 | NBS aylık bültenleri |

- **Yıllık seri** PR #22'deki diğer ülkelerle aynı adı taşır ("Sanayi üretimi, yıllık % değişim"). Kavram: milli gelir hesaplarında sanayinin (madencilik, imalat, elektrik-gaz-su) sabit fiyatlı katma değeri. OECD'nin üretim hacim endeksine en yakın NBS serisidir; birebir aynı değildir.
- **Aylık seri** piyasa takviminde "China Industrial Production YoY" olarak izlenen göstergedir: yıllık cirosu 20 milyon yuan üzerindeki işletmelerin reel katma değeri, geçen yılın aynı ayına göre.

## Öne çıkanlar

- Yıllık ortalama büyüme (bileşik): 1979–1989 %10,3; 1990–1999 %13,2; 2000–2009 %11,1; 2010–2019 %7,4; 2020–2025 %4,9.
- En yüksek yıl 1992 (%21,0), en düşük 1981 (%1,7). 2020'de %2,0; 2022'de %2,3.
- Aylık seride en düşük değer Nisan 2022 (−%2,9, Şanghay kapanması). 2026'nın Şubat–Ekim ortalaması %5,1; 2025'te aynı dönem %5,9.

## Kaynaklar ve yöntem

- **NBS veri portalı (data.stats.gov.cn) otomatik istemcilere kapalı** (HTTP 403). Bu engel aşılmaya çalışılmadı; yalnız NBS'nin açık web sayfaları kullanıldı.
- **1978–2024:** İstatistik Yıllığı 2025'in tabloları sitede yalnız görüntü olarak var. "Industry" sütunu iki tablodan elle okundu:
  - tablo 3-4: önceki yıl = 100
  - tablo 3-5: 1978 = 100

  Her yıl için iki tablodan çıkan büyüme oranları 0,1 puan içinde tutuyor; betik bu sınamayı her çalışmada yeniden yapar. Tüm yıllar zincirlendiğinde 2024 endeksi 7.432 çıkıyor, tablo 3-5'te 7.452 (%0,3 fark, yuvarlamadan).
- **2025:** 28 Şubat 2026 tarihli İstatistik Bülteni: "全部工业增加值416826亿元，比上年增长5.8%". Statüsü "ön veri"; 2026 yıllığında revize edilebilir. 2024 için bültendeki ön değer (%5,7) yıllıktaki kesin değerle aynı.
- **Aylık:** NBS'nin Çince "en son yayımlar" arşivinde (www.stats.gov.cn/sj/zxfb/) 67 sayfa tarandı; arşivdeki en eski yayın Şubat 2023 tarihli. Aylık oran çoğunlukla bülten başlığında yazıyor. Başlığı birikimli olan üç ayda (Nisan 2022, Haziran 2023, Nisan 2026) oran bülten metninden okundu.

## Dikkat edilmesi gerekenler

- **Ocak ve Şubat ayrı yayımlanmaz.** NBS iki ayı birlikte verir; değer `YYYY-02` döneminde, notta "Ocak–Şubat birlikte" yazar.
- **1978 öncesi yok.** 1952–1977 serisi NBS'nin çevrim içi yıllıklarında yer almıyor (2005 yıllığı da 1978'den başlıyor). Basılı tarihî derlemelerden alınabilir; bu pakete eklenmedi.
- **Aylık seri Aralık 2021'den başlıyor.** Daha eski aylık bültenler NBS'nin çevrim içi arşivinde listelenmiyor.
- **Tanım farkı:** yıllık seri tüm sanayi, aylık seri büyük ölçekli işletmeler. Aynı yılın aylık ortalaması yıllık değere yakın çıkar ama eşit değildir.
- **Japonya:** PR #22'de Japonya serisi 2023'te bitiyor; bu pakette tamamlanmadı.
