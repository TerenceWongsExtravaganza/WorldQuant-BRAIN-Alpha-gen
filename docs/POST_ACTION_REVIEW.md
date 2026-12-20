# Alpha research post-action review

Last updated: 2026-07-23

## Purpose

This is the living lessons register for hypothesis-first alpha research. Read it
before proposing a hypothesis and update it after every meaningful planning,
validation, simulation, or review cycle.

The goal is not to avoid rejected ideas. Rejections are useful evidence. The
goal is to avoid repeating preventable mistakes, confusing technical success
with economic validity, and spending the simulation budget on crowded or
poorly specified variants.

Rules for maintaining this file:

- Record the hypothesis and its classification before discussing outcomes.
- Separate observed evidence from interpretation.
- Preserve rejected, failed, and inconclusive results.
- Promote recurring, machine-checkable lessons into compiler, evaluator, or
  planner rules.
- Never include credentials, cookies, tokens, service-role keys, or other
  secrets.
- Do not relabel a hypothesis after seeing results to make an area look better.

The research planner receives this file through a fixed, read-only tool. It
also searches structured research memory and area scorecards. This document
supplies qualitative failure modes; the database supplies comparable evidence.

## Pitfall registry

| ID | Pitfall | Detection signal | Corrective action |
|---|---|---|---|
| P-001 | Treating simulation completion as research success | BRAIN returns an alpha ID, but the evaluator rejects one or more gates | Report technical completion and research acceptance separately; never submit solely because simulation completed |
| P-002 | Field-first storytelling | The field is chosen before a falsifiable mechanism, direction, and horizon | Write and classify the hypothesis first; retrieve fields only after the mechanism is fixed |
| P-003 | Invented or non-account operators | An expression uses a plausible name that is absent from the connected catalog | Retrieve exact account-enabled `REGULAR` operators; for this account use `reverse(x)`, not `negative(x)` |
| P-004 | Raw VECTOR consumption | A VECTOR field is passed directly to a scalar time-series or cross-sectional operator | Reduce it first with a retrieved `vec_*` operator such as `vec_avg` |
| P-005 | Parameter-sweep masquerading as research breadth | Candidates differ only by nearby windows, decay, or truncation values | Spend the budget on economically distinct mechanisms or measurements; state why each candidate can falsify something different |
| P-006 | Sign or horizon mismatch | The expression direction or lookback contradicts the stated mechanism and holding horizon | Explain every sign, transformation, lookback, and neutralization in economic terms before simulation |
| P-007 | Ignoring implementability | Turnover, margin, or trading intensity is poor despite a seemingly interesting return statistic | Treat turnover and margin as first-class design constraints; investigate smoothing or a slower mechanism only when economically justified |
| P-008 | Single-period or regime dependence | Aggregate metrics hide weak recent years, unstable yearly results, or poor out-of-sample behavior | Review yearly statistics, the configured test period, drawdown, and regime consistency; record whether evidence generalizes |
| P-009 | Conflating semantic similarity with alpha crowding | Two hypotheses have similar descriptions, or dissimilar descriptions use the same underlying signal | Use embeddings and text search to find conceptual overlap; use production/self correlation, shared fields, and repeated constructions to assess signal crowding |
| P-010 | Ranking areas by raw alpha count | A field appears viable only because it has more attempts or candidate variants | Compare hypothesis-level acceptance, simulations consumed, sample confidence, stability, and correlation; do not reward brute-force search |
| P-011 | Post-hoc taxonomy changes | A failed hypothesis is moved to another research domain after results arrive | Freeze multi-label asset class, research domain, mechanism, and catalyst assignments before simulation |
| P-012 | Mistaking field popularity for evidence | High user or generated-alpha counts are treated as proof of quality, or low counts as proof of novelty | Use popularity as crowding context only; require economic logic and measured outcomes |
| P-013 | Availability or look-ahead leakage | The signal uses data before it would have been observable at the configured delay | Verify timestamps, revisions, publication timing, universe, delay, and neutralization before interpreting performance |
| P-014 | Survivorship of successful ideas | Rejections and operational failures are omitted from memory | Persist all outcomes and failure reasons so retrieval and area scorecards include the true research denominator |
| P-015 | Historical lineage mismatch | Legacy JSON lacks UUID run/hypothesis lineage or uses an older report shape | Import with explicit generated lineage and preserve the raw payload; do not rerun BRAIN merely to repair storage |
| P-016 | Overinterpreting small samples | An area is called viable after one or two hypotheses | Keep viability inconclusive until the minimum sample is met; show sample confidence and smoothed rates |
| P-017 | Threshold overfitting | Research changes are optimized to barely cross current evaluator gates | Treat gates as minimum controls, retain continuous metrics, and demand economic plausibility and stability beyond threshold compliance |
| P-018 | Correlation boundary complacency | A correlation equals or nearly equals the maximum allowed value | Treat boundary results as a redundancy warning even if the deterministic comparison technically passes |
| P-019 | Confounded settings optimization | A candidate changes neutralization, decay, and truncation together, or a setting is preferred from raw candidate counts | Compare one tunable setting at a time with the identical baseline expression; use hypothesis-level evidence and preserve insufficient-evidence labels |
| P-020 | Inflated or collapsed progress counters | A retry counts the same candidate twice, or two genuine simulation attempts returning the same alpha collapse into one event | Key simulation attempts by candidate identity and unique alphas by BRAIN alpha ID; persist Telegram checkpoints only after confirmed delivery |
| P-021 | Raw-result duplication exhausts Postgres | Tests and train/test/yearly sections appear both in a full raw JSON blob and normalized query tables | Keep normalized evidence hot; gzip one canonical full outcome into private object storage and retain a checksum-verified pointer |
| P-022 | Normalized rows quietly repeat lineage | Child JSON payloads repeat test columns, period labels, alpha IDs, or null values already stored elsewhere | Strip normalized and null fields from child JSON; rely on foreign keys and the verified raw archive for reconstruction |
| P-023 | Mixed embedding spaces corrupt similarity | Existing vectors come from a different model or dimension than new query vectors | Clear and regenerate the entire corpus when changing models; constrain model and dimension metadata in Postgres |
| P-024 | Compatible endpoint rejects `response_format` | Planning fails with HTTP 400 even though ordinary chat and tool calls work | For custom base URLs, submit the final Pydantic proposal through a typed function tool; enable native structured outputs only when verified |
| P-025 | Provider invents non-UUID lineage | A proposal uses IDs such as `hyp-001`, causing Postgres UUID conversion failures | Treat all run, hypothesis, and candidate IDs as code-owned; canonicalize or replace them and relink candidates before persistence |
| P-026 | Autonomous novelty chasing | The planner selects an area mainly because it has few prior hypotheses, despite weak economic rationale or unusable data | Optimize for expected learning value across plausibility, data availability, viability, crowding, and test cost; never treat missing evidence as proof of opportunity |
| P-027 | Compatible provider skips or restricts final proposal tool | Catalog research completes, but the provider ends with ordinary text; thinking mode may also reject forced `tool_choice` | Recover proposal JSON from the response; otherwise use one tool-free, response-format-free finalization pass with the exact JSON schema and validate the returned JSON locally |
| P-028 | Scalar field wrapped as VECTOR | A MATRIX field is passed through `vec_avg` or another `vec_*` reducer, so every candidate fails deterministic compilation | Tell the planner that MATRIX fields are already scalar; deterministically remove only identity-like vector reducers directly around verified non-VECTOR fields and record the repair |
| P-029 | Provider exceeds candidate budget | The prompt allows one candidate, but the provider returns several and execution fails before compilation | Treat the CLI policy as authoritative; constrain planner output to valid baseline candidates and retain setting alternatives only when their matching baseline also fits |
| P-030 | Duplicate candidate reaches persistence | Two candidates have the same compiled expression and complete settings, often because one baseline is repeated for each setting alternative | Deduplicate by expression hash within the run before persistence; reuse one baseline across alternatives and require diversity in economic measurement rather than names or metadata |
| P-031 | Locally valid but account-invalid simulation settings | The model invents a region/universe pairing, unavailable neutralization, or decay/truncation outside the connected account's limits | Pull the live simulation-options schema before planning, ground fields in the selected context, and deterministically validate every recommended profile again before persistence or simulation |
| P-032 | Campaigns that never refine | Every round is a fresh set of unrelated implementations, so the best candidate is never improved and the campaign stalls | Later rounds reserve most slots for targeted refinements of the two best candidates, guided by a per-candidate diagnosis; P-005 still applies to the first round and to explore slots |

