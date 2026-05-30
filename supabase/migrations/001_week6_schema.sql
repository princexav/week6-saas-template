create table if not exists public.user_profiles (
    id uuid primary key references auth.users(id) on delete cascade,
    subscription_tier text not null default 'free',
    stripe_customer_id text,
    stripe_subscription_id text,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

create table if not exists public.user_queries (
    id uuid primary key default gen_random_uuid(),
    user_id uuid not null references auth.users(id) on delete cascade,
    prompt text not null,
    answer text,
    model text,
    created_at timestamptz not null default now()
);

alter table public.user_profiles enable row level security;
alter table public.user_queries enable row level security;

create policy "Users can read their own profile"
on public.user_profiles
for select
using (auth.uid() = id);

create policy "Users can read their own queries"
on public.user_queries
for select
using (auth.uid() = user_id);

create policy "Users can insert their own queries"
on public.user_queries
for insert
with check (auth.uid() = user_id);

create index if not exists user_queries_user_id_created_at_idx
on public.user_queries(user_id, created_at desc);
