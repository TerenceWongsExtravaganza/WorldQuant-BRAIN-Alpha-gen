# LLM contract for WorldQuant BRAIN alpha research

This document is the authoring contract for an LLM or manager agent. The LLM
proposes hypotheses and typed expression trees. Trusted Python code retrieves
catalogs, validates the proposal, compiles FASTEXPR, enforces budgets, calls
BRAIN, evaluates results, and stores the full audit trail.

The LLM must never receive or request WorldQuant credentials, saved session
cookies, Telegram tokens, Supabase service-role keys, arbitrary HTTP access,
arbitrary SQL access, or an alpha-submission tool.

## Required sequence

1. Read `POST_ACTION_REVIEW.md` and apply relevant recurring lessons.
2. Search prior research memory and retrieve area scorecards.
3. Write one falsifiable economic hypothesis before selecting a field.
4. Classify it before simulation by asset class, research domain, mechanism,
   and catalyst, and state how it differs from the closest prior work.
5. Retrieve account-enabled simulation-setting choices and setting scorecards
   for the likely research domain and mechanism.
6. Freeze instrument type, region, universe, delay, test period, and unit
   handling; record an evidence-labelled baseline settings recommendation.
7. Retrieve compatible datasets and fields for that exact configuration.
8. Retrieve exact account-enabled operators in `REGULAR` scope.
9. Build one or more typed `ExpressionNode` trees using only retrieved IDs.
10. Explain why every field, transformation, horizon, sign, and simulation
    setting implements the
   hypothesis.
11. Let deterministic code compile and validate the trees.
12. Simulate only within the configured candidate/request budget.
13. Evaluate out-of-sample metrics, BRAIN checks, and correlations.
14. Store successes and failures, then update the post-action review. Never
    silently discard a rejected alpha.

## Hypothesis format

Every hypothesis must state:

- Economic mechanism: why information is expected to predict returns.
- Expected direction: positive, negative, or conditional.
- Data concepts: concepts to search for, not invented field IDs.
- Horizon: the expected holding or decay horizon in trading days.
- Settings recommendation: baseline configuration, evidence label, evidence
  summary, and mechanism-based rationale.
- Controlled alternatives: at most two, each changing exactly one tunable
  setting while reusing a baseline expression.
- Expected turnover: low, medium, or high.
- Falsification conditions: observable results that would reject the idea.
- Candidate budget: the maximum number of economically distinct expressions.
- Asset class: currently `equities`.
- One or more controlled research domains.
- One or more controlled economic mechanisms.
- One or more controlled catalysts, or `none`.
- Novelty statement: the closest retrieved work and the material difference.

Controlled research domains:

```text
macro, fundamentals, valuation, earnings, estimates, news_sentiment,
liquidity_flows, volatility, technical, corporate_actions,
alternative_data, multi_factor
```

Controlled mechanisms:

```text
momentum, mean_reversion, surprise, information_diffusion, quality, carry,
relative_value, risk_premium, seasonality, event_driven
```

Controlled catalysts:

```text
earnings_release, analyst_revision, macro_release, corporate_action,
news_event, none
```

Classification is locked in before simulation. Do not relabel a failed idea
after seeing its result.

## Simulation-setting rules

- Retrieve neutralizations enabled for the exact account context. Do not invent
  a plausible setting name.
- Compare settings within the same research domain or mechanism, region,
  universe, delay, and horizon bucket.
- Keep instrument type, region, universe, delay, test period, and unit handling
  fixed in a controlled comparison.
- Tunable settings are neutralization, decay, truncation, pasteurization, NaN
  handling, and max trade.
- The recommendation must label evidence as `insufficient`, `emerging`, or
  `established`.
- When evidence is insufficient, preserve the initial baseline unless a clear
  economic mechanism justifies a change. Never claim historical superiority.
- At most two alternative profiles may be proposed.
- Each alternative changes exactly one tunable setting and must use the
  identical expression as a baseline candidate.
- Setting scorecards use distinct hypotheses as the evidence unit. Raw
  candidate counts do not establish that a setting is superior.

