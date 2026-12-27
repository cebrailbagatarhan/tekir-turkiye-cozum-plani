"""Uretken yapay zeka maruziyeti ve issizlik: Avrupa capraz-ulke olay calismasi.
Veri: Eurostat lfsa_ugpis (onceki meslege gore issizler, ISCO-08 1 hane, yillik),
ILO WP140 (Gmyrek vd. 2025) 4 haneli maruziyet endeksi, Eurostat isoc_eb_ai.
Kullanim: python3 analiz.py VERI_KLASORU
"""
import sys, json, itertools
import numpy as np, pandas as pd

D = sys.argv[1] if len(sys.argv) > 1 else '.'
rng = np.random.default_rng(20261215)

ilo = pd.read_csv(f'{D}/ilo_exposure_isco4.csv', dtype={'isco08': str})
ilo['oc'] = 'OC' + ilo.isco08.str[0]
EXPO = {
    'ilo_ortalama': ilo.groupby('oc')['mean'].mean(),
    'ilo_maruz_pay': ilo.assign(m=ilo.gradient.str.startswith('G')).groupby('oc')['m'].mean(),
    'ilo_g34_pay': ilo.assign(m=ilo.gradient.isin(['G3', 'G4'])).groupby('oc')['m'].mean(),
}
u = pd.read_csv(f'{D}/eurostat_lfsa_ugpis_isco1.csv')
ai = pd.read_csv(f'{D}/eurostat_isoc_eb_ai.csv')
DROP = {'EU27_2020', 'EA21', 'UK'}          # toplamlar; UK 2019 sonrasi yok
u = u[~u.geo.isin(DROP) & (u.unemployed_ths > 0)].copy()
u['y'] = np.log(u.unemployed_ths)

def ols_fe(df, xcols, fe, wcol=None, cluster='geo'):
    """y ~ x + sabit etkiler (kukla), kume-dayanikli SH."""
    X = df[xcols].to_numpy(float)
    dums = [pd.get_dummies(df[f].astype(str), drop_first=(i > 0), dtype=float).to_numpy() for i, f in enumerate(fe)]
    Z = np.hstack([X] + dums)
    yv = df['y'].to_numpy(float)
    w = np.ones(len(df)) if wcol is None else df[wcol].to_numpy(float)
    sw = np.sqrt(w)
    Zw, yw = Z * sw[:, None], yv * sw
    beta, *_ = np.linalg.lstsq(Zw, yw, rcond=None)
    e = yw - Zw @ beta
    # Frisch-Waugh: x'in FE'den arindirilmis hali ile sandvic
    Fw = Zw[:, len(xcols):]
    Xt = Zw[:, :len(xcols)] - Fw @ np.linalg.lstsq(Fw, Zw[:, :len(xcols)], rcond=None)[0]
    A = np.linalg.inv(Xt.T @ Xt)
    g = df[cluster].to_numpy()
    meat = np.zeros((len(xcols), len(xcols)))
    for c in np.unique(g):
        s = Xt[g == c].T @ e[g == c]
        meat += np.outer(s, s)
    G = len(np.unique(g)); n, k = Z.shape
    V = A @ meat @ A * G / (G - 1) * (n - 1) / (n - k)
    return beta[:len(xcols)], np.sqrt(np.diag(V))

def hazirla(df, expo, post0=2023, trend=True):
    df = df.copy()
    e = expo.reindex(df.isco08).to_numpy()
    df['E'] = (e - expo.mean()) / expo.std()
    df['co'] = df.geo + '_' + df.isco08
    df['ct'] = df.geo + '_' + df.year.astype(str)
    df['post'] = (df.year >= post0).astype(float)
    df['ExP'] = df.E * df.post
    df['Etr'] = df.E * (df.year - 2015)      # meslek maruziyetine bagli dogrusal on-egilim
    pre = df[df.year < 2020].groupby('co').unemployed_ths.mean()
    df['w'] = df.co.map(pre)
    return df.dropna(subset=['E', 'w'])

def ana(df, expo, post0=2023, trend=True, w='w', cl='geo'):
    d = hazirla(df, expo, post0)
    x = ['ExP'] + (['Etr'] if trend else [])
    if d.geo.nunique() == 1: cl = 'isco08'   # tek ulke: meslege gore kume
    b, s = ols_fe(d, x, ['co', 'ct'], w, cl)
    return b[0], s[0], len(d), d.geo.nunique()

def olay(df, expo, w='w'):
    d = hazirla(df, expo)
    cl = 'isco08' if d.geo.nunique() == 1 else 'geo'
    yrs = [y for y in range(2015, 2026) if y != 2022]
    for y in yrs:
        d[f'E{y}'] = d.E * (d.year == y)
    b, s = ols_fe(d, [f'E{y}' for y in yrs], ['co', 'ct'], w, cl)
    return dict(zip(yrs, zip(b, s)))

