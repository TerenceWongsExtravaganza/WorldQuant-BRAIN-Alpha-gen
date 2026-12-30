# Command reference

Every step of the workflow runs through one entry point,
`python run_alpha_research.py <command>`. `README.md` lists the commands in
workflow order; this page has the full detail for each one.

## Catalog utilities

### Generate an LLM operator reference

Fetch the operators enabled for your BRAIN account and render their API
signatures, scopes, descriptions, access levels, and intended use as Markdown:

    python run_alpha_research.py refresh-operators

ACE will read the usual BRAIN credential environment variables or prompt for
credentials locally. The default output is `brain_operators_reference.md`.
`python run_alpha_research.py operators --output docs/OPERATORS.md` then
rewrites the [table of operator inputs and outputs](OPERATORS.md), which the
compiler enforces before sending anything to BRAIN.
Choose another path with:

    python run_alpha_research.py refresh-operators --output docs/operators.md


### Cache dataset fields as Markdown

Fetch and document every field returned for a dataset and a specific BRAIN
configuration:

    python run_alpha_research.py fetch-fields news18

The default configuration is `EQUITY / USA / TOP3000 / Delay 1`. Customize it
when needed:

    python run_alpha_research.py fetch-fields analyst4 \
        --region GLB \
        --universe MINVOL1M \
        --delay 1

Before contacting BRAIN, the helper checks its local index and the `fields`
folder. Cached files are organized as:

    Fields/<category>/<dataset-name>--<dataset-id>/<configuration>.md

Each Markdown file contains the dataset description and metrics plus individual
field descriptions, types, region, universe, delay, user count, generated-alpha
count, coverage, and value score whenever BRAIN provides them.

Refresh changing descriptions and metrics explicitly:

    python run_alpha_research.py fetch-fields news18 --force


## Inspect and search catalogs

    python run_alpha_research.py inspect-catalog

    python run_alpha_research.py search fields "negative news sentiment"

    python run_alpha_research.py search operators "rolling zscore"
    python run_alpha_research.py operators

## Plan without contacting BRAIN

This uses the manager LLM and only cached BRAIN catalogs:

    python run_alpha_research.py research \
        "Test whether unusually negative company news overreacts and reverses" \
        --offline

The report is written beneath `research_runs/<run-id>/report.json`. A planning
run compiles and validates candidates but does not simulate or submit them.
Reports are written for both successful and failed terminal states. A failure
report contains the exception type, failure phase, run error, planner
diagnostics, and any proposal, compiled candidates, simulations, or evaluations
completed before the failure. Supplying `--output PATH` uses that path for
either outcome. Report writes are atomic.

## Let the LLM originate the research statement

No research idea is required:

    python run_alpha_research.py discover --offline

The planner reviews the post-action lessons, research-area scorecards, prior
research, crowding evidence, simulation-setting evidence, and the available
catalog. It then chooses one economically plausible, falsifiable research
statement and builds grounded candidates. The generated hypothesis title is
stored as the run's research idea. Omit `--offline` to allow live catalog
expansion, or add `--simulate` to explicitly authorize BRAIN simulation:

    python run_alpha_research.py discover --simulate --max-candidates 8

Autonomous discovery does not submit alphas and does not run continuously; each
command creates exactly one bounded research proposal.

Planning is protected by separate exploration, finalization, and wall-clock
budgets. The application preloads lessons, account settings, area scorecards,
and semantic prior-research results before the model starts. Repeated tool
requests are cached, and dataset, field, vector-memory, setting-scorecard, and
operator lookups have configurable quotas. The defaults allow 16 exploration
turns, two tool-free finalization attempts, and 15 minutes total. Configure
these with the `ALPHA_AGENT_*` planner variables in `.env.example`. Successful
run reports include `planning_diagnostics`, and the same summary is persisted
as a `planner.completed` run event.

## Iteratively improve one hypothesis

The campaign command keeps the economic thesis, direction, taxonomy, horizon,
and falsification conditions fixed while generating new implementation
families from measured results:

```powershell
python run_alpha_research.py campaign `
    "Test whether unusually negative company news overreacts and reverses" `
    --simulate `
    --batch-size 8 `
    --max-rounds 5 `
    --max-total-simulations 40 `
    --stop-after-stalled-rounds 2
```

To let the planner discover the root hypothesis before starting the same
iterative workflow, omit the idea and use:

```powershell
python run_alpha_research.py campaign-discover `
    --simulate `
    --batch-size 8 `
    --max-rounds 5 `
    --max-total-simulations 40 `
    --stop-after-stalled-rounds 2
