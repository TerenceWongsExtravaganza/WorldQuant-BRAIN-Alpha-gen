-- Research taxonomy, hybrid retrieval, and viability scorecards.
-- Apply after supabase_schema.sql.

create extension if not exists vector with schema extensions;

create table if not exists public.taxonomy_terms (
    id bigint generated always as identity primary key,
    dimension text not null check (
        dimension in ('asset_class', 'research_domain', 'mechanism', 'catalyst')
    ),
    slug text not null check (slug ~ '^[a-z0-9_]+$'),
    label text not null check (length(btrim(label)) > 0),
    description text not null default '',
    active boolean not null default true,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now(),
    unique (dimension, slug)
);

create table if not exists public.hypothesis_taxonomy (
    hypothesis_id uuid not null
        references public.hypotheses(id) on delete cascade,
    dimension text not null,
    term_slug text not null,
    source text not null check (source in ('planner', 'human', 'rule', 'import')),
    confidence double precision not null default 1.0
        check (confidence >= 0 and confidence <= 1),
    classification_version text not null,
    assigned_at timestamptz not null default now(),
    primary key (hypothesis_id, dimension, term_slug),
    foreign key (dimension, term_slug)
        references public.taxonomy_terms(dimension, slug)
        on update cascade
        on delete restrict
);

