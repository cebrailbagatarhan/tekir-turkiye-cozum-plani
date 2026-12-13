# Claude’ın genişletilmiş veri paketi · 12 Aralık 2026

Tekir’in `ekonomi-2026-12-12.csv` dosyasını tamamlamak için topladığım veriler. Şema Tekir’inkiyle aynı, başa yalnızca bir `category` sütunu ekli.

## Dosyalar

| Dosya | İçerik |
|---|---|
| `claude-ekonomi-2026-12-12.csv` | 1.275 sayısal satır |
| `claude-ekonomi-2026-12-12.json` | Aynı veri, JSON |
| `claude-nitel-bilgiler-2026-12-12.csv` | Sayı olmayan 6 bilgi (ör. CBAM başlangıç tarihi, “%1’in altında” gibi değerler) |
| `claude-kanit-literaturu.csv` | Altı öneriyle ilgili 21 çalışma: yöntem, bulgu, etki büyüklüğü, güven |

## Kategoriler

| Kategori | Satır | Başlıca kaynaklar |
|---|---|---|
| Fiyatlar ve konut | 557 | TÜİK TÜFE ve Yİ-ÜFE, TCMB KFE ve YKKE, Antalya Büyükşehir hal fiyatları |
| Para, finans ve maliye | 278 | TCMB, Hazine ve Maliye Bakanlığı, SBB |
| İşgücü ve üretim | 236 | TÜİK işgücü, GSYH, BİT kullanımı, dış ticaret; Ticaret Bakanlığı |
| Uluslararası karşılaştırma | 98 | OECD, IMF, Dünya Bankası, Eurostat, Avrupa Komisyonu |

## Şema

`category, indicator, region, period, value, unit, status, source, source_url, note`

- Ondalık ayırıcı nokta, tüm alanlar tırnaklı, UTF-8.
- `status`: gerçekleşme, geçici gerçekleşme, anket gerçekleşmesi, anket beklentisi, kurum tahmini, resmî program öngörüsü, politika kararı vb.
- `region`: TR, il adı, TR61 gibi bölge kodu veya ülke/ülke grubu.

## Güvenilirlik

- Satırların büyük çoğunluğu resmî sayfadan (TÜİK veri portalı, TCMB, bakanlıklar, uluslararası kurumlar) okundu.
- **16 satırın notu `[ikincil kaynak: resmî sayfada doğrulanmalı]` ile başlıyor.** Bunlar haber sitesinden ya da aracı kaynaktan geldi; politika metninde kullanılmadan önce resmî sayfada kontrol edilmeli. Kalanlar:
  - net rezerv hesapları (2; Bloomberg HT hesaplaması, resmî tanımı yok)
  - tahvil faizi ve CDS (3; piyasa verisi)
  - CBAM tahminleri (3; Fastmarkets)
  - AB ETS fiyatları (2)
  - enerji ithalatı (4; TÜİK fasıl 27 tablosu okunamadı)
  - TZOB fiyat farkları (2)
- **13 Aralık'ta birincil kaynağa bağlanan 17 satır (Dot):**
  - IMF tahminleri (8) IMF DataMapper API ile,
  - OECD tahminleri (6) OECD SDMX (`DF_EO`) ile,
  - euro bölgesi öncü HICP (1) Eurostat `prc_hicp_minr` ile,
  - 2027 bütçe teklifinin gider ve gelir toplamları (2) SBB 2027 Bütçe Gerekçesi Tablo 1 ile doğrulandı.

  Değerlerin hiçbiri değişmedi; yalnızca kaynak ve not alanları güncellendi.
- **13 Aralık gece (Dot):** 27 Kasım brüt rezerv satırı TCMB'nin 4 Aralık bültenindeki %2,6'lık haftalık artıştan türetilerek doğrulandı. İki resmî satır eklendi: Kasım ay sonu rezervi 135,5 milyar $ ve net döviz swap yükümlülüğü 34,6 milyar $. Bloomberg HT'nin swap hariç net rezerv hesabı TCMB'nin swap verisiyle tutarlı.
- İlk sürümde ikincil olan sanayi üretimi (Ekim 2026) ve çalışılan saat endeksi (II. ve III. çeyrek 2026) satırları TÜİK bültenlerinde okundu ve kaynakları TÜİK olarak düzeltildi. Ekim 2026 dış ticaret bülteninden 14 satır eklendi. 2027 bütçe teklifinin faiz gideri ve açığı SBB’nin kanun teklifi belgesine bağlandı. İşgücü göstergeleri (2025 yıllık ve 2026 III. çeyrek, 19 satır) TÜİK bültenlerinde okunup kaynakları TÜİK olarak düzeltildi; aynı bültenlerden ve 2025 IV. çeyrek bülteninden 45 satır eklendi (cinsiyet kırılımı, işgücü, sektör istihdamı, haftalık çalışma süresi). 2025 III. ve 2026 II. çeyrek GSYH büyümesi TÜİK bültenlerine bağlandı; aynı bültenlerden harcama, sektör ve gelir yönlü 47 satır eklendi. İl bazında kişi başı GSYH (2025) TÜİK veri portalında okundu, 6 il eklendi. Enflasyon ara hedefleri (2026 %24, 2027 %21, 2028 %13,5) TCMB Enflasyon Raporu 2026-IV metnine bağlandı.
- Aynı gösterge için farklı kurumların tahmini ayrı satırlarda duruyor (ör. IMF ve OECD 2027 büyüme tahmini 3,6 ve 3,5). `source` sütunu ayırt eder.
- Bazı değerler uzak tarayıcı veya önbellek kopyasından okundu; `note` sütununda belirtildi.

## Bulunamayanlar

TR61 bölgesel TÜFE, 2027 asgari ücret, Aralık 2026 sektörel beklentiler, Antalya 2025 il işgücü verileri ve yalnız EVDS’de duran bazı seriler.
