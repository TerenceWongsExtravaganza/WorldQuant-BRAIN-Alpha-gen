-- Count simulation attempts independently from unique generated alpha IDs.
-- Apply after supabase_progress_notifications.sql.

begin;

delete from public.research_generation_events as old_event
using public.research_generation_events as candidate_event
where old_event.event_type = 'simulation'
  and old_event.candidate_id is not null
  and old_event.event_key <> (
      'simulation:candidate:' || old_event.candidate_id::text
  )
  and candidate_event.event_key = (
      'simulation:candidate:' || old_event.candidate_id::text
  );

update public.research_generation_events
set event_key = 'simulation:candidate:' || candidate_id::text
where event_type = 'simulation'
  and candidate_id is not null
  and event_key <> ('simulation:candidate:' || candidate_id::text);

update public.research_generation_events
set
    event_key =
        'simulation:candidate:6beadc06-bd9f-4f39-9bfc-8a842f95f967',
    candidate_id = '6beadc06-bd9f-4f39-9bfc-8a842f95f967'::uuid
where event_key = 'simulation:alpha:vRveEr7Q'
  and event_type = 'simulation'
  and source = 'historical_import';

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

revoke all on function public.record_research_generation()
    from public, anon, authenticated;
grant execute on function public.record_research_generation() to service_role;

commit;