## Rules already promoted into the system

| Lesson | System control |
|---|---|
| Hypotheses must precede expressions | `HypothesisSpec` requires rationale, direction, horizon, falsification conditions, controlled taxonomy, and a novelty statement |
| Prior work must be considered | The planner searches research memory and retrieves area scorecards before proposing candidates |
| Lessons must affect future planning | The planner reads this post-action review through a fixed read-only tool |
| Settings must fit both the hypothesis and account | The planner receives live contexts, choices, and numeric limits; catalog retrieval follows the selected context and execution independently rejects unsupported profiles |
| Field and operator names cannot be guessed | Catalog tools expose exact configuration-compatible fields and account-enabled operators |
| Raw VECTOR use is unsafe | The deterministic compiler rejects a VECTOR field until a valid `vec_*` reduction is applied |
| Search budgets must be bounded | Candidate, request, batch, tree-depth, and node-count limits are enforced in code |
| Outcomes must be reproducible | Evaluator version and thresholds are stored with each decision |
| Failures are research evidence | Rejected simulations, BRAIN checks, yearly results, and raw responses are persisted |
| Area comparisons must not reward parameter spam | Scorecards use hypotheses as the primary unit and expose simulations consumed and sample confidence |
| Concept overlap is not performance correlation | Semantic retrieval, field reuse, self-correlation, and production correlation are stored as separate evidence |
| Settings must be learned without a sweep | The planner retrieves account options and hypothesis-level setting scorecards; alternatives are capped at two and each changes one tunable setting against an identical-expression baseline |
| Research progress must survive retries and restarts | The database and JSONL fallback derive totals from idempotent generation events; Telegram checkpoints advance only after delivery |
| Raw evidence should not be duplicated | Complete outcomes are archived once as checksum-verified gzip; Postgres retains compact normalized evidence and archive metadata |
| Autonomous research needs an evidence-first selection policy | Discovery reviews lessons and multi-dimensional area scorecards before choosing a mechanism, then checks nearby prior work and grounds the statement in the available catalog |

