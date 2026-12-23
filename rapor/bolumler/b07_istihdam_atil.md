# İşsizlik düşük, ama kullanılmayan emek on yılın en yüksek düzeylerinde

> Türkiye'de işsizlik oranı 2019'dan beri iniyor ve %8 dolayında. Aynı dönemde daha çok çalışmak isteyenleri ve işe yakın duranları da sayan geniş ölçü yükseldi; 2025'te 15 yaş üstünde 2005'ten beri en yüksek yıllık değerine ulaştı. İki gösterge çelişmiyor, farklı insanları sayıyor. Yönü hem TÜİK hem ILO serisi destekliyor. Artışın nedeni ise bu verilerle ayrıştırılamıyor.

## İşsizlik oranı sorunun küçük parçasını ölçüyor

Bir kişinin istatistikte işsiz sayılması için üç koşul gerekir: işi olmayacak, son dört haftada iş aramış olacak ve hemen başlayabilecek. Bu tanım bütün dünyada aynıdır ve iş arayanların ne kadarının bulamadığını iyi ölçer. Aramaktan vazgeçeni ya da haftada on saat çalışıp daha fazlasını isteyeni görmez.

Atıl işgücü oranı bu boşluğu doldurmak için hesaplanır. İşsizlere iki grup ekler. Birincisi zamana bağlı eksik istihdam: çalışan, ama saati az olan ve daha çok çalışmak isteyenler. İkincisi potansiyel işgücü: çalışmak isteyen ama aramayan ya da arayan ama hemen başlayamayacak olanlar. Payda da işgücü ile potansiyel işgücünün toplamıdır. Bu yüzden iki oran birbirinden çıkarılıp "gizli işsizlik" diye okunamaz.

Ekim 2026'da işsizlik oranı %8,3, atıl işgücü oranı %31,6 idi [IS1, IS2]. TÜİK bülteni ara ölçüleri de verdiği için grupların büyüklüğü geri hesaplanabiliyor. Sonuç aşağıdaki tabloda. Aynı sayılardan yeniden kurulan oran %31,6 çıkıyor, yani hesap yayımlanan değerle tutuyor [IS3].

```tablo
{"baslik": "Atıl işgücünde her dört-beş kişiden yalnız biri işsiz sayılıyor", "alt": "Ekim 2026, mevsimsellikten arındırılmış; TÜİK oranlarından hesaplandı", "kaynak": "TÜİK işgücü bülteni, Ekim 2026", "not": "Yayımlanan oranlar tek ondalıklı olduğu için sayılar yaklaşıktır.", "kose": "Grup", "satirlar": [{"ad": "İşsiz", "ozel": {"Milyon kişi": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "(v[0])/1000"}, "Payı, %": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Zamana bağlı eksik istihdam ve işsizlerin bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücü", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz ve potansiyel işgücünün bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "(v[3])/(v[0]/100*v[1]+(v[2]/100*v[1]-v[3])/(1-v[2]/100))*100"}}}, {"ad": "Az saat çalışıp daha çok çalışmak isteyen", "ozel": {"Milyon kişi": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Zamana bağlı eksik istihdam ve işsizlerin bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücü", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "(v[0]/100*v[1]-v[2])/1000"}, "Payı, %": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Zamana bağlı eksik istihdam ve işsizlerin bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücü", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz ve potansiyel işgücünün bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "(v[0]/100*v[1]-v[3])/(v[0]/100*v[1]+(v[2]/100*v[1]-v[3])/(1-v[2]/100))*100"}}}, {"ad": "İşgücü dışında ama işe yakın", "ozel": {"Milyon kişi": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz ve potansiyel işgücünün bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücü", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "((v[0]/100*v[1]-v[2])/(1-v[0]/100))/1000"}, "Payı, %": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Zamana bağlı eksik istihdam ve işsizlerin bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücü", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz ve potansiyel işgücünün bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "((v[2]/100*v[1]-v[3])/(1-v[2]/100))/(v[0]/100*v[1]+(v[2]/100*v[1]-v[3])/(1-v[2]/100))*100"}}}, {"ad": "Toplam", "ozel": {"Milyon kişi": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Zamana bağlı eksik istihdam ve işsizlerin bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücü", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz ve potansiyel işgücünün bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "(v[0]/100*v[1]+(v[2]/100*v[1]-v[3])/(1-v[2]/100))/1000"}, "Payı, %": {"girdiler": [{"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Zamana bağlı eksik istihdam ve işsizlerin bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücü", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz ve potansiyel işgücünün bütünleşik oranı", "region": "TR", "period": "2026-10"}, {"dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsiz sayısı", "region": "TR", "period": "2026-10"}], "formul": "(v[0]/100*v[1]+(v[2]/100*v[1]-v[3])/(1-v[2]/100))/(v[0]/100*v[1]+(v[2]/100*v[1]-v[3])/(1-v[2]/100))*100"}}}], "sutunlar": [{"ad": "Milyon kişi", "basamak": 2}, {"ad": "Payı, %", "basamak": 0}]}
```

