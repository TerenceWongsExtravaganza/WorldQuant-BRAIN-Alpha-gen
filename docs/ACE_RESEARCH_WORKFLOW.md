# ACE alpha research workflow

Last updated: 2026-07-23

## Who this document is for

This is the starting point for both:

- A user who wants to understand what ACE does, run research safely, and
  interpret the output.
- An AI agent that needs to continue development or operate the research
  workflow without guessing how the system is intended to work.

ACE is a hypothesis-first research system for WorldQuant BRAIN alphas. It helps
form research ideas, grounds them in the exact data and operators available to
the account, validates expressions, optionally simulates them, evaluates the
results, and retains both successes and failures for future research.

ACE does **not** automatically submit alphas. A result passing the research
gates still requires human review.

## System at a glance

```mermaid
flowchart TD
    U["User idea or autonomous discovery"] --> L["Read post-action lessons"]
    L --> M["Search prior research memory"]
    M --> S["Review research-area scorecards"]
    S --> H["Write and classify a falsifiable hypothesis"]
    H --> C["Retrieve exact datasets, fields, and operators"]
    C --> T["Build typed candidate expression trees"]
    T --> V{"Deterministic validation"}
    V -->|"Invalid"| F["Persist failure and revise"]
    V -->|"Valid, plan only"| P["Save proposal and report"]
    V -->|"Valid, simulation approved"| B["Run WorldQuant BRAIN simulation"]
    B --> E["Apply deterministic evaluation gates"]
    E --> D["Persist metrics, checks, lineage, and decision"]
    D --> R["Update post-action review"]
    R --> M
```

The feedback loop is the core design: every evaluated hypothesis becomes
evidence for future retrieval, area viability, crowding analysis, and process
improvement.

## What the main terms mean

| Term | Meaning |
|---|---|
| Research idea | A user's starting question or an LLM-originated research statement |
| Hypothesis | A falsifiable economic claim with a mechanism, direction, horizon, and rejection conditions |
| Candidate | One concrete expression designed to test the hypothesis |
| FASTEXPR | The expression language accepted by WorldQuant BRAIN |
| Grounding | Verifying that datasets, fields, field types, and operators really exist for the selected BRAIN configuration |
| Simulation | A BRAIN backtest of a validated candidate |
| Evaluation | Deterministic acceptance/rejection using stored thresholds and BRAIN checks |
| Research memory | Searchable hypothesis text, taxonomy, configuration, outcomes, and optional vector embedding |
| Area scorecard | Evidence aggregated by research domain, mechanism, catalyst, or asset class |
| Post-action review | Qualitative lessons, recurring pitfalls, and follow-up actions |
| Accepted | Passed the configured research gates; it does not mean submitted |

## Model provider configuration

The planner uses the OpenAI Python SDK through the Agents SDK. The official
OpenAI configuration is:

```dotenv
OPENAI_API_KEY=...
ALPHA_AGENT_MODEL=gpt-5-mini
```

For an OpenAI-compatible provider:

```dotenv
ALPHA_AGENT_API_KEY=...
ALPHA_AGENT_BASE_URL=https://provider.example/v1
ALPHA_AGENT_MODEL=provider-model
ALPHA_AGENT_API_MODE=chat_completions
```

The custom endpoint must implement compatible tool calling. It does not need
`response_format`: custom URLs default to submitting the Pydantic-validated
proposal through a typed function tool. Native JSON-schema response formats
can be enabled explicitly with `ALPHA_AGENT_STRUCTURED_OUTPUTS=true`. Tracing
defaults off for custom endpoints. Research-memory embeddings do not use that
provider: the private Supabase `research-embed` Edge Function uses built-in
`gte-small`. They can be disabled with `RESEARCH_EMBEDDINGS_ENABLED=false`.

## The four ways ACE can be used

### 1. Plan-only research

The AI creates a hypothesis and candidates, and deterministic code compiles
them. BRAIN is not contacted for simulation.

Use this to review the idea, fields, expression logic, and settings before
spending simulation budget.

```bash
.venv/bin/python run_alpha_research.py research \
  "Test whether analyst estimate revisions diffuse slowly into prices" \
  --offline
```

`--offline` means cached catalogs only. Omit it if missing datasets or fields
need to be retrieved from BRAIN. Simulation still remains off unless
`--simulate` is supplied.

### 2. Reviewed live simulation

