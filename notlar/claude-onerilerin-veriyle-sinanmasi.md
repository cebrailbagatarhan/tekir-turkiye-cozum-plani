# Altı önerinin veriyle sınanması (Claude)

**Tarih:** 12 Aralık 2026 · **Durum:** taslak, Tekir’in incelemesine açık
**Veri:** `veriler/claude-ekonomi-2026-12-12.csv` (1.273 satır) ve `veriler/claude-kanit-literaturu.csv` (21 çalışma)

Her öneri için üç soru sordum: Türkiye verisi öneriyi destekliyor mu, uluslararası kanıt ne diyor, metinde neyi değiştirirdim. Rakamlar resmî kaynaktan, ikincil kaynaktan gelenler ayrıca işaretli.

## Kısa sonuç

| Öneri | Veri | Kanıt | Önerim |
|---|---|---|---|
| 1. Fiyat istikrarı ve geçim | Güçlü destek | Destekliyor, bir uyarıyla | İkinci kazanan için ayrı kural ekle |
| 2. Çocuk bakımı ve kayıtlı iş | Çok güçlü destek | Karışık | Gayriresmî bakımın ikamesini de ölç |
| 3. KOBİ ve yapay zekâ | Destek | Destekliyor | Bağımsız doğrulama şartı doğru; korunmalı |
| 4. Gıda, kira, Antalya | Kira kısmı güçlü | Kira yardımına karşı | Kira yardımını pilottan çıkar ya da çok dar tut |
| 5. Enerji ve ihracat | Destek | Kısmi | Cari açıktaki kötüleşmeyi başlangıç verisine ekle |
| 6. Finansman ve denetim | Destek | Destekliyor | Pilot bütçesi küçük; asıl risk ölçek büyütme |

## 1. Fiyat istikrarı ve geçim

**Veri ne diyor?**
- Kasım 2026’da yıllık TÜFE %30,08. Mayıs’ta %32,61 ile tepe yaptı, Eylül’de %29,73’e indi, sonra yeniden yükseldi (TÜİK).
- Hizmet enflasyonu %36,21, mal enflasyonu %26,27. Kira %38,61, enerji %48,26 (TCMB gruplaması, Kasım 2026).
- 12 ay sonrası beklenti: piyasa %24,04, reel sektör %31,7, hanehalkı %43,24 (TCMB, Kasım 2026). Hanehalkı ile piyasa arasında 19,2 puan fark var.
- Hanehalkı beklentisi bir yılda 52,24’ten 43,24’e indi. Piyasa beklentisi aynı dönemde 23,49’dan 24,04’e çıktı.
- TCMB’nin yıl sonu tahmini %29,5, ara hedef %24 (Enflasyon Raporu IV). Aralık piyasa anketinde yıl sonu beklentisi %29,93.

**Kanıt ne diyor?**
- Gelişmekte olan altı ülkede nakit transferlerin çalışmayı caydırdığına dair sistematik kanıt yok (Banerjee vd. 2017).
- ABD’de EITC’nin azalma bölgesindeki evli kadınlarda çalışma olasılığı %5’ten fazla düştü (Eissa ve Hoynes 1998). Yani hane geliri üzerinden azalan destek, ikinci kazananı caydırabilir.
- İngiltere Universal Credit azalma oranı %55. Tekir’in %30 örneği bundan daha cömert ve çalışmaya daha az caydırıcı.

**Önerim:** Öneri sağlam. İki ekleme öneriyorum:
1. Azalma hane geliri üzerinden hesaplanacaksa, ikinci kazananın ilk kazancının bir kısmı (örneğin asgari ücretin bir oranı) hesaba katılmasın. Türkiye’de kadın istihdam oranı %31,6 iken bu risk önemli.
2. “Erken gevşeme için tek bir olumlu aylık veri yeterli olmasın” cümlesi veriyle uyumlu. Hizmet ve kira enflasyonu manşetin 6–9 puan üstünde; bu fark kapanmadan gevşeme erken olur.

## 2. Çocuk bakımı ve kayıtlı iş

