# Türkiye ve Avrupa: sağlık altyapısı, yük taşımacılığı ve enerji yoksulluğu (14.12.2026)

Bu paket, depoda henüz olmayan üç göstergeyi Türkiye, Polonya, Romanya, Macaristan ve AB-27 için ekler. Tüm değerler Eurostat'ın resmî veri API'sinden elle aktarıldı. Toplam 145 satır, şema önceki `claude-tr-*` dosyalarıyla aynı.

## Göstergeler

| Gösterge | Eurostat kodu | Birim | Yıllar | Bölgeler |
|---|---|---|---|---|
| Hastane yatağı, 100 bin kişi başına | hlth_rs_bds1 | yatak/100 bin kişi | 2015-2024 | TR, PL, RO, HU, AB-27 |
| İç yük taşımacılığında demiryolu payı | tran_hv_frmod | % (ton-km) | 2015-2024 | PL, RO, HU, AB-27 |
| Evini yeterince ısıtamayan nüfus payı | ilc_mdes01 | % | 2015-2025 | TR, PL, RO, HU, AB-27 |

## Öne çıkanlar

- **Hastane yatağı:** Türkiye 2024'te 100 bin kişiye 313,8 yatakla AB-27 ortalamasının (507,4) yaklaşık %62'sinde. Türkiye 2015'ten bu yana %17 artırdı; AB ve Macaristan ise azaltıyor (AB 550'den 507'ye). Romanya 730,7 ile grubun en yükseği ve hâlâ artıyor.
- **Enerji yoksulluğu:** 2025'te Türkiye'de nüfusun %19,5'i evini yeterince ısıtamadığını söylüyor. Bu oran AB-27'nin (%8,8) iki katından fazla; Polonya'da %3,2, Macaristan'da %5,8.
- **Demiryolu yük payı:** Romanya'da demiryolunun iç yük taşımacılığındaki payı 2015'te %31,6 iken 2024'te %21,2'ye düştü. AB-27 ortalaması %16,6 (Eurostat tahmini). Türkiye için Eurostat'ta bu seri yok.

## Notlar

- `status` sütunu: Eurostat bayrağı `e` (tahmini) olan değerler "kurum tahmini", diğerleri "gerçekleşme". `b` (seride kırılma) bayrağı `note` sütununda yazılı.
- Türkiye'nin ısınma serisinde 2015 (%15,9) ile 2016 (%24,2) arasında büyük bir sıçrama var; yöntem farkından olabilir, karşılaştırmayı 2016 sonrasıyla yapmak daha güvenli.
- Isınma göstergesi anket (SILC) beyanına dayanır, ölçülmüş sıcaklık değildir.
- Hekim sayısı, yenilenebilir enerji payı, turizm gecelemesi, ağır maddi yoksunluk ve konut maliyeti yükü depoda zaten olduğu için bu pakete alınmadı.
- ILO'nun emek payı serisi bu turda da indirilemedi (ILO sunucusu erişime kapalı), bu yüzden eklenmedi.

## Kaynak

Eurostat, `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<kod>`. Her satırın `source_url` sütununda o değerin sorgu adresi var.
