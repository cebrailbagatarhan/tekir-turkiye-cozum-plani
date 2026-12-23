# Hanelerin yoksunluğu azalıyor, faturanın ağırlığı geçmiyor

> Son beş yılda kira genel enflasyonu açık farkla, gıda az farkla geçti. Buna karşın temel ihtiyaçlarını karşılayamayanların payı 2021'den beri düşüyor; ücretlerin gelirden aldığı pay da 2022 dibinden toparlandı. İyileşme kırılgan: 2025'te fatura gecikmesi ve ısınma güçlüğü yeniden arttı, asgari ücretin alım gücü 2023 zirvesinin altında. Yön konusunda birkaç bağımsız ölçü birleşiyor; ortalama ücretteki artışın büyüklüğü ise bölümün en zayıf sayısı.

## Fiyat birikimi kirada ağır, gıdada daha ölçülü

Enflasyon düşünce fiyatlar düşmez, daha yavaş artar. Bir hanenin hissettiği yük, yılların üst üste binmesidir. Kasım 2021'den Kasım 2026'ya tüketici fiyatları 7,5 katına, gıda 8,4 katına, kira 14,1 katına çıktı [GC2, GC1, GC3].

```tablo
{"baslik": "Kira ve et enflasyonu açık farkla geçti, gıdanın bütünü biraz geçti", "alt": "Türkiye, yıllık değişim, %, kasım ayları; son sütun Kasım 2021 = 1", "kaynak": "Eurostat prc_hicp_minr; genel enflasyon TÜİK", "not": "Son sütun beş yıllık oranın çarpımıdır.", "kose": "Kalem", "satirlar": [{"ad": "Genel (TÜFE)", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "TÜFE yıllık değişim", "region": "TR", "source": "TÜİK (TCMB tablosu)"}, {"ad": "Fiili kira", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Fiili kira", "region": "TR"}, {"ad": "Gıda", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Gıda", "region": "TR"}, {"ad": "Et", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Et", "region": "TR"}, {"ad": "Süt, peynir, yumurta", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Süt, peynir ve yumurta", "region": "TR"}, {"ad": "Ekmek ve tahıllar", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Ekmek ve tahıllar", "region": "TR"}, {"ad": "Sebze", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Sebze", "region": "TR"}, {"ad": "Meyve", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Meyve", "region": "TR"}, {"ad": "Yağlar", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Yağlar", "region": "TR"}], "sutunlar": [{"ad": "Kas 2022", "period": "2022-11"}, {"ad": "Kas 2023", "period": "2023-11"}, {"ad": "Kas 2024", "period": "2024-11"}, {"ad": "Kas 2025", "period": "2025-11"}, {"ad": "Kas 2026", "period": "2026-11"}, {"ad": "Beş yılda kaç kat", "girdiler": [{"period": "2022-11"}, {"period": "2023-11"}, {"period": "2024-11"}, {"period": "2025-11"}, {"period": "2026-11"}], "formul": "(1+v[0]/100)*(1+v[1]/100)*(1+v[2]/100)*(1+v[3]/100)*(1+v[4]/100)"}]}
```

Gıdanın öteki fiyatlara göre pahalanması bu beş yılda %12,1 [GC5]. Tek başına büyük görünmeyebilir. Ama yoksul hane gelirinin daha büyük bölümünü gıdaya ayırır, bu yüzden aynı fark ona daha pahalıya gelir. Sepetin içi de eşit değil: et 10,2, süt ürünleri ve yumurta 7,5, ekmek ve tahıllar 7,7 katına çıktı [GC6, GC89, GC90]. Kasım 2026'da sebze yıllık %64,5, meyve %3,5 arttı [GC7, GC8]. Sebze ve meyve fiyatı hava ve hasatla oynadığı için bu tek aylık oranlar eğilim sayılmaz.

```sekil
{"tur": "cizgi", "baslik": "Gıda enflasyonu 2022 zirvesinden indi, 2025'ten beri %30 dolayında takılı", "alt": "Yıllık değişim, %, Ocak 2018 – Kasım 2026", "kaynak": "Eurostat prc_hicp_minr", "baslangic": 2018, "seriler": [{"ad": "Türkiye", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Gıda", "region": "TR"}, {"ad": "AB-27", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Gıda", "region": "AB-27"}, {"ad": "Romanya", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Gıda", "region": "RO"}, {"ad": "Macaristan", "dosya": "veriler/bakim-fiyat-2026-12-21.csv", "indicator": "HICP yıllık değişim: Gıda", "region": "HU"}]}
```