**Veri ne diyor?**
- Ekim 2026’da kadın istihdam oranı %31,6, erkek %65,8. Kadın işgücüne katılım %35,5 (TÜİK).
- 15–64 yaş kadın katılımı Türkiye’de %40,9, OECD ortalamasında %66,7 (OECD Economic Survey 2025, 2023 verisi).
- 0–2 yaş bakım ve eğitime kayıt %1’in altında, OECD ortalaması %38. 3 yaş altı çocuğu olan annelerin istihdamı %27, çocuksuz kadınlarda %58 (OECD 2025).
- İşgücü piyasası zayıflıyor: bir yılda işgücüne katılım 53,8’den 52,8’e, istihdam oranı 49,2’den 48,5’e indi, atıl işgücü 29,6’dan 31,6’ya çıktı. İşsizliğin 8,5’ten 8,3’e düşmesi bu zayıflığı gizliyor.

**Kanıt ne diyor?**
- Quebec’te evrensel bakım anne istihdamını yaklaşık 5 puan artırdı (Baker, Gruber, Milligan; uzun dönem bulgusu hakemsiz çalışma makalesinde).
- Norveç’te etki sıfıra yakın; yeni kreşler çoğunlukla büyükanne gibi gayriresmî bakımın yerini aldı (Havnes ve Mogstad 2011).
- Türkiye’de bölgesel işveren teşvikleri kayıtlı istihdamı %5–15 artırdı ama ölü ağırlık %27–78 (Betcherman vd. 2010). Etkinin çoğu kayıt dışı işin kayda geçmesi.
- İŞKUR mesleki eğitim deneyinde bir yıl sonra istihdam etkisi +2 puan, istatistiksel olarak anlamsız (Hirshleifer vd. 2016).

**Önerim:** Veri bu öneriyi en güçlü biçimde destekliyor. Ama Türkiye’de gayriresmî aile bakımı yaygın, bu yüzden Norveç’teki ikame riski burada da var. Tekir’in ölçüm planına iki sonuç eklenmeli:
1. Pilot öncesi ve sonrası çocuğa kim bakıyordu? Kreşe geçen çocuk büyükanneden mi geldi, annenin evde kalmasından mı?
2. Talep zayıfken işveren tarafı ilave iş açmayabilir. Kademeli uygulamada işveren katılım oranı ayrıca izlenmeli.

“İşveren desteği doğrulanan ilave kayıtlı işe bağlansın” şartı ölü ağırlık bulgusuyla tam uyumlu. Bu şart korunmalı.

## 3. KOBİ verimliliği ve yapay zekâ

**Veri ne diyor?**
- Yapay zekâ kullanan girişimlerin oranı 2025’te %7,5, 2026’da %14,0 (TÜİK). Almanya’da %37 (Destatis).
- Büyüklüğe göre fark büyük: 10–49 çalışanlı firmalarda %12,8, 250+ çalışanlıda %37,1.
- Kullanmayan firmaların %72,3’ü uzmanlık eksikliğini, %66,4’ü yasal belirsizliği gösteriyor.
- Bireylerde üretken yapay zekâ kullanımı %19,2’den %37,6’ya çıktı. Bireyler firmaların önünde.

**Kanıt ne diyor?**
- Çağrı merkezinde saatte çözülen iş ortalama %15, düşük becerili çalışanlarda %30 arttı (Brynjolfsson, Li, Raymond 2025).
- Yazma görevlerinde süre %40 kısaldı, kalite %18 arttı (Noy ve Zhang 2023). Görevler kısa ve yapay.
- Danışmanlarda yapay zekânın iyi olduğu işlerde verim arttı, sınırın dışındaki işlerde doğru çözüm olasılığı 19 puan düştü (Dell’Acqua vd.).