Yaklaşık 13 milyon kişilik toplamın içinde işsizlerin payı %23 [IS4, IS5]. Kalan büyük bölüm işsizlik haberlerinde hiç görünmüyor. En kalabalık grup, işgücünün dışında duran 5,5 milyon kişi [IS6]. Bunlar iş istatistiğine girmiyor, çünkü anketin sorduğu anlamda iş aramıyorlar. İkinci grup zaten çalışıyor; sorunları iş bulmak değil, yeterince saat bulmak.

Hangi grubun büyüdüğüne de aynı yöntemle bakılabiliyor. 2025 ortalamasında az saat çalışıp daha fazlasını isteyenler 4,0 milyon, işgücü dışında ama işe yakın duranlar 5,1 milyondu [IS7, IS8]. Ekim 2026'da bu sayılar sırasıyla 4,6 ve 5,5 milyon [IS9, IS6]. İşsiz sayısı ise iki dönemde de 3,0 ve 2,9 milyonla neredeyse aynı [IS10, IS11]. Artış öyleyse iş arayanlardan değil, iki görünmez gruptan geliyor. Yıllık ortalamayla tek bir ayı karşılaştırdığım için farkın büyüklüğü kesin sayılmamalı; bileşimi hakkında yine de bir fikir veriyor.

Buradan bir okuma kuralı çıkıyor. İşsizlik oranının düşmesi, bir kişinin iş bulmasıyla da aramayı bırakmasıyla da gerçekleşebilir. Hangisinin olduğunu görmek için istihdam oranına ve katılıma birlikte bakmak gerekir.

## Makas 2022'den sonra açıldı

2018'de işsizlik %11,0, atıl işgücü %16,5 idi; 2025'te ilki %8,3, ikincisi %28,3 oldu [IS12, IS13, IS14, IS15]. Biri aşağı, öteki yukarı gitti. Türkiye'nin işgücü anketi 2014 ve 2021'de yöntem değiştirdiği için uzun dönem farkını olduğu gibi okumak doğru değil. Ama yön kırılmadan sonraki yıllarda da aynı: 2023'ten 2025'e geniş oran %22,0 düzeyinden %28,3 düzeyine çıktı [IS16, IS15].

```sekil
{"tur": "cizgi", "baslik": "İşsizlik 2019'dan beri iniyor, atıl işgücü 2022'den beri tırmanıyor", "alt": "15 yaş üstü, %, yıllık, 2005 – 2025", "kaynak": "ILOSTAT (TÜİK Hanehalkı İşgücü Araştırması)", "baslangic": 2005, "sifir": true, "seriler": [{"ad": "Atıl işgücü oranı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Atıl işgücü oranı (LU4, ILO), toplam, 15+", "region": "TR"}, {"ad": "İşsizlik oranı", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı, toplam, 15+", "region": "TR"}], "not": "Türkiye 2021'de işgücü anketini yeniledi; seri o yıldan sonra daha güvenle karşılaştırılır."}
```

Grafikte iki ayrı dönem görülüyor. 2020 salgınında geniş oran sıçradı, sonra 2022'ye kadar geri geldi. Bu beklenen bir hareketti: kapanan işyerleri açıldı. 2022'den sonraki yükseliş farklı, çünkü ekonomi büyürken ve işsizlik düşerken yaşandı.

