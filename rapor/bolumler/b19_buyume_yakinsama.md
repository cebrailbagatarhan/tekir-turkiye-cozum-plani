# Türkiye hızlı büyüyor, ama son yıllarda kazancın azı verimlilikten geliyor

> Kişi başı gelir çeyrek yüzyılda iki buçuk katına çıktı. Türkiye bu sürede Meksika’yı geçti, ama Polonya’ya göre yeri 2000’dekiyle neredeyse aynı kaldı. 2021’den sonraki büyümenin büyük bölümü daha çok kişinin çalışmasıyla gerçekleşti; çalışan başına üretim az arttı. Talep yanında yükü tüketim taşıdı, ihracat hacmi küçüldü. Gelir düzeyi ve talep bileşimi için dayanak sağlam, verimlilik bulgusu ise istihdam tahminine bağlı olduğu için orta güçtedir.

Bu bölüm üç soruya bakıyor. Türkiye zengin ülkelere yaklaşıyor mu? Büyümeyi hangi harcama kalemi sürüklüyor? Bu hız sürebilir mi? Kullanılan ana ölçü gayrisafi yurt içi hasıla, kısaca GSYH: bir ülkede bir yılda üretilen mal ve hizmetlerin toplam değeri. Ülkeleri karşılaştırırken satın alma gücü paritesiyle düzeltilmiş değerler kullanıldı. Bu düzeltme, aynı sepetin ülkeden ülkeye farklı fiyatla satılmasını hesaba katar. Aksi söylenmedikçe değerler reeldir, yani fiyat artışından arındırılmıştır.

## Yakınsama gerçek, ama kime baktığınıza göre değişiyor

Türkiye’nin kişi başı GSYH’si 2000’de 14.857 dolar [BY1], 2025’te 37.402 dolar [BY2] oldu. İkisi de 2021 fiyatlarıyla ve satın alma gücüne göre ölçülmüştür. Gelir yirmi beş yılda 2,5 katına [BY3] çıktı. Bu tek başına güçlü bir sonuç. Yakınsama ise başka bir soru sorar: Türkiye, benzer ülkelerden daha mı hızlı büyüdü?

```sekil
{"tur": "cizgi", "baslik": "Türkiye Meksika’yı geçti, Romanya ve Polonya’nın arkasında kaldı", "alt": "Kişi başı GSYH, satın alma gücüne göre, 2021 sabit uluslararası doları, 2000-2025", "kaynak": "Dünya Bankası Dünya Kalkınma Göstergeleri (WDI)", "seriler": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "TR"}, {"ad": "Polonya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "PL"}, {"ad": "Romanya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "RO"}, {"ad": "Macaristan", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "HU"}, {"ad": "Meksika", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "MX"}, {"ad": "Brezilya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "BR"}], "baslangic": 2000, "basamak": 0, "yukseklik": 3.3}
```

Yanıt karşılaştırılan ülkeye bağlı. Meksika’nın kişi başı geliri 2000’de Türkiye’den yüksekti; Türkiye o yıl Meksika düzeyinin %73 [BY4]’ü kadardı. 2025’te bu oran %171 [BY5] oldu. Buradaki farkın bir kısmı Türkiye’nin hızından, bir kısmı Meksika’nın neredeyse yerinde saymasından geliyor. Romanya’da tablo ters. İki ülke 2000’de aynı düzeydeydi, oran %101 [BY6] idi. Romanya 2000’lerde öne geçti; Türkiye’nin oranı 2014’te %90 [BY7]’a, 2019’da %80 [BY8]’e indi. 2025’te %91 [BY9] ile ara yarı yarıya kapandı.

