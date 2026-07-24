# Handoff: WorldQuant BRAIN alpha automation

Last updated: 2026-07-24  
Workspace: `/Users/SIPSS0592/Documents/ACE API [Gold]`

## Objective

Continue building a hypothesis-first WorldQuant BRAIN research system that:

1. Authenticates locally with WorldQuant credentials.
2. Sends Persona/biometric authentication links to the owner's Telegram bot.
3. Reuses a protected BRAIN session until it expires.
4. Retrieves the exact datasets, fields, and operators available to the account.
5. Lets an LLM propose falsifiable hypotheses and typed alpha expressions.
6. Validates and simulates alphas through deterministic Python code.
7. Stores queryable metrics, checks, yearly statistics, decisions, and archive
   pointers in Supabase while keeping each full result in one compressed
   private archive.
8. Does not automatically submit alphas. Submission remains a human decision.
9. Maintains permanent simulation/alpha totals and sends periodic Telegram
   progress updates.

## Current status

The local authentication, catalog, compiler, orchestration, simulation,
evaluation, local persistence, documentation, and Supabase persistence code
are implemented.

Planner model access is built with an explicit OpenAI SDK client. It supports
the official Responses API and OpenAI-compatible Chat Completions providers via
`ALPHA_AGENT_API_KEY`, `ALPHA_AGENT_BASE_URL`, `ALPHA_AGENT_MODEL`, and
`ALPHA_AGENT_API_MODE`. Custom endpoints default to typed proposal submission
through a function tool, avoiding unsupported `response_format` requests.
Custom-provider tracing defaults off. Research-memory embeddings use the
private Supabase `research-embed` function and `gte-small`.
Provider-invented placeholder IDs are replaced with code-owned UUIDs, and
candidate lineage is relinked before the first database write.

Online planning now pulls the complete account-visible BRAIN simulation
settings schema rather than only the current universe and neutralization. The
planner may select an account-allowed instrument/region/delay/universe context
that fits the hypothesis, retrieves datasets and fields in that same context,
and combines scorecards across all tunable settings with API choices and
numeric limits. Execution validates every recommended profile against the live
account response before persistence or simulation. Offline planning retains
the CLI structural context. Campaigns freeze the selected structural context
after round one while still allowing controlled one-setting alternatives.

A live BRAIN simulation completed successfully:

- Alpha ID: `vRveEr7Q`
- Expression:
  `rank(reverse(ts_zscore(vec_avg(nws18_qep), 20)))`
- BRAIN simulation succeeded.
- Research decision: `REJECTED`.
- No alpha was submitted.

The base schema, research-memory/taxonomy migration, and evidence-aware
simulation-setting migration are applied and verified on the remote project.
The permanent-counter/notification migrations are also applied and verified.
A fresh full-pipeline smoke test completed and its normalized output is stored
remotely. The trusted local runner still needs Supabase environment variables
to exercise automatic persistence without an import bridge.

## Live simulation result

Headline metrics:

| Metric | Value |
|---|---:|
| Sharpe | 0.19 |
| Fitness | 0.01 |
| Turnover | 1.2634 |
| Returns | 0.0038 |
| Drawdown | 0.0578 |
| Margin | 0.000006 |
| PnL | 379,658 |
| Self-correlation | 0.1969 |
| Production correlation | 0.70 |

Configured evaluator reasons for rejection:

- Sharpe 0.19 is below 1.25.
- Fitness 0.01 is below 1.0.
- Turnover 1.2634 is outside 0.01–0.70.
- BRAIN failed `LOW_SHARPE`, `LOW_FITNESS`, `HIGH_TURNOVER`, and
  `LOW_2Y_SHARPE`.

The full result is in:

`research_runs/test_simulation_result.json`

This file was refreshed by the 2026-07-23 end-to-end validation and now uses
the full `ResearchReport` shape. Its top-level sections include:

```text
run
proposal
compiled
compile_errors
simulations
evaluations
```

The current report has valid run, hypothesis, and candidate UUID lineage and
has been normalized into Supabase.

## Authentication and Telegram

Main implementation: `ace_lib.py`

Behavior:

- `ace.start_session()` first loads the saved BRAIN cookie file.
- It verifies the session with BRAIN and reuses it while sufficiently valid.
- When expired, it signs in with the locally stored WorldQuant credentials.
- If BRAIN requests Persona verification, the authentication URL is sent to
  the configured Telegram chat.
- The script polls BRAIN automatically; no `/auth_done` response is required.
- On success, the refreshed cookie is saved atomically.

Current session path:

```text
.secrets/platform-brain-session.json
```

Verified permissions:

```text
.secrets/                              0700
.secrets/platform-brain-session.json  0600
```

Both `.env` and `.secrets/` are ignored by `.gitignore`. Never display, commit,
upload, or send their values to an LLM.