Gıda enflasyonu Kasım 2022'de %102,1 idi, Kasım 2026'da %31,2'ye inmiş durumda [GC12, GC9]. Düşüşün çoğu 2024'te yaşandı. Ondan sonra oran bir süredir aynı bantta dalgalanıyor. AB'de gıda fiyatları beş yılın tamamında %33,2 arttı [GC4]; Türkiye'de bu kadar artış şimdi yaklaşık bir yılda oluyor. Kasım 2026'da AB'nin yıllık gıda enflasyonu %1,0, Macaristan'da ise gıda fiyatları %4,8 geriledi [GC11, GC88].

Bu fark önemli, çünkü gıda çoğu zaman dünya fiyatlarıyla ya da savaşla açıklanır. Aynı küresel koşullarda komşu pazarlarda fiyat artışı durmuşken Türkiye'de sürmesi, asıl farkın içeride olduğuna işaret ediyor. Genel enflasyon, kur ve yurt içi tarım maliyetleri aday nedenler; bu bölümün serileri aralarında seçim yapmaya yetmiyor.

Kiradaki birikim hane tipleri arasında bir ayrım çizer. Kendi evinde oturan bir hane için son beş yılın enflasyonu büyük ölçüde mutfak, ulaşım ve fatura demekti. Kiracı hane aynı yıllarda bunların üstüne çok daha hızlı artan bir kalem taşıdı. Ortalama enflasyon oranı bu iki haneyi tek sayıda buluşturur ve ikisini de tam anlatmaz. Kiranın ayrıntısı konut bölümünde.

## Enerji ucuz, ama ısınmak zor

Elektrik ve doğal gazda tarifeler uzun süre genel enflasyonun gerisinde tutulmuş görünüyor. 2021'in ikinci yarısından 2026'nın ilk yarısına hane elektriği lira cinsinden 3,8 katına, doğal gaz 6,1 katına çıktı [GC13, GC14]. Tüketici fiyatları yalnız Kasım 2025'e kadar 5,8 katına çıkmıştı [GC82].

```sekil
{"tur": "cubuk", "baslik": "Hane elektriği, alım gücüne göre de altı bölge içinde en ucuz", "alt": "Vergiler dahil hane elektrik fiyatı, 100 kWh için satın alma gücü birimi, 2026 ilk yarı", "kaynak": "Eurostat nrg_pc_204", "bol": 0.01, "basamak": 1, "satirlar": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Hane elektrik fiyatı (2.500–4.999 kWh/yıl, vergiler dahil), SAGP", "region": "TR", "period": "2026-S1"}, {"ad": "AB-27", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Hane elektrik fiyatı (2.500–4.999 kWh/yıl, vergiler dahil), SAGP", "region": "AB-27", "period": "2026-S1"}, {"ad": "Polonya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Hane elektrik fiyatı (2.500–4.999 kWh/yıl, vergiler dahil), SAGP", "region": "PL", "period": "2026-S1"}, {"ad": "Romanya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Hane elektrik fiyatı (2.500–4.999 kWh/yıl, vergiler dahil), SAGP", "region": "RO", "period": "2026-S1"}, {"ad": "Macaristan", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Hane elektrik fiyatı (2.500–4.999 kWh/yıl, vergiler dahil), SAGP", "region": "HU", "period": "2026-S1"}, {"ad": "Bulgaristan", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Hane elektrik fiyatı (2.500–4.999 kWh/yıl, vergiler dahil), SAGP", "region": "BG", "period": "2026-S1"}]}
```

Şekildeki ölçü satın alma gücü birimidir: farklı ülkelerdeki fiyat düzeylerini eşitleyen yapay bir para. Bu ölçüyle Türkiye'de hane elektriği AB ortalamasının %47'si, doğal gaz %46'sı kadar [GC15, GC16]. Yine de 2025'te nüfusun %19,5'i evini yeterince ısıtamadığını söylüyor; AB'de bu oran %8,8, elektriğin Türkiye'dekinin üç katına satıldığı Polonya'da %3,2 [GC19, GC20, GC21].

