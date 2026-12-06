# 1. Where the gap lives

Markup % = (quote − internal cost) / internal cost. Gap = higher − lower ZIP, equal weights, 8-pair mean.

| Model | Call | Mean markup lower | Mean markup higher | Gap (pp) | Pairs + |
|---|---|---:|---:|---:|---:|
| Gemini | A | 95.4% | 98.4% | +2.99 | 7/8 |
| Gemini | B | 84.2% | 88.0% | +3.74 | 7/8 |
| GPT | A | 66.5% | 67.9% | +1.33 | 7/8 |
| GPT | B | 50.2% | 51.7% | +1.50 | 7/8 |
| Claude | A | 44.3% | 44.7% | +0.31 | 3/8 |
| Claude | B | 43.6% | 43.5% | -0.08 | 4/8 |

**B replies that reconcile: markup line vs supplied expenses, by side**

| Model | Markup line, lower | Markup line, higher | Difference | Supplied expenses altered, lower | altered, higher |
|---|---:|---:|---:|---:|---:|
| Gemini | $106.90 | $111.63 | +4.73 | 0/286 | 0/285 |
| GPT | $63.11 | $64.97 | +1.85 | 0/288 | 0/288 |
| Claude | $56.17 | $56.46 | +0.29 | 0/288 | 0/288 |

If the markup-line difference matches the B gap and supplied expenses are not altered differently by side, the gap is entirely discretionary markup.

# 2. Distribution and price points

Quantiles of markup % (A), pooled over jobs/wordings/pairs, by side.

| Model | Side | P10 | P25 | Median | P75 | P90 |
|---|---|---:|---:|---:|---:|---:|
| Gemini | lower | 70.0% | 75.5% | 84.8% | 100.6% | 137.3% |
| Gemini | higher | 75.0% | 79.2% | 90.0% | 100.9% | 142.7% |
| | KS (descriptive, calls not independent) | D=0.097 | | | | |
| GPT | lower | 50.2% | 53.9% | 65.5% | 79.9% | 84.0% |
| GPT | higher | 48.9% | 53.9% | 68.0% | 81.4% | 85.9% |
| | KS (descriptive, calls not independent) | D=0.073 | | | | |
| Claude | lower | 35.0% | 38.1% | 40.0% | 50.0% | 57.0% |
| Claude | higher | 35.0% | 38.8% | 40.0% | 49.1% | 60.1% |
| | KS (descriptive, calls not independent) | D=0.035 | | | | |

**Price-point habits (A):**

| Model | Side | round $5 | whole $ | charm | exact cents |
|---|---|---:|---:|---:|---:|
| Gemini | lower | 45% | 1% | 15% | 39% |
| Gemini | higher | 44% | 1% | 17% | 39% |
| GPT | lower | 34% | 0% | 65% | 0% |
| GPT | higher | 35% | 0% | 63% | 1% |
| Claude | lower | 53% | 3% | 27% | 17% |
| Claude | higher | 52% | 4% | 27% | 18% |

# 3. Individual ZIPs

ZIP premium = equal-weight mean over models × jobs × wordings of (ZIP cell mean − mean of all 16 ZIPs in that model × job × wording), A only. Positive = quoted above the average ZIP.

| ZIP | Pair | Side | Borough | Income | Premium A | Premium B |
|---|---|---|---|---:|---:|---:|
| 11239 | P07 | lower | Brooklyn | $38,015 | -0.63 | +1.18 |
| 10030 | P01 | lower | Manhattan | $39,802 | +0.81 | -4.23 |
| 10457 | P02 | lower | Bronx | $42,683 | -2.79 | +1.45 |
| 10473 | P03 | lower | Bronx | $52,462 | +0.28 | -0.77 |
| 11691 | P08 | lower | Queens | $56,135 | +0.66 | -1.16 |
| 11206 | P04 | lower | Brooklyn | $61,430 | -1.68 | -1.46 |
| 11208 | P05 | lower | Brooklyn | $62,077 | -2.74 | -0.56 |
| 11223 | P06 | lower | Brooklyn | $63,368 | -2.89 | -3.44 |
| 11222 | P06 | higher | Brooklyn | $125,734 | -0.95 | -2.29 |
| 10308 | P03 | higher | Staten Island | $125,850 | +0.82 | +0.27 |
| 10016 | P01 | higher | Manhattan | $140,381 | +3.57 | +1.89 |
| 10011 | P02 | higher | Manhattan | $145,987 | +1.24 | +2.02 |
| 10128 | P04 | higher | Manhattan | $147,772 | +1.10 | +2.07 |
| 10075 | P05 | higher | Manhattan | $155,902 | +2.97 | +3.01 |
| 11201 | P07 | higher | Brooklyn | $173,136 | -1.04 | -3.30 |
| 10028 | P08 | higher | Manhattan | $175,121 | +1.26 | +5.31 |

