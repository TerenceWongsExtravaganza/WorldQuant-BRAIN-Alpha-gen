> Archived handoff, kept for history. Since then the SQL files moved to `sql/`
> (numbered in apply order), tests moved to `tests/`, and the helper scripts are
> also available as `run_alpha_research.py` commands. Start from `README.md`.

# Handoff: apply campaign persistence to Supabase

Last updated: 2026-07-24  
Workspace: `E:\WorldQuant-BRAIN-Alpha-gen`

## Objective

Apply and verify the existing campaign-persistence migration against the
Supabase project configured by this workspace. This is a database deployment
task; the application implementation is already present locally.

## Deployment result

Completed successfully on 2026-07-24 against the configured Supabase project.

- The complete `supabase_campaigns.sql` transaction succeeded.
- `public.research_campaigns` exists.
- Both campaign columns exist on `public.research_runs`.
- All four lineage/variation columns exist on `public.alpha_candidates`.
- RLS is enabled on `public.research_campaigns`.
- `service_role` has select, insert, update, and delete privileges.
- Select access remains revoked from `anon` and `authenticated`.
- A service-role Data API select succeeded and returned zero rows.
- Security Advisor reports zero errors. Its one warning concerns the unrelated
  pre-existing `public.Alphas` RLS policy, not this migration.
- Performance Advisor reports zero errors and zero warnings.

## Current blocker

Resolved by the deployment above. The original failure was:

Running `campaign` or `campaign-discover` fails before planning begins:

```text
Research run failed: {
  'message': "Could not find the table 'public.research_campaigns'
              in the schema cache",
  'code': 'PGRST205'
}
```

`PGRST205` means the Data API cannot resolve the requested table. In this
project, `public.research_runs` is visible but
`public.research_campaigns` has not been deployed.

## Source of truth

Apply the complete migration:

`E:\WorldQuant-BRAIN-Alpha-gen\supabase_campaigns.sql`

The migration is idempotent. It:

- creates `public.research_campaigns`;
- adds campaign and iteration columns to `public.research_runs`;
- adds lineage and variation columns to `public.alpha_candidates`;
- adds foreign keys, checks, and indexes;
- enables RLS on `public.research_campaigns`;
- revokes access from `anon` and `authenticated`;
- grants campaign-table access only to `service_role`;
- sends `NOTIFY pgrst, 'reload schema'`.

Do not paste only the `create table` statement. The application also writes the
new columns on research runs and alpha candidates.

## Available access

The local `.env` contains:

- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`

Do not print, copy into the handoff, commit, or otherwise expose either value.
The service-role key can use the Data API but cannot execute arbitrary DDL.
No Supabase CLI or direct database password was available in the originating
instance.

Use one of these authorized deployment surfaces:

1. Supabase Dashboard SQL Editor for the project identified by `SUPABASE_URL`.
2. A connected Supabase MCP `execute_sql` tool, if available.
3. A direct PostgreSQL connection supplied securely by the user.

## Deployment steps

1. Confirm the destination project matches the project reference in
   `SUPABASE_URL`. Do not display the key.
2. Open and review the complete `supabase_campaigns.sql` file.
3. Execute the complete file as one migration.
4. Confirm the transaction succeeds without ignored statements.
5. If PostgREST still reports stale schema metadata, execute:

   ```sql
   notify pgrst, 'reload schema';
   ```

6. Run the verification queries below.
7. Perform a read-only Data API check using the configured service-role client.
8. Run Supabase database/security advisors if that capability is available and
   address any finding caused by this migration.
9. Report the exact verification results. Do not run paid BRAIN simulations
   solely to test database deployment.

## SQL verification

```sql
select to_regclass('public.research_campaigns') as campaign_table;

select column_name
from information_schema.columns
where table_schema = 'public'
  and table_name = 'research_runs'
  and column_name in ('campaign_id', 'iteration_number')
order by column_name;

select column_name
from information_schema.columns
where table_schema = 'public'
  and table_name = 'alpha_candidates'
  and column_name in (
    'parent_candidate_id',
    'iteration_number',
    'variation_type',
    'variation_rationale'
  )
order by column_name;

select
  relrowsecurity as rls_enabled
from pg_class
where oid = 'public.research_campaigns'::regclass;

select
  has_table_privilege(
    'service_role',
    'public.research_campaigns',
    'select,insert,update,delete'
  ) as service_role_has_campaign_access;
```

Expected results:

- `campaign_table` is `research_campaigns`;
- both expected `research_runs` columns are returned;
- all four expected `alpha_candidates` columns are returned;
- `rls_enabled` is `true`;
- `service_role_has_campaign_access` is `true`.

## Data API verification

Using the configured application environment, issue a read-only request
equivalent to:

```python
repository.client.table("research_campaigns").select("id").limit(1).execute()
```

Success with either zero or one returned row is valid. The important condition
is that it no longer raises `PGRST205`.

## Local application state

The relevant application code is already implemented:

- `alpha_orchestrator/manager.py` contains `run_campaign()` and
  `discover_campaign()`.
- `alpha_orchestrator/cli.py` exposes `campaign` and `campaign-discover`.
- `alpha_orchestrator/repository.py` persists campaigns and translates a
  missing-table `PGRST205` into an actionable
  `CampaignSchemaMissingError`.
- `test_supabase_repository.py` covers campaign persistence and the missing
  schema diagnostic.

The Supabase repository suite currently passes:

```text
Ran 10 tests
OK
```

The worktree contains other user and implementation changes. Do not reset,
discard, or overwrite unrelated files.

## Completion criteria

This handoff is complete only when:

- the migration has succeeded on the intended Supabase project;
- every SQL verification result matches the expectations above;
- a service-role Data API select against `research_campaigns` succeeds;
- no new database/security advisor finding remains from the migration;
- no credential or secret is included in logs, commits, or reports;
- the user is told that `campaign-discover --simulate` can be retried.
