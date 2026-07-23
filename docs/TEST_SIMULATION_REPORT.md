# WorldQuant BRAIN smoke-test result

Run date: 2026-07-23  
BRAIN alpha ID: `vRveEr7Q`  
Outcome: simulated successfully; rejected by the configured research gates  
Submitted to WorldQuant: no

## Hypothesis

Company-level news sentiment can temporarily overreact. Equities with
unusually negative recent news sentiment may subsequently mean revert after
industry neutralization.

This run tests the plumbing and the hypothesis contract. It is not intended to
produce a submission-ready alpha.

## Retrieved field

| Attribute | Value |
|---|---|
| Field ID | `nws18_qep` |
| Description | Equities sentiment polarity derived from positive/negative words in news, typically -1, 0, or +1 |
| Type | `VECTOR` |
| Dataset | `news18` — RavenPack News Data |
| Category | News |
| Instrument | `EQUITY` |
| Region | `USA` |
| Universe | `TOP3000` |
| Delay | `1` |
| Users | 320 |
| Alphas generated | 1,024 |
| Coverage | 1.0 (100%) |
| Value score | Not reported |

Because the field is `VECTOR`, `vec_avg` is required before ordinary
time-series or cross-sectional operators can consume it.

## Alpha

```text
rank(reverse(ts_zscore(vec_avg(nws18_qep), 20)))
```

Expression hash:
`51d372b3b8102daf6c84fda445cec49d17a77d2444c6826f1b6d3536b1e32e82`

| Step | Purpose |
|---|---|
| `vec_avg(nws18_qep)` | Reduce the VECTOR to one sentiment value per equity/day |
| `ts_zscore(..., 20)` | Measure sentiment surprise relative to the last 20 days |
| `reverse(...)` | Give higher scores to unusually negative sentiment |
| `rank(...)` | Convert the signal to a cross-sectional rank |

Settings:

| Setting | Value |
|---|---|
| Instrument | `EQUITY` |
| Region | `USA` |
| Universe | `TOP3000` |
| Delay | `1` |
| Neutralization | `INDUSTRY` |
| Decay | `0` |
| Truncation | `0.08` |
| Pasteurization | `ON` |
| Test period | `P2Y` |
| Unit handling | `VERIFY` |
| NaN handling | `OFF` |
| Max trade | `OFF` |

## Headline metrics

| Metric | Full period | Train | Test |
|---|---:|---:|---:|
| Sharpe | 0.19 | -0.09 | 1.16 |
| Fitness | 0.01 | -0.00 | 0.17 |
| Turnover | 1.2634 | 1.2617 | 1.2703 |
| Returns | 0.0038 | -0.0017 | 0.0258 |
| Drawdown | 0.0578 | 0.0578 | 0.0314 |
| Margin | 0.000006 | -0.000003 | 0.000041 |
| PnL | 379,658 | -133,644 | 518,668 |

Other full-period values:

- Book size: 20,000,000.
- Long count: 1,330.
- Short count: 1,328.
- Investability-constrained Sharpe: 0.14.
- Risk-neutralized Sharpe: 0.24.
- Self-correlation: 0.1969, pass versus 0.70.
- Production correlation: 0.70, pass versus 0.70.

## Yearly stability

| Year | Stage | Sharpe | Fitness | Turnover | Returns | Drawdown |
|---:|---|---:|---:|---:|---:|---:|
| 2014 | Train | -1.02 | -0.12 | 1.2406 | -0.0186 | 0.0345 |
| 2015 | Train | 0.25 | 0.02 | 1.2363 | 0.0045 | 0.0206 |
| 2016 | Train | 0.08 | 0.00 | 1.2476 | 0.0014 | 0.0195 |
| 2017 | Train | -0.58 | -0.05 | 1.2749 | -0.0086 | 0.0160 |
| 2018 | Train | 0.22 | 0.01 | 1.2625 | 0.0036 | 0.0246 |
| 2019 | Train | 0.24 | 0.01 | 1.2930 | 0.0045 | 0.0217 |
| 2020 | Train | 0.54 | 0.06 | 1.2557 | 0.0132 | 0.0150 |
| 2021 | Train | -0.55 | -0.05 | 1.2826 | -0.0128 | 0.0289 |
| 2021 | Test | not reported | not reported | 1.2881 | 0.1342 | 0.0000 |
| 2022 | Test | 0.39 | 0.03 | 1.2627 | 0.0093 | 0.0314 |
| 2023 | Test | 2.01 | 0.36 | 1.2775 | 0.0416 | 0.0131 |

The positive 2023 test year is not enough to overcome weak and unstable
training history. Treating a single strong year as validation would be
overfitting.

## Gate decision

Decision: `REJECTED`

Configured evaluator reasons:

- Sharpe 0.19 is below 1.25.
- Fitness 0.01 is below 1.0.
- Turnover 1.2634 is outside 0.01–0.70.
- BRAIN failed `LOW_SHARPE`, `LOW_FITNESS`, `HIGH_TURNOVER`, and
  `LOW_2Y_SHARPE`.

The correct research action is to retain this failure as evidence and revise
the economic design. Suitable revisions should target a mechanism—such as
slowing signal changes or conditioning on event relevance—not blindly sweep
lookback parameters until one passes.

## Artifacts

- Full BRAIN response: `research_runs/test_simulation_result.json`
- LLM authoring contract: `docs/LLM_ALPHA_AUTHORING_GUIDE.md`
- Database migration: `supabase_schema.sql`
- Database usage: `docs/SUPABASE_ALPHA_RESULTS.md`
