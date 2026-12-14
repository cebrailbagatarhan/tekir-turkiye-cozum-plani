"""Emek piyasası kurumları, iş güvenliği ve sosyal koruma paketi.

Kullanım: python -I paket.py <ham_klasor> <cikti_onek>
Girdi: ILOSTAT rplumber CSV'leri, OECD SDMX CSV'leri, Eurostat JSON-stat.
Çıktı: <onek>.csv ve <onek>.json (şema: indicator, region, period, value, unit,
status, source, source_url, note, tema).
"""
import csv, json, os, sys, itertools

HAM, ONEK = sys.argv[1], sys.argv[2]
YIL0 = 2015
ILO_UL = {'TUR': 'TR', 'BRA': 'BR', 'POL': 'PL', 'ROU': 'RO', 'MEX': 'MX',
          'IDN': 'ID', 'HUN': 'HU', 'ZAF': 'ZA'}
OECD_UL = {'TUR': 'TR', 'POL': 'PL', 'HUN': 'HU', 'MEX': 'MX', 'DEU': 'DE',
           'BRA': 'BR', 'ROU': 'RO', 'IDN': 'ID', 'ZAF': 'ZA',
           'OECD': 'OECD', 'OECD_REP': 'OECD'}
ES_UL = {'TR': 'TR', 'PL': 'PL', 'RO': 'RO', 'HU': 'HU', 'DE': 'DE', 'EU27_2020': 'AB-27'}
ILO_STATUS = {'M': 'Model tabanlı uzatma', 'B': 'Seride kırılma', 'U': 'Güvenilirliği düşük',
              'I': 'Atanmış değer', 'A': 'Düzeltilmiş'}
rows = []


def ekle(ind, reg, per, val, unit, status, src, url, note, tema):
    rows.append(dict(indicator=ind, region=reg, period=str(per), value=round(float(val), 3),
                     unit=unit, status=status, source=src, source_url=url, note=note, tema=tema))


def oku(ad):
    return list(csv.DictReader(open(os.path.join(HAM, ad), encoding='utf-8-sig')))


# ---------------- ILOSTAT ----------------
SOZLUK = {}
for v in ('source', 'note_source', 'note_indicator'):
    yol = os.path.join(HAM, f'dic_{v}.csv')
    SOZLUK[v] = {}
    if os.path.exists(yol):
        for r in csv.reader(open(yol, encoding='utf-8-sig')):
            if len(r) >= 2:
                SOZLUK[v].setdefault(r[0], r[1])


def ilo_url(i, ulke):
    return f'https://rplumber.ilo.org/data/indicator/?id={i}&ref_area={ulke}&format=.csv'


def ilo(dosya, ind_id, secici, ad_fn, unit, tema, note, ulkeler=None, son_yil=None):
    for r in oku(dosya):
        if r['ref_area'] not in ILO_UL or not r['obs_value']:
            continue
        if ulkeler and r['ref_area'] not in ulkeler:
            continue
        y = int(r['time'])
        if y < YIL0 or (son_yil and y > son_yil):
            continue
        ad = secici(r)
        if not ad:
            continue
        st = r.get('obs_status', '')
        status = 'kurum tahmini' if st in ('M', 'I') else 'gerçekleşme'
        n = note
        if st:
            n += f' ILO gözlem durumu: {st} ({ILO_STATUS.get(st, st)}).'
        kay = SOZLUK['source'].get(r.get('source', ''))
        if kay:
            n += f' ILO kaynak: {kay}.'
        for alan in ('note_source', 'note_indicator'):
            kod = r.get(alan, '')
            if kod:
                n += ' ILO notu: ' + '; '.join(SOZLUK[alan].get(c, c) for c in kod.split('_')) + '.'
        ekle(ad_fn(ad), ILO_UL[r['ref_area']], y, r['obs_value'], unit, status,
             f'ILOSTAT ({ind_id})', ilo_url(ind_id, r['ref_area']), n, tema)


INJ = {'ECO_AGGREGATE_TOTAL': 'tüm sektörler', 'ECO_AGGREGATE_CON': 'inşaat',
       'ECO_AGGREGATE_MAN': 'imalat'}
