# Eğitim ile iş arasındaki uyum ve beceriler veri paketi (23 Aralık 2026)

Dosyalar: `beceri-uyum-2026-12-23.csv` / `.json` (19.392 satır, tema `Eğitim-iş uyumu`), ham dosyalar `ham/beceri_uyum/`, betik `analiz/beceri_uyum_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölgeler: TR, PL, RO, HU, DE, ES, IT, GR, CZ, BG, AB-27. Yeni mezunların toplam istihdam oranında ayrıca AB'nin öteki 18 üyesi ve Kuzey Makedonya (MK) var (2019–2025). OECD satırlarında ayrıca MX, BR ve OECD ortalaması, ILOSTAT satırlarında MX ve BR var.

Paket beş soruyu ölçmek için kuruldu: Diploma işe ve gelire ne kadar dönüyor? Mezunlar işlerinin gerektirdiğinden fazla mı eğitimli? Hangi alanın mezunları iş buluyor? Yetişkinler sonradan öğreniyor mu? İşverenler eğitim veriyor mu?

## Kapsam

1. **Eğitime göre istihdam ve işsizlik (Eurostat `lfsa_ergaed`, `lfsa_urgaed`, `lfsq_*`).** 25-29, 25-64 ve 55-64 yaş; TR 2006–2025, çeyreklik 2021-Q1–2026-Q2 (arındırılmamış).
2. **Yeni mezunlar (`edat_lfse_24`, `edat_lfse_25`).** Mezuniyetten 1-3 yıl ve 5 yıldan çok sonra istihdam ve işsizlik, 20-34 yaş; TR 2006–2025.
3. **Ne eğitimde ne işte olan gençler (`edat_lfse_20`, `edat_lfse_21`).** 15-29 ve 25-34 yaş, eğitim düzeyi ve çalışma isteği.
4. **Fazla eğitimlilik.** Eurostat oranı (`lfsa_eoqgan2`, TR 2008–2025, yaş, cinsiyet, sektör) ve ILO'nun normatif ölçüsü (TR 2021–2025).
5. **2024 gençler modülü (`lfso_24match*`).** Kişinin kendi beyanıyla eğitim düzeyi, alan ve beceri uyumu, 15-34 yaş; tek yıl.
6. **Alana göre sonuçlar.** TÜİK Yükseköğretim İstihdam Göstergeleri (kayıtlı istihdam oranı, ilk iş bulma süresi, kendi alanında çalışma; 2022–2025), OECD (istihdam ve işsizlik, TR yalnız 2016).
7. **Mezun sayıları (`educ_uoe_grad02`, `educ_uoe_grad03`).** Alan, düzey ve cinsiyete göre, 2014–2024. Bilişim, işletme, sağlık ve refah ile öğretmenlikte yedi dar alan (`Mezun sayısı, dar alan: ...`) ayrıca verildi.
8. **Kazanç.** OECD göreli kazanç (TR 2012–2024), ILOSTAT eğitime göre aylık kazanç (TR 2005–2025), Eurostat kazanç yapısı (TR 2006, 2010, 2014 ve 2018). Eğitime göre kayıt dışılık (ILOSTAT).
9. **Yetişkin eğitimi.** Son dört hafta (`trng_lfse_*`, yıllık) ve son 12 ay (`trng_aes_*`; 2007, 2011, 2016, 2022): katılım, işveren desteği, sağlayıcı, süre, engeller.
10. **Bilişim.** Bilişim uzmanı istihdamı (`isoc_sks_*`), bilişim eğitimi almış kişiler (`isoc_ski_*`, TR 2009–2024), çalışanına bilişim eğitimi veren işletmeler (`isoc_ske_itts`, `isoc_e_sp_*`; 2026'ya kadar), meslek ayrıntısı (`lfsa_egai2d`).

| Kaynak etiketi | Satır |
|---|---:|
| Eurostat | 6.856 |
| Eurostat (TR verisi TÜİK) | 6.454 |
| OECD Education at a Glance | 1.861 |
| Eurostat (UNESCO-OECD-Eurostat ortak derlemesi) | 1.775 |
| ILOSTAT (TÜİK işgücü anketi) | 1.032 |
| OECD Education at a Glance (TR verisi TÜİK) | 899 |
| ILOSTAT | 397 |
| TÜİK Yükseköğretim İstihdam Göstergeleri | 118 |

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşul sayfası | Bu çalışmada denetim |
|---|---|---|---|
| Eurostat (TR verisini TÜİK sağlar) | Kaynak gösterilerek ticari ve ticari olmayan yeniden kullanım serbest. Üçüncü ülke istisnası AB, EFTA ve resmî aday ülkeleri kapsamaz; TR aday ülkedir. | https://ec.europa.eu/eurostat/help/copyright-notice | 23.12.2026'da okundu |
| ILOSTAT | CC BY 4.0 (3 Mayıs 2023'ten beri yayımlanan veri tabanları ve setleri) | https://www.ilo.org/rights-and-permissions | 23.12.2026'da okundu |
| OECD | Veri, başka yerde ek kısıt belirtilmemişse, atıfla ticari kullanım dahil her amaçla kopyalanıp dağıtılabilir. | https://www.oecd.org/en/about/terms-conditions.html | Sayfa açılamadı (403). Metin arama sonucunda okundu |
| TÜİK | "Yayınlarımızdan veya veri tabanlarımızdan elde edilen verilerin, kaynak gösterilmek suretiyle herhangi bir izine gerek duymaksızın yeniden kullanımı mümkündür." | https://www.tuik.gov.tr/Kurumsal/Yasal_Uyari | 23.12.2026'da okundu |

- Eurostat: `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<tablo>?...`
- OECD: `https://sdmx.oecd.org/public/rest/data/OECD.EDU.IMEP,DSD_EAG_LSO_EA@DF_LSO_...`
- ILOSTAT: `https://rplumber.ilo.org/data/indicator/?id=...`
- Tam sorgular ve indirme zamanı `ham/beceri_uyum/KAYNAKLAR.txt` içinde.
- **TÜİK satırları ikinci elden okundu.** `ham/beceri_uyum/tuik_yuksekogretim_istihdam.csv` 2023, 2024 ve 2025 bültenlerinin alomaliye.com'daki yeniden yayımından derlendi; adres her satırda. TÜİK veri portalının tabloları tarayıcı dışında açılmıyor, resmî SDMX servisi anahtar istiyor. Yalnız rakamlar alındı, sitenin metni alınmadı.

Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir; kaynak kurumlar bunlardan sorumlu değildir.