Bu bölümdeki yıllık seri ILO'nun aynı anketten yaptığı hesaptır. TÜİK'in kendi yıllık oranı 2025 için %29,7; ILO'nunkinden biraz yüksek [IS17]. Kapsam ve hesap ayrıntısı farklı olduğu için iki seriyi birbirine eklemiyorum. Aylık bölümde TÜİK, uzun dönemde ILO kullanılıyor.

## Son bir yılda istihdam değil, katılım geriledi

Yıllık fotoğrafın üstüne son ayları koyunca tablo biraz daha zayıflıyor. Ekim 2025'ten Ekim 2026'ya işsizlik oranı %8,5 düzeyinden %8,3 düzeyine indi [IS18, IS1]. İlk bakışta iyi haber. Fakat aynı ayda istihdam oranı da %49,2 düzeyinden %48,5 düzeyine geriledi [IS19, IS20]. Çalışanların nüfustaki payı düşerken işsizliğin de düşmesinin yolu, insanların işgücünden çıkmasıdır. Nitekim işgücüne katılma oranı %53,8 iken %52,8 oldu [IS21, IS22].

```tablo
{"baslik": "Son bir yılda işsizlik yatay, katılım düşük, atıl işgücü yüksek", "alt": "Mevsimsellikten arındırılmış, %; çalışma süresi saat", "kaynak": "TÜİK işgücü bültenleri", "not": "Her ay o ayın bültenindeki ilk yayımlanan değerdir; sonraki revizyonlar işlenmedi.", "kose": "Gösterge", "satirlar": [{"ad": "İşsizlik oranı", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşsizlik oranı", "region": "TR"}, {"ad": "Atıl işgücü oranı", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "Atıl işgücü oranı", "region": "TR"}, {"ad": "İstihdam oranı", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İstihdam oranı", "region": "TR"}, {"ad": "İşgücüne katılma oranı", "dosya": "veriler/claude-ekonomi-2026-12-12.csv", "indicator": "İşgücüne katılma oranı", "region": "TR"}], "sutunlar": [{"ad": "Eki 2025", "period": "2025-10"}, {"ad": "Oca 2026", "period": "2026-01"}, {"ad": "Mar 2026", "period": "2026-03"}, {"ad": "Haz 2026", "period": "2026-06"}, {"ad": "Eyl 2026", "period": "2026-09"}, {"ad": "Eki 2026", "period": "2026-10"}]}
```

Ekim 2026'da 15 yaş üstü 67,2 milyon kişinin 31,7 milyonu işgücünün dışındaydı; bu, nüfusun %47 kadarı [IS23, IS24, IS25]. İçinde öğrenciler, emekliler, ev işiyle uğraşanlar ve çalışamayacak durumda olanlar var. Hepsini kayıp emek saymak yanlış olur. Önceki tablodaki potansiyel işgücü, bu büyük kümenin çalışmaya yakın duran bölümüdür.

Aylık atıl işgücü oranı oynaktır. Haziran 2026'da %28,8 ölçüldü, dört ay sonra %31,6 [IS26, IS2]. Birkaç aylık bir iniş ya da çıkış tek başına dönüş anlamına gelmez. Yıllık ortalama ve çeyreklik değer daha güvenlidir.

İstihdam düzeyi de duraklamış durumda. 2024'ten 2025'e yıllık ortalama çalışan sayısı 54 bin kişi azaldı; 32,6 milyonluk bir toplamda bu, yerinde saymak demek [IS27, IS28]. Çeyreklik veriler 2025 sonunda 32,7 milyon, 2026'nın üçüncü çeyreğinde 32,4 milyon çalışan gösteriyor [IS29, IS30].

## Çalışan sayısı arttı, toplam çalışma saati artmadı

Atıl işgücündeki büyümenin bir bölümü çalışanların içinden geliyor. Haftalık fiili çalışma süresi, yani anket haftasında gerçekten çalışılan saat, 2023'te 43,8 iken 2025'te 42,1 oldu [IS31, IS32].

```sekil
{"tur": "cizgi", "baslik": "Haftalık fiili çalışma süresi yeniden kısalıyor", "alt": "Çalışan başına saat, yıllık, 2010 – 2025", "kaynak": "ILOSTAT (TÜİK Hanehalkı İşgücü Araştırması)", "baslangic": 2010, "basamak": 0, "seriler": [{"ad": "Tüm sektörler", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Çalışan başına haftalık fiili çalışma saati, tüm sektörler", "region": "TR"}, {"ad": "İmalat", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Çalışan başına haftalık fiili çalışma saati, imalat", "region": "TR"}]}
```