# Güney Afrika: ILOSTAT değerleri 100.000 çalışan başına 500-900 aralığında; birim tutarsız
# göründüğü için alınmadı (README'de not edildi).
ilo('ilo_INJ_FATL_ECO_RT_A.csv', 'INJ_FATL_ECO_RT_A',
    lambda r: INJ.get(r['classif1']) if r['ref_area'] != 'ZAF' else None,
    lambda s: f'Ölümlü iş kazası oranı, {s}', '100.000 çalışan başına', 'İş güvenliği',
    'Yüz bin çalışan başına ölümle sonuçlanan iş kazası. Kaynak ülkenin idari kayıtları '
    '(Türkiye için SGK) olduğundan kapsam ve bildirim farkları ülke karşılaştırmasını etkiler. '
    'Türkiye 2021 sonrası "Reference group coverage: Employees" notu taşıyor; 2020 ve öncesiyle '
    'karşılaştırırken payda farkına dikkat.')

ilo('ilo_SDG_1041_NOC_RT_A.csv', 'SDG_1041_NOC_RT_A', lambda r: 'x',
    lambda s: 'Emek payı (emek gelirinin GSYH payı)', '%', 'Gelir dağılımı',
    'SDG 10.4.1. Ücretliler ve kendi hesabına çalışanların tahmini emek geliri dahil.',
    son_yil=2025)

SOC = {'SOC_CONTIG_TOTAL': 'en az bir yardım (toplam nüfus)',
       'SOC_CONTIG_PENSION': 'yaşlılık aylığı alan emeklilik yaşı üstü',
       'SOC_CONTIG_UNE': 'işsizlik ödeneği alan işsiz',
       'SOC_CONTIG_CHILD': 'çocuk/aile yardımı alan çocuk',
       'SOC_CONTIG_DISAB': 'engelli yardımı alan ağır engelli',
       'SOC_CONTIG_VULN': 'sosyal yardım alan kırılgan kişi'}
ilo('ilo_SDG_0131_SEX_SOC_RT_A.csv', 'SDG_0131_SEX_SOC_RT_A',
    lambda r: SOC.get(r['classif1']) if r['sex'] == 'SEX_T' else None,
    lambda s: f'Sosyal koruma kapsamı, {s}', '%', 'Sosyal koruma',
    'SDG 1.3.1, ILO Dünya Sosyal Koruma Veritabanı. İlgili grupta nakdi yardım alanların payı.')

# Sendika ve toplu sözleşme: OECD üyesi olmayan karşılaştırma ülkeleri için ILO
NON_OECD = {'BRA', 'ROU', 'IDN', 'ZAF'}
ilo('ilo_ILR_TUMT_NOC_RT_A.csv', 'ILR_TUMT_NOC_RT_A', lambda r: 'x',
    lambda s: 'Sendika yoğunluğu', '% (ücretli)', 'Çalışma ilişkileri',
    'Sendika üyesi ücretlilerin tüm ücretlilere oranı. OECD üyesi olmayan ülkeler için ILOSTAT; '
    'OECD üyeleri için OECD/AIAS ICTWSS satırlarına bakın.', ulkeler=NON_OECD)
ilo('ilo_ILR_CBCT_NOC_RT_A.csv', 'ILR_CBCT_NOC_RT_A', lambda r: 'x',
    lambda s: 'Toplu sözleşme kapsamı', '% (ücretli)', 'Çalışma ilişkileri',
    'Toplu sözleşmeyle kapsanan ücretlilerin payı. OECD üyesi olmayan ülkeler için ILOSTAT; '
    'OECD üyeleri için OECD/AIAS ICTWSS satırlarına bakın.', ulkeler=NON_OECD)

# ---------------- OECD ----------------
OECD_API = 'https://sdmx.oecd.org/public/rest/data/'


def oecd_status(r):
    return 'kurum tahmini' if r.get('OBS_STATUS') in ('E', 'P', 'F') else 'gerçekleşme'


# Vergi takozu (Taxing Wages)
TW = {('AV_TW', 'S_C0', 'AW100'): ('Vergi takozu, bekâr, çocuksuz, ortalama ücretin %100\'ü', '% (işgücü maliyeti)'),
      ('AV_TW', 'S_C0', 'AW67'): ('Vergi takozu, bekâr, çocuksuz, ortalama ücretin %67\'si', '% (işgücü maliyeti)'),
      ('AV_TW', 'C_C2', 'AW100'): ('Vergi takozu, tek gelirli evli, 2 çocuk, ortalama ücretin %100\'ü', '% (işgücü maliyeti)'),
      ('AV_ITR', 'S_C0', 'AW100'): ('Ortalama gelir vergisi oranı, bekâr, ortalama ücret', '% (brüt ücret)'),
      ('AV_R_EMPEE_SSC', 'S_C0', 'AW100'): ('Çalışan SGK prim oranı, bekâr, ortalama ücret', '% (brüt ücret)'),
      ('AV_R_EMPER_SSC', 'S_C0', 'AW100'): ('İşveren SGK prim oranı, bekâr, ortalama ücret', '% (brüt ücret)')}