```tablo
{"baslik": "Türkiye’nin göreli yeri Meksika’ya karşı yükseldi, Polonya’ya karşı 2000 düzeyinde", "alt": "Türkiye’nin kişi başı GSYH’si, karşı ülkenin yüzdesi olarak", "kaynak": "Dünya Bankası Dünya Kalkınma Göstergeleri (WDI); oranlar hesaplandı", "kose": "Karşı ülke", "basamak": 0, "satirlar": [{"ad": "Polonya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "PL"}, {"ad": "Romanya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "RO"}, {"ad": "Macaristan", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "HU"}, {"ad": "Meksika", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "MX"}, {"ad": "Brezilya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "BR"}, {"ad": "Endonezya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, 2021 sabit uluslararası $", "region": "ID"}], "sutunlar": [{"ad": "2000", "girdiler": [{"region": "TR", "period": "2000"}, {"period": "2000"}], "formul": "v[0]/v[1]*100"}, {"ad": "2010", "girdiler": [{"region": "TR", "period": "2010"}, {"period": "2010"}], "formul": "v[0]/v[1]*100"}, {"ad": "2014", "girdiler": [{"region": "TR", "period": "2014"}, {"period": "2014"}], "formul": "v[0]/v[1]*100"}, {"ad": "2019", "girdiler": [{"region": "TR", "period": "2019"}, {"period": "2019"}], "formul": "v[0]/v[1]*100"}, {"ad": "2022", "girdiler": [{"region": "TR", "period": "2022"}, {"period": "2022"}], "formul": "v[0]/v[1]*100"}, {"ad": "2025", "girdiler": [{"region": "TR", "period": "2025"}, {"period": "2025"}], "formul": "v[0]/v[1]*100"}]}
```

Polonya en öğretici örnek. Türkiye 2000’de Polonya düzeyinin %80 [BY10]’i, 2014’te %82 [BY11]’si, 2019’da %75 [BY12]’i kadardı. 2025’te oran %79 [BY13]. Yirmi beş yıllık hızlı büyüme, Polonya’ya göre konumu değiştirmedi. Polonya da aynı hızda büyüdü. Bu yüzden “Türkiye yakınsıyor” cümlesi ülke kümesi verilmeden eksik kalır. Depodaki sekiz ülkelik kümede Türkiye, Brezilya, Meksika ve Güney Afrika’ya karşı belirgin biçimde ilerledi, Endonezya’ya karşı yerini korudu, orta Avrupa ülkelerine karşı ise dalgalandı.

## Kaybedilen dört yıl son dönemde geri alındı

Tablodaki 2014 ve 2019 sütunları arasındaki düşüş, yakınsamanın düz bir çizgi olmadığını gösteriyor. Eurostat’ın AB ortalamasını yüz sayan endeksi aynı kırılmayı yıl yıl izliyor. Türkiye 2015’te 65 [BY14] düzeyindeydi, 2019’da 57 [BY15]’ye geriledi. 2024’te 69 [BY16] ile serinin en yüksek değerine ulaştı. Demek ki 2019’dan sonraki yükselişin önemli bir bölümü yeni kazanç değil, 2015-2019’da kaybedilen yerin geri alınmasıdır. Başlangıç yılı olarak 2019’u seçen biri çok parlak, 2014’ü seçen biri çok daha ölçülü bir hikâye anlatır.

```sekil
{"tur": "cizgi", "baslik": "AB ortalamasına yaklaşma 2015-2019 arasında geri döndü, sonra telafi edildi", "alt": "Kişi başı GSYH, satın alma gücüne göre, AB-27=100, 2014-2024", "kaynak": "Eurostat (Türkiye verisi TÜİK)", "seriler": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Kişi başı GSYH, SAGP, AB-27=100", "region": "TR"}], "basamak": 0, "yukseklik": 2.4}
```

Burada iki ölçüyü karıştırmamak gerekir. Kişi başı gelir cari dolarla ölçüldüğünde 2022’den 2025’e %71 [BY17] arttı. Aynı dönemde fiyat artışından arındırılmış ve satın alma gücüne göre düzeltilmiş gelir %12 [BY18] yükseldi. Aradaki büyük fark üretimden gelmiyor. Türkiye’de fiyatlar, liranın dolar karşısındaki kaybından daha hızlı arttı; bu da aynı üretimi dolar cinsinden daha değerli gösterdi. Hanelerin satın alabildiği mal miktarını izlemek için ikinci ölçü daha uygundur.

## Ortalama hız yüksek, ama yol sarsıntılı