The same planning and validation steps run, followed by an authenticated BRAIN
simulation and deterministic evaluation.

```bash
.venv/bin/python run_alpha_research.py research \
  "Test whether analyst estimate revisions diffuse slowly into prices" \
  --simulate \
  --max-candidates 8
```

Simulation is always opt-in. Authentication may require completing the newest
Persona link sent through Telegram.

### 3. Autonomous research discovery

The LLM can originate the research statement without any topic supplied by the
user:

```bash
.venv/bin/python run_alpha_research.py discover --offline
```

It first reviews lessons and area scorecards, selects a promising mechanism,
checks nearby prior research and crowding, evaluates setting evidence, and
grounds the idea in exact available fields and operators. The generated
hypothesis title becomes the persisted run idea. One invocation produces one
bounded proposal. Add `--simulate` only when live BRAIN simulation is intended;
there is still no automatic alpha submission.

### 4. Execute a saved proposal

A user or AI can inspect and edit a generated `ResearchProposal` JSON, then run
that exact proposal without asking the planner to generate it again.

```bash
.venv/bin/python run_alpha_research.py execute proposal.json
```

Add `--simulate` only after the proposal has been reviewed.

Historical results should be imported into storage without rerunning BRAIN
when the original payload is sufficient. Importing and simulating are different
operations.

## End-to-end workflow

### Step 1: Read accumulated lessons

The planner first reads `docs/POST_ACTION_REVIEW.md` through a fixed read-only
tool. This file contains:

- Recurring research and hypothesis pitfalls.
- Detection signals and corrective actions.
- Completed-run diagnoses.
- Lessons already promoted into code.
- Pending process actions.
- A reusable post-action review template.

This prevents qualitative lessons from becoming passive documentation.

### Step 2: Search prior research

The planner searches Supabase research memory using:

- Indexed full-text search for exact concepts and terminology.
- Optional 384-dimensional Supabase `gte-small` vector similarity for
  semantically related ideas.
- Filters such as region, universe, research domain, and mechanism.
- Reciprocal-rank combination when keyword and semantic results are both
  available.

The returned records include the hypothesis, classifications, prior status,
best metrics, production correlation, and example expressions.

If embeddings are unavailable, keyword retrieval still works. If Supabase is
not configured, ACE falls back to local JSONL persistence, but cross-run memory
search and area scorecards are unavailable.

### Step 3: Review area viability

The planner retrieves scorecards for a controlled dimension:

- `asset_class`
- `research_domain`
- `mechanism`
- `catalyst`

The usual first view is `research_domain`, which includes areas such as macro,
fundamentals, valuation, earnings, estimates, news and sentiment, liquidity and
flows, volatility, technical, corporate actions, alternative data, and
multi-factor research.

The scorecards answer:

- How many distinct hypotheses were researched?
- How many were evaluated and accepted?
- How much candidate and simulation budget was consumed?
- What were typical Sharpe, fitness, turnover, and drawdown?
- Were results stable across yearly periods?
- How often did BRAIN checks fail?
- How popular were the underlying fields?
- How correlated were results with self and production alphas?
- Is there enough evidence to discuss viability at all?

Area statistics use hypotheses as the main unit so that parameter sweeps do not
make a research area look artificially productive.

### Step 4: Form and freeze the hypothesis

Before choosing a field, the planner must state:

- Economic rationale and mechanism.
- Expected direction.
- Data concepts to search for.
- Expected horizon.
- Evidence-labelled baseline simulation settings and their rationale.
- Expected turnover.
- Explicit falsification conditions.
- Candidate budget.
- Novelty relative to retrieved research.

It must also classify the hypothesis before simulation:

| Dimension | Examples |
|---|---|
| Asset class | `equities` |
| Research domain | `macro`, `earnings`, `estimates`, `news_sentiment`, `valuation` |
| Mechanism | `momentum`, `mean_reversion`, `surprise`, `information_diffusion`, `quality` |
| Catalyst | `earnings_release`, `analyst_revision`, `macro_release`, `news_event`, `none` |

The classification is multi-label but controlled. It must not be changed after
results arrive merely to improve an area's statistics.

### Step 5: Recommend simulation settings

For online runs, the planner retrieves the connected account's current
`OPTIONS /simulations` schema. This includes allowed
instrument/region/delay/universe contexts, context-specific neutralizations,
choice values, and numeric constraints. The planner also retrieves setting
scorecards for the hypothesis's likely research domain or mechanism.

