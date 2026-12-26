# WorldQuant BRAIN alpha generator

A hypothesis-first research loop for WorldQuant BRAIN. An LLM proposes a
falsifiable idea and typed alpha expressions; deterministic Python grounds
them in the fields and operators your account really has, validates them,
optionally simulates them on BRAIN, scores the results against fixed gates,
and stores everything so the next idea learns from it.

It never submits an alpha. "Accepted" means "passed the research gates";
submission stays a human decision.

```text
idea or discover ─► hypothesis ─► ground in catalog ─► typed expressions ─► validate
        ▲                                                                       │
        │                                                     --simulate only   ▼
   memory, scorecards, lessons ◄── persist ◄── evaluate gates ◄── BRAIN simulation
```

Everything runs through one command:

    python run_alpha_research.py <command>

## Quick start

1. Install and configure

       python -m venv .venv && source .venv/bin/activate
       pip install -r requirements.txt
       cp .env.example .env        # then fill in your own values

   The minimum is a planner model key (`ALPHA_AGENT_API_KEY` or
   `OPENAI_API_KEY`). BRAIN credentials, Telegram, and Supabase are optional;
   see `docs/CONFIGURATION.md`.

2. Check what you can run

       python run_alpha_research.py doctor

   This makes no network calls and never prints secret values. It lists each
   setting as present or missing, then which stages are ready.

3. Refresh the catalogs (once, and whenever your BRAIN access changes)

       python run_alpha_research.py refresh-operators
       python run_alpha_research.py fetch-fields news18

   The first BRAIN call signs in, sends any Persona link to Telegram when it
   is configured, and reuses the saved session after that.

## The workflow

| Step | Command | Touches BRAIN? |
|---|---|---|
| 1. Plan and review | `research "<idea>" --offline` or `discover --offline` | No |
| 2. Simulate a reviewed idea | `research "<idea>" --simulate --max-candidates 8` | Yes |
| 3. Improve one hypothesis over rounds | `campaign "<idea>" --simulate --max-total-simulations 40` | Yes |
| 3b. Let the LLM choose the thesis, then improve it | `campaign-discover --simulate` | Yes |
| 3c. Improve a hypothesis written outside the program (by Claude in a chat, or by you) | `campaign --round round-1.json --simulate`, then `campaign --resume <id> --simulate` | Yes |
| 4. Re-run an edited proposal with no LLM call | `execute proposal.json [--simulate]` | Optional |
| 5. Learn from history | `memory-search`, `area-scorecards`, `settings-scorecards`, `progress` | No (Supabase) |

To research another market, pass it explicitly, for example
`campaign-discover --simulate --region CHN --universe TOP2000U`. Anything you
pass (`--instrument-type`, `--region`, `--universe`, `--delay`) is locked and
the planner cannot change it; anything you leave out it may choose. Run
`regions` to see the valid combinations. The field cache ships with USA only,
so for other regions plan without `--offline` so fields can be fetched.

Simulation is always opt-in with `--simulate`. Every run writes a JSON report
to `research_runs/<run-id>/report.json` (campaigns go to
`research_runs/campaigns/<id>/campaign.json`), including failed runs, so a
plan can be reviewed or edited before you spend simulations on it.

A candidate is accepted only when it clears all of these gates:

| Gate | Default |
|---|---|
| Sharpe | at least 1.25 |
| Fitness | at least 1.0 |
| Turnover | between 0.01 and 0.70 |
| Self and production correlation | at most 0.70 |
| BRAIN checks | none failed |

Campaigns keep the thesis fixed and improve the implementation. From round
two, about 60% of each batch refines the two best candidates so far and the
rest explores new measurements. The planner sees a ranked results table with a
rule-based diagnosis for every candidate (for example "turnover too high:
smooth with ts_decay_linear"), and reuses the fields already grounded instead
of searching the catalog again. Two fixes are applied automatically: a
candidate with Sharpe at or below -0.5 is retested as `reverse(<expression>)`,
and the best candidate with turnover above 0.70 is retested wrapped in
`ts_decay_linear`. The loop stops after a confirmed accepted round, two
stalled rounds, or the round or simulation budget.

## Utility commands

| Command | Does |
|---|---|
| `doctor` | Offline readiness check |
| `regions` | Lists the instrument types, regions, delays and universes your account can simulate |
| `refresh-operators` | Writes your account's operators to `brain_operators_reference.md` |
| `fetch-fields <dataset>` | Caches a dataset's fields under `Fields/` |
| `inspect-catalog`, `search {datasets,fields,operators} "<text>"` | Browse the local catalog |
| `telegram check`, `telegram send "<text>"` | Test the Telegram bot |
| `smoke-test` | Simulates one fixed alpha end to end to prove the pipeline works |
| `embeddings-backfill` | Fills missing research-memory embeddings in Supabase |

`python run_alpha_research.py <command> --help` shows every option.

## Repository map

| Path | What it is |
|---|---|
| `run_alpha_research.py` | The single entry point |
| `alpha_orchestrator/` | Planner, catalog grounding, compiler, BRAIN runner, evaluator, storage |
| `ace_lib.py`, `helpful_functions.py` | BRAIN API client, session reuse, Persona and Telegram sign-in |
| `dataset_fields.py`, `generate_operator_reference.py`, `telegram_bot.py`, `run_test_simulation.py` | Helpers behind the utility commands (still runnable on their own) |
| `brain_operators_reference.md`, `Fields/` | Cached catalogs the planner reads |
| `sql/` | Supabase migrations, applied in number order (see `sql/README.md`) |
| `supabase/functions/research-embed/` | Private embedding Edge Function |
| `docs/` | Detailed guides (below) |
| `tests/` | Unit tests |
| `how_to_use.ipynb` | Original ACE notebook for manual, one-off simulations |

## Documentation

| Read | When |
|---|---|
| `docs/ACE_RESEARCH_WORKFLOW.md` | How the whole system works, for people and AI agents |
| `docs/COMMANDS.md` | Full detail for every command |
| `docs/HANDOFF.md` | Writing campaign rounds without the built-in model |
| `docs/CONFIGURATION.md` | Every `.env` setting: model provider, Telegram, sessions, progress, storage |
| `sql/README.md` | Setting up Supabase |
| `docs/LLM_ALPHA_AUTHORING_GUIDE.md` | The contract the planner must follow |
| `docs/POST_ACTION_REVIEW.md` | Lessons the planner reads before every proposal |
| `docs/SUPABASE_ALPHA_RESULTS.md` | Tables and useful queries |
| `docs/TEST_SIMULATION_REPORT.md` | The first live smoke-test result |
| `docs/archive/` | Dated handoff notes from earlier sessions |

## Tests

    python -m unittest discover -s tests -t .

## Safety rules

- Never commit or paste `.env`, `.secrets/`, BRAIN session files, Telegram
  tokens, or the Supabase service-role key.
- The planner gets read-only catalog and memory tools only: no credentials,
  raw HTTP, SQL, or submission.
- Do not add automatic submission without a human review gate.