Kısa çalışma haftası kendiliğinden kötü bir şey değildir. Türkiye yıllardır uzun saatlerle çalışan bir ülke ve sürenin kısalması uzun vadeli bir iyileşmenin parçası da olabilir. Aynı anda daha çok çalışmak isteyenlerin çoğalması ise bu kısalmanın bir bölümünün gönülsüz olduğunu düşündürüyor. Verinin söylediği bu iki hareketin birlikte yaşandığı; hangi çalışanın hangi nedenle az çalıştığı değil.

2023'ten 2025'e çalışan sayısı %3,0 arttı, ortalama süre %3,9 kısaldı [IS33, IS34]. İkisi çarpılınca ekonominin toplam çalışma saati %1,1 azalmış görünüyor [IS35]. Bu, istihdam artışı haberleriyle bir arada okunması gereken bir hesap: daha çok insan, toplamda biraz daha az saat çalıştı.

Hesabın bir karşı kanıtı var. ILO'nun model tahminine göre toplam haftalık çalışma saati aynı iki yılda %2,1 arttı [IS36]. Model farklı nüfus tabanı ve düzeltmeler kullanıyor. Bu yüzden toplam saat için "kabaca yatay" demek, düştü ya da arttı demekten daha sağlam.

Aylık bültenlerde yön aynı: haftalık süre Ekim 2025'te 42,2, Ekim 2026'da 41,8 saat [IS37, IS38]. Aradaki fark küçük ve aylık ölçüm hatasına yakın olabilir.

## Artışın ağırlığı kadınlarda

Atıl işgücü oranı 2025'te kadınlarda %38,0, erkeklerde %22,5 [IS39, IS40]. Kadınlarda işgücüne yakın duran her beş kişiden neredeyse ikisi ya işsiz, ya eksik çalışıyor, ya da kenarda bekliyor.

```sekil
{"tur": "kucuk", "baslik": "Kadında düzey yüksek, artış da daha hızlı", "alt": "Atıl işgücü oranı (LU4), %, yıllık, 2005 – 2025", "kaynak": "ILOSTAT (TÜİK Hanehalkı İşgücü Araştırması)", "baslangic": 2005, "sifir": true, "ortak_eksen": true, "sutun": 2, "paneller": [{"ad": "15-24 yaş", "seriler": [{"ad": "Kadın", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Atıl işgücü oranı (LU4, ILO), kadın, 15-24", "region": "TR"}, {"ad": "Erkek", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Atıl işgücü oranı (LU4, ILO), erkek, 15-24", "region": "TR"}]}, {"ad": "25 yaş ve üstü", "seriler": [{"ad": "Kadın", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Atıl işgücü oranı (LU4, ILO), kadın, 25+", "region": "TR"}, {"ad": "Erkek", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Atıl işgücü oranı (LU4, ILO), erkek, 25+", "region": "TR"}]}]}
```

Yalnız düzey değil, hız da farklı. 2023'ten 2025'e kadınlarda oran 8,0 puan, erkeklerde 5,0 puan yükseldi [IS41, IS42]. Erkeklerdeki artış da küçümsenecek gibi değil; sorun kadınlara özgü değil, kadınlarda daha ağır.

İşsizlik oranına bakan biri bu hareketi kaçırır. Kadın işsizliği 2018'de %13,9 iken 2025'te %11,3 oldu; aynı yıllarda kadın atıl işgücü oranı %22,6 düzeyinden %38,0 düzeyine çıktı [IS43, IS44, IS45, IS39]. Dar ölçü iyileşirken geniş ölçü kötüleşti. En olası mekanik açıklama, çalışmak isteyen kadınların önemli bölümünün iş aramadığı ya da hemen başlayamadığı için işsiz sayılmaması. Bunun arkasında bakım yükü, uygun iş olmaması ya da umutsuzluk olabilir; sonraki bölüm bakım tarafını inceliyor.