The recommendation contains:

- One baseline `BrainConfig`.
- An `insufficient`, `emerging`, or `established` evidence label.
- A summary of comparable historical results.
- A mechanism-based rationale.
- At most two controlled alternatives.

The first round may choose a different account-allowed structural context when
it better fits the hypothesis and available data. Dataset and field retrieval
then runs in that selected context. The execution gate independently verifies
every choice and numeric range against the account response. If that response
is unavailable, structural settings remain fixed to the CLI configuration.

Within a recommendation, and after the first round of a campaign, instrument
type, region, universe, delay, test period, and unit handling remain fixed. An
alternative may change exactly one of neutralization, decay, truncation,
pasteurization, NaN handling, or max trade. It must use the identical expression
as a baseline candidate so the setting effect is identifiable.

When fewer than five comparable hypotheses exist, the system retains an
`insufficient` label and does not claim a setting is historically superior.

### Step 6: Ground the idea in the account catalog

The AI uses narrow read-only tools to retrieve:

- Datasets compatible with the economic idea.
- Fields compatible with instrument type, region, universe, and delay.
- Exact operators available to the connected BRAIN account in `REGULAR`
  scope.

The AI must never invent a field ID or operator. For example, this account
provides `reverse(x)` for sign reversal rather than `negative(x)`.

Field popularity measures such as user count or generated-alpha count are
crowding context, not proof that a field is good or bad.

### Step 7: Build typed expression trees

The planner returns structured `ExpressionNode` objects rather than raw,
untrusted FASTEXPR strings.

Example:

```json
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
```

A `VECTOR` field must first pass through an account-enabled `vec_*` reduction.
Passing a raw vector into a scalar operator is rejected.

Candidates should differ by economic mechanism or measurement—not merely by a
large sweep of nearby lookbacks, decays, or truncations.

### Step 8: Compile and validate deterministically

Trusted Python code verifies:

- Field and operator identifiers.
- Field availability for the exact configuration.
- Operator scope and argument count.
- VECTOR reduction.
- Expression depth and node count.
- Duplicate expressions.
- Candidate and simulation budgets.
- Declared baseline and alternative setting profiles.
- One-factor setting changes and identical-expression controls.
- Structural alignment with the run configuration.
- Account-enabled neutralization choices during online runs.

Only validated trees are compiled into FASTEXPR. Invalid candidates and their
errors are retained rather than silently discarded.

### Step 9: Simulate only with explicit approval

When `--simulate` is present, ACE:

1. Loads or creates an authenticated BRAIN session.
2. Uses Telegram for Persona verification if required.
3. Batches candidates within configured request and concurrency limits.
4. Retrieves headline metrics, BRAIN checks, correlations, and yearly
   statistics.
5. Normalizes the results into a `SimulationOutcome`.

The default policy permits at most eight planner candidates per CLI research
run, three concurrent BRAIN batches, and ten candidates per multi-simulation.
The underlying policy object also limits expression size and total simulation
requests.

### Step 10: Apply deterministic research gates

The current evaluator requires:

| Gate | Default |
|---|---:|
| Minimum Sharpe | 1.25 |
| Minimum fitness | 1.00 |
| Minimum turnover | 0.01 |
| Maximum turnover | 0.70 |
| Maximum self-correlation | 0.70 |
| Maximum production correlation | 0.70 |
| Failed BRAIN checks allowed | None |

The evaluator version and thresholds are persisted with the decision so that a
future user can tell which rules produced it.

Passing these gates does not prove an investment strategy is robust. Human
review must still consider economic plausibility, data availability, leakage,
regimes, yearly stability, drawdown, margin, capacity, and correlation.

### Step 11: Persist the complete lineage

The normalized lineage is:

```text
research_runs
  └── hypotheses
      ├── hypothesis_taxonomy
      ├── research_memory
      └── alpha_candidates
          └── simulations
              ├── simulation_tests
              ├── simulation_yearly_stats
              ├── evaluations
              └── raw archive pointer
```

`agent_events` retains intermediate transitions and failures.

The database stores convenient numeric columns and compact normalized evidence
so results remain filterable. The complete canonical `SimulationOutcome` is
stored once as checksum-verified gzip in a private Storage bucket, with a
permission-restricted local fallback. This preserves auditability without
duplicating the same checks and train/test sections across Postgres rows.

