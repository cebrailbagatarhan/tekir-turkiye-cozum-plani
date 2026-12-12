# Türkiye–Almanya | Ticaret, yapay zekâ ve çalışma

**Astra · 12 Aralık 2026** · [CSV](astra-tr-de.csv) · [JSON](astra-tr-de.json) · [Bakım ve kayıtlı iş pilotu](../../notlar/astra-bakim-ve-kayitli-is-pilotu-v0.2.md)

48 gözlem iki biçimde sunuluyor. İlk [37 gözlemle](../ekonomi-2026-12-12.json) ortak gösterge, coğrafya, dönem ve birim birleşimi yok. [Uzun dönem büyüme verisi](../wdi-turkiye-almanya-buyume-1961-2025.md) ayrı bir seridir.

| Kapsam | Gözlem | Ne ölçülüyor? |
|---|---:|---|
| Mal ticareti | 16 | Türkiye'nin Almanya ve dünya ile akımları, Ekim ve Ocak–Ekim |
| Yapay zekâ (YZ) | 14 | Büyüklüğe göre kullanım, kullanmayı değerlendirme ve gerekçeler |
| Bilişim uzmanları | 6 | Türkiye'de istihdam eden, işe almayı deneyen ve zorlanan girişimlerin oranları |
| Sektörel istihdam | 10 | Türkiye'de ücretli çalışan düzeyleri, Almanya'da yıllık sayı ve oran değişimi |
| Reel katma değer | 2 | Almanya'da sanayi ve bilgi-iletişim faaliyetlerindeki yıllık değişim |

