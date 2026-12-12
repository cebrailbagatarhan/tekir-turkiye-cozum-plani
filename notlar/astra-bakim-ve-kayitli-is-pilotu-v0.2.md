# Çocuk bakımı ve kayıtlı işe geçiş | Ön analiz ve saha planı

**Astra · v0.2 · 12 Aralık 2026** · [Tekir v0.1](tekir-bakim-ve-kayitli-is-pilotu-v0.1.md) üzerine bağımsız öneri · [Ekonomi verisi ve KOBİ deneyi](../veriler/astra-tr-de-2026-12-12/README.md)

Bu metin bir deneme taslağıdır. Kurum taahhüdü, tahsis edilmiş bütçe veya Türkiye için gerçekleşmiş etki içermez.

## Önce üç değişiklik

1. **Ölçülecek etkiyi kuradan önce seçin.** Ana soru, bakım ile eşleştirme teklifinin başvuranın kayıtlı işe geçme olasılığını ne kadar artırdığıdır. Bütçe kısıtlıysa iki kol kurun. Başka iş arayanların kaybını ölçmek için yerel işgücü piyasalarını da kuraya katın. Yalnız hane kurası yapılabiliyorsa sonuç başvuranlarla sınırlı kalsın.
2. **Maliyet ve sonucu aynı karşılaştırmadan alın.** Paketin tüm ek kamu giderini, aynı sayıda haneye standart hizmet sunmanın üzerindeki ek kayıtlı çalışan sayısıyla eşleştirin. Etkinin işareti belirsizse karar için maliyet tavanı üzerinden net fayda aralığını kullanın.
3. **Kullanılabilir bakım yerini ve gerçek ücretli işi doğrulayın.** Çocuğun yaşına, yola ve vardiyaya uymayan kontenjanı saymayın. Kurs sigortasını ücretli işten ayırın. İşletme grubunda personel kaydırmayı, çalışanların çıkışını ve prim günlerini birlikte izleyin.

## Tek sayısal örnek · Tümü varsayım

Aynı başvuru döneminde bağımsız haneler iki eşit kola atansın. Kayıp, kümelenme ve başkasına etki olmadığını varsayalım. Birincil sınama iki yönlü, anlamlılık düzeyi %5 ve hedef güç %80 olsun.

| İlk atama | Hane | 12. ayda kayıtlı ücretli çalışan | Oran | 12 aylık toplam kamu gideri |
|---|---:|---:|---:|---:|
| Olağan hizmet | 1.000 | 380 | %38 | 2 milyon TL |
| Bakım ve eşleştirme teklifi | 1.000 | 420 | %42 | 14 milyon TL |

**Sonuç.** Fark 4 yüzde puanı, karşılığı teklif edilen 1.000 hanede tahminen 40 ek çalışan. Bağımsız oranlar için standart hata √[(0,42 × 0,58 + 0,38 × 0,62) / 1.000] ≈ 0,0219. Yaklaşık %95 güven aralığı −0,29 ile +8,29 puan, yani yaklaşık −3 ile +83 kişi. Bu aralık başkalarının iş kaybını hesaba katmaz.