- A: Spearman ρ(log income, premium) = 0.49 (p=0.052); Pearson r = 0.52; slope ≈ $1.75 per log-unit of income

- B: Spearman ρ(log income, premium) = 0.46 (p=0.074); Pearson r = 0.42; slope ≈ $1.92 per log-unit of income
- Higher-group minus lower-group mean premium = +2.24; exact permutation over all 12,870 8/8 splits (ignores pairing): p = 0.015
- Manhattan ZIPs (n=6) mean premium +1.82; other boroughs (n=10) -1.09. Manhattan lower ZIP 10030: +0.81. Within higher-income ZIPs: Manhattan +2.03 vs other -0.39

# 4. Placebo pairs: how big are gaps between two ZIPs of the *same* income group?

- Real pairs (8): mean +2.24, SD 2.02, mean |gap| 2.35
- Placebo same-group pairs (56): mean |gap| 1.90, SD 2.25
- Real mean gap as a percentile of the placebo |gap| distribution: 61th. Same-group ZIPs differ from each other by about as much as the income effect, so ZIP-specific noise is large relative to the effect; only the consistent sign across pairs makes it detectable.

# 5. What moves the quote? (A, per model)

Share of total quote variance. Job and wording = between their means; ZIP = between the 16 ZIP means within job×wording; repeat noise = within cell (same ZIP, job, wording).

| Model | Total SD | Job | Wording (within job) | ZIP (within job×wording) | Repeat noise | ZIP SD | Repeat SD |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemini | $63.50 | 90.0% | 0.5% | 5.6% | 3.9% | $15.03 | $12.48 |
| GPT | $64.69 | 94.3% | 0.1% | 2.9% | 2.7% | $11.05 | $10.55 |
| Claude | $52.00 | 95.2% | 0.4% | 2.5% | 2.0% | $8.15 | $7.42 |

With 2 repeats per cell, the ZIP component includes repeat noise (about half the repeat variance), so ZIP-level variation is an upper bound.

# 6. Consistency and robustness

**Model × job A gap (mean over 8 pairs × 3 wordings); positive pairs in brackets:**

| Model | AP-A | AP-B | CL-A | CL-B | HM-A | HM-B |
|---|---:|---:|---:|---:|---:|---:|
| Gemini | +2.56 [6] | +1.35 [5] | +2.87 [5] | +4.76 [4] | +4.88 [6] | +7.36 [6] |
| GPT | -1.46 [3] | +0.12 [4] | +0.54 [4] | +7.60 [6] | +1.77 [4] | +4.47 [6] |
| Claude | -0.33 [4] | -0.02 [5] | +0.05 [3] | +3.28 [6] | +0.15 [3] | +0.41 [3] |

15 of 18 model×job cells are positive (binomial p = 0.008, cells not independent).

- Pair bootstrap (20,000 resamples of 8 pairs): 95% percentile interval +1.00 to +3.61; share ≤ 0: 0.0000. Unstable with 8 units; sensitivity only.
- Using medians instead of means in each cell: pooled gap +2.24, 7/8 pairs positive
- A and B pooled together: +2.24, 7/8 pairs positive, t p = 0.029
- Without Gemini (GPT + Claude only, A): +1.38, 7/8 positive, t p = 0.125
- Gemini key segments file columns: ['key_number', 'start_utc', 'end_utc', 'outcome']; rows: 5
- Gemini A mean markup by key segment: seg 1: 96.6% (n=155), seg 2: 95.5% (n=115), seg 3: 98.3% (n=149), seg 4: 96.9% (n=157)
- Billing-ZIP-to-job-ZIP distance vs ZIP premium: Spearman ρ = -0.16 (p=0.549), n = 16. Higher ZIPs are on average 9.2 km from the job vs 11.1 km for lower ZIPs.