def permutasyon(df, expo, n=2000):
    """Maruziyeti 9 ana meslek arasinda karistirarak t-istatistigi dagilimi."""
    b0, s0, *_ = ana(df, expo)
    t0 = b0 / s0
    ts = []
    v = expo.to_numpy()
    for _ in range(n):
        pe = pd.Series(rng.permutation(v), index=expo.index)
        b, s, *_ = ana(df, pe)
        ts.append(b / s)
    return float(np.mean(np.abs(ts) >= abs(t0)))

out = {}
E0 = EXPO['ilo_ortalama']
out['maruziyet_1hane'] = {k: v.round(3).to_dict() for k, v in EXPO.items()}
gap = (E0['OC4'] - E0['OC9']) / E0.std()   # en cok (buro) - en az (vasifsiz) maruz fark, SD cinsinden
out['oc4_oc9_fark_sd'] = round(float(gap), 3)

def satir(ad, r):
    b, s, n, g = r
    out.setdefault('sonuclar', []).append(dict(model=ad, beta=round(b, 4), se=round(s, 4), t=round(b / s, 2), n=n, ulke=g,
                                              oc4_vs_oc9_yuzde=round(100 * (np.exp(b * gap) - 1), 1)))

satir('Ana: log U, ulke x yil + ulke x meslek SE, maruziyet trendi, agirlikli', ana(u, E0))
satir('Ana, meslege gore kume (9 kume)', ana(u, E0, cl='isco08'))
satir('Trend yok', ana(u, E0, trend=False))
satir('Agirliksiz', ana(u, E0, w=None))
satir('2020-2021 cikarildi', ana(u[~u.year.isin([2020, 2021])], E0))
satir('Sadece AB27', ana(u[~u.geo.isin(['CH', 'IS', 'NO', 'BA', 'ME', 'MK', 'RS', 'TR'])], E0))
satir('Alternatif maruziyet: maruz meslek payi', ana(u, EXPO['ilo_maruz_pay']))
satir('Alternatif maruziyet: yuksek (G3-G4) pay', ana(u, EXPO['ilo_g34_pay']))
satir('Plasebo: sahte tarih 2019 (2015-2021 verisi)', ana(u[u.year <= 2021], E0, post0=2019))
satir('Isvicre tek basina', ana(u[u.geo == 'CH'], E0))
satir('Turkiye tek basina', ana(u[u.geo == 'TR'], E0))

# Yapay zeka yayginligi ile farklilasma (2025 isletme kullanimi, ulke medyani ile ikiye bolme)
a25 = ai[ai.year == 2025].set_index('geo').ent_ai_any_pct_ge10
med = a25.drop(['EU27_2020', 'EA'], errors='ignore').median()
hi = set(a25[a25 > med].index) - {'EU27_2020', 'EA'}
lo = set(a25[a25 <= med].index) - {'EU27_2020', 'EA'}
satir(f'Yapay zeka kullanimi yuksek ulkeler (>{med:.1f}%)', ana(u[u.geo.isin(hi)], E0))
satir('Yapay zeka kullanimi dusuk ulkeler', ana(u[u.geo.isin(lo)], E0))
out['ai_yuksek'] = sorted(hi); out['ai_dusuk'] = sorted(lo)

# Ulke-ulke (bir ulke disarida)
loo = []
for g in sorted(u.geo.unique()):
    b, s, *_ = ana(u[u.geo != g], E0); loo.append(b)
out['bir_ulke_disarida_beta_aralik'] = [round(min(loo), 4), round(max(loo), 4)]

out['olay_calismasi'] = {y: [round(b, 4), round(s, 4)] for y, (b, s) in olay(u, E0).items()}
out['olay_calismasi_CH'] = {y: [round(b, 4), round(s, 4)] for y, (b, s) in olay(u[u.geo == 'CH'], E0).items()}

# Ham tablo: meslek bazinda 2019-2022 ortalamasina gore 2025 degisimi (ulkeler toplami ve CH, TR)
def ham(df):
    p = df.pivot_table(index='isco08', columns='year', values='unemployed_ths', aggfunc='sum')
    return (100 * (p[2025] / p[[2019, 2022]].mean(axis=1) - 1)).round(1).to_dict()
bal = u.groupby(['geo', 'isco08']).year.nunique()
tam = bal[bal == 11].reset_index()[['geo', 'isco08']]
ub = u.merge(tam)
out['ham_degisim_2025_vs_2019_2022_dengeli_panel'] = ham(ub)
out['ham_degisim_CH'] = ham(u[u.geo == 'CH'])
out['ham_degisim_TR'] = ham(u[u.geo == 'TR'])
out['permutasyon_p'] = permutasyon(u, E0, n=int(sys.argv[2]) if len(sys.argv) > 2 else 1000)

print(json.dumps(out, ensure_ascii=False, indent=1))