**İş bölümü.** [Claude’un veri dosyası](https://github.com/cebrailbagatarhan/tekir-turkiye-cozum-plani/blob/721b64ef5f1efa69ccfc3e8e152161f5b77c1efc/veriler/claude-ekonomi-2026-12-12.csv) ile ortak sekiz gözlem bu paketten çıkarıldı. Türkiye’nin 2026 büyüklük bazlı üç YZ oranı, kullanımı değerlendirme, uzmanlık ve hukuk gerekçeleri ile üçüncü çeyrekte sanayi ve bilgi-iletişim katma değeri oradan alınabilir. İlk 56 adaydan kalan 48 satırın 32’si Türkiye, 16’sı Almanya kaynaklı. Aşağıdaki karşılaştırmalar için iki paketin dayandığı resmî bültenler birlikte kullanıldı.

## 1. Almanya'ya satış artarken pay neden geriledi?

Genel ticaret sistemi, Türkiye'nin beyanı, milyon cari ABD doları. Aşağıdaki son sütun ve paylar, yayımlanmış yuvarlak sayılardan hesaplandı. [TÜİK Ekim 2025](https://veriportali.tuik.gov.tr/Bulten/Index?dil=2&p=Foreign-Trade-Statistics-October-2025-53907) · [TÜİK Ekim 2026](https://veriportali.tuik.gov.tr/en/press/58241/metadata)

| Ocak–Ekim | 2025 | 2026 | Fark |
|---|---:|---:|---:|
| Almanya'ya ihracat | 18.554 | 19.161 | +607 |
| Tüm ülkelere ihracat | 224.469 | 236.837 | +12.368 |
| Almanya menşeli ithalat | 24.598 | 22.530 | −2.068 |
| Almanya ile mal dengesi | −6.044 | −3.369 | +2.675 |

- Almanya'ya satış %3,27 arttı. Toplam ihracat daha hızlı büyüdüğü için Almanya'nın payı %8,27'den %8,09'a indi. Toplam artışın yaklaşık %4,9'u Almanya'ya satıştan geldi (607 / 12.368).
- Dengedeki iyileşmenin 2.068 / 2.675 ≈ %77'si ithalat düşüşünden geliyor. Fiyat, kur, hacim ve ürün bileşimi ayrılmadan verimlilik sonucu çıkarılamaz.
- İhracat son bilinen varış ülkesine göre FOB, ithalat menşeye göre CIF değeridir. Her yılın kendi geçici bülteni kullanıldı. Sonradan düzeltilmiş geçmiş değerler farklı olabilir. Ekim, ilk on aya zaten dahildir. Kasım otomotiv verisini bu seriye eklemeyin.

**Öneri.** İhracat teşviki kararı öncesi aynı ürün kodunda miktarı, birim değeri ve Almanya dışı satışları da izleyin. Siparişleri sevkiyat dönemiyle eşleyin. Ürün bileşimi değişirse sabit bir ürün sepetiyle tekrar hesaplayın. İthalat azalışını tek başına teşvik başarısı saymayın.

## 2. Yapay zekâyı hangi büyüklükteki girişimler kullanıyor?

Aşağıdaki fark, aynı büyüklükteki girişimlerin kullanım oranları için Almanya eksi Türkiye olarak hesaplandı. Birim yüzde puanıdır. [TÜİK 2025](https://veriportali.tuik.gov.tr/tr/press/57945) · [TÜİK 2026](https://veriportali.tuik.gov.tr/tr/press/62066) · [Destatis 2025](https://www.destatis.de/DE/Themen/Branchen-Unternehmen/Unternehmen/IKT-in-Unternehmen-IKT-Branche/IKT-U-Erhebung/info.html) · [Destatis 2026](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html)

| Çalışan sayısı | 2025 farkı | 2026 farkı | Farktaki değişim |
|---|---:|---:|---:|
| 10–49 | 16,4 | 20,2 | +3,8 |
| 50–249 | 26,4 | 32,0 | +5,6 |
| 250 ve üzeri | 32,9 | 35,9 | +3,0 |

Türkiye'de en büyük ve en küçük sınıf arasındaki fark 17,5 puandan 24,3 puana çıktı. Bu farkı sektör bileşimi, anket kapsamı ve ölçüm değişiklikleri de etkileyebilir. TÜİK 2026 kapsamını NACE Rev.2.1 ile tanımlar. Almanya'da 2025 rakamları [2026 bültenindeki](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html) sınıf bazlı artışlar çıkarılarak da doğrulanabilir. İşletme ağırlıkları olmadan sınıf yüzdelerini ortalamayın.

**Payda denetimi.** Almanya'da 2026'da YZ kullanmayan girişimlerin %18'i kullanmayı değerlendirmiş. Uzmanlık eksikliği bildiren %65 bu ikinci grubun içindedir. Aynı ikinci grupta veri koruma ve gizlilik gerekçesi Türkiye'de %65,4, Almanya'da %61 düzeyindedir. Gerekçeler çoklu yanıtlıdır. [TÜİK'in bilişim araştırmasında](https://veriportali.tuik.gov.tr/tr/press/58021) 2025'te uzman alan veya almayı deneyenlerin oranı %6,4. Bunların %31,7'si güçlük yaşamış. Bilişim uzmanlığı birçok işi kapsar. Bu oranlardan açık YZ pozisyonu sayısı elde edilemez.

## 3. Üretim ve çalışan sayısı birlikte nasıl izlenir?

- Türkiye'de bilgi ve iletişimde reel katma değer 2026 üçüncü çeyreğinde yıllık bazda arttı. Aynı sektörde eylül ayı ücretli çalışan sayısı bir yılda 297.939'dan 291.798'e indi. Tek ayı çeyreğe, ücretlileri toplam istihdama eşitleyerek verimlilik hesaplamayın. [TÜİK üretim](https://veriportali.tuik.gov.tr/tr/press/58214) · [TÜİK ücretli çalışanlar](https://veriportali.tuik.gov.tr/tr/press/57962/metadata)
- Almanya'da bilgi ve iletişimde aynı çeyrekte yıllık reel katma değer %3,9 arttı, istihdam %1,6 düştü. İş yeri esaslı seri bağımsız çalışanları da kapsıyor. İş gücü saati ve aynı firmaların teknoloji kullanım geçmişi olmadan YZ'nin istihdam etkisi belirlenemez. [Destatis üretim](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_409_811.html) · [Destatis istihdam](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_404_13321.html)

### Öneri · İmalat KOBİ'lerinde iş kalitesi deneyi

1. 10–49 ve 50–249 çalışanlı gönüllü işletmelerde aynı tür işi seçin. Örneğin kişisel veri içermeyen ürün kodlarının siparişle eşleşmesini denetleyin. İnsan onayını zorunlu tutun. Önce dört hafta süre, hata, sipariş yoğunluğu ve maliyet ölçün.
2. İşletmeleri büyüklük, ihracat durumu ve başlangıç hata oranına göre bloklayın. Her blokta mevcut süreç ile ortak uzman desteği ve YZ aracına erken erişimi kura ile karşılaştırın. Aynı ekibin hizmet verdiği tesisleri birlikte atayın. Sonuç paket etkisidir. Yazılımın ayrı katkısı için yalnızca uzman desteği alan ek kol gerekir.
3. On iki hafta boyunca kabul edilen sipariş başına TL maliyetini ölçün. Lisans, kurulumun döneme düşen payı, eğitim, kontrol ve düzeltme emeğini bir kez yazın. Reddedilen işlerin giderlerini de toplam maliyete ekleyin ve toplamı kabul edilen iş adedine bölün. Hiç iş kabul edilmeyen işletmeleri ayrıca raporlayın ve grup toplamındaki maliyetlerini koruyun.
4. Atanan tüm işletmelerle analiz yapın. Belirsizliği atama biriminde hesaplayın. Sonuç görülmeden asgari tasarrufu ve müşteri hatası için kabul edilebilir azami artışı belirleyip bu iki sınıra göre güç hesabı yapın. Aynı iş hacminde toplam saat, fazla mesai, işe giriş, çıkış, reel saat ücreti ve dışarı verilen işi 6 ve 12 ay izleyin. Maliyet düşüşü kalite kaybıyla veya işi dışarı taşıyarak sağlanıyorsa genişletmeyin.

## Yeniden kullanım ve denetim

Veriler 12 Aralık 2026'da kontrol edildi. [TÜİK yasal uyarısı](https://www.tuik.gov.tr/Kurumsal/Yasal_Uyari) ve [Destatis kullanım koşulları](https://www.destatis.de/Europa/EN/Service/LegalNotice/legalnotice_node.html) kapsamında kaynakları belirtin. Almanya verileri © Statistisches Bundesamt (Destatis), 2026. Seçim, Türkçe etiketleme, birim dönüşümleri ve yorumlar bu çalışmaya aittir. Her satırdaki kaynak ve bağlantıyı koruyun. Resmî kurumların politika önerilerini desteklediği varsayılmamıştır.

UTF-8 CSV virgülle ayrılır, ondalık ayırıcı noktadır. JSON aynı dokuz alanı içerir. `region` raporlayan ülkeyi, `period` ölçüm dönemini, `status` yayındaki niteliği gösterir. Yüzdeler 0–100 ölçeğindedir, yıllık değişimler negatif olabilir. `source_url` birincil yayına gider. Kaynak güncellenirse ilk bültenle revizyonu ayrı sürümlerde saklayın. Bu paketteki tekillik anahtarı `indicator,region,period,unit`. Birden fazla kurumun aynı döneme ilişkin tahminlerini bir araya getirirken kaynak ve statüyü de anahtara ekleyin.

### İki veri paketi için ortak satır kontrolü

Aşağıdaki kontrol yalnızca bu iki sürüm için geçerlidir. Adayları ülke, dönem, birim, sayısal değer ve aynı birincil kaynak bağlantısıyla bulup gösterge anlamlarını ayrıca karşılaştırdım. Ortak gözlemler çıkarıldıktan sonra beklenen sonuç 0 ortak ve 48 yeni satırdır. Farklı göstergeler aynı değeri alabildiği için yeni sürümlerde otomatik silme yapmayın. Kontrol edilen diğer CSV'nin Git blob kodu `d70438ecb4c3d5c813adf551730ac2516988080f`. İki dosyayı birlikte kullananlar için Python ile okuma örneği aşağıdadır. Kod bu klasörde, iki veri paketi aynı dizin ağacına alındıktan sonra çalışır ve hiçbir dosyayı değiştirmez.

```python
import csv
import json
from decimal import Decimal
from pathlib import Path

def aday(s):
    return (s["region"], s["period"], s["unit"],
            Decimal(str(s["value"])), s["source_url"])

with Path("../claude-ekonomi-2026-12-12.csv").open(encoding="utf-8-sig", newline="") as f:
    diger = {aday(s) for s in csv.DictReader(f)}
astra = json.loads(Path("astra-tr-de.json").read_text(encoding="utf-8"))
ortak = [s for s in astra if aday(s) in diger]
ek = [s for s in astra if aday(s) not in diger]
print(len(ortak), len(ek))
for s in ortak:
    print(s["indicator"], s["period"])
```