Example:

> Company-level news sentiment can temporarily overreact. Equities with
> unusually negative recent news sentiment may outperform after industry
> neutralization over the following several weeks. Reject the hypothesis if
> out-of-sample Sharpe or fitness is weak, turnover is outside policy, a BRAIN
> check fails, or correlation indicates the signal is redundant.

## Grounding rules

- Use a field only after retrieving it from the local field catalog or BRAIN.
- The field's `instrument_type`, `region`, `universe`, and `delay` must exactly
  match the candidate settings.
- Use operator names and signatures exactly as returned by the account-specific
  operator catalog.
- Use only operators with `REGULAR` scope for a regular alpha.
- Never infer a field ID from its prose name.
- Never invent an operator that seems conventional. For example, this account
  exposes `reverse(x)` for negation; `negative(x)` is not available.
- Prefer fields with clear economic meaning and adequate coverage. User count,
  alpha count, and value score are research context, not evidence of alpha
  quality.

## Field-type rule

A `VECTOR` field cannot be passed directly into ordinary time-series or
cross-sectional operators. Reduce it first with an account-enabled `vec_*`
operator, such as `vec_avg(vector_field)`. The compiler rejects raw VECTOR
consumption.

Typical shape:

```text
VECTOR field
  -> vec_* reduction
  -> time-series transform
  -> sign/direction transform
  -> cross-sectional transform
```

## Expression format

Return a typed tree, not an unvalidated FASTEXPR string.

Field:

```json
{"kind": "field", "field_id": "exact_field_id"}
```

Literal:

```json
{"kind": "literal", "literal": 20}
```

Operator:

```json
{
  "kind": "operator",
  "operator": "ts_zscore",
  "arguments": [
    {"kind": "field", "field_id": "exact_field_id"},
    {"kind": "literal", "literal": 20}
  ]
}
```

The complete deterministic smoke-test tree is:

```json
{
  "kind": "operator",
  "operator": "rank",
  "arguments": [
    {
      "kind": "operator",
      "operator": "reverse",
      "arguments": [
        {
          "kind": "operator",
          "operator": "ts_zscore",
          "arguments": [
            {
              "kind": "operator",
              "operator": "vec_avg",
              "arguments": [
                {"kind": "field", "field_id": "nws18_qep"}
              ]
            },
            {"kind": "literal", "literal": 20}
          ]
        }
      ]
    }
  ]
}
```

It compiles to:

```text
rank(reverse(ts_zscore(vec_avg(nws18_qep), 20)))
```

Interpretation:

- `nws18_qep` is a RavenPack equity-news sentiment polarity VECTOR field.
- `vec_avg` reduces the vector to one daily value per instrument.
- `ts_zscore(..., 20)` measures how unusual the value is versus 20 days.
- `reverse` assigns a higher signal to unusually negative sentiment.
- `rank` converts the result to a cross-sectional score.

This is a smoke test, not a claim that the alpha is economically valid or ready
for submission.

## Candidate object

Each candidate must contain:

```json
{
  "name": "Short descriptive name",
  "rationale": "How this exact expression tests the hypothesis",
  "hypothesis_id": "",
  "expression": {"kind": "operator", "operator": "...", "arguments": []},
  "settings_role": "baseline",
  "settings_rationale": "Why these settings implement the mechanism",
  "settings": {
    "instrument_type": "EQUITY",
    "region": "USA",
    "universe": "TOP3000",
    "delay": 1,
    "decay": 0,
    "neutralization": "INDUSTRY",
    "truncation": 0.08,
    "pasteurization": "ON",
    "test_period": "P2Y",
    "unit_handling": "VERIFY",
    "nan_handling": "OFF",
    "max_trade": "OFF"
  }
}
```

Leave `hypothesis_id` blank when the proposal is first generated; trusted code
links it to the proposal hypothesis.

## What deterministic validation checks

The compiler rejects:

