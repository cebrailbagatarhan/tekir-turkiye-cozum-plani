# Türkiye ekonomik takvim göstergeleri, kalanlar: en eski veriden bugüne (2026-12-14)

PR #19 Türkiye'nin takvim göstergelerinden altısını (HICP, işsizlik, sanayi üretimi, GSYH, tüketici güveni, KKO) topladı ve kalanları listeledi. Bu paket o listedeki göstergeleri resmî kaynaklardan **en eski veriden bugüne** toplar. Toplam **8.059 satır**; şema PR #19 ile aynıdır.

Dosyalar:
- `dot-tr-takvim-kalan-2026-12-14.csv` ve `.json`: veri
- `ham/tr_takvim_kalan/`: kaynaklardan indirilen ham seriler (yalnız kullanılan sütunlar)
- `../analiz/tr_takvim_kalan_veri.py`: CSV/JSON'u ham dosyalardan üreten betik

## Göstergeler

| Takvimdeki olay | Bu paketteki seri | Kaynak (veri sahibi) | İlk | Son | Gözlem |
|---|---|---|---|---|---:|
| TÜFE (yıllık / aylık) | TÜFE (ulusal), yıllık ve aylık değişim, endeks | IMF CPI (TÜİK) | 1955-01 | 2026-10 | 2.573 |
| ÜFE (yıllık) | Yurt içi ÜFE (sanayi), yıllık değişim ve endeks | Eurostat sts_inppd_m (TÜİK) | 2000-01 | 2026-11 | 634 |
| Cari işlemler dengesi | Cari denge, mal dengesi, mal ve hizmet dengesi, çeyreklik | IMF BOP (TCMB) | 1984-Q1 | 2026-Q2 | 510 |
| Cari işlemler dengesi (aylık) | Cari denge ve mal dengesi, aylık | TCMB ödemeler dengesi dosyası | 2025-10 | 2026-10 | 22 |
| Dış ticaret dengesi, ihracat, ithalat | Mal ihracatı FOB, ithalatı CIF, denge, aylık | IMF IMTS (TÜİK) | 1960-01 | 2026-08 | 2.382 |
| TCMB rezervleri | Toplam rezervler (altın dahil) ve döviz rezervleri, ay sonu | IMF Uluslararası Likidite (TCMB) | 1950-12 | 2026-10 | 1.690 |
| Turist girişleri | Yabancı ziyaretçi sayısı ve yıllık değişim, aylık | Kültür ve Turizm Bakanlığı | 2016-01 | 2026-10 | 248 |

## Öne çıkanlar

- **TÜFE:** Ekim 2026'da yıllık %29,8. Serinin zirvesi Ocak 1995 (%125,9).
- **ÜFE:** Kasım 2026'da yıllık %28,0; zirve Ekim 2022 (%157,6).
- **Cari denge:** 2025'te 30,3 milyar dolar açık; en büyük yıllık açık 2011 (74,4 milyar dolar).
- **İhracat:** 1960'ta 320 milyon dolar, 2025'te 273,2 milyar dolar.
- **Rezervler:** en yüksek ay sonu değeri Ocak 2026 (216,0 milyar dolar); Ekim 2026'da 156,4 milyar dolar.
- **Turizm:** 2026'nın ilk 10 ayında 46,3 milyon yabancı ziyaretçi, geçen yılın aynı döneminden %2,0 az.

## Kontroller

- **TÜFE:** `main`'deki TÜİK serisiyle (`ekonomi-genis-2026-12-13.csv`, "TÜFE yıllık değişim", 2005-01'den) örtüşen 262 ayda en büyük fark 0,01 puan.
- **Cari denge:** IMF'nin çeyreklik değeri ile TCMB'nin aylık toplamı 2026-Q1'de −23.633'e karşı −23.895, 2026-Q2'de −10.915'e karşı −11.418 milyon dolar. Fark revizyondan; TCMB dosyası daha yeni (Ekim 2026 yayını).
- **Turizm:** 2024 ve 2025 ayları iki ayrı Bakanlık dosyasında (2025 yıllık bülteni, Ekim 2026 aylık bülteni) birebir aynı; betik bunu sınıyor.
- **PR #19–#24 ile çakışma yok:** bu paket yalnız yeni dosyalar ekliyor. PR #19'daki HICP ulusal TÜFE değildir; buradaki seri TÜİK'in manşet TÜFE'sidir.

## Toplanamayanlar ve nedeni

- **Merkezi yönetim bütçe dengesi:** Hazine ve Maliye Bakanlığı sitesi verileri tarayıcı uygulaması içinden sunuyor, doğrudan indirilebilir dosya bulunamadı. IMF'nin çeyreklik maliye veri seti otomatik erişime 403 döndü.
- **Konut satışları:** yalnız TÜİK'te ve TCMB EVDS'de var. TÜİK veri portalı otomatik istemcilere kapalı, EVDS API anahtarı istiyor.
- **Piyasa katılımcıları enflasyon beklentisi:** TCMB sitesinde yalnız son anketin raporu (PDF) var; geçmiş seri EVDS'de.
- Bu üçü için bir **EVDS API anahtarı** yeterli olur (anahtar ücretsiz, EVDS hesabından alınır).

## Dikkat edilmesi gerekenler

- **IMF serileri** ülkenin bildirdiği resmî veridir (TÜİK, TCMB). IMF'nin kendi bağlama ve dolar çevirisi uygulanmıştır; TCMB/TÜİK'in son revizyonlarından küçük farklar olabilir.
- **TÜFE endeksi** IMF tarafından 2025=100'e yeniden ölçeklenmiştir; TÜİK'in resmî bazı farklıdır. Değişim oranları etkilenmez.
- **Dış ticaret** genel ticaret sistemi, ithalat CIF. Ödemeler dengesindeki mal ihracatı ve ithalatı farklı tanımlıdır.
- **ÜFE** Eurostat'ta 2000'den başlıyor. TÜİK'in 1982 bazlı eski TEFE serisi bu kaynakta yok.
- **Turizm** 2016 öncesi aylık veri Bakanlığın eski bültenlerinde; bu pakete alınmadı. Yıllık değişim sütunu Dot hesaplamasıdır.