Relevant environment variables:

```dotenv
TELEGRAM_BOT_TOKEN=...
TELEGRAM_CHAT_ID=...
ALPHA_PROGRESS_TELEGRAM_ENABLED=true
ALPHA_PROGRESS_NOTIFY_EVERY_SIMULATIONS=10
ALPHA_PROGRESS_NOTIFY_MIN_INTERVAL_SECONDS=3600
BRAIN_SESSION_FILE=.secrets/platform-brain-session.json
```

Optional WorldQuant credentials:

```dotenv
BRAIN_CREDENTIAL_EMAIL=...
BRAIN_CREDENTIAL_PASSWORD=...
```

If they are absent, ACE uses the existing local credentials file or prompts
locally. Credentials are never included in the persisted session cookie file.

Useful checks:

```bash
.venv/bin/python telegram_bot.py check
.venv/bin/python telegram_bot.py send "BRAIN bot test"
```

## Catalogs

### Operators

`brain_operators_reference.md`

- Generated from the authenticated account.
- Contains 83 unique account-enabled `REGULAR` operators.
- Includes signatures, scopes, descriptions, categories, and access levels.
- Use exact names from this catalog. For negation this account exposes
  `reverse(x)`, not `negative(x)`.

Refresh:

```bash
.venv/bin/python generate_operator_reference.py
```

### Dataset fields

Helper: `dataset_fields.py`

Behavior:

- Checks the local cache/index before contacting BRAIN.
- Retrieves missing dataset fields from BRAIN.
- Organizes them by category, dataset, and BRAIN configuration.
- Writes Markdown with descriptions, type, region, universe, delay, users,
  alpha count, coverage, and value score when available.

Cached smoke-test dataset:

```text
Fields/news/ravenpack-news-data--news18/
  equity__usa__top3000__delay-1.md
```

It contains 121 fields. The live test used:

```text
nws18_qep
```

This is a `VECTOR` field describing equity-news sentiment polarity. A VECTOR
must first be reduced by an enabled `vec_*` operator, such as `vec_avg`.

Retrieve or refresh:

```bash
.venv/bin/python dataset_fields.py news18
.venv/bin/python dataset_fields.py news18 --force
```

## Alpha research architecture

Package: `alpha_orchestrator/`

| File | Purpose |
|---|---|
| `models.py` | Pydantic contracts for hypotheses, typed expressions, settings, simulations, and reports |
| `catalog.py` | Parses/searches local operator and field catalogs; can retrieve missing datasets |
| `fastexpr.py` | Deterministically validates and compiles typed trees to FASTEXPR |
| `brain.py` | Enforces simulation budgets, calls BRAIN, normalizes results, and evaluates gates |
| `repository.py` | JSONL fallback and service-role Supabase persistence |
| `manager.py` | LLM planner with fixed post-action lessons, narrow research/catalog tools, and deterministic orchestration |
| `cli.py` | Inspect, search, plan, and execute commands |
| `env.py` | Loads simple `.env` values without executing shell expressions |

Security boundary:

- The LLM gets narrow read-only catalog tools.
- The LLM reads only the fixed, non-secret post-action review; it cannot select
  arbitrary files.
- It returns `HypothesisSpec`, `ResearchProposal`, and typed `ExpressionNode`
  data.
- It does not get credentials, cookies, Telegram secrets, Supabase keys,
  arbitrary HTTP, arbitrary SQL, or alpha submission.
- Python validates fields, settings, VECTOR handling, operator scope and
  arity, expression depth, node count, duplicates, and budgets.

The default research gates are:

```text
minimum Sharpe:                1.25
minimum fitness:               1.00
minimum turnover:              0.01
maximum turnover:              0.70
maximum self-correlation:      0.70
maximum production correlation: 0.70
required failed BRAIN tests:   none
```

## Main commands

Inspect cached catalogs:

```bash
.venv/bin/python run_alpha_research.py inspect-catalog
.venv/bin/python run_alpha_research.py search fields "negative news sentiment"
.venv/bin/python run_alpha_research.py search operators "rolling zscore"
```

Plan without contacting BRAIN:

```bash
.venv/bin/python run_alpha_research.py research \
  "Test whether unusually negative company news overreacts and reverses" \
  --offline
```

Simulate explicitly:

```bash
.venv/bin/python run_alpha_research.py research \
  "Test whether unusually negative company news overreacts and reverses" \
  --simulate \
  --max-candidates 8
```

Run the deterministic smoke test:

```bash
.venv/bin/python run_test_simulation.py
```

The updated smoke-test script now constructs a real `HypothesisSpec` with UUID
lineage and runs it through `AlphaResearchOrchestrator`. It chooses
`SupabaseRepository` only when both required Supabase environment variables
are present; otherwise it writes an append-only JSONL audit trail.

