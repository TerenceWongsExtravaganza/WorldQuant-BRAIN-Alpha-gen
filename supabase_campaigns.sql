-- Persistent, iteration-safe lineage for hypothesis improvement campaigns.
-- Apply after supabase_schema.sql and the existing research-memory migrations.

begin;

create table if not exists public.research_campaigns (
    id uuid primary key default gen_random_uuid(),
    idea text not null check (length(btrim(idea)) > 0),
    status text not null check (
        status in (
            'ACTIVE',
            'ACCEPTED',
            'STALLED',
            'BUDGET_EXHAUSTED',
            'COMPLETED',
            'FAILED'
        )
    ),
    root_hypothesis_id uuid
        references public.hypotheses(id) on delete set null,
    model text,
    batch_size integer not null check (batch_size between 1 and 50),
    max_rounds integer not null check (max_rounds between 1 and 20),
    max_total_simulations integer not null
        check (max_total_simulations between 1 and 500),
    stop_after_stalled_rounds integer not null
        check (stop_after_stalled_rounds between 1 and 10),
    confirmation_rounds integer not null
        check (confirmation_rounds between 0 and 5),
    rounds_completed integer not null default 0
        check (rounds_completed >= 0),
    simulations_used integer not null default 0
        check (simulations_used >= 0),
    stalled_rounds integer not null default 0
        check (stalled_rounds >= 0),
    best_candidate_id uuid
        references public.alpha_candidates(id) on delete set null,
    best_score double precision,
    stop_reason text,
    error text,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

alter table public.research_runs
    add column if not exists campaign_id uuid,
    add column if not exists iteration_number integer not null default 1;

alter table public.alpha_candidates
    add column if not exists parent_candidate_id uuid,
    add column if not exists iteration_number integer not null default 1,
    add column if not exists variation_type text not null default 'baseline',
    add column if not exists variation_rationale text not null
        default 'Initial implementation of the hypothesis.';

do $$
begin
    if not exists (
        select 1
        from pg_constraint
        where conname = 'research_runs_campaign_id_fkey'
          and conrelid = 'public.research_runs'::regclass
    ) then
        alter table public.research_runs
            add constraint research_runs_campaign_id_fkey
            foreign key (campaign_id)
            references public.research_campaigns(id)
            on delete cascade;
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conname = 'research_runs_iteration_number_check'
          and conrelid = 'public.research_runs'::regclass
    ) then
        alter table public.research_runs
            add constraint research_runs_iteration_number_check
            check (iteration_number >= 1);
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conname = 'alpha_candidates_parent_candidate_id_fkey'
          and conrelid = 'public.alpha_candidates'::regclass
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_parent_candidate_id_fkey
            foreign key (parent_candidate_id)
            references public.alpha_candidates(id)
            on delete set null;
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conname = 'alpha_candidates_iteration_number_check'
          and conrelid = 'public.alpha_candidates'::regclass
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_iteration_number_check
            check (iteration_number >= 1);
    end if;

    if exists (
        select 1
        from pg_constraint
        where conname = 'alpha_candidates_variation_type_check'
          and conrelid = 'public.alpha_candidates'::regclass
          and position(
              'sign_flip' in pg_get_constraintdef(oid)
          ) = 0
    ) then
        alter table public.alpha_candidates
            drop constraint alpha_candidates_variation_type_check;
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conname = 'alpha_candidates_variation_type_check'
          and conrelid = 'public.alpha_candidates'::regclass
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_variation_type_check
            check (
                variation_type in (
                    'baseline',
                    'refine_promising',
                    'replace_failed_proxy',
                    'alternative_implementation',
                    'confirm_robustness',
                    'sign_flip'
                )
            );
    end if;
end
$$;

create index if not exists research_campaigns_status_updated_idx
    on public.research_campaigns(status, updated_at desc);
create index if not exists research_campaigns_root_hypothesis_id_idx
    on public.research_campaigns(root_hypothesis_id);
create index if not exists research_campaigns_best_candidate_id_idx
    on public.research_campaigns(best_candidate_id);
create index if not exists research_runs_campaign_iteration_idx
    on public.research_runs(campaign_id, iteration_number);
create index if not exists alpha_candidates_parent_candidate_id_idx
    on public.alpha_candidates(parent_candidate_id);

alter table public.research_campaigns enable row level security;

revoke all on table public.research_campaigns from anon, authenticated;
grant select, insert, update, delete
    on table public.research_campaigns to service_role;

-- Ensure the Data API sees the new table and columns immediately.
notify pgrst, 'reload schema';

commit;
