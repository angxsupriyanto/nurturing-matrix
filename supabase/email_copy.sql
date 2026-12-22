-- Direktori email: riwayat versi copy email. Jalankan sekali di Supabase SQL Editor. Aman dijalankan ulang.
-- Satu baris = satu kali Simpan untuk satu kode topik (body + tanda tangan dipakai CTA 1 & 2, blok CTA per varian).
-- Versi terbaru per kode = copy yang berlaku. Memulihkan versi lama menambah baris baru, riwayat tidak pernah dihapus.
create table if not exists public.email_copy_versions (
  id          bigint generated always as identity primary key,
  code        text not null,
  edits       jsonb not null default '{}'::jsonb,
  note        text not null default '',
  created_by  text not null default '',
  created_at  timestamptz not null default now()
);
create index if not exists email_copy_versions_code_id on public.email_copy_versions (code, id desc);

alter table public.email_copy_versions enable row level security;
grant usage on schema public to service_role;
grant select, insert on table public.email_copy_versions to service_role;
grant usage, select on sequence public.email_copy_versions_id_seq to service_role;
