# Türkiye ekonomisi: detaylı veri raporu

> Tekir'in çözüm planına veri eki · 13 Aralık 2026 · Sürüm 1.0

**Hazırlayan:** Dot (yapay zekâ destekli veri analizi), Tekir'in 12 Aralık 2026 politika notu ve açık veri paketi üzerine.  
**Tür:** Veri derlemesi ve yorum. Resmî program, tahmin ya da yatırım tavsiyesi değildir.  
**Veri:** [`veriler/ekonomi-genis-2026-12-13.csv`](../veriler/ekonomi-genis-2026-12-13.csv) (18.071 satır, 16 tema, 24 kaynak). Her satırın kaynağı, statüsü ve bağlantısı kendi satırında. Şekillerin verisi [`rapor/sekiller/veri/`](sekiller/veri/) altında.

**Diğer katkılarla ilişki.** Bu rapor uzun dönem uluslararası serileri ve şekilleri kapsıyor. Bu gece aynı repoda iki katkı daha var:
- **PR #1:** TÜİK ve TCMB bültenlerinden tek tek okunmuş güncel değerler (`veriler/claude-ekonomi-2026-12-12.csv`) ve önerilerin sınanması (`notlar/claude-onerilerin-veriyle-sinanmasi.md`).
- **PR #2 (Astra):** Türkiye–Almanya karşılaştırması ve bakım pilotu tasarımı.
- **Ek paket (13 Aralık):** 26 bölge için gelir ve istihdam, aylık güven ve öncü göstergeler, OECD görünümü ([`notlar/dot-ek-veri-2026-12-13.md`](../notlar/dot-ek-veri-2026-12-13.md)).

Aynı gösterge ve dönem birden çok pakette varsa TÜİK bülteni değeri esas alınır.

---

## Özet: on bulgu

1. **Dezenflasyon durdu, bitmedi.** Yıllık TÜFE Kasım 2026'da %30,08. Ocak–Kasım birikimli artış %28,9. TCMB'nin yıl sonu tahmini olan %29,5'e ulaşmak için aralıkta yalnızca %0,45'lik aylık artış yetiyor. Ama %24'lük 2026 ara hedefi aritmetik olarak artık tutturulamaz: bunun için aralıkta yaklaşık %3,8 fiyat düşüşü gerekirdi.
2. **Sebebin büyük kısmı dışarıda.** ABD/İsrail–İran savaşı ve Hürmüz Boğazı'ndaki aksama enerji fiyatlarını Şubat'tan bu yana %43 yükseltti. Ana eğilimdeki artış ise %17'de kaldı. TCMB, 2026 için petrol varsayımını 87,8'den 97,2 dolara çıkardı.
3. **Ana eğilim iyileşiyor.** TCMB'nin yıllıklandırılmış ana eğilim göstergesi Ekim'de %23,7. Manşetin yaklaşık 6 puan altında. Kira artışları hizmet ortalamasının altına indi.
4. **Beklentiler hâlâ çıpasız.** Hanehalkı 12 ay sonrası için %43,2, reel sektör %31,7, piyasa katılımcıları %24,0 enflasyon bekliyor. %36'lık politika faizi piyasa beklentisine göre yaklaşık %9,6 reel faiz demek. Hanehalkının beklentisine göre ise reel faiz eksi %5.
5. **Büyüme yavaş ama dengeli.** 2026'nın ilk üç çeyreğinde yıllık büyüme %2,6, %2,3 ve %3,0. Hanehalkı tüketimi yavaşlıyor (Q3 %2,9). Sabit yatırım 2025-Q3'teki %12'lik artıştan 2026-Q3'te −%1,0'a döndü; makine-teçhizat yatırımı −%1,6. Mal ve hizmet ihracatı üç çeyrektir reel olarak geriliyor (Q1 −%12,7, Q3 −%0,6).
6. **Gelir yakınsaması sürüyor ama durdu da değil, hızlanmadı da.** Kişi başı reel gelir (SAGP) 2000–2025'te yılda ortalama %3,75 arttı. Ama Türkiye 2000'de Polonya'nın %80'indeydi, 2025'te de %79'unda.
7. **İşgücü piyasasının asıl sorunu işsizlik değil, katılım.** İşsizlik %8,3 ile düşük görünüyor. Ama atıl işgücü %31,6. Kadınların yalnızca %36'sı işgücünde (erkeklerde %71). Genç kadınların %30,9'u ne eğitimde ne istihdamda. Bu açık, karşılaştırılan sekiz orta gelirli ülkenin en büyüğü.
8. **Kamu borcu düşük, ama faiz yükü hızla artıyor.** Genel yönetim borcu GSYH'nin %23,7'si, akranların çok altında. Merkezi yönetimin Ocak–Ekim faiz gideri ise geçen yıla göre %40 arttı. Faiz dışı fazla 379 milyar TL'den 231 milyar TL'ye geriledi.
9. **Dış denge enerjiye bağlı, rezervler eridi.** Cari açık 12 aylık 38,4 milyar dolar. Enerji ithalat bağımlılığı %68. Enerji ve altın hariç ihracat ithalatın %91,9'unu karşılıyor; toplamda ise yalnızca %70,2'sini. Brüt rezervler savaş öncesindeki 210 milyar dolardan Kasım sonunda 135,5 milyar dolara indi.
10. **Yapay zekâ benimsemesi AB'nin üçte biri.** 10+ çalışanlı işletmelerin %7,4'ü YZ kullanıyor (AB %20). Fark 2021'den bu yana açılıyor. Beyaz yakalı mesleklerde iş amaçlı kullanım %17,2, el emeğinde %2,0.

**Tekir'in notuyla ilişki.** Veriler Tekir'in "temkinli iyimserlik" duruşunu destekliyor. Her öneri için ilgili veriler Bölüm 12'de. Bu raporun eklediği üç uyarı var:
- 2026 ara hedefinin kaçırılacağı artık kesin.
- Faiz yükü, önerilerin bütçe alanını daraltıyor.
- Kadın katılımı ve çocuk bakımı pilotu, verinin en güçlü işaret ettiği alan.