## Yöntem

- **Fazla eğitimlilik oranı (Eurostat):** Yükseköğretim mezunu (ISCED 5-8) çalışanlardan ISCO 4-9 ana gruplarında (büro, hizmet ve satış, tarım, zanaat, operatör, nitelik gerektirmeyen işler) çalışanların payı. Tanım [Eurostat açıklama sayfasında](https://ec.europa.eu/eurostat/statistics-explained/index.php/Migrant_integration_statistics_-_over-qualification) okundu.
- **ILO normatif ölçüsü (türetilmiş):** Uyumsuz çalışan sayısı / aynı eğitim düzeyindeki toplam çalışan. Her meslek grubuna bir eğitim düzeyi atanır. Eurostat oranından yüksek çıkar; iki sayı birbirinin yerine kullanılmamalı.
- **2024 gençler modülü** kişiye sorar: eğitimi, alanı ve becerisi bugünkü ya da son işine uyuyor mu? Çalışmayan ama daha önce çalışmış olanlar da kapsamdadır.
- **TÜİK kayıtlı istihdam oranı** idari kayıttır: mezunların kayıtlı (sigortalı) çalışan payı. Anketteki istihdam oranından farklıdır. "Kendi alanında çalışma" yalnız SGK 4/A ücretlilerini kapsar.
- **Göreli kazanç (OECD):** Lise mezunlarının ortalama kazancı 100 alınır. ILOSTAT oranı (türetilmiş) aylık ortalama ya da medyan kazancın lise dengi grubunkine bölümüdür, 15 yaş üstü ücretlileri kapsar.
- **Bilişim eğitimlilerin işsizlik oranı (türetilmiş):** `isoc_ski_itemp` işsiz / işgücü.
- **Durum alanı** kaynak bayrağını izler (seri kırılması, düşük güvenilirlik, tanım farklı, tahmin, geçici). Türetilen satırlar girdilerin bayraklarını taşır. Gizli ve eksik bayraklı değerler atılır.
- Dosya boyutu için yıllık Eurostat serilerinde TR dışındaki ülkeler 2019'dan başlar, cinsiyet ve yaş kırılımlarının bir bölümü de yalnız TR için tutuldu. Ayıklanan değerlerin bir kısmı ham dosyadadır.

## Türkiye için öne çıkan rakamlar

1. **Eğitime göre istihdam, 25-64 yaş, 2025:** yükseköğretim %75,0, lise dengi %62,2, en fazla ortaokul %48,6. AB-27: %88,1, %78,5, %58,9. Kadınlarda TR %62,8, %37,0, %28,8.
2. **Eğitime göre işsizlik, 25-64 yaş, 2025:** yükseköğretim %7,1, lise dengi %8,0, en fazla ortaokul %7,0. AB-27: %3,6, %4,8, %10,9.
3. **Yeni yükseköğretim mezunları (1-3 yıl, 20-34 yaş) istihdam oranı, 2025:** %66,6 (erkek %77,7, kadın %58,4). AB-27 %86,9. AB'nin 27 üyesi içinde en yakını Yunanistan, %66,9; Kuzey Makedonya %66,2. 2006'da TR %66,1, 2020'de %56,4.
4. **Fazla eğitimlilik oranı, 20-64 yaş, 2025:** %36,1 (erkek %38,4, kadın %33,0). AB-27 %21,4, ES %34,0, GR %31,4. 20-34 yaşta %41,1. ILO ölçüsü %49,3.
5. **Kendi beyanı, 15-34 yaş, 2024:** yükseköğretim mezunlarının %29,4'ü eğitiminin işinden yüksek olduğunu söylüyor (AB-27 %21,1).
6. **Göreli kazanç (lise = 100), 25-64 yaş, OECD:** 2012'de 190,8, 2022'de 150,7, 2024'te 155,4; OECD ortalaması 2024'te 154,3. ILOSTAT ortalama aylık kazanç oranı 2012'de 180,9, 2021'de 152,7, 2025'te 167,0.
7. **Alana göre kayıtlı istihdam, lisans mezunları, 2025 (TÜİK):** sağlık %84,5, mühendislik %82,1, bilişim %76,7 (2023'te %79,6), eğitim %75,4, tüm alanlar %73,9 (2023'te %75,6).
8. **Yetişkin eğitimi, 25-64 yaş:** son dört haftada %7,5 (2025; AB-27 %13,7), son 12 ayda %21,7 (2022; AB-27 %46,6). Çalışanlarda işveren destekli işle ilgili eğitim %21,3 (AB-27 %43,2).
9. **Bilişim:** uzman istihdamı 2022'de 473,9 bin, 2025'te 522,3 bin (istihdamın %1,6'sı, AB-27 %5,0). Çalışanına bilişim eğitimi veren 10+ çalışanlı işletmeler 2022'de %16,2, 2026'da %13,0 (AB-27 %21,7).

## Sınırlılıklar

- **Seri kırılmaları:** TR işgücü anketinde 2014 ve 2021 kırılma bayraklıdır. 2021 öncesi ve sonrası düzeyler doğrudan karşılaştırılmamalı. 2016 yetişkin eğitimi anketinde eğitim düzeyi ve işle ilgili eğitim satırları da bayraklı.
- **Fazla eğitimlilik bir meslek ölçüsüdür, beceri ölçüsü değildir.** ISCO 4-9'daki her işin yükseköğretim istemediğini varsayar. Kişinin becerisini ya da ücretini ölçmez.
- **Kendi beyanı, meslek ölçüsü ve idari kayıt farklı kitleleri sayar;** birbirini doğrulamaz, tamamlar.
- **OECD'nin TR alan verisi yalnız 2016'dadır.** Daha yeni alan karşılaştırması için TÜİK idari serisi kullanıldı; bülten metni yalnız ilk beş alanı ve en düşük uyumlu alanı veriyor, geri kalan alanlar yok.
- **TÜİK serisinin 2022 bülteni alınmadı.** Lisans kayıtlı istihdamı o bültende %71,7, bir sonraki bültende aynı yıl için %75,1. Eski ve yeni bültenler karşılaştırılmamalı.
- **ILOSTAT lisans ve yüksek lisans kazançları alınmadı.** 2025'te lise dengi = 100 iken lisans 122,3, yüksek lisans 167,8, toplam yükseköğretim 167,0. Lisans mezunları çoğunlukken bu üç sayı bir arada tutmuyor; düzey kodlaması belirsiz.
- **Mezun sayılarında alan kodları kaydı.** Lisans bilişim alanındaki (F06) artışın çoğu disiplinlerarası programlardan (F068) geliyor: 2018'de 0, 2020'de 4.360, 2024'te 5.476. İşletme altındaki disiplinlerarası grup (F048) 2019'da 7.152 iken 2020'de 0. Dar tanım (F061) 2018'de 918, 2024'te 2.704. Yükseköğretim toplamında okul öncesi öğretmenliği (F0112) 2018'de 27.580'den 2019'da 6.459'a inerken çocuk bakımı (F0922) 23'ten 25.781'e çıktı. Bu yüzden "sağlık ve refah" payındaki artış yalnız sağlıktan değil; 2024'te yalnız sağlık (F091) mezunların %14,2'si, geniş alan %23,7'si.
- **OECD kazanç serilerinde uç değerler ve bayraksız sıçramalar var.** Kaynakta 2015'te medyanın üstünde kazanan mezun kadın payı %29,8 (2014: %81,1, 2016: %72,3) ve 2012'de tam zamanlı çalışan mezun kadınların göreli kazancı 89,4 (2013: 172,7). Değerler kaynaktaki gibi bırakıldı; bu yılları baz almayın. Göreli kazanç 2013'ten 2014'e 188,4'ten 172,0'a iniyor; TÜİK işgücü anketi 2014'te kırılmalı, OECD bu yılı bayraklamıyor. ILOSTAT oranı 2005'te 161,5, 2025'te 167,0; daralma sonucu 2012 bazına bağlı.
- **Medyan kazanç yuvarlanmış yanıtlardan etkilenir;** yıldan yıla sıçrar (2023'te 148,5, 2024'te 187,6). Eğilim için ortalama kullanıldı.
- **OECD kazançlarının Türkiye için brüt mü net mi olduğu doğrulanamadı;** ülke notları sayfası açılmadı.
- **Bilişim eğitimlilerin işsizliği** TR için küçük bir gruptur (2024'te işgücü 265,9 bin) ve 2025 değeri yayımlanmadı.
- **NACE geçişi:** İşletme satırlarında 2026 yalnız NACE Rev. 2.1'de var. 2022 ve 2024 iki sınıflamada da neredeyse aynı.
- **Alınamayanlar:**
  - İşletmelerde sürekli mesleki eğitim anketi (`trng_cvt_*`): TR verisi yok.
  - Kazanç yapısı anketi 2022 (`earn_ses22_*`): TR yok, TR'de son yıl 2018.
  - Alana göre kazanç: OECD'de TR yok. TÜİK bölümleri sıralıyor, tutar vermiyor.
  - PIAAC (yetişkin becerileri testi): OECD'nin açık servisinde veri akışı bulunamadı.
  - ILOSTAT üretken yapay zekâ maruziyeti (`EMP_TEMP_SEX_GAI*`): TR için boş.
  - TÜİK "son mezun olunan alana göre işgücü durumu" tablosu: portal tarayıcı dışında açılmıyor.
  - TÜİK bölüm ve cinsiyet kırılımlı mezun tabloları: aynı neden.

## Doğrulama

- Tekrar eden `(indicator, region, period)` ve boş değer yok. CSV ve JSON satır sayıları eşit. `--isle` ile yeniden üretimde iki dosyanın sha256 değerleri değişmedi.
- **Ayrı tekil sorgular:** On dokuz değer karşılaştırıldı, hepsi tuttu.

| Değer | Sonuç |
|---|---:|
| TR kadın, yükseköğretim, 25-64 istihdam 2025 | %62,8 |
| TR yükseköğretim işsizlik 25-64, 2019 | %10,6 |
| TR ve GR yeni mezun istihdamı 2025 | %66,6 ve %66,9 |
| TR, ES, CZ ve AB-27 fazla eğitimlilik 2025 | %36,1, %34,0, %13,2, %21,4 |
| TR ve AB-27 son 12 ayda eğitim 2022 | %21,7 ve %46,6 |
| DE son dört haftada eğitim 2025 | %9,3 |
| TR ve AB-27 kendi beyanı, fazla eğitimli 2024 | %29,4 ve %21,1 |
| TR lisans bilişim mezunu 2024 | 8.180 |
| TR bilişim uzmanı istihdamı 2025 (bin) | 522,3 |
| TR ve OECD göreli kazanç 2024 | 155,4 ve 154,3 |
| TR ILOSTAT ortalama kazanç oranı, yükseköğretim / lise dengi 2025 | 55.698,9 / 33.353,7 = 1,670 |
| TR ILO ölçüsü, fazla eğitimli yükseköğretim mezunları 2025 (bin) | 4.928,5 / 9.990,5 = %49,3 |

- **TÜİK bültenleri, ikinci yayın:** 2024 ve 2025'in 64 alan değerinin tamamı Anadolu Ajansı haberleriyle ([2025](https://www.aa.com.tr/tr/ekonomi/turkiyede-gecen-yil-universite-mezunlarinda-istihdam-orani-yuzde-73-9-oldu/4006540), [2024](https://www.aa.com.tr/tr/gundem/turkiyede-gecen-yil-universite-mezunlarinda-istihdam-orani-yuzde-75-oldu/3639282)) aynı. 2023'ün 32 alan değerinin tamamı [TRT Haber](https://www.trthaber.com/haber/egitim/lisans-mezuniyetinde-en-yuksek-istihdam-orani-ozel-egitim-ogretmenliginde-868991.html) ve [Cumhuriyet](https://www.cumhuriyet.com.tr/ekonomi/lisans-mezunlarinda-kayitli-istihdam-orani-yuzde-756-oldu-2228599) haberleriyle aynı (24.12.2026'da okundu). 2023 ve 2024'ün tüm alanlar toplamları bir sonraki bültende değişmeden tekrarlanıyor; alan değerleri için böyle bir kontrol yapılamadı, çünkü bülten önceki yılın alanlarını vermiyor.
- **İki kaynak, aynı eğilim mi:** OECD ve ILOSTAT göreli kazançları 2012–2021'de birlikte düşüyor, 2022–2024'te birlikte yükseliyor (OECD +4,7 puan, ILOSTAT +7,4 puan). Düzeyleri aynı değil: 2024'te 155,4 ve 163,5.
- **Önceki paketler:** `antalya-2026-12-21` ile ortak 54 satır (TR, 15-29 yaş, ne eğitimde ne işte; toplam, kadın, erkek) birebir aynı.

## Yeniden üretme

```
python analiz/beceri_uyum_veri.py          # indir + işle (TÜİK tablosu elle derlendiği için yeniden indirilmez)
python analiz/beceri_uyum_veri.py --isle   # yalnız ham/beceri_uyum/ dosyalarından üret
```
