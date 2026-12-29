# Arşiv: Yapay Zekâ ve Ekonomi, Birleşik Arşiv (9.12.2026)

Bu klasör, repo sahibinin bilgisayarındaki "Yapay Zeka ve Ekonomi - Birlesik Arsiv 2026-12-09" klasörünün GitHub'a uygun hale getirilmiş kopyası. Klasör yapısı aynen korundu. Arşivin kendi açıklaması için `00 - Buradan Basla.md` dosyasına bakın.

## Yüklenmeyenler

- **84 PDF.** Bunların 59'u üçüncü tarafların belgesi: banka araştırma notları, NBER ve arXiv makaleleri, kurum raporları. Depo herkese açık olduğu için yeniden yayımlanmadılar. Kalan 25'i arşivin kendi raporları; repo sahibinin "PDF'ler hiç yüklenmesin" kararıyla onlar da dışarıda.
  - Her PDF'in yolu, türü, boyutu ve SHA-256 değeri `00 - Disarida Birakilan PDFler.csv` dosyasında.
  - Kaynak adresi arşivin kendi kayıtlarından bulunabilen 18 PDF'in adresi de aynı dosyada.
- **`02 .../Orijinal/Veriler.lnk`.** Yerel bir klasöre Windows kısayolu; başka bilgisayarda işe yaramaz.
- **`07 .../aei_*.csv.gzip.part` (2 dosya).** Yarım kalmış indirmeler.

`00 - Arsivi Ac.html` içindeki PDF bağlantıları bu yüzden bu kopyada açılmaz.

## Temizlenenler

Kaynak klasördeki asıl dosyalara dokunulmadı. Yalnız bu kopyada şu değişiklikler yapıldı:

- `00 - Dosya Envanteri.csv` ve `08 .../00 - Indirme Durumu.csv`: yerel kullanıcı klasörü yolları arşiv köküne göreli yola, arşiv dışındakiler `<yerel>\...` biçimine çevrildi.
- `04` klasöründeki 3 Excel dosyası: meta verideki kişi adı ve yerel mutlak dosya yolu silindi. Tablolara dokunulmadı.
- `03 .../Orijinal Kaynaklar/EA_UFE_Bulten.html`: kayıtlı sayfadaki oturum belirteci (`Liferay.authToken`) silindi.

## Tarama

Yüklemeden önce tüm dosyalar tarandı. Tarama zip ve gz içlerini, PDF, Excel ve HTML dosyalarını da kapsadı. Aranan desenler:

- API anahtarı ve parola
- Özel anahtar
- E-posta, telefon, IBAN ve TC kimlik numarası
- Yerel kullanıcı yolu ve kişi adı

Sonuçlar:

- **Kullanıcıya ait parola ya da anahtar bulunmadı.**
- **Belirteç benzeri dizgiler üçüncü taraf veri setlerinde kaldı.** Epoch AI ve layoffs.fyi verilerindeki makale bağlantılarında hediye ya da erişim belirteçleri var. Bunlar o veri setlerinin herkese açık sürümlerinde de duruyor.
- **E-posta adresleri yayımlanmış belgelerdeki kurumsal iletişim adresleri.**
- **Telefon ve kimlik numarası eşleşmelerinin hepsi sayısal veri** (ondalıklı değerler ve büyük tutarlar).
