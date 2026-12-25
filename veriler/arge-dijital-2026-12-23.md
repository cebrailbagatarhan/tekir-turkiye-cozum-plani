# Ar-Ge, patent, dijital beceri ve işletmelerin dijitalleşmesi veri paketi (23 Aralık 2026)

Dosyalar: `arge-dijital-2026-12-23.csv` / `.json` (19.920 satır, tema `Ar-Ge ve dijitalleşme`), ham dosyalar `ham/arge_dijital/`, betik `analiz/arge_dijital_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölgeler: TR, PL, RO, HU, DE, ES, IT, GR, CZ, BG, AB-27; MX, BR ve OECD yalnız OECD ve Dünya Bankası satırlarında. TR için on iki İBBS-1 bölgesi (yalnız dijital beceri).

Sorular: Ar-Ge'yi kim, hangi sektörde yapıyor? Harcama patente, ihracata ve verime dönüyor mu? Hangi firma hangi dijital aracı kullanıyor? Dijital beceri kimde düşük? Yapay zekâ kullanımı nerede yoğun?

## Kapsam

1. **Ar-Ge harcaması (Eurostat `rd_e_*`, 2005-2025; TR'nin son yılı 2024).** Yapan kesim, finanse eden, Ar-Ge türü, gider türü, sektör (NACE Rev. 2), firma büyüklüğü, büyüklüğe göre kamu finansmanı, ilk 5-100 firmanın payı (TR 2023-2024).
2. **Ar-Ge personeli (`rd_p_*`).** Şirket araştırmacıları sektör ve büyüklüğe göre, kadın payı, doktoralı payı, yoğunlaşma.
3. **Kamu bütçesi ve destek.** Merkezi yönetim Ar-Ge bütçesinin amaçları (`gba_nabsfin07`); doğrudan destek ve vergi teşviki (OECD RDTAX).
4. **Patent ve fikrî mülkiyet.** Avrupa Patent Ofisi başvuruları (`pat_ep_tot`, 2004-2025), PCT başvuruları ve TR için 35 teknoloji alanı (OECD, 2023'e kadar), üçlü patent ailesi (OECD MSTI), ulusal ofis patent, marka, tasarım başvuruları, fikrî mülkiyet geliri ve gideri (Dünya Bankası WDI).
5. **Yenilik anketi (`inn_cis13_*`, `inn_cis14_*`).** 2020-2022 ve 2022-2024 dönemleri: yenilik yapan firma, firma içi Ar-Ge, kamu desteği, yeni ürünün cirodaki payı, yenilik yapmama gerekçesi.
6. **Sonuç ölçüleri.** Yüksek teknoloji ihracatı (WDI), hava-uzay, elektronik ve ilaç dış ticareti (OECD MSTI), yüksek teknolojili istihdam (`htec_emp_nat2`), sektörün Ar-Ge yoğunluğu ve göreli verimi (OECD SDBS ile türetildi, ayrıntılı sektörde 2015-2022).
7. **İşletmelerde dijital araçlar (`isoc_e_*`, TR 2020-2026).** Dijital yoğunluk, yapay zekâ (tür, amaç, kullanmama nedeni), bulut, ERP/CRM/BI, veri çözümlemesi, e-ticaret, web sitesi, güvenlik; büyüklük ve sektöre göre. Robot ve 3B baskı (`isoc_eb_p3d`, 2022'de bitiyor).
8. **Bireyler.** Dijital beceri yaş, eğitim, cinsiyet, yerleşim, iş durumu ve bölgeye göre (`isoc_sk_dskl_i21` 2021-2026, `isoc_r_dskl_i` 2025-2026); üretken yapay zekâ kullanımı ve kullanmama nedeni (2025-2026); gelir dilimine göre dijital kullanım (OECD, TR'de son yıl 2025).

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşul sayfası | Bu çalışmada denetim |
|---|---|---|---|
| Eurostat (TR verisini TÜİK sağlar; patent sayılarının ana kaynağı Avrupa Patent Ofisi'dir) | Kaynak gösterilerek ticari ve ticari olmayan yeniden kullanım serbest. Sayfa, Eurostat sitesindeki bütün verinin, aksi yazılmadıkça Eurostat'a ait sayılabileceğini söylüyor. Üçüncü ülke istisnası AB, EFTA ve resmî aday ülkeleri kapsamaz; TR aday ülkedir. `pat_ep_tot` için ayrı bir koşul görülmedi. | https://ec.europa.eu/eurostat/help/copyright-notice | 23.12.2026'da okundu |
| OECD (MSTI, Patents, R&D Tax Incentives, ICT Access and Usage, SDBS) | OECD Koşulları: veri, özel koşul ya da üçüncü taraf hakkı yoksa, atıfla her amaçla kopyalanıp dağıtılabilir. | https://www.oecd.org/en/about/terms-conditions.html | Sayfa açılamadı (403); metin arama sonucundan okundu |
| Dünya Bankası WDI (patent, marka, tasarım dizilerinin üreticisi WIPO'dur) | CC BY 4.0. Kullanılan sekiz dizinin üstverisinde lisans türü tek tek "CC BY-4.0" yazıyor. | https://datacatalog.worldbank.org/public-licenses | 23.12.2026'da okundu |

- Eurostat: `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<tablo>?...`
- OECD: `https://sdmx.oecd.org/public/rest/data/<ajans>,<veri seti>,/<anahtar>?format=csv`
- Dünya Bankası: `https://api.worldbank.org/v2/country/.../indicator/...`
- Tam sorgular ve indirme zamanı `ham/arge_dijital/KAYNAKLAR.txt` içinde.

Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir; kaynak kurumlar bunlardan sorumlu değildir.