## Completed end-to-end validation: repeated news-reversal smoke test

- Validation date: 2026-07-23
- Run ID: `bc79943e-7f8e-4472-95cc-561c2567c70a`
- Candidate ID: `88cb6a2a-1915-4fbe-9c5d-82de94726016`
- BRAIN returned the existing alpha ID `vRveEr7Q`.
- The simulation completed successfully in 6 minutes 26 seconds.
- The deterministic decision remained `REJECTED` with the same Sharpe,
  fitness, turnover, and failed-check evidence.
- Telegram progress delivery succeeded and its local checkpoint was persisted.
- Supabase contains the run, hypothesis, candidate, simulation, 26 checks, 11
  yearly records, evaluation, research memory, and taxonomy assignments.
- Permanent totals are 2 simulation attempts and 1 unique generated alpha.

Operational lesson: BRAIN may return an existing alpha ID for a repeated
expression. Simulation effort and unique-alpha generation are therefore
different denominators and must never share the same idempotency key.

## Initial completed review: RavenPack news-reversal smoke test

### Run identity

- Review date: 2026-07-23
- Alpha ID: `vRveEr7Q`
- Pre-run classification: `equities` / `news_sentiment` /
  `mean_reversion` / `news_event`
- Expression:
  `rank(reverse(ts_zscore(vec_avg(nws18_qep), 20)))`
- Intended mechanism: unusually negative company news may temporarily
  overreact and reverse over the following several weeks.
- Decision: `REJECTED`

### Observed evidence

| Metric | Value |
|---|---:|
| Sharpe | 0.19 |
| Fitness | 0.01 |
| Turnover | 1.2634 |
| Returns | 0.0038 |
| Drawdown | 0.0578 |
| Margin | 0.000006 |
| Self-correlation | 0.1969 |
| Production correlation | 0.70 |

Failed BRAIN checks: `LOW_SHARPE`, `LOW_FITNESS`, `HIGH_TURNOVER`, and
`LOW_2Y_SHARPE`.

### Diagnosis

- The end-to-end technical path worked: account catalog retrieval, VECTOR
  reduction, compilation, BRAIN simulation, normalization, and deterministic
  evaluation were all exercised.