Bu çelişki, enerji yoksulluğunun yalnız birim fiyatla ölçülemeyeceğini gösteriyor. Düşük gelir, yalıtımı zayıf ev ve yakıt türü de işin içinde. Polonya'nın geçmişi bunun değişebileceğini gösteriyor: orada ısınma güçlüğü 2015'te %7,5'ti [GC102] ve elektrik pahalanırken bile azaldı. Türkiye'de hangisinin ağır bastığını bu veriler ayırmıyor. Ayrıca ucuz tarife kalıcı bir güvence değil: enerji enflasyonu Kasım 2026'da yıllık %48,3 ile genel oranın çok üstündeydi [GC17]. Isınma güçlüğü 2016'da %24,2'ydi; o günden bu yana inişi yavaş ve kesintili [GC29]. Isınma verisi 2025'e ait olduğu için bu artışın etkisini henüz içermiyor.

## Ciddi yoksunluk dört yıldır azalıyor

"Ciddi maddi ve sosyal yoksunluk", bir kişinin on üç temel ihtiyaçtan en az yedisini parasızlıktan karşılayamamasıdır. Listede et ya da eşdeğeri bir öğün, beklenmedik gideri karşılama, evi ısıtma, eskiyen giysiyi yenileme gibi maddeler var. Türkiye'de oran 2021'de %18,2 ile zirve yaptı, 2025'te %12,0'a indi [GC31, GC32]. 18 yaş altında düşüş daha büyük: %27,0'dan %17,1'e [GC34, GC35].

```sekil
{"tur": "kucuk", "baslik": "Dört sıkıntı ölçüsünde uzun dönem yönü aşağı, 2025'te ikisi yeniden yükseldi", "alt": "Nüfusun %'si, 2015 – 2025", "kaynak": "Eurostat, EU-SILC", "not": "Isınma serisinde 2015 ile 2016 arasındaki sıçrama yöntem farkından olabilir. Yoksunluk serisi Türkiye için 2017'de başlıyor.", "sutun": 2, "ortak_eksen": true, "paneller": [{"ad": "Ciddi yoksunluk", "seriler": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Ciddi maddi ve sosyal yoksunluk, tüm nüfus", "region": "TR"}, {"ad": "AB-27", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Ciddi maddi ve sosyal yoksunluk, tüm nüfus", "region": "AB-27"}]}, {"ad": "Faturasını geciktiren", "seriler": [{"ad": "Türkiye", "dosya": "veriler/claude-tr-avrupa-saglik-hane-2026-12-14.csv", "indicator": "Fatura ödemesi gecikmiş nüfus payı", "region": "TR"}, {"ad": "AB-27", "dosya": "veriler/claude-tr-avrupa-saglik-hane-2026-12-14.csv", "indicator": "Fatura ödemesi gecikmiş nüfus payı", "region": "AB-27"}]}, {"ad": "Evini ısıtamayan", "seriler": [{"ad": "Türkiye", "dosya": "veriler/claude-tr-avrupa-saglik-ulasim-2026-12-14.csv", "indicator": "Evini yeterince ısıtamayan nüfus payı", "region": "TR"}, {"ad": "AB-27", "dosya": "veriler/claude-tr-avrupa-saglik-ulasim-2026-12-14.csv", "indicator": "Evini yeterince ısıtamayan nüfus payı", "region": "AB-27"}]}, {"ad": "Muayene olamayan", "seriler": [{"ad": "Türkiye", "dosya": "veriler/claude-tr-avrupa-saglik-hane-2026-12-14.csv", "indicator": "Karşılanmamış tıbbi muayene ihtiyacı (pahalı, uzak veya bekleme listesi)", "region": "TR"}, {"ad": "AB-27", "dosya": "veriler/claude-tr-avrupa-saglik-hane-2026-12-14.csv", "indicator": "Karşılanmamış tıbbi muayene ihtiyacı (pahalı, uzak veya bekleme listesi)", "region": "AB-27"}]}]}
```

