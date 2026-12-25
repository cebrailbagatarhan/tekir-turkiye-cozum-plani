#!/usr/bin/env python3
"""Çin sanayi üretimi geçmişi, Çin Ulusal İstatistik Bürosu (NBS) kaynaklı (14 Aralık 2026).

Çıktı: veriler/dot-cin-sanayi-2026-12-14.csv / .json (şema: indicator, region, period, value, unit, status, source,
source_url, note, tema)
Kullanım: python3 analiz/cin_sanayi_veri.py          (NBS bülten listesini yeniden tarar)
          python3 analiz/cin_sanayi_veri.py --isle   (yalnız veriler/ham/cin_sanayi/ içeriğinden üretir)

Kaynaklar
- Yıllık, 1978–2024: China Statistical Yearbook 2025, tablo 3-4 (önceki yıl=100) ve 3-5 (1978=100), "Industry" sütunu.
  Tablolar NBS sitesinde yalnız görüntü (JPEG) olarak yayımlandığı için değerler elle okundu ve
  veriler/ham/cin_sanayi/yillik_3-4_3-5.csv dosyasına yazıldı. Her yıl, iki tablodan çıkan büyüme oranları
  0,1 puan içinde tutuyor; betik bunu çalışırken yeniden sınar.
- Yıllık, 2025: 2025 Ulusal Ekonomik ve Sosyal Kalkınma İstatistik Bülteni ("全部工业增加值 ... 比上年增长").
- Aylık, Aralık 2021–: NBS aylık "规模以上工业增加值" bültenleri (www.stats.gov.cn/sj/zxfb/). Başlıkta aylık oran
  yoksa (ör. "1—4月份" birikimli başlık) bülten metnindeki "X月份，规模以上工业增加值同比…" cümlesi okunur.
NBS veri portalı (data.stats.gov.cn) otomatik istemcilere kapalı olduğu için (HTTP 403) kullanılmadı.
"""
import csv
import html
import json
import pathlib
import re
import sys
import time
import urllib.request

KOK = pathlib.Path(__file__).resolve().parent.parent
HAM = KOK / "veriler" / "ham" / "cin_sanayi"
CIKTI = KOK / "veriler" / "dot-cin-sanayi-2026-12-14"
UA = {"User-Agent": "tekir-veri-indir/1.0"}
ZXFB = "https://www.stats.gov.cn/sj/zxfb/"
YB = "https://www.stats.gov.cn/sj/ndsj/2025/indexeh.htm"
SRC = "Çin Ulusal İstatistik Bürosu (NBS)"
TEMA = "Sanayi"


def getir(url, zaman=60):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=zaman) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            if i == 2:
                print("  !", url, e, file=sys.stderr)
            time.sleep(3)
    return None


def metin(url):
    t = getir(url)
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", " ", t))) if t else ""


def liste_tara():
    """NBS 'en son yayımlar' arşivinden sanayi katma değeri bültenlerini ve yıllık bültenleri toplar."""
    out, seen = [], set()
    for i in range(0, 120):
        t = getir(ZXFB + ("" if i == 0 else f"index_{i}.html"), 40)
        if not t:
            break
        for u, ad in re.findall(r'href="\./(\d{6}/t\d+_\d+\.html)"[^>]*title="([^"]+)"', t):
            ad = ad.strip()
            ilgili = ("规模以上工业增加值" in ad or ("统计公报" in ad and "国民经济" in ad)) and "利润" not in ad
            if ilgili and u not in seen:
                seen.add(u)
                out.append([u, ad])
        time.sleep(0.7)
    HAM.mkdir(parents=True, exist_ok=True)
    (HAM / "zxfb_liste.json").write_text(json.dumps(out, ensure_ascii=False, indent=0))
    print("liste:", len(out))


satirlar = []


def ekle(indicator, period, value, unit, status, url, note):
    satirlar.append(dict(indicator=indicator, region="Çin", period=str(period), value=round(float(value), 4), unit=unit,
                         status=status, source=SRC, source_url=url, note=note, tema=TEMA))


