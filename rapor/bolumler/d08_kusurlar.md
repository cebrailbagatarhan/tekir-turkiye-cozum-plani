# Bilinen kusurlar ve veri denetimi

> Eurostat'tan alınan 2.657 değerin tamamı ikinci kez okundu ve hiçbirinde rakam farkı çıkmadı. Buna karşılık 30 satırın durum etiketi yanlıştı ve düzeltildi. En zayıf halka, iki okumanın da elle ve aynı elden yapılmış olması. Aşağıdaki kusurlar yorumu değiştirebilir.

## Veri nereden geldi, nasıl denetlendi?

Yedi pakette 3.398 satır var. Bunların kaynağı 2.657 Eurostat hücresi ile üç TÜİK bülteni; kalan satırlar bunlardan hesaplanan pay ve dengeler. Hazırlık ortamı veri sitelerine doğrudan bağlanamadığı için rakamlar sayfadan okunup elle aktarıldı.

```tablo
{"baslik": "Yedi paketin kapsamı", "alt": "25 Aralık 2026'daki durum", "kaynak": "Depodaki veri dosyaları", "kose": "Paket", "satirlar": [{"ad": "Fiyat düzeyi", "ozel": {"Satır": {"metin": "511"}, "Kaynak": {"metin": "Eurostat"}, "Son dönem": {"metin": "2025"}}}, {"ad": "Hizmet ticareti", "ozel": {"Satır": {"metin": "1.183"}, "Kaynak": {"metin": "Eurostat"}, "Son dönem": {"metin": "2025"}}}, {"ad": "Açık işler", "ozel": {"Satır": {"metin": "389"}, "Kaynak": {"metin": "Eurostat"}, "Son dönem": {"metin": "2026 üçüncü çeyrek"}}}, {"ad": "Çalışma biçimleri", "ozel": {"Satır": {"metin": "509"}, "Kaynak": {"metin": "Eurostat"}, "Son dönem": {"metin": "2025"}}}, {"ad": "Yetişkin eğitimi", "ozel": {"Satır": {"metin": "154"}, "Kaynak": {"metin": "Eurostat"}, "Son dönem": {"metin": "2025"}}}, {"ad": "Hane harcaması", "ozel": {"Satır": {"metin": "415"}, "Kaynak": {"metin": "Eurostat ve TÜİK"}, "Son dönem": {"metin": "2025"}}}, {"ad": "Yabancı nüfus", "ozel": {"Satır": {"metin": "237"}, "Kaynak": {"metin": "Eurostat ve TÜİK"}, "Son dönem": {"metin": "31 Aralık 2025"}}}], "sutunlar": [{"ad": "Satır"}, {"ad": "Kaynak"}, {"ad": "Son dönem"}]}
```

İkinci okumada her tablo ayrı bir sorguyla yeniden açıldı ve kayıtlı değerle hücre hücre karşılaştırıldı. Rakamlarda fark çıkmadı. TÜİK'in hane harcaması ve bölge bültenlerinden alınan değerler de yeniden okundu ve tuttu. Metindeki sayılar ise veri dosyalarına karşı bir betikle sınandı.

## Düzeltilen etiketler

Eurostat her değerin yanına durumunu gösteren bir işaret koyar: geçici, seri kırılması, tanım farklı gibi. İlk aktarımda bu işaretlerin bir kısmı atlanmış ya da yanlış ülkeye yazılmıştı. Değerler değişmedi, yalnız işaretler düzeltildi.

```tablo
{"baslik": "Otuz satırda etiket değişti, rakam değişmedi", "alt": "Düzeltilen durum etiketleri", "kaynak": "İkinci okuma, 25 Aralık 2026", "kose": "Seri ve dönem", "satirlar": [{"ad": "Açık iş oranı: Bulgaristan 2024, 2025; İspanya 2025; Macaristan 2019, 2022, 2024, 2025", "ozel": {"Satır": {"metin": "14"}, "Önceki etiket": {"metin": "gerçekleşme"}, "Doğru etiket": {"metin": "geçici"}}}, {"ad": "Açık iş oranı: AB-27 2024, 2025; İtalya 2024", "ozel": {"Satır": {"metin": "4"}, "Önceki etiket": {"metin": "geçici"}, "Doğru etiket": {"metin": "gerçekleşme"}}}, {"ad": "Evden çalışma: Bulgaristan ve Polonya 2019", "ozel": {"Satır": {"metin": "4"}, "Önceki etiket": {"metin": "gerçekleşme"}, "Doğru etiket": {"metin": "seri kırılması"}}}, {"ad": "Uzun çalışma: Polonya 2019", "ozel": {"Satır": {"metin": "2"}, "Önceki etiket": {"metin": "gerçekleşme"}, "Doğru etiket": {"metin": "seri kırılması"}}}, {"ad": "Yarı zamanlı ve geçici çalışma: AB-27 2021", "ozel": {"Satır": {"metin": "6"}, "Önceki etiket": {"metin": "seri kırılması"}, "Doğru etiket": {"metin": "gerçekleşme"}}}], "sutunlar": [{"ad": "Satır"}, {"ad": "Önceki etiket"}, {"ad": "Doğru etiket"}]}
```

## Yorumu değiştirebilecek kusurlar

1. **Elle aktarım.** İki okuma birbirinden bağımsız sorgularla yapıldı, ama aynı elden çıktı. Aynı yanlış iki kez yapılmış olabilir. Betikte otomatik indirme seçeneği var; gerçek kaynağa karşı henüz çalıştırılmadı.
2. **İşgücü anketinde 2021 kırılması.** Uzun çalışma, evden çalışma, yarı zamanlı çalışma ve yetişkin eğitimi serilerinde 2020 ile 2021 arası karşılaştırılamaz.
3. **Hizmet ticaretinde 2019 sıçraması.** Yazılım, iş hizmetleri, fikri mülkiyet ve onarım kalemleri bir yılda katlandı. Kapsam değişikliği olduğunu düşünüyoruz; kaynakta açıklaması yok.
4. **Giyim fiyat düzeyi.** Sıçramanın yılı eski ve yeni sınıflamada farklı. Giyim için eğilim yorumu yapmadık.
5. **Hane harcamasında iki ayrı seri.** Eurostat dalgaları 2020'de bitiyor, TÜİK 2025'i farklı sınıflamayla veriyor. İkisi tek çizgide birleştirilemez.
6. **Açık işlerde tanım farkı.** Kaynak, Türkiye toplamını "tanım farklı" diye işaretliyor. AB ile fark yön olarak okunmalı, boyuna güvenilmemeli.
7. **Yabancı nüfusta kapsam ve boşluk.** Geçici koruma altındaki Suriyeliler dahil değil. 2021 ve 2022 yok.
8. **Bölge verisi eksik.** Bölge payları yalnız TÜİK bülteninin metninde geçen yerler için alındı.
9. **Geçici değerler.** Fiyat düzeyinin son iki yılı ve hizmet ticaretinin 2025'i değişebilir.

## Bu raporun yapmadığı

- Hiçbir bulgu için neden-sonuç sınaması yapılmadı. Aynı dönemde gerçekleşen iki değişim yan yana geldiğinde bu, birinin ötekine yol açtığı anlamına gelmez.
- Örnekleme hatası hesaplanmadı. Anketten gelen yarım puanlık farklar gerçek değişim sayılmamalı.
- Ülke seçimi amaca göre yapıldı; karşılaştırma ülkeleri Avrupa'yı temsil eden bir örneklem değildir.
- Politika önerisi verilmedi.
