-- Durable, idempotent generation counters and Telegram delivery checkpoints.
-- Apply after supabase_simulation_settings.sql.

begin;

create table if not exists public.research_generation_events (
    event_key text primary key check (length(btrim(event_key)) > 0),
    event_type text not null check (event_type in ('simulation', 'alpha')),
    run_id uuid,
    candidate_id uuid,
    alpha_id text,
    source text not null default 'orchestrator'
        check (length(btrim(source)) > 0),
    metadata jsonb not null default '{}'::jsonb,
    occurred_at timestamptz not null default now(),
    check (
        (
            event_type = 'simulation'
            and (candidate_id is not null or alpha_id is not null)
        )
        or (event_type = 'alpha' and alpha_id is not null)
    )
);

create index if not exists research_generation_events_occurred_at_idx
    on public.research_generation_events(occurred_at desc);
create index if not exists research_generation_events_run_id_idx
    on public.research_generation_events(run_id)
    where run_id is not null;

create table if not exists public.research_notification_checkpoints (
    channel text primary key check (length(btrim(channel)) > 0),
    last_notified_simulations bigint not null default 0
        check (last_notified_simulations >= 0),
    last_notified_alphas bigint not null default 0
        check (last_notified_alphas >= 0),
    notified_at timestamptz not null,
    telegram_message_id bigint,
    updated_at timestamptz not null default now()
);

create or replace function public.record_research_generation()
returns trigger
language plpgsql
security invoker
set search_path = ''
as $$
begin
    insert into public.research_generation_events (
        event_key,
        event_type,
        run_id,
        candidate_id,
        alpha_id,
        metadata,
        occurred_at
    )
    values (
        'simulation:candidate:' || new.candidate_id::text,
        'simulation',
        new.run_id,
        new.candidate_id,
        new.alpha_id,
        jsonb_build_object('success', new.success),
        new.created_at
    )
    on conflict (event_key) do nothing;

    if new.alpha_id is not null then
        insert into public.research_generation_events (
            event_key,
            event_type,
            run_id,
            candidate_id,
            alpha_id,
            metadata,
            occurred_at
        )
        values (
            'alpha:' || new.alpha_id,
            'alpha',
            new.run_id,
            new.candidate_id,
            new.alpha_id,
            jsonb_build_object('success', new.success),
            new.created_at
        )
        on conflict (event_key) do nothing;
    end if;

    return new;
end;
$$;

drop trigger if exists simulations_record_generation
    on public.simulations;
create trigger simulations_record_generation
after insert on public.simulations
for each row execute function public.record_research_generation();

insert into public.research_generation_events (
    event_key,
    event_type,
    run_id,
    candidate_id,
    alpha_id,
    source,
    metadata,
    occurred_at
)
select
    'simulation:candidate:' || s.candidate_id::text,
    'simulation',
    s.run_id,
    s.candidate_id,
    s.alpha_id,
    'migration_backfill',
    jsonb_build_object('success', s.success),
    s.created_at
from public.simulations as s
on conflict (event_key) do nothing;

insert into public.research_generation_events (
    event_key,
    event_type,
    run_id,
    candidate_id,
    alpha_id,
    source,
    metadata,
    occurred_at
)
select
    'alpha:' || s.alpha_id,
    'alpha',
    s.run_id,
    s.candidate_id,
    s.alpha_id,
    'migration_backfill',
    jsonb_build_object('success', s.success),
    s.created_at
from public.simulations as s
where s.alpha_id is not null
on conflict (event_key) do nothing;

-- The completed historical smoke test predates normalized UUID lineage.
-- These deterministic keys prevent a later normalized import from double-counting.
insert into public.research_generation_events (
    event_key,
    event_type,
    candidate_id,
    alpha_id,
    source,
    metadata,
    occurred_at
)
values
    (
        'simulation:candidate:6beadc06-bd9f-4f39-9bfc-8a842f95f967',
        'simulation',
        '6beadc06-bd9f-4f39-9bfc-8a842f95f967',
        'vRveEr7Q',
        'historical_import',
        '{"success": true, "note": "2026-07-23 live smoke test"}'::jsonb,
        '2026-07-23 00:00:00+00'::timestamptz
    ),
    (
        'alpha:vRveEr7Q',
        'alpha',
        null,
        'vRveEr7Q',
        'historical_import',
        '{"success": true, "note": "2026-07-23 live smoke test"}'::jsonb,
        '2026-07-23 00:00:00+00'::timestamptz
    )
on conflict (event_key) do nothing;

create or replace view public.research_generation_counters
with (security_invoker = true)
as
select
    count(*) filter (where event_type = 'simulation')::bigint
        as total_simulations,
    count(*) filter (where event_type = 'alpha')::bigint
        as generated_alphas,
    count(distinct run_id) filter (where run_id is not null)::bigint
        as research_runs,
    max(occurred_at) as last_generated_at
from public.research_generation_events;

alter table public.research_generation_events enable row level security;
alter table public.research_notification_checkpoints enable row level security;

revoke all on table public.research_generation_events
    from public, anon, authenticated;
revoke all on table public.research_notification_checkpoints
    from public, anon, authenticated;
revoke all on table public.research_generation_counters
    from public, anon, authenticated;
revoke all on function public.record_research_generation()
    from public, anon, authenticated;

grant select, insert on table public.research_generation_events to service_role;
grant select, insert, update on table public.research_notification_checkpoints
    to service_role;
grant select on table public.research_generation_counters to service_role;
grant execute on function public.record_research_generation() to service_role;

commit;
