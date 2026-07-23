-- Evidence-aware simulation-setting research and recommendations.
-- Apply after supabase_research_memory.sql.

begin;

alter table public.research_memory
    add column if not exists baseline_settings jsonb not null default '{}'::jsonb,
    add column if not exists settings_evidence_label text not null
        default 'insufficient',
    add column if not exists settings_evidence_summary text not null default '',
    add column if not exists settings_rationale text not null default '';

alter table public.alpha_candidates
    add column if not exists settings_fingerprint text,
    add column if not exists settings_role text,
    add column if not exists settings_rationale text,
    add column if not exists instrument_type text,
    add column if not exists region text,
    add column if not exists universe text,
    add column if not exists delay smallint,
    add column if not exists decay integer,
    add column if not exists neutralization text,
    add column if not exists truncation double precision,
    add column if not exists pasteurization text,
    add column if not exists test_period text,
    add column if not exists unit_handling text,
    add column if not exists nan_handling text,
    add column if not exists max_trade text;

-- Backfill any candidates written before settings became normalized columns.
update public.alpha_candidates
set
    settings_fingerprint = coalesce(
        settings_fingerprint,
        encode(digest(convert_to(settings::text, 'UTF8'), 'sha256'), 'hex')
    ),
    settings_role = coalesce(settings_role, 'baseline'),
    settings_rationale = coalesce(
        settings_rationale,
        'Historical candidate; settings rationale was not recorded.'
    ),
    instrument_type = coalesce(
        instrument_type,
        nullif(settings ->> 'instrument_type', ''),
        nullif(settings ->> 'instrumentType', ''),
        'EQUITY'
    ),
    region = coalesce(region, nullif(settings ->> 'region', ''), 'UNKNOWN'),
    universe = coalesce(
        universe,
        nullif(settings ->> 'universe', ''),
        'UNKNOWN'
    ),
    delay = coalesce(delay, (settings ->> 'delay')::smallint, 1),
    decay = coalesce(decay, (settings ->> 'decay')::integer, 0),
    neutralization = coalesce(
        neutralization,
        nullif(settings ->> 'neutralization', ''),
        'UNKNOWN'
    ),
    truncation = coalesce(
        truncation,
        (settings ->> 'truncation')::double precision,
        0.08
    ),
    pasteurization = coalesce(
        pasteurization,
        nullif(settings ->> 'pasteurization', ''),
        'ON'
    ),
    test_period = coalesce(
        test_period,
        nullif(settings ->> 'test_period', ''),
        nullif(settings ->> 'testPeriod', ''),
        'P0Y0M0D'
    ),
    unit_handling = coalesce(
        unit_handling,
        nullif(settings ->> 'unit_handling', ''),
        nullif(settings ->> 'unitHandling', ''),
        'VERIFY'
    ),
    nan_handling = coalesce(
        nan_handling,
        nullif(settings ->> 'nan_handling', ''),
        nullif(settings ->> 'nanHandling', ''),
        'OFF'
    ),
    max_trade = coalesce(
        max_trade,
        nullif(settings ->> 'max_trade', ''),
        nullif(settings ->> 'maxTrade', ''),
        'OFF'
    );

alter table public.alpha_candidates
    alter column settings_fingerprint set not null,
    alter column settings_role set not null,
    alter column settings_role set default 'baseline',
    alter column settings_rationale set not null,
    alter column settings_rationale set default '',
    alter column instrument_type set not null,
    alter column instrument_type set default 'EQUITY',
    alter column region set not null,
    alter column universe set not null,
    alter column delay set not null,
    alter column delay set default 1,
    alter column decay set not null,
    alter column decay set default 0,
    alter column neutralization set not null,
    alter column truncation set not null,
    alter column truncation set default 0.08,
    alter column pasteurization set not null,
    alter column pasteurization set default 'ON',
    alter column test_period set not null,
    alter column test_period set default 'P0Y0M0D',
    alter column unit_handling set not null,
    alter column unit_handling set default 'VERIFY',
    alter column nan_handling set not null,
    alter column nan_handling set default 'OFF',
    alter column max_trade set not null,
    alter column max_trade set default 'OFF';

