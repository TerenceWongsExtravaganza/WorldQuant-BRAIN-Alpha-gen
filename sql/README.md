# Supabase migrations

Supabase is optional. Without it every run is still saved locally under
`research_runs/`, but cross-run research memory, scorecards, and permanent
progress counters need it.

## Apply in order

Run each file once, in number order, in the Supabase SQL Editor (or any
trusted Postgres connection). Every file is idempotent, so re-running one is
safe.

| File | Adds |
|---|---|
| `01_schema.sql` | Runs, hypotheses, candidates, simulations, BRAIN checks, yearly stats, evaluations, events |
| `02_research_memory.sql` | Controlled taxonomy, full-text and vector research memory, hypothesis and area scorecards |
| `03_simulation_settings.sql` | Normalized candidate settings and setting scorecards |
| `04_progress_notifications.sql` | Permanent simulation and alpha counters, Telegram checkpoints |
| `05_progress_counter_fix.sql` | Separates simulation attempts from unique alpha IDs |
| `06_storage_optimization.sql` | Compressed raw-result archive pointers, compact simulation rows |
| `07_native_embeddings.sql` | 384-dimension `gte-small` embeddings for research memory |
| `08_campaigns.sql` | Campaign table plus lineage columns used by `campaign` and `campaign-discover` |

After `07_native_embeddings.sql`, deploy the private Edge Function in
`supabase/functions/research-embed` with JWT verification, then backfill:

    python run_alpha_research.py embeddings-backfill

Then set these in the trusted local `.env` only:

    SUPABASE_URL=https://PROJECT_REF.supabase.co
    SUPABASE_SERVICE_ROLE_KEY=...

Never give the service-role key to an LLM, browser, Telegram message, or
committed file. `python run_alpha_research.py doctor` confirms it is picked
up without printing it.

## Security model

Row-level security is on for every table, `anon` and `authenticated` get no
access, and only `service_role` can read the scorecard views or call
`search_research_memory(...)`.

## Troubleshooting

`PGRST205 ... public.research_campaigns` when starting a campaign means
`08_campaigns.sql` has not been applied to that project. Run the whole file
(not only its `create table`), and if PostgREST still has stale metadata run:

```sql
notify pgrst, 'reload schema';
```

Quick verification:

```sql
select to_regclass('public.research_campaigns') as campaign_table;

select relrowsecurity as rls_enabled
from pg_class
where oid = 'public.research_campaigns'::regclass;
```

See `docs/SUPABASE_ALPHA_RESULTS.md` for what each table holds and useful
queries.
