# Türkiye'nin sermaye akımları: ödemeler dengesi finans hesabı (2026-12-15)

Türkiye'ye giren ve çıkan sermaye; doğrudan yatırım, portföy, türev, diğer yatırım ve rezervler, **çeyreklik, 1984-Q1'den 2026-Q2'ye**. Toplam **2.588 satır**.

Dosyalar:
- `dot-tr-sermaye-akimlari-2026-12-15.csv` ve `.json`: veri (`note`: IMF seri anahtarı)
- `ham/sermaye/imf_bop_tur_finans.csv`: IMF'den indirilen ham seri (yalnız seçilen kalemler)
- `../analiz/tr_sermaye_akimlari_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Kaynak ve işaretler

- **Kaynak:** IMF ödemeler dengesi veri seti (BOP, BPM6), Türkiye, milyon ABD doları; veri TCMB'nin.
- **Varlıklar** (yurt dışına çıkış): artı, Türkiye yerleşiklerinin yurt dışında varlık edinmesidir.
- **Yükümlülükler** (Türkiye'ye giriş): artı, yabancıların Türkiye'ye yatırımıdır.
- **Net** = varlık − yükümlülük. Eksi değer net sermaye girişi demektir.
- **Rezerv varlıklar:** artı, rezerv artışıdır.

## Kalemler

Finans hesabı (net); doğrudan yatırımlar, portföy yatırımları ve diğer yatırımlar (varlık, yükümlülük, net); portföyde yabancıların borç senedi ve hisse senedi alımları; finansal türevler (net, 1998–); rezerv varlıklar; sermaye hesabı; net hata ve noksan.

## Yıllık toplamlar (milyon $)

| | 2022 | 2023 | 2024 | 2025 |
|---|---:|---:|---:|---:|
| Doğrudan yatırım girişi (yükümlülük) | 14.776 | 10.621 | 11.662 | 12.971 |
| Portföy girişi (yükümlülük) | −17.039 | 8.363 | 23.386 | 17.528 |
| – borç senetleri | −13.552 | 6.146 | 23.990 | 10.228 |
| – hisse senetleri | −3.487 | 2.217 | −604 | 7.300 |
| Diğer yatırım girişi (kredi, mevduat vb.) | 42.882 | 44.483 | 24.585 | 39.833 |
| Rezerv varlıklar | 12.311 | −2.027 | 558 | −22.027 |
| Net hata ve noksan | 23.293 | 4.626 | −7.741 | −5.936 |
| Finans hesabı, net | −23.410 | −37.399 | −20.894 | −36.415 |

## Kontroller

- **Ödemeler dengesi özdeşliği:** cari denge + sermaye hesabı + net hata ve noksan = finans hesabı; 170 çeyreğin hepsinde fark 0. (Cari denge PR #25'te.)
- **Finans hesabı bileşenleri:** doğrudan + portföy + türev + diğer + rezerv = finans hesabı; fark 0.
- **Çakışma:** main ve açık PR #10–#35 ile dosya çakışması yok.

## Dikkat

- IMF'deki seri TCMB'nin bir önceki yayınına göre olabilir; TCMB'nin son revizyonlarından küçük farklar çıkabilir.
- Aylık seri TCMB EVDS'de var; anahtar gerektiği için alınmadı.