İstihdam oranlarında da mesafe büyük. Ekim 2026'da erkeklerin %65,8, kadınların %31,6 kadarı çalışıyordu [IS46, IS47].

## Gençlerde iş bulan arttı, dışarıda kalan azalmadı

Gençlerde işsizlik belirgin biçimde düştü. 15-24 yaş işsizlik oranı 2019'da %25,4 idi, 2025'te %15,3 oldu [IS48, IS49]. Bu, istihdamla da destekleniyor: genç erkeklerin çalışma oranı aynı dönemde %43,3 düzeyinden %53,0 düzeyine çıktı [IS50, IS51]. Yani düşüşün tamamı aramaktan vazgeçme değil.

```tablo
{"baslik": "Gençte işsizlik düştü, atıl işgücü düşmedi", "alt": "15-24 yaş, %", "kaynak": "ILOSTAT (TÜİK Hanehalkı İşgücü Araştırması)", "kose": "Gösterge", "satirlar": [{"ad": "İşsizlik oranı, kadın", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı, kadın, 15-24", "region": "TR"}, {"ad": "İşsizlik oranı, erkek", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı, erkek, 15-24", "region": "TR"}, {"ad": "Atıl işgücü oranı, kadın", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Atıl işgücü oranı (LU4, ILO), kadın, 15-24", "region": "TR"}, {"ad": "Atıl işgücü oranı, erkek", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Atıl işgücü oranı (LU4, ILO), erkek, 15-24", "region": "TR"}, {"ad": "Ne eğitimde ne işte, kadın", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "NEET oranı (15-24), kadın", "region": "TR"}, {"ad": "Ne eğitimde ne işte, erkek", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "NEET oranı (15-24), erkek", "region": "TR"}, {"ad": "İstihdam oranı, kadın", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İstihdam oranı, kadın, 15-24", "region": "TR"}, {"ad": "İstihdam oranı, erkek", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İstihdam oranı, erkek, 15-24", "region": "TR"}], "sutunlar": [{"ad": "2014", "period": "2014"}, {"ad": "2019", "period": "2019"}, {"ad": "2023", "period": "2023"}, {"ad": "2025", "period": "2025"}, {"ad": "2019-2025 farkı", "girdiler": [{"period": "2025"}, {"period": "2019"}], "formul": "v[0]-v[1]", "isaret": true}]}
```

Genç kadınlarda kazanç daha küçük. Çalışma oranları 2019'da %22,6, 2025'te %26,7 [IS52, IS53]. Atıl işgücü oranları ise 2018'de %34,7 iken 2025'te %48,2 [IS54, IS55]. İşgücüne yakın duran genç kadınların yarıya yakını istediği işi ya da saati bulamıyor.

Gençlerin bütününde atıl işgücü oranı 2025'te %37,1, yani genç işsizlik oranının iki katından fazla [IS56]. Genç erkeklerde bu oran %30,1, işsizlik ise %11,7 [IS57, IS58]. İki sayı arasındaki açıklık, iş bulan genç erkeklerin bir bölümünün istediği kadar saat çalışamadığını, bir bölümünün de aramadan beklediğini düşündürüyor.

Bir de okulla da işle de bağı olmayan gençler var. Ne eğitimde ne istihdamda olanların payı, İngilizce kısaltmasıyla NEET, 15-24 yaşta 2005'ten 2014'e %42,6 düzeyinden %24,9 düzeyine indi [IS59, IS60]. Sonraki on bir yılda düşüş çok yavaşladı: 2025'te %23,3 [IS61]. 2023'teki %22,5 değerinden sonra oran iki yıl üst üste hafifçe arttı [IS62].

```sekil
{"tur": "cizgi", "baslik": "Ne eğitimde ne işte olan genç payındaki düşüş 2023'te durdu", "alt": "15-24 yaş nüfusa oran, %, yıllık, 2005 – 2025", "kaynak": "ILOSTAT (TÜİK Hanehalkı İşgücü Araştırması)", "baslangic": 2005, "sifir": true, "seriler": [{"ad": "Kadın", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "NEET oranı (15-24), kadın", "region": "TR"}, {"ad": "Toplam", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "NEET oranı (15-24), toplam", "region": "TR"}, {"ad": "Erkek", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "NEET oranı (15-24), erkek", "region": "TR"}]}
```