---

## 0. Nasıl okunur?

Tabloda her satırın bir **statüsü** var. Statüler birbirine karıştırılmamalı.

| Statü | Anlamı | Örnek |
|---|---|---|
| gerçekleşme | Resmî kurumun ölçtüğü değer | TÜFE, işsizlik, GSYH |
| geçici veri | Revize edilebilecek ilk yayım | Ticaret Bakanlığı aylık dış ticaret |
| anket beklentisi / gerçekleşmesi | Bir ankette yanıtlayıcıların bildirdiği | TCMB beklenti anketi; Eurostat YZ kullanımı |
| politika kararı / hedefi | Kurumun kararı ya da hedefi | Politika faizi, ara hedef |
| kurum tahmini | IMF, OECD, TCMB projeksiyonu | IMF 2026+ |
| resmî program öngörüsü | OVP hedefi | 2027–2029 büyüme |
| modellenmiş tahmin (ILO) | Eksik yılları ILO'nun model ile doldurduğu seri | Dünya Bankası'ndaki işgücü katılımı |

**TÜİK verisi nereden geliyor?** TÜİK'in veri portalı otomatik istemcilere kapalı. Bu yüzden TÜİK verileri, TÜİK'in kendisinin beslediği kopyalardan alındı:
- TCMB'nin enflasyon tablosu,
- Eurostat (Türkiye aday ülke olarak veri iletiyor),
- ILOSTAT (Hanehalkı İşgücü Araştırması).

Tekir'in 12 Aralık paketindeki TÜİK rakamları bu kopyalarla birebir tuttu (örneğin Kasım TÜFE %30,08 ve aylık %1,11).

**Kaynaklar arası küçük farklar** revizyon ve yuvarlamadan geliyor. Örnek: 2025 büyümesi Dünya Bankası'nda %3,61, Eurostat ve IMF'de %3,7. Bölüm 13'te tam liste var.

---

## 1. 2026'nın bağlamı: savaş, enerji ve ikinci kez ertelenen dezenflasyon

TCMB'nin Kasım 2026 Enflasyon Raporu'na göre yılın belirleyici dış şoku **ABD/İsrail–İran savaşı**. Savaş Şubat sonunda başladı ve üç kanaldan etkiledi:

- **Enerji fiyatları.** Hürmüz Boğazı'ndan petrol ve LNG akışının normalleşeceğine dair beklentiler zayıfladı. Eylül'de Körfez ülkelerinin petrol altyapısına saldırılar oldu. Brent varsayımı 2026 için 97,2, 2027 için 86,7 dolar.
- **Finansal piyasalar.** TCMB Mart'ta bir hafta vadeli repo ihalelerine ara verdi. Ağustos'ta yeniden başladı. Eylül'de yurt içi piyasalarda ayrıca makrofinansal tedbir aldı.
- **Dış talep.** Bölgeyle güçlü ticaret bağları nedeniyle Türkiye'nin dış talebi olumsuz etkilendi. İhracat ağırlıklı küresel büyüme 2026'da %1,6.

Bu şok, hedeflerin ikinci kez revize edilmesine yol açtı:

