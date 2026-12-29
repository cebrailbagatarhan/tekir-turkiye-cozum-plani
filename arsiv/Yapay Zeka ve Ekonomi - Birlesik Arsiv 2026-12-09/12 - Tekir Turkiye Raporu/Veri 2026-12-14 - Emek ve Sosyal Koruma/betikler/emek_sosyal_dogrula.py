"""Paketteki satırları kaynak API'den yeniden okuyarak doğrular.

Kullanım: python -I dogrula.py <paket.json> [ornek_sayisi]
Türkiye'nin her göstergedeki son değeri ve rastgele bir örneklem, satırın
source_url adresinden yeniden çekilir ve paketteki değerle karşılaştırılır.
"""
import csv, io, json, random, sys, time, urllib.request

sys.stdout.reconfigure(encoding="utf-8")

rows = json.load(open(sys.argv[1], encoding='utf-8'))
n = int(sys.argv[2]) if len(sys.argv) > 2 else 25
random.seed(20261214)

son = {}
for r in rows:
    if r['region'] == 'TR':
        k = r['indicator']
        if k not in son or r['period'] > son[k]['period']:
            son[k] = r
ornek = list(son.values()) + random.sample(rows, n)


def getir(url):
    if 'sdmx.oecd.org' in url:
        url += ('&' if '?' in url else '?') + 'format=csvfilewithlabels'
    req = urllib.request.Request(url, headers={'User-Agent': 'veri-dogrulama/1.0'})
    for deneme in range(4):
        try:
            return urllib.request.urlopen(req, timeout=120).read().decode('utf-8-sig')
        except Exception as e:  # OECD hız sınırı için bekle
            hata = e
            time.sleep(5 * (deneme + 1))
    raise hata


SINIF = {'kazası oranı, tüm sektörler': 'ECO_AGGREGATE_TOTAL', 'kazası oranı, inşaat': 'ECO_AGGREGATE_CON',
         'kazası oranı, imalat': 'ECO_AGGREGATE_MAN', 'en az bir yardım': 'SOC_CONTIG_TOTAL',
         'yaşlılık aylığı': 'SOC_CONTIG_PENSION', 'işsizlik ödeneği': 'SOC_CONTIG_UNE',
         'çocuk/aile': 'SOC_CONTIG_CHILD', 'engelli yardımı': 'SOC_CONTIG_DISAB',
         'kırılgan': 'SOC_CONTIG_VULN'}


def deger(r, txt):
    url = r['source_url']
    if 'rplumber.ilo.org' in url:
        for x in csv.DictReader(io.StringIO(txt)):
            if x['time'] != r['period']:
                continue
            if 'SDG_0131' in url and x.get('sex') != 'SEX_T':
                continue
            beklenen = [c for ad, c in SINIF.items() if ad in r['indicator']]
            if beklenen and x.get('classif1') != beklenen[0]:
                continue
            yield float(x['obs_value'])
    elif 'sdmx.oecd.org' in url:
        for x in csv.DictReader(io.StringIO(txt)):
            if x['TIME_PERIOD'] == r['period'] and x['OBS_VALUE']:
                yield float(x['OBS_VALUE'])
    else:  # Eurostat JSON-stat, tek hücre
        d = json.loads(txt)
        for v in d['value'].values():
            yield float(v)


tamam = hata = 0
satirlar = []
for r in ornek:
    try:
        vals = list(deger(r, getir(r['source_url'])))
        ok = any(abs(v - r['value']) < 0.0015 for v in vals)
        durum = 'TUTTU' if ok else f'FARKLI {vals[:6]}'
    except Exception as e:
        ok, durum = False, f'HATA {e}'
    tamam += ok
    hata += not ok
    satirlar.append(f"| {r['indicator']} | {r['region']} | {r['period']} | {r['value']} | {durum} |")
    time.sleep(1.5)

print('| Gösterge | Bölge | Dönem | Paketteki değer | Sonuç |')
print('|---|---|---|---|---|')
print('\n'.join(satirlar))
print(f'\n{len(ornek)} satır kontrol edildi: {tamam} tuttu, {hata} tutmadı.')