## Yöntem

- **Paylar** ulusal para tutarlarından türetildi: sektör, büyüklük, finansman, tür ve gider payı = kalem / aynı grubun toplamı. Bu satırların durumunda "(türetilmiş)" yazar ve girdilerin bayraklarını taşır.
- **Reel harcama** Eurostat'ın 2005 fiyatlı satın alma gücü standardı serisidir. Sektör serileri de genel fiyat endeksiyle arındırılmıştır; sektörün kendi fiyatı kullanılmamıştır.
- **Ar-Ge yoğunluğu** = Eurostat şirket Ar-Ge'si / OECD SDBS katma değeri (faktör maliyetiyle). **Göreli verim** = sektörün çalışan başına katma değeri / imalat ortalaması × 100. İkisi de cari fiyatlıdır, sektörler arasındaki fiyat farklarını içerir.
- **Yenilik anketinin paydası.** Eurostat'ın "yenilikçi firmalar" başlıklı tablolarındaki yüzdelerin paydası tüm firmalardır. Bu, sayılarla denetlendi: TR'de firma içi Ar-Ge yapan 9.294 firma, tüm 118.965 firmanın %7,8'i; tablo da %7,8 diyor. "Yenilikçi firmalar içinde firma içi Ar-Ge yapanlar" satırı ayrıca türetildi.
- **Eurostat `rd_e_berdindr2` sıfırları** yer tutucu olduğu için alınmadı. Gizli ve eksik bayraklı değerler (Eurostat c, n; OECD Q, M, O, L, H, K) atıldı.
- **Üçlü patent ailesinde 2021 ve sonrası** kaynakta bayraksız, ama OECD son yılları tahminle tamamladığı için durumu "tahmin" yazıldı.
- **Dosya boyutu** için karşılaştırma ülkelerinde dönem ve kırılım daraltıldı (kurallar betikte `karsilastirma_suz`). TR satırlarında yalnız sektör payı ve cari tutarın eski yılları, beceri alanlarının 2026 öncesi, patent alanlarının 2013 öncesi ve sektörde kadın payının 2022 öncesi çıkarıldı. Tümü ham dosyalardadır.

## Türkiye için öne çıkan rakamlar