Kişi başı reel büyüme 1996-2005 döneminde yılda ortalama %3,3 [BY19], 2006-2015’te %3,9 [BY20], 2016-2025’te %3,8 [BY21] oldu. Üç on yıllık ortalama birbirine yakın. Ortalamalar aynı olsa da yılların dağılımı çok geniş. Kişi başı gelir 2001’de −%6,6 [BY22], 2009’da −%6,2 [BY23] değişti. 2019’da −%0,1 [BY24] ile durdu, iki yıl sonra salgın sonrası açılmayla %10,8 [BY25] arttı.

```sekil
{"tur": "cizgi", "baslik": "Kişi başı gelir çoğu yıl büyüdü, ama krizlerde sert düştü", "alt": "Kişi başı reel GSYH’nin yıllık değişimi, %, 1990-2025", "kaynak": "Dünya Bankası Dünya Kalkınma Göstergeleri (WDI)", "seriler": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kişi başı reel GSYH büyümesi", "region": "TR"}], "baslangic": 1990, "sifir": true, "yukseklik": 2.5}
```

Bu oynaklığın hesaplamaya doğrudan etkisi var. 2021’i başlangıç alan karşılaştırmalar olağan dışı bir sıçrama yılının ardından başlar. 2020’yi başlangıç alanlar salgının dibinden başlar. Bu bölümde verimlilik için hem 2014’e hem 2021’e göre değişim bu nedenle birlikte veriliyor. 2020’de Türkiye’nin toplam GSYH’si küçülmedi; 2020 sonrası rakamlar bu yüzden Avrupa ülkelerindeki kadar dip etkisi taşımaz, ama turizm ve ihracat gibi kalemlerde etki büyüktür.

## Son yıllarda büyümeyi daha çok kişinin çalışması sağladı

Kişi başı gelir iki yolla artar: nüfusun daha büyük bir bölümü çalışır ya da çalışan her kişi daha çok üretir. İkinci yol emek verimliliğidir ve uzun dönemde refahın asıl kaynağı sayılır, çünkü çalışan payının bir üst sınırı vardır.

2014’ten 2025’e kişi başı GSYH %50 [BY26], çalışan başına GSYH %32 [BY27] arttı. Uzun dönemde iki yol da işledi, ağırlık verimlilikteydi. 2021’den sonra denge değişti. Kişi başı GSYH %16,5 [BY28] artarken çalışan başına GSYH yalnızca %3,9 [BY29] yükseldi. Aynı dönemde çalışan başına üretim Polonya’da %13,9 [BY30], Romanya’da %12,2 [BY31] arttı.

```sekil
{"tur": "cizgi", "baslik": "Çalışan başına üretimde 2021 sonrası artış yavaşladı", "alt": "Çalışan başına GSYH, 2021 sabit uluslararası doları, 2000-2025", "kaynak": "Dünya Bankası Dünya Kalkınma Göstergeleri (WDI) (istihdam ILO modeli)", "seriler": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Çalışan başına GSYH, 2021 SAGP $", "region": "TR"}, {"ad": "Polonya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Çalışan başına GSYH, 2021 SAGP $", "region": "PL"}, {"ad": "Romanya", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Çalışan başına GSYH, 2021 SAGP $", "region": "RO"}, {"ad": "Macaristan", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Çalışan başına GSYH, 2021 SAGP $", "region": "HU"}, {"ad": "Meksika", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Çalışan başına GSYH, 2021 SAGP $", "region": "MX"}], "baslangic": 2000, "basamak": 0, "yukseklik": 3.1}
```

Bunun sonucu şu: Türkiye’de çalışan başına üretim 2014’te Polonya’nın %105 [BY32]’i düzeyindeydi, 2025’te %98 [BY33]’i. Kişi başı gelirde Polonya’nın çok gerisinde olan Türkiye, çalışan başına üretimde onunla hemen hemen aynı yerde. Kişi başı gelir farkının büyük bölümü, Türkiye’de nüfusun daha küçük bir kısmının çalışmasından geliyor. Kadın istihdamı bölümü bu farkın kaynağını ayrıntılı ele alıyor.