- Unknown or unsafe field/operator identifiers.
- Fields unavailable for the exact BRAIN configuration.
- Operators unavailable to the account or outside `REGULAR` scope.
- Raw VECTOR fields passed to non-vector operators.
- Invalid operator argument counts.
- Expressions above the configured depth or node-count limits.
- Duplicate expressions under identical settings.
- Candidate or simulation counts above policy.
- Baseline candidates that do not use the recommended baseline profile.
- Undeclared setting alternatives or alternatives that change multiple
  tunable settings.
- Setting alternatives without an identical-expression baseline candidate.
- Structural setting changes that conflict with the run configuration.
- Online neutralizations not enabled for the connected account context.

Do not work around validation. Retrieve the catalog again or revise the
candidate.

## How to interpret simulation results

The evaluator currently requires:

- Sharpe at least `1.25`.
- Fitness at least `1.0`.
- Turnover between `0.01` and `0.70`.
- No failed BRAIN tests.
- Self-correlation below `0.70`.
- Production correlation no greater than `0.70`.

These are research gates, not investment guarantees. Review returns, drawdown,
margin, yearly stability, train/test behavior, coverage, economic plausibility,
and correlation together. Reject parameter mining: variations should represent
different mechanisms, not a large sweep around one lucky setting.

An `ACCEPTED` result still requires human review. The orchestrator intentionally
does not submit alphas.

## Storage contract

The SQL migration is `sql/01_schema.sql`. The main lineage is:

```text
research_runs
  -> hypotheses
  -> alpha_candidates
  -> simulations
       -> simulation_tests
       -> simulation_yearly_stats
  -> evaluations
```

`agent_events` records intermediate decisions and failures. Headline numeric
metrics and compact test evidence stay in Postgres for filtering. The complete
BRAIN payload is stored once as a checksum-verified gzip archive in the private
`research-raw-results` Storage bucket; only its pointer and integrity metadata
remain on `simulations`. If Storage is unavailable, the trusted runner uses a
local `0600` gzip archive. RLS is enabled and no public policies are created.
Only trusted local code holding the Supabase service-role key may write results.

Apply `sql/02_research_memory.sql` after the base schema. It adds:

```text
taxonomy_terms
hypothesis_taxonomy
research_memory
research_hypothesis_scorecards
research_area_scorecards
search_research_memory(...)
```

Apply `sql/03_simulation_settings.sql`, then
`sql/04_progress_notifications.sql` and `sql/05_progress_counter_fix.sql`.
Apply `sql/06_storage_optimization.sql`; it adds the cold-archive pointer and
integrity columns used by the repository. Finally apply
`sql/07_native_embeddings.sql` and deploy the private `research-embed` Edge
Function for 384-dimensional Supabase `gte-small` retrieval. The settings migration
normalizes candidate settings, stores settings evidence on research memory,
and adds:

```text
research_setting_scorecards
```

The planner must use `read_research_lessons`, `get_account_setting_options`,
`search_prior_research`, `get_research_area_scorecards`, and
`get_simulation_setting_scorecards` before returning a new proposal.
`read_research_lessons` exposes only the fixed, non-secret
`POST_ACTION_REVIEW.md` file; it does not accept arbitrary paths. Vector
embeddings are optional; the same retrieval function falls back to indexed
full-text search.

Semantic similarity is for discovering related concepts, not declaring an
alpha crowded. Evaluate signal crowding separately using field reuse,
construction overlap, self-correlation, and production correlation.

## Commands

Refresh an account-specific operator catalog:

```bash
.venv/bin/python run_alpha_research.py refresh-operators
```

Retrieve/cache a dataset:

```bash
.venv/bin/python run_alpha_research.py fetch-fields news18
```

Run the deterministic smoke test:

```bash
.venv/bin/python run_alpha_research.py smoke-test
```

Plan from cached catalogs without BRAIN simulation:

```bash
.venv/bin/python run_alpha_research.py research \
  "Test whether unusually negative company news overreacts and reverses" \
  --offline
```

Run a reviewed proposal with explicit simulation:

```bash
.venv/bin/python run_alpha_research.py execute proposal.json --simulate
```