do $$
begin
    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.alpha_candidates'::regclass
          and conname = 'alpha_candidates_settings_fingerprint_check'
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_settings_fingerprint_check
            check (length(settings_fingerprint) = 64);
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.alpha_candidates'::regclass
          and conname = 'alpha_candidates_settings_role_check'
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_settings_role_check
            check (settings_role in ('baseline', 'alternative'));
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.alpha_candidates'::regclass
          and conname = 'alpha_candidates_delay_check'
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_delay_check
            check (delay in (0, 1));
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.alpha_candidates'::regclass
          and conname = 'alpha_candidates_decay_check'
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_decay_check
            check (decay >= 0);
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.alpha_candidates'::regclass
          and conname = 'alpha_candidates_truncation_check'
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_truncation_check
            check (truncation between 0 and 1);
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.alpha_candidates'::regclass
          and conname = 'alpha_candidates_binary_settings_check'
    ) then
        alter table public.alpha_candidates
            add constraint alpha_candidates_binary_settings_check
            check (
                pasteurization in ('ON', 'OFF')
                and nan_handling in ('ON', 'OFF')
                and max_trade in ('ON', 'OFF')
            );
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.research_memory'::regclass
          and conname = 'research_memory_settings_evidence_label_check'
    ) then
        alter table public.research_memory
            add constraint research_memory_settings_evidence_label_check
            check (
                settings_evidence_label in (
                    'insufficient',
                    'emerging',
                    'established'
                )
            );
    end if;
end
$$;

create index if not exists alpha_candidates_setting_context_idx
    on public.alpha_candidates (
        region,
        universe,
        delay,
        neutralization
    )
    include (
        hypothesis_id,
        decay,
        truncation,
        pasteurization,
        nan_handling,
        max_trade
    );

create index if not exists alpha_candidates_settings_fingerprint_idx
    on public.alpha_candidates(settings_fingerprint);