İstihdam 2021’den 2024’e 3,8 [BY34] milyon kişi arttı. On beş yaş üstü nüfusta çalışanların oranı 2014’te %45,5 [BY35], 2021’de %45,2 [BY36], 2024’te %49,5 [BY37] oldu. 2014 ile 2021 arasında oran yerinde saymıştı; artışın tamamı sonraki üç yılda geldi. Bu gerçek bir kazanım. Ama 2025’te hız kesildi: istihdam 54 bin [BY38] kişi azaldı, istihdam oranı %49,0 [BY39]’a indi. OECD 2026’da da %0,3 [BY40] düşüş bekliyor.

```sekil
{"tur": "cizgi", "baslik": "2021-2024’te istihdam büyümenin bir ayağıydı, 2025’te durdu", "alt": "Yıllık değişim, %, 2019-2028", "kaynak": "OECD Economic Outlook 2026/2", "seriler": [{"ad": "Reel GSYH", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Reel GSYH büyümesi (OECD EO)", "region": "TR"}, {"ad": "İstihdam", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "İstihdam büyümesi (OECD EO)", "region": "TR"}], "sifir": true, "not": "2026-2028 OECD tahminidir."}
```

Büyümenin 2025’te sürmesi, çalışan başına üretimin yeniden arttığı anlamına geliyor. Bunun kalıcı bir verimlilik dönüşü mü, yoksa yavaşlayan ekonomide işe alımın önce kesilmesi mi olduğunu tek yıllık veri ayıramaz.

## Talebi tüketim taşıdı, ihracat hacmi küçüldü

GSYH’ye harcama yanından bakınca dört ana kalem görünür: tüketim, yatırım, ihracat ve ihracattan düşülen ithalat. 2022’den 2025’e üç yılda reel GSYH %12,7 [BY41] büyüdü. Nihai tüketim %17,3 [BY42], sabit sermaye yatırımı %18,2 [BY43] arttı. Sabit sermaye yatırımı bina, makine ve altyapı harcamasıdır. İhracat hacmi aynı üç yılda %2,5 [BY44] azaldı, ithalat hacmi %12,4 [BY45] yükseldi.

```tablo
{"baslik": "Üç yılda tüketim GSYH’den hızlı arttı, ihracat hacmi geriledi", "alt": "Reel değişim, %", "kaynak": "Eurostat (Türkiye verisi TÜİK); birikimli sütun hesaplandı", "kose": "Bileşen", "isaret": true, "satirlar": [{"ad": "GSYH", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Reel GSYH büyümesi (zincirlenmiş hacim)", "region": "TR"}, {"ad": "Nihai tüketim", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Nihai tüketim harcaması, reel değişim", "region": "TR"}, {"ad": "Sabit sermaye yatırımı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Gayrisafi sabit sermaye oluşumu, reel değişim", "region": "TR"}, {"ad": "Mal ve hizmet ihracatı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Mal ve hizmet ihracatı, reel değişim", "region": "TR"}, {"ad": "Mal ve hizmet ithalatı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Mal ve hizmet ithalatı, reel değişim", "region": "TR"}], "sutunlar": [{"ad": "2023", "period": "2023"}, {"ad": "2024", "period": "2024"}, {"ad": "2025", "period": "2025"}, {"ad": "2022-2025 birikimli", "girdiler": [{"period": "2023"}, {"period": "2024"}, {"period": "2025"}], "formul": "((1+v[0]/100)*(1+v[1]/100)*(1+v[2]/100)-1)*100"}]}
```

Tablodaki yıllara bakınca tüketimin itişinin zayıfladığı görülüyor. Tüketim 2022’de tek yılda %14,0 [BY46] artmıştı. Yüksek enflasyon ve düşük reel faiz ortamında haneler harcamayı öne çekmiş olabilir, ama veri bu nedeni sınamıyor. 2024 ve 2025’te tüketim artışı GSYH büyümesine çok yakın.