- The proposed mechanism was not supported by this implementation. Sharpe and
  fitness were far below the research gates.
- Turnover was 126.34%, which makes the construction economically unattractive
  and indicates that daily news changes dominated the intended multi-week
  reversal horizon.
- The two-year Sharpe failure weakens the case that the aggregate result hid a
  robust recent regime.
- Production correlation was exactly 0.70. Even though the configured gate is
  "no greater than 0.70," a boundary result should be treated as a crowding
  warning rather than reassurance.
- Low self-correlation does not rescue a weak alpha; uniqueness and quality are
  independent requirements.

### Lessons and next action

- Do not submit this alpha.
- Keep the result in research memory as negative evidence for this exact
  field/mechanism/horizon combination.
- A follow-up is justified only by a distinct economic explanation—for example,
  event persistence conditioned on news relevance or a slower aggregation—not
  by sweeping nearby lookbacks.
- Any follow-up must explicitly target lower turnover and explain how its
  information set differs from production-correlated signals.
- Import the existing result into normalized storage with new UUID lineage.
  Do not consume another BRAIN simulation merely to repair the historical
  record.

## Post-action review template

Copy this section for each meaningful research cycle.

### Review identity

- Review date:
- Run ID:
- Alpha IDs:
- Reviewer:
- Outcome: `accepted`, `rejected`, `failed`, or `inconclusive`

### Pre-run hypothesis

- Hypothesis:
- Expected mechanism and direction:
- Horizon and availability assumption:
- Asset classes:
- Research domains:
- Mechanisms:
- Catalysts:
- Falsification conditions:
- Candidate and simulation budget:
- Classification recorded before results: `yes` / `no`

### Prior-research context

- Closest retrieved hypotheses:
- Material novelty:
- Area scorecard sample size and confidence:
- Semantic-overlap risk:
- Shared-field or construction risk:
- Correlation-based crowding evidence:

### Candidate design

- Datasets and fields:
- Field types and VECTOR reductions:
- Transformations, direction, and horizon:
- Neutralization and other settings:
- Why each candidate is economically distinct:
- Data-timing or leakage checks:

### Results

- Simulation and evaluator versions:
- Thresholds:
- Sharpe, fitness, turnover, returns, drawdown, and margin:
- Yearly and out-of-sample stability:
- Failed BRAIN checks:
- Self- and production-correlation:
- Operational failures:

### Diagnosis

- What was directly observed:
- What is inferred:
- Which falsification conditions fired:
- Which pitfall IDs applied:
- Was the failure in the hypothesis, measurement, expression, data,
  implementation, or research process:

### Learning and promotion

- Reusable lesson:
- New compiler/evaluator/planner rule proposed:
- Documentation or taxonomy update:
- Database correction or backfill:
- Owner and target date:

### Follow-up decision

- `stop`, `replicate`, `refine mechanism`, `seek different data`, or
  `human review`
- Why this is not a parameter sweep:
- Maximum additional simulation budget:
- What evidence would end the follow-up:

## Action register

| Action | Source | Status | Completion evidence |
|---|---|---|---|
| Import `vRveEr7Q` with valid UUID lineage and its original raw payload | P-014, P-015 | Complete | Normalized run, hypothesis, simulation, 26 tests, 11 yearly rows, evaluation, taxonomy, memory, and checksum-verified archive query successfully |
| Verify the area scorecard after the historical import | P-010, P-016 | Complete | `news_sentiment` displays one evaluated hypothesis with low sample confidence and no premature viability claim |
| Confirm one future run persists automatically through the trusted local service-role client | P-014 | Pending | End-to-end run appears in normalized storage without exposing credentials |
| Review near-threshold correlations as warnings in human review | P-018 | Active rule | Review notes explicitly discuss boundary correlation rather than only the Boolean gate |

## Review quality checklist

Before closing a review, confirm:

- The original hypothesis, taxonomy, and falsification conditions are intact.
- Outcomes are not cherry-picked and failed candidates remain visible.
- Observations and inferences are clearly separated.
- Semantic novelty is not presented as proof of low signal correlation.
- Area viability is normalized by hypotheses, attempts, and evidence volume.
- Proposed follow-ups are mechanism-driven and budget-limited.
- At least one concrete action is assigned, or the research line is explicitly
  closed.
- No secret or private authentication material is present.