Bu, yüksek enflasyon yıllarında beklenenin tersi. Oran gelir dağılımından değil, hanenin neyi karşılayabildiğinden hesaplandığı için bu iyileşme "herkes birlikte yoksullaştı" açıklamasıyla geçiştirilemez. Daha geniş bir ölçü olan yoksulluk veya sosyal dışlanma riski de aynı yönde: 2020'de %34,1, 2025'te %29,8 [GC40, GC41]. Bu ölçü düşük geliri, ciddi yoksunluğu ve çok az çalışan hanede yaşamayı birlikte sayar. AB'de değeri %20,9 [GC42].

Peki fiyatlar bu kadar artarken yoksunluk nasıl düştü? Verinin izin verdiği en makul okuma gelir tarafında. Bir sonraki başlıklarda görüleceği gibi ücretlerin milli gelirdeki payı 2022'den sonra hızla toparlandı ve hane tüketimi büyümeyi sürdürdü. Yoksunluk sorusu dayanıklı mal, giyim ve internet gibi göreli fiyatı yavaş artan kalemleri de içeriyor. Kasım 2026'da mallar yıllık %26,3, hizmetler %36,2 pahalandı [GC98, GC99]. Mal enflasyonu geride kaldıkça bu kalemlere ulaşmak kolaylaşmış olabilir. Bunlar zamanlaması uyan açıklamalar, sınanmış nedenler değil.

Düzey ise hâlâ yüksek. AB'de ciddi yoksunluk %6,3, çocuklarda %7,9 [GC33, GC36]. Türkiye'nin oranı AB'nin 1,9 katı [GC92]. Türkiye'de her altı çocuktan biri bu durumda; daha geniş riskte ise çocukların payı %37,6 [GC43]. Çocuklu hanelerin yetişkin ortalamasından kötü durumda olması iki ölçüde de görülüyor. Romanya karşılaştırması da öğretici: 2017'de oran orada %32,4, Türkiye'de %15,4'tü [GC37, GC39]. 2025'te Romanya %16,8'e indi [GC38]. Türkiye'nin iyileşmesi gerçek, fakat Romanya'daki değişimin yanında yavaş. İki ülke arasındaki fark 17,0 puandan 4,8 puana indi [GC100, GC101].

## Fatura ve ısınmada 2025 geri adım yılı

Elektrik, su ya da gaz faturasını son on iki ayda parasızlıktan geciktirenlerin payı 2015'te %33,2 idi. 2024'te %14,1'e kadar indi, 2025'te %17,6'ya çıktı [GC22, GC23, GC24]. Evini ısıtamayanlar da 2024'te %15,1 iken bir yılda 4,4 puan arttı [GC18, GC84].

```tablo
{"baslik": "Türkiye enerji yükünde kümenin üst ucunda, sağlığa beyan edilen erişimde alt ucunda", "alt": "Nüfusun ya da 18 yaş altının %'si, 2025", "kaynak": "Eurostat, EU-SILC", "kose": "Ülke", "satirlar": [{"ad": "Türkiye", "region": "TR", "period": "2025"}, {"ad": "Romanya", "region": "RO", "period": "2025"}, {"ad": "Macaristan", "region": "HU", "period": "2025"}, {"ad": "Polonya", "region": "PL", "period": "2025"}, {"ad": "AB-27", "region": "AB-27", "period": "2025"}], "sutunlar": [{"ad": "Ciddi yoksunluk", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Ciddi maddi ve sosyal yoksunluk, tüm nüfus"}, {"ad": "Ciddi yoksunluk, çocuk", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Ciddi maddi ve sosyal yoksunluk, 18 yaş altı"}, {"ad": "Fatura gecikmesi", "dosya": "veriler/claude-tr-avrupa-saglik-hane-2026-12-14.csv", "indicator": "Fatura ödemesi gecikmiş nüfus payı"}, {"ad": "Evini ısıtamayan", "dosya": "veriler/claude-tr-avrupa-saglik-ulasim-2026-12-14.csv", "indicator": "Evini yeterince ısıtamayan nüfus payı"}, {"ad": "Muayene olamayan", "dosya": "veriler/claude-tr-avrupa-saglik-hane-2026-12-14.csv", "indicator": "Karşılanmamış tıbbi muayene ihtiyacı (pahalı, uzak veya bekleme listesi)"}]}
```

İki gösterge aynı yılda aynı yöne döndü. Bu, tek bir sorudaki ölçüm oynamasından daha güçlü bir işaret. Yine de temkin gerekiyor: 2024 değerleri ikisinde de önceki yıllardan belirgin düşüktü. 2025'i bozulma saymak kadar, 2024'ü olağan dışı iyi bir yıl saymak da mümkün. İki okumayı 2026 anketi ayıracak.

