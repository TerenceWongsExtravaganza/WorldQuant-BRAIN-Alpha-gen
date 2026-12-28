# Campaigns written outside the program

A campaign has two planners. Choose one per run with `--planner`, or set a
default with `ALPHA_PLANNER` in `.env`:

| Planner | Who writes the hypotheses and improvements | Needs a model key |
|---|---|---|
| `auto` (default) | The model configured in `.env`, for example DeepSeek | Yes |
| `handoff` | Claude in the project chat, or you, as JSON files | No |

Compilation, simulation, the acceptance gates, stop rules and stored results
are the same, so the two can be compared. Each run records who wrote it.

## The loop

1. Write `round-1.json` and check it. This does not sign in to BRAIN:

       python run_alpha_research.py campaign --round round-1.json

2. Run it. The program checks it again before signing in, simulates it, writes
   `round-2-brief.md` in `research_runs/campaigns/<id>/`, and stops:

       python run_alpha_research.py campaign --round round-1.json --simulate

3. Read the brief, write `round-2.json` in the same folder, and continue:

       python run_alpha_research.py campaign --resume <id> --simulate

It ends on the same rules as the automatic mode: an accepted alpha plus its
confirmation round, stalled rounds, or the round or simulation limit. Those
limits are set when the campaign starts, and resuming does not change them.
Nothing is ever submitted.

`--resume <id> --planner auto` lets the built-in model write the next rounds
of the same campaign, and `--planner handoff` switches back.

## Round file

```json
{
  "author": "claude-opus-5-6",
  "hypothesis": {
    "title": "...",
    "economic_rationale": "...",
    "expected_direction": "positive",
    "research_domains": ["news_sentiment"],
    "mechanisms": ["information_diffusion"],
    "catalysts": ["news_event"],
    "data_concepts": ["news sentiment"],
    "horizon_days": 20,
    "expected_turnover": "medium",
    "falsification_conditions": ["..."],
    "novelty_statement": "..."
  },
  "settings": {"neutralization": "SUBINDUSTRY", "decay": 5, "rationale": "..."},
  "alternatives": [{"neutralization": "MARKET"}],
  "candidates": [
    {"name": "Base", "expression": "rank(ts_mean(some_field, 20))", "rationale": "..."},
    {"name": "Base, market neutral", "expression": "rank(ts_mean(some_field, 20))",
     "rationale": "...", "settings": {"neutralization": "MARKET"}}
  ]
}
```

- `hypothesis` is required in round 1 and fixed afterwards; leave it out of
  later rounds. The allowed labels are in LLM_ALPHA_AUTHORING_GUIDE.md.
- `settings` holds only what differs from the command line in round 1, or
  from the first round's settings later. Region, universe and delay cannot
  change after round 1.
- `alternatives` lists up to two settings profiles, each changing one setting.
  A candidate using one must repeat the expression of a baseline candidate.
- Later candidates can add `parent` (name or ID of the candidate they build
  on), `variation_type` and `variation_rationale`.
- Unknown keys, fields missing from the local cache, invalid expressions and
  expressions already tested stop the round before anything is spent. Use
  `fetch-fields <dataset>` to add a dataset to the cache.

A written round runs exactly as written. The automatic sign flip, turnover
smoothing and spare candidate belong to `auto` only; the brief gives the same
advice in words.

`execute <file>` accepts this format too, for a single run with no rounds.

## Interrupted rounds

If a run stops partway (lost login, PC turned off), `--resume` runs that round
again. The program cannot tell how many of its simulations BRAIN had already
started, so it counts the whole round against the simulation limit.