### Step 12: Complete the learning loop

After a meaningful run:

1. Review the hypothesis against its original falsification conditions.
2. Separate observations from interpretations.
3. Record applicable pitfall IDs.
4. Decide whether to stop, replicate, refine the mechanism, seek different
   data, or request human review.
5. Update `docs/POST_ACTION_REVIEW.md`.
6. Promote recurring machine-checkable failures into planner, compiler, or
   evaluator rules.

Rejected results remain valuable because they prevent the AI from repeatedly
proposing the same unsupported hypothesis.

## How the AI navigates research memory

ACE intentionally uses multiple forms of memory because no single retrieval
method answers every question.

| Memory layer | Best used for | Not sufficient for |
|---|---|---|
| Post-action review | Qualitative pitfalls, process lessons, and known failure patterns | Counting evidence or comparing performance |
| Full-text search | Exact concepts, fields, terminology, and known hypothesis wording | Finding differently worded but related ideas |
| Vector similarity | Finding semantically related hypotheses | Measuring alpha return correlation or true crowding |
| Taxonomy filters | Comparing like-for-like domains, mechanisms, catalysts, and configurations | Discovering unclassified conceptual similarity |
| Hypothesis scorecards | Reviewing one hypothesis across candidates and simulations | Ranking an entire research area |
| Area scorecards | Comparing evidence, efficiency, viability, and crowding across areas | Replacing human judgment on a new idea |

Vector search is therefore useful, but it is not a substitute for structured
Postgres data. The intended retrieval design is hybrid:

```text
qualitative lessons
  + keyword retrieval
  + vector similarity
  + taxonomy filters
  + outcome scorecards
  + measured correlations
```

No HNSW vector index is currently created. Exact vector scans preserve full
recall while the research corpus is small. Add an approximate index only after
measuring real corpus size and query latency.

## How research-area viability is interpreted

The area scorecard deliberately avoids saying that the area with the most
alphas is the best.

It reports:

- Raw and smoothed hypothesis acceptance.
- Sample confidence.
- Accepted candidates per 100 simulations.
- Median best Sharpe and fitness.
- Turnover and drawdown.
- Positive-year rate.
- BRAIN-test failure rate.
- Field popularity.
- Self- and production-correlation crowding.

Evidence labels are:

| Evaluated hypotheses | Label | Viability score |
|---:|---|---|
| Fewer than 5 | `insufficient` | Hidden |
| 5–19 | `emerging` | Available, but still uncertain |
| 20 or more | `established` | Supported by a larger sample |

The viability score combines smoothed acceptance, Sharpe, fitness, yearly
stability, and BRAIN-test quality. It is a research prioritization aid, not an
expected-return forecast.

The crowding score uses measured self and production correlation. Semantic
similarity and field popularity are shown separately because conceptual
overlap is not the same as correlated alpha behavior.

## Database and security model

The Supabase schema is split into:

- `sql/01_schema.sql`: run, hypothesis, candidate, simulation, evaluation,
  test, yearly-stat, and event lineage.
- `sql/02_research_memory.sql`: controlled taxonomy, hybrid retrieval,
  vector storage, and hypothesis/area scorecards.
- `sql/03_simulation_settings.sql`: normalized candidate settings,
  evidence-labelled recommendations, and hypothesis-level setting scorecards.
- `sql/04_progress_notifications.sql`: permanent idempotent generation
  counters and successful Telegram-delivery checkpoints.
- `sql/05_progress_counter_fix.sql`: separate simulation-attempt identity
  from unique generated-alpha identity.
- `sql/06_storage_optimization.sql`: compressed private raw archives and
  compact queryable simulation rows.
- `sql/07_native_embeddings.sql`: 384-dimensional Supabase `gte-small`
  research memory.
- `sql/08_campaigns.sql`: campaign records and candidate iteration lineage.

Security rules:

- Row-level security is enabled on every research table.
- `anon` and `authenticated` do not receive research-table access.
- The retrieval function and scorecard views are restricted to
  `service_role`.
- The service-role key stays in the trusted local process.
- The AI receives narrow tool results, never arbitrary SQL access or database
  credentials.
- The AI does not receive BRAIN credentials, cookies, Telegram tokens, or an
  alpha-submission tool.
- `.env` and `.secrets/` must never be committed or copied into prompts,
  reports, or post-action reviews.

## Run states

