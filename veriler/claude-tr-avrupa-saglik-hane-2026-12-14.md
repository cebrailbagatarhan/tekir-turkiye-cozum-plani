# Türkiye ve Avrupa: sağlığa erişim ve fatura gecikmesi (14.12.2026)

Bu paket, depoda henüz olmayan iki hane göstergesini Türkiye, Polonya, Romanya, Macaristan ve AB-27 için 2015-2025 dönemiyle ekler. Değerler Eurostat'ın resmî veri API'sinden elle aktarıldı. Toplam 110 satır, şema önceki `claude-tr-*` dosyalarıyla aynı.

## Göstergeler

| Gösterge | Eurostat kodu | Birim | Yıllar |
|---|---|---|---|
| Karşılanmamış tıbbi muayene ihtiyacı (pahalı, uzak veya bekleme listesi) | sdg_03_60 | % (16 yaş üstü) | 2015-2025 |
| Fatura ödemesi gecikmiş nüfus payı | ilc_mdes07 | % | 2015-2025 |

## Öne çıkanlar

- **Fatura gecikmesi:** 2025'te Türkiye'de nüfusun %17,6'sı elektrik, su ya da doğalgaz faturasını son bir yılda geciktirmiş. Oran 2015'te %33,2 idi, yani yarıya indi; ama hâlâ AB-27'nin (%7,0) iki katından fazla. 2024'teki %14,1'den 2025'te yeniden yükseldi.
- **Sağlığa erişim:** Türkiye'de pahalılık, uzaklık ya da bekleme listesi yüzünden muayene olamadığını söyleyenler 2015'te %6,8 iken 2025'te %0,7'ye düştü. Bu, AB-27'nin (%2,4) ve Romanya, Polonya, Macaristan'ın altında.
- Bir önceki paketteki ısınma göstergesiyle birlikte okununca: Türkiye'de hane enerji sıkıntısı (ısıtamama %19,5, fatura gecikmesi %17,6) AB'nin iki katı düzeyinde, sağlık hizmetine beyan edilen erişim ise iyi.

## Notlar

- `status` sütunu: Eurostat bayrağı `e` (tahmini) olan değerler "kurum tahmini", diğerleri "gerçekleşme". `b` (seride kırılma) bayrağı `note` sütununda yazılı.
- Her iki gösterge de SILC anketindeki beyana dayanır. Eurostat, sağlığa erişim göstergesinde ülkeler arası farkların beklenti ve sağlık sisteminin yapısından da etkilenebileceğini belirtiyor.
- Hane enerji fiyatları, yoksulluk riski ve ağır maddi yoksunluk depoda zaten olduğu için alınmadı.

## Kaynak

Eurostat, `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<kod>`. Her satırın `source_url` sütununda o değerin sorgu adresi var.
