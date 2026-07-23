-- Replace external 512-dimensional embeddings with Supabase gte-small.
-- Apply after supabase_storage_optimization.sql.

begin;

-- Vectors from different models must never be compared. Clear any existing
-- values before changing the type; canonical content remains for backfill.
update public.research_memory
set
    embedding = null,
    embedding_model = null,
    embedding_dimensions = null
where embedding is not null
   or embedding_model is not null
   or embedding_dimensions is not null;

alter table public.research_memory
    drop constraint if exists research_memory_embedding_dimensions_check;

alter table public.research_memory
    alter column embedding type extensions.vector(384)
    using null::extensions.vector(384);

alter table public.research_memory
    add constraint research_memory_embedding_dimensions_check
    check (
        embedding_dimensions is null
        or embedding_dimensions = 384
    );

alter table public.research_memory
    add constraint research_memory_embedding_metadata_check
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
    );

comment on column public.research_memory.embedding is
    'Normalized 384-dimensional Supabase gte-small embedding.';
comment on column public.research_memory.embedding_model is
    'Embedding model identifier; new values must be gte-small.';

commit;