```

The discovered hypothesis title becomes the campaign idea and is persisted in
the campaign report. Later rounds keep that thesis fixed while learning from
the measured outcomes exactly as an idea-driven campaign does.

Each later candidate records its iteration, variation type, rationale, and
parent candidate. Previously compiled expression hashes are rejected across
the campaign.

Later rounds are planned in refinement mode. The planner skips hypothesis
discovery (no scorecard, prior-research, or settings-bundle lookups) and gets:

- an exploit/explore split: `ALPHA_CAMPAIGN_REFINEMENT_SHARE` (default `0.6`)
  of the batch refines the two best candidates, the rest explores new
  measurements of the same thesis;
- a ranked table of every simulated candidate with FASTEXPR, Sharpe, fitness,
  turnover, correlations, failed BRAIN checks, yearly Sharpe, and a rule-based
  diagnosis that names the usual fix;
- the datasets, fields, and operators that already compiled, so it does not
  search for them again.

The table also shows each candidate's risk-neutralized Sharpe and number of
holdings, so the planner can tell when a result is mostly common risk-factor
exposure or when thin data coverage is concentrating the weights. If the best
result descends from a sign flip, the prompt carries a direction warning: the
thesis as written is contradicted, and later candidates keep the empirically
positive sign.

Each round plans one spare candidate beyond the batch. It is simulated only
when an earlier candidate fails to compile or repeats a tested expression, so
those failures no longer leave a simulation slot empty.

Two fixes are applied deterministically before the round runs. If a candidate
produces Sharpe at or below `ALPHA_CAMPAIGN_SIGN_FLIP_SHARPE` (default
`-0.5`), the next round tests `reverse(<parent expression>)` with the
parent's settings unchanged; a previously reversed expression is unwrapped
instead of double-negated. When the batch has at least three slots, the best
candidate with turnover above the gate is retested as
`ts_decay_linear(<parent expression>, 5)` (then 10).

The loop stops when an accepted candidate has completed the configured
confirmation rounds, improvement stalls, or a round/simulation budget is
exhausted. One additional controlled confirmation round is the default; set
`--confirmation-rounds 0` to stop on the first accepted round.

If a campaign round exhausts its planning budget, the campaign retries that
round once with half the candidate batch and reuses the captured evidence. If
the retry also fails, only that round is skipped; completed rounds and their
simulations remain intact. The campaign report records each skipped planning
round under `planning_failures`, and terminal/Telegram progress identifies the
recovery or skip.

The complete campaign report is written beneath
`research_runs/campaigns/<campaign-id>/campaign.json`. Campaigns still never
submit alphas automatically. Failed campaigns write the same file with status
`FAILED`, failure metadata, completed rounds, and any partial failing round.
The top-level `current_iteration` records the most recent attempted round;
`campaign.rounds_completed` separately records the latest completed round.

### Write the rounds yourself instead of using the model

`--planner handoff` runs the same campaign from written round files, with no
model key, and pauses between rounds for the next one:

```powershell
python run_alpha_research.py campaign --round round-1.json             # check only
python run_alpha_research.py campaign --round round-1.json --simulate  # run it
python run_alpha_research.py campaign --resume <campaign-id> --simulate
```

`--resume` also continues a campaign that was interrupted, in either mode.
See [HANDOFF.md](HANDOFF.md) for the file format and rules.

## High-volume mode

`volume` skips the LLM planner. It expands expression templates (slots `{x}`
field, `{d}` window, `{g}` group) across every numeric field cached for the
chosen region, universe and delay, compiles each locally, and keeps all
`ALPHA_MAX_CONCURRENT_SIMULATIONS` slots busy with batches of 10.

```bash
# How many expressions would run (no BRAIN sign-in)
python run_alpha_research.py volume --max-simulations 2000 --dry-run

# Run, capped at 2,000 simulations including retries
python run_alpha_research.py volume --region USA --max-simulations 2000

# Your own templates, extra neutralizations, specific datasets
python run_alpha_research.py volume --max-simulations 500 \
  --templates my_templates.json --neutralizations INDUSTRY SUBINDUSTRY \
  --datasets analyst_earnings_ibes news18