```sekil
{"tur": "kucuk", "baslik": "Tüketim büyümeyi taşırken ihracat hacmi küçüldü", "alt": "Bir önceki yılın aynı çeyreğine göre reel değişim, %, 2023-Q1 ile 2026-Q2 arası", "kaynak": "Eurostat (Türkiye verisi TÜİK)", "paneller": [{"ad": "Hanehalkı tüketimi", "seriler": [{"ad": "Hanehalkı tüketimi", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Hanehalkı tüketimi, çeyreklik reel yıllık değişim", "region": "TR"}]}, {"ad": "Sabit sermaye yatırımı", "seriler": [{"ad": "Sabit sermaye yatırımı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Gayrisafi sabit sermaye oluşumu, çeyreklik reel yıllık değişim", "region": "TR"}]}, {"ad": "Mal ve hizmet ihracatı", "seriler": [{"ad": "Mal ve hizmet ihracatı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Mal ve hizmet ihracatı, çeyreklik reel yıllık değişim", "region": "TR"}]}, {"ad": "Mal ve hizmet ithalatı", "seriler": [{"ad": "Mal ve hizmet ithalatı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Mal ve hizmet ithalatı, çeyreklik reel yıllık değişim", "region": "TR"}]}], "baslangic": 2023, "sifir": true, "sutun": 2}
```

Çeyreklik panel 2026’da düzenin değiştiğini gösteriyor. İhracat hacmi yılın ilk çeyreğinde bir önceki yılın aynı çeyreğine göre %12,7 [BY47] düştü. Yatırım artışı 2025’in üçüncü çeyreğindeki yüksek hızdan her çeyrekte yavaşladı. Hanehalkı tüketimi de yavaşlıyor, ama yılın ilk yarısında hâlâ GSYH’den hızlı artıyordu.

Daha uzun dönemde ise tersine bir hareket var. Hanehalkı tüketiminin GSYH’ye oranı 2000’de %66,5 [BY48] idi, 2022’de %53,2 [BY49]’ye indi, 2025’te %54,7 [BY50] oldu. Yatırımın oranı aynı yirmi beş yılda %22,3 [BY51] düzeyinden %30,7 [BY52] düzeyine çıktı. Türkiye’nin yatırım oranı 2025’te Polonya’nın %17,3 [BY53], Macaristan’ın %21,9 [BY54] ve Romanya’nın %25,2 [BY55] oranından yüksekti.

```sekil
{"tur": "cizgi", "baslik": "Hanehalkı tüketiminin payı yirmi beş yılda geriledi, yatırımınki yükseldi", "alt": "Cari fiyatlarla GSYH’ye oran, %, 2000-2025", "kaynak": "Dünya Bankası Dünya Kalkınma Göstergeleri (WDI)", "seriler": [{"ad": "Hanehalkı tüketimi", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Hanehalkı tüketimi, GSYH %", "region": "TR"}, {"ad": "Sabit sermaye yatırımı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Gayrisafi sabit sermaye oluşumu, GSYH %", "region": "TR"}, {"ad": "Mal ve hizmet ihracatı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Mal ve hizmet ihracatı, GSYH %", "region": "TR"}], "baslangic": 2000}
```

Bu tablo, büyümenin yatırımsızlıktan yavaşladığı görüşüne uymuyor. Sorun yatırımın miktarından çok, ne kadar verim getirdiği olabilir. Yatırım oranı yüksekken çalışan başına üretimin yavaş artması bu soruyu gündeme getirir. Depodaki veriler yatırımı bina ve makine diye uzun dönemli ayırmadığı için kesin yanıt vermiyor. İhracatın GSYH’deki payı 2022’de %38,1 [BY56] ile zirve yaptı, 2025’te %24,7 [BY57]’ye geriledi. 2022 zirvesinde zayıf liranın ihracatı milli gelire göre büyük göstermesinin payı var. Bu nedenle 2022 ile 2025 arasındaki düşüşün tamamı hacim kaybı sayılmamalı.