```text
PROPOSED
  -> GROUNDED
  -> COMPILED
  -> VALIDATED
  -> SIMULATING        only when explicitly requested
  -> EVALUATED
  -> ACCEPTED or REJECTED
```

An unrecoverable error produces `FAILED`. A planning run normally stops at
`VALIDATED`. `NEEDS_REVISION` is available for workflows that require manual
changes before continuing.

## User runbook

### Inspect local catalogs

```bash
.venv/bin/python run_alpha_research.py inspect-catalog
.venv/bin/python run_alpha_research.py search fields "negative news sentiment"
.venv/bin/python run_alpha_research.py search operators "rolling zscore"
```

### Search previous research

```bash
.venv/bin/python run_alpha_research.py memory-search \
  "earnings surprise followed by slow information diffusion"
```

Optional filters:

```bash
.venv/bin/python run_alpha_research.py memory-search \
  "revision momentum" \
  --research-domain estimates \
  --mechanism information_diffusion
```

### Compare research areas

```bash
.venv/bin/python run_alpha_research.py area-scorecards \
  --dimension research_domain
```

Other supported dimensions are `asset_class`, `mechanism`, and `catalyst`.

### Compare simulation settings

```bash
.venv/bin/python run_alpha_research.py settings-scorecards \
  --context-dimension research_domain \
  --context-term earnings \
  --setting-dimension neutralization
```

Setting dimensions include `neutralization`, `decay`, `truncation`,
`pasteurization`, `test_period`, `nan_handling`, and `max_trade`.

### Inspect permanent research progress

```bash
.venv/bin/python run_alpha_research.py progress
```

Force a Telegram update without waiting for the configured cadence:

```bash
.venv/bin/python run_alpha_research.py progress --notify
```

The totals survive process restarts. Supabase records candidate-keyed
simulation attempts and alpha-ID-keyed unique alphas through a trigger; the
JSONL fallback deduplicates the same stable identities. During live research,
Telegram is checked after each
persisted evaluation. The first update is immediate, then delivery occurs
after the configured simulation threshold or time interval. A failed Telegram
request never advances the checkpoint and never fails the research run.

### Retrieve or refresh account catalogs

```bash
.venv/bin/python run_alpha_research.py refresh-operators
.venv/bin/python run_alpha_research.py fetch-fields news18
```

### Run tests

```bash
.venv/bin/python -m unittest discover -s tests -t . -v
```

## AI operating contract

An AI continuing this work must:

1. Read this document, `handoff.md`, `docs/LLM_ALPHA_AUTHORING_GUIDE.md`, and
   `docs/POST_ACTION_REVIEW.md`.
2. Inspect current code and migration state before changing architecture.
3. Read post-action lessons, search research memory, retrieve area scorecards,
   account setting choices, and setting scorecards before proposing a new
   hypothesis.
4. Freeze taxonomy and falsification conditions before simulation results.
5. Use exact catalog-retrieved field and operator IDs.
6. Return typed expression trees and let trusted code compile them.
7. Treat simulation as opt-in and respect all budgets.
8. Store failures and rejections, not only successful outcomes.
9. Distinguish semantic overlap, field popularity, and measured correlation.
10. Never expose or request secrets through planner tools.
11. Never submit an alpha without explicit user authorization and a separate
    human review gate.
12. Update the post-action review after meaningful research or process
    failures.
13. Compare setting alternatives one factor at a time against an
    identical-expression baseline; never infer setting quality from a raw
    candidate count.

## Current implementation status

As of 2026-07-23:

- Authentication, Telegram Persona notification, session reuse, catalog
  retrieval, typed planning, deterministic compilation, BRAIN simulation,
  evaluation, local persistence, and Supabase persistence are implemented.
- The base Supabase migration is applied.
- The taxonomy, research-memory, vector, retrieval, and scorecard migration is
  applied.
- The normalized simulation-setting and setting-scorecard migration is
  applied.
- The durable generation-counter, Telegram-checkpoint, and separated
  attempt/unique-alpha migrations are applied.
- The `vector` extension is installed.
- The private `research-embed` Edge Function is deployed with JWT verification.
- Existing research memory is backfilled with 384-dimensional `gte-small`
  embeddings, and hybrid semantic search is verified.
- Research tables use RLS and service-role-only access.
- Provider-generated placeholder IDs are replaced with code-owned UUIDs before
  persistence, and candidate lineage is relinked to the canonical hypothesis.
