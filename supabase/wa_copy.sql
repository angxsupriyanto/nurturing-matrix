-- Direktori konten: riwayat versi teks pesan WhatsApp. Jalankan sekali di Supabase SQL Editor. Aman dijalankan ulang.
-- Satu baris = satu kali Simpan untuk satu pesan (kode topik + varian CTA, misalnya MQ-D-GPS-LOG-cta1).
-- Versi terbaru per pesan = teks yang berlaku. Teks kosong = kembali ke teks awal dari CSV. Riwayat tidak pernah dihapus.
-- Status, gambar header, dan tombol WA disimpan di tabel email_settings (kunci wa:...), jadi tidak perlu tabel lain.
create table if not exists public.wa_copy_versions (
  id          bigint generated always as identity primary key,
  key         text not null,
  text        text not null default '',
  note        text not null default '',
  created_by  text not null default '',
  created_at  timestamptz not null default now()
);
create index if not exists wa_copy_versions_key_id on public.wa_copy_versions (key, id desc);

alter table public.wa_copy_versions enable row level security;
grant usage on schema public to service_role;
grant select, insert on table public.wa_copy_versions to service_role;
grant usage, select on sequence public.wa_copy_versions_id_seq to service_role;