## Supabase work

Target project reference:

```text
cthuygsyqshxposjsgbk
```

The user ran:

```bash
codex mcp add supabase \
  --url "https://mcp.supabase.com/mcp?project_ref=cthuygsyqshxposjsgbk"
codex mcp login supabase
npx skills add supabase/agent-skills
```

OAuth completed, the Supabase skills are installed under `.agents/skills`, and
the Supabase MCP tools are available.

Remote-state warning:

- Migration `20260723060525_create_worldquant_alpha_research_schema` is applied.
- Migration `20260723062642_add_research_memory_taxonomy_and_scorecards` is
  applied.
- Migration `20260723065735_add_evidence_aware_simulation_setting_scorecards`
  is applied.
- The durable generation-counter and Telegram-checkpoint migration is applied.
- Migration `20260723072842_count_simulation_attempts_separately_from_alphas`
  is applied.
- The compressed raw-outcome archive migration is applied.
- Migration `use_supabase_gte_small_embeddings` is applied.
- Edge Function `research-embed` version 1 is active with JWT verification.
- The existing research-memory row is backfilled with a normalized
  384-dimensional `gte-small` vector, and semantic retrieval is verified.
- The `vector` extension is installed at version `0.8.2`.
- All 13 research tables exist; every table has RLS enabled.
- All three scorecard views are `security_invoker`.
- `anon` and `authenticated` have no DML access to the research-memory tables.
- Only `service_role` can execute `search_research_memory(...)`.
- The historical `vRveEr7Q` attempt is represented by a seeded counter event.
- A new full-pipeline run returned the same alpha ID and is normalized as run
  `bc79943e-7f8e-4472-95cc-561c2567c70a`.
- Permanent totals are 2 simulation attempts and 1 unique generated alpha.
- The normalized run has 26 BRAIN checks, 11 yearly records, one rejected
  evaluation, research memory, and four taxonomy assignments.

### Schema

Files:

```text
supabase_schema.sql
supabase_research_memory.sql
supabase_simulation_settings.sql
supabase_progress_notifications.sql
supabase_progress_counter_fix.sql
supabase_storage_optimization.sql
supabase_native_embeddings.sql
```

Together they create:

```text
research_runs
hypotheses
alpha_candidates
simulations
simulation_tests
simulation_yearly_stats
evaluations
agent_events
taxonomy_terms
hypothesis_taxonomy
research_memory
research_generation_events
research_notification_checkpoints
```

Read-only secured views and retrieval:

```text
research_hypothesis_scorecards
research_area_scorecards
research_setting_scorecards
research_generation_counters
search_research_memory(...)
```

Design:

- UUID/bigint primary keys.
- Foreign keys with cascade deletion for run lineage.
- Indexes on every foreign key and common query filters.
- Headline metrics as numeric columns on `simulations`.
- Headline metrics and compact test evidence retained in Postgres; the complete
  outcome is stored once in a checksum-verified gzip archive.
- Individual BRAIN checks normalized into `simulation_tests`.
- Yearly records normalized into `simulation_yearly_stats`.
- RLS enabled on every public table.
- No `anon` or `authenticated` policy.
- Explicit access for `service_role` only.
- Upgrade-safe `add column if not exists` statements for the older JSON-only
  `simulations` table.
- Controlled, multi-label pre-simulation taxonomy for asset class, research
  domain, economic mechanism, and catalyst.
- Indexed full-text search plus optional 384-dimensional Supabase
  `gte-small` embeddings.
- Hypothesis-level scorecards to avoid overweighting parameter variants.
- Area scorecards with smoothed acceptance, sample confidence, efficiency,
  stability, viability, field popularity, and correlation-based crowding.
- Normalized candidate settings and stable setting fingerprints.
- Evidence-labelled baseline settings plus at most two one-factor,
  identical-expression alternatives.
- Setting scorecards by taxonomy context for neutralization, decay,
  truncation, pasteurization, test period, NaN handling, and max trade.
- Setting evidence aggregated by hypothesis so parameter variants do not
  inflate the result.
- Exact vector scans while the corpus is small; no HNSW index yet.
- Candidate-keyed simulation events and alpha-ID-keyed generation events keep
  retry-safe attempt and unique-alpha totals separate.
- Telegram checkpoints advance only after confirmed delivery; notifications
  are best-effort and cannot fail a research run.
- New full outcomes are gzip-compressed into private Supabase Storage before
  compact database persistence, with a `0600` local fallback.
- The normalized smoke-test row was compacted from 24.45 KiB to 16.93 KiB of
  logical Postgres data; its full outcome is retained in a verified 1.98 KiB
  local gzip archive.

`alpha_orchestrator/repository.py` was updated to populate the headline columns,
normalized test rows, and yearly-stat rows.