def aylik(tara_govde):
    liste = json.loads((HAM / "zxfb_liste.json").read_text())
    govde_dosya = HAM / "govde_okumalari.json"
    govde = json.loads(govde_dosya.read_text()) if govde_dosya.exists() else {}
    ay = {}
    for u, ad in liste:
        m = re.match(r"(\d{4})年(\d{1,2})(?:[—\-–](\d{1,2}))?月份规模以上工业增加值(增长|下降)([\d.]+)%", ad)
        if not m:
            continue
        y, a, b, yon, v = m.groups()
        v = float(v) * (1 if yon == "增长" else -1)
        if b is None:
            ay.setdefault(f"{y}-{int(a):02d}", (v, u, "başlık"))
        elif int(a) == 1 and int(b) == 2:
            ay.setdefault(f"{y}-02", (v, u, "başlık; Ocak–Şubat birlikte"))
        else:  # birikimli başlık: ayın kendi oranı metinden okunur
            k = f"{y}-{int(b):02d}"
            if u not in govde and tara_govde:
                x = metin(ZXFB + u)
                mm = re.search(r"(?<![—\-–\d])" + str(int(b)) + r"月份，规模以上工业增加值同比(?:实际)?(增长|下降)([\d.]+)%", x)
                govde[u] = None if not mm else float(mm.group(2)) * (1 if mm.group(1) == "增长" else -1)
                time.sleep(1)
            if govde.get(u) is not None:
                ay.setdefault(k, (govde[u], u, "bülten metni (başlık birikimli)"))
    for u, ad in liste:  # "上半年" (ilk yarı) başlıklı Haziran bültenleri
        m = re.match(r"(\d{4})年上半年规模以上工业增加值", ad)
        if m and f"{m.group(1)}-06" not in ay:
            if u not in govde and tara_govde:
                x = metin(ZXFB + u)
                mm = re.search(r"(?<![—\-–\d])6月份，规模以上工业增加值同比(?:实际)?(增长|下降)([\d.]+)%", x)
                govde[u] = None if not mm else float(mm.group(2)) * (1 if mm.group(1) == "增长" else -1)
            if govde.get(u) is not None:
                ay[f"{m.group(1)}-06"] = (govde[u], u, "bülten metni (başlık ilk yarı)")
    govde_dosya.write_text(json.dumps(govde, ensure_ascii=False, indent=0))
    for k in sorted(ay):
        v, u, kay = ay[k]
        ekle("Sanayi katma değeri, büyük ölçekli işletmeler, yıllık % değişim (aylık)", k, v, "%", "gerçekleşme", ZXFB + u,
             "Yıllık ciro 20 milyon yuan üzeri sanayi işletmeleri; fiyat etkisinden arındırılmış reel değişim, "
             f"geçen yılın aynı ayına göre. Kaynak: {kay}.")
    return ay


def yillik():
    rows = list(csv.DictReader((HAM / "yillik_3-4_3-5.csv").open()))
    yb = {int(r["yil"]): float(r["sanayi_onceki_yil_100"]) for r in rows}
    sv = {int(r["yil"]): float(r["sanayi_1978_100"]) for r in rows}
    for y in range(1979, max(sv) + 1):  # iki tablo arasında tutarlılık sınaması
        fark = abs(100 * sv[y] / sv[y - 1] - yb[y])
        assert fark <= 0.11, (y, yb[y], fark)
    for y, v in yb.items():
        ekle("Sanayi üretimi, yıllık % değişim", y, v - 100, "%", "gerçekleşme", YB,
             "NBS milli gelir hesapları: sanayi (madencilik, imalat, elektrik-gaz-su) katma değeri, sabit fiyatlarla, "
             "önceki yıla göre değişim. China Statistical Yearbook 2025, tablo 3-4 (önceki yıl=100) değeri − 100.")
    for y, v in sv.items():
        ekle("Sanayi katma değeri hacim endeksi (1978=100)", y, v, "endeks (1978=100)", "gerçekleşme", YB,
             "China Statistical Yearbook 2025, tablo 3-5, sabit fiyatlar.")
    liste = json.loads((HAM / "zxfb_liste.json").read_text())
    for u, ad in liste:
        m = re.match(r"中华人民共和国(\d{4})年国民经济和社会发展统计公报", ad)
        if not m or int(m.group(1)) <= max(yb):
            continue
        dosya = HAM / f"bulten_{m.group(1)}.txt"
        if not dosya.exists():
            x = metin(ZXFB + u)
            mm = re.search(r"全部工业增加值[\d.]+亿元，比上年(增长|下降)([\d.]+)%", x)
            if mm:
                dosya.write_text(mm.group(0))
        if dosya.exists():
            mm = re.search(r"(增长|下降)([\d.]+)%", dosya.read_text())
            ekle("Sanayi üretimi, yıllık % değişim", m.group(1), float(mm.group(2)) * (1 if mm.group(1) == "增长" else -1), "%",
                 "ön veri", ZXFB + u, f"{m.group(1)} İstatistik Bülteni, toplam sanayi katma değeri (全部工业增加值), reel; "
                 "yıllık tabloda revize edilebilir.")


if __name__ == "__main__":
    if "--isle" not in sys.argv:
        liste_tara()
    aylik(tara_govde="--isle" not in sys.argv or not (HAM / "govde_okumalari.json").exists())
    yillik()
    satirlar.sort(key=lambda r: (r["indicator"], r["period"]))
    with open(f"{CIKTI}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(satirlar[0]), quoting=csv.QUOTE_NONNUMERIC)
        w.writeheader()
        w.writerows(satirlar)
    pathlib.Path(f"{CIKTI}.json").write_text(json.dumps(
        {"baslik": "Çin sanayi üretimi geçmişi (NBS)", "tarih": "2026-12-14", "satir": len(satirlar),
         "sema": list(satirlar[0]), "veri": satirlar}, ensure_ascii=False, separators=(",", ":")))
    from collections import Counter
    print(len(satirlar), "satır", dict(Counter(r["indicator"] for r in satirlar)))