create table if not exists public.research_memory (
    hypothesis_id uuid primary key
        references public.hypotheses(id) on delete cascade,
    run_id uuid not null
        references public.research_runs(id) on delete cascade,
    content text not null check (length(btrim(content)) > 0),
    content_hash text not null check (length(content_hash) = 64),
    search_vector tsvector generated always as (
        to_tsvector('english', content)
    ) stored,
    embedding extensions.vector(384),
    embedding_model text,
    embedding_dimensions smallint check (
        embedding_dimensions is null or embedding_dimensions = 384
    ),
    check (
        (
            embedding is null
            and embedding_model is null
            and embedding_dimensions is null
        )
        or (
            embedding is not null
            and embedding_model = 'gte-small'
            and embedding_dimensions = 384
        )
    ),
    classification_version text not null,
    asset_classes text[] not null check (cardinality(asset_classes) > 0),
    research_domains text[] not null check (cardinality(research_domains) > 0),
    mechanisms text[] not null check (cardinality(mechanisms) > 0),
    catalysts text[] not null check (cardinality(catalysts) > 0),
    data_concepts text[] not null default '{}',
    preferred_categories text[] not null default '{}',
    region text not null,
    universe text not null,
    delay smallint not null check (delay in (0, 1)),
    horizon_days smallint not null check (horizon_days between 2 and 504),
    horizon_bucket text generated always as (
        case
            when horizon_days <= 10 then 'short'
            when horizon_days <= 63 then 'medium'
            else 'long'
        end
    ) stored,
    expected_turnover text not null check (
        expected_turnover in ('low', 'medium', 'high')
    ),
    neutralization text not null,
    baseline_settings jsonb not null default '{}'::jsonb,
    settings_evidence_label text not null default 'insufficient' check (
        settings_evidence_label in (
            'insufficient',
            'emerging',
            'established'
        )
    ),
    settings_evidence_summary text not null default '',
    settings_rationale text not null default '',
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

alter table public.alpha_candidates
    add column if not exists dataset_ids text[] not null default '{}',
    add column if not exists field_ids text[] not null default '{}',
    add column if not exists operator_names text[] not null default '{}',
    add column if not exists settings jsonb not null default '{}'::jsonb,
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
    add column if not exists max_trade text,
    add column if not exists average_field_user_count double precision,
    add column if not exists average_field_alpha_count double precision;

alter table public.evaluations
    add column if not exists evaluator_version text not null default '1.0',
    add column if not exists thresholds jsonb not null default '{}'::jsonb;

insert into public.taxonomy_terms (dimension, slug, label, description)
values
    ('asset_class', 'equities', 'Equities', 'Signals predicting equity returns'),
    ('research_domain', 'macro', 'Macro', 'Macroeconomic conditions and releases'),
    ('research_domain', 'fundamentals', 'Fundamentals', 'Company financial statements and operating fundamentals'),
    ('research_domain', 'valuation', 'Valuation', 'Prices relative to fundamental anchors'),
    ('research_domain', 'earnings', 'Earnings', 'Reported earnings and earnings quality'),
    ('research_domain', 'estimates', 'Estimates', 'Analyst forecasts and revisions'),
    ('research_domain', 'news_sentiment', 'News and sentiment', 'News flow, sentiment, and narrative information'),
    ('research_domain', 'liquidity_flows', 'Liquidity and flows', 'Trading activity, liquidity, positioning, and flows'),
    ('research_domain', 'volatility', 'Volatility', 'Realized or implied risk and volatility dynamics'),
    ('research_domain', 'technical', 'Technical', 'Price and volume behavior'),
    ('research_domain', 'corporate_actions', 'Corporate actions', 'Issuer actions and capital-structure events'),
    ('research_domain', 'alternative_data', 'Alternative data', 'Non-traditional company or economic observations'),
    ('research_domain', 'multi_factor', 'Multi-factor', 'Explicit combinations of multiple research domains'),
    ('mechanism', 'momentum', 'Momentum', 'Continuation of information or price trends'),
    ('mechanism', 'mean_reversion', 'Mean reversion', 'Reversal after temporary displacement or overreaction'),
    ('mechanism', 'surprise', 'Surprise', 'Unexpected information relative to expectations'),
    ('mechanism', 'information_diffusion', 'Information diffusion', 'Slow incorporation of information into prices'),
    ('mechanism', 'quality', 'Quality', 'Persistence of financially strong or improving businesses'),
    ('mechanism', 'carry', 'Carry', 'Compensation earned while conditions remain stable'),
    ('mechanism', 'relative_value', 'Relative value', 'Mispricing relative to comparable securities or anchors'),
    ('mechanism', 'risk_premium', 'Risk premium', 'Compensation for bearing systematic or idiosyncratic risk'),
    ('mechanism', 'seasonality', 'Seasonality', 'Recurring calendar or lifecycle patterns'),
    ('mechanism', 'event_driven', 'Event driven', 'Return behavior around identifiable events'),
    ('catalyst', 'earnings_release', 'Earnings release', 'Company earnings announcement'),
    ('catalyst', 'analyst_revision', 'Analyst revision', 'Change in analyst forecast or recommendation'),
    ('catalyst', 'macro_release', 'Macro release', 'Scheduled or unscheduled macroeconomic information'),
    ('catalyst', 'corporate_action', 'Corporate action', 'Issuer capital or ownership event'),
    ('catalyst', 'news_event', 'News event', 'Company or market news event'),
    ('catalyst', 'none', 'No discrete catalyst', 'Continuous signal without a discrete event')
on conflict (dimension, slug) do update
set
    label = excluded.label,
    description = excluded.description,
    active = true,
    updated_at = now();

create index if not exists hypothesis_taxonomy_term_idx
    on public.hypothesis_taxonomy(dimension, term_slug, hypothesis_id);
create index if not exists research_memory_run_id_idx
    on public.research_memory(run_id);
create index if not exists research_memory_configuration_idx
    on public.research_memory(region, universe, delay, horizon_bucket);
create index if not exists research_memory_search_idx
    on public.research_memory using gin(search_vector);
create index if not exists research_memory_domains_idx
    on public.research_memory using gin(research_domains);
create index if not exists research_memory_mechanisms_idx
    on public.research_memory using gin(mechanisms);
create index if not exists alpha_candidates_expression_hash_global_idx
    on public.alpha_candidates(expression_hash);

create or replace view public.research_hypothesis_scorecards
with (security_invoker = true)
as
with candidate_rollup as (
    select
        h.id as hypothesis_id,
        count(distinct c.id)::bigint as candidate_count,
        count(s.id)::bigint as simulation_count,
        count(s.id) filter (where s.success)::bigint
            as successful_simulation_count,
        max(s.sharpe) as best_sharpe,
        percentile_cont(0.5) within group (order by s.sharpe)
            filter (where s.sharpe is not null) as median_sharpe,
        max(s.fitness) as best_fitness,
        percentile_cont(0.5) within group (order by s.fitness)
            filter (where s.fitness is not null) as median_fitness,
        percentile_cont(0.5) within group (order by s.turnover)
            filter (where s.turnover is not null) as median_turnover,
        percentile_cont(0.5) within group (order by s.drawdown)
            filter (where s.drawdown is not null) as median_drawdown,
        avg(c.average_field_user_count) as average_field_user_count,
        avg(c.average_field_alpha_count) as average_field_alpha_count,
        array_agg(distinct c.fastexpr)
            filter (where c.fastexpr is not null) as example_expressions
    from public.hypotheses as h
    left join public.alpha_candidates as c
        on c.hypothesis_id = h.id
    left join public.simulations as s
        on s.candidate_id = c.id
    group by h.id
),
evaluation_rollup as (
    select
        h.id as hypothesis_id,
        count(e.id)::bigint as evaluation_count,
        count(e.id) filter (where e.accepted)::bigint
            as accepted_candidate_count
    from public.hypotheses as h
    left join public.alpha_candidates as c
        on c.hypothesis_id = h.id
    left join public.evaluations as e
        on e.candidate_id = c.id
    group by h.id
),
test_rollup as (
    select
        h.id as hypothesis_id,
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
                when upper(t.name) in ('PROD_CORRELATION', 'PRODUCTION_CORRELATION')
                    and jsonb_typeof(t.value) = 'number'
                then (t.value #>> '{}')::double precision
            end
        ) as maximum_production_correlation
    from public.hypotheses as h
    left join public.alpha_candidates as c
        on c.hypothesis_id = h.id
    left join public.simulations as s
        on s.candidate_id = c.id
    left join public.simulation_tests as t
        on t.simulation_id = s.id
    group by h.id
),
yearly_rollup as (
    select
        h.id as hypothesis_id,
        count(y.id) filter (
            where jsonb_typeof(y.metrics -> 'sharpe') = 'number'
        )::bigint as yearly_period_count,
        count(y.id) filter (
            where jsonb_typeof(y.metrics -> 'sharpe') = 'number'
              and (y.metrics ->> 'sharpe')::double precision > 0
        )::bigint as positive_sharpe_period_count
    from public.hypotheses as h
    left join public.alpha_candidates as c
        on c.hypothesis_id = h.id
    left join public.simulations as s
        on s.candidate_id = c.id
    left join public.simulation_yearly_stats as y
        on y.simulation_id = s.id
    group by h.id
)
select
    h.id as hypothesis_id,
    h.run_id,
    h.title,
    r.status as run_status,
    m.classification_version,
    m.asset_classes,
    m.research_domains,
    m.mechanisms,
    m.catalysts,
    m.data_concepts,
    m.preferred_categories,
    m.region,
    m.universe,
    m.delay,
    m.horizon_days,
    m.horizon_bucket,
    m.expected_turnover,
    m.neutralization,
    coalesce(c.candidate_count, 0) as candidate_count,
    coalesce(c.simulation_count, 0) as simulation_count,
    coalesce(c.successful_simulation_count, 0) as successful_simulation_count,
    coalesce(e.evaluation_count, 0) as evaluation_count,
    coalesce(e.accepted_candidate_count, 0) as accepted_candidate_count,
    coalesce(e.accepted_candidate_count, 0) > 0 as accepted_hypothesis,
    c.best_sharpe,
    c.median_sharpe,
    c.best_fitness,
    c.median_fitness,
    c.median_turnover,
    c.median_drawdown,
    t.maximum_self_correlation,
    t.maximum_production_correlation,
    coalesce(t.brain_test_count, 0) as brain_test_count,
    coalesce(t.failed_brain_test_count, 0) as failed_brain_test_count,
    coalesce(y.yearly_period_count, 0) as yearly_period_count,
    coalesce(y.positive_sharpe_period_count, 0) as positive_sharpe_period_count,
    case
        when coalesce(y.yearly_period_count, 0) = 0 then null
        else y.positive_sharpe_period_count::double precision
            / y.yearly_period_count
    end as positive_sharpe_period_rate,
    c.average_field_user_count,
    c.average_field_alpha_count,
    coalesce(c.example_expressions, '{}'::text[]) as example_expressions,
    r.created_at,
    r.updated_at
from public.hypotheses as h
join public.research_runs as r
    on r.id = h.run_id
left join public.research_memory as m
    on m.hypothesis_id = h.id
left join candidate_rollup as c
    on c.hypothesis_id = h.id
left join evaluation_rollup as e
    on e.hypothesis_id = h.id
left join test_rollup as t
    on t.hypothesis_id = h.id
left join yearly_rollup as y
    on y.hypothesis_id = h.id;

create or replace view public.research_area_scorecards
with (security_invoker = true)
as
with tagged as (
    select
        s.*,
        x.dimension,
        x.term_slug,
        t.label as term_label
    from public.research_hypothesis_scorecards as s
    join public.hypothesis_taxonomy as x
        on x.hypothesis_id = s.hypothesis_id
    join public.taxonomy_terms as t
        on t.dimension = x.dimension
       and t.slug = x.term_slug
),
global_evidence as (
    select
        coalesce(
            count(*) filter (where accepted_hypothesis)::double precision
            / nullif(count(*) filter (where evaluation_count > 0), 0),
            0
        ) as acceptance_rate
    from public.research_hypothesis_scorecards
),
aggregated as (
    select
        t.dimension,
        t.term_slug,
        t.term_label,
        t.region,
        t.universe,
        t.delay,
        t.horizon_bucket,
        count(*)::bigint as hypothesis_count,
        count(*) filter (where t.evaluation_count > 0)::bigint
            as evaluated_hypothesis_count,
        count(*) filter (where t.accepted_hypothesis)::bigint
            as accepted_hypothesis_count,
        sum(t.candidate_count)::bigint as candidate_count,
        sum(t.simulation_count)::bigint as simulation_count,
        sum(t.successful_simulation_count)::bigint
            as successful_simulation_count,
        sum(t.accepted_candidate_count)::bigint as accepted_candidate_count,
        percentile_cont(0.5) within group (order by t.best_sharpe)
            filter (where t.best_sharpe is not null) as median_best_sharpe,
        percentile_cont(0.25) within group (order by t.best_sharpe)
            filter (where t.best_sharpe is not null) as lower_quartile_best_sharpe,
        percentile_cont(0.5) within group (order by t.best_fitness)
            filter (where t.best_fitness is not null) as median_best_fitness,
        percentile_cont(0.5) within group (order by t.median_turnover)
            filter (where t.median_turnover is not null) as median_turnover,
        percentile_cont(0.5) within group (order by t.median_drawdown)
            filter (where t.median_drawdown is not null) as median_drawdown,
        percentile_cont(0.5) within group (
            order by t.maximum_self_correlation
        ) filter (
            where t.maximum_self_correlation is not null
        ) as median_maximum_self_correlation,
        percentile_cont(0.5) within group (
            order by t.maximum_production_correlation
        ) filter (
            where t.maximum_production_correlation is not null
        ) as median_maximum_production_correlation,
        avg(t.positive_sharpe_period_rate) as average_positive_sharpe_period_rate,
        sum(t.brain_test_count)::bigint as brain_test_count,
        sum(t.failed_brain_test_count)::bigint as failed_brain_test_count,
        avg(t.average_field_user_count) as average_field_user_count,
        avg(t.average_field_alpha_count) as average_field_alpha_count,
        g.acceptance_rate as global_acceptance_rate
    from tagged as t
    cross join global_evidence as g
    group by
        t.dimension,
        t.term_slug,
        t.term_label,
        t.region,
        t.universe,
        t.delay,
        t.horizon_bucket,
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
            else 100.0 * a.accepted_candidate_count / a.simulation_count
        end as accepted_candidates_per_100_simulations,
        case
            when a.brain_test_count = 0 then null
            else a.failed_brain_test_count::double precision / a.brain_test_count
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
                    + 0.10 * coalesce(
                        s.average_positive_sharpe_period_rate,
                        0
                    )
                    + 0.10 * (
                        1 - coalesce(s.failed_brain_test_rate, 1)
                    )
                )
            )::numeric,
            2
        )
    end as viability_score,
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