Tablo Türkiye'nin yerini de gösteriyor. Beş ülke ve bölge içinde ısınma güçlüğünde Türkiye en yüksek değere sahip. Fatura gecikmesinde Romanya ile başa baş: orada oran %17,7, AB'de %7,0 [GC30, GC25]. On yıllık bakış daha olumlu: 2015'te Türkiye'nin oranı AB'nin 3,5 katıydı, 2025'te 2,5 katı [GC93, GC94]. Yoksunluk düşerken faturanın takılı kalması, hanelerin önce mutfak ve giyim gibi kalemleri toparladığını, düzenli ödemelerde ise payının dar kaldığını düşündürüyor.

## Ücretler toparlandı, ama ne kadar olduğu belirsiz

Asgari ücreti ülkeler arasında karşılaştırmak için yine satın alma gücü birimi kullanılıyor. Türkiye'de brüt asgari ücret 2022'nin başında 700 birimdi, 2023'ün ikinci yarısında 1.153'e çıktı, 2025'te 973'e geriledi [GC44, GC45, GC46]. Zirveden kayıp %15,6 [GC95]. Yani 2023'teki büyük zam kalıcı bir basamak olmadı; ardından gelen enflasyon onun bir bölümünü geri aldı.

```sekil
{"tur": "nokta", "baslik": "Asgari ücretin alım gücü arttı, ama karşılaştırma ülkelerinden daha yavaş", "alt": "Brüt aylık asgari ücret, satın alma gücü birimi, ocak ayları", "kaynak": "Eurostat earn_mw_cur", "not": "Türkiye için 2026 değeri pakette yok, bu yüzden 2025 kullanıldı.", "basamak": 0, "once_ad": "2018", "sonra_ad": "2025", "satirlar": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "TR", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}, {"ad": "Polonya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "PL", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}, {"ad": "Romanya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "RO", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}, {"ad": "Macaristan", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "HU", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}, {"ad": "Bulgaristan", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "BG", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}, {"ad": "Portekiz", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "PT", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}, {"ad": "İspanya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "ES", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}, {"ad": "Almanya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Aylık brüt asgari ücret, SAGP", "region": "DE", "once": {"period": "2018-S1"}, "sonra": {"period": "2025-S1"}}]}
```

2018'den 2025'e artış %25,4. Aynı sürede Polonya'da %81,8, Bulgaristan'da %75,3, Romanya'da %68,2, Macaristan'da %43,9 [GC47, GC48, GC50, GC49, GC51]. Şekildeki sekiz ülke içinde en yavaş artış Türkiye'nin. Türkiye 2018'de Romanya ve Macaristan'ın önündeydi; 2025'te yalnız Macaristan ve Bulgaristan'ı az farkla geçiyor.

2026 için net asgari ücret 28.075,5 lira olarak belirlendi [GC52]. Kaynak kaydına göre bu %27'lik bir artış. Kasım 2026'nın yıllık enflasyonuyla karşılaştırınca alım gücü bir yılda yaklaşık %2,4 azalmış oluyor [GC53]. Yılda tek zam yapılan bir düzende gerçek kayıp yıl içinde büyür: ocakta ücret yeni, aralıkta eskidir. Avro karşılığı da bunu gösteriyor: brüt ücret 2026'nın ocak ayında 654, temmuzda 621 avroydu [GC96, GC97]. Avro karşılığı yurt içi alım gücünü ölçmez, yalnız aynı liranın kur karşısında nasıl eridiğini gösterir.

Ortalama ücrette tablo daha parlak ve daha kuşkulu. OECD'ye göre Türkiye'de reel ortalama ücret 2022'den 2024'e %55,7 arttı ve OECD ortalamasının %59'undan %89'una yükseldi [GC54, GC55, GC56].