Burada da asıl ayrım cinsiyette. 2025'te genç kadınların %30,9, genç erkeklerin %16,3 kadarı ne okulda ne işteydi [IS63, IS64]. Yaş aralığı 15-29'a genişletilince kadınlarda oran %36,8 oluyor; Antalya, Isparta ve Burdur'u kapsayan bölgede bile %26,3, İstanbul'da %27,8 [IS65, IS66, IS67]. Bölge fark yaratıyor, ama iyi durumdaki bölgeler de sorunun dışında değil.

Erkeklerde uzun dönem hareketi başka. Genç erkeklerin NEET oranı 2014'te %14,7, 2023'te %15,6 idi [IS68, IS69]. Yani on yılı aşkın süredir neredeyse yerinde duruyor ve iniş çıkışları ekonomik çevrime bağlı görünüyor. Kadınlarda oran 2005'te %57,5 gibi çok yüksek bir düzeydeydi ve 2014'e kadar %35,0 düzeyine indi [IS70, IS71]. Okulda kalma süresinin uzaması bu düşüşün doğal adayı. O kolay kazanımlar tükendikçe geriye okulu bitirip işe giremeyen genç kadınlar kalıyor olabilir. Eğitim bölümü bu geçişi ayrıntılı ele alıyor.

NEET oranı bir işsizlik ölçüsü değildir. Evlenip evde kalan, askerliğini bekleyen, sınava kendi başına hazırlanan ya da hasta olan genç de bu sayının içindedir. Payın yüksekliği okul ile iş arasında kopukluk olduğunu gösterir; nedenini söylemez.

## Yeni işleri hizmetler açtı

2014'ten 2025'e toplam istihdam 6,6 milyon arttı ve artışın %90 kadarı hizmetlerde oldu [IS72, IS73]. Tarımda çalışanlar ise 0,9 milyon azaldı [IS74].

```sekil
{"tur": "nokta", "baslik": "Yeni işler hizmetlerde açıldı, tarım küçüldü", "alt": "İstihdam, bin kişi", "kaynak": "Eurostat (TÜİK Hanehalkı İşgücü Araştırması)", "once_ad": "2014", "sonra_ad": "2025", "basamak": 0, "satirlar": [{"ad": "Ticaret, ulaştırma, konaklama", "dosya": "veriler/antalya-2026-12-21.csv", "indicator": "İstihdam (15+ yaş): Ticaret, ulaştırma, konaklama ve yiyecek", "region": "TR", "once": {"period": "2014"}, "sonra": {"period": "2025"}}, {"ad": "Sanayi", "dosya": "veriler/antalya-2026-12-21.csv", "indicator": "İstihdam (15+ yaş): Sanayi (inşaat hariç)", "region": "TR", "once": {"period": "2014"}, "sonra": {"period": "2025"}}, {"ad": "Kamu, eğitim, sağlık", "dosya": "veriler/antalya-2026-12-21.csv", "indicator": "İstihdam (15+ yaş): Kamu yönetimi, eğitim, sağlık", "region": "TR", "once": {"period": "2014"}, "sonra": {"period": "2025"}}, {"ad": "Tarım", "dosya": "veriler/antalya-2026-12-21.csv", "indicator": "İstihdam (15+ yaş): Tarım, ormancılık ve balıkçılık", "region": "TR", "once": {"period": "2014"}, "sonra": {"period": "2025"}}, {"ad": "İnşaat", "dosya": "veriler/antalya-2026-12-21.csv", "indicator": "İstihdam (15+ yaş): İnşaat", "region": "TR", "once": {"period": "2014"}, "sonra": {"period": "2025"}}, {"ad": "Mesleki ve idari hizmetler", "dosya": "veriler/antalya-2026-12-21.csv", "indicator": "İstihdam (15+ yaş): Mesleki, bilimsel, idari hizmetler", "region": "TR", "once": {"period": "2014"}, "sonra": {"period": "2025"}}]}
```

