-- OPSIONAL. Menyamakan ide topik dan CTA seri MQ untuk GPS dengan email yang sudah dibuat:
--   D = minggu 1, kenali kebutuhan  ·  E = minggu 2, cara kerja  ·  F = minggu 3, studi kasus
-- PERHATIAN: menimpa isian 12 kode MQ-*-GPS-* yang ada sekarang. Cek dulu isinya di matriks.
insert into public.ideas (id, text, cta, cta2, kind, aud, series, hw, ind, updated_by, updated_at) values
  ('MQ-D-GPS-TMB', 'Kenali kebutuhan GPS tracker di unit tambang: 3 pertanyaan (posisi unit, durasi berhenti, gerak di luar jam/area)', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'D', 'GPS', 'TMB', 'direktori email', now()),
  ('MQ-D-GPS-LOG', 'Kenali kebutuhan GPS tracker di truk logistik: waktu admin habis untuk menelepon sopir', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'D', 'GPS', 'LOG', 'direktori email', now()),
  ('MQ-D-GPS-BUS', 'Kenali kebutuhan GPS tracker di bus: agen, penumpang, dan tim operasional butuh posisi bus', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'D', 'GPS', 'BUS', 'direktori email', now()),
  ('MQ-D-GPS-GEN', 'Kenali kebutuhan GPS tracker: 3 tanda armada perlu GPS (tidak terpantau, dipakai di luar keperluan, risiko hilang)', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'D', 'GPS', 'GEN', 'direktori email', now()),
  ('MQ-E-GPS-TMB', 'Cara kerja GPS tracker di dump truck dan alat berat, termasuk saat sinyal lemah', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'E', 'GPS', 'TMB', 'direktori email', now()),
  ('MQ-E-GPS-LOG', 'Cara kerja GPS tracker di truk: geofence, riwayat perjalanan, lokasi real-time', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'E', 'GPS', 'LOG', 'direktori email', now()),
  ('MQ-E-GPS-BUS', 'Cara kerja GPS tracker di bus: lokasi real-time, geofence terminal dan pool, riwayat rute', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'E', 'GPS', 'BUS', 'direktori email', now()),
  ('MQ-E-GPS-GEN', 'Cara GPS tracker mengatasi 3 kondisi armada', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'E', 'GPS', 'GEN', 'direktori email', now()),
  ('MQ-F-GPS-TMB', 'Success story: PT Rekso Ratan Indonesia', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'F', 'GPS', 'TMB', 'direktori email', now()),
  ('MQ-F-GPS-LOG', 'Success story: Chandra Ekajaya Logistik', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'F', 'GPS', 'LOG', 'direktori email', now()),
  ('MQ-F-GPS-BUS', 'Success story: PO Ladju', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'F', 'GPS', 'BUS', 'direktori email', now()),
  ('MQ-F-GPS-GEN', 'Success story: CV Anugrah Mandiri', 'Form asesmen', 'Minta penawaran harga', 'slot', 'MQ', 'F', 'GPS', 'GEN', 'direktori email', now())
on conflict (id) do update set text = excluded.text, cta = excluded.cta, cta2 = excluded.cta2,
  updated_by = excluded.updated_by, updated_at = excluded.updated_at;