Yatırımın finansmanı da ayrı bir soru. Yurt içi tasarruf, yani GSYH’nin tüketilmeyen bölümü, 2025’te GSYH’nin %29,9 [BY58]’u kadardı; Polonya’da %17,5 [BY59]. Türkiye’nin tasarrufu bu ölçüde düşük değil, ama yatırımın biraz altında kalıyor. Aradaki fark dışarıdan karşılanıyor. Bu ölçü ulusal hesaplardan artık olarak bulunur; hane tasarrufunu ayrı göstermez. Yüksek oran, tipik bir hanenin para biriktirebildiği anlamına gelmez. Finansal erişim verileri birçok hanenin tamponunun ince olduğunu gösteriyor.

## İmalatın milli gelirdeki yeri küçülüyor

Büyümenin hangi sektörden geldiği, gelecekteki hızı da etkiler. İmalat verimlilik artışının ve ihracatın yoğun olduğu sektördür. İmalat katma değerinin GSYH’ye oranı 2022’de %21,8 [BY60] idi, 2025’te %15,6 [BY61] oldu. Üç yılda altı puanı aşan düşüş büyük görünüyor, ama oran cari fiyatlarla hesaplanıyor. Sanayi malları ile hizmetlerin fiyatı farklı hızda değiştiğinde pay, üretim miktarı hiç değişmese de oynar. 2022’deki zirve, kur ve maliyet artışlarının en sert olduğu döneme denk geliyor. Bu nedenle düşüş, fabrikaların aynı oranda az ürettiği biçiminde okunmamalı.

Karşılaştırma da sonucu yumuşatıyor. Aynı pay 2025’te Polonya’da %14,9 [BY62], Meksika’da %20,0 [BY63]. Türkiye Polonya’nın biraz üstünde, Meksika’nın belirgin altında. İmalat payının azalması kümedeki Avrupa ülkelerinin ortak eğilimi. Türkiye’ye özgü olan, düşüşün ihracat hacmindeki daralmayla aynı yıllara denk gelmesi. Sanayi bölümü üretim, saat ve makine yatırımını bu çerçevede ayrıntılı inceliyor.

```sekil
{"tur": "cizgi", "baslik": "İmalatın payı 2022’deki zirveden sonra hızla geriledi", "alt": "İmalat katma değerinin cari GSYH’ye oranı, %, 2000-2025", "kaynak": "Dünya Bankası Dünya Kalkınma Göstergeleri (WDI)", "seriler": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İmalat katma değeri, GSYH %", "region": "TR"}, {"ad": "Polonya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İmalat katma değeri, GSYH %", "region": "PL"}, {"ad": "Romanya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İmalat katma değeri, GSYH %", "region": "RO"}, {"ad": "Macaristan", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İmalat katma değeri, GSYH %", "region": "HU"}, {"ad": "Meksika", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İmalat katma değeri, GSYH %", "region": "MX"}], "baslangic": 2000, "yukseklik": 2.7}
```

## 2026’da hız düştü, büyümenin kaynağı daraldı

GSYH 2026’nın ilk çeyreğinde %2,6 [BY64], ikinci çeyreğinde %2,3 [BY65], üçüncü çeyreğinde %3,0 [BY66] büyüdü. Üçüncü çeyrekte bir önceki çeyreğe göre artış %0,6 [BY67]. Rakamlar geçicidir ve sonradan değişebilir.

Üçüncü çeyreğin bileşimi manşetten zayıf. Özel tüketim büyümeye 1,9 puan [BY68] katkı verdi. Net ihracatın katkısı 0,8 puan [BY69] oldu, ama bu katkı ihracatın artmasından gelmedi. İhracat %0,6 [BY70] azaldı; ithalat %4,9 [BY71] ile daha hızlı düştüğü için aradaki fark büyümeye artı yazıldı. Yatırım da %1,0 [BY72] geriledi. İthalatın ve yatırımın birlikte azalması iç talebin soğumasıyla uyumlu bir görünüm.

