# Maliye ve dış denge: IMF Dünya Ekonomik Görünüm (2026-12-14)

Türkiye ve takvim paketlerindeki 18 ülke için genel yönetim maliyesi ve cari denge, **IMF WEO'daki en eski yıldan 2031'e** (son gerçekleşme yılından sonrası IMF tahmini). Toplam **6.308 satır** (5.387 gerçekleşme, 921 tahmin).

Dosyalar:
- `dot-maliye-dis-denge-2026-12-14.csv` ve `.json`: veri (`status`: "gerçekleşme" ya da "IMF tahmini"; `note`: seri anahtarı ve son gerçekleşme yılı)
- `ham/maliye_dis/imf_weo.csv`: IMF'den indirilen ham seri
- `../analiz/maliye_dis_denge_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Göstergeler (hepsi GSYH %)

| Gösterge | WEO kodu | En eski | Son |
|---|---|---|---|
| Genel yönetim gelirleri | GGR_NGDP | 1980 | 2031 |
| Genel yönetim giderleri | GGX_NGDP | 1980 | 2031 |
| Genel yönetim net borç verme/alma (bütçe dengesi) | GGXCNL_NGDP | 1980 | 2031 |
| Genel yönetim faiz dışı denge | GGXONLB_NGDP | 1980 | 2031 |
| Genel yönetim yapısal denge (potansiyel GSYH %) | GGSB_NPGDP | 1980 | 2031 |
| Genel yönetim brüt borcu | GGXWDG_NGDP | 1980 | 2031 |
| Genel yönetim net borcu (16 ülke) | GGXWDN_NGDP | 1980 | 2031 |
| Cari işlemler dengesi | BCA_NGDPD | 1980 | 2031 |

Türkiye'de maliye serileri 2000'de (net borç 1995'te), cari denge 1980'de başlıyor.

## Türkiye

| GSYH % | 2019 | 2024 | 2025 | 2026 (T) | 2031 (T) |
|---|---:|---:|---:|---:|---:|
| Bütçe dengesi | −5,2 | −5,0 | −2,8 | −3,1 | −2,8 |
| Faiz dışı denge | −3,5 | −3,1 | −0,2 | −0,4 | −0,2 |
| Brüt borç | 31,2 | 23,6 | 23,7 | 22,4 | 25,4 |
| Cari denge | 1,9 | −1,0 | −1,9 | −2,9 | −1,8 |

T: IMF tahmini.

## Kontroller ve dikkat

- **Türkiye:** `main`'deki IMF serileriyle (`ekonomi-genis-2026-12-13.csv`; cari denge, brüt borç, bütçe dengesi) örtüşen 32–52 yılda en büyük fark 0,05 puan (yuvarlama).
- **Tahminler:** son gerçekleşme yılı 18 ülkede 2025, Hindistan'da mali yıl 2025/26. Sonraki yıllar `status` = "IMF tahmini"; bir sonraki WEO'da değişir.
- **Euro Bölgesi** bu sorguda gelmedi; ülke düzeyinde Almanya, Fransa, İtalya, İspanya var.
- **Tanım farkı:** WEO genel yönetim kapsamıdır; Türkiye'nin aylık merkezi yönetim bütçe dengesiyle aynı değildir.
- **Çakışma:** PR #18–#30 ile dosya çakışması yok.