Sanayi ile kamu, eğitim ve sağlık hizmetleri de büyüdü. Şekildeki sıralama, istihdamın yalnız ticaret ve turizme kaydığı izlenimini düzeltiyor: kamu ağırlıklı hizmetler on bir yılda sanayiye yaklaşan bir büyüklüğe ulaştı. İnşaat ise uzun aralıkta az değişmiş görünse de arada sert inip çıktı; iki nokta arasındaki çizgi bu dalgayı gizler.

Tarımdaki küçülme istihdam oranlarını okurken de önem taşıyor. Köyde aile tarlasında ücretsiz çalışan bir kadın istatistikte çalışan sayılır. Aile kente taşındığında aynı kadın işgücünün dışına çıkmış görünür. Bu yüzden toplam istihdam oranındaki artış, kentlerdeki gerçek artıştan daha yavaş görünebilir.

Bu dönüşüm ortalama işin niteliğini yükseltmiş olabilir, çünkü tarımda kayıt dışılık çok yüksek. Öte yandan ticaret, konaklama ve ulaştırma işlerinde vardiya, sezon ve kısmi süre yaygındır. Eksik istihdamın artmasıyla ilgisi olabilir, ama elimizdeki seriler eksik istihdamı sektöre göre ayırmıyor.

## Komşularla fark işsizlikten çok istihdamda

Avrupa Birliği ile kıyaslandığında işsizlik farkı küçük, istihdam farkı büyük. 2025'te 15-74 yaş işsizliği Türkiye'de %8,4, AB'de %6,0 idi; aradaki fark 2,4 puan [IS75, IS76, IS77]. 20-64 yaşta çalışanların payı ise Türkiye'de %58,1, AB'de %76,1; fark 18,0 puan [IS78, IS79, IS80]. On yıl önce bu fark 15,1 puandı [IS81]. Türkiye istihdam oranını artırdı, AB daha hızlı artırdı.

```sekil
{"tur": "cubuk", "baslik": "İşsizlikte sekiz ülkenin üst sıralarında, ama uçta değil", "alt": "İşsizlik oranı, ILO model tahmini, %, 2025", "kaynak": "ILO model tahminleri (Dünya Bankası WDI)", "satirlar": [{"ad": "Türkiye", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "TR", "period": "2025"}, {"ad": "Polonya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "PL", "period": "2025"}, {"ad": "Romanya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "RO", "period": "2025"}, {"ad": "Macaristan", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "HU", "period": "2025"}, {"ad": "Meksika", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "MX", "period": "2025"}, {"ad": "Brezilya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "BR", "period": "2025"}, {"ad": "Endonezya", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "ID", "period": "2025"}, {"ad": "Güney Afrika", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)", "region": "ZA", "period": "2025"}]}
```

Sekiz ülkelik kümede Türkiye'nin 2025 işsizliği %8,5; Polonya'da %3,0, Meksika'da %2,7, Güney Afrika'da %32,4 [IS82, IS83, IS84, IS85]. Meksika örneği işsizlik oranının sınırını hatırlatıyor. İşsizlik güvencesinin zayıf olduğu yerde insanlar iş aramak yerine buldukları işi yapabilir. Düşük oran bu yüzden kendi başına iyi işlerin bolluğunu göstermez.

```tablo
{"baslik": "Sekiz ülkede emek piyasasının yapısı", "alt": "2025, model tahminleri", "kaynak": "ILO model tahminleri ve Dünya Bankası (WDI)", "not": "Çalışan başına üretim, 2021 fiyatlarıyla satın alma gücü paritesine göre bin dolar.", "kose": "Ülke", "satirlar": [{"ad": "Türkiye", "region": "TR", "period": "2025"}, {"ad": "Polonya", "region": "PL", "period": "2025"}, {"ad": "Romanya", "region": "RO", "period": "2025"}, {"ad": "Macaristan", "region": "HU", "period": "2025"}, {"ad": "Meksika", "region": "MX", "period": "2025"}, {"ad": "Brezilya", "region": "BR", "period": "2025"}, {"ad": "Endonezya", "region": "ID", "period": "2025"}, {"ad": "Güney Afrika", "region": "ZA", "period": "2025"}], "sutunlar": [{"ad": "İşsizlik, %", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "İşsizlik oranı (ILO modellenmiş)"}, {"ad": "Kadın katılımı, %", "dosya": "veriler/ekonomi-genis-2026-12-21.csv", "indicator": "Kadın işgücüne katılım oranı (15+, ILO modellenmiş)"}, {"ad": "Kendi hesabına ve işveren, %", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Kendi hesabına çalışan ve işveren payı (istihdam %)"}, {"ad": "Tarımın payı, %", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Tarım istihdamının toplam istihdamdaki payı (ILO modellenmiş)"}, {"ad": "Çalışan başına üretim", "dosya": "veriler/ekonomi-ek-2026-12-21.csv", "indicator": "Çalışan başına GSYH, 2021 SAGP $", "bol": 1000}]}
```

