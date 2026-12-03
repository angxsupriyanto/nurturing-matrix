# Matrix Nurturing Hardware

Halaman publik untuk mengisi ide topik, CTA 1 dan CTA 2 per kombinasi audience × seri × hardware × industri.
Semua orang yang punya link bisa melihat. Mengisi butuh PIN.

- `public/index.html`: halaman
- `api/ideas.js`: baca semua isian (GET), simpan satu isian (POST, butuh PIN)
- `api/verify.js`: cek PIN
- `supabase/schema.sql`: tabel database
- `supabase/seed.sql`: isian yang dipindahkan dari halaman claude.ai

## Setup sekali

1. **Supabase**: buat project, buka SQL Editor, jalankan `supabase/schema.sql`, lalu `supabase/seed.sql`.
2. **Vercel**: Add New > Project > import repo ini. Framework preset: Other. Tidak perlu build command.
3. Di Vercel > Settings > Environment Variables, isi:
   - `SUPABASE_URL`: Supabase > Project Settings > API > Project URL
   - `SUPABASE_SERVICE_ROLE_KEY`: Supabase > Project Settings > API > `service_role` key, atau di project baru: API Keys > **Secret key** (`sb_secret_...`). Rahasia, jangan dibagikan. Jangan pakai anon / publishable key.
   - `EDIT_PIN`: PIN untuk tim, minimal 8 karakter
4. Redeploy.

Kode topik: `{audience}-{seri}-{hardware}-{industri}`, misalnya `NL-A-GPS-TMB`.