```sekil
{"tur": "cubuk", "baslik": "Üçüncü çeyrek büyümesinde tarım öne çıktı, inşaat ve finans küçüldü", "alt": "Katma değerin yıllık reel değişimi, %, 2026-Q3", "kaynak": "TÜİK", "satirlar": [{"ad": "Tarım", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Tarım katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": true}, {"ad": "Bilgi ve iletişim", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Bilgi ve iletişim katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "Diğer hizmetler", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Diğer hizmet faaliyetleri katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "Gayrimenkul", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Gayrimenkul faaliyetleri katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "Kamu, eğitim, sağlık", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Kamu yönetimi, eğitim, sağlık katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "Sanayi", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Sanayi katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "Ticaret, ulaştırma, konaklama", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Ticaret, ulaştırma, konaklama katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "Mesleki ve idari hizmetler", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Mesleki, idari ve destek hizmetleri katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "İnşaat", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İnşaat katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}, {"ad": "Finans ve sigorta", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Finans ve sigorta katma değeri yıllık değişim", "region": "TR", "period": "2026-Q3", "vurgu": false}], "not": "Tarımın artışı, düşük kalan 2025-Q3 düzeyine göredir."}
```

Üretim yanında en büyük artış tarımda: %19,0 [BY73]. Bu oran büyük ölçüde bir önceki yılın kötü hasadını yansıtıyor. Tarım katma değeri 2025’in aynı çeyreğinde %12,7 [BY74] azalmıştı. İki yıl birlikte ele alındığında tarımdaki artış %3,9 [BY75]. Sanayi %1,8 [BY76] büyüdü, inşaat −%2,0 [BY77] değişti. Tarımdaki toparlanma bir kez yaşanır. Aynı katkının 2027’nin üçüncü çeyreğinde yinelenmesi beklenmemeli.

## Resmî hedefler, kurum tahminlerinin üstünde

Potansiyel büyüme, enflasyonu hızlandırmadan sürdürülebilecek büyüme hızının tahminidir. OECD bu hızı 2019 için %5,0 [BY78], 2025 için %3,8 [BY79] hesaplıyor. Aynı kurumun çıktı açığı ölçüsü, ekonominin bu potansiyelin ne kadar üstünde çalıştığını gösterir. Ölçü 2023’te potansiyelin %2,0 [BY80]’ı kadar fazlayı gösteriyordu; 2026 için tahmin %0,0 [BY81]. OECD’ye göre ekonomideki aşırı ısınma sona ermiş durumda.

```tablo
{"baslik": "Resmî program, uluslararası kurumlardan yüksek büyüme öngörüyor", "alt": "Reel GSYH büyümesi, %", "kaynak": "IMF World Economic Outlook; OECD Economic Outlook 2026/2; Orta Vadeli Program 2027-2029", "kose": "Kurum", "satirlar": [{"ad": "IMF", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Reel GSYH büyümesi", "region": "TR", "source": "IMF WEO (DataMapper)"}, {"ad": "OECD", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Reel GSYH büyümesi (OECD EO)", "region": "TR"}, {"ad": "Orta Vadeli Program", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Reel GSYH büyümesi (OVP)", "region": "TR"}], "sutunlar": [{"ad": "2025", "period": "2025"}, {"ad": "2026 (tahmin)", "period": "2026"}, {"ad": "2027 (tahmin)", "period": "2027"}, {"ad": "2028 (tahmin)", "period": "2028"}, {"ad": "2029 (tahmin)", "period": "2029"}], "not": "Çizgi, kurumun ya da depodaki paketin o yıl için değer vermediğini gösterir."}
```

2027 için IMF %3,6 [BY82], OECD %3,5 [BY83], hükümetin Orta Vadeli Programı %4,2 [BY84] büyüme öngörüyor. Ayrışma sonraki yıllarda açılıyor. 2029 için program %5,0 [BY85], IMF %4,0 [BY86] diyor. Programın hızı, OECD’nin potansiyel hesabının da üstünde. Bu hedefe ulaşmak için verimliliğin ya da istihdamın son iki yıldakinden çok daha hızlı artması gerekir. Bunlar öngörüdür, gerçekleşme değil.

