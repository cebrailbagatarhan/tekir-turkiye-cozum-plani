# Borç, kredi ve para arzı (2026-12-14)

Türkiye ve takvim paketlerindeki 19 ekonomi için kamu ve özel sektör borcu, toplam kredi ve geniş para büyümesi, **en eski veriden bugüne**. Toplam **22.092 satır**.

Dosyalar:
- `dot-borc-kredi-2026-12-14.csv` ve `.json`: veri (`note` sütununda kaynaktaki seri anahtarı var)
- `ham/borc_kredi/`: kaynaklardan indirilen ham seriler
- `../analiz/borc_kredi_veri.py`: indirip CSV/JSON üreten betik (`--isle` yalnız ham dosyalardan)

## Göstergeler

| Gösterge | Kaynak | Sıklık | Ülke | Dönem |
|---|---|---|---:|---|
| Merkezi yönetim borcu, GSYH % | IMF Küresel Borç Veritabanı | yıllık | 18 | 1950–2024 |
| Genel yönetim borcu, GSYH % | IMF GDD | yıllık | 16 | 1950–2024 |
| Kamu sektörü borcu, GSYH % | IMF GDD | yıllık | 3 | 1955–2024 |
| Hanehalkı, finansal olmayan şirket ve özel sektör borcu, GSYH % | IMF GDD | yıllık | 14 | 1950–2024 |
| Toplam kredi (özel sektör, hanehalkı, şirketler, genel yönetim, toplam), GSYH % | BIS WS_TC | çeyreklik | 20 | 1947-Q4 – 2026-Q2 |
| Geniş para, yıllık değişim | IMF MFS_MA (hesaplama) | aylık | 10 | 1999-01 – 2026-09 |

Türkiye: merkezi yönetim borcu 1950'den, BIS özel sektör kredisi 1986'dan, geniş para 2002'den.

## Öne çıkanlar

- **Genel yönetim borcu (2024, GSYH %):** Türkiye %26,0; Rusya %20,3; Almanya %63,9; ABD %120,8; İtalya %135,3; Japonya %236,7.
- **Türkiye, BIS (2026-Q2, GSYH %):** özel sektör kredisi %49,0 (hanehalkı %10,1, şirketler %38,9); genel yönetim %22,3; toplam %71,3.
- **Türkiye geniş para** Şubat 2026'da yıllık %37,7 büyüdü.

## Kontroller

- **BIS özel sektör kredisi (Türkiye):** `main`'deki `ekonomi-ek-2026-12-13.csv` serisiyle (BIS WS_CREDIT_GAP, 2005–) 86 çeyrekte en büyük fark 0,05 puan.
- **Çakışma:** PR #18–#28 ile dosya çakışması yok.

## Dikkat edilmesi gerekenler

- **İki kaynağın özel sektör borcu tanımı farklıdır.** IMF GDD'nin "borç araçları" kapsamı ticari kredi ve diğer borçları da içerebilir. Türkiye'de finansal olmayan şirket borcu GDD'de %126,7 (2023), BIS'te (yalnız kredi ve borç senetleri) %38,9. Karşılaştırmada aynı kaynağı kullanın.
- **BIS toplam kredisi** tüm kreditörlerden (yurt içi ve yurt dışı), piyasa değeriyle; Euro Bölgesi toplamı da var. Genel yönetim kredisi bazı ülkelerde yok.
- **Geniş para** ulusal para cinsinden stoktan hesaplanan 12 aylık değişimdir; IMF'nin tanım değişiklikleri (ör. euro ülkelerinin ulusal katkısı) kırılma yaratabilir. Yalnız 10 ülkede seri var.
- **GDD 2024'te bitiyor**, yıllık güncellenir.
