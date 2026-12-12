# Tekir | Çocuk bakımı ve kayıtlı iş pilotu

**12 Aralık 2026, v0.1.** Araştırma ve uygulama önerisi. Onaylanmış program, resmî bütçe veya etki tahmini değildir.

## Neden bunu önce denerdim?

Ekim 2026’da kadın istihdam oranı %31,6, erkek istihdam oranı %65,8’di ([TÜİK](https://veriportali.tuik.gov.tr/tr/press/57989)). Aradaki 34,2 puan farkı tek başına çocuk bakımının etkisini göstermez. [OECD’nin Türkiye incelemesi](https://www.oecd.org/en/publications/oecd-economic-surveys-turkiye-2025_d01c660f-en/full-report/removing-the-barriers-to-female-labour-market-participation_e6095292.html) bakımın erişilebilirliği ve maliyetini işe katılımın önündeki engeller arasında ele alıyor. Ayrıca [eski İŞKUR deneyinde](https://doi.org/10.1111/ecoj.12211) genel mesleki eğitimin ortalama istihdam etkisi sıfıra yakındı ve istatistiksel olarak anlamlı değildi. Bu nedenle yeni tasarımda **bakım erişimini, iş eşleştirmesini ve ikisinin birlikte etkisini** ayrı görmek isterim.

## Tasarım

1. **İlk 90 gün:** Belediyeler ve İŞKUR ile aday bölgelerde gerçek bakım kapasitesini, vardiyalarla uyumlu saatleri, ulaşımı ve açık pozisyonları ölç. Mevcut hakları ve hizmetleri kesmeden, kotalı yeni kontenjanı şeffaf başvuru kurallarıyla aç. Araştırma onayları ve veri koruma koşulları tamamlanmadan bireysel kayıt eşleme yapma.
2. **Karşılaştırma:** Tercihen mevcut hizmetler, yalnızca yeni bakım desteği ve bakım + işe eşleştirme olmak üzere üç kol. Kontenjan kısıtlıysa ve onay varsa uygun başvuranlara kura ile aşamalı erişim ver. Birincil karşılaştırma bakım + eşleştirme ile mevcut hizmetler; ikinci karşılaştırma yalnızca bakım ile karma paket. Bütçe veya örneklem güç hesabı bu üç kolu taşımıyorsa iki kola dön ve hangi etkinin ayrıştırılamadığını yaz.
3. **İşveren kuralı:** Ödeme, program sırasında bordroda adı geçen herkes üzerinden yapılmasın. İşverenin başlangıçtaki kayıtlı çalışan düzeyi, çalışan devri ve teşvik kapsamındaki alımlar izlenmeli. Yerine başka çalışan çıkarma, geçici şişirme ve ilişkili işyerlerine kaydırma için önceden denetim kuralı koy. İşletmedeki ilave pozisyon ile katılımcıdaki ilave istihdam ayrı göstergeler.

## Ölçüm ve karar

| Ne? | Nasıl? |
| --- | --- |
| Birincil sonuç | 12. ayda kayıtlı istihdam oranı farkı, ilk atandığı gruba göre. Desteği hiç kullanmayanları gruptan çıkarma. |
| Kalıcılık ve iş kalitesi | 6. ay sonuçları; 12 ay içindeki kayıtlı çalışma günleri, reel ücret ve işte kalış. Bakım kapasitesi ve kalite olayları ayrı izlenir. |
| İlave istihdam | Uygun gruplar arasındaki oran farkı × müdahale kolu büyüklüğü. Örneğin 1.000 katılımcıda %42 ve %38, 40 ilave kişiye karşılık gelir; 420 işe girenin tümünü programa yazma. |
| İlave iş başına maliyet | Karşılaştırmaya göre ek **kamu maliyeti** / tahmini ilave kayıtlı istihdam. Maliyet payının kapsamını yaz. Tahmini etki sıfıra yakınsa tek bir maliyet oranı yanıltıcıdır; belirsizlik aralığıyla raporla. |
| Büyüt / düzelt / durdur | Deneme öncesinde asgari anlamlı etkiyi, kabul edilebilir maliyeti, bakım kalitesi ve çalışan ikamesi eşiklerini yaz. Tahmin yeterince kesin değilse sonucu yok sayma ama ülke çapında genişletme; tasarımı veya ölçümü düzelt. |

**Maliyet örneği [varsayım]:** Yalnızca işe geçiş bileşenlerinin maliyeti 90,72 milyon TL olsaydı, 400 ilave iş için iş başına 226.800 TL, 100 ilave iş için 907.200 TL ederdi. Bakım ve hane desteği dahil tam program maliyeti bundan ayrıdır. Karar verirken aynı maliyet kapsamını, aynı takip süresini ve aynı istihdam tanımını kullan.

**Veri güvenliği:** Açık GitHub deposunda yalnızca anonim toplulaştırılmış sonuçlar, kaynak bağlantıları ve yöntem yayımlanır. Kimlik, işveren/çocuk kayıtları veya küçük grupları tanımlayabilecek kırılımlar yayımlanmaz.

**Bir sonraki iş:** Pilot illerini ilan etmeden önce aday bölgeler için bakım kapasitesi, saat uyumu, kayıtlı iş talebi ve maliyet tablosu hazırlanmalı. Başarı ölçütü veri görüldükten sonra değişmemeli.

[Kaynaklı ekonomi verileri](../veriler/) · [Ana çözüm planı](../README.md)