1. **Harcamayı kim yapıyor (2024):** Ar-Ge harcaması GSYH'nin %1,46'sı; şirketler %0,95, üniversiteler %0,45, kamu kurumları %0,06. 2010'da şirketlerin payı %0,34, üniversitelerinki %0,36 idi. Şirketlerin reel Ar-Ge'si 2015-2024 arasında 3,02 katına çıktı.
2. **Hangi sektör (2024, şirket Ar-Ge'si içinde):** bilgisayar programlama %32,5 (2015: %25,8), diğer ulaşım araçları %15,1 (2015: %6,5), bilgisayar-elektronik-optik %10,1, motorlu kara taşıtı %7,8 (2015: %15,6). İmalatın payı %59,3'ten %49,8'a indi. Hava ve uzay aracı tek başına %11,9.
3. **Büyüklük (2024):** 250 ve üstü çalışanlı firmalar şirket Ar-Ge'sinin %65,0'ini yapıyor. Doğrudan kamu finansmanı 250 ve üstünde harcamanın %20,1'i, 10-49 çalışanlıda %2,6'sı (2015: %8,4 ve %13,3). Vergi teşviki bu orana dahil değildir.
4. **Yoğunlaşma (2024):** ilk 10 firma şirket Ar-Ge'sinin %28'ini, ilk 100 firma %51'ini yapıyor. Aynı yıl PL %23 ve %55, IT %28 ve %54, HU %36 ve %75.
5. **Patent:** Avrupa Patent Ofisi'ne Türkiye'den başvuru 2015'te 447, 2017'de 911, 2024'te 542, 2025'te 659. Uluslararası (PCT) başvuru ise 2015'te 997, 2023'te 1.863. İki ölçü farklı hızda arttı.
6. **Fikrî mülkiyet (2025):** gelir 537 milyon USD, gider 4.943 milyon USD.
7. **Göreli verim (imalat = 100):** bilgisayar programlamada 2015'te 165, 2022'de 105; diğer ulaşım araçlarında 197 ve 225.
8. **İşletmelerde yapay zekâ, 10 ve üstü çalışan (2026):** TR %13,9, AB-27 %32,5. TR'de 250 ve üstünde %36,4, 10-49'da %12,7. Programlama ve bilgi hizmetlerinde %66,5, inşaatta %6,9.
9. **Dijital beceri, temel ve üstü (2026, 16-74 yaş):** TR %37,5, AB-27 %62,3. TR'de 16-24 yaş %53,6, 65-74 yaş %5,9; yükseköğretimli %70,3, düşük eğitimli %18,0. Beş beceri alanında en düşük olan içerik üretme: TR %46,5, AB-27 %73,1.
10. **Gelir (2025, TR):** üretken yapay zekâ kullananların oranı en düşük gelirli beşte birde %6,9, en yüksekte %29,3; internet bankacılığında %38,6 ve %82,8.

## Sınırlılıklar

- **NACE sınıfı savunma sanayisi demek değildir.** C30, C303 ve C265 sivil ürünleri de kapsar. Firma, ana faaliyetine göre tek sektöre yazılır. Üç haneli kodlar TR için yalnız 2024'te var.
- **Teknoloji düzeyi payında tuzak.** `htec_sti_exp2` içinde TR'nin yüksek teknolojili imalat payı 2023'te %13,1, 2024'te %23,4. Aynı anda orta-yüksek pay %36,1'den %20,0'a iniyor. Kayma, hava ve uzay aracının ilk kez ayrı verilmesiyle aynı yıla denk gelir. Gerçek değişim gibi okunmamalı.
- **Sektör serisinde 2015 kayması.** Bilimsel Ar-Ge (M72) 2014'te şirket Ar-Ge'sinin %15,1'i iken 2015'te %2,4; elektronik aynı yıl beş kat büyüyor. Kaynak kırılma bayrağı koymamış. Sektör karşılaştırması 2015'ten başlatılmalı.
- **Patent sayan üç ölçü birbirinin yerine geçmez.** EPO sayısı başvuru sahibinin ülkesine göre ve tam sayımdır, PCT'den Avrupa aşamasına geçenleri de içerir. PCT buluşçunun ülkesine göre ve kesirlidir. Ulusal ofis sayısı yerleşiklerin başvurusudur. Başvuru, verilmiş patent ya da gelir getiren buluş demek değildir.
- **Yenilik anketinde TR'nin patent ve marka oranları kuşkulu.** 2020-2022'de TR firmalarının %15,1'i patent başvurusu bildiriyor (ES %1,7). Bu 17.605 firma demek; aynı üç yılda yerleşiklerin ulusal ofise başvurusu toplam 24.991. Satırlar pakette, ülke karşılaştırmasında kullanılmamalı.
- **İşletme anketi** 10 ve üstü çalışanlı işletmeleri kapsar. Tablolar 2026'da NACE Rev. 2.1'e geçti; 2021-2025 bölüm düzeyi değerleri Eurostat tahminidir. Dijital yoğunluk endeksinin bileşenleri yıldan yıla değişir, TR yalnız 2025 ve 2026'da var.
- **Yapay zekâ kullanmama nedenleri (işletme)** tüm işletmelerin yüzdesidir; soru, kullanmayı düşünmüş olanlara sorulur. **Bireylerde kullanmama nedenleri** 2026'da kaynakta kırılma bayraklıdır; 2025 ile karşılaştırılmamalı.
- **Dijital beceri ölçüsü** kişinin son üç ayda yaptığını söylediği işlere dayanır, sınav değildir. Beş alanın hepsinde en az temel düzey istenir. "Temel ve üstü" oranının paydası internet kullanmayanları da içerir.
- **Gelir dilimi** hanehalkı geliridir. Eurostat tablosunda TR için gelir kırılımı yok; bu yüzden OECD kullanıldı. Dijital beceri endeksi gelire göre TR için bulunamadı, onun yerine tek tek kullanım oranları var. Sıfır değerler (HU'da küçük örneklem yer tutucusu) alınmadı.
- **Büyüklük payları** bazı ülkelerde gizli hücreler nedeniyle %100'e toplanmaz. TR'de 250-499 çalışanlıda kamu payı 2021'de %11,9'a çıkıp 2022'de %0,7'ye iniyor; tek yıllık okumayın.
- **Alınamayanlar:**
  - UNESCO UIS: yeniden dağıtım koşulu bu çalışmada doğrulanmadı, alınmadı. WIPO istatistik merkezi: koşul belirsiz, doğrudan alınmadı (yalnız Dünya Bankası'nın CC BY ile yayımladıkları).
  - BR ve MX için sektör, büyüklük ve işletme aracı kırılımı yok. BR, OECD MSTI'de hiç yok.
  - `htec_trd_group4`, `htec_si_exp4` ve `isoc_e_ectss` TR içermiyor. OECD SDBS'de TR'nin iki haneli sektör katma değeri 2022'de bitiyor.
  - Bilişim uzmanı istihdamı ve firmada bilişim eğitimi depodaki beceri paketinde olduğu için alınmadı.

## Doğrulama

- Tekrar eden `(indicator, region, period)` ve boş değer yok. CSV ve JSON satır sayıları eşit. `--isle` ile yeniden üretimde iki dosyanın sha256 değerleri değişmedi.
- **Ayrı tekil sorgular:** Aşağıdaki değerler yeniden istendi, hepsi tuttu.

| Değer | Sonuç |
|---|---:|
| TR Ar-Ge / GSYH 2024 | %1,46 |
| TR şirket Ar-Ge'si 2024, toplam / programlama (J62) / hava-uzay (C303), milyon TRY | 422.307 / 137.363 / 50.374 |
| TR 250+ çalışanlı firmaların Ar-Ge'si 2024 ve kamu finansmanı, milyon TRY | 274.423 / 55.096 |
| TR EPO başvurusu 2017 ve 2024 (başvuru sahibi) | 911 / 542 |
| TR ulusal ofis patent başvurusu, yerleşikler 2024 | 10.004 |
| TR fikrî mülkiyet gideri 2025, milyon USD | 4.943 |
| TR PCT başvurusu 2023 (OECD) | 1.863,3 |
| TR üretken yapay zekâ kullanımı 2025, en düşük ve en yüksek gelir dilimi (OECD) | %6,9 / %29,3 |
| TR dijital beceri 2026, 65-74 yaş | %5,9 |

- **İkinci tablo, işletme anketi 2025 (NACE Rev. 2 tabloları):** yapay zekâ %7,41, yapay zekâyı düşünmüş olan %8,93, ERP %28,17, bulut %20,30. Paketteki NACE Rev. 2.1 değerleri 7,4, 8,9, 28,2 ve 20,3.
- **İkinci yayın, TÜİK 2026 bülteni (depodaki kayıt):** yapay zekâ kullanan girişim %14,0; pakette %13,9. Büyüklükte TÜİK 12,8 / 17,0 / 37,1, paket 12,7 / 16,7 / 36,4. Telekom ve programlamada ikisi de 63,7. Fark, sektör kapsamından gelebilir (Eurostat satırı finansı dışlar); bu doğrulanmadı.
- **Farklı payda, bireylerde üretken yapay zekâ 2026:** TÜİK bülteni %37,6, paket %34,3. Paket bütün bireyleri, TÜİK son üç ayda internet kullananları payda alıyor. Eurostat'ın aynı tablosunda internet kullananlar tabanı da %37,6 (depoda `ilostat-eurostat-2026-12-21`, `PC_IND_IU3`).
- **İki kaynak, Ar-Ge / GSYH:** OECD MSTI ile Eurostat TR serisi 2005-2024 arasında yuvarlamada aynı (20 yıl, en büyük fark 0,004 puan). OECD'nin doğrudan destek oranı (2024: %14,07) Eurostat'tan türetilen kamu payıyla aynı.
- **İki kaynak, gelir dilimi dosyası (TR 2025 toplamı):** OECD'nin iş amaçlı üretken yapay zekâ kullanımı %5,8, Eurostat'ınki %5,8. Bu karşılaştırma ilk sürümde yanlış yazılmış üç gösterge adını ortaya çıkardı; adlar OECD kod listesiyle düzeltildi ve dosya 24 Aralık'ta yeniden indirildi.
- **İç tutarlılık:** TR'de dört dijital yoğunluk düzeyinin toplamı 2026'da %100,0.
- **Depoyla ortak satır:** `ekonomi-genis-2026-12-21` içindeki Ar-Ge / GSYH 2024 (%1,46) ve yapay zekâ 2024-2025 (4,42 ve 7,41) aynı.

## Yeniden üretme

```
python analiz/arge_dijital_veri.py          # indir ve işle
python analiz/arge_dijital_veri.py --isle   # yalnız ham dosyalardan üret
```

Tarih `VERI_TARIHI` ortam değişkeniyle değişir (varsayılan 2026-12-23). Gereken paket: `pandas`.
