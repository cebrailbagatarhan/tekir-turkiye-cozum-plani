# Türkiye'nin ülkelere göre dış ticareti (2026-12-15)

Türkiye'nin mal ihracatı ve ithalatı, ortak ülke ve ülke gruplarına göre, **aylık, 1960-01'den 2026-08'e**. Toplam **54.755 satır**.

Dosyalar:
- `dot-tr-dis-ticaret-ulkeler-2026-12-15.csv` ve `.json`: veri (`note`: IMF seri anahtarı; `tema`: "Ülke" ya da "Grup")
- `ham/tr_ticaret/imts_tur_secili.csv`: seçilen ortaklar için ham seri; `ilk30_2025.txt`: seçilen ülkeler
- `../analiz/tr_dis_ticaret_ulke_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyadan)

## Kaynak ve kapsam

- **Kaynak:** IMF Uluslararası Mal Ticareti İstatistikleri (IMTS, eski DOTS), Türkiye'nin bildirdiği veri (TÜİK). İhracat FOB, ithalat CIF, milyon ABD doları.
- **Ülkeler:** 2025 toplam ticaretine (ihracat + ithalat) göre ilk 30 ortak: Çin, Almanya, Rusya, ABD, İtalya, Fransa, Birleşik Krallık, İspanya, BAE, İsviçre, Irak, Romanya, Hollanda, Polonya, Güney Kore, Belçika, Bulgaristan, Mısır, Kazakistan, Hindistan, Suudi Arabistan, Yunanistan, Ukrayna, Çekya, Fas, Japonya, Malezya, İran, Brezilya, Macaristan.
- **Gruplar:** Dünya, Avrupa Birliği, Euro Bölgesi, gelişmiş ekonomiler, gelişmekte olan ekonomiler, Orta Doğu, Bağımsız Devletler Topluluğu, Afrika, gelişmekte olan Asya, Latin Amerika ve Karayipler.
- IMF'de toplam 242 ortak var; diğerleri ham dosyada yok, betikle indirilebilir.

## 2025

- **Toplam:** ihracat 273,2 milyar $, ithalat 365,4 milyar $.
- **En büyük ihracat pazarları:** Almanya 22,2; Birleşik Krallık 16,8; ABD 16,3; İtalya 13,2; Irak 12,4 milyar $.
- **En büyük ithalat kaynakları:** Çin 49,6; Rusya 42,4; Almanya 30,1; ABD 18,1; İsviçre 15,8 milyar $.

## Kontroller ve dikkat

- **Dünya toplamı:** 2025 ihracatı (273.234 milyon $), PR #25'teki IMF IMTS dünya serisiyle aynı.
- **Ülke dağılımı:** TÜİK'in ülke atamasına dayanır. İthalat menşe ülkeye, ihracat gönderilen ülkeye göredir. İsviçre'den ithalatta altının payı yüksektir; ürün kırılımı bu pakette yok.
- **Erken yıllar:** bazı ülkelerde seri geç başlar ya da boşluklu olabilir (ör. Rusya, Ukrayna ve Kazakistan 1993'te, Çin 1965'te başlıyor).
- **Boyut:** CSV 11 MB, JSON 16 MB.
- **Çakışma:** main ve açık PR #10–#34 ile dosya çakışması yok.
