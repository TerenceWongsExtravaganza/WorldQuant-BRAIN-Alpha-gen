-- WorldQuant BRAIN alpha-research base storage.
--
-- Run this migration with the Supabase SQL editor or an authenticated
-- Supabase migration tool. The local orchestrator uses a service-role key.
-- No anon/authenticated policies are intentionally created.
-- Apply supabase_research_memory.sql immediately after this base migration.

begin;

create extension if not exists pgcrypto;

create table if not exists public.research_runs (
    id uuid primary key default gen_random_uuid(),
    idea text not null check (length(btrim(idea)) > 0),
    status text not null check (
        status in (
            'PROPOSED',
            'GROUNDED',
            'COMPILED',
            'VALIDATED',
            'SIMULATING',
            'EVALUATED',
            'ACCEPTED',
            'REJECTED',
            'NEEDS_REVISION',
            'FAILED'
        )
    ),
    model text,
    hypothesis_id uuid,
    error text,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

create table if not exists public.hypotheses (
    id uuid primary key default gen_random_uuid(),
    run_id uuid not null references public.research_runs(id) on delete cascade,
    title text not null check (length(btrim(title)) > 0),
    payload jsonb not null,
    created_at timestamptz not null default now()
);

create table if not exists public.alpha_candidates (
    id uuid primary key default gen_random_uuid(),
    run_id uuid not null references public.research_runs(id) on delete cascade,
    hypothesis_id uuid not null references public.hypotheses(id) on delete cascade,
    expression_hash text not null check (length(expression_hash) = 64),
    fastexpr text not null check (length(btrim(fastexpr)) > 0),
    payload jsonb not null,
    created_at timestamptz not null default now(),
    unique (run_id, expression_hash)
);

create table if not exists public.simulations (
    id bigint generated always as identity primary key,
    run_id uuid not null references public.research_runs(id) on delete cascade,
    candidate_id uuid not null references public.alpha_candidates(id) on delete cascade,
    alpha_id text,
    success boolean not null,
    sharpe double precision,
    fitness double precision,
    turnover double precision,
    returns double precision,
    drawdown double precision,
    margin double precision,
    metrics jsonb not null default '{}'::jsonb,
    tests jsonb not null default '[]'::jsonb,
    train jsonb not null default '{}'::jsonb,
    test jsonb not null default '{}'::jsonb,
    raw_result jsonb not null default '{}'::jsonb,
    created_at timestamptz not null default now()
);

-- Upgrade projects that already applied the earlier JSON-only schema.
alter table public.simulations
    add column if not exists sharpe double precision,
    add column if not exists fitness double precision,
    add column if not exists turnover double precision,
    add column if not exists returns double precision,
    add column if not exists drawdown double precision,
    add column if not exists margin double precision;

create table if not exists public.simulation_tests (
    id bigint generated always as identity primary key,
    simulation_id bigint not null references public.simulations(id) on delete cascade,
    name text not null,
    result text,
    value jsonb,
    test_limit jsonb,
    payload jsonb not null,
    created_at timestamptz not null default now()
);

create table if not exists public.simulation_yearly_stats (
    id bigint generated always as identity primary key,
    simulation_id bigint not null references public.simulations(id) on delete cascade,
    period_label text,
    metrics jsonb not null,
    created_at timestamptz not null default now()
);

create table if not exists public.evaluations (
    id bigint generated always as identity primary key,
    run_id uuid not null references public.research_runs(id) on delete cascade,
    candidate_id uuid not null references public.alpha_candidates(id) on delete cascade,
    alpha_id text,
    accepted boolean not null,
    status text not null check (
        status in ('ACCEPTED', 'REJECTED', 'NEEDS_REVISION', 'FAILED')
    ),
    reasons jsonb not null default '[]'::jsonb,
    metrics jsonb not null default '{}'::jsonb,
    created_at timestamptz not null default now()
);

create table if not exists public.agent_events (
    id bigint generated always as identity primary key,
    run_id uuid not null references public.research_runs(id) on delete cascade,
    event_type text not null check (length(btrim(event_type)) > 0),
    payload jsonb not null,
    created_at timestamptz not null default now()
);

create index if not exists hypotheses_run_id_idx
    on public.hypotheses(run_id);
create index if not exists alpha_candidates_run_id_idx
    on public.alpha_candidates(run_id);
create index if not exists alpha_candidates_hypothesis_id_idx
    on public.alpha_candidates(hypothesis_id);
create index if not exists simulations_run_id_idx
    on public.simulations(run_id);
create index if not exists simulations_candidate_id_idx
    on public.simulations(candidate_id);
create index if not exists simulations_alpha_id_idx
    on public.simulations(alpha_id)
    where alpha_id is not null;
create index if not exists simulation_tests_simulation_id_idx
    on public.simulation_tests(simulation_id);
create index if not exists simulation_tests_name_result_idx
    on public.simulation_tests(name, result);
create index if not exists simulation_yearly_stats_simulation_id_idx
    on public.simulation_yearly_stats(simulation_id);
create index if not exists evaluations_run_id_idx
    on public.evaluations(run_id);
create index if not exists evaluations_candidate_id_idx
    on public.evaluations(candidate_id);
create index if not exists evaluations_accepted_idx
    on public.evaluations(accepted, created_at desc);
create index if not exists agent_events_run_id_created_at_idx
    on public.agent_events(run_id, created_at);

alter table public.research_runs enable row level security;
alter table public.hypotheses enable row level security;
alter table public.alpha_candidates enable row level security;
alter table public.simulations enable row level security;
alter table public.simulation_tests enable row level security;
alter table public.simulation_yearly_stats enable row level security;
alter table public.evaluations enable row level security;
alter table public.agent_events enable row level security;

revoke all on table public.research_runs from anon, authenticated;
revoke all on table public.hypotheses from anon, authenticated;
revoke all on table public.alpha_candidates from anon, authenticated;
revoke all on table public.simulations from anon, authenticated;
revoke all on table public.simulation_tests from anon, authenticated;
revoke all on table public.simulation_yearly_stats from anon, authenticated;
revoke all on table public.evaluations from anon, authenticated;
revoke all on table public.agent_events from anon, authenticated;

grant usage on schema public to service_role;
grant all on table public.research_runs to service_role;
grant all on table public.hypotheses to service_role;
grant all on table public.alpha_candidates to service_role;
grant all on table public.simulations to service_role;
grant all on table public.simulation_tests to service_role;
grant all on table public.simulation_yearly_stats to service_role;
grant all on table public.evaluations to service_role;
grant all on table public.agent_events to service_role;
grant usage, select on all sequences in schema public to service_role;

commit;

-- Verification queries:
-- select tablename, rowsecurity
-- from pg_tables
-- where schemaname = 'public'
--   and tablename in (
--     'research_runs', 'hypotheses', 'alpha_candidates', 'simulations',
--     'simulation_tests', 'simulation_yearly_stats', 'evaluations',
--     'agent_events'
--   )
-- order by tablename;
--
-- select
--   (select count(*) from public.research_runs) as research_runs,
--   (select count(*) from public.simulations) as simulations,
--   (select count(*) from public.simulation_tests) as simulation_tests;
