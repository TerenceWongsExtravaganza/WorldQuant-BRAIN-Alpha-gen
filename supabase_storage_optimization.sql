-- Move full simulation outcomes to compressed cold archives.
-- Apply after supabase_progress_counter_fix.sql.

begin;

alter table public.simulations
    add column if not exists raw_archive_backend text not null
        default 'legacy_inline',
    add column if not exists raw_archive_bucket text,
    add column if not exists raw_archive_path text,
    add column if not exists raw_archive_sha256 text,
    add column if not exists raw_archive_original_bytes bigint,
    add column if not exists raw_archive_compressed_bytes bigint,
    add column if not exists raw_archive_compression text,
    add column if not exists raw_archived_at timestamptz;

do $$
begin
    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.simulations'::regclass
          and conname = 'simulations_raw_archive_backend_check'
    ) then
        alter table public.simulations
            add constraint simulations_raw_archive_backend_check
            check (
                raw_archive_backend in (
                    'legacy_inline',
                    'supabase_storage',
                    'local_gzip'
                )
            );
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.simulations'::regclass
          and conname = 'simulations_raw_archive_sha256_check'
    ) then
        alter table public.simulations
            add constraint simulations_raw_archive_sha256_check
            check (
                raw_archive_sha256 is null
                or length(raw_archive_sha256) = 64
            );
    end if;

    if not exists (
        select 1
        from pg_constraint
        where conrelid = 'public.simulations'::regclass
          and conname = 'simulations_raw_archive_size_check'
    ) then
        alter table public.simulations
            add constraint simulations_raw_archive_size_check
            check (
                (
                    raw_archive_original_bytes is null
                    and raw_archive_compressed_bytes is null
                )
                or (
                    raw_archive_original_bytes > 0
                    and raw_archive_compressed_bytes > 0
                    and raw_archive_compressed_bytes
                        <= raw_archive_original_bytes
                )
            );
    end if;
end;
$$;

create index if not exists simulations_raw_archive_backend_idx
    on public.simulations(raw_archive_backend)
    where raw_archive_backend = 'legacy_inline';

comment on column public.simulations.raw_result is
    'Legacy inline raw response only. New rows archive full outcomes as gzip.';
comment on column public.simulations.raw_archive_path is
    'Private Storage object key or permission-restricted local archive path.';

commit;