create or replace function public.search_research_memory(
    query_text text default '',
    query_embedding extensions.vector(384) default null,
    match_count integer default 10,
    filter_region text default null,
    filter_universe text default null,
    filter_domain text default null,
    filter_mechanism text default null
)
returns table (
    hypothesis_id uuid,
    run_id uuid,
    title text,
    content text,
    research_domains text[],
    mechanisms text[],
    catalysts text[],
    region text,
    universe text,
    horizon_days smallint,
    run_status text,
    accepted_hypothesis boolean,
    best_sharpe double precision,
    best_fitness double precision,
    maximum_production_correlation double precision,
    example_expressions text[],
    keyword_rank bigint,
    semantic_similarity double precision,
    combined_score double precision
)
language sql
stable
security invoker
set search_path = ''
as $$
    with filtered as (
        select
            m.hypothesis_id,
            m.run_id,
            h.title,
            m.content,
            m.search_vector,
            m.embedding,
            m.research_domains,
            m.mechanisms,
            m.catalysts,
            m.region,
            m.universe,
            m.horizon_days,
            m.updated_at,
            s.run_status,
            s.accepted_hypothesis,
            s.best_sharpe,
            s.best_fitness,
            s.maximum_production_correlation,
            s.example_expressions
        from public.research_memory as m
        join public.hypotheses as h
            on h.id = m.hypothesis_id
        left join public.research_hypothesis_scorecards as s
            on s.hypothesis_id = m.hypothesis_id
        where (filter_region is null or m.region = filter_region)
          and (filter_universe is null or m.universe = filter_universe)
          and (
              filter_domain is null
              or m.research_domains @> array[filter_domain]
          )
          and (
              filter_mechanism is null
              or m.mechanisms @> array[filter_mechanism]
          )
    ),
    keyword as (
        select
            f.hypothesis_id,
            row_number() over (
                order by
                    ts_rank_cd(
                        f.search_vector,
                        websearch_to_tsquery('english', query_text)
                    ) desc,
                    f.updated_at desc
            ) as rank_number
        from filtered as f
        where btrim(query_text) <> ''
          and f.search_vector @@ websearch_to_tsquery('english', query_text)
        order by
            ts_rank_cd(
                f.search_vector,
                websearch_to_tsquery('english', query_text)
            ) desc,
            f.updated_at desc
        limit least(greatest(match_count, 1), 50) * 4
    ),
    semantic as (
        select
            f.hypothesis_id,
            f.embedding OPERATOR(extensions.<=>) query_embedding as distance,
            row_number() over (
                order by
                    f.embedding OPERATOR(extensions.<=>) query_embedding,
                    f.updated_at desc
            ) as rank_number
        from filtered as f
        where query_embedding is not null
          and f.embedding is not null
        order by
            f.embedding OPERATOR(extensions.<=>) query_embedding,
            f.updated_at desc
        limit least(greatest(match_count, 1), 50) * 4
    ),
    candidate_ids as (
        select
            k.hypothesis_id,
            k.rank_number as keyword_rank,
            null::double precision as semantic_distance,
            null::bigint as semantic_rank
        from keyword as k
        union all
        select
            s.hypothesis_id,
            null::bigint,
            s.distance,
            s.rank_number
        from semantic as s
        union all
        select
            f.hypothesis_id,
            null::bigint,
            null::double precision,
            null::bigint
        from filtered as f
        where btrim(query_text) = ''
          and query_embedding is null
    ),
    combined as (
        select
            c.hypothesis_id,
            min(c.keyword_rank) as keyword_rank,
            min(c.semantic_distance) as semantic_distance,
            min(c.semantic_rank) as semantic_rank
        from candidate_ids as c
        group by c.hypothesis_id
    )
    select
        f.hypothesis_id,
        f.run_id,
        f.title,
        f.content,
        f.research_domains,
        f.mechanisms,
        f.catalysts,
        f.region,
        f.universe,
        f.horizon_days,
        f.run_status,
        f.accepted_hypothesis,
        f.best_sharpe,
        f.best_fitness,
        f.maximum_production_correlation,
        f.example_expressions,
        c.keyword_rank,
        case
            when c.semantic_distance is null then null
            else 1 - c.semantic_distance
        end as semantic_similarity,
        coalesce(1.0 / (50 + c.keyword_rank), 0)
            + coalesce(1.0 / (50 + c.semantic_rank), 0)
            as combined_score
    from combined as c
    join filtered as f
        on f.hypothesis_id = c.hypothesis_id
    order by combined_score desc, f.updated_at desc
    limit least(greatest(match_count, 1), 50);
