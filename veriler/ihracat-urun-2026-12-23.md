# İhracat ve ithalatın ürün yapısı veri paketi (23 Aralık 2026)

Dosyalar: `ihracat-urun-2026-12-23.csv` / `.json` (20.049 satır, tema `İhracat ve ithalatın ürün yapısı`), ham dosyalar `ham/ihracat_urun/`, betik `analiz/ihracat_urun_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölge çoğu satırda TR; karşılaştırma ülkeleri PL, RO, HU, DE, ES, IT, GR, CZ, BG, MX, BR. AB pazarı satırlarında bölge, AB'ye mal satan ülkedir. Dönem yıl, üç yıllık pencere (`2013-2015`, `2022-2024`) ya da Ocak-Ekim birikimidir (göstergenin adında yazar).

Paketin sorusu: Türkiye hangi ürünlerde büyüdü, hangilerinde geriledi; ürün ve pazar çeşitliliği arttı mı; birim değer rakiplere göre nerede; AB pazarındaki pay hangi üründe kime geçti; hangi ithal ürün tek ülkeye bağlı?

## Kapsam

1. **Ürün düzeyi ihracat ve ithalat (CEPII BACI, 2005–2024).** HS 2002 sınıflamasında HS2 fasılları ve en büyük HS4 ürünleri; dünya ihracatındaki pay; net ihracat; pay değişiminin dolar karşılığı.
2. **Çeşitlilik, 12 ülke.** Ürün ve pazar yoğunlaşması (HHI), ilk on ürünün payı, eşiği geçen ürün ve ürün-pazar sayısı.
3. **İhracat artışının ayrıştırılması, 12 ülke.** Sabit pazar payı (HS4 ana, HS6 sınama) ve yaygın/yoğun ayrım; 2005-07, 2013-15, 2017-19 ve 2022-24 pencereleri.
4. **Göreli birim değer.** BACI'de 12 ülke ve Çin; ayrıca Comext'te AB pazarında CN8 düzeyinde Türkiye (2010–2025).
5. **AB-27'nin ithalatı (Eurostat Comext, 2005–2025 ve Ocak-Ekim 2026).** Türkiye'nin ve rakiplerin AB dışından ithalattaki payı, pay etkisi, kaybın kime geçtiği, seçili fasıllarda ton ve €/kg.
6. **İthalat bağımlılığı.** Ürün başına en büyük kaynak ülke ve payı, Çin'in payı, tek ülkeye yoğunlaşmış ürünlerin ağırlığı (12 ülke).
7. **Teknoloji düzeyi.** Yüksek ve orta-yüksek teknolojili ürünlerin ihracattaki payı (12 ülke), Türkiye'nin bu ürünlerdeki dengesi.
8. **Sınama serileri.** HS 2017 ve HS 2022 sürümleri, altın ve yakıt hariç/dahil, Rusya-Orta Asya-Kafkasya hariç, HS6 düzeyi, dar kırpma eşiği.

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşul sayfası | Bu çalışmada denetim |
|---|---|---|---|
| CEPII BACI, sürüm 202601 | Etalab 2.0 (Licence Ouverte): kaynak ve güncelleme tarihi anılarak kopyalama, uyarlama, yeniden dağıtma ve ticari kullanım serbest. CEPII'nin genel yasal sayfası veri tabanı hakkını saklı tutar; BACI için ayrıca yazılı lisans esas alındı. | https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37 ve https://www.etalab.gouv.fr/wp-content/uploads/2018/11/open-licence.pdf | 23.12.2026'da ikisi de okundu |
| Eurostat Comext | Kaynak gösterilerek ticari ve ticari olmayan yeniden kullanım serbest. Beyan eden taraf AB-27'dir; üçüncü ülke beyanı istisnası bu veriye değmez. | https://ec.europa.eu/eurostat/help/copyright-notice | 23.12.2026'da okundu |

- BACI: `https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip` (HS17 ve HS22 sürümleri aynı kalıpta). Atıf: Gaulier, G. ve Zignago, S. (2010), *BACI: International Trade Database at the Product-Level*, CEPII Working Paper 2010-23.
- Comext: `https://ec.europa.eu/eurostat/api/comext/dissemination/sdmx/2.1/data/ds-045409/...` (DS-045409).
- Tam sorgular ve indirme zamanı `ham/ihracat_urun/KAYNAKLAR.txt` içinde. Ham klasörde kaynak dosyaların kendisi değil, süzülmüş toplamları durur.