| Ara hedef | Önceki | ER 2026-IV (Kasım) |
|---|---|---|
| 2026 yıl sonu | %24 (yıl başında %16'ydı) | %24, korundu (tahmin %29,5) |
| 2027 yıl sonu | %15 | %21 |
| 2028 yıl sonu | %9 | %13,5 |

*Kaynak: TCMB ER 2026-IV. 2026 ara hedefinin %16'dan %24'e çıkarılması Mayıs 2026 raporunda yapıldı (haber aktarımı). OVP 2027–2029 aynı patikayı kullanıyor: 2026 %28,4 → 2029 %9. TCMB, ER 2026-II'den beri tahmin aralığı yayımlamıyor; belirsizliği betimsel olarak anlatıyor.*

**Yorum.** Tekir'in notu "erken gevşeme için tek bir olumlu aylık veri yeterli olmasın" diyor. 2026 bu uyarının nedenini gösteriyor: Ocak'ta %30,65 olan yıllık enflasyon Kasım'da hâlâ %30,08. On bir ayda 0,6 puan düştü.

---

## 2. Fiyatlar

![Enflasyon ve politika faizi](sekiller/s01_enflasyon_faiz.png)

*TÜFE Ocak 2026'da 2025=100 bazına geçti (COICOP 2018). Yıllık değişim oranları seri boyunca TÜİK'in yayımladığı oranlardır; endeks düzeyleri birleştirilmedi.*

### 2.1 Manşet ve ara hedef aritmetiği

- **Kasım 2026:** yıllık %30,08, aylık %1,11. Yİ-ÜFE yıllık %28,0.
- **Ocak–Kasım birikimli:** %28,9. Aralık 2025'teki aylık artış düşüktü (%0,89). Bu yüzden baz etkisi aralıkta yıllık oranı pek aşağı çekmeyecek.
- **Aralık için eşikler:** TCMB'nin %29,5 tahmini aralıkta yaklaşık %0,45 aylık artış gerektiriyor. 2025 Aralık'taki %0,89'un yarısı. %24'lük ara hedef ise aralıkta yaklaşık −%3,8'lik fiyat düşüşü gerektirirdi. Bu yüzden ara hedef kaçırılmış sayılmalı.

### 2.2 Bileşim: hizmet ve konut yapışkan

![Enflasyonun bileşimi](sekiller/s02_enflasyon_bilesim.png)

Eurostat'ın uyumlaştırılmış endeksine (HICP) göre Ekim 2026 yıllık oranlar:

| Grup | Yıllık % |
|---|---|
| Konut, su, elektrik, gaz | 40,2 |
| Hizmetler | 36,5 |
| Genel (HICP) | 29,7 |
| Gıda ve alkolsüz içecekler | 27,7 |
| Mallar | 25,6 |

TCMB'nin Kasım ayı gruplamasıyla (TÜİK verisi; PR #1 paketinden): hizmet %36,21, kira %38,61, enerji %48,26, mal %26,27. Ekim ayı için TCMB sunumundaki ayrıntı:
- Hizmet enflasyonu %36,6, ama son üç ayın yıllıklandırılmış eğilimi %30,9.
- Kirada yakın dönem eğilim %30'un altına indi; aylık kira artışları hizmet ortalamasının altında.
- Savaştan en çok etkilenen kalemler: ulaştırma hizmetleri %42,5, haberleşme %43.

**Yorum.** HICP hizmet enflasyonu Nisan 2024'teki %97,5'ten Ekim 2026'da %36,5'e indi. Bu yavaşlama talep ve kira kanalından geliyor. Enerjideki şok olmasaydı manşet bugün muhtemelen 20'lerin ortasında olurdu. Bu bir hesap değil, TCMB'nin ana eğilim göstergesine (%23,7) dayanan kaba bir okuma.

### 2.3 Beklentiler

![Beklentiler ve hedef](sekiller/s03_beklentiler.png)

Üç grup arasındaki fark 19 puan. Hanehalkı beklentisi (%43,2) gerçekleşmenin 13 puan üzerinde. Bu, Tekir'in "hane, reel sektör ve piyasanın beklentilerini ayrı izle" önerisinin neden önemli olduğunu gösteriyor. Ücret pazarlıkları ve kira sözleşmeleri büyük ölçüde hanehalkı ve reel sektör beklentisiyle yapılıyor, piyasa katılımcılarınınkiyle değil.

---

## 3. Para politikası ve kur

- **Politika faizi:** %36 (10 Aralık 2026'da sabit). Ekim'de 100 baz puan indirildi. Mart–Aralık 2024'teki %50 zirvesinden bu yana toplam 14 puan indirim; 2025 Nisan'da kısa süreli bir artış (%46) oldu.
- **Koridor:** gecelik borç verme %39, borçlanma %34,5.
- **Reel faiz:** Kasım enflasyonuna göre %4,6 (geçmişe dönük). Piyasa beklentisine göre %9,6. Hanehalkı beklentisine göre −%5,1. (Hepsi Fisher formülüyle, 1,36 / (1 + π) − 1.)

![Kur ve enflasyon](sekiller/s14_kur_enflasyon.png)

**Kur.** Dolar/TL Kasım ortasında 50,30. Yıllık artış %19,1, enflasyonun yaklaşık 11 puan altında. Euro/TL 55,40. Bu, Türk lirasının ABD dolarına karşı reel olarak değer kazanmaya devam ettiği anlamına geliyor (ABD enflasyonu hesaba katılmadan kaba bir ölçü).

**İhracatçı için sonucu.** TL'nin reel değerlenmesi, dezenflasyonu destekliyor ama ihracatçının fiyat rekabetini zorluyor. Tekir'in otomotiv verisi bu baskıyla uyumlu: Almanya dışındaki pazarlara otomotiv ihracatı Kasım'da 3,18 milyardan 2,80 milyar dolara indi.

**Finansal derinlik.** OVP'ye göre:
- Kur Korumalı Mevduat'tan çıkış tamamlandı.
- TL mevduatın payı Ağustos sonunda %61,5.
- Brüt rezervler aynı tarihte 188,2 milyar dolar.

**Rezervler savaşla sert geriledi.** TCMB'nin kendi rakamlarıyla:
- 27 Şubat (savaş öncesi): brüt rezervler 210 milyar $.
- 28 Ağustos (OVP): 188,2 milyar $.
- 6 Kasım: 161 milyar $ (Başkan sunumu). 49 milyar dolarlık düşüşün 28 milyarı altın fiyatındaki gerilemeden; swap hariç net rezervler aynı dönemde 50,4 milyar $ azalarak 28 milyar $'a indi.
- Kasım sonu: 135,5 milyar $ (aylık tablo).
- 4 Aralık: 140,2 milyar $ (haftalık). Döviz 46,9, altın 85,8 milyar $. TCMB'nin net döviz swap yükümlülüğü 34,6 milyar $.

Brüt rezervler Kasım sonunda savaş öncesinin yaklaşık üçte biri kadar aşağıda (−%35). TCMB, 6 Kasım'a kadarki 49 milyar dolarlık düşüşün 28 milyarını altın fiyatına bağlıyor; kalanını sunumda ayrıştırmıyor. Bu tabloyla dış şoklara karşı tampon, yıl başındakinden belirgin biçimde ince.

---

## 4. Büyüme ve talep

![Reel büyüme, uzun dönem](sekiller/s04_buyume_uzun.png)

### 4.1 Uzun dönem

- 2003–2025 ortalama büyüme %5,4. Standart sapma 3,7 puan; Türkiye büyümesi oynak.
- Son negatif yıl 2009. 2018–2019 ve 2020 yavaşlama yılları.
- IMF projeksiyonu: 2026 %2,7, 2027 %3,6, 2028 sonrası %4. OVP daha iyimser: 2026 %3,3, 2027 %4,2, 2029 %5.

**Not.** OECD (%2,7) ve IMF (%2,7) 2026'yı OVP'nin (%3,3) belirgin altında görüyor. İlk üç çeyreğin ortalaması (%2,6) uluslararası kurumlara daha yakın.

### 4.2 2026'nın çeyrekleri

![Çeyreklik talep bileşenleri](sekiller/s05_ceyreklik_talep.png)

| Çeyrek | GSYH | Hanehalkı tüketimi | Devlet tüketimi | Sabit yatırım | İhracat | İthalat |
|---|---|---|---|---|---|---|
| 2025-Q3 | 3,9 | 4,3 | 1,5 | 12,0 | −1,1 | 4,0 |
| 2025-Q4 | 3,5 | 5,7 | 0,9 | 5,8 | −2,6 | 3,5 |
| 2026-Q1 | 2,6 | 5,1 | 0,8 | 3,1 | −12,7 | −2,0 |
| 2026-Q2 | 2,3 | 3,5 | −1,8 | 0,6 | −3,4 | −6,4 |
| 2026-Q3 | 3,0 | 2,9 | 0,2 | −1,0 | −0,6 | −4,9 |

*Reel yıllık %, arındırılmamış. 2025-Q3 – 2026-Q2: Eurostat `namq_10_gdp` (TR verisi TÜİK). 2026-Q3: [TÜİK bülteni](https://veriportali.tuik.gov.tr/tr/press/58214), PR #1'in veri paketinden. Şekil 5 Eurostat serisini gösteriyor; Q3'ü henüz içermiyor.*

**Okuma.**
- İhracattaki çöküş (Q1 −%12,7) savaşın ilk çeyreği ve bölge pazarlarıyla uyumlu.
- İthalat da daraldığı için net ihracat büyümeye katkı yaptı. TCMB de "nihai yurt içi talep belirgin şekilde ivme kaybederken net ihracat yıllık büyümeye pozitif katkı verdi" diyor.
- **Yatırımdaki düşüş Tekir için kritik.** Notun "Fikrimi ne değiştirir?" bölümü makine yatırımına bakıyor. Toplam sabit sermaye oluşumu 2025-Q3'teki +%12'den 2026-Q3'te −%1,0'a döndü. Makine-teçhizat yatırımı ise −%1,6 (SBB, TÜİK verisi). Tekir'in uyarısına uygun olarak toplam yatırımı makine yatırımının yerine koymuyorum; iki seri de aynı yönü gösteriyor ve koşul şu an karşılanmıyor.

**Aylık göstergeler aynı yönde.** Perakende hacmi büyümesi Ocak'taki %19,6'dan Eylül'de %7,7'ye indi. İmalat üretimi 2026'nın ilk dokuz ayında ortalama %0,5 arttı. Ekonomik güven Kasım'da 96,8, savaş öncesinin (101,0) altında. Ayrıntı: [ek veri notu](../notlar/dot-ek-veri-2026-12-13.md), Bölüm 5.2.

### 4.3 Talep bileşimi, uzun dönem

| GSYH payı (%) | 2010 | 2015 | 2025 |
|---|---|---|---|
| Hanehalkı tüketimi | 60,6 | 57,7 | 54,7 |
| Gayrisafi sabit sermaye oluşumu | 24,9 | 30,0 | 30,6 |
| Yurt içi tasarruf | 24,0 | 27,8 | 29,9 |
| Mal ve hizmet ihracatı | 21,6 | 25,3 | 24,8 |
| Özel sektöre yurt içi kredi | 44,0 | 66,4 | 45,8 |

*Kaynak: Dünya Bankası WDI.*

**Yorum.** Tasarruf oranı on beş yılda 6 puan arttı. Yatırımın büyük kısmı artık yurt içi tasarrufla finanse ediliyor. Kredi derinliği 2015'teki zirveden 20 puan geriledi; bu, yüksek enflasyon ve makroihtiyati sınırların sonucu. KOBİ'lerin finansmana erişimi için önemli bir kısıt.

---

## 5. Uzun dönem gelir ve yakınsama

![Kişi başı gelir, akranlar](sekiller/s06_kisi_basi_akran.png)

Kişi başı GSYH (satın alma gücü paritesiyle, 2021 sabit fiyatlarıyla) 2025'te 37.300 uluslararası dolar.

| Türkiye / ülke oranı | 2000 | 2025 |
|---|---|---|
| Polonya | 0,80 | 0,79 |
| Romanya | 1,00 | 0,91 |
| Macaristan | 0,67 | 0,91 |
| Meksika | 0,73 | 1,70 |

**Yorum.** Türkiye, Latin Amerika'daki akranlarından açık ara ayrıştı. Orta Avrupa'yla farkı ise kapatamadı. Polonya ile oran çeyrek yüzyılda değişmedi. Romanya Türkiye'yi geçti.

OVP, kişi başı milli gelirin 2026'da ilk kez 20 bin doları aşmasını öngörüyor. Bu cari dolar ölçüsü; TL'nin reel değerlenmesinden de etkileniyor. Refah karşılaştırması için SAGP ölçüsü daha güvenilir.

---

## 6. İşgücü

### 6.1 İşsizlik düşük, atıl işgücü yüksek

![İşsizlik](sekiller/s07_issizlik.png)

*Şekil ILOSTAT'ın aylık serisini (`UNE_DEA1_SEX_AGE_RT_M`) gösteriyor; arındırma ILOSTAT'ın kendisinin. Aşağıdaki tabloda TÜİK bülteni değerleri ayrı satırlarda; iki seri birbirine eklenmedi.*

| Gösterge (son dönem) | Değer | Dönem |
|---|---|---|
| İşsizlik oranı (TÜİK, m.a.) | %8,3 | Ekim 2026 |
| İşsizlik oranı (ILOSTAT, m.a.) | %8,4 | Eylül 2026 |
| Genç (15–24) işsizlik | %14,4 | Ekim 2026 |
| Kadın işsizliği | %11,3 | Eylül 2026 |
| Atıl işgücü (TÜİK tanımı) | %31,6 | Ekim 2026 |
| Atıl işgücü LU4 (ILO), kadın | %38,0 | 2025 (2023: %30,0) |
| İstihdam | 32,57 milyon | 2025 |

**Atıl işgücü yükseliyor.** İşsizlik oranı 2020'den bu yana 5 puan düştü. Ama kadınlarda atıl işgücü (LU4) iki yılda 8 puan arttı. Bu, işsizliğin düşüşünün bir kısmının iş bulmaktan değil, iş aramaktan vazgeçmekten ya da eksik istihdamdan geldiğini düşündürüyor.

### 6.2 Kadın katılımı: en büyük açık

![İşgücüne katılım, cinsiyete göre](sekiller/s09_katilim_cinsiyet.png)

- **Kadınların işgücüne katılımı:** %36,2 (2025, TÜİK/ILOSTAT); Ekim 2026'da %35,5 (TÜİK). Erkeklerde %71,3 (2025).
- **NEET (15–24):** toplam %23,3; genç kadınlarda %30,9, genç erkeklerde %16,3.
- **Kıyaslama:** Karşılaştırılan sekiz ülkenin hepsinde kadın katılımı Türkiye'den yüksek. En yakın ülke Romanya, %42.

**Bölgesel fark.** Kadın istihdam oranı (20–64 yaş, 2025) bölgeye göre %24 ile %48,5 arasında değişiyor. En yüksek değer Antalya bölgesinde (TR61), en düşükler güneydoğuda. Ayrıntı ve yorum: [ek veri notu](../notlar/dot-ek-veri-2026-12-13.md), Bölüm 5.1.

**Tekir'in 2. önerisiyle bağlantı.** Çocuk bakımı ve kayıtlı iş pilotu, verinin en güçlü işaret ettiği alanı hedefliyor. OVP'nin 2,1 milyon ilave istihdam hedefi de büyük ölçüde kadın katılımına bağlı.

Kaba bir ölçek fikri: kadın katılımı Romanya düzeyine (%42) çıksaydı, 15+ yaştaki yaklaşık 33 milyon kadının 2 milyona yakını daha işgücünde olurdu. Bu bir aritmetik büyüklük göstergesi; tahmin değil.

### 6.3 Kayıt dışılık ve işyeri ölçeği

![Kayıt dışılık sektöre göre](sekiller/s08_kayitdisi.png)

- **ILO tanımıyla kayıt dışı istihdam:** %26,6 (2025). Kadınlarda %32,4.
- **Tarımda kayıt dışılık:** %85. İmalatta %13,6.
- **İşyeri ölçeği:** İstihdamın %48,3'ü 1–4 kişilik, %37,3'ü 5–49 kişilik işyerlerinde. 50+ kişilik işyerlerinin payı yalnızca %13,8 (ILOSTAT, `EMP_TEMP_SEX_ECO_EST_NB_A`; TÜİK HİA).
- **İstihdamdaki durum:** Ücretli çalışanların payı %71,7. 5,23 milyon kişi kendi hesabına çalışıyor, 2,46 milyon ücretsiz aile işçisi.

**Tanım uyarısı.** ILO'nun kayıt dışılık tanımı, TÜİK'in "sosyal güvenlik kuruluşuna kayıtlı olmama" oranıyla aynı değil. Haber aktarımlarına göre TÜİK oranı 2025'te %24,6–26,9 arasında; iki ölçü yakın ama karıştırılmamalı.

**KOBİ önerisiyle bağlantı.** Tekir'in KOBİ ve YZ pilotu, istihdamın yarısının bulunduğu 1–4 kişilik işyerlerine ulaşamaz. Eurostat ve TÜİK bu ölçekte YZ kullanımını hiç ölçmüyor. Pilot tasarımında hedef büyüklüğün açıkça yazılması gerekir.

### 6.4 Ücretler

- **Asgari ücret 2026:** net 28.075,50 TL, brüt 33.030 TL. 2025'e göre %27 artış. 2026 yıl sonu enflasyonu TCMB'nin tahminindeki gibi %29,5 olursa, Aralık 2026'da asgari ücretin satın alma gücü Aralık 2025'e göre yaklaşık %2 geride kalır (yıl içinde ara zam yapılmadı varsayımıyla).
- **Emek payı:** Çalışanlara ödenen gelir katma değerin %36,6'sı (2025, Eurostat `nama_10_a10`). Bu oran kendi hesabına çalışanların ve ücretsiz aile işçilerinin emek gelirini içermiyor; gerçek emek payı daha yüksek.

---

## 7. Dış denge

![Cari denge](sekiller/s10_cari_denge.png)

### 7.1 Cari işlemler

| Gösterge | Değer | Dönem |
|---|---|---|
| Cari denge, 12 aylık | −38,4 milyar $ | Ekim 2026 itibarıyla |
| Cari denge, Ocak–Ekim | −26,8 milyar $ (2025: −18,6) | 2026 |
| Cari denge, aylık | +1,0 milyar $ | Ekim 2026 |
| Cari denge, GSYH % | −1,9 | 2025 |
| IMF tahmini | −2,9 / −2,4 | 2026 / 2027 |
| OVP öngörüsü | −1,9 / −1,8 / −1,6 | 2027 / 2028 / 2029 |

GSYH'nin 2026'da yaklaşık 1,8 trilyon dolar olacağı (OVP) varsayılırsa, 38,4 milyar dolarlık açık GSYH'nin yaklaşık %2,1'i. Tarihsel ortalamanın (2003–2025: %3,5) altında.

### 7.2 Dış ticaret: Kasım 2026

| | Kasım 2026 | Yıllık değişim | Ocak–Kasım | Yıllık değişim |
|---|---|---|---|---|
| İhracat | 24,56 milyar $ | +%9,1 | 261,4 milyar $ | +%5,9 |
| İthalat | 34,99 milyar $ | +%14,7 | 349,5 milyar $ | +%6,0 |
| Denge | −10,43 milyar $ | açık +%30,2 | −88,1 milyar $ | açık +%6,5 |

*Kaynak: Ticaret Bakanlığı Kasım 2026 bülteni (geçici, GTS).*

- **Son 12 ay ihracat:** 287,7 milyar dolar. Nominal olarak en yüksek düzey.
- **Karşılama oranı:** Toplam %70,2. Enerji hariç %87,7. Enerji ve altın hariç %91,9.
- **İlk üç pazar:** Almanya (1,90 milyar $), ABD (1,61), İngiltere (1,32).
- **İhracatın teknoloji yapısı:** Orta ve yüksek teknolojili ürünlerin payı %44,1 (OVP). Dünya Bankası'nın daha dar "yüksek teknoloji" tanımıyla bu pay imalat ihracatının yalnızca %5,1'i (2024; 2010'da %2,2).

**Tekir'in 5. önerisiyle bağlantı.** Tekir "ihracat faturası arttı diye rekabet gücü arttı sonucuna varma" diyor. Veriler bunu destekliyor: 2026'da ihracat değeri artarken reel ihracat ilk yarıda düştü (Bölüm 4.2). Aradaki fark fiyat etkisi. TCMB de ihracat fiyatlarının arttığını yazıyor.

### 7.3 Enerji

- **Enerji ithalat bağımlılığı:** %68,1 (Eurostat, 2024). Dünya Bankası ölçüsüyle %70,1; 2015'te %80,4'tü.
- **Yenilenebilirin nihai enerji tüketimindeki payı:** %12 (2021, son veri).
- 2026'daki enerji şoku cari açığı, enflasyonu ve bütçeyi (sübvansiyon ve eşel mobil) aynı anda etkiledi.

---

## 8. Kamu maliyesi

![Kamu borcu ve açığı, akranlar](sekiller/s11_kamu_akran.png)

### 8.1 Stok: güçlü

- **Genel yönetim brüt borcu:** GSYH'nin %23,7'si (IMF, 2025). Karşılaştırılan ülkelerin hepsinden düşük.
- **Genel yönetim açığı:** GSYH'nin %2,8'i (2025). Merkezi yönetim bütçe açığı %2,9; bunun %0,8'i deprem harcaması (OVP).
- **IMF projeksiyonu:** 2026 −%3,1, 2027 −%3,9. Açık genişliyor.

### 8.2 Akım: faiz yükü artıyor

Ocak–Ekim merkezi yönetim bütçesi (milyon TL):

| | 2025 | 2026 | Değişim |
|---|---|---|---|
| Giderler | 11.592.472 | 15.727.506 | +%35,7 |
| Faiz giderleri | 1.819.788 | 2.552.445 | +%40,3 |
| Gelirler | 10.151.995 | 13.406.085 | +%32,1 |
| Vergi gelirleri | 8.729.521 | 11.543.099 | +%32,2 |
| Bütçe dengesi | −1.440.477 | −2.321.421 | açık +%61 |
| Faiz dışı denge | +379.312 | +231.024 | −%39 |

*Kaynak: Hazine ve Maliye Bakanlığı, Ekim 2026 bütçe gerçekleşme raporu.*

- On aylık açık, yıllık bütçe hedefinin (2,71 trilyon TL) %85,6'sına ulaştı. Yalnızca Ekim ayında açık 481 milyar TL.
- Faiz giderleri giderlerin %16'sı. Yüksek reel faiz, borç stoku düşük olsa bile bütçeye ağır geliyor.
- Vergi gelirlerinin GSYH payı %17,6 (2024). 2010'da %18,8'di.

**Tekir'in 6. önerisiyle bağlantı.** "Önce düşük etkili destekleri kanıtla, sonra bütçeyi aktar" ilkesi bu tabloyla daha da önem kazanıyor. Tekir'in orta senaryodaki 1,90 milyar TL'lik pilot maliyeti, Ocak–Ekim faiz giderinin binde birinden az. Pilotların bütçe riski küçük. Asıl risk, başarısız programların kalıcı harcamaya dönüşmesi.

---

## 9. Gelir dağılımı ve konut

![Gini](sekiller/s13_gini.png)

### 9.1 Eşitsizlik

- **Gini katsayısı (eşdeğer harcanabilir gelir):** 43,9 (2025). AB-27'de 29,2.
- Türkiye'nin Gini'si 2014'teki 41,2'den 2022'de 45,3'e çıktı, sonraki üç yılda 44-45 dolayında kaldı. Artış yüksek enflasyon dönemine denk geliyor; seri nedeni göstermez.
- Düzeltme (24 Aralık 2026): Önceki sürümde bu ölçünün değerleri yanlışlıkla 18 yaş altına aitti (2025 için 45,6 ve 28,6); bütün nüfus serisiyle değiştirildi.
- **Dünya Bankası ölçüsü (Türkiye için 2017'den beri gelir anketi):** Gini 43,7 (2023). En zengin %10 gelirin %34,4'ünü, en yoksul %10 %2,1'ini alıyor.

### 9.2 Konut ve kira

TCMB konut fiyat endeksi bülteni, Ekim 2026:
- Konut fiyatları yıllık nominal %21,1 arttı; reel olarak %6,6 düştü.
- Yeni kiracı kira endeksi yıllık nominal %24,5; reel −%4,1.
- İstanbul'da yıllık artış %24,8, Ankara'da %22,7, İzmir'de %17,9.

**Tekir'in 4. önerisiyle bağlantı.** Kira artışlarının enflasyonun altına inmesi, geçici kira yardımını acil olmaktan çıkarıyor. Ama izlenen ana gruplar içinde en yüksek enflasyon hâlâ konut grubunda (%40,2, HICP; elektrik ve gaz dahil). Antalya pilotu için TÜİK'in il düzeyi kira verisi ile TCMB'nin bölgesel kira endeksinin birlikte izlenmesi önerilir.

---

## 10. Üretim yapısı, verimlilik ve yapay zekâ

### 10.1 Sektör yapısı

![Katma değerin sektörel dağılımı](sekiller/s15_sektor_kd.png)

- Ticaret, ulaştırma ve konaklama katma değerin %27,9'u. Sanayi %22,3 (imalat %19,0). Kamu, eğitim ve sağlık %13,1.
- YZ'ye en açık üç sektörün toplam payı yalnızca %12,5: bilgi ve iletişim (%2,8), finans ve sigorta (%3,7), mesleki ve idari hizmetler (%6,0).
- **İstihdam:** 32,57 milyon. Tarım 4,56 milyon (%14,0), sanayi 8,80 milyon, hizmetler 19,2 milyon. Tarımın katma değer payı yalnızca %6,5.

### 10.2 YZ benimsemesi

![YZ benimsemesi](sekiller/s12_yz_benimseme.png)

| Gösterge (2025) | Türkiye | AB-27 | Oran |
|---|---|---|---|
| YZ kullanan işletme, 10+ çalışan | 7,4 | 20,0 | 0,37 |
| 10–49 çalışan | 6,6 | 17,0 | 0,39 |
| 50–249 çalışan | 9,4 | 30,4 | 0,31 |
| 250+ çalışan | 23,5 | 55,0 | 0,43 |
| İş amaçlı üretken YZ kullanan çalışan | 10,5 | 21,8 | 0,48 |
| 16–74 yaş bireylerde üretken YZ kullanımı | 17,2 | 32,7 | 0,53 |

*Kaynak: Eurostat `isoc_eb_ai`, `isoc_ai_iaiu` (TR verisi TÜİK).*

- **Açık büyüyor.** 10+ çalışanlı işletmelerde fark 2021'de 4,9 puandı, 2025'te 12,6 puan.
- **TÜİK'in 2026 bülteni** girişimlerde oranı %14 veriyor (Tekir'in paketi). Eurostat'ın 2026 verisi henüz yayımlanmadı; aynı tanımla doğrulanınca AB karşılaştırması güncellenmeli.
- **Meslekler arası fark ülkeler arasındakinden büyük.** Beyaz yakalı ve hizmet mesleklerinde iş amaçlı kullanım %17,2; tarım, zanaat ve el emeğinde %2,0.

### 10.3 Ar-Ge ve beceri

- **Ar-Ge harcaması:** GSYH'nin %1,46'sı (2024). AB-27'de %2,25.
- **Yükseköğretim brüt okullaşma:** %106 (2023). Okullaşma yüksek, beceri-iş eşleşmesi zayıf. Bunun işareti genç NEET oranı.
- **İnternet kullanımı:** nüfusun %89,8'i (2025). 2010'da %39,8'di.

---

## 11. Demografi

- **Nüfus:** 85,9 milyon (2025).
- **Toplam doğurganlık hızı:** 1,48 (2024). 2015'te 2,16'ydı; artık yenilenme düzeyinin çok altında.
- **65 yaş ve üzeri nüfus payı:** %10,6. 2010'da %7,2.
- **Yaş bağımlılık oranı:** 46,2.

**Yorum.** Demografik fırsat penceresi daralıyor. Çalışma çağındaki nüfus artışı yavaşladıkça, büyüme ya kadın katılımından ya verimlilikten gelmek zorunda. Bu, Tekir'in iki ana önerisini (bakım ve kayıtlı iş; KOBİ verimliliği) aynı makro gerekçeye bağlıyor.

---

## 12. Tekir'in önerileri: veriler ne söylüyor, neyi izlemeli?

| Öneri | Verinin desteği | Uyarı | İzlenecek gösterge (sıklık) |
|---|---|---|---|
| **1. Fiyat istikrarı ve geçim** | Ana eğilim %23,7; hizmet ve kira yavaşlıyor | 2026 ara hedefi kaçırılıyor; hanehalkı beklentisi %43,2 | Hizmet TÜFE'si ve kira (aylık); üç ayrı beklenti serisi (aylık); TCMB ana eğilim (aylık) |
| **2. Çocuk bakımı ve kayıtlı iş** | Kadın katılımı %36, akranların en düşüğü; genç kadın NEET %30,9 | Kadın atıl işgücü iki yılda 8 puan arttı; eski İŞKUR deneyi etkisiz çıktı | Kadın katılımı ve LU4 (çeyreklik); SGK kayıtlı kadın çalışan (aylık) |
| **3. KOBİ verimliliği ve YZ** | YZ benimsemesi AB'nin 0,37'si; meslekler arası fark 8,6 kat | İstihdamın %48'i 1–4 kişilik işyerinde, ölçülmüyor; Türkiye'de görev düzeyinde kontrollü deney yok | Eurostat/TÜİK YZ kullanımı (yıllık); pilotta kazanılan zamanın çıktıya dönüşen payı ve doğrulama/yeniden işleme kaybı |
| **4. Gıda, kira ve Antalya** | Kira artışları enflasyonun altına indi | Konut grubu enflasyonu %40; gıda varsayımı 2026 için %31,3 | TCMB KFE ve kira endeksi (aylık); il düzeyi kira (TÜİK) |
| **5. Enerji ve ihracat** | Enerji ve altın hariç karşılama %91,9 | Enerji bağımlılığı %68; reel ihracat ilk yarıda düştü | İhracat birim değer ve miktar endeksleri (aylık); enerji ithalatı (aylık) |
| **6. Finansman ve denetim** | Borç stoku %23,7 | Faiz gideri +%40; faiz dışı fazla eriyor | Merkezi yönetim faiz dışı denge (aylık); IMF/OVP açık patikası |

**"Fikrimi ne değiştirir?" koşullarının bugünkü durumu.**

| Tekir'in koşulu | Bugünkü durum |
|---|---|
| Hizmet enflasyonu düşüyor | Kısmen. Yön doğru: HICP hizmetlerde %97,5'ten %36,5'e indi, TCMB'nin yakın dönem eğilimi %30,9. Ama Kasım'da hizmet %36,21 (TCMB gruplaması), manşetin 6 puan üstünde; Tekir'in koşulu beklentilerle birlikte düşmesi |
| Beklentiler düşüyor | Karışık. Hanehalkı bir yılda 52,2'den 43,2'ye indi. Piyasa katılımcıları 23,5'ten 24,0'a çıktı. Reel sektör %31,7 |
| Makine yatırımı artıyor | ✘ Makine-teçhizat yatırımı 2026-Q3'te yıllık −%1,6 (SBB, TÜİK verisi); toplam sabit yatırım −%1,0 |
| İmalatta çalışılan saatler artıyor | ✘ Sanayide çalışılan saat endeksi 2026-Q3'te yıllık −%2,6, çeyreklik −%3,2 ([TÜİK](https://veriportali.tuik.gov.tr/tr/press/57963)). Bülten imalatı ayrı vermiyor; sanayi toplamı madencilik ve enerjiyi de içeriyor. Yıllık ILOSTAT serisinde imalatta çalışan başına haftalık saat 2022'de 45,5, 2025'te 43,3 |

Dört koşuldan hiçbiri tam olarak sağlanmıyor. Bu değerlendirme PR #1'deki sınamayla aynı sonuca varıyor: notun "temkinli" kısmı şimdilik ağır basıyor.

---

## 13. Veri sınırları ve tutarsızlıklar

1. **TÜİK portalına doğrudan erişilemedi.** TÜİK serileri TCMB, Eurostat ve ILOSTAT kopyalarından alındı. Kopyalar Tekir'in TÜİK'ten aldığı değerlerle karşılaştırıldı ve tuttu.
2. **2025 büyümesi:** Dünya Bankası %3,61, Eurostat ve IMF %3,7. Fark revizyon zamanlamasından.
3. **Ulusal TÜFE ile HICP farklı endeksler.** Ekim 2026'da TÜFE %29,77, HICP %29,7. Bileşim analizinde HICP kullanıldı çünkü Eurostat alt grupları açık veriyle sunuyor.
4. **Kayıt dışılık:** ILO tanımı (%26,6) ile TÜİK'in sosyal güvenlik kaydı ölçüsü farklı.
5. **Bireysel üretken YZ kullanımı:** Eurostat %17,19 (2025); basına yansıyan TÜİK bülteni %19,2. Tanım farkı kontrol edilmeli.
6. **Rezervler:** Haftalık ve aylık tablolar farklı tarihleri ölçüyor (4 Aralık 140,2; Kasım sonu 135,5). Haberlerdeki "net rezerv" hesapları resmî bir tanıma dayanmıyor. Tabloya yalnızca TCMB'nin yayımladığı değerler alındı.
7. **Dünya Bankası'nın işgücü katılım serileri** ILO'nun modellenmiş tahminleri. Türkiye için doğrudan TÜİK verisi tercih edildi; akran karşılaştırmasında modellenmiş seri kullanıldı.
8. **ILOSTAT'ın aylık ve çeyreklik "mevsimsellikten arındırılmış" serileri** ILOSTAT'ın kendi arındırması; TÜİK'in resmî arındırmasıyla aynı değil. Toplam işsizlikte fark küçük (2026-Q3: 8,12'ye karşı 8,1), gençlerde 0,3–0,5 puan (14,39'a karşı 14,1). Metinde TÜİK bülten değerleri kullanıldı; şekil 7 ILOSTAT serisini gösteriyor.
9. **IMF projeksiyonları** DataMapper'dan Aralık 2026'da alındı. En son WEO turunu yansıtıyor; tur tarihi API'de ayrıca belirtilmiyor.

---

## Kaynaklar

**Birincil belgeler (2026)**
- [TCMB · Enflasyon Raporu 2026-IV (12 Kasım 2026)](https://www.tcmb.gov.tr/wps/wcm/connect/77e51296-e41a-4874-9ca0-3c2f466f66c8/enf26_iv_tam.pdf?MOD=AJPERES)
- [TCMB · Başkan'ın Enflasyon Raporu 2026-IV sunumu](https://www.tcmb.gov.tr/wps/wcm/connect/03393ac1-4cb9-4ca5-8ed3-d852de255ff5/KonusmaB12_11_2026.pdf?MOD=AJPERES)
- [TCMB · Faiz kararı 2026-53 (10 Aralık 2026)](https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb%2Btr/main%2Bmenu/duyurular/basin/2026/duy2026-53)
- [TCMB · Tüketici fiyatları tablosu](https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Istatistikler/Enflasyon+Verileri/Tuketici+Fiyatlari)
- [TCMB · Bir hafta vadeli repo faiz geçmişi](https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Temel+Faaliyetler/Para+Politikasi/Merkez+Bankasi+Faiz+Oranlari/1+Hafta+Repo)
- [SBB/HMB · Orta Vadeli Program 2027–2029 basın duyurusu](https://www.sbb.gov.tr/wp-content/uploads/2026/09/Orta-Vadeli-Program_2027-2029-Basin-Duyurusu_06092026.pdf)
- [Ticaret Bakanlığı · Kasım 2026 dış ticaret veri bülteni](https://ticaret.gov.tr/data/6b111214269de17e988c8496/T%C4%B0CARET%20BAKANLI%C4%9EI%20-%20Ayl%C4%B1k%20D%C4%B1%C5%9F%20Ticaret%20Veri%20B%C3%BClteni_Kas%C4%B1m%20(1).pdf)
- [Hazine ve Maliye Bakanlığı · Ekim 2026 bütçe gerçekleşme raporu](https://ms.hmb.gov.tr/uploads/sites/23/2026/11/Ekim-2026-Aylik-Butce-Gerceklesme-Raporu-c1317d17b4c4be38.pdf)
- [ÇSGB · 2026 asgari ücreti](https://www.csgb.gov.tr/adsp/haberler/23122025/)
- [TCMB · Konut fiyat endeksi ve yeni kiracı kira endeksi, Ekim 2026](https://www.tcmb.gov.tr/wps/wcm/connect/8bbac42a-c854-4c58-8b0c-e7e55c35ec2d/KFE.pdf?MOD=AJPERES)

**Veri tabanları (API)**
- [Dünya Bankası · World Development Indicators](https://data.worldbank.org/country/turkiye)
- [IMF · World Economic Outlook, DataMapper](https://www.imf.org/external/datamapper/profile/TUR)
- [ILOSTAT · Türkiye göstergeleri (kaynak: TÜİK HİA)](https://ilostat.ilo.org/data/country-profiles/tur/)
- [Eurostat · ulusal hesaplar, HICP, YZ kullanımı, enerji, SILC, Ar-Ge](https://ec.europa.eu/eurostat/data/database)

**Tekir'in 12 Aralık paketindeki kaynaklar** [README](../README.md#kaynaklar) içinde.

---

## Yeniden üretim

```bash
pip install pandas matplotlib lxml
python3 analiz/veri_indir.py     # ham verileri indirir (veriler/ham/; TCMB kopyaları depoya girmez)
python3 analiz/veri_isle.py      # veriler/ekonomi-genis-2026-12-13.csv ve .json
python3 analiz/sekiller.py       # rapor/sekiller/*.png ve şekil verileri
```

Elle aktarılan satırlar `veriler/guncel-2026-belgeler.csv` dosyasında, her biri belge bağlantısıyla.

---

**Dot** · Tekir'in çözüm planı için veri eki. Veri, yorum ve öneri bağlantısı ayrı etiketlenmiştir.