$$;

alter table public.taxonomy_terms enable row level security;
alter table public.hypothesis_taxonomy enable row level security;
alter table public.research_memory enable row level security;

revoke all on table public.taxonomy_terms
    from public, anon, authenticated;
revoke all on table public.hypothesis_taxonomy
    from public, anon, authenticated;
revoke all on table public.research_memory
    from public, anon, authenticated;
revoke all on table public.research_hypothesis_scorecards
    from public, anon, authenticated;
revoke all on table public.research_area_scorecards
    from public, anon, authenticated;
revoke all on function public.search_research_memory(
    text,
    extensions.vector,
    integer,
    text,
    text,
    text,
    text
) from public, anon, authenticated;

grant select, insert, update, delete
    on table public.taxonomy_terms to service_role;
grant select, insert, update, delete
    on table public.hypothesis_taxonomy to service_role;
grant select, insert, update, delete
    on table public.research_memory to service_role;
grant select
    on table public.research_hypothesis_scorecards to service_role;
grant select
    on table public.research_area_scorecards to service_role;
grant execute on function public.search_research_memory(
    text,
    extensions.vector,
    integer,
    text,
    text,
    text,
    text
) to service_role;
grant usage, select on all sequences in schema public to service_role;

-- HNSW is intentionally omitted while the research-memory corpus is small.
-- Exact vector scans preserve full recall. Add an HNSW cosine index after
-- measuring real query latency and corpus growth.
