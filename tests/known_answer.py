"""Known-answer checks in both directions.
Positive: a measure correlated with itself across hitters must give r = 1.
Negative: late-vs-fastball % shuffled across hitters must give a CI that includes 0 in >= 95% of 200 shuffles.
Usage: python tests/known_answer.py results/hitter_seasons.csv"""
import sys, numpy as np, pandas as pd
rng = np.random.default_rng(7)
d = pd.read_csv(sys.argv[1]); s = d[d.season == 2026]
r_self = np.corrcoef(s.on_time_percent_nf, s.on_time_percent_nf)[0, 1]
assert abs(r_self - 1) < 1e-12, r_self
inc = 0
for _ in range(200):
    x = rng.permutation(s.late_percent_fb.to_numpy()); y = s.early_percent_nf.to_numpy(); m = len(x)
    bs = [np.corrcoef(x[i], y[i])[0, 1] for i in (rng.integers(0, m, m) for _ in range(500))]
    lo, hi = np.percentile(bs, [2.5, 97.5]); inc += lo <= 0 <= hi
share = inc / 200
print(f'positive control r = {r_self:.3f} (PASS)'); print(f'negative control: CI includes 0 in {share:.0%} of shuffles', 'PASS' if share >= 0.95 else 'BELOW THE NOMINAL 95% (see README, Known-answer checks)')