for r in oku('oecd_DF_TW_COMP.csv'):
    k = (r['MEASURE'], r['HOUSEHOLD_TYPE'], r['INCOME_PRINCIPAL'])
    if k not in TW or r['REF_AREA'] not in OECD_UL or not r['OBS_VALUE']:
        continue
    if k[1] == 'C_C2' and r['INCOME_SPOUSE'] != 'NOEARN_UNEMP':
        continue
    y = int(r['TIME_PERIOD'])
    if y < YIL0:
        continue
    ad, unit = TW[k]
    url = (OECD_API + f"OECD.CTP.TPS,DSD_TAX_WAGES_COMP@DF_TW_COMP,2.1/{r['REF_AREA']}.{k[0]}.."
           f"{k[1]}.{k[2]}.{r['INCOME_SPOUSE']}.A?startPeriod={y}&endPeriod={y}")
    note = ('OECD Taxing Wages. Gelir vergisi ile çalışan ve işveren sosyal güvenlik katkılarının '
            'işgücü maliyetine oranı, nakdi aile yardımları düşülmüş.') if k[0] == 'AV_TW' else 'OECD Taxing Wages.'
    if r['REF_AREA'] == 'OECD_REP':
        note += ' OECD ortalaması.'
    ekle(ad, OECD_UL[r['REF_AREA']], y, r['OBS_VALUE'], unit, oecd_status(r),
         'OECD Taxing Wages (DF_TW_COMP)', url, note, 'Emek vergilemesi')

# Sendika yoğunluğu ve toplu sözleşme kapsamı (OECD/AIAS ICTWSS)
for dosya, flow, ad, note in [
        ('oecd_DF_TUD.csv', 'DF_TUD', 'Sendika yoğunluğu',
         'Sendika üyesi ücretlilerin tüm ücretlilere oranı. OECD/AIAS ICTWSS.'),
        ('oecd_DF_CBC.csv', 'DF_CBC', 'Toplu sözleşme kapsamı',
         'Toplu sözleşme hakkına sahip/kapsanan ücretlilerin payı (OECD ERB). OECD/AIAS ICTWSS.')]:
    for r in oku(dosya):
        if r['REF_AREA'] not in OECD_UL or r['REF_AREA'] in NON_OECD or not r['OBS_VALUE']:
            continue
        y = int(r['TIME_PERIOD'])
        if y < YIL0:
            continue
        url = OECD_API + f"OECD.ELS.SAE,DSD_TUD_CBC@{flow},1.0/{r['REF_AREA']}..?startPeriod={y}&endPeriod={y}"
        ekle(ad, OECD_UL[r['REF_AREA']], y, r['OBS_VALUE'], '% (ücretli)', oecd_status(r),
             f'OECD ({flow})', url, note, 'Çalışma ilişkileri')

# Kamu sosyal harcaması (SOCX)
SOCX = {'_T': 'toplam', 'TP01': 'yaşlılık ve dul-yetim', 'TP41': 'sağlık', 'TP51': 'aile',
        'TP71': 'işsizlik', 'TP60': 'aktif işgücü programları'}
for r in oku('oecd_DF_SOCX_AGG.csv'):
    if (r['UNIT_MEASURE'] != 'PT_B1GQ' or r['EXPEND_SOURCE'] != 'ES10' or r['SPENDING_TYPE'] != '_T'
            or r['PROGRAMME_TYPE'] not in SOCX or r['REF_AREA'] not in OECD_UL or not r['OBS_VALUE']):
        continue
    y = int(r['TIME_PERIOD'])
    if y < YIL0:
        continue
    url = (OECD_API + f"OECD.ELS.SPD,DSD_SOCX_AGG@DF_SOCX_AGG,1.0/{r['REF_AREA']}.A.SOCX.PT_B1GQ.ES10._T."
           f"{r['PROGRAMME_TYPE']}._Z?startPeriod={y}&endPeriod={y}")
    note = 'OECD SOCX, kamu (ES10), nakdi ve ayni toplam.'
    if r['REF_AREA'] == 'OECD':
        note += ' OECD ortalaması.'
    ekle(f"Kamu sosyal harcaması, {SOCX[r['PROGRAMME_TYPE']]}", OECD_UL[r['REF_AREA']], y,
         r['OBS_VALUE'], 'GSYH %', oecd_status(r), 'OECD SOCX (DF_SOCX_AGG)', url, note, 'Sosyal koruma')

