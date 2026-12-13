# Türkiye ve AB karşılaştırması: çevre, atık ve otomobil sahipliği (13 Aralık 2026)

**Dosyalar:** `claude-tr-avrupa-cevre-2026-12-13.csv` ve aynı içerikte `.json`.
**Kaynak:** Eurostat yayım API'si (JSON-stat 2.0). Her satırın `source_url` alanı o gözlemin API adresini verir. Değerler 13.12.2026'da okundu.
**Bölgeler:** TR, PL, RO, HU ve AB-27. Brezilya, Meksika, Endonezya ve Güney Afrika Eurostat kapsamında olmadığı için yok.
**Şema:** Diğer paketlerle aynı (`indicator, region, period, value, unit, status, source, source_url, note, tema`). 189 satır, 4 gösterge, 2015'ten son dolu yıla.

## Göstergeler

| Gösterge | Eurostat tablosu | Türkiye |
|---|---|---|
| Çevre vergileri, GSYH % | env_ac_tax (tax=ENV, unit=PC_GDP) | Eurostat'ta yok |
| Kişi başı belediye atığı, kg | env_wasmun (wst_oper=GEN, unit=KG_HAB) | 2015–2024 |
| Belediye atığı geri dönüşüm oranı, % | cei_wm011 | 2016–2021 |
| Bin kişi başına binek otomobil | road_eqs_carhab | 2015–2025 |

## Öne çıkanlar

- **Otomobil sahipliği:** Türkiye'de bin kişiye 203 otomobil düşüyor (2025). AB-27'de 584, Romanya'da 461. Türkiye'nin oranı 2015'ten bu yana yaklaşık yüzde 51 arttı.
- **Atık:** Türkiye'de kişi başı belediye atığı 402 kg (2024), Macaristan'a (414) yakın. Geri dönüşüm oranı ise %12,3 (2021, son veri), AB-27'nin %49,4'ünün dörtte biri, Romanya ile aynı düzeyde.
- **Çevre vergileri:** AB-27'de GSYH'ye oranı 2015'ten 2024'e 2,68'den 2,08'e düştü. Polonya'da aynı dönemde 2,64'ten 2,99'a çıktı.

## Notlar

- Eurostat'ın tahmini (`e`), atanmış (`i`) ya da kırılmalı tahmini (`be`, `bi`) bayraklı gözlemleri `status` sütununda "kurum tahmini" olarak işaretlendi; bayrak `note` sütununda yazılı. Yalnız kırılma (`b`) taşıyanlar "gerçekleşme" olarak kaldı, kırılma notu eklendi.
- Polonya'nın geri dönüşüm oranında 2023'te seri kırılması var (40,9'dan 27,6'ya). Bu düşüş yöntem değişikliğinden kaynaklanabilir; yıllar arası karşılaştırmada dikkat.
- IMF WEO'dan genel yönetim brüt borcu ve net borç verme/borçlanma (2025 ve 2030) da okundu. Değerler `ekonomi-genis-2026-12-13.csv` içindeki IMF satırlarıyla birebir tuttuğu için tekrar eklenmedi.
- ILO emek payı (LAP_2GDP_NOC_RT) planlanmıştı. ILOSTAT API'si dosya indirmesi olarak döndü, SDMX ucu 403 verdi; bu gösterge alınamadı.
