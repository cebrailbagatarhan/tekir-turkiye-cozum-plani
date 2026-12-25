# Şirket demografisi veri paketi (23 Aralık 2026)

Dosyalar: `sirket-demografi-2026-12-23.csv` / `.json` (19.321 satır, 1.248 gösterge, tema `Şirket demografisi`), ham dosyalar `ham/sirket_demografi/`, betik `analiz/sirket_demografi_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölgeler: TR, PL, RO, HU, DE, ES, IT, GR, CZ, BG, FR, PT, AB-27. Tek kaynak Eurostat; TR verisini TÜİK sağlar. Ham dosyalar 24 Aralık 2026'da indirildi.

Paketin sorusu: Türkiye'de şirketler hangi sektörde kurulup kapanıyor, kaçı yaşıyor, işi hangi yaştaki firmalar yaratıyor, kapanış ve iflaslar arttı mı? Depodaki `isletme-enerji-2026-12-21` paketi aynı kaynaktan Türkiye'nin toplamını ve on sektörün doğum ve ölüm oranını içeriyordu. Bu paket alt sektörleri, sektör içinde büyüklüğü, hukuki biçimi, işveren girişimleri, hızlı büyüyenleri, istihdamın firma yaşına göre ayrıştırmasını ve AB iflas endekslerini ekler.

## Kapsam

1. **Girişim demografisi, TR (`bd_size`), 2009–2024.** Faal, doğan, kapanan girişim; 1–5 yıllık hayatta kalma; bu girişimlerde çalışanlar. Toplam, 18 faaliyet kısmı, 40 alt sektör (2015'ten), 4 büyüklük sınıfı; imalat, inşaat, ticaret ve konaklamada sektör içi büyüklük. **Kapanış verisi 2023'te biter.**
2. **Hukuki biçim (`bd_l_form`).** Şahıs işletmesi, ortaklık, sınırlı sorumlu şirket.
3. **İşveren girişimler (`bd_salge1_size`).** En az bir ücretlisi olanlar.
4. **Hızlı büyüyenler (`bd_hg`), TR 2014–2024.** Başta en az 10 ücretlisi olan ve üç yılda yıllık ortalama %10'dan fazla ücretli artışı yaşayan girişimler. "Genç" olanlar en çok beş yaşında.
5. **Karşılaştırma ülkeleri, 2021–2024.** Aynı tablolardan oranlar.
6. **Eski tablo (`bd_9bd_sz_cl_r2`, 2020'de biter).** Kırılma sınaması için ayrı adla ("2020'de biten eski tablo"). Yeni seriyle birleştirilmedi.
7. **İflas ve kayıt endeksleri (`sts_rb_q` 2015-Q1–2026-Q3, `sts_rb_a` 2015–2025).** AB-27 ve 11 ülke. **TR yok.**
8. **Türetilenler (397 satır).** İstihdam değişiminin firma yaşına göre ayrıştırması; inşaat, posta-kurye (H53) ve mağaza dışı perakende (G479) dışarıda bırakılarak hesaplanan oranlar.

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşul sayfası | Denetim |
|---|---|---|---|
| Eurostat (TR verisi TÜİK) | Kaynak gösterilerek ticari ve ticari olmayan yeniden kullanım serbest. Değişiklik ve çeviri belirtilmeli; Eurostat sorumlu tutulamaz. | https://ec.europa.eu/eurostat/help/copyright-notice | 23.12.2026'da okundu |

Sorgu kökü `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<tablo>?...`; tam adresler ve indirme zamanı `ham/sirket_demografi/KAYNAKLAR.txt` içinde. Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir.

**Alınmayanlar**

| Kaynak | Neden |
|---|---|
| TOBB kurulan/kapanan şirket istatistikleri | Site altbilgisi "Her hakkı saklıdır" diyor; yeniden yayım izni bulunamadı. |
| OECD Timely Indicators of Entrepreneurship, TR serisi | Aylık, 2010-01–2026-06, OECD'nin kendi arayüzünde var. Ama OECD üstverisi derleyen kurum olarak TOBB'u gösteriyor. OECD koşulları üçüncü taraf içeriğinde izni kullanıcıya bırakıyor. Koşul sayfası açılamadı (403), metin arama sonucunda okundu. Seri: `OECD.SDD.TPS,DSD_TIE@DF_TIE_TUR,1.1`. |
| TÜİK "Girişimcilik ve İş Demografisi, 2025" bülteni (16.12.2026) | TÜİK'in yeniden kullanım koşulu doğrulanamadı. Yalnız doğrulamada, haber kopyasından kullanıldı. |
| OECD SDBS iş demografisi | TR 2009–2020 ile sınırlı ve Eurostat'tan eski. MX değerlerinde 2020–2022 kapanış oranı %35–61 gibi olağan dışı; BR 2021'de bitiyor. |
| OECD KOBİ finansmanı tablosu (TR iflas sayısının yıllık değişimi, takipteki kredi) | Depoda `kobi-2026-12-21` paketinde var, tekrar alınmadı. |
| Eurostat bölgesel tablolar (`bd_size_r`, `bd_size_r3`), mikro ölçekte hızlı büyüme (`bd_hg_micro`), `sbs_ovw_act` | TR yok. |

## Yöntem

- **Girişim** şahıs işletmesini de kapsar. Bu yüzden sayılar "kurulan şirket" sayısından farklıdır. TR'de tarım, kamu ve dernekler dışarıdadır.
- **Kapanış:** Birleşme, devralma ve yeniden yapılanma kapanış sayılmaz. İki yıl içinde yeniden faaliyete geçen girişim kapanmış sayılmaz. Bu nedenle kesin veri geç gelir. Kapanış iflas demek değildir.
- **Hayatta kalma oranı:** t yılında yaşayan k yaşındaki girişim / t−k yılında doğan girişim (kaynağın kendi oranı).
- **Büyüklük sınıfı** ücretli sayısına göredir; "çalışanı (ücretlisi) olmayan" girişimde sahibi çalışır. Çalışan kişi sayısı yıllık ortalamadır.
- **İstihdam ayrıştırması:** Yıllık fark = doğan girişimler + 1 yaşındakiler + 2–5 yaşındakiler + 6 ve üstü yaştakiler. Her yaş grubu o yıl kapananları da içeren net değişimdir. 6 yaş ve üstü kalan olarak hesaplanır; doğum sayılmayan birleşme, bölünme ve yeniden faaliyete geçişler de bu kalandadır. İkinci ayrıştırma: fark = doğan(t) − kapanan(t−1) + yaşamayı sürdürenlerin net değişimi.
- **Dışarıda bırakılmış oranlar:** Pay ve paydadan üç faaliyet çıkarılır. Kaynağın toplamıyla aynı formül kullanılır.
- **Süzgeç denetimi:** Yaş, büyüklük ve faaliyet kodları kaynağın kod listesinden alındı. Betik, yaşa bağlı göstergede Y1–Y5 dışındaki, öbürlerinde TOTAL dışındaki yaşı reddeder.
- **Durum alanı** kaynak bayrağını izler. AB ülkelerinde 2024 kapanışları "geçici"dir; iflas endekslerinin çoğu Eurostat tahminidir ("kurum tahmini").

## Türkiye için öne çıkan rakamlar

1. **Sayılar:** 2024'te 3.966.943 faal girişim, 628.495 doğan girişim (oran %15,8). 2023'te 468.440 kapanan (oran %12,4); 2022'de 478.136 (%12,9).
2. **Üç yıllık hayatta kalma oranı 2022'de %54,89, 2024'te %49,25.** İnşaat, posta-kurye ve mağaza dışı perakende çıkarılınca %55,10 ve %54,29. Düşüşün neredeyse tamamı bu üç faaliyetten geliyor.
3. **Posta ve kurye:** faal girişim 2019'da 5.066, 2024'te 129.917.
4. **Büyüklük:** 2023'te kapananların %70'inin ücretlisi yoktu (328.176). 10 ve üstü ücretlili girişimlerde kapanış oranı 2019'da %2,37, 2023'te %1,48.
5. **Hızlı büyüyenler:** 10+ ücretlili girişimlerin %14,5'i (2024; AB-27 %10,0). İmalatta 2022'de %17,45, 2024'te %13,42.
6. **İstihdam 2023'ten 2024'e 690.211 kişi arttı:** doğan girişimler 989.268, 1 yaşındakiler 228.353, 2–5 yaş −284.920, 6 yaş ve üstü −242.490.

## Sınırlılıklar

- **2024 ve sonrası için TR kapanış verisi yok.** 2023–2026 sıkılaşmasının kapanışlara etkisi bu paketle ölçülemez; yalnız ilk yılı görülür.
- **İnşaatta olağan dışı seri.** 1–4 ücretlili inşaat girişimlerinde doğum 2019'da 10.341 iken 2020'de 35.011 oldu. Bir yıllık hayatta kalma 2020'de %84,0, 2021–2023'te %37–39, 2024'te %86,3. Kaynak TR için kırılma bildirmiyor. Kayıt ya da kapsam değişikliği olasıdır, doğrulanamadı.
- **TÜİK 2009–2023 iş demografisini geriye dönük revize etti:** faal girişimi saptarken yatırım verisi de kullanılıyor. Eski ve yeni tabloda inşaat ve imalat değerleri en çok %4,3 farklı.
- **2021 yenilemesi:** AB mevzuatı değişti; kaynağa göre TR'de kırılma yok. Öbür ülkelerin yeni tablosu 2021'de başlar; GR, ES, FR, IT ve PT'nin bazı yıllarında, DE'nin 2024'ünde kırılma bayrağı var.
- **AB-27 ve ülkelerin 2024 kapanış oranları geçicidir**; ülkeler farklı tahmin yöntemi kullanır. Karşılaştırma için 2023 daha uygundur.
- **İflas endeksleri** ülkelerin farklı hukukunu izler ve düzey karşılaştırmasına uygun değildir. GR ve HU 2021 tabanında çok düşükten başladığı için endeksleri aşırı yüksektir.
- **Doğan girişimlerin istihdamı** doğum yılındaki ortalamadır; ertesi yılın artışının bir bölümü ilk yılın eksik olmasından kaynaklanabilir.
- **Hızlı büyüyen** tanımı geriye bakar: üç yıl sonra büyümüş olanlar seçilir.

## Doğrulama

- Tekrar eden `(indicator, region, period)` ve boş değer yok. `--isle` ile yeniden üretimde CSV ve JSON'un sha256 değerleri aynı.
- **Dokuz ayrı tekil sorgu**, hepsi tuttu: TR kapanan girişim 2023 (468.440); TR 3 yıllık hayatta kalma 2024 (49,25); TR posta-kurye girişimi 2024 (129.917); TR inşaat 1–4 ücretli 1 yıllık hayatta kalma 2022 (37,33); TR imalat hızlı büyüyen payı 2024 (13,42); AB-27 kapanış oranı 2023 (8,07); DE iflas endeksi 2026-Q3 (189,8); TR doğan şahıs işletmesi 2024 (487.254); TR işveren kapanış oranı 2023 (11,4).
- **İç toplam:** 2015 ve 2023'te 18 kısmın ve 4 büyüklük sınıfının toplamı, faal, doğan, kapanan girişim ve çalışan kişide yayımlanan toplama eşit.
- **Önceki paket:** `isletme-enerji-2026-12-21` ile ortak 197 değerin hepsi aynı.
- **İkinci yayın:** TÜİK'in 2024 ve 2025 bültenlerinin haber kopyalarında 2024 doğum oranı %15,8, 2023 kapanış oranı %12,4, 2022 kapanış oranı %12,9, 2023 doğumlularda bir yıllık hayatta kalma %78,3; hepsi aynı. Hızlı büyüyen payı bültende %14,4, Eurostat'ta %14,47. TÜİK sayfasının kendisi okunamadı. ([2025 bülteni kopyası](https://www.alomaliye.com/2026/12/16/girisimcilik-ve-is-demografisi-2025/))
- **Uyarı:** Aynı kopyaya göre 2025 bülteni yeni faaliyet sınıflamasına (NACE Rev. 2.1) geçmiş. 2025 değerleri bu pakete eklenirse kırılma ayrıca sınanmalı.

## Yeniden üretme

```
python analiz/sirket_demografi_veri.py          # indir + işle
python analiz/sirket_demografi_veri.py --isle   # yalnız ham/sirket_demografi/ dosyalarından üret
```
