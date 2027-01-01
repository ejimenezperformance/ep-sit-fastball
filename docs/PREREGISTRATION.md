# Pre-registration: Do MLB hitters set up for the fastball, and is adjusting a skill?

Written 2027-01-01. Before writing this, only the 2026 batter leaderboard (pitch-group split) was
opened and its league medians by pitch group were printed. No hitter-level relationship, no other
season and no outcome data had been looked at.

## Data
Baseball Savant, Swing Timing + Miss Distance leaderboard (bat tracking), batters, split by pitch
group (FF = fastballs, CU = breaking, CH = offspeed), seasons 2024, 2025, 2026 (Savant's default
qualification). Outcomes: Savant pitch-arsenal batter leaderboard (xwOBA by pitch type), same seasons.
Non-fastball values = swing-weighted average of CU and CH rows.

## Measures (per hitter-season)
- Late vs fastballs = late_percent (FF). Early vs non-fastballs = early_percent (CU+CH).
- On time vs non-fastballs = on_time_percent (CU+CH).
- Adjustability = on-time % vs non-fastballs minus on-time % vs fastballs.

## Hypotheses and decision rules (Pearson r with 95% bootstrap CI over hitters, 5,000 resamples)
**H1 — setting up for the fastball is the league norm.** Descriptive: in every season, the median
hitter is early on non-fastballs more often than late, and late on fastballs more often than early.
CONFIRMED if true in all three seasons.

**H2 — adjusting to non-fastballs is a repeatable skill.** Year-to-year correlation (same hitter,
consecutive seasons) of on-time % vs non-fastballs. CONFIRMED if the lower CI limit > 0.30 in both
season pairs (2024→2025, 2025→2026).

**H3 — the fastball trade-off.** Across hitters (2026), late % vs fastballs correlates negatively with
early % vs non-fastballs. CONFIRMED if r < 0 and the upper CI limit < 0.

**H4 — adjusting predicts next-season results vs non-fastballs.** Regression: xwOBA vs non-fastballs
in season t+1 ~ xwOBA vs non-fastballs in t + on-time % vs non-fastballs in t (standardized, pooled
over 2024→2025 and 2025→2026, CI by bootstrap over hitters). CONFIRMED if the on-time coefficient is
positive and its CI excludes 0. Otherwise NOT CONFIRMED.

Everything else (named-hitter examples, other splits) is EXPLORATORY.
