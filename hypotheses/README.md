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

`batch-4/` holds four more ideas, 24 tests, within the same limits. Not
simulated yet.