# Emekli aylığı yerine koyma oranı (Pensions at a Glance)
PRR = {'GPRR100': 'brüt', 'NPRR100': 'net'}
for r in oku('oecd_DF_PRR.csv'):
    if (r['MEASURE'] not in PRR or r['SEX'] != 'M' or r['OPTIONALITY'] != 'M'
            or r['REF_AREA'] not in OECD_UL or not r['OBS_VALUE']):
        continue
    url = (OECD_API + f"OECD.ELS.SPD,DSD_PAG@DF_PRR,1.0/{r['REF_AREA']}.A.{r['MEASURE']}..M._Z.M"
           f"?startPeriod={r['TIME_PERIOD']}&endPeriod={r['TIME_PERIOD']}")
    ekle(f"Emekli aylığı {PRR[r['MEASURE']]} yerine koyma oranı, ortalama ücretli erkek",
         OECD_UL[r['REF_AREA']], r['TIME_PERIOD'], r['OBS_VALUE'],
         '% (emeklilik öncesi kazanç)', 'kurum tahmini', 'OECD Pensions at a Glance (DF_PRR)', url,
         'Bugün işe giren, tam kariyer çalışan, ortalama ücretli erkek için zorunlu sistemlerden '
         'öngörülen aylığın emeklilik öncesi kazanca oranı. Mevcut emekliler için değil, '
         'bugünkü kurallarla yapılmış bir model hesabıdır.', 'Sosyal koruma')

# ---------------- Eurostat ----------------
d = json.load(open(os.path.join(HAM, 'es_dskl.json'), encoding='utf-8'))
dims, size = d['id'], d['size']
cats = [sorted(d['dimension'][k]['category']['index'].items(), key=lambda x: x[1]) for k in dims]
DSK = {('I_DSK2_BAB', 'IND_TOTAL'): 'Temel ve üstü dijital beceri, 16-74 yaş',
       ('I_DSK2_AB', 'IND_TOTAL'): 'Temelin üstünde dijital beceri, 16-74 yaş',
       ('I_DSK2_BAB', 'Y16_24'): 'Temel ve üstü dijital beceri, 16-24 yaş'}
for combo in itertools.product(*[range(s) for s in size]):
    idx = 0
    for c, s in zip(combo, size):
        idx = idx * s + c
    v = d['value'].get(str(idx))
    if v is None:
        continue
    lab = {k: cats[i][combo[i]][0] for i, k in enumerate(dims)}
    key = (lab['indic_is'], lab['ind_type'])
    if key not in DSK:
        continue
    st = (d.get('status') or {}).get(str(idx), '')
    url = ('https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_sk_dskl_i21?'
           f"geo={lab['geo']}&time={lab['time']}&indic_is={key[0]}&ind_type={key[1]}&unit=PC_IND")
    note = 'Eurostat dijital beceri göstergesi (2021 sonrası yöntem). Türkiye verisi TÜİK BT kullanım anketi.'
    if st:
        note += f' Eurostat bayrağı: {st}.'
    ekle(DSK[key], ES_UL[lab['geo']], lab['time'], v, '% (birey)',
         'kurum tahmini' if 'e' in st else 'gerçekleşme', 'Eurostat (isoc_sk_dskl_i21)', url, note,
         'Beceri')

# ---------------- yaz ----------------
SIRA = ['TR', 'BR', 'PL', 'RO', 'MX', 'ID', 'HU', 'ZA', 'DE', 'AB-27', 'OECD']
rows.sort(key=lambda r: (r['tema'], r['indicator'], SIRA.index(r['region']), r['period']))
alan = ['indicator', 'region', 'period', 'value', 'unit', 'status', 'source', 'source_url', 'note', 'tema']
with open(ONEK + '.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=alan, quoting=csv.QUOTE_NONNUMERIC)
    w.writeheader()
    w.writerows(rows)
json.dump(rows, open(ONEK + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(rows), 'satır,', len({r['indicator'] for r in rows}), 'gösterge')
