# Kamu maliyesi ayrıntısı: vergi yapısı, harcamaların fonksiyonel dağılımı, faiz ve denge (21 Aralık 2026)

Dosyalar: `kamu-maliye-2026-12-21.csv` / `.json` (5.068 satır). Şema: `indicator,region,period,value,unit,status,source,source_url,note,tema`. Tema: "Kamu maliyesi ayrıntısı".
Bölgeler: TR, PL, RO, HU, DE, MX, BR, OECD (ortalama). Dönem: 2010'dan son yayımlanan yıla kadar; IMF WEO projeksiyonları 2026–2027 (`status = "kurum tahmini"`).

## Kapsam ve kaynaklar

| Blok | Göstergeler | Kaynak / uç nokta | Lisans |
|---|---|---|---|
| 1. Vergi yapısı | Toplam vergi geliri (SGK primleri dahil), kişisel gelir vergisi, kurumlar vergisi, sosyal güvenlik primleri, mülkiyet vergileri, mal ve hizmet vergileri (dolaylı), KDV, özel tüketim vergileri. Her biri hem % GSYH hem toplam vergi gelirindeki pay olarak verildi. Genel yönetim (S13). | OECD Global Revenue Statistics, `OECD.CTP.TPS,DSD_REV_COMP_GLOBAL@DF_RSGLOBAL,2.1`, https://sdmx.oecd.org/public/rest/data/ | CC BY 4.0 |
| 2. Harcamaların fonksiyonları (COFOG) | 10 ana COFOG fonksiyonu (genel kamu hizmetleri, savunma, kamu düzeni, ekonomik işler, çevre, iskân, sağlık, kültür, eğitim, sosyal koruma), ayrıca GF0170 kamu borç işlemleri (faiz) ve toplam harcama. % GSYH ve toplam harcamadaki pay. | Ülkeler: IMF GFS COFOG, `IMF.STA,GFS_COFOG,11.0.0`, https://api.imf.org/external/sdmx/2.1/data/ (veri seti: https://data.imf.org/en/datasets/IMF.STA:GFS_COFOG). OECD ortalaması: OECD Government at a Glance yıllık güncelleme, `OECD.GOV.GIP,DSD_GOV_COFOG@DF_GOV_COFOG_YU,1.0` | IMF: kaynak gösterilerek alıntı; OECD: CC BY 4.0 |
| 3. Denge, faiz, borç | Genel yönetim gelir, harcama, toplam denge (GGXCNL), birincil denge (GGXONLB), brüt borç (GGXWDG); net faiz ödemeleri (türetilmiş); brüt faiz ödemeleri | IMF World Economic Outlook Ekim 2026, `IMF.RES,WEO,9.0.0` (SDMX, https://data.imf.org/en/datasets/IMF.RES:WEO); IMF Public Finances in Modern History, DataMapper `ie` (https://www.imf.org/external/datamapper/api/v1/ie) | IMF: kaynak gösterilerek alıntı |

Ham yanıtlar `veriler/ham/kamu_maliye/` altında (toplam yaklaşık 4,6 MB). İstek adresleri ve indirme zamanı `indirme.json` dosyasında.

## Yöntem

- OECD ve IMF SDMX uç noktalarından yalnızca gereken boyutlar filtreli anahtarla çekildi (OECD istekleri arasında 2,5 sn bekleme). Değerler dönüştürülmeden alındı; yalnızca 4 ondalığa yuvarlandı.
- **status:** WEO satırlarında IMF'nin ülke bazındaki `LATEST_ACTUAL_ANNUAL_DATA` alanından sonraki yıllar "kurum tahmini" olarak işaretlendi (TR için son gerçekleşme yılı 2025, tahminler 2026–2027). Diğer tüm satırlar "gerçekleşme".
- **Net faiz (türetilmiş):** WEO birincil denge − toplam denge (GGXONLB_NGDP − GGXCNL_NGDP). Bu, ödenen faizden alınan faizin düşülmüş hâlidir.
- **OECD ortalaması:** Vergi için OECD'nin yayımladığı basit ortalama (`OECD_REP`) kullanıldı. 2025'te bu ortalama yalnızca toplam vergi/GSYH için var. COFOG'da OECD_REP 2010–2024 arası alındı. 2025 değerleri az sayıda ülkeye dayandığı için (savunma %1,0, sosyal koruma %20,7 gibi kırılmalar görüldü) dışarıda bırakıldı.
- Doğrulama: (indicator, region, period) tekrarı yok, boş değer yok, CSV ve JSON satır sayıları eşit (5.068). Dört değer kaynaktan tek tek sorgulanıp karşılaştırıldı ve hepsi eşleşti: OECD TR vergi/GSYH 2023 = 22,749; OECD TR KDV/GSYH 2025 = 5,187; IMF COFOG TR sağlık/GSYH 2023 = 5,113; WEO TR toplam denge 2024 = −5,03 (DataMapper'dan ayrıca alınan değer −5,0, 2026 tahmini −3,1).

## Türkiye için öne çıkan rakamlar

1. **Vergi yükü düşük:** Toplam vergi geliri (SGK primleri dahil) 2025'te GSYH'nin **%24,5**'i. OECD ortalaması %34,2, Polonya %36,8. Türkiye'de oran 2022'de %20,5 ile dibe indi, 2023'te %22,7'ye, 2024'te %23,3'e çıktı.
2. **Dolaylı vergilere bağımlılık:** Mal ve hizmet vergilerinin toplam vergi gelirindeki payı 2024'te **%43,6** (OECD ortalaması %31,0, Almanya %26,3). 2025'te bu pay %41,7. KDV tek başına 2025'te GSYH'nin %5,2'si. Kişisel gelir vergisinin payı 2025'te %18,2'ye çıktı (2024'te %14,7, OECD 2024 ortalaması %24,0).
3. **Sosyal harcama ve eğitim düşük:** Sosyal koruma harcaması 2024'te GSYH'nin **%10,3**'ü (OECD %16,4, Almanya %20,4). Eğitim harcaması 2024'te %3,3 (OECD %5,2), 2023'te %3,0. Sağlık harcaması 2024'te %5,6 (OECD %7,0). Toplam genel yönetim harcaması (IMF GFS) 2024'te %36,3.
4. **Faiz yükü artıyor:** COFOG'da kamu borç işlemleri 2024'te GSYH'nin **%3,85**'i (2019'da %2,34). WEO'ya göre net faiz 2024'te %2,0, 2025'te %2,6. IMF tahminine göre 2027'de %3,1'e çıkacak. Brüt faiz ödemeleri (FPP) 2024'te %3,0.
5. **Birincil denge toparlandı:** Birincil denge 2023'te **−%3,9**, 2024'te −%3,1 iken 2025'te **−%0,15**'e geldi. Toplam denge 2025'te −%2,8. IMF tahminleri: 2026'da −%3,1, 2027'de −%3,9.

## Sınırlılıklar

- **Alınamadı: Meksika COFOG.** IMF GFS COFOG'da Meksika'nın genel yönetim (ve diğer sektör) değeri yok. OECD COFOG akışlarında da (TABLE11, GaaG) Meksika bulunmuyor.
- **Türkiye OECD COFOG ve Eurostat'ta yok:** Türkiye'nin fonksiyonel harcama verisi OECD (DF_TABLE11, DF_GOV_COFOG_YU, NAAG) ve Eurostat `gov_10a_exp` akışlarında bulunmuyor. Bu nedenle ülke değerleri IMF GFS'den alındı (GFSM 2014). OECD ortalaması ise OECD'nin SNA 2008 ulusal hesaplarına dayanıyor. İki kaynak yöntem olarak yakın, ama birebir karşılaştırma yapılırken bu fark akılda tutulmalı.
- **Türkiye'de genel yönetim kapsamı:** IMF WEO'da Türkiye genel yönetimi merkezi yönetim, mahalli idareler ve sosyal güvenlik fonlarından oluşuyor. Projeksiyonlar IMF'nin tanımladığı mali dengeye dayanıyor ve bazı resmî gelir/gider kalemlerini dışarıda bırakıyor. Bu yüzden Hazine ve Maliye Bakanlığı'nın "genel yönetim" veya "merkezi yönetim bütçe" rakamlarıyla birebir örtüşmez. KİT'ler, kamu-özel ortaklığı garantileri ve bütçe dışı fonlar kapsamda değil.
- **Faiz göstergeleri farklı tanımlara dayanıyor:** COFOG GF0170 (tahakkuk, brüt; TÜFE'ye endeksli tahvillerin endeks farkları dahil olabilir), WEO net faiz (alınan faiz düşülmüş) ve FPP brüt faiz aynı yıl için farklı değerler veriyor. Örneğin TR 2023: sırasıyla %3,75, %1,70 ve %2,56. Ayrıca TR COFOG GF0170 serisi 2014'te başlıyor. FPP'de kapsam ülkeye göre genel ya da merkezi yönetim olabilir.
- **Vergi tanımı:** OECD tanımında sosyal güvenlik primleri vergi gelirine dahil. Kişisel gelir vergisi bireylerin sermaye kazancı vergilerini de içeriyor. Yüksek enflasyon yıllarında (2022–2024) Türkiye'nin GSYH'ye oranları dönemsel kaymalar (gelir/harcama zamanlaması, enflasyon muhasebesi) nedeniyle oynak. TR COFOG sosyal koruma 2022'de %6,7'ye düşüp 2023'te %9,0'a çıkıyor.
- **Son yıl kapsamı:** COFOG ülke verisi HU, PL, RO için 2023'te, BR ve DE için 2024'te, TR için 2025'te bitiyor. Brezilya vergi verisi 2024'te bitiyor. FPP brüt faiz 2024'te bitiyor. Son yıl değerleri sonraki sürümlerde revize edilebilir.

## Yeniden üretme

```
python analiz/kamu_maliye_veri.py          # indir + işle
python analiz/kamu_maliye_veri.py --isle   # yalnız veriler/ham/kamu_maliye/ içinden üret
```

Atıf: OECD (2026), Global Revenue Statistics ve Government at a Glance, CC BY 4.0. International Monetary Fund, Government Finance Statistics (COFOG), World Economic Outlook (Ekim 2026) ve Public Finances in Modern History, data.imf.org (erişim 21.12.2026).