```sekil
{"tur": "cizgi", "baslik": "Ortalama ücret verisi 2022'den sonra olağan dışı sıçrıyor", "alt": "Tam zamanlı eşdeğer çalışan başına yıllık ücret, bin dolar, 2025 sabit fiyatları ve satın alma gücüyle, 2010 – 2025", "kaynak": "OECD AV_AN_WAGE", "not": "Türkiye serisi 2024'te bitiyor. 1990-2009 arasında aynı değer tekrarlandığı için o yıllar gösterilmedi.", "baslangic": 2010, "bol": 1000, "seriler": [{"ad": "Türkiye", "dosya": "dallar/veriler/dot-nufus-ucret-2026-12-14.csv", "indicator": "Ortalama yıllık ücret (2025 sabit fiyatları, SAGP)", "region": "Türkiye"}, {"ad": "OECD ortalaması", "dosya": "dallar/veriler/dot-nufus-ucret-2026-12-14.csv", "indicator": "Ortalama yıllık ücret (2025 sabit fiyatları, SAGP)", "region": "OECD ortalaması"}, {"ad": "İspanya", "dosya": "dallar/veriler/dot-nufus-ucret-2026-12-14.csv", "indicator": "Ortalama yıllık ücret (2025 sabit fiyatları, SAGP)", "region": "İspanya"}, {"ad": "Güney Kore", "dosya": "dallar/veriler/dot-nufus-ucret-2026-12-14.csv", "indicator": "Ortalama yıllık ücret (2025 sabit fiyatları, SAGP)", "region": "Güney Kore"}, {"ad": "Meksika", "dosya": "dallar/veriler/dot-nufus-ucret-2026-12-14.csv", "indicator": "Ortalama yıllık ücret (2025 sabit fiyatları, SAGP)", "region": "Meksika"}]}
```

Aynı iki yılda çalışan başına üretim %2,8 arttı [GC57]. İki sayı arasındaki uçurum iki şekilde kapanabilir. Birincisi, ücretlerin pastadan aldığı pay büyümüş olabilir. Ulusal hesaplar bunu destekliyor: çalışanlara ödenen gelirin brüt katma değere oranı 2022'de %26,1'e düşmüştü, 2024'te %36,9'a çıktı [GC59, GC60]. İkincisi, çok yüksek enflasyonda yıllık ortalama ücreti sabit fiyata çevirmek büyük hata üretebilir. İki etken birlikte çalışıyor olabilir. Yön inandırıcı, büyüklük değil.

```sekil
{"tur": "cizgi", "baslik": "Emeğin milli gelirdeki payı 2022'de dip yaptı, sonra toparlandı", "alt": "Emek gelirinin GSYH içindeki payı, %, 2015 – 2025", "kaynak": "ILO modellenmiş tahmin", "not": "Kendi hesabına çalışanların emek geliri de tahmin edilerek katılır.", "seriler": [{"ad": "Türkiye", "dosya": "veriler/claude-tr-yurtdisi-emek-sosyal-2026-12-21.csv", "indicator": "Emek payı (emek gelirinin GSYH payı)", "region": "TR"}, {"ad": "Polonya", "dosya": "veriler/claude-tr-yurtdisi-emek-sosyal-2026-12-21.csv", "indicator": "Emek payı (emek gelirinin GSYH payı)", "region": "PL"}, {"ad": "Romanya", "dosya": "veriler/claude-tr-yurtdisi-emek-sosyal-2026-12-21.csv", "indicator": "Emek payı (emek gelirinin GSYH payı)", "region": "RO"}, {"ad": "Macaristan", "dosya": "veriler/claude-tr-yurtdisi-emek-sosyal-2026-12-21.csv", "indicator": "Emek payı (emek gelirinin GSYH payı)", "region": "HU"}, {"ad": "Meksika", "dosya": "veriler/claude-tr-yurtdisi-emek-sosyal-2026-12-21.csv", "indicator": "Emek payı (emek gelirinin GSYH payı)", "region": "MX"}]}
```

Payın toparlanması bir kazanımdan çok kaybın geri alınması. 2016'da ücretlerin katma değere oranı %36,3'tü, 2025'te %36,6 [GC58, GC61]. ILO'nun kendi hesabına çalışanları da kapsayan ölçüsü aynı dalgayı çiziyor: 2022'de %28,6, 2025'te %41,1 [GC86, GC87]. Toparlanma 2025'te durdu.

