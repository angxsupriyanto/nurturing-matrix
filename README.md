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
   - `EDIT_USERS`: akun edit per orang, format `Nama:PIN,Nama:PIN` (contoh `Rubi:xxxxxxxxxx,Annisa:yyyyyyyyyy`). PIN minimal 8 karakter, tanpa koma dan titik dua. Nama yang tercatat di riwayat diambil dari PIN ini, bukan dari isian pengguna.
   - `EDIT_PIN`: opsional, PIN akun **Admin**. Kosongkan untuk menonaktifkan.
4. Redeploy.

Kode topik: `{audience}-{seri}-{hardware}-{industri}`, misalnya `NL-A-GPS-TMB`.

## Direktori konten (`/email.html`)

Satu aplikasi dengan sidebar: **Matriks konten** (`/`), **Direktori konten** (`/email.html`), dan **Link CTA** (dialog, berlaku untuk email dan WhatsApp). Direktori punya tab **Email | WhatsApp**.

### Email

Template email siap kirim untuk kode topik yang sudah ditulis: **MQ × GPS, Dashcam (DSC), Fuel Management (FUL), General (GEN)**, masing-masing 12 kode × 2 varian CTA = 96 template. Dibuka dari menu **Direktori konten**, atau dari label **Email** di tiap slot matriks.

- Seri D = minggu 1 (kenali kebutuhan), E = minggu 2 (cara kerja), F = minggu 3 (studi kasus).
- UTM: `utm_campaign=nurturing_mq_{gps|dsc|ful|gen}`.
- Subject: untuk Dashcam, Fuel, dan General, opsi 1 dari tim konten otomatis dipakai bila subject belum diisi; opsi lain bisa dipilih dengan sekali klik.
- **CTA 1** ke form asesmen, **CTA 2** ke form penawaran harga. UTM otomatis: `utm_campaign=nurturing_mq_gps`, `utm_content={kode}-cta1|cta2|studi-kasus`.
- **Salin HTML** / **Unduh HTML**: HTML final untuk Zoho Campaigns (editor HTML). Nama file = kode topik.
- **Subject** dan **status** (Draft / Siap / Aktif di Zoho) per template. Status tampil juga di tombol Email pada matriks (diambil dari varian CTA yang paling belum siap).
- **Link CTA** baru berlaku setelah **Simpan** dan konfirmasi, karena dipakai di semua template email dan pesan WhatsApp.
- Preview bisa diganti **Desktop / Mobile** (375 px).
- **Link CTA** dan **gambar selebar teks** (di bawah logo / di atas CTA) disimpan di Supabase, sama untuk seluruh tim. Mengubahnya butuh PIN yang sama dengan matriks.

### Edit copy email

Di Mode edit, tombol **Edit copy** membuat teks di preview bisa diklik dan diubah langsung.
- Body dan tanda tangan dipakai bersama oleh CTA 1 dan CTA 2. Blok CTA (teks dan label tombol) disimpan per varian.
- Logo, gambar, link tombol, dan footer tidak bisa diedit. Teks yang ditempel masuk sebagai teks biasa.
- Setiap **Simpan versi** menambah baris di `email_copy_versions`. **Riwayat copy** bisa menampilkan versi lama dan memulihkannya (sebagai versi baru, riwayat tidak dihapus).
- Edit di web disimpan sebagai perubahan di atas template dari `email-src/`. Kalau template di-build ulang dan teks asli sebuah blok berubah, edit untuk blok itu tidak bisa dicocokkan. Halaman menampilkan peringatan dan edit tersebut tetap tersimpan di riwayat.

### WhatsApp

48 kode MQ × 2 varian = 96 pesan template, dari `email-src/wa.csv` (CTA 1 = belum kontak sales, CTA 2 = sudah kontak sales). Dibuka dari tab **WhatsApp** di direktori, atau dari label **WA** di tiap slot matriks (`email.html#{kode}-cta1-wa`).

- Preview chat dengan format *tebal* / _miring_, hitungan karakter (maks. 1.024), dan **Salin teks**.
- **Status** WA terpisah dari status email (Draft / Siap / Aktif). "Aktif" adalah catatan internal, bukan tanda template sudah disetujui Meta.
- **Tombol 1** (wajib): label bisa diubah (maks. 25 karakter), link dari Link CTA dengan UTM `utm_source=whatsapp&utm_medium=wa_template&utm_campaign=nurturing_mq_{hw}&utm_content={kode}-cta1|cta2`.
- **Tombol 2** (opsional): seri F otomatis "Baca studi kasus" ke halaman studi kasus yang sama dengan email (`utm_content={kode}-studi-kasus`). Bisa diubah, dihapus, atau ditambahkan di seri lain.
- **Gambar header**: URL gambar, bisa diterapkan ke satu pesan, satu industri × hardware, satu hardware, atau semua pesan WA.
- **Edit teks** menyimpan versi di `wa_copy_versions` dengan riwayat, Lihat, dan Pulihkan. Versi awal = teks CSV.
- Pesan yang masih berisi `[ISI: …]` (studi kasus PO Ladju) dikunci di Draft sampai teksnya dilengkapi. Kunci ini hanya di tampilan, belum di API.

Pengaturan WA disimpan di `email_settings` dengan kunci `wa:{kode}-cta{n}`.

### Setup sekali

1. Supabase → SQL Editor → jalankan `supabase/email_settings.sql`, `supabase/email_copy.sql`, dan `supabase/wa_copy.sql`.
2. Opsional: `supabase/mq_gps_topics.sql` menyamakan ide topik 12 kode MQ-*-GPS-* dengan isi email. File ini **menimpa** isian yang ada.

Tidak ada environment variable baru.

### Mengubah isi email

Sumber copy ada di `email-src/generate.py` (GPS) dan `email-src/konten_dsc_ful_gen.py` (Dashcam, Fuel, General). Setelah mengubahnya:

```
cd email-src && ./build.sh
```

Hasilnya `public/email-templates/*.html` dan `public/wa-messages.json` (dari `email-src/wa.csv` lewat `wa_build.py`). Commit file hasil build itu juga; Vercel tidak menjalankan build ini.
