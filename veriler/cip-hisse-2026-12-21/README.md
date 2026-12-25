# Çip / yarı iletken şirketleri: hisse fiyatları ve temel mali göstergeler (21 Aralık 2026)

19 sembol: 18 şirket ve PHLX Yarı İletken Endeksi (SOX).
- **Tasarım:** NVIDIA, AMD, Broadcom, Qualcomm, Marvell, Arm.
- **Üretim ve bellek:** Intel, TSMC, Samsung Electronics, SK hynix, Micron.
- **Analog:** Texas Instruments, Analog Devices.
- **Ekipman:** ASML, Applied Materials, Lam Research, KLA, Tokyo Electron.

Son işlem günü ABD için 18 Aralık 2026, Kore ve Japonya için 21 Aralık 2026.

## Dosyalar

- `cip-hisse-2026-12-21.csv` / `.json`: ortak şema (`indicator, region, period, value, unit, status, source, source_url, note, tema`). `region` sütununda hisse sembolü var. İçerik:
  - Son 10 yılın ay sonu düzeltilmiş kapanışı (Aralık 2026 satırı "ay içi son gözlem").
  - Son kapanış, yılbaşından bu yana, 1 yıllık ve 5 yıllık getiri, 52 haftalık en yüksek ve en düşük kapanış.
  - ABD'de rapor veren 15 şirketin son 6 mali yılı: gelir, net kâr, brüt kâr, Ar-Ge gideri (milyon, raporlama para birimi).
  - Hesaplanan piyasa değeri.
- `ozet.csv`: şirket başına tek satır.
- `gunluk-2026-12-21.csv`: günlük kapanış, düzeltilmiş kapanış ve hacim. **Yalnızca yerelde tutulur, depoya konmaz** (aşağıya bakın).

## Yöntem ve sınırlılıklar

- Fiyatlar Yahoo Finance'ten alındı. Getiriler bölünme ve temettüye göre düzeltilmiş kapanışla, yerel para biriminde hesaplandı; kur etkisi yok.
- Mali veriler SEC EDGAR XBRL'den (`data.sec.gov` companyfacts) alındı; yalnızca yıllık 10-K ve 20-F dosyaları kullanıldı. Dönem `MY<yıl>` biçiminde, mali yılın bittiği yıla göre yazıldı (ör. NVIDIA MY2026, Ocak 2026'da biten yıl). Tam bitiş tarihi ve XBRL etiketi `note` sütununda.
  - Şirket gelir etiketini değiştirdiyse aday etiketler birleştirildi.
  - Samsung, SK hynix ve Tokyo Electron SEC'e rapor vermediği için mali satırları yok.
- Piyasa değeri = SEC'teki dolaşımdaki hisse sayısı (`dei:EntityCommonStockSharesOutstanding`, tarihi `note`'ta) × son kapanış. TSMC ve ASML depo sertifikası/çift kotasyon nedeniyle hesaplanmadı.
- Bilinen boşluklar:
  - Broadcom'un net kârı `NetIncomeLoss` etiketinde 2024'ten sonra yok.
  - TSMC'nin IFRS verisi XBRL'de 2024'te kalıyor.
  - Arm'ın hisse sayısı 31.03.2026 tarihli.
- Bu paket yatırım tavsiyesi değildir; yalnızca kamuya açık verilerin derlemesidir.

## Yeniden yayım

- Yahoo Finance verisinin yeniden yayım koşulları belirsiz. Ham dosyalar ve günlük seri depoya konmaz (`.gitignore`: `veriler/ham/hisse/`, `gunluk-*.csv`); depoda yalnızca türetilmiş satırlar bulunur.
- SEC EDGAR verisi ABD kamu malıdır. Ham companyfacts dosyaları büyük olduğu için (şirket başına 1–5 MB) depoya konmaz.
- Yeniden üretme: `python analiz/cip_hisse_veri.py` (indirir ve işler) ya da `python analiz/cip_hisse_veri.py --isle`. Yeni tarihli paket için `VERI_TARIHI=YYYY-AA-GG` verin.