create or replace view public.research_setting_scorecards
with (security_invoker = true)
as
with candidate_simulations as (
    select
        c.id as candidate_id,
        count(s.id)::bigint as simulation_count,
        count(s.id) filter (where s.success)::bigint
            as successful_simulation_count,
        max(s.sharpe) as best_sharpe,
        max(s.fitness) as best_fitness,
        percentile_cont(0.5) within group (order by s.turnover)
            filter (where s.turnover is not null) as median_turnover,
        percentile_cont(0.5) within group (order by s.drawdown)
            filter (where s.drawdown is not null) as median_drawdown
    from public.alpha_candidates as c
    left join public.simulations as s
        on s.candidate_id = c.id
    group by c.id
),
candidate_evaluations as (
    select
        c.id as candidate_id,
        count(e.id)::bigint as evaluation_count,
        coalesce(bool_or(e.accepted), false) as accepted_candidate
    from public.alpha_candidates as c
    left join public.evaluations as e
        on e.candidate_id = c.id
    group by c.id
),
candidate_tests as (
    select
        c.id as candidate_id,
        count(t.id)::bigint as brain_test_count,
        count(t.id) filter (
            where upper(coalesce(t.result, '')) = 'FAIL'
        )::bigint as failed_brain_test_count,
        max(
            case
                when upper(t.name) = 'SELF_CORRELATION'
                 and jsonb_typeof(t.value) = 'number'
                then (t.value #>> '{}')::double precision
            end
        ) as maximum_self_correlation,
        max(
            case
                when upper(t.name) in (
                    'PROD_CORRELATION',
                    'PRODUCTION_CORRELATION'
                )
                 and jsonb_typeof(t.value) = 'number'
                then (t.value #>> '{}')::double precision
            end
        ) as maximum_production_correlation
    from public.alpha_candidates as c
    left join public.simulations as s
        on s.candidate_id = c.id
    left join public.simulation_tests as t
        on t.simulation_id = s.id
    group by c.id
),
candidate_years as (
    select
        c.id as candidate_id,
        count(y.id) filter (
            where jsonb_typeof(y.metrics -> 'sharpe') = 'number'
        )::bigint as yearly_period_count,
        count(y.id) filter (
            where jsonb_typeof(y.metrics -> 'sharpe') = 'number'
              and (y.metrics ->> 'sharpe')::double precision > 0
        )::bigint as positive_sharpe_period_count
    from public.alpha_candidates as c
    left join public.simulations as s
        on s.candidate_id = c.id
    left join public.simulation_yearly_stats as y
        on y.simulation_id = s.id
    group by c.id
),
candidate_outcomes as (
    select
        c.id as candidate_id,
        c.hypothesis_id,
        c.settings_role,
        c.region,
        c.universe,
        c.delay,
        c.neutralization,
        c.decay,
        c.truncation,
        c.pasteurization,
        c.test_period,
        c.nan_handling,
        c.max_trade,
        coalesce(s.simulation_count, 0) as simulation_count,
        coalesce(s.successful_simulation_count, 0)
            as successful_simulation_count,
        coalesce(e.evaluation_count, 0) as evaluation_count,
        coalesce(e.accepted_candidate, false) as accepted_candidate,
        s.best_sharpe,
        s.best_fitness,
        s.median_turnover,
        s.median_drawdown,
        coalesce(t.brain_test_count, 0) as brain_test_count,
        coalesce(t.failed_brain_test_count, 0) as failed_brain_test_count,
        t.maximum_self_correlation,
        t.maximum_production_correlation,
        coalesce(y.yearly_period_count, 0) as yearly_period_count,
        coalesce(y.positive_sharpe_period_count, 0)
            as positive_sharpe_period_count
    from public.alpha_candidates as c
    left join candidate_simulations as s
        on s.candidate_id = c.id
    left join candidate_evaluations as e
        on e.candidate_id = c.id
    left join candidate_tests as t
        on t.candidate_id = c.id
    left join candidate_years as y
        on y.candidate_id = c.id
),
faceted as (
    select
        c.*,
        x.dimension as context_dimension,
        x.term_slug as context_term,
        t.label as context_label,
        m.horizon_bucket,
        f.setting_dimension,
        f.setting_value
    from candidate_outcomes as c
    join public.research_memory as m
        on m.hypothesis_id = c.hypothesis_id
    join public.hypothesis_taxonomy as x
        on x.hypothesis_id = c.hypothesis_id
    join public.taxonomy_terms as t
        on t.dimension = x.dimension
       and t.slug = x.term_slug
    cross join lateral (
        values
            ('neutralization'::text, c.neutralization),
            ('decay'::text, c.decay::text),
            ('truncation'::text, c.truncation::text),
            ('pasteurization'::text, c.pasteurization),
            ('test_period'::text, c.test_period),
            ('nan_handling'::text, c.nan_handling),
            ('max_trade'::text, c.max_trade)
    ) as f(setting_dimension, setting_value)
),
hypothesis_setting as (
    select
        f.hypothesis_id,
        f.context_dimension,
        f.context_term,
        f.context_label,
        f.setting_dimension,
        f.setting_value,
        f.region,
        f.universe,
        f.delay,
        f.horizon_bucket,
        count(*)::bigint as candidate_count,
        sum(f.simulation_count)::bigint as simulation_count,
        sum(f.successful_simulation_count)::bigint
            as successful_simulation_count,
        sum(f.evaluation_count)::bigint as evaluation_count,
        bool_or(f.accepted_candidate) as accepted_hypothesis_setting,
        max(f.best_sharpe) as best_sharpe,
        max(f.best_fitness) as best_fitness,
        percentile_cont(0.5) within group (order by f.median_turnover)
            filter (where f.median_turnover is not null) as median_turnover,
        percentile_cont(0.5) within group (order by f.median_drawdown)
            filter (where f.median_drawdown is not null) as median_drawdown,
        max(f.maximum_self_correlation) as maximum_self_correlation,
        max(f.maximum_production_correlation)
            as maximum_production_correlation,
        sum(f.brain_test_count)::bigint as brain_test_count,
        sum(f.failed_brain_test_count)::bigint as failed_brain_test_count,
        sum(f.yearly_period_count)::bigint as yearly_period_count,
        sum(f.positive_sharpe_period_count)::bigint
            as positive_sharpe_period_count
    from faceted as f
    group by
        f.hypothesis_id,
        f.context_dimension,
        f.context_term,
        f.context_label,
        f.setting_dimension,
        f.setting_value,
        f.region,
        f.universe,
        f.delay,
        f.horizon_bucket
),
global_evidence as (
    select
        h.context_dimension,
        h.setting_dimension,
        coalesce(
            count(*) filter (
                where h.evaluation_count > 0
                  and h.accepted_hypothesis_setting
            )::double precision
            / nullif(
                count(*) filter (where h.evaluation_count > 0),
                0
            ),
            0
        ) as acceptance_rate
    from hypothesis_setting as h
    group by h.context_dimension, h.setting_dimension
),
aggregated as (
    select
        h.context_dimension,
        h.context_term,
        h.context_label,
        h.setting_dimension,
        h.setting_value,
        h.region,
        h.universe,
        h.delay,
        h.horizon_bucket,
        count(*)::bigint as hypothesis_count,
        count(*) filter (where h.evaluation_count > 0)::bigint
            as evaluated_hypothesis_count,
        count(*) filter (
            where h.evaluation_count > 0
              and h.accepted_hypothesis_setting
        )::bigint as accepted_hypothesis_count,
        sum(h.candidate_count)::bigint as candidate_count,
        sum(h.simulation_count)::bigint as simulation_count,
        sum(h.successful_simulation_count)::bigint
            as successful_simulation_count,
        percentile_cont(0.5) within group (order by h.best_sharpe)
            filter (where h.best_sharpe is not null) as median_best_sharpe,
        percentile_cont(0.25) within group (order by h.best_sharpe)
            filter (where h.best_sharpe is not null)
            as lower_quartile_best_sharpe,
        percentile_cont(0.5) within group (order by h.best_fitness)
            filter (where h.best_fitness is not null) as median_best_fitness,
        percentile_cont(0.5) within group (order by h.median_turnover)
            filter (where h.median_turnover is not null) as median_turnover,
        percentile_cont(0.5) within group (order by h.median_drawdown)
            filter (where h.median_drawdown is not null) as median_drawdown,
        percentile_cont(0.5) within group (
            order by h.maximum_self_correlation
        ) filter (
            where h.maximum_self_correlation is not null
        ) as median_maximum_self_correlation,
        percentile_cont(0.5) within group (
            order by h.maximum_production_correlation
        ) filter (
            where h.maximum_production_correlation is not null
        ) as median_maximum_production_correlation,
        case
            when sum(h.yearly_period_count) = 0 then null
            else sum(h.positive_sharpe_period_count)::double precision
                / sum(h.yearly_period_count)
        end as positive_sharpe_period_rate,
        sum(h.brain_test_count)::bigint as brain_test_count,
        sum(h.failed_brain_test_count)::bigint as failed_brain_test_count,
        g.acceptance_rate as global_acceptance_rate
    from hypothesis_setting as h
    join global_evidence as g
        on g.context_dimension = h.context_dimension
       and g.setting_dimension = h.setting_dimension
    group by
        h.context_dimension,
        h.context_term,
        h.context_label,
        h.setting_dimension,
        h.setting_value,
        h.region,
        h.universe,
        h.delay,
        h.horizon_bucket,
        g.acceptance_rate
),
scored as (
    select
        a.*,
        case
            when a.evaluated_hypothesis_count = 0 then null
            else a.accepted_hypothesis_count::double precision
                / a.evaluated_hypothesis_count
        end as acceptance_rate,
        (
            a.accepted_hypothesis_count
            + 10.0 * a.global_acceptance_rate
        ) / (a.evaluated_hypothesis_count + 10.0)
            as smoothed_acceptance_rate,
        a.evaluated_hypothesis_count::double precision
            / (a.evaluated_hypothesis_count + 10.0)
            as sample_confidence,
        case
            when a.simulation_count = 0 then null
            else 100.0 * a.accepted_hypothesis_count / a.simulation_count
        end as accepted_hypotheses_per_100_simulations,
        case
            when a.brain_test_count = 0 then null
            else a.failed_brain_test_count::double precision
                / a.brain_test_count
        end as failed_brain_test_rate
    from aggregated as a
)
select
    s.*,
    case
        when s.evaluated_hypothesis_count < 5 then 'insufficient'
        when s.evaluated_hypothesis_count < 20 then 'emerging'
        else 'established'
    end as evidence_label,
    case
        when s.evaluated_hypothesis_count < 5 then null
        else round(
            (
                100.0 * (
                    0.35 * s.smoothed_acceptance_rate
                    + 0.25 * least(
                        greatest(coalesce(s.median_best_sharpe, 0) / 2.5, 0),
                        1
                    )
                    + 0.20 * least(
                        greatest(coalesce(s.median_best_fitness, 0) / 2.0, 0),
                        1
                    )
                    + 0.10 * coalesce(s.positive_sharpe_period_rate, 0)
                    + 0.10 * (
                        1 - coalesce(s.failed_brain_test_rate, 1)
                    )
                )
            )::numeric,
            2
        )
    end as effectiveness_score,
    case
        when s.median_maximum_self_correlation is null
         and s.median_maximum_production_correlation is null then null
        when s.median_maximum_self_correlation is null then round(
            (
                100 * least(
                    greatest(s.median_maximum_production_correlation, 0),
                    1
                )
            )::numeric,
            2
        )
        when s.median_maximum_production_correlation is null then round(
            (
                100 * least(
                    greatest(s.median_maximum_self_correlation, 0),
                    1
                )
            )::numeric,
            2
        )
        else round(
            (
                50 * (
                    least(greatest(s.median_maximum_self_correlation, 0), 1)
                    + least(
                        greatest(s.median_maximum_production_correlation, 0),
                        1
                    )
                )
            )::numeric,
            2
        )
    end as crowding_score
from scored as s;

revoke all on table public.research_setting_scorecards
    from public, anon, authenticated;
grant select on table public.research_setting_scorecards to service_role;

commit;

