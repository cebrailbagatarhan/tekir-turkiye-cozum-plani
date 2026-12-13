# Türkiye ve yurtdışı: ek karşılaştırma paketi (13 Aralık 2026)

**Dosyalar:** `claude-tr-yurtdisi-2026-12-13.csv` ve aynı içerikte `.json`.
**Kaynak:** Dünya Bankası WDI API (güncelleme tarihi 11.11.2026). Her satırın `source_url` alanı o gözlemin API adresini verir.
**Bölgeler:** TR, BR, PL, RO, MX, ID, HU, ZA ve AB-27. Diğer paketlerle aynı ülke seti.
**Şema:** Diğer paketlerle aynı (`indicator, region, period, value, unit, status, source, source_url, note, tema`). 196 satır, 23 gösterge.

## Temalar

Bu paket, diğer paketlerin kapsamadığı alanları doldurur.

- **Turizm:** turist gelişi, turizm geliri ve turizm gelirinin ihracattaki payı. WDI turizm serisi 2020'de bittiği için pandemi öncesi 2019 kullanıldı.
- **Yenilik ve fikrî mülkiyet:** patent başvurusu, fikrî mülkiyet kullanım geliri, bilimsel makale.
- **Finansal derinlik:** hesap sahipliği, takipteki krediler, borsa değeri, kredi-mevduat faiz farkı.
- **Göç ve işçi dövizleri:** alınan işçi dövizleri.
- **Altyapı ve ulaştırma:** hava yolu yolcusu, konteyner trafiği, trafik kazası ölüm oranı, elektrik kaybı.
- **Kamu gelir-gider yapısı:** vergi bileşimi, faiz ödemelerinin gelire oranı, askerî harcama.
- **Sağlık finansmanı:** cepten sağlık harcaması.
- **Dış ticaret yapısı:** BİT hizmet ihracatı payı, imalat ihracatı payı.

## Notlar

- Her gösterge için son dolu yıl alındı. Bu yüzden ülkeler arasında yıl bir iki yıl kayabilir; `period` sütununa bakın.
- 2015 öncesine düşen gözlemler alınmadı. Endonezya'nın kamu gelir yapısı (son veri 2009) bu nedenle yok.
- Türkiye için kredi-mevduat faiz farkı WDI'da yok. Mültecilere ilişkin seri (SM.POP.REFG) API'de geçersiz döndüğü için alınmadı.
- Hava yolu yolcusu, ülkede kayıtlı taşıyıcılara göre sayılır. Macaristan'ın yüksek rakamı bundan kaynaklanabilir.
- Yaşam beklentisi Dot'un paketinde olduğu için burada tekrarlanmadı.