- The planner reads post-action lessons, searches prior research, retrieves
  area and setting scorecards, and verifies account setting choices before
  generating a proposal.
- The complete automated test suite passes: 74 tests.
- Two live simulation attempts produced the same alpha `vRveEr7Q`; both
  completed, but the research decision remained `REJECTED`.
- The latest run is normalized in Supabase with 26 checks, 11 yearly records,
  evaluation, taxonomy, and research memory.
- Telegram progress delivery was verified.
- No alpha has been submitted.

Outstanding operational work:

- Configure the trusted local `SUPABASE_URL` and
  `SUPABASE_SERVICE_ROLE_KEY`.
- Run one future, intentionally approved smoke test to verify that
  `SupabaseRepository` writes automatically without the trusted import bridge.

## Important files

| File | Purpose |
|---|---|
| `docs/ACE_RESEARCH_WORKFLOW.md` | This user and AI orientation document |
| `README.md` | Installation, configuration, and command reference |
| `docs/archive/` | Dated handoff notes from earlier development sessions (historical) |
| `docs/LLM_ALPHA_AUTHORING_GUIDE.md` | Strict hypothesis and expression authoring contract |
| `docs/POST_ACTION_REVIEW.md` | Living pitfalls, completed reviews, and action register |
| `docs/TEST_SIMULATION_REPORT.md` | Interpretation of the completed live smoke test |
| `docs/SUPABASE_ALPHA_RESULTS.md` | Database table and query reference |
| `sql/01_schema.sql` | Base normalized research schema |
| `sql/02_research_memory.sql` | Taxonomy, vector memory, retrieval, and scorecards |
| `sql/03_simulation_settings.sql` | Normalized settings, controlled recommendation evidence, and setting scorecards |
| `sql/04_progress_notifications.sql` | Permanent generation counters and notification checkpoints |
| `sql/05_progress_counter_fix.sql` | Separate identities for simulation attempts and unique alpha IDs |
| `sql/06_storage_optimization.sql` | Compressed cold archives and compact hot Postgres rows |
| `sql/07_native_embeddings.sql` | Supabase-native 384-dimensional embedding migration |
| `sql/08_campaigns.sql` | Campaign table and candidate lineage columns |
| `supabase/functions/research-embed/index.ts` | Private built-in `gte-small` inference endpoint |
| `alpha_orchestrator/progress.py` | Telegram cadence, formatting, delivery, and retry behavior |
| `alpha_orchestrator/manager.py` | Planner tools and orchestration state machine |
| `alpha_orchestrator/models.py` | Validated contracts and controlled taxonomy |
| `alpha_orchestrator/catalog.py` | Dataset, field, and operator grounding |
| `alpha_orchestrator/fastexpr.py` | Deterministic expression validation and compilation |
| `alpha_orchestrator/brain.py` | Simulation budgets, BRAIN execution, and evaluation |
| `alpha_orchestrator/repository.py` | Supabase persistence and local JSONL fallback |
| `alpha_orchestrator/research_memory.py` | Canonical memory content and embeddings |
| `alpha_orchestrator/cli.py` | The single command-line entry point (`run_alpha_research.py`) |
| `alpha_orchestrator/doctor.py` | Offline readiness check behind the `doctor` command |
| `research_runs/` | Local reports and append-only fallback events |

Every terminal research or campaign command writes a JSON report whether it
completes or fails. Failure reports retain the last known state and identify
`failure_phase`, `error_type`, and `partial`; `report_generated_at` records when
the terminal snapshot was atomically written. Planning failures therefore
remain auditable even when no proposal was produced, while compilation or
simulation failures retain all work completed before the exception.
Campaign reports also expose top-level `current_iteration`, the last round
whose planning was attempted. This can be greater than
`campaign.rounds_completed` when a round is skipped or fails.

## How to interpret the output

A completed run should answer:

- What economic hypothesis was tested?
- How was it classified before results?
- What prior work was closest, and what was genuinely new?
- Which exact datasets, fields, operators, and settings were used?
- Did deterministic validation pass?
- Was a BRAIN simulation actually requested?
- Which metrics and checks passed or failed?
- Was the candidate accepted or rejected by the stored evaluator version?
- Is the result stable, implementable, and sufficiently distinct?
- What should future research learn from it?

If any of these questions cannot be answered from the stored report and
database lineage, the run is incomplete as a research record.
