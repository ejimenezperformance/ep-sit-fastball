"""Do MLB hitters set up for the fastball, and is adjusting a skill? Follows PREREGISTRATION.md.
Usage: python analysis.py RAW_DIR OUT_DIR"""
import sys, json, numpy as np, pandas as pd
RAW, OUT = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(2027)
YEARS = [2024, 2025, 2026]
NONFB_ARS = ['SL', 'ST', 'CU', 'KC', 'SV', 'CH', 'FS', 'FO', 'SC', 'KN']

def timing(y):
    d = pd.read_csv(f'{RAW}/timing_{y}.csv', encoding='utf-8-sig')
    d['season'] = y
    fb = d[d.api_pitch_group == 'FF'].set_index('id')
    nf = d[d.api_pitch_group.isin(['CU', 'CH'])].copy()
    cols = ['early_percent', 'on_time_percent', 'late_percent', 'avg_y_early', 'avg_y_late']
    g = nf.groupby('id').apply(lambda x: pd.Series({c: np.average(x[c], weights=x.n_swings) for c in cols} | {'n_swings': x.n_swings.sum()}), include_groups=False)
    out = fb[['name'] + cols + ['n_swings']].add_suffix('_fb').rename(columns={'name_fb': 'name'}).join(g.add_suffix('_nf'), how='inner')
    out['adjust'] = out.on_time_percent_nf - out.on_time_percent_fb
    out['season'] = y
    return out.reset_index()

def xwoba_nf(y):
    a = pd.read_csv(f'{RAW}/ars_{y}.csv', encoding='utf-8-sig')
    a = a[a.pitch_type.isin(NONFB_ARS)].copy()
    a['pa'] = pd.to_numeric(a.pa, errors='coerce'); a['est_woba'] = pd.to_numeric(a.est_woba, errors='coerce')
    a = a.dropna(subset=['pa', 'est_woba'])
    g = a.groupby('player_id').apply(lambda x: pd.Series({'xwoba_nf': np.average(x.est_woba, weights=x.pa), 'pa_nf': x.pa.sum()}), include_groups=False)
    g['season'] = y
    return g.reset_index().rename(columns={'player_id': 'id'})

T = pd.concat([timing(y) for y in YEARS]); X = pd.concat([xwoba_nf(y) for y in YEARS])
D = T.merge(X, on=['id', 'season'], how='left')

def boot_r(x, y, ids=None, n=5000):
    x, y = np.asarray(x), np.asarray(y); r = np.corrcoef(x, y)[0, 1]; m = len(x); bs = []
    for _ in range(n):
        i = rng.integers(0, m, m); bs.append(np.corrcoef(x[i], y[i])[0, 1])
    lo, hi = np.percentile(bs, [2.5, 97.5]); return dict(r=r, lo=lo, hi=hi, n=m)

res = {}
# H1 descriptive by season
res['H1'] = {}
for y in YEARS:
    s = D[D.season == y]
    res['H1'][y] = dict(n=len(s),
        fb=dict(early=s.early_percent_fb.median(), on_time=s.on_time_percent_fb.median(), late=s.late_percent_fb.median()),
        nf=dict(early=s.early_percent_nf.median(), on_time=s.on_time_percent_nf.median(), late=s.late_percent_nf.median()))
res['H1_verdict'] = 'CONFIRMED' if all(v['nf']['early'] > v['nf']['late'] and v['fb']['late'] > v['fb']['early'] for v in res['H1'].values()) else 'NOT CONFIRMED'

# H2 year-to-year stability
res['H2'] = {}
for a, b in [(2024, 2025), (2025, 2026)]:
    j = D[D.season == a].merge(D[D.season == b], on='id', suffixes=('_a', '_b'))
    res['H2'][f'{a}-{b}'] = {v: boot_r(j[f'{v}_a'], j[f'{v}_b']) for v in ['on_time_percent_nf', 'early_percent_nf', 'late_percent_fb', 'on_time_percent_fb', 'adjust']}
res['H2_verdict'] = 'CONFIRMED' if all(res['H2'][k]['on_time_percent_nf']['lo'] > 0.30 for k in res['H2']) else 'NOT CONFIRMED'

# H3 trade-off (2026)
s26 = D[D.season == 2026]
res['H3'] = boot_r(s26.late_percent_fb, s26.early_percent_nf)
res['H3_verdict'] = 'CONFIRMED' if res['H3']['r'] < 0 and res['H3']['hi'] < 0 else 'NOT CONFIRMED'
res['H3_expl_ontime'] = boot_r(s26.on_time_percent_fb, s26.on_time_percent_nf)

# H4 predictive: pooled consecutive seasons, cluster bootstrap by hitter
pairs = []
for a, b in [(2024, 2025), (2025, 2026)]:
    j = D[D.season == a][['id', 'name', 'on_time_percent_nf', 'xwoba_nf', 'adjust']].rename(
        columns={'on_time_percent_nf': 'on_time_percent_nf_t', 'xwoba_nf': 'xwoba_nf_t', 'adjust': 'adjust_t'}).merge(
        D[D.season == b][['id', 'xwoba_nf']].rename(columns={'xwoba_nf': 'xwoba_nf_t1'}), on='id').dropna()
    j['pair'] = f'{a}-{b}'; pairs.append(j)
P = pd.concat(pairs)
def fit(df, xs):
    z = df[['xwoba_nf_t1'] + xs]; z = (z - z.mean()) / z.std()
    X = np.column_stack([np.ones(len(z))] + [z[c] for c in xs]); return np.linalg.lstsq(X, z.xwoba_nf_t1, rcond=None)[0][1:]
def cluster_boot(df, xs, n=5000):
    ids = df.id.unique(); est = fit(df, xs); g = {i: df[df.id == i] for i in ids}; bs = []
    for _ in range(n):
        s = rng.choice(ids, len(ids)); bs.append(fit(pd.concat([g[i] for i in s]), xs))
    bs = np.array(bs); return {x: dict(beta=est[k], lo=np.percentile(bs[:, k], 2.5), hi=np.percentile(bs[:, k], 97.5)) for k, x in enumerate(xs)} | {'_n_rows': len(df), '_n_hitters': len(ids)}
res['H4'] = cluster_boot(P, ['xwoba_nf_t', 'on_time_percent_nf_t'])
c = res['H4']['on_time_percent_nf_t']
res['H4_verdict'] = 'CONFIRMED' if c['beta'] > 0 and c['lo'] > 0 else 'NOT CONFIRMED'
res['H4_expl_adjust'] = cluster_boot(P, ['xwoba_nf_t', 'adjust_t'], n=2000)
res['H4_expl_r_same_season'] = boot_r(D.dropna(subset=['xwoba_nf']).on_time_percent_nf, D.dropna(subset=['xwoba_nf']).xwoba_nf)

D.to_csv(f'{OUT}/hitter_seasons.csv', index=False); P.to_csv(f'{OUT}/pairs.csv', index=False)
json.dump(res, open(f'{OUT}/results.json', 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=lambda v: round(float(v), 3)))
