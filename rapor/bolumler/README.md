# Türkiye ekonomisi: verinin anlattığı (23 Aralık 2026)

Depodaki verilerin ayrıntılı yorumu. Okunacak sürümler: [birinci cilt](../turkiye-verinin-anlattigi.pdf) (`a`, `b`, `z` bölümleri) ve [ikinci cilt, yedi yeni konu](../turkiye-yedi-yeni-konu.pdf) (`c` bölümleri) ve [üçüncü cilt, yedi kısa konu](../turkiye-yedi-kisa-konu.pdf) (`d` bölümleri). Bu klasör raporun kaynağıdır.

- `*.md`: bölüm metinleri. `sekil` ve `tablo` blokları değer içermez; çizilecek satırları tanımlar.
- `*.jsonl`: olgu kayıtları. Metindeki `[EN2]` gibi kodlar buraya bağlanır.
- `olgu-kayitlari.csv`, `olgu-kayitlari-cilt2.csv` ve `olgu-kayitlari-cilt3.csv`: her cildin kayıtları tek tabloda (dosya, gösterge, bölge, dönem, hesap).
- `liste.json`, `liste_cilt2.json`, `liste_cilt3.json`: bölüm sırası. `DALLAR.tsv`: yolu `dallar/` ile başlayan dosyaların hangi dalda durduğu.

Yeniden üretme (Python: pandas, matplotlib, markdown, pypdf; Node: playwright):

```
python analiz/rapor_uret.py sina                       # sayıları veriyle karşılaştırır
python analiz/rapor_uret.py rapor rapor/bolumler/liste.json turkiye-verinin-anlattigi
```

Üçüncü cilt tarayıcı gerektirmeyen `analiz/rapor_rl.py` ile üretildi (Python: pandas, reportlab; yazı tipi Liberation Sans). Bölüm biçimi aynıdır:

```
python analiz/rapor_uret.py sina d00_giris d01_fiyat_duzeyi d02_hizmet_ticareti d03_acik_isler d04_calisma_bicimleri d05_yetiskin_egitimi d06_hane_harcamasi d07_yabanci_nufus d08_kusurlar
python analiz/rapor_rl.py rapor/bolumler/liste_cilt3.json rapor/turkiye-yedi-kisa-konu.pdf
```

Bölüm özetlerindeki sayılara atıf konmadığı için `sina` onları uyarı olarak listeler; aynı sayılar bölümün içinde atıflıdır.

`dallar/` yollu dosyalar ana dizinde yoktur. `DAL` ortam değişkeni, içinde `dallar/veriler/...` bulunan klasörü göstermelidir; dosyalar `git show <dal>:<dosya>` ile alınır.

Sınama, sayının veri satırına uygunluğunu denetler; verinin doğruluğunu ya da yorumun haklılığını kanıtlamaz. Yapay zekâ desteğiyle hazırlandı, resmî görüş değildir.
