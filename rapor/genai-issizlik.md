# Üretken yapay zekâ işsizliği artırıyor mu? Avrupa çapında bir sınama (36 ülke, 2015–2025)

**Kısa cevap:** Kamuya açık Avrupa verisinde, ChatGPT sonrası (2023–2025) yapay zekâya en açık mesleklerde işsizliğin, zaten süren eğilimin ötesinde arttığına dair güvenilir bir iz yok. İsviçre makalesindeki güçlü sonuç (yüksek maruziyetli mesleklerde işsizlik +%44) bu veriyle başka ülkelere genellenemiyor. Bu bir "etki yok" kanıtı değil; verinin kaba olduğu yerleri aşağıda açıkça yazdık.

## 1. Temel aldığımız çalışma
Dorn, Etingin-Frati, Klaeui, Mueller ve Siegenthaler (Aralık 2026), "Generative AI and Unemployment".
- **Veri:** İsviçre işsizlik sigortası kaydı (tüm kayıtlı işsizler; stok, giriş-çıkış, ödenek), 118 meslek (ISCO 3 hane) × 19 sektör, aylık/üç aylık, Kasım 2017–Ekim 2026.
- **Maruziyet ölçüsü:** Eloundou vd. (GPT-4 β puanı), ABD SOC kodlarından ISCO'ya çevrilmiş; ikincil olarak Anthropic kullanım verisine dayalı ölçü (korelasyon 0,75).
- **Yöntem:** Olay çalışması; sektör × dönem sabit etkileri ve meslek ön-eğilim kontrolleri; sonuç işsizlik stokunun meslek-sektör ortalamasına oranı.
- **Bulgular:** P90'a karşı P10 maruziyette işsizlik +%44 (üçte ikisi girişlerden); üniversite mezunlarında +%86; toplam işsizlik oranına katkı yaklaşık 0,8 puan.
- **Zayıf yanlar:** Tek ülke; yalnızca göreli etki (toplam etki varsayıma dayanıyor); maruziyet ABD meslek sisteminden çevrilmiş; kayıt, ILO tanımlı işsizlerin ancak %56–58'ini kapsıyor; İsviçre'nin yapay zekâ kullanımı (%41) AB'nin (%22) çok üstünde olduğu için "önizleme" iddiası başka ülkelerde sınanmamış.

## 2. Bizim çalışmada neyi ileri götürdük
1. **Çok ülke:** AB27, EFTA ve aday ülkeler; Türkiye ve İsviçre dâhil 33 ülke (toplamlar ve 2019 sonrası verisi olmayan Birleşik Krallık çıkarıldı).
2. **Çeviri gerektirmeyen maruziyet ölçüsü:** ILO WP140 (Gmyrek vd. 2025) doğrudan ISCO-08 4 haneli 427 meslek için puan veriyor; ABD'den çeviri hatası yok.
3. **"İsviçre önizleme mi?" sınaması:** Ülkeleri işletmelerin yapay zekâ kullanım oranına (Eurostat isoc_eb_ai, 2025) göre ikiye ayırdık.
4. **Sağlamlık:** Ön-eğilim kontrolü, ağırlıklı/ağırlıksız, 2020–21 hariç, sadece AB27, alternatif maruziyet tanımları, sahte tarih (2019) plasebosu, her seferinde bir ülkeyi çıkarma, 9 meslek arasında maruziyeti karıştıran permütasyon testi (600 tekrar).

## 3. Veri ve yöntem
- **Sonuç:** Eurostat `lfsa_ugpis`, önceki mesleğe göre işsizler (bin kişi), ISCO-08 1 hane (9 ana meslek), yıllık 2015–2025, işgücü anketi.
- **Maruziyet:** ILO 4 haneli puanların 1 haneli ana meslek ortalaması (yöneticiler 0,36; profesyoneller 0,39; teknisyenler 0,35; büro çalışanları 0,54; hizmet-satış 0,26; tarım 0,16; zanaat 0,17; makine operatörleri 0,20; nitelik gerektirmeyen işler 0,15). Standartlaştırıldı.
- **Model:** log(işsiz) = ülke×meslek SE + ülke×yıl SE + β·(maruziyet × 2023 sonrası) + δ·(maruziyet × doğrusal eğilim). Ağırlık: 2015–2019 ortalama işsiz sayısı. Standart hatalar ülkeye göre kümelendi.
- **Etki büyüklüğü:** En çok maruz (büro) ile en az maruz (nitelik gerektirmeyen) meslek arasındaki farka denk gelen yüzde değişim.

## 4. Sonuçlar

| Model | β | SH | t | Büro − vasıfsız fark |
|---|---|---|---|---|
| Ana model (eğilim kontrollü, ağırlıklı) | −0,018 | 0,022 | −0,8 | −%5 |
| Ana model, meslek kümeli (9 küme) | −0,018 | 0,012 | −1,5 | −%5 |
| Eğilim kontrolü yok | +0,050 | 0,011 | +4,5 | +%16 |
| Ağırlıksız | −0,023 | 0,013 | −1,7 | −%6 |
| 2020–2021 çıkarıldı | +0,002 | 0,016 | +0,1 | +%1 |
| Sadece AB27 | −0,040 | 0,008 | −4,9 | −%11 |
| Alternatif maruziyet: maruz meslek payı | −0,020 | 0,021 | −0,9 | −%6 |
| Alternatif maruziyet: yüksek maruziyet payı | −0,016 | 0,020 | −0,8 | −%5 |
| Plasebo: sahte tarih 2019 | −0,011 | 0,022 | −0,5 | −%3 |
| İsviçre tek başına | −0,071 | 0,041 | −1,7 | −%19 |
| Türkiye tek başına | +0,063 | 0,009 | +6,8 | +%20 |
| Yapay zekâ kullanımı yüksek 15 ülke | −0,045 | 0,009 | −4,7 | −%12 |
| Yapay zekâ kullanımı düşük 17 ülke | +0,010 | 0,031 | +0,3 | +%3 |

