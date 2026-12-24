# Türkiye ekonomisi: verinin anlattığı (23 Aralık 2026)

Depodaki verilerin ayrıntılı yorumu. Okunacak sürümler: [birinci cilt](../turkiye-verinin-anlattigi.pdf) (`a`, `b`, `z` bölümleri) ve [ikinci cilt, yedi yeni konu](../turkiye-yedi-yeni-konu.pdf) (`c` bölümleri). Bu klasör raporun kaynağıdır.

- `*.md`: bölüm metinleri. `sekil` ve `tablo` blokları değer içermez; çizilecek satırları tanımlar.
- `*.jsonl`: olgu kayıtları. Metindeki `[EN2]` gibi kodlar buraya bağlanır.
- `olgu-kayitlari.csv` ve `olgu-kayitlari-cilt2.csv`: iki cildin kayıtları tek tabloda (dosya, gösterge, bölge, dönem, hesap).
- `liste.json`, `liste_cilt2.json`: bölüm sırası. `DALLAR.tsv`: yolu `dallar/` ile başlayan dosyaların hangi dalda durduğu.

Yeniden üretme (Python: pandas, matplotlib, markdown, pypdf; Node: playwright):

```
python analiz/rapor_uret.py sina                       # sayıları veriyle karşılaştırır
python analiz/rapor_uret.py rapor rapor/bolumler/liste.json turkiye-verinin-anlattigi
```

`dallar/` yollu dosyalar ana dizinde yoktur. `DAL` ortam değişkeni, içinde `dallar/veriler/...` bulunan klasörü göstermelidir; dosyalar `git show <dal>:<dosya>` ile alınır.

Sınama, sayının veri satırına uygunluğunu denetler; verinin doğruluğunu ya da yorumun haklılığını kanıtlamaz. Yapay zekâ desteğiyle hazırlandı, resmî görüş değildir.
