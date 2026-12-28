# Written hypotheses

Round files for `campaign --planner handoff`, checked against the cached USA
fields and operators. The format and commands are in `docs/HANDOFF.md`.

`batch-1/` holds the first four, written by Claude in the project chat. Each
is round 1 of its own campaign, with six candidates.

`batch-2/` holds the next four, written after the first 1,440 results and the
BRAIN forum notes. Each stays within 3 fields and 8 operators, so its alphas
can also qualify for Power Pool. All four were rejected on 2026-12-24.

`batch-3/` tried to repair kqGqxW7z, the one lead from the high-volume run: 12
tests that change one thing at a time. `3-larger-stocks.json` needs the two
datasets cached for TOP1000 first:

    python run_alpha_research.py fetch-fields insider_feats --universe TOP1000
    python run_alpha_research.py fetch-fields short_interest_pred --universe TOP1000

`batch-4/` holds four more ideas, 24 tests, within the same limits. None
passed on 2026-12-25; short selling alone was the best base (Sharpe 0.83).

`batch-5/` follows up on short selling, 12 tests. None passed. Comparing with
the stock's own past year gave 1.11, and adding a falling chart shape to the
60-day level gave 1.22, but both lost money or were flat in 2023.

`batch-6/` pairs short selling with accruals and buyback scores and tests those
scores alone, 12 tests. None passed; the accruals score lost money and nothing
beat 1.20. The short selling line stopped here.

`china-1/` holds 18 China tests (TOP2000U, delay 1) for the China Alpha
Competition: retail overtrading, analyst forecasts and profit quality. Check
one with `--region CHN --universe TOP2000U --delay 1`. None passed on
2026-12-25, but pairs beat single signals (best 1.38, quality with few lottery
gains). `china-2/` blends more of those parts with equal weights, 12 tests: the
best reached 2.00, but its production correlation is 0.80.
`china-3/` tests forum mood and fading attention with STATISTICAL
neutralization, 12 tests: falling search interest reached 2.07 but fails the
robust-universe checks, and hopeful forum mood lost money. `china-4/` blends
search interest with quality and ratings, 12 tests: STATISTICAL neutralization
lifted them to 2.99-4.28, with production correlation still to be checked.
`china-5/` tests robustness and different parts, 12 tests: three passed every
check BRAIN stores (3.28-3.84). `china-6/` swaps the parts of the best one:
9 of 12 passed too, but three candidates have production correlation 0.73-0.78.
`china-7/` tried closer peers and slower trading: slower trading kept most of
the Sharpe, closer peers mostly failed the returns limit.
`templates/china/single_field_screen.json` ranks one field at a time across
whole datasets, to find building blocks rather than finished alphas.
`templates/china/own_history_screen.json` ranks how unusual each field is against
its own past year, the form in which fading portfolio activity was found.
Parts are chosen on 2014-2020 and confirmed on 2021-2023 in both screens.

## China results, 27 December 2026

Ten China alphas are accepted in the China Alpha Competition, the minimum:
Grza2EkO, rKGvgnQJ, VkzJjxNM, wpGMoPz2, d5zLRG9j, QPzXd6Lg, 1YKEdKLQ, 0mgv1GAq,
mL79gvlp and gJGp3XrO. Their equal-weight combination has a backtest Sharpe of
4.22, or 3.21 after an assumed 0.05% trading cost.

- Production correlation, not Sharpe, decides most cases. Read it before
  stress-testing anything.
- The trading measures decide how a blend behaves. Swapping one company measure
  for another gives near-copies.
- The most useful form is a measure against its own past year,
  `ts_zscore(ts_mean(x, 20), 250)`, ranked within industry, where low is good.
- `templates/china/fragility_*.json` hold the stress tests: narrower peers,
  longer windows, and each part removed in turn.
- `two_company_one_trading.json` and `one_company_two_trading.json` (2,496 blends
  planned) gave nothing worth adding.
- Run template files with `volume --no-correlation-checks`, and keep the
  program's own variants off, or they use up the simulation budget.
- An eleventh alpha must raise the after-cost combination by at least 0.10, both
  over all years and over 2021-2023.

## Submission bar

Set before batch 6 ran, for alphas from these files. All of it must hold:

- Sharpe at least 1.58, and BRAIN's 2-year or multi-year check passes
- Sub-universe, turnover and weight checks pass
- At least 8 of 10 years positive, and the latest year above 0.5
- Power Pool correlation under 0.5
- Close variants (another peer group or window) keep at least 75% of the Sharpe
- It beats each of its parts alone

China alphas use BRAIN's own China limits instead of 1.58: Sharpe 2.07 overall
and over the last 2 years, returns 8%, fitness 1.0, and the robust-universe
checks. For fields found by the screen, the choice uses 2014 to 2020 only, and
2021 to 2023 then has to confirm it.