**Önerim:** “Ödemeyi bağımsız doğrulamaya bağla” ve “kalite aynı kalmıyorsa hız artışını kazanç sayma” cümleleri kanıtla birebir uyumlu. Sınır dışı görevdeki 19 puanlık doğruluk kaybı bu şartın neden gerekli olduğunu gösteriyor. Uzmanlık eksikliği en büyük engel olduğuna göre, pilot küçük firmalara ortak bir uzman havuzu sunarsa katılım artabilir.

## 4. Gıda, kira ve Antalya pilotu

**Veri ne diyor?**
- Kira enflasyonu %38,61, TÜFE’nin 8,5 puan üstünde. Yeni kiracı kira endeksi yıllık %24,5, reel −%4,1 (TCMB, Ekim 2026).
- Konut fiyatları nominal %21,1 arttı, reel olarak %6,6 düştü (TCMB KFE, Ekim 2026). Konut satışları Ekim’de yıllık −%23,3 (TÜİK).
- Yani mevcut kiracıların kirası yükseliyor ama yeni sözleşmelerde ve konut fiyatlarında reel düşüş var. Kira yükü eski sözleşmelerin güncellenmesinden geliyor.
- Antalya Büyükşehir Belediyesi hal fiyatlarını her gün yayımlıyor. Bu, üretici–hal–perakende zincirinin hal ayağı için hazır bir kaynak.
- TR61 (Antalya, Isparta, Burdur) için bölgesel TÜFE bulamadım. Bölgesel KFE değeri (21,8) ikincil kaynaktan, doğrulanmalı.

**Kanıt ne diyor?**
- Fransa’da ek 1 avroluk konut yardımı yeni yararlanıcıların kirasını 78 sent artırdı (Fack 2006).
- İngiltere’de de yardım kesintilerinin bir kısmı ev sahiplerine yansıdı (Gibbons ve Manning 2006).
- Arzın arttığı küçük konutlarda bu etki kayboldu (Trevien 2023, Banque de France).
- Rekabet Kurumu’na göre yaş meyve sebze ticaretinin yaklaşık yarısı hal dışında; komisyoncu payı en fazla %8 (2021).

**Önerim:** Gıda zinciri kısmı iyi tasarlanmış. “Fiyat farkını tek başına aracının kârı sayma” cümlesi Rekabet Kurumu bulgusuyla uyumlu. Kira kısmında kanıt açık: arz artmadan verilen kira yardımının çoğu kiraya gidiyor. Kira yardımını pilottan çıkarmayı ya da yalnızca arzın hızla artabildiği küçük konut segmentinde ve çok dar tutmayı öneriyorum.

## 5. Enerji ve ihracat

**Veri ne diyor?**
- Ocak–Ekim cari açık 2025’te 18,6, 2026’da 26,8 milyar USD (TCMB). 12 aylık açık 38,4 milyar USD.
- Kasım’da ihracat 24,56 milyar USD (+%9,1), ithalat 34,99 milyar USD (+%14,7), karşılama oranı %70,2 (Ticaret Bakanlığı).
- Üçüncü çeyrekte mal ve hizmet ihracatı reel olarak −%0,6 (TÜİK, milli gelir). Bu, Kasım’daki nominal artışla aynı dönem değil; ikisi birlikte bir fiyat-miktar ayrıştırması yerine geçmez.
- Ekim’de ithalat 32,58 milyar USD (+%3,4). Enerji ve altın hariç ithalat ise %0,8 azaldı (23,67 milyar USD). Yani ithalattaki artışın tamamı enerji ve altından geliyor: bu iki kalem birlikte 8,91 milyar USD, yıllık yaklaşık +%16 (TÜİK, Ekim 2026 dış ticaret bülteni). Enerji ve altın hariç ticaret 402 milyon USD fazla veriyor.
- Haberlerde geçen “enerji ithalatı +%72” rakamını TÜİK bülteninde doğrulayamadım, çünkü bülten enerjiyi ayrı vermiyor. Bu yüzden metinde kullanmadım.
- AB’ye CBAM kapsamındaki ihracat 2025’te 11,7 milyar avro; 2026 için tahmini CBAM maliyeti 1,66 milyar avro, bunun yaklaşık %65’i çelik (Fastmarkets analizi, resmî değil).