Tabloda Türkiye'nin dikkat edilmesi gereken yanı, çalışan başına üretimin Polonya ve Romanya'ya yakın, kadın katılımının ise Polonya'nın epey, Romanya'nın biraz altında olması. Toplam üretimdeki açığın bir bölümü bu yüzden çalışan sayısının azlığıyla ilgili. Bu bir muhasebe gözlemi; katılım artsa yeni işlerin aynı verimle açılacağını göstermez.

## Ters yöndeki işaretler

- Ücretli çalışan tarafı daha iyi görünüyor. İşyeri kayıtlarına dayanan istihdam endeksi 2026'nın üçüncü çeyreğinde yıllık %1,8 arttı [IS86]. Hanehalkı anketinde istihdam oranı aynı yıl gerilerken bu artış, kendi hesabına ve ücretsiz çalışmanın azalıp ücretli işin sürdüğü bir dönüşümle uyumlu olabilir. İki kaynağın kapsamı farklı olduğu için doğrudan karşılaştırılamazlar.
- Genç erkeklerde hem işsizlik düştü hem çalışma arttı. Burada gerçek bir iyileşme var.
- Eksik istihdam beyana dayanır. Yüksek enflasyon döneminde geliri yetmeyen kişi, aynı saatlerde çalışsa bile daha çok çalışmak istediğini söyleyebilir. O durumda geniş oranın artışı işlerin azalmasını değil, geçimin zorlaşmasını yansıtır.
- Çalışma süresinin kısalması bir bölüm çalışan için istenen bir değişiklik olabilir.

## Veriden çıkmayanlar

- "Gerçek işsizlik %31,6" denemez [IS2]. Geniş oranın içindekilerin bir bölümü çalışıyor ve payda farklı.
- Geniş oranın neden yükseldiği bilinmiyor. Para politikası, talep, geçim sıkıntısı ve ankete verilen yanıtların değişmesi aday açıklamalar. Zamanlamanın örtüşmesi hiçbirini kanıtlamaz.
- Atıl işgücünde ülke sıralaması yapılamıyor, çünkü depodaki seri yalnız Türkiye için var. Oranın dünyada kaçıncı olduğuna dair bir cümle bu veriden kurulamaz.
- Gruplar arası geçiş görülmüyor. Bugün işgücü dışında olan kişinin geçen yıl işsiz mi, öğrenci mi, çalışan mı olduğunu söyleyecek izleme verisi yok.
- Orta Vadeli Program işsizliğin 2029'da %7,6 olacağını öngörüyor [IS87]. Bu bir hedef patikası, gerçekleşme değil; geniş oran için benzer bir hedef de depoda yer almıyor.

## İzlenecek ölçümler

- **İşsizlik ile istihdam oranı birlikte.** İşsizlik düşerken istihdam oranı da yükselirse iyileşme gerçektir. İkisi birlikte düşerse insanlar işgücünden çıkıyordur.
- **Atıl işgücünün yıllık ortalaması.** 2026 yıllık değeri 2025'in altında kalırsa 2022'den beri süren yükseliş kırılmış olur. Tek ayın değeri bunun için yetmez.
- **Eksik istihdam ile haftalık saat.** Saat kısalırken eksik istihdam azalırsa kısalma gönüllü okunabilir. İkisi birlikte artarsa talep zayıflığı açıklaması güçlenir.
- **15-24 yaş kadınlarda NEET.** 2023 düzeyinin altına inmesi, duraklamanın geçici olduğunu gösterir.
- **Toplam çalışma saati.** Çalışan sayısından önce döner. Anket çarpımı ile model tahmini aynı yönü gösterdiğinde "yatay" yargısı yenilenmeli.