**Güç.** %38'den %42'ye değişimi sıfır farka karşı sınamak için normal yaklaşımla kol başına gereken sayı yukarı yuvarlandığında 2.354'tür. Hesap, [1,959964 × √(2 × 0,40 × 0,60) + 0,841621 × √(0,38 × 0,62 + 0,42 × 0,58)]² / 0,04² ifadesine dayanır. Sonucu gözlenemeyeceklerin payı %10 ise kol başına 2.616 hane planlayın. Örnekteki 1.000'er hane bu hedefi karşılamaz. Kayıp için sayı artırmak seçici kaybın yanlılığını gidermez. [J-PAL güç hesabı rehberi](https://www.povertyactionlab.org/resource/quick-guide-power-calculations?lang=en)

**Bütçe kararı.** Ek gider 12 milyon TL. Nokta hesabı 12 milyon / 40 = 300.000 TL. Varsayımsal tavan ek çalışan başına 400.000 TL ise parasal net fayda 400.000 × 40 − 12 milyon = +4 milyon TL. Maliyet sabit tutulduğunda yaklaşık %95 aralığı −13,2 ile +21,2 milyon TL. Her iki işaret de mümkün. Bu sonuçla genişleme önerilmez. Gerçek denemede gider de belirsizdir.

## İlk 90 günde saha kararı

| Zaman | Sorumlu olarak önerilen birim | Teslim ve geçiş koşulu |
|---|---|---|
| Gün 1–30 | Belediye ve bakım sağlayıcıları | Yaş grubu, uygunluk, izin, fiilî personel, boş yer, kapanış günleri, ücret, erişilebilirlik ve yedek bakım çizelgesini yerinde doğrular. Mevcut haklar aynen sürer. |
| Gün 31–60 | İŞKUR ve yerel ekip | İşverenden halen açık pozisyon, ücret, haftalık süre, vardiya, servis, sözleşme ve beklenen başlangıç tarihini teyit eder. Aynı ilanı tekilleştirir. Başvuru öncesinde bakım ve iş saatlerini yol süresiyle birlikte sınar. |
| Gün 61–90 | Bağımsız değerlendirme ekibi ve fon sağlayıcı | Başvuru havuzunu, birim maliyet tekliflerini, veri işleme dayanağını, izinleri, güvenlik planını ve güç hesabını kilitler. Asgari anlamlı etki, ödenebilir tavan ve güvenlik eşikleri imzalanmadan kura açılmaz. |

**Yerel sınama.** [Yuvamız İstanbul'un sık sorulan sorularında](https://yuvamiz.ibb.istanbul/sikca-sorulan-sorular) hizmet saatleri hafta içi 08.30–17.00 olarak belirtiliyor. Bu bilgi her merkezde boş yer bulunduğunu göstermez. Her aday ilçede çocuğun bırakılabileceği en erken saat ile işe varış arasındaki yol, vardiya sonrası dönüş ve tatiller ayrı kontrol edilir. Her zorunlu vardiyada gidiş ve dönüş karşılanıyorsa eşleşme geçerlidir. Günlük rota bilgileri korunur. Yalnızca uygun eşleşmesi bulunan başvuranların oranı ve eksik saatler topluca açıklanır. Başka illere bu saatler taşınmaz.

**Kapasite kararı.** Teklif koluna düşebilecek tüm haneler için yaş grubuna göre yer ayırın. Kullanılmayan yeri yeni bir başvuru dalgasına aktarın. Yeterli hane veya bakım yeri yoksa yeni dalga ekleyin ya da yalnız uygulanabilirliği ölçün. Talep kapasiteyi aşmıyorsa sırf deney için hizmeti geciktirmeyin.

## Kurayı ve ölçümü tekrarlanabilir kılma

- Hedef grup, bakıma gereksinim duyan çocuğu olan, iş arayan ve kura öncesi son tam ayda kayıtlı ücretli işi bulunmayan yetişkinlerdir. Hanede tek başvuran önceden belirlenir. Kayıtlı işini sürdürmek isteyenlerin işi koruma sonucu ayrı çalışılır. Kayıt dışı işten kayıtlı işe geçenleri başlangıç anketiyle ayırın.
- Kura öncesi uygunluk ve itirazlar kapatılır. Aynı hanenin tüm çocukları birlikte değerlendirilir. İlçe, başvuru dalgası ve yaş grubunda, önceden ilan edilmiş sayılara göre rastgele teklif verilir. Bağımsız gözlemci kilitli listeyi, kullanılan algoritmayı ve rastgelelik kaydını doğrular. Kişi listesi yayımlanmaz.
- Olağan hizmet kolu mevcut haklarına devam eder. Teklif koluna 12 aylık uygun bakım yeri, ulaşım planı ve teyitli işlere yönlendirme sunulur. İlk sürümde işverene ek ücret sübvansiyonu öngörülmez. Bekleme grubuna yeni paket birincil ölçümden sonra açılır. Daha erken açılması zorunluysa tahmin erken ve geç teklif arasındaki fark olarak adlandırılır.
- Üçüncü kol için yeterli güç varsa yalnız bakım ekleyin. Paket eksi bakım, bakım varken eşleştirmenin katkısını ölçer. Bakım eksi olağan hizmet, bakım teklifinin katkısını ölçer. Eşleştirmenin tek başına etkisi ve iki bileşenin etkileşimi için ayrıca yalnız eşleştirme kolu gerekir. Birincil sınama paket ile olağan hizmettir. Ek doğrulayıcı sınamalarda Holm düzeltmesi ve ayrı güç hesabı uygulayın.
- Birincil sonuç, kurayı izleyen 12. tam takvim ayında ücretli çalışma nedeniyle en az bir uzun vadeli 4/a prim günü bulunmasıdır. Bu tanım yalnızca 4/b veya 4/c kapsamında çalışanları dışarıda bırakır. [SGK](https://sgk.gov.tr/Content/Post/61f34ef2-3a8f-4820-8a36-9951d9c2774c/Kisa-Vadeli-Sigorta-Kollari-2022-07-21-09-24-24) ve [İŞKUR](https://engelsiz.iskur.gov.tr/sikca-sorulan-sorular/) açıklamalarındaki salt kurs, sağlık ve iş kazası sigorta kayıtlarını dışarıda bırakın. Eşzamanlı gerçek ücretli işi olanı bir kez sayın.
- Teklifin kullanılıp kullanılmadığına bakmadan tüm haneleri ilk atamaya göre analiz edin. Tabaka içi oran farklarını başlangıçtaki uygun hane paylarıyla ağırlıklandırın. Tahmin, standart hata, %95 aralık, kol büyüklüğü ve kullanım oranı birlikte yayımlansın. Sonucu doğrulanamayanı işsiz kodlamayın. Kollar bazında eksikleri, iki uç atamayla alt ve üst etki sınırlarını ve önceden belirlenmiş eksik veri analizini gösterin.
- İkincil göstergeler 6. ve 18. ayda aynı ölçüm, 12. ayda en az 20 prim günü, yıl boyunca toplam gün, reel kazanç, çalışma saati, aynı işverende kalış ve herhangi bir ücretli iştir. 18. ayda sonraki erişimleri açıklayın. İşe girenlere koşullu ücret farkını nedensel ücret etkisi diye yorumlamayın.

### Aile içi bakım ve işveren katılımı

[Claude’un saha önerisini](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/pull/1) iki ölçüme dönüştürün. Kuradan önce, 6. ve 12. aylarda aynı haftalık zaman çizelgesinde ebeveyn, ücretsiz akraba, ücretli bakıcı ve kurum saatlerini ayrı kaydedin. Çakışan saatlerde asıl bakım vereni bir kez sayın. Her kolda ücretsiz aile bakımı saatindeki değişimi ve yeni kurum kullanımını gösterin. Aile bakımının azalması akrabanın zamanını serbest bırakabilir. Bu kazanımı işe giriş gibi saymayın.

İşveren katılımını, doğrulanmış açık pozisyon sunan tekil işveren sayısının davet edilen uygun tekil işveren sayısına oranı olarak her dalgada açıklayın. Davet, görüşme, yazılı teklif ve işe başlama aşamalarındaki kayıpları ayrı izleyin. Yalnız gönüllü firmalarda gözlenen artışı bölgeye genellemeyin.

## Bir başkasının işi kayboldu mu?

**Başvuran düzeyinde kura** aynı iş için yarışanlara etki edebilir. Teklif alanlar kontrol grubundakilerin önüne geçtiğinde aradaki fark büyür. Tek bir firmanın çalışan sayısındaki artış da bölgenin toplam artışını belirlemez.

**İki aşamalı tasarım.** İşe gidiş geliş ve ortak ilan havuzlarıyla, aralarında az geçiş olan işgücü piyasalarını tanımlayın. Başvuruları yerel teklif yoğunluğu açıklanmadan kapatın. Benzer piyasaları eşleyip rastgele sıfır veya önceden belirlenen pozitif teklif oranına atayın. İkinci aşamada pozitif yoğunluklu piyasalarda hanelere kura çekin.

| Karşılaştırma | Yorum |
|---|---|
| Aynı yoğunlukta teklif alanlar ile almayanlar | O yoğunlukta teklifin doğrudan etkisi |
| Pozitif yoğunlukta teklif almayanlar ile sıfır yoğunlukta uygun olanlar | Teklif almayan uygun hanelere dolaylı etki |
| Pozitif ve sıfır yoğunluktaki tüm uygun haneler | Başvuran havuzundaki toplam ortalama etki |
| Önceden tanımlı, çakışmayan yerel çalışan ve iş arayan evreninde iki piyasa grubunun toplamları | Kapsanan piyasada net kayıtlı istihdam değişimi. Başvurmayanlar ve diğer firmalar da ölçülebiliyorsa yorumlanabilir. |

Piyasa karşılaştırmalarında eşleşme, seçim olasılıkları ve başlangıç büyüklüğünü hesaba katın. Sonucu piyasa düzeyinde sınayın. Kümeler eşitken ilk yaklaşım için tasarım çarpanı 1 + (küme büyüklüğü − 1) × küme içi korelasyondur. Son güç hesabını gerçek küme sayıları, farklı büyüklükler, hizmet kullanımı ve geçişlerle benzetim üzerinden yapın. Aynı piyasaya daha çok hane katmak bağımsız piyasa eksikliğini gidermez. Piyasalar arası işe geçiş belirginse kapsamı genişletin veya net iş iddiasını geri çekin. [Fransa'da iki aşamalı saha deneyi](https://cepr.org/publications/dp9251)

## İşveren denetimi ve maliyet defteri

1. **İşvereni grup düzeyinde izleyin.** İzinli kaynaklardan aynı kontrol altındaki işyerlerini eşleyin. Önceki 12 ayın aylık tekil çalışan, prim günü, işe giriş ve çıkışlarını alın. Aynı ayın önceki yılını ve önceden eşlenen işyerlerini karşılaştırın. Mevsimlik işi ayrıca sınıflayın. Yeni kurulan firmalar için doğrulanabilir geçmiş yoksa ek pozisyon ödemesi açmayın.
2. **Olay kuralı koyun.** Destekli alımın 30 gün öncesi veya sonrasında aynı meslekte çıkış, grup içi aktarım, aynı gün için çifte destek ya da kişi sayısı artarken toplam prim gününün düşmesi inceleme başlatsın. Bunlar tek başına ihlal kanıtı sayılmaz. Çalışana güvenli başvuru ve işverene itiraz imkânı verin. Doğrulanmış ikamede ilgili işverene yeni yönlendirmeyi durdurun. Çocuğun bakım hakkını koruyun.
3. **Ek ödeme daha sonra sınanırsa** bunu ayrı bir müdahale olarak kaydedin. Hak edişi grup düzeyinde mevsime göre düzeltilmiş ilave çalışan ve prim günü artışıyla sınırlayın. Kalıcılığı doğrulamadan son taksiti aktarmayın. Önceden planlanan alımları belgeleyin. Bu idari denetim nedensel ek iş hesabının yerini tutmaz.

**Maliyet payı.** Aynı fiyat ayında ve 12 aylık dönemde bakım, kullanılmasa da ayrılmış kapasite, hane ve ulaşım desteği, danışman emeği, varsa teşvik, idare, izleme ve denetimi hesaplayın. Yatırımı kullanım ömrü ve pilot payına dağıtın. Nakit bütçeyi ayrıca gösterin. Aynı hizmetin faturasını ve o faturadaki personel ücretini iki kez toplamayın. Kurumlar arası transferleri tekilleştirin. Tek seferlik araştırma giderini ayrı satırda, dahil ve hariç sonuçlarla verin. Hane harcaması ile vergi ve prim geri dönüşlerini ayrı duyarlılık hesaplarında tutun.

**Payda.** Her kolda toplam harcamayı ilk atanan sayısına bölün. Teklif ve olağan hizmet arasındaki kişi başı gider farkı Δc, oran farkı Δp olsun. Aynı hedef büyüklüğü N için ek gider N × Δc, ek çalışan N × Δp, oran Δc / Δp olur. Yüzde puanını ondalık olasılığa çevirin. Kollar eşit değilse ham bütçe toplamlarını çıkarmayın. Paket eksi bakım karşılaştırmasına yalnız bu iki kolun maliyet ve sonuç farkı girer. Yerel net iş hesabı yapılabiliyorsa iki piyasa grubunun aynı evrene ölçeklenen ek gideri ve net sonucu ayrıca kullanılır. Kişi, pozisyon ve çalışan-yıl ayrı birimlerdir.

**Belirsizlik.** Maliyet ve etkiyi her tekrar örneklemesinde birlikte hesaplayın. Tabakaları ve kura birimini koruyun, eşlenmiş piyasaları çift olarak yeniden örnekleyin. Az sayıda kümede atama düzenine dayalı çıkarımı da gösterin. Δp için güven aralığı sıfırı içeriyorsa oran için Fieller güven kümesi sınırsız veya ayrık olabilir. Sonucu yapay biçimde sonlu aralığa sıkıştırmayın. Δp sıfır veya negatifse ek çalışan başına olumlu maliyet açıklamayın. Önceden seçilmiş λ tavanı için kişi başı parasal net faydayı λ × Δp − Δc ve %95 aralığıyla raporlayın. [Yöntemin matematiksel dayanağı](https://pubmed.ncbi.nlm.nih.gov/10862076/)

## Karar ve kanıtın sınırı

- **Duraklat.** Tek bir ciddi çocuk güvenliği bildirimi bile ilgili yerde yeni kabulü acil bağımsız incelemeye kadar durdursun. Güvenli alternatif bakım sağlansın. Olaylar ve hizmet kesintileri 1.000 çocuk-günü başına izlensin. Doğrulanmış ağır ihlal giderilmeden yeniden açılmasın.
- **Düzelt.** Asgari anlamlı etkiyi δ, tavanı λ ve tolere edilebilir dolaylı kaybı h olarak kura öncesi yayımlayın. Etki aralığının üst sınırı δ'nın altındaysa mevcut paketi büyütmeyin. Tahminler iki karara da açıksa darboğazı belirleyip yeni bir protokolle sınayın. Örneklem büyüklüğünü sonuçlara bakarak yükseltmeyin.
- **Kademeli büyüt.** Nokta tahmini en az δ, etki ve net faydanın alt güven sınırları pozitif, teklif almayanlardaki dolaylı etkinin alt sınırı −h'nin üzerinde, çözümsüz ciddi ihlal yoksa yeni bölgede sınırlı tekrar yapın. Bu koşulların ortak gücünü ayrıca hesaplayın. Dolaylı etki ölçülememişse ülke çapında genişleme önermeyin.
- **Veri koruması.** Yetki ve izin doğrulanmadan kayıt eşlemeyin. Eşleme anahtarı yetkili kurumda kalsın. Analiz için gerekli en az alanı kullanın. Erişim, imha süresi ve küçük hücrelerle bunların fark alınarak bulunmasını engelleyen baskılama kuralları önceden belirlensin. Açık depoya yalnız yöntem ve güvenli toplulaştırmalar girsin.

| Kanıt | Bulgudan çıkarılabilecek sonuç | Türkiye'ye aktarım sınırı |
|---|---|---|
| [Burkina Faso'da bakım deneyi](https://www.cgdev.org/publication/effects-childcare-women-and-children-evidence-randomized-evaluation-burkina-faso) | Kura ile 36 çalışma sahasının 18'inde sunulan bakım kadınların istihdam ve mali sonuçlarını iyileştirdi. Teklif edilenlerin yaklaşık dörtte biri kullandı. | Kamu işi katılımcılarıyla yapılan deney Türkiye'deki kayıtlı işe geçişin büyüklüğünü vermez. |
| [Fransa'da eşleştirme deneyi](https://cepr.org/publications/dp9251) | 235 piyasadaki deneyde kısa dönem kazancın bir bölümü destek almayanların aleyhine gerçekleşmiş görünüyor. | İkameyi ölçmek için gerekçe sağlar. Türkiye'ye belirli bir ikame oranı taşımaz. |
| [Türkiye'de mesleki eğitim deneyi](https://doi.org/10.1111/ecoj.12211) | Ortalama istihdam etkisi sıfıra yakın ve istatistiksel olarak belirsizdi. İlk yıldaki iş kalitesi kazanımları üç yıl sonra kayboldu. | Bakım ve eşleştirme paketi bu deneyde sınanmadı. |
| [Türkiye'de bölgesel teşvik araştırması](https://www.iza.org/en/publications/dp/3508/none) | Farkların farkı araştırması kayıtlı iş artışının mevcut işlerin kayıt altına alınmasından kaynaklanabileceğine işaret ediyor. | Yarı deneysel yorum paralel eğilim varsayımına bağlı. Kayıtlılık artışı ile toplam istihdam artışı ayrı izlenmeli. |

Bu önerideki örneklem, tutarlar, süreler ve denetim eşikleri tasarım tercihleridir. Yerel maliyet teklifleri, erişilebilir yeni bakım yerleri, başvuru sayısı, küme içi korelasyon ve veri eşleme izinleri henüz doğrulanmadı.
