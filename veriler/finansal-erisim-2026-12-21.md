# Hanelerin ve küçük işletmelerin finansal erişimi veri paketi (21 Aralık 2026)

Dosyalar: `finansal-erisim-2026-12-21.csv` / `.json` (19.745 satır, tema `Finansal erişim`), ham dosyalar `ham/finansal_erisim/`, betik `analiz/finansal_erisim_veri.py`.
Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Bölgeler: TR, PL, RO, HU, MX, BR, ZA, ID, DE, IN; toplamlar WLD (dünya), UMC (üst-orta gelir), ECA (Avrupa ve Orta Asya, yüksek gelirliler hariç).

## Kapsam

1. **Global Findex Database 2025 (Dünya Bankası), 15 yaş ve üstü yetişkin anketi.** Türkiye beş dalganın hepsinde var: 2011, 2014, 2017, 2021, 2024. Meksika'nın 2021 dalgası 2022'de yapıldı ve dönemi 2022 yazıldı.
   - 48 gösterge kırılımlarıyla alındı: hesap, banka hesabı, mobil para, banka ve kredi kartı, dijital ödeme, tasarruf, borçlanma (kurum, aile/arkadaş), acil para, ücret ve devlet ödemesinin hesaba yatması, hesabı olmama nedenleri, telefon ve internet.
   - Kırılımlar: kadın/erkek, 15-24 / 25+ yaş, eğitim, en yoksul %40 / en zengin %60, işgücünde/dışında; kır/kent yalnız 2024.
   - 40 gösterge yalnız toplam nüfus için alındı (geçim dayanıklılığı, mali kaygılar, telefonla kredi, alıcılar içindeki paylar gibi).
   - Türetilen: erkek − kadın ve en zengin %60 − en yoksul %40 farkı (yüzde puan). Hesap sahipliğinde yaş, eğitim, kent-kır ve işgücü farkı da var.
2. **WDI, IMF Financial Access Survey kökenli seriler, 2004-2024:** 100.000 yetişkine ticari banka şubesi ve ATM; 1.000 yetişkine kredi kullanan ve mevduat sahibi.
3. **WDI, Enterprise Surveys kökenli seriler:** banka kredisi olan, yatırımını bankayla finanse eden, krediye tamamen veya kısmen kısıtlı firmalar. Türkiye'nin son anketi 2024.

## Kaynak adresleri (lisans)