En yeni veri olan brüt ücret-maaş endeksi 2026'nın üçüncü çeyreğinde yıllık %34,2 arttı [GC62]. O çeyrekte ortalama enflasyon %31,0'dı, yani reel artış yaklaşık %2,4 [GC63, GC64]. Bu endeks toplam ücret ödemesini izler; çalışan sayısındaki değişimi de içerdiği için kişi başına kazanç daha farklı olabilir.

## Doktora erişim beyanı iyi, sistemin kapasitesi dar

Pahalılık, uzaklık ya da sıra yüzünden muayene olamadığını söyleyenler 2015'te %6,8 idi, 2025'te %0,7'ye indi [GC26, GC27]. AB ortalaması %2,4 [GC28]. Yaşam koşulları göstergeleri arasında Türkiye'nin AB'den açıkça iyi göründüğü yer burası.

Kapasite verisi aynı parlaklıkta değil. 2024'te 100 bin kişiye 259 hekim düşüyordu; 2014'te 176'ydı, Polonya'da ise 390 [GC65, GC67, GC66]. Hastane yatağı 314, AB'de 507 [GC69, GC70]. Sağlık harcamasının %19,0'ı doğrudan hanenin cebinden çıkıyor (2023) [GC68]. Anket sorusu muayeneye ulaşıp ulaşmadığını sorar. Muayenenin süresini, uzman randevusunu, tedavinin sonucunu ve diş sağlığını kapsamaz. İki bulgu bu yüzden çelişmiyor: kapıdan girmek kolaylaştı, içerideki kapasite hâlâ sınırlı. Hekim sayısı hızla arttığı için bu fark kapanıyor, ama tanımlar ülkeler arasında tam örtüşmez; Polonya karşılaştırması yaklaşık okunmalı. Eurostat da erişim sorusunda ülkeler arası farkların beklentilerden etkilenebileceği uyarısını yapıyor. En güvenilir okuma, Türkiye'nin kendi geçmişiyle karşılaştırılması; o da açık bir iyileşme gösteriyor.

## Güven düşük, satışlar yüksek

Tüketici güven göstergesi olumlu yanıtlarla olumsuz yanıtların farkıdır. Haziran 2022'de −36,8'e inmişti, Eylül 2026'da −8,5'e kadar çıktı, Kasım'da −13,6'ya geriledi [GC72, GC73, GC71]. AB'de Kasım değeri −16,5 [GC74]. Haneler hâlâ karamsar, ama AB'dekilerden daha karamsar değil.

```sekil
{"tur": "cizgi", "baslik": "Hane güveni 2022 dibinden çıktı ama sıfırın altında", "alt": "Tüketici güven göstergesi, olumlu ve olumsuz yanıtların farkı, puan, Ocak 2022 – Kasım 2026", "kaynak": "Avrupa Komisyonu iş ve tüketici anketleri", "sifir": true, "seriler": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Tüketici güven göstergesi", "region": "TR"}, {"ad": "AB-27", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Tüketici güven göstergesi", "region": "AB-27"}]}
```

Satışlar ise bambaşka bir hikâye anlatıyor. Enflasyondan arındırılmış perakende satış hacmi Eylül 2021'den Eylül 2026'ya 2,0 katına çıktı [GC75].

```sekil
{"tur": "cizgi", "baslik": "Perakende satış hacmi beş yılda ikiye katlandı", "alt": "Enflasyondan ve mevsim etkisinden arındırılmış endeks, 2015 = 100, Ocak 2015 – Eylül 2026", "kaynak": "OECD KEI (Türkiye verisi TÜİK)", "baslangic": 2015, "basamak": 0, "seriler": [{"ad": "Türkiye", "dosya": "dallar/veriler/dot-perakende-otomobil-2026-12-15.csv", "indicator": "Perakende satış hacmi, endeks (mevsimsellikten arındırılmış)", "region": "Türkiye"}]}
```

Haneler gerçekten iki kat mı tüketiyor? Ulusal hesaplar daha düşük bir sayı veriyor: hane tüketimi 2021'in ikinci çeyreğinden 2026'nın ikinci çeyreğine reel olarak %44,9 arttı [GC76]. Perakende, salgın yıllarını kapsayan önceki iki yılda da 1,2 katına çıkmıştı [GC83]. Hane tüketimi en hızlı dönemini 2022'de yaşadı, o yılın ikinci çeyreğinde yıllık artış %16,1'di [GC91]. Aradaki farkın olası nedenleri var. Perakende yalnız mağaza satışını sayar; kira, sağlık ve eğitim gibi hizmetleri saymaz. Turistlerin alışverişi ve enflasyondan kaçmak için öne çekilen dayanıklı mal alımı da perakendeye girer. Hangisinin ne kadar etkili olduğunu bu paketler göstermiyor. Perakende hacmini hanelerin refah ölçüsü gibi okumak bu yüzden yanlış olur.

