# EP Sit Fastball

**Do MLB hitters set up for the fastball, and is adjusting to the slow pitch a skill?**
Emerson Jimenez · Emerson Performance · [Español](README_ES.md)

Statcast bat tracking now records whether each swing is early, on time or late. This project uses
the Baseball Savant swing-timing leaderboards (2024–2026) to test four questions, with decision
rules written before the analysis ([`docs/PREREGISTRATION.md`](docs/PREREGISTRATION.md)).

![Hitters time the fastball and adjust to everything else](figures/fig1_league.png)

![The fastball trade-off: few hitters are on time to both](figures/fig2_tradeoff.png)

## Findings

| # | Question | Rule | Result |
|---|---|---|---|
| H1 | Is setting up for the fastball the league norm? | Median hitter early > late on non-fastballs, and late > early on fastballs, in all 3 seasons | **CONFIRMED** |
| H2 | Is being on time vs breaking + offspeed a repeatable skill? | Year-to-year r, lower CI > 0.30 in both season pairs | **CONFIRMED** (r = 0.60 [0.52, 0.68] and 0.65 [0.56, 0.73]) |
| H3 | Is there a fastball trade-off? | Late % vs fastballs correlates negatively with early % vs non-fastballs (2026) | **CONFIRMED** (r = −0.27 [−0.37, −0.17]) |
| H4 | Does on-time % vs non-fastballs predict next-season xwOBA vs non-fastballs beyond current xwOBA? | Coefficient > 0, CI excludes 0 | **NOT CONFIRMED** (0.07 SD [−0.00, 0.15]) |

**In plain terms.** Against fastballs the median hitter is early on 3% of swings and late on 22%.
Against breaking balls and offspeed it flips: early on 42% and late on 5%. Hitters time the
fastball and adjust. How well a hitter adjusts is stable from season to season, and hitters who are
rarely late on fastballs tend to be early on the slow pitch. But the adjusting skill adds little to
next-season results beyond what the hitter's xwOBA against those pitches already shows, so it is
more useful to diagnose a hitter than to project him.

## Method

- **Data:** Baseball Savant swing timing + miss distance leaderboard (batters, pitch-group split:
  fastballs, breaking, offspeed) and pitch-arsenal batter stats (xwOBA by pitch type), 2024–2026,
  Savant's default qualification. Non-fastball values are swing-weighted (timing) or PA-weighted
  (xwOBA) averages of breaking and offspeed.
- **Adjustability:** on-time % vs non-fastballs minus on-time % vs fastballs (exploratory).
- **Inference:** Pearson r with 5,000-resample bootstrap CIs over hitters; H4 is a standardized
  regression pooled over 2024→2025 and 2025→2026 with a cluster bootstrap by hitter. Seed 2027.

## Known-answer checks

- Positive: a measure correlated with itself gives r = 1 (pass).
- Negative: late % vs fastballs shuffled across hitters gave a 95% CI that included zero in 92% of
  200 shuffles, below the nominal 95%. Percentile bootstrap intervals here may be slightly too narrow.
  The confirmed results sit far from zero (H2 lower limits ≥ 0.52; H3 upper limit −0.17), so this does
  not change them, but it is the reason H4's borderline interval is reported as NOT CONFIRMED.

## Limitations

- Observational; timing categories are Statcast definitions, not direct measures of when the swing starts.
- Qualification thresholds select regulars; part-time hitters are underrepresented.
- Pitch groups pool different pitches (for example, sliders and curveballs).

## Reproduce

```bash
pip install -r requirements.txt
./scripts/download_data.sh   # downloads the Savant leaderboards (not redistributed here)
./run_all.sh                 # results/results.json, known-answer checks, figures/
```

Data: Baseball Savant (MLB Advanced Media). Raw and hitter-level data are not redistributed.
Code: MIT.
