-- Direktori email: pengaturan bersama (link CTA dan gambar per template).
-- Jalankan sekali di Supabase: SQL Editor > New query > Run. Aman dijalankan ulang.
create table if not exists public.email_settings (
  key         text primary key,
  value       jsonb not null default '{}'::jsonb,
  updated_by  text not null default '',
  updated_at  timestamptz not null default now()
);

-- Sama seperti tabel ideas: hanya diakses lewat API Vercel (service role key).
alter table public.email_settings enable row level security;
grant usage on schema public to service_role;
grant select, insert, update, delete on table public.email_settings to service_role;