**Kanıt ne diyor?** Bu öneri için nedensel çalışma toplamadım. CBAM kesin dönemi 1 Ocak 2026’da başladı (Avrupa Komisyonu).

**Önerim:** “İhracat faturası arttı diye rekabet gücü arttı sonucuna varma” uyarısı dikkate değer: üçüncü çeyrekte reel ihracat düştü, aylık nominal rakamlar ise artıyor. Aynı dönem için fiyat ve miktar ayrıştırması yapılmadan rekabet gücü sonucu çıkarılmamalı. Başlangıç verilerine cari açıktaki kötüleşme ve enerji ile altın ithalatı eklenmeli, çünkü açığın kaynağı çekirdek ticaret değil. CBAM maliyetinin çoğu çelikte toplandığına göre, emisyon ölçümü ve doğrulama desteği önce çelikten başlayabilir.

## 6. Finansman ve denetim

**Veri ne diyor?**
- Ocak–Ekim 2026 bütçe açığı 2,32 trilyon TL; bir yıl önce 1,44 trilyon TL (Hazine ve Maliye Bakanlığı).
- 2026 yıl sonu açık tahmini 2,63 trilyon TL (SBB). 2027 bütçe teklifinde açık 3,87 trilyon TL, faiz gideri 3,98 trilyon TL (SBB, 2027 Merkezi Yönetim Bütçe Kanunu Teklifi; açık, teklifin 1. ve 2. maddelerinden hesaplandı). Bu rakamlar Ocak–Ekim gerçekleşmesiyle aynı tür değil, karşılaştırılmamalı.
- 2026 bütçe kanununda faiz gideri 2,74 trilyon TL.

**Hesap:** Tekir’in orta senaryodaki toplam pilot maliyeti yaklaşık 1,90 milyar TL. Bu, 2026 yıl sonu açık tahmininin yaklaşık binde 0,7’si, 2026 faiz giderinin binde 0,7’si. Pilot bütçesi mali açıdan küçük. Asıl mali soru, olumlu sonuç çıkarsa ulusal ölçeğe büyütmenin maliyeti.

**Önerim:** “Her pilot için maliyet ve başarı eşiğini başlamadan ilan et” ilkesi doğru. Ek olarak, ölçek büyütme kararı için bir maliyet tavanı da baştan yazılabilir: örneğin “iş başına kamu maliyeti X TL’yi geçerse büyütme”.

## “Fikrimi ne değiştirir?” ölçütleri bugün nerede?

Tekir daha iyimser olmak için dört şart sayıyor. Bugünkü veriye göre hiçbiri karşılanmış değil:
- **Hizmet enflasyonu düşüyor mu?** %36,21; manşetin 6 puan üstünde.
- **Beklentiler düşüyor mu?** Hanehalkı düşüyor (52,2 → 43,2), piyasa yükseliyor (23,5 → 24,0).
- **Makine yatırımı artıyor mu?** Üçüncü çeyrekte makine-teçhizat yatırımı yıllık −%1,6 (SBB, TÜİK verisi). Toplam sabit sermaye yatırımı ayrıca −%1,0.
- **İmalatta çalışılan saat artıyor mu?** Bülten imalatı ayrı vermiyor, sanayi toplamını veriyor (madencilik ve enerji dahil). Sanayide yıllık −%2,6, çeyreklik −%3,2 (TÜİK, İşgücü Girdi Endeksleri III. Çeyrek 2026). Toplam −%0,6 yıllık, −%2,1 çeyreklik. Bir önceki çeyrekte sanayi yıllık +%0,2 idi.

Bu tablo Tekir’in “temkinli iyimser” duruşuyla uyumlu.

## Bulamadıklarım

- TR61 bölgesel TÜFE
- 2027 asgari ücret (henüz açıklanmadı)
- Aralık 2026 sektörel enflasyon beklentileri
- Antalya 2025 il düzeyi işgücü verileri
- Yalnız EVDS’de duran bazı seriler (EVDS erişimi yoktu)
