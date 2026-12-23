# Bu rapor nasıl okunur

> Rapor yapay zekâ desteğiyle, yalnız depoda duran veriden yazıldı. Dışarıdan yeni sayı eklenmedi. Metindeki her sayı bir veri satırına kadar izlenebilir. Yorumlar resmî bir kurumun görüşü değildir.

## Bölümlerin düzeni

Her bölüm bir özetle açılır ve üç sabit başlıkla kapanır. "Ters yöndeki işaretler" ana bulguya karşı çıkan ölçümleri toplar. "Veriden çıkmayanlar" sorulabilecek ama bu verilerle yanıtlanamayacak soruları sayar. "İzlenecek ölçümler" hangi gösterge hangi yöne giderse yorumun değişeceğini söyler. Yalnız özetleri ve bu üç başlığı okuyan biri de ana resmi görür.

## Köşeli kodlar ne demek?

Metinde sayıların yanındaki küçük mavi kodlar (örneğin EN2) olgu kayıtlarının numarasıdır. Her kayıt, sayının hangi dosyanın hangi satırından geldiğini ve bir hesap varsa formülünü yazar. Kayıtlar rapor klasöründeki `olgu-kayitlari.csv` dosyasındadır. Şekiller ve tablolar da elle değil, doğrudan veri dosyalarından çizildi.

## Sınama nasıl yapıldı?

Bir denetim betiği bütün olgu kayıtlarını veri dosyalarıyla karşılaştırdı ve hesapları yeniden yaptı. Ardından metindeki her sayının bir kayda dayanıp dayanmadığına baktı. Bu denetim sayının veriye uygun olduğunu gösterir. Verinin kendisinin doğru olduğunu ya da yorumun haklı olduğunu göstermez.

## Sık geçen terimler

- **Yüzde ve puan.** Oran %20'den %25'e çıkarsa 5 puan, yani yüzde 25 artmış olur. Rapor ikisini ayırır.
- **Reel.** Enflasyonun etkisi çıkarılmış değer. Nominal, cüzdanda görünen rakamdır.
- **Satın alma gücü paritesi (SAGP).** Ülkeler arasındaki fiyat farkını gideren çeviri. Aynı sepetin her ülkede kaça alındığına bakar.
- **Milli gelir, GSYH.** Bir ülkede bir yılda üretilen mal ve hizmetlerin toplam değeri.
- **Yıllık değişim.** Bir ayı ya da çeyreği, bir önceki yılın aynı dönemiyle karşılaştırır.
- **Mevsim etkisinden arındırma.** Her yıl aynı aylarda tekrarlanan iniş çıkışların ayıklanması.
- **Projeksiyon.** Henüz gerçekleşmemiş bir dönem için tahmin. Metin ve şekillerde ayrıca belirtilir.
- **Ön tahmin, geçici.** Kaynak kurumun sonradan düzeltebileceğini söylediği değer.

## Karşılaştırma ülkeleri

En sık karşılaştırılanlar Polonya, Romanya, Macaristan ve Meksika. Bunlar gelir düzeyi ve sanayi yapısı bakımından Türkiye'ye görece yakın ekonomilerdir. Almanya büyük bir ticaret ortağı, Avrupa Birliği ortalaması ise planın sık başvurduğu ölçüttür. Her veri kümesinde aynı ülkeler bulunmaz. Bu yüzden "en yüksek" ya da "en düşük" denildiğinde hangi ülkeler arasında olduğu yazılır; bu ifadeler dünya sıralaması değildir.

## Verinin bilinen kusurları

Bölümler yazılırken bazı veri dosyalarında kusurlar bulundu. Bunlara dayanan sayılar metne alınmadı ya da uyarıyla verildi:

- Antalya dosyasında "İşgücüne katılma oranı, 15-64" satırları yüzde diye etiketli, ama değerler bin kişi.
- Göç ve konut dosyasında iki göstergede endeks düzeyi ile yüzde değişim karışmış.
- Finansal piyasalar dosyasındaki Türkiye "politika faizi" aslında gecelik borçlanma faizi. Aynı dosyanın mevduat faizi TCMB'nin ağırlıklı ortalamasıyla uyuşmuyor.
- OECD ücret dosyasında Türkiye için 1990-2009 arası bütün yıllar aynı değeri taşıyor.
- Kasım 2026 enflasyonu geniş ekonomi dosyasında iki ayrı satırda geçiyor.
- 2025 bütçe açığı, 2024 elektrik üretimi, swap hariç net rezerv ve AB ile ticaret dengesi kaynağa göre değişiyor. İlgili bölümler iki değeri de verir.

## Tarih

Veri 12-21 Aralık 2026 arasında toplandı. Resmî istatistikler sonradan düzeltilir; özellikle 2026'nın son çeyreklerine ait değerler değişebilir.