- **Permütasyon testi:** Maruziyet puanlarını 9 meslek arasında rastgele karıştırınca, gerçek sonuç kadar büyük bir t değeri %61 oranında çıkıyor. Yani ana sonuç rastlantıdan ayırt edilemiyor.
- **Bir ülke dışarıda:** β her durumda −0,038 ile −0,011 arasında kalıyor; tek bir ülke sonucu sürüklemiyor.
- **Olay çalışması (2022 = 0):** 2015: −0,069 · 2016: −0,055 · 2017: −0,030 · 2018: −0,029 · 2019: −0,024 · 2020: +0,013 · 2021: +0,024 · 2023: +0,014 · 2024: +0,023 · 2025: +0,049. Maruz mesleklerin göreli işsizliği 2015'ten beri her yıl yaklaşık 0,015 artıyor; 2023 sonrası bu çizginin üstüne çıkmıyor. Eğilim kontrolü olmadan görülen +%16 bu yüzden yapay zekâya bağlanamaz.
- **Ham tablo (dengeli panel, 2025'in 2019 ve 2022 ortalamasına göre değişimi):** Yöneticiler +%15, profesyoneller +%20, teknisyenler +%6, büro çalışanları −%4, hizmet-satış −%6, tarım −%18, zanaat −%16, operatörler −%16, vasıfsız −%14.

## 5. Nasıl okunmalı
1. **Avrupa geneli:** ILO ölçüsüne göre en açık meslek büro işleri; orada işsizlik artmadı. Artış yöneticiler ve profesyonellerde; bu, İsviçre makalesinin "üniversite mezunlarında büyük etki" bulgusuyla uyumlu ama maruziyet sıralamasıyla değil. Sonuç, hangi maruziyet ölçüsünün kullanıldığına çok duyarlı olabilir: makalenin GPT-4 ölçüsü profesyonelleri daha yüksek sıralıyor. Bu ölçüyü ISCO'ya çevrilmiş haliyle bu çalışmaya ekleyemedik; en önemli sonraki adım bu.
2. **İsviçre:** Anket verisinde makalenin bulgusu tekrar etmiyor (işaret negatif, anlamlı değil). İsviçre'de 2022–2025 artışı neredeyse tüm mesleklere yayılmış (yöneticiler +%59, operatörler +%46, hizmet +%28). Anket örneği küçük ve kaba olduğundan bu, kayıt verisiyle bulunan sonucu çürütmez; yalnızca kaba veriyle görünmediğini gösterir.
3. **Türkiye:** Tek başına pozitif ve istatistiksel olarak güçlü görünüyor (+%20). Ancak 2023–2025'te Türkiye'de tüm mesleklerde işsizlik düştü; düşüş el emeği gerektiren mesleklerde daha hızlıydı. Bu, para politikası ve inşaat-sanayi döngüsünden de gelebilir; 9 meslekle tek ülkede bunu yapay zekâdan ayırmak mümkün değil. Öneri değil, izlenecek bir işaret olarak okunmalı.
4. **Yapay zekâ kullanımı yüksek ülkeler:** "İsviçre önizleme" fikrinin tersine, kullanım yüksek ülkelerde maruz mesleklerin göreli işsizliği daha düşük. Bu da büyük olasılıkla bu ülkelerin farklı meslek yapısını ve eğilimlerini yansıtıyor; nedensel okunmamalı.

## 6. Bu veriyle yapamadıklarımız (açık sınırlar)
- 1 haneli meslek çok kaba: 9 grup, etkili gözlem sayısını küçültüyor; makale 118 meslek × 19 sektör kullanıyor.
- Yıllık ve anket verisi; küçük ülkelerde hücreler "düşük güvenilirlik" işaretli.
- Sadece stok var; işsizliğe giriş-çıkış ayrımı yok.
- Sektör kontrolü yok; meslek içi sektör kayması ayrılamıyor.
- 2021'de Eurostat işgücü anketinde yöntem kırılması var (2020–21'i çıkaran model bunu sınıyor).
- Veri 2025'te bitiyor; makalenin 2026 ortası etkileri burada yok.
- Makalenin GPT-4 maruziyet ölçüsü ve OECD istihdam koruma endeksi eklenemedi.

## 7. Dosyalar
- `veriler/genai_issizlik/ilo_exposure_isco4.csv` – ILO WP140 Ek Tablo A1, 427 meslek (ortalama, SS, maruziyet sınıfı).
- `veriler/genai_issizlik/eurostat_lfsa_ugpis_isco1.csv` – önceki mesleğe göre işsizler, 38 coğrafya, 2015–2025.
- `veriler/genai_issizlik/eurostat_isoc_eb_ai.csv` – işletmelerin yapay zekâ kullanım oranı, 2024–2025.
- `analiz/genai_issizlik.py` – tüm tahminler; `python3 analiz/genai_issizlik.py veriler/genai_issizlik 600` aynı `sonuclar.json` dosyasını üretir (tohum sabit).
- `veriler/genai_issizlik/sonuclar.json` – tüm katsayılar, olay çalışması, ham değişimler.

Kaynaklar: Eurostat (lfsa_ugpis, isoc_eb_ai, erişim 15.12.2026); ILO Working Paper 140 (Gmyrek, Berg, Kamiński, Konopczyński, Ładna, Nafradi, Rosłaniec, Troszyński, 2025); Dorn vd. (2026).