Üstelik ivme azalıyor. Perakende büyümesi Ocak 2026'daki %19,6'dan Ekim'de %5,5'e indi [GC77, GC78]. Otomobil kayıtları Ağustos 2026'da yıllık %30,3 azaldı [GC80]. Bu seri aydan aya sert oynar ve vergi ya da kampanya beklentisiyle öne çekilen alımlardan etkilenir; tek ayı eğilim saymak yanlış olur. Yine de 2026'nın ilk sekiz ayının yedisinde kayıtlar bir yıl öncesinin altındaydı. Hane tüketimi ikinci çeyrekte %3,5 büyüdü [GC79]. Satışların düzeyi yüksek, yönü yavaşlama.

## Ters yöndeki işaretler

- **Yoksunluk düşerken fatura sıkıntısı arttı.** Bölümün ana bulgusuna en güçlü itiraz 2025 anketinin içinden geliyor. İki eğilimden hangisinin süreceği belli değil.
- **Asgari ücret ile ortalama ücret ters yönde.** 2023'ten sonra asgari ücretin alım gücü geriledi, ortalama ücret arttı. İkisi de doğruysa kazanç alt basamağa eşit ulaşmadı.
- **Beklenti gerçekleşmeden kötü.** Haneler gelecek on iki ay için %43,2 enflasyon bekliyor, gerçekleşen oran %30,1 [GC81, GC10]. Haneler iyileşmeyi henüz yaşamıyor ya da ona güvenmiyor.
- **Gıda baskısı hafifleyebilir.** Gıda enflasyonu Ekim 2026'da %27,0'ydi [GC85]. Kasım'daki artış sebzeden geldiyse geçici olabilir.

## Veriden çıkmayanlar

**2026'da hanelerin durumu.** Yoksunluk, fatura ve ısınma verileri 2025 anketinde bitiyor. 2026'daki enerji zamlarının etkisi burada yok.

**Kendi hanenizin enflasyonu.** Kat hesapları ortalama sepete ait. Kiracı, emekli ya da çok çocuklu hanenin sepeti farklıdır.

**Asgari ücretle kaç kişinin geçindiği.** Paketlerde asgari ücretli sayısı ya da ücret dağılımı yok.

**Ücret serisinin uzun geçmişi.** OECD dosyasında Türkiye için 1990-2009 arasında her yıl aynı değer yazıyor. Bu gerçek bir durgunluk değil, veri boşluğunun tek sayıyla doldurulmuş hâline benziyor; o yıllardan sonuç çıkarılmadı.

**Borçla tüketim.** Satışların ne kadarının krediyle döndüğü bu bölümün verisinden görülmez.

## İzlenecek ölçümler

- **Fatura gecikmesi ve ısınma güçlüğü (yıllık).** 2026'da ikisi de yeniden düşerse 2025 bir sapmaydı; artarsa enerji yükü yoksunluktaki iyileşmeyi geri alıyor demektir.
- **Ciddi yoksunluk, 18 yaş altı (yıllık).** Düşüşün durması, toparlanmanın yoksul çocuklu hanelere ulaşmadığını gösterir.
- **Asgari ücret artışı ile enflasyonun farkı (yıllık karar, aylık enflasyon).** Artış, zam dönemindeki enflasyonun üstünde kalırsa alım gücü kaybı yorumu değişir.
- **Ücretlerin katma değere oranı (yıllık).** 2025'teki duraklama düşüşe dönerse toparlanma sona ermiştir.
- **Gıda ile genel enflasyon farkı (aylık).** Farkın birkaç ay üst üste eksiye geçmesi mutfak yükünün hafiflediğine işaret eder.
- **Perakende hacmi ile tüketici güveni (aylık).** Satışlar güvene yaklaşarak yavaşlarsa yüksek satışların öne çekilmiş alımlardan geldiği okuması güçlenir.