```

- A template file can also name its fields, to scale one idea instead of
  mixing fields at random: `{"templates": [...], "slots": {...}}`. See
  `templates/ideas/`. With named fields, `--max-fields`, `--datasets` and
  `--underutilized-only` do not apply.
- Results stream to `research_runs/volume/<region>_<universe>_d<delay>/results.jsonl`;
  alphas that pass every gate (correlation included) go to `passing.jsonl`, and
  `summary.json` lists the top 20 near misses and the most-failed checks.
- Rerun the same command (same `--output-dir`) to resume: nothing is
  simulated twice, and `--max-simulations` is the total across runs.
- Two engines: the simulation engine keeps every slot busy (the next wave
  is sent while the previous wave's results are read), and a separate
  correlation engine checks self and production correlation in the
  background, one alpha at a time, only for alphas that pass Sharpe,
  fitness, turnover and every BRAIN check. Decisions go to
  `correlations.jsonl`; passes also go to `passing.jsonl`. An alpha BRAIN
  does not answer for (outage, rate limit) stays queued.
- `--underutilized-only` uses only fields BRAIN tags underutilized. BRAIN
  announced on 9 Dec 2026 that simulations using only those fields (plus
  groupings such as industry) do not count toward the daily limit. Add
  `--refresh-fields` the first time so the cached fields carry the tag.
- To stop without losing simulations in flight, create an empty file named
  `STOP` in the output folder. Delete it before resuming.
- A new output folder skips alphas already simulated by other runs saved
  beside it for the same region, universe and delay.
- `templates/news_rework.json` mixes a pair of news fields with a field from
  another dataset (`{z}`, taken from `--partner-datasets`), and compares stocks
  within liquidity groups. `--partners` sets how many `{y}` fields each `{x}`
  is paired with.
- `templates/two_field.json` is a ready-made, mostly two-field set for
  `--templates`.
- Artefact guards: before a correlation check, an alpha is rejected if it
  holds fewer than 20 stocks on average, makes over half its profit in its 10
  best days, or trades on under half of the days since its first trade (or
  under 252 days in all). Currency codes, dates and
  forecast/actual flags are never used as fields.
- `--no-correlation-checks` simulates without asking BRAIN for correlations, so
  other checks don't wait behind them. Run `--recheck-correlations` later.
- `--recheck-correlations` runs only the correlation engine over the queue
  (no simulations), e.g. after an outage.
- Power Pool: alphas that fit BRAIN's Power Pool rules go to
  `power_pool.jsonl`, separate from `passing.jsonl`, when a run ends. The bar
  is Sharpe 1.0, at most 8 operators and 3 fields, turnover 1% to 70%, and no
  failed check other than Fitness, IS ladder, 2-year Sharpe, concentrated
  weight or correlation, which are listed as warnings. These are candidates
  only: check Power Pool correlation (below 0.5), the active theme and, where
  `to_check` lists `PNL_ARTEFACT`, the PnL on BRAIN first.
- `--screen-power-pool` rebuilds that file from saved results, with no
  sign-in and no simulations. Pass the run's `--output-dir`.
- Follow-ups: outside CHN, an alpha with Sharpe at or below -1.0 is retried
  with its sign flipped (in CHN, which is cost-dominated, flips are skipped
  and only windows of 60+ days are used). A near miss, Sharpe within 90% of
  the bar but failing fitness or turnover, is retried smoothed with
  `ts_decay_linear(..., 5)` and `(..., 15)`. In USA, EUR, GLB and ASI it is also
  retried under `CROWDING` neutralization; `--no-crowding-retest` turns that
  off. Resuming an older run adds these retests for its earlier near misses,
  within `--max-simulations`.
- Identifier-like fields (names, URLs, tickers) are skipped.
- Nothing is ever submitted.

## Plan with live catalog expansion

Omit `--offline`. ACE reuses the saved session and sends a Persona link through
Telegram only if authentication has expired:

    python run_alpha_research.py research \
        "Test whether changes in analyst expectations predict medium-term returns"

## Simulate explicitly

Simulation is opt-in:

    python run_alpha_research.py research \
        "Test whether unusually negative company news overreacts and reverses" \
        --simulate \
        --max-candidates 8

The default policy permits at most eight candidates, three concurrent BRAIN
batches, and ten alphas per multi-simulation. Results are evaluated against
deterministic Sharpe, fitness, turnover, BRAIN-test, self-correlation, and
production-correlation gates. Accepted means "passed research gates"; the
orchestrator intentionally has no submission tool. Submission remains a human
decision.

Set `ALPHA_MAX_CONCURRENT_SIMULATIONS` in `.env` to control concurrent BRAIN
batches. The accepted range is `1..8`; the default is `3`:

```env
ALPHA_MAX_CONCURRENT_SIMULATIONS=5
```

## Execute a reviewed proposal

You may inspect or edit a saved `ResearchProposal` JSON and execute it without
another LLM call:

    python run_alpha_research.py execute proposal.json

Add `--simulate` only after reviewing its hypothesis, fields, and expressions.

## Run the deterministic smoke test

The smoke test uses one retrieved RavenPack VECTOR field and only operators
available to the connected BRAIN account:

    python run_alpha_research.py smoke-test

It compiles and simulates:

    rank(reverse(ts_zscore(vec_avg(nws18_qep), 20)))

The full result is saved to
`research_runs/test_simulation_result.json`. When `SUPABASE_URL` and
`SUPABASE_SERVICE_ROLE_KEY` are configured, future runs use the normalized
Supabase schema and native embedding function; otherwise the orchestrator retains
an append-only local JSONL audit trail.

See `docs/LLM_ALPHA_AUTHORING_GUIDE.md` for the exact hypothesis, retrieval,
typed-expression, validation, evaluation, and storage contract an LLM must
follow. The completed sample and its rejected metrics are documented in
`docs/TEST_SIMULATION_REPORT.md`. Recurring lessons and the post-run review
template live in `docs/POST_ACTION_REVIEW.md`.
