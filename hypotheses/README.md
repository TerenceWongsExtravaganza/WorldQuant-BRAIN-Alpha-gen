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
scores alone, 12 tests. It assumes a high score is the good side, which the
field descriptions don't state. Not simulated yet.

## Submission bar

Set before batch 6 ran, for alphas from these files. All of it must hold:

- Sharpe at least 1.58, and BRAIN's 2-year or multi-year check passes
- Sub-universe, turnover and weight checks pass
- At least 8 of 10 years positive, and the latest year above 0.5
- Power Pool correlation under 0.5
- Close variants (another peer group or window) keep at least 75% of the Sharpe
- It beats each of its parts alone