**Alınmayan kaynaklar.** UN Comtrade'in kendisi yeniden yayım koşulu nedeniyle alınmadı. OECD'nin teknoloji yoğunluğu tablosu (BTiGE, eski adı BTDIxE) da alınmadı: OECD'nin koşul sayfası ve veri setinin sayfası 403 verdi. Arama sonucunda okunan metin, üçüncü tarafa ait kısımların ayrı izin gerektirebileceğini söylüyor; tablo da büyük ölçüde UN Comtrade'e dayanıyor. Bu tablo yalnız aşağıdaki doğrulamada karşılaştırma için okundu.

Seçim, Türkçe adlar ve türetilen satırlar bu derlemeye aittir; kaynak kurumlar bunlardan sorumlu değildir.

## Yöntem

- **Hariç tutulanlar.** Aksi yazılmadıkça HS 27 (yakıt), 71 (altın, mücevher) ve 99 (sınıflanmamış) dışarıda. "Bütün mallar" yazan satırlar bunları içerir. Tek istisna Comext'in "yakıt ve altın hariç bütün mallar" toplam payıdır: orada yalnız HS 27 ve 71 çıkarıldı, HS 99 içeride kaldı. HS 99'u da çıkarmak payı hiçbir yılda 0,04 puandan fazla değiştirmiyor.
- **HHI:** payların karelerinin toplamı × 10.000. Yüksek değer yoğunlaşma demektir.
- **Pay etkisi (ürün):** (2022-24 dünya payı − 2013-15 dünya payı) × 2022-24 dünya ihracatı. "Pay sabit kalsaydı ihracat ne kadar farklı olurdu" sorusunun hesap karşılığıdır, neden göstermez.
- **Sabit pazar payı ayrıştırması:** ihracat artışı = dünya ticaretinin büyümesi + ürün bileşimi + pazar bileşimi + pay değişimi. Yüzdeler başlangıç dönemi ihracatına orandır.
- **Yaygın/yoğun ayrım:** artış; süren ürün-pazar, yeni pazar, yeni ürün, bırakılan pazar ve biten ürün olarak bölünür.
- **Göreli birim değer:** aynı alıcı ülke ve aynı HS6 içinde (Comext'te aynı CN8 içinde) USD/ton ya da €/100 kg, öteki satıcıların ortalamasına oran; ihracat değeriyle ağırlıklı geometrik ortalama. 10 kattan büyük farklar atıldı. 100 = rakiplerle aynı. Zincirleme endeks, her yıl çifti için yalnız iki yılda da var olan akışları kullanır.
- **AB payı:** payda AB-27'nin AB dışından ithalatı. Birleşik Krallık her yıl AB dışı sayılır. Birleşik Krallık ve Rusya çıkarılmış pay ayrı satırdadır.
- **Kaybı üstlenen ülke:** Türkiye'nin pay kaybettiği her üründe kayıp, payı artan ve payı %2'yi geçen satıcılara kazançları oranında dağıtılır. Muhasebe dağılımıdır; müşterinin gerçekten o ülkeye geçtiğini kanıtlamaz.
- **Bağımlılık:** bir HS6 ürününün ithalatının yarıdan fazlası tek ülkeden geliyorsa ürün sayılır; gösterge bu ürünlerin toplam ithalattaki ağırlığıdır.
- **Teknoloji düzeyi:** betikte açık yazılı HS4 listesi. Yüksek: ilaç (HS 30), hava-uzay (88), bilgisayar ve büro makinesi, haberleşme cihazı, elektronik bileşen, ölçü-optik alet, saat. Orta-yüksek: kimya, birincil plastik, sentetik lif, makine, elektrikli teçhizat, taşıt, demiryolu aracı, silah, tıbbi alet. Liste OECD'nin Ar-Ge yoğunluğu mantığının kaba uyarlamasıdır, resmî dönüşüm tablosu değildir. Payda yakıt ve altın dışındaki bütün mallardır, yalnız imalat değil.
- **HS sürümü:** Ana seri HS 2002'dir, çünkü 2005'ten kesintisiz gider. HS 6908, 6907 ile birleştirildi (seramik karo).
- **Durum alanı:** BACI'nin 2024 yılı ilk yayım olduğu için `geçici`; Comext 2025 ve 2026 `geçici`. Bütün satırlar süzme ya da hesap içerdiğinden `(türetilmiş)` yazar.

## Türkiye için öne çıkan rakamlar

1. **Dünya payı (yakıt ve altın hariç):** 2005'te %0,85, 2015'te %1,07, 2019'da %1,18, 2022'de %1,29, 2024'te %1,29. Rusya, Orta Asya ve Kafkasya'ya satışlar çıkarılınca 2019'da %1,13, 2024'te %1,20. Bütün mallarda artış 2022'den sonra da sürüyor: %1,08 (2019), %1,14 (2022), %1,19 (2024). Paylar değer payıdır, hacim değil.
2. **2013-15'ten 2022-24'e ihracat artışı %58,1:** dünya ticaretinin büyümesi 33,2 puan, pay değişimi 33,1 puan, ürün bileşimi −7,0 puan, pazar bileşimi −1,2 puan. Pay değişimi PL'de 43,0, RO'da 20,7, DE'de −19,3 puan.
3. **En büyük pay kazançları (2013-15'e göre, 2022-24 yıllık ortalama, milyon USD):** otomobil 1.757, taşıt parçası 1.681, traktör ve çekici 1.254, kadın dokuma elbise ve pantolon 1.192, alüminyum profil 1.122. **En büyük kayıplar:** inşaat demiri −1.694 (dünya payı %20,0'dan %12,4'e), tişört −1.310 (%8,9'dan %6,2'ye), krom cevheri −620, akü ve pil −588, televizyon −476.
4. **Ürün çeşitliliği:** HHI (HS6) 2005'te 78, 2015'te 42, 2022'de 29, 2024'te 35. 2024'te 12 ülke içinde en düşük değer TR'de; ardından PL 38, IT 48, ES 63. 1 milyon USD'yi aşan ürün sayısı 2.568'den (2005) 3.328'e (2024) çıktı. **Pazar yoğunlaşması** 493'ten 326'ya indi, yine 12 ülkenin en düşüğü.
5. **Göreli birim değer (rakipler = 100):** 2010'da 101, 2015'te 96, 2022'de 94, 2024'te 98. 2024'te IT 133, DE 130, RO 122, PL 104. TR 2024'te giyimde 126, elektrikli ve elektronikte 88, taş-seramik-camda 79.
6. **AB pazarı, 2019'dan 2025'e (AB dışından ithalatta pay, yakıt ve altın hariç):** %4,4'ten %4,7'ye. Birleşik Krallık ve Rusya çıkarılınca %5,04'ten %5,06'ya. Ocak-Ekim 2026'da %4,4 (bir yıl önce %4,7).
7. **AB dışı satıcılar içinde pay kaybedilen ürünler, 2019'dan 2025'e:** çamaşır makinesi %41,0'dan %19,9'a (Çin %42,3'ten %72,6'ya), sıcak haddelenmiş yassı çelik %28,2'den %17,5'e (Endonezya %1,2'den %17,2'ye; TR 2015'te %5,1, 2023'te %5,7), otobüs %76,2'den %64,2'ye (Çin %5,3'ten %25,9'a), tişört %16,9'dan %12,5'e. **Pay kazanılanlar:** alüminyum profil %24,9'dan %47,8'e, kamyon ve kamyonet %47,8'den %56,9'a (2016'da da %56,9, 2023'te %39,3), taşıt parçası %11,2'den %16,4'e.
   Bütün AB pazarında (AB içi satışlar dahil) çamaşır makinesinde TR %15,1'den %7,5'e, Çin %15,6'dan %27,4'e, AB içi satıcılar %63,2'den %62,2'ye.
8. **İthalat bağımlılığı:** tek ülkenin yarıdan fazlasını sağladığı ürünlerin ithalattaki payı 2005'te %23,6, 2024'te %27,5; bunun Çin'e ait kısmı %4,3'ten %10,7'ye çıktı. 2022-24 ortalamasında palm yağının %81'i Malezya'dan, buğdayın %78'i Rusya'dan, telefon-verici-kamera grubunun %69'u, güneş hücresi ve yarı iletkenin %68'i ve bilgisayarın %67'si Çin'den geldi.
9. **Teknoloji düzeyi:** yüksek teknolojili ürünlerin ihracattaki payı 2005'te %5,8, 2019'da %3,1, 2024'te %3,1. Düşüş televizyondan (HS 8528) geliyor: 2005'te grubun 4,39 milyar USD'lik ihracatının 3,24 milyarı televizyondu. Televizyon çıkarılınca pay %1,5 (2005), %2,5 (2015), %2,4 (2019), %2,7 (2024). Orta-yüksekle birlikte %34,3, %40,5 ve %42,6. 2024'te yüksek teknolojide BR (%2,8) dışında 12 ülkenin en düşüğü; HU %22,4, MX %20,4, PL %9,3.

## Sınırlılıklar

- **BACI uzlaştırılmış veridir, resmî Türkiye rakamı değildir.** Alıcı ve satıcı beyanlarını birleştirir, ithalattan navlunu ayıklar. TR ihracatı 2024'te BACI'de 273,4 milyar USD, IMF kaynaklı seride 261,8 milyar; ithalat 315,7'ye karşı 344,0 milyar USD.
- **Enerji bağımlılığı bu paketle ölçülemez.** Rusya'dan doğal gaz gizli ya da eksik kayıtlıdır; BACI'de TR'nin 2024 yakıt ithalatı yalnız yaklaşık 36 milyar USD görünür.
- **Gizli ticaret:** HS 99 BACI'de TR için sıfırdır; sınıflanmamış akışlar toplamdan düşmüştür.
- **Altın ve yakıt:** TR'nin 2024 ürün HHI'si ikisi hariç 35,2, yalnız altın dahil 43,3, yalnız yakıt dahil 50,7, ikisi dahil 56,2. Etkinin büyüğü yakıttandır. İkisinden biri girince PL öne geçer, ikisi birden girince IT de çok az farkla öne geçer.
- **Birim değer fiyat değildir.** Kalite, model, gümrük değeri ve ürün karması farklarını içerir. Kırpma eşiği ve HS sürümü düzeyi 1–6 puan oynatır: 2024'te HS 2002'de 97,6, HS 2017'de 94,0, HS 2022'de 92,1. Yön üçünde aynıdır.
- **HS geçişleri:** HS 2002 elektrikli ve hibrit otomobili ayıramaz. 2017-19'dan 2022-24'e otomotiv pay etkisi HS6'da −10,3 milyar USD, HS4'te −1,4 milyar USD çıkar; aradaki fark sınıflama kaynaklıdır, HS4 ana düzey alındı.
- **Transit:** Rusya, Orta Asya ve Kafkasya'ya ihracat 2019'da 12,7, 2024'te 21,8 milyar USD. Bunun ne kadarının yeniden ihracat olduğu bu veriden çıkmaz; yalnız TR'nin net ithalatçısı olduğu ürünlerdeki kısım (1,5'ten 3,5 milyar USD'ye) ayrı verildi.
- **AB paydası:** 2019'dan sonra Birleşik Krallık ve Rusya'dan ithalat küçüldü; bu, öteki ülkelerin payını kendiliğinden yükseltti. Bu yüzden iki payda da verildi.
- **Ocak-Ekim 2026:** AB'nin bilgisayar ve elektrikli makine ithalatı hızla büyüdü (HS 84 %23, HS 85 %18); TR'nin toplam payındaki düşüşün bir kısmı bu paydadan gelir.
- **Comext HS4 kümesi** yalnız TR'den ithalatı 2019 ya da 2025'te 20 milyon avroyu geçen ürünleri içerir.
- **Teknoloji listesi** ürün sınıflamasıdır, üretimde yaratılan yerli katma değeri ölçmez. Dünya Bankası'nın yüksek teknoloji payı farklı ürün listesi ve payda kullanır; düzeyler karşılaştırılmamalı.
- Dosya boyutu için küçük HS2 fasıllarında ve AB'deki rakip ülkelerde yalnız seçili yıllar verildi; tamamı ham dosyadadır.

## Doğrulama

- Tekrar eden `(indicator, region, period)` ve boş değer yok. `--isle` iki kez çalıştırıldı; CSV ve JSON sha256 değerleri aynı kaldı.
- **Comext, ayrı tekil sorgular (23.12.2026):**
  - AB-27'nin 2025'te TR'den HS 8708 ithalatı 4.961.746.310 €, AB dışı toplam 30.299.097.979 €; pay %16,376, CSV 16,3759.
  - 2025 HS 61: 4.928.461.828 / 51.648.363.813 €; %9,542, CSV 9,54234.
- **Comext'in ikinci veri seti (DS-059341):**
  - 2025 toplam ithalat 103.614.600.984 / 2.548.229.253.957 €; ham tabloyla aynı.
  - HS 8450 payı 2019'da %41,05, 2025'te %19,89; HS 7208 %28,25 ve %17,53; HS 8544 %4,38 ve %7,77. CSV ile aynı.
  - Ocak-Ekim 2026 HS 87: 19.943.487.097 / 135.246.759.098 €; %14,746, CSV 14,7460.
- **BACI, zip dosyasından ayrı bir araçla (awk) tek geçiş:** 2024 TR ihracatı 273.372,5 milyon USD, yakıt ve altın hariç dünya payı %1,2871, inşaat demiri 2.127,8 milyon USD ve dünya payı %11,514, buğday ithalatı 1.313,7 milyon USD ve Rusya payı %85,86; 2015 ürün HHI'si 41,70. Hepsi CSV ile aynı.
- **Bağımsız yayımla karşılaştırma, teknoloji (OECD BTiGE, imalat ihracatına oran):** yüksek ve orta-yüksek toplamı TR 2024'te OECD'de %41,8, burada %42,6; yalnız yüksek %3,6'ya karşı %3,1. 12 ülkenin çoğunda fark birkaç puandır; BR'de (%29,0'a karşı %18,5) ve GR'de (%26,0'ya karşı %33,0) büyüktür, çünkü payda ve ürün listesi farklıdır.
- **Uyuşmayan:** Dünya Bankası göstergesinde TR'nin yüksek teknoloji payı 2018'de %2,7'den 2025'te %6,1'e çıkıyor. Bu paketteki seri 2024'te %3,1 ile yatay, OECD serisi 2025'te %3,9. Fark bu çalışmada çözülmedi. Olası açıklamalar: BACI'nin uzlaştırılmış kaydı silah ve havacılık ihracatını resmî beyandan düşük görüyor olabilir; bu paketin listesi silahı orta-yüksek sayar; 2005'teki düzey televizyonla şişkindir.
- **Uyuşmayan:** BACI toplamları yukarıda yazıldığı gibi IMF kaynaklı seriden ihracatta %4 yüksek, ithalatta %8 düşüktür.
- Göreli birim değer iki kaynakta ayrı hesaplandı: 2022'den sonra toparlanma hem BACI'de (93,9'dan 97,6'ya, 2024) hem Comext'te (89,8'den 97,0'ye, 2024) görülüyor.

- **Ek sınamalar (24.12.2026):** Yakıt ve altın ayrımlı HHI ile üç ürünün (HS 8450, 7208, 8704) yıllık AB serisi sonradan eklendi; HHI için BACI HS 2002 dosyası yeniden indirildi. Çamaşır makinesinde Romanya'dan AB içi alım alıcı beyanıyla 2019'da 19,0, 2025'te 141,8 milyon €; Romanya'nın kendi ihracat beyanında 14,5 ve 170,7 milyon €. İki beyan aynı yönde, düzeyleri farklı.

## Yeniden üretme

```
python analiz/ihracat_urun_veri.py          # indir + süz + işle (~3,2 GB indirme, ~10 GB geçici disk)
python analiz/ihracat_urun_veri.py --isle   # yalnız ham klasördeki süzülmüş tablolardan
```

BACI zip dosyaları geçici klasöre iner ve iş bitince silinir. `BACI_KLASOR` verilirse o klasör kullanılır ve silinmez.