Runtime environment expected by the local orchestrator:

```dotenv
SUPABASE_URL=https://cthuygsyqshxposjsgbk.supabase.co
SUPABASE_SERVICE_ROLE_KEY=...
```

The service-role key must be entered locally by the user and must never be
shown to or retrieved by an LLM.

### Exact next Supabase step

Configure `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` in the trusted local
`.env`. The completed validation used local JSONL persistence plus a trusted
Supabase import because those two variables were absent. One later approved
smoke test should exercise `SupabaseRepository` automatically without the
manual import bridge.

## Documentation

Read these before changing the planner or storage contract:

| File | Contents |
|---|---|
| `docs/ACE_RESEARCH_WORKFLOW.md` | Canonical user and AI overview of the complete research, memory, simulation, evaluation, and learning workflow |
| `docs/LLM_ALPHA_AUTHORING_GUIDE.md` | Required hypothesis, retrieval, expression, validation, evaluation, and storage contract |
| `docs/POST_ACTION_REVIEW.md` | Living pitfall register, completed-run lessons, action register, and reusable post-run review template |
| `docs/TEST_SIMULATION_REPORT.md` | Full interpretation of alpha `vRveEr7Q` |
| `docs/SUPABASE_ALPHA_RESULTS.md` | Table descriptions and useful queries |
| `README.md` | User-facing setup and command reference |

## Test state

Last full test command:

```bash
.venv/bin/python -m unittest discover -p 'test_*.py' -v
```

Result:

```text
74 tests passed
```

The CLI also supports one-shot autonomous research discovery with no
user-supplied idea:

```bash
.venv/bin/python run_alpha_research.py discover --offline
```

`AlphaResearchPlanner.plan_autonomously()` reviews lessons, multi-dimensional
area scorecards, prior research, settings evidence, and the available catalog.
`AlphaResearchOrchestrator.discover_and_run()` persists the generated
hypothesis title as the run idea. Simulation remains opt-in with `--simulate`,
and alpha submission remains unavailable.

Additional syntax verification:

```bash
.venv/bin/python -m py_compile \
  alpha_orchestrator/models.py \
  alpha_orchestrator/catalog.py \
  alpha_orchestrator/repository.py \
  alpha_orchestrator/research_memory.py \
  alpha_orchestrator/llm.py \
  alpha_orchestrator/manager.py \
  alpha_orchestrator/cli.py
```

New Supabase repository coverage:

`test_supabase_repository.py` verifies that one simulation produces a headline
simulation row, normalized test row, and yearly-stat row. It also verifies
pre-simulation taxonomy assignments, canonical research-memory content, and a
384-dimensional Supabase embedding write. It now also verifies normalized
setting columns, stable setting fingerprints, and setting-scorecard query
filters.

`test_alpha_orchestrator.py` also verifies that the fixed post-action review is
available to the planner, that controlled setting alternatives change exactly
one tunable value, and that alternative candidates reuse a baseline expression.

Run all tests again after any persistence or schema change.

## Known limitations and cautions

- This workspace is not currently a Git repository; there is no commit history
  protecting changes.
- The historical result JSON uses the old top-level shape.
- The remote corpus currently contains only one evaluated hypothesis, so
  viability remains intentionally inconclusive.
- Area viability stays `NULL` until an area has at least five evaluated
  hypotheses; this intentionally avoids overinterpreting tiny samples.
- Semantic embeddings are optional. Keyword retrieval remains available if
  embedding generation is disabled or fails.
- Semantic similarity finds concept overlap; it is not a substitute for
  field-reuse evidence or measured self/production correlation when assessing
  crowding.
- The vector corpus has no HNSW index yet; exact search preserves recall at the
  current scale.
- The local runner needs a service-role key for automatic Supabase writes; MCP
  authentication alone does not inject that key into Python.
- BRAIN simulation can take several minutes.
- When a BRAIN session expires, the newest Telegram Persona link must be
  completed while that exact process is polling.
- Do not expose credentials, Telegram tokens, BRAIN session cookies, or the
  Supabase service-role key.
- Do not add automatic alpha submission without explicit user authorization
  and a human review gate.
- A BRAIN simulation succeeding is not the same as an alpha passing research
  gates.

## Suggested prompt for the next task

```text
Read HANDOFF.md and the Supabase skill. Continue from the existing workspace.
The base, research-memory, and evidence-aware simulation-setting migrations are
already applied and verified on project cthuygsyqshxposjsgbk. Import
research_runs/test_simulation_result.json into the normalized tables without
rerunning BRAIN. Generate UUID lineage, classify it as equities /
news_sentiment / mean_reversion / news_event, populate research memory, verify
the hypothesis and area scorecards, and rerun the advisors. Do not expose any
secrets and do not submit an alpha.
```
