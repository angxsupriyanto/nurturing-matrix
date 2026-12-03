-- Jalankan sekali di Supabase: SQL Editor > New query > Run
create table if not exists public.ideas (
  id          text primary key,
  text        text not null default '',
  cta         text not null default '',
  cta2        text not null default '',
  kind        text not null default 'slot',
  aud         text not null default '',
  series      text not null default '',
  hw          text not null default '',
  ind         text not null default '',
  updated_by  text not null default '',
  updated_at  timestamptz not null default now()
);

-- Tabel hanya diakses lewat API Vercel (service role key).
-- RLS aktif tanpa policy = anon key tidak bisa membaca atau menulis langsung.
alter table public.ideas enable row level security;

-- Izin untuk API server (service_role). Wajib di project Supabase baru,
-- karena tabel baru tidak otomatis terbuka untuk Data API.
grant usage on schema public to service_role;
grant select, insert, update, delete on table public.ideas to service_role;