| Kaynak | Koşul | Koşulun okunduğu yer |
|---|---|---|
| Global Findex 2025, [ülke düzeyi CSV](https://thedocs.worldbank.org/en/doc/be6615202d1f08a25855c8ac2d615122-0050012025/related/GlobalFindexDatabase2025.csv) | CC BY 4.0 | [API üst verisi, `License_Type`](https://api.worldbank.org/v2/sources/28/series/account.t.d/metadata?format=json) ve [Dünya Bankası lisans sayfası](https://datacatalog.worldbank.org/public-licenses) |
| WDI `FB.*` (4 seri) | CC BY 4.0 | Her serinin API üst verisi, ör. [FB.ATM.TOTL.P5](https://api.worldbank.org/v2/sources/2/series/FB.ATM.TOTL.P5/metadata?format=json) |
| WDI `IC.FRM.*` (4 seri) | CC BY 4.0 | Her serinin API üst verisi, ör. [IC.FRM.BNKL.ZS](https://api.worldbank.org/v2/sources/2/series/IC.FRM.BNKL.ZS/metadata?format=json) |

Pakete giren 88 Findex göstergesinin her birinin API lisans alanı tek tek okundu; hepsinde CC BY 4.0 yazıyor. API'de karşılığı olmayan `fin11c_s` (hesapsızlar içinde "gerekli belge yok" payı) bu yüzden çıkarıldı. İndirme sayfasında ayrı bir lisans cümlesi yok. `account.t.d` ve WDI serilerinin lisans alanı kopyası `ham/finansal_erisim/ust_veri.json` içinde, tam adresler `KAYNAKLAR.txt` içinde.

**Alınmadı:**
- **IMF Financial Access Survey (doğrudan):** [IMF koşulu](https://www.imf.org/en/about/copyright-and-terms) kaynak göstererek yayımlamaya izin veriyor, ancak ticari yeniden kullanım için ayrıca izin istiyor. Herkese açık depo için yeterince açık bulunmadı. Bu yüzden mobil bankacılık, kart sayısı ve KOBİ kredisi serileri yok.
- **BIS ödeme istatistikleri:** koşul sayfası (`bis.org/terms_statistics.htm`) erişimi reddetti (403); koşul doğrulanamadı.

## Yöntem

- **Birim:** Findex dosyasındaki 0-1 arası paylar 100 ile çarpıldı. Nüfus kırılımlarında payda o grubun kendisidir.
- **Payda:** "Hesabı olmama nedeni: ..." satırları bütün yetişkinlere orandır. "Hesapsızlar içinde neden: ..." satırları yalnız hesabı olmayanlara orandır; Türkiye'de bunlardan yalnız biri yayımlanmış. Birden çok neden seçilebilir, toplanmamalı.
- **Atılan sıfırlar:** Kaynaktaki 28 tam 0 değeri iki gruba ayrılır ve hepsi atıldı.
  - **22'si toplam nüfus değeri:** Bunların kırılımı da boş; soru sorulmamış görünüyor, 0 yer tutucudur. Örnek: DE ve HU 2024'te acil parayı "bulabilen" ve "bulamayan" birlikte 0.
  - **6'sı alt grup değeri:** PL 2021 ilköğretim ve altı (kredi kartı sahipliği, kredi kartı kullanımı, kart borcunun tamamını ödeme, acil para kaynağı çalışma), DE 2021 ilköğretim ve altı (acil para kaynağı aile veya arkadaş), PL 2024 15-24 yaş (faturayı yalnız nakit ödeme). Bunlar gerçek örneklem sıfırı olabilir. Ülke örneklemi yaklaşık 1.000 kişi, alt grup çok daha küçük; bu yüzden 0, "o grupta hiç yok" anlamına gelmez ve pakete konmadı.
- **Durum alanı:** Kaynaklarda bayrak yok. Anket tahminleri ve idari veriler "gerçekleşme", farklar "gerçekleşme (türetilmiş)" yazıldı.
- **Kod çakışması:** Findex dosyasındaki `fin22a` sütunu yalnız kurumdan alınan krediyi gösterir (TR 2024: %11,3). Findex 2025 veri dosyasının "Updates" sayfası bunu Haziran 2025 değişikliği olarak yazıyor: "Credit card use removed from definition". API'deki aynı kodlu seri ise eski tanımı, yani kredi kartını da içeriyor (%41,5). Pakette kart hariç seri ile kart ve mobil parayı da içeren "Resmî borçlanan" serisi (TR 2024: %41,7) var. Dosya sözlüğü `fin2_t_d` için "kart kullandı" dese de API adı ve soru metni kart sahipliğidir; öyle adlandırıldı.

## Türkiye için öne çıkan rakamlar

1. **Hesap sahipliği:** Yetişkinlerin %81,6'sının hesabı var (2024); 2011'de %57,6, 2021'de %74,1'di. 2024 karşılaştırması: üst-orta gelir %84,0, Avrupa-Orta Asya %77,8, PL %86,1, RO %71,3, MX %53,0. Üst-orta gelirle karşılaştırma ülke sınıflamasına bağlı: Türkiye Findex toplamının (%84,0) gerisinde, WDI'nin bugünkü sınıflarla hesaplanan toplamının (%79,4) ilerisinde.
2. **Kadın-erkek farkı:** 2024'te erkeklerin %91,6'sının, kadınların %71,7'sinin hesabı var; fark 19,9 puan. 2011'de 49,4 puandı. 2024 farkı üst-orta gelirde 3,2, dünyada 4,2 puan; pakette Türkiye'den yüksek değer yok. Dijital ödemede fark 28,0 puan.
3. **Gelir farkı:** En yoksul %40'ta hesap sahipliği %75,5, en zengin %60'ta %85,6 (2024). Fark 10,0 puan; 2021'de 21,2 puandı.
4. **Dayanıklılık (2024):** Yetişkinlerin %59,5'i acil parayı 30 günde hiç veya biraz zorlanarak bulabiliyor (üst-orta gelir %74,6). Resmî tasarruf edenler %27,9 (üst-orta gelir %55,4). Aile veya arkadaştan borçlananlar %29,5, bankadan borçlananlar (kart hariç) %11,3; kredi kartı sahipliği %43,7.
5. **İşletmeler ve şube ağı:** Banka kredisi olan firmalar 2019'da %34,8, 2024'te %26,2. 100.000 yetişkine düşen şube 2013'te 19,2, 2024'te 13,7; ATM 2024'te 81,1.
6. **Krediye kısıtlı firmalar (2019 → 2024):** Tamamen kısıtlı %22,0 → %31,4; kısmen kısıtlı %20,2 → %9,5; ikisinin toplamı %42,2 → %40,9. Toplam az değişti, bileşimi tamamen kısıtlıya kaydı. İki yıl tam karşılaştırılamaz (Sınırlılıklar).
   - Tamamen kısıtlı: dış finansmanı yok ve kredi başvurusu reddedilmiş ya da ihtiyacı olmaması dışında bir nedenle başvurmamış.
   - Kısmen kısıtlı: başvurusu kısmen onaylanmış; ya da dış finansmanı var ama başvurusu reddedilmiş veya ihtiyacı olmaması dışında bir nedenle başvurmamış.

## Sınırlılıklar

- **Türkiye'de görüşme biçimi her dalgada değişti:** 2011 yüz yüze, 2014 telefon, 2017 yüz yüze, 2021 telefon, 2024 yüz yüze. 2014 ve 2021 değerleri bazı göstergelerde komşu dalgalardan belirgin ayrılıyor (resmî tasarruf 2017 %22,9, 2021 %9,8, 2024 %27,9). Gerçek değişim ile yöntem etkisi ayrılamaz. Yüz yüze dalgaları (2011, 2017, 2024) kendi içinde karşılaştırmak daha güvenlidir. PL, RO, HU ve BR'de de 2021 telefonla yapıldı. Biçim her satırın notunda yazılı.
- **Örneklem küçük:** Türkiye'de dalga başına yaklaşık 1.000 kişi. 2024 için yayımlanan hata payı %95 güvenle en çok ±3,4 puan, 2014-2021 için ±3,7. Alt gruplarda ve farklarda belirsizlik daha büyüktür; birkaç puanlık değişimler anlamlı sayılmamalı.
- **2024 kapsamı:** Deprem nedeniyle Gaziantep ve Şanlıurfa ile Adana, Hatay ve Malatya'nın bir bölümü örneklem dışı (nüfusun yaklaşık %4'ü). Sonuçlar deprem bölgesini tam temsil etmez.
- **Soru değişimleri:**
  - Acil para sorusu 2014'te dört basamaklı "ne kadar mümkün", 2017'de "mümkün / değil", 2021'den beri önce ana kaynak sonra zorluk diye soruluyor. 2014-2024 artışı bu yüzden doğrudan okunmamalı. Tutar kişi başı gelirin 1/20'sidir ve her dalgada değişir.
  - 2021 anketi hesap ve borcu "tek başına veya başkasıyla birlikte" diye soruyordu; 2024 soru metninde bu ifade yok.
- **"Yetişkin" tanımı:** Findex'te her dalgada 15 yaş ve üstü. WDI şube ve ATM serileri de yetişkin başınadır, ancak kaynağı idari veridir.
- **DE ve HU 2024:** Yalnız hesap, banka kartı, telefon ve internet göstergeleri dolu. Veri dosyasının notuna göre 2024'te kullanım ve mali sağlık soruları yalnız düşük ve orta gelirli ülkelerde soruldu (PL ve RO için değerler yine de var). Aynı nota göre kırılımlar yalnız toplam değeri %10'u aşan göstergeler için veriliyor. Dünya toplamı da yalnız hesap, mobil para, telefon ve internet için yayımlanmış.
- **Toplamlar:** Findex toplamları nüfus ağırlıklıdır; hesap, mobil para, telefon ve internet dışındaki ECA değerleri Rusya'yı içermez. `FB.*` toplamları ülkelerin medyanı, `IC.FRM.*` toplamları ağırlıksız ortalamadır.
- **Kredi ve mevduat sahibi serileri kişi sayısı değildir:** Birçok ülke hesap sayısı bildiriyor ve tüzel kişiler dahil; TR 2024'te 1.000 yetişkine 2.516 mevduat sahibi görünüyor. Ülke karşılaştırmasında kullanılmamalı.
- **Sıçramalar:** TR mevduat (2010), HU ve ID şube (2019, 2011), ID ATM ve kredi (2012, 2018), DE ATM (2016) serilerinde API'de açıklanmayan sıçramalar var; notlara yazıldı.
- **Küçük işletme:** Enterprise Surveys göstergeleri 5+ çalışanlı kayıtlı firmaların tümü içindir; büyüklük kırılımı alınamadı. Mikro işletmeler (5'ten az çalışan) kapsam dışıdır.
- **Enterprise Surveys'te sınıflama değişti:** [Yöntem sayfasına](https://www.enterprisesurveys.org/en/methodology) göre Ağustos 2022'den beri ISIC Rev. 4 kullanılıyor ve mesleki, bilimsel ve teknik hizmetler de kapsama girdi. Türkiye'nin 2019 ve 2024 değerleri bu yüzden tam karşılaştırılamaz.
- **Yatırımını bankayla finanse eden firmalar, 2004-2005 (6 satır: TR 2004 ve 2005, DE, HU, PL, RO 2005):** Eski anket düzeninden geliyor. Dünya Bankası bu anketlerle sonrakileri karşılaştırırken dikkat istiyor; satır notlarında uyarı var.

## Doğrulama

- Tekrar eden `(indicator, region, period)` yok, boş değer yok, CSV ve JSON satır sayıları eşit. `--isle` ile yeniden üretimde sha256 aynı.
- **Dosya ile API, toplu:** Seçilen Findex değerleri Dünya Bankası API'siyle (kaynak 28) karşılaştırıldı: 19.101 değer aynı, 355'i farklı (hepsi yukarıda açıklanan `fin22a`). İkisi aynı kurumun yayını olduğundan bu, aktarım denetimidir; bağımsız doğrulama değildir.
- **Tekil sorgular, birebir tutan 9 değer:** TR kadın hesap 2024 (71,668), MX en yoksul %40 hesap 2022 (32,069), PL bankada tasarruf 2017 (32,562), ZA acil para 2021 (75,845), IN dijital ödeme 2014 (22,241), TR ücreti hesaba alanların payı 2024 (91,071), BR erkek hesap 2017 (WDI, 72,848), TR banka kredisi olan firma 2024 (26,185), RO ATM 2020 (63,296).
- **Uyuşmayan toplamlar:** WDI'deki hesap sahipliği toplamları Findex dosyasından farklı, ülke değerleri aynı. Findex 2024 mali yılı gelir sınıflarını kullanıyor. Findex ülke değerleri yetişkin nüfusuyla ağırlıklandırılıp iki sınıflamayla yeniden hesaplandı:

  | Toplam, yıl | Findex | FY2024 sınıflarıyla hesap | WDI | Bugünkü sınıflarla hesap |
  |---|---|---|---|---|
  | Üst-orta gelir, 2021 | 82,56 | 82,56 | 77,36 | 77,36 |
  | Üst-orta gelir, 2024 | 84,04 | 83,00 | 79,37 | 78,90 |
  | ECA, 2021 | 77,60 | 77,60 | 69,32 | 69,32 |
  | ECA, 2024 | 77,85 | 77,85 | 76,65 | 76,65 |

  Farkın ana nedeni sınıflama. ECA'da Rusya ve Bulgaristan artık yüksek gelirli sayılıp çıkıyor; üst-orta gelire Endonezya, Filipinler, Vietnam gibi ülkeler giriyor. Üst-orta gelir 2024 iki sınıflamayla da tam üretilemedi (1,0 ve 0,5 puan eksik); nedeni bilinmiyor. Dünya toplamındaki küçük fark (2024: 78,7 / 78,2) gelir sınıflamasıyla açıklanamaz ve nedeni bulunamadı. Pakette Findex 2025 değerleri var.
- **IMF'nin kendi verisiyle TR karşılaştırması (82 değer):** ATM, kredi kullanan ve mevduat sahibi serileri tüm yıllarda tuttu. Şubede yalnız 2023 farklı: WDI 14,18, IMF'nin güncel verisi 14,07.

## Yeniden üretme

```
python analiz/finansal_erisim_veri.py          # indir + işle
python analiz/finansal_erisim_veri.py --isle   # yalnız ham/finansal_erisim/ dosyalarından üret
```