OECD’nin ayrıntılı tahmini, toparlanmanın nereden beklendiğini de gösteriyor. Kurum 2026’da özel tüketimin %3,2 [BY87] artmasını, yatırımın %0,6 [BY88] ile neredeyse durmasını, ihracat hacminin %5,4 [BY89] azalmasını bekliyor. 2027 için öngörü özel tüketimde %3,2 [BY90], yatırımda %4,0 [BY91], ihracatta %4,2 [BY92] artış. Yani 2027’deki hızlanma tüketimden çok, yatırımın ve ihracatın geri dönmesine bağlanmış. Bu iki kalem son dört çeyrekte en zayıf kalan kalemler olduğu için tahminin en kırılgan yanı da burası.

Kamu maliyesi bölümünde görüleceği gibi, bütçe hedefleri de bu büyüme varsayımına dayanıyor.

## Ters yöndeki işaretler

İlk karşı kanıt, seviyenin kendisi. AB ortalamasına göre 2024 değeri eldeki on bir yılın en yükseği. Yakınsamanın durduğu iddiası son üç yılın verisiyle bağdaşmaz.

İkincisi, istihdam artışını küçümsemek yanlış olur. Çalışmayan insanların işe girmesi hane gelirini doğrudan artırır. İlk kez çalışanların ortalama üretimi başlangıçta düşükse, çalışan başına üretim kısa dönemde yavaşlar. Bu, ekonominin kötüleştiğini göstermeyebilir.

Üçüncüsü, yatırım oranı yüksek kaldı. Bugün yapılan yatırımın verimliliğe etkisi yıllar sonra görülebilir. Dördüncüsü, 2026’nın ilk çeyreğindeki ihracat düşüşü sonraki iki çeyrekte çok hafifledi. Dış talep ya da bölgedeki savaş gibi geçici bir şokun payı olabilir.

## Veriden çıkmayanlar

- **Büyümenin kime gittiği.** Kişi başı GSYH bir ortalamadır. Gelirin haneler arasında nasıl paylaşıldığını eşitsizlik bölümü ayrı kaynaklarla ele alıyor.
- **Verimlilik yavaşlamasının nedeni.** Çalışan başına GSYH, istihdamın Uluslararası Çalışma Örgütü modeliyle tahmin edilen düzeyine dayanır. Ulusal anketle küçük farkları vardır. Çalışılan saat de hesaba girmez; saatler azaldıysa saat başına verimlilik daha iyi görünür.
- **Kayıt dışı üretimin payı.** GSYH tahmini kayıt dışını kısmen içerir, ama payın yıllar içinde nasıl değiştiği bu seriden okunamaz.
- **Faiz ve kur politikasının etkisi.** Tüketimin 2022’den sonra yavaşlaması sıkılaşan para politikasıyla aynı döneme denk geliyor. Eş zamanlılık neden kanıtı değildir.
- **Polonya ve Romanya farkının kaynağı.** Bu ülkelerin AB üyeliği, sermaye girişi, nüfus kaybı ve sektör yapısı Türkiye’den farklı. Oranlardaki değişim hangisinin belirleyici olduğunu söylemez. Nüfusu azalan bir ülkede kişi başı gelir, toplam üretim aynı kalsa bile yükselir.

## İzlenecek ölçümler

- **Çalışan başına GSYH.** İstihdam artarken bu ölçü de yılda birkaç puan yükselirse “kazancın azı verimlilikten” yorumu geçersizleşir.
- **İstihdam oranı.** 2025’teki gerileme sürerse büyümenin son yıllardaki ana kaynağı kurumuş demektir.
- **İhracat hacmi.** Birkaç çeyrek üst üste artış, büyümenin iç talebe bağlılığının azaldığını gösterir. Yalnız ithalatın düşmesiyle gelen net ihracat katkısı bunu göstermez.
- **Yatırımın yıllık değişimi.** Üçüncü çeyrekteki eksi değer kalıcı olursa gelecek yılların üretim kapasitesi de etkilenir.
- **Tarım hariç büyüme.** Tarımın baz etkisi 2027’de ortadan kalkacak. Öteki sektörlerin hızı, manşetin arkasındaki asıl eğilimi gösterecek.
- **AB-27 endeksinin 2025 ve 2026 değerleri.** Endeks 2024 zirvesini aşarsa telafi dönemi bitmiş, yeni yakınsama başlamış olur.