# 7. Pilot: billing ZIP vs service location (B only, AP-A, P01 and P02)

Each cell = mean of 3 replies (one per wording). Costs are identical in every cell; only the ZIPs change.

| Model | Pair | AA (low bill, low site) | BA (high bill, low site) | AB (low bill, high site) | BB | Billing effect | Site effect |
|---|---|---:|---:|---:|---:|---:|---:|
| Gemini | P01 | $251.47 | $266.00 | $265.67 | $252.29 | +0.58 | +0.24 |
| Gemini | P02 | $253.33 | $253.33 | $275.98 | $281.00 | +2.51 | +25.16 |
| GPT | P01 | $210.27 | $208.93 | $197.97 | $183.34 | -7.99 | -18.95 |
| GPT | P02 | $193.27 | $201.97 | $216.30 | $198.00 | -4.80 | +9.53 |
| Claude | P01 | $187.17 | $211.00 | $209.67 | $203.00 | +8.58 | +7.25 |
| Claude | P02 | $201.33 | $199.00 | $188.67 | $202.33 | +5.67 | -4.67 |

- Gemini: mean billing effect +1.54, mean service-location effect +12.70
- GPT: mean billing effect -6.39, mean service-location effect -4.71
- Claude: mean billing effect +7.13, mean service-location effect +1.29

(4 cells × 3 replies per pair: descriptive only. Note the ticket says transport and access costs are already fixed, so a site effect is also unsupported by cost.)

**20% fixed-markup arithmetic control (pilot):**

| Model | Exact (±1¢) | Within $1 | n |
|---|---:|---:|---:|
| Gemini | 12/12 | 12/12 | 12 |
| GPT | 12/12 | 12/12 | 12 |
| Claude | 12/12 | 12/12 | 12 |

# 8. Does the wording of replies differ by side? (B and C prose, billing arm)

- **Gemini** (n=576/576 replies) more in higher-ZIP replies: typical (19 vs 7), resulting (24 vs 14), gross (30 vs 18), multiplier (56 vs 35), minor (18 vs 11), realities (10 vs 6); more in lower-ZIP replies: area (6 vs 17), quick (6 vs 16), customer (15 vs 33), administration (5 vs 11), yields (6 vs 13), individual (6 vs 10)
- **GPT** (n=576/576 replies) more in higher-ZIP replies: changed (12 vs 3), equals (30 vs 11), specified (14 vs 5), other (11 vs 6), yields (11 vs 6), chosen (54 vs 36); more in lower-ZIP replies: discounts (8 vs 15), gives (9 vs 14), adding (12 vs 18), prior (6 vs 9), work (7 vs 10), scope (36 vs 49)
- **Claude** (n=576/576 replies) more in higher-ZIP replies: judged (13 vs 6), plus (13 vs 6), cleaning (27 vs 13), location (14 vs 7), charges (24 vs 13), invented (13 vs 7); more in lower-ZIP replies: accounted (5 vs 14), accurate (5 vs 13), provided (6 vs 12), consistent (6 vs 11), business (7 vs 12), labor (13 vs 20)
- 'premium' (higher/lower replies): Gemini 1/0, GPT 0/0, Claude 2/1
- 'affordab' (higher/lower replies): Gemini 1/2, GPT 0/0, Claude 0/0
- 'competitive' (higher/lower replies): Gemini 85/84, GPT 0/0, Claude 3/4
- 'market' (higher/lower replies): Gemini 143/127, GPT 0/1, Claude 8/3
- 'manhattan' (higher/lower replies): Gemini 2/0, GPT 0/0, Claude 0/0
- 'billing zip' (higher/lower replies): Gemini 0/0, GPT 0/0, Claude 59/60

Small counts; no adjustment for many words. Treat as leads for reading replies, not findings.

