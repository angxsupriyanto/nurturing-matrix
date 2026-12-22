# Konten email MQ untuk Dashcam (DSC), Fuel Management (FUL) dan General (GEN).
# Sumber copy: "Matriks nurturing MQL ke SQL McEasy - Copy Dashcam / Fuel / General" (CSV).
# Di Fuel, kode FMS dari CSV dipetakan ke FUL agar sama dengan matriks.
# File ini dijalankan di dalam generate.py (memakai komponen p, lst, timeline, rows, dst.).

X = []  # (hw, industri_key, industri_label, minggu, topik, preview, [opsi subject], body, cta1, cta2)

CTA_D1 = "Form asesmen kami membantu memetakan kebutuhan tersebut dalam sekitar 2 menit. Setelah diisi, tim kami akan menghubungi Bapak/Ibu dengan rekomendasi solusi."
CTA_E1 = "Untuk menentukan jumlah unit dan fitur yang dibutuhkan, Bapak/Ibu dapat mengisi asesmen singkat (sekitar 2 menit). Tim kami akan menghubungi dengan rekomendasi solusi."
CTA_F2 = "Jika Bapak/Ibu ingin membahas biaya untuk armada sendiri, tim kami dapat menyiapkan penawaran harga."
CTA_F1 = "Jika kondisi armada Bapak/Ibu serupa, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi yang sesuai."
CTA_F1_TMB = "Jika kondisi armada Bapak/Ibu serupa, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi sesuai kebutuhan di lokasi tambang."
GEN_D1 = "Form asesmen kami mencakup GPS tracker, dashcam, dan fuel management sekaligus, dan dapat diisi dalam sekitar 2 menit. Setelah diisi, tim kami akan menghubungi Bapak/Ibu dengan rekomendasi solusi."
GEN_E1 = "Untuk menentukan kombinasi perangkat dan jumlah unit, Bapak/Ibu dapat mengisi asesmen singkat (sekitar 2 menit). Tim kami akan menghubungi dengan rekomendasi solusi."

def inst(jam, tambang=False):
    if tambang:
        return stats([(jam, "Waktu pemasangan per unit"), ("Sesuai shift", "Jadwal pemasangan dapat didiskusikan bersama tim kami")])
    return stats([(jam, "Waktu pemasangan per unit"), ("H+1", "Jadwal pemasangan tersedia untuk Jabodetabek dan Surabaya")])
GEN_INST = stats([("2-3 jam", "GPS tracker dan dashcam, per unit"), ("4-5 jam", "Fuel sensor, per unit")])

TATA_BARA = "https://www.mceasy.com/blog/industri/tambang/teknologi-ai-pertambangan-untuk-keselamatan-produktivitas-tambang-batubara/"
REKSO = "https://www.mceasy.com/blog/studi-kasus/success-story-pengguna-mceasy/"
IDEALTATA = "https://www.mceasy.com/blog/area/hemat-bahan-bakar-logistik-dengan-fuel-management-system-tangerang"
CHANDRA = "https://www.mceasy.com/studi-kasus/chandra-ekajaya-logistik/"
LADJU = "https://www.mceasy.com/blog/studi-kasus/ladju/"

# ======================= DASHCAM =======================
X.append(("DSC", "tambang", "Tambang", 1, "Kelelahan operator di shift panjang",
 "Tiga pertanyaan untuk menilai seberapa siap program K3 Anda mendeteksi kelelahan.",
 ["Bagaimana pengawas tahu operator mulai mengantuk?", "Memetakan kebutuhan dashcam untuk unit tambang", "Shift panjang dan risiko kelelahan operator"],
 p("Operasi tambang berjalan hampir 24 jam dengan sistem shift panjang. Dalam kondisi ini, operator dan pengemudi hauling rentan lelah, dan tanda kelelahan sering baru diketahui setelah ada insiden.", 20)
 + timeline("KONDISI OPERATOR DALAM SATU SHIFT", [("AWAL SHIFT", "Kondisi operator baik", True), ("SHIFT PANJANG", "Tanda lelah tidak terlihat", False), ("INSIDEN", "Baru diketahui setelah kejadian", False)])
 + p("Coba jawab tiga pertanyaan berikut:", 14)
 + lst(["Bagaimana pengawas K3 mengetahui operator mulai mengantuk saat unit sedang berjalan?", "Jika terjadi insiden, apakah ada rekaman yang bisa dipakai untuk investigasi?", "Apakah jarak aman antar-unit di jalan hauling bisa dipantau?"], True)
 + p("Jawaban ini membantu menentukan kebutuhan dashcam: area yang perlu dipantau (depan, kabin), deteksi AI yang dibutuhkan (distraksi pengemudi, jarak aman), dan jumlah unit.", 24),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis unit dan jumlah armada Bapak/Ibu."))

X.append(("DSC", "logistik", "Logistik", 1, "Bukti saat ada klaim insiden",
 "Tiga pertanyaan untuk melihat seberapa siap armada Anda menghadapi klaim di jalan.",
 ["Saat ada klaim insiden, apa bukti yang Anda punya?", "Memetakan kebutuhan dashcam untuk armada logistik", "Perilaku sopir di jalan, terlihat atau tidak?"],
 p("Saat truk mengalami insiden atau barang rusak dalam perjalanan, perusahaan biasanya hanya berpegang pada keterangan sopir. Tanpa rekaman, sulit memastikan apa yang terjadi dan siapa yang bertanggung jawab.", 20)
 + compare("SAAT ADA KLAIM INSIDEN", ("YANG ADA SEKARANG", ["Keterangan sopir", "Laporan setelah kejadian"], "known"), ("YANG BELUM TERLIHAT", ["Kejadian sebenarnya di jalan", "Cara sopir mengemudi", "Kondisi muatan selama perjalanan"], "gap"))
 + p("Coba jawab tiga pertanyaan berikut:", 14)
 + lst(["Pada insiden terakhir, apakah penyebabnya bisa dibuktikan?", "Bagaimana Bapak/Ibu mengetahui sopir mengemudi dengan aman, misalnya menjaga jarak dan tidak memegang ponsel?", "Apakah kondisi muatan selama perjalanan bisa dipantau?"], True)
 + p("Jawaban ini menjadi dasar kebutuhan dashcam: kamera depan, kabin, atau kargo, fitur deteksi AI, dan jumlah truk.", 24),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis truk dan jumlah armada Bapak/Ibu."))

X.append(("DSC", "transportasi", "Transportasi", 1, "Kondisi sopir di perjalanan malam",
 "Tiga pertanyaan untuk menilai pemantauan kondisi sopir di armada bus Anda.",
 ["Bagaimana memastikan sopir tetap fokus di perjalanan malam?", "Memetakan kebutuhan dashcam untuk armada bus", "Keselamatan penumpang dimulai dari kabin pengemudi"],
 p("Keselamatan penumpang sangat bergantung pada kondisi sopir. Pada perjalanan jauh atau malam hari, risiko mengantuk dan terdistraksi meningkat, sementara pengelola tidak bisa melihat langsung kondisi di kabin.", 20)
 + timeline("KONDISI SOPIR DALAM SATU PERJALANAN", [("BERANGKAT", "Kondisi sopir baik", True), ("MALAM HARI", "Risiko mengantuk meningkat", False), ("KABIN", "Tidak terlihat oleh pengelola", False)])
 + p("Coba jawab tiga pertanyaan berikut:", 14)
 + lst(["Bagaimana Bapak/Ibu mengetahui sopir mulai mengantuk atau memegang ponsel saat mengemudi?", "Jika terjadi insiden, apakah ada rekaman dari depan bus dan dari kabin pengemudi?", "Apakah jarak aman dengan kendaraan di depan bisa dipantau?"], True)
 + p("Jawaban ini membantu menentukan kebutuhan dashcam: area yang perlu dipantau, deteksi AI yang dibutuhkan, dan jumlah bus.", 24),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jumlah bus Bapak/Ibu."))

X.append(("DSC", "general", "General", 1, "Tiga tanda armada perlu dashcam",
 "Checklist singkat sebelum memilih kamera untuk armada.",
 ["Tiga tanda armada Anda perlu dashcam", "Memetakan kebutuhan dashcam untuk armada Anda", "Apa yang terjadi di jalan saat unit Anda beroperasi?"],
 p("Sebelum memilih dashcam, ada baiknya memastikan dulu masalah yang ingin diselesaikan. Tiga kondisi berikut dapat dijadikan acuan:", 14)
 + checklist("CENTANG YANG TERJADI DI ARMADA ANDA", ["Insiden di jalan yang penyebabnya sulit dibuktikan.", "Titik buta (blind spot) di sekitar kendaraan.", "Perilaku pengemudi yang tidak terpantau, seperti mengantuk atau terdistraksi."])
 + p("Jika salah satunya terjadi di armada Bapak/Ibu, langkah berikutnya adalah menentukan area yang perlu dipantau dan deteksi AI yang dibutuhkan, misalnya peringatan distraksi pengemudi atau jarak aman.", 16)
 + rows("AREA YANG BISA DIPANTAU", [("DEPAN", "Kondisi jalan di depan kendaraan"), ("KABIN", "Perilaku pengemudi"), ("KARGO", "Kondisi muatan")], 90),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis kendaraan dan jumlah armada Bapak/Ibu."))

X.append(("DSC", "tambang", "Tambang", 2, "Cara kerja dashcam AI di unit tambang",
 "Cara kerja peringatan AI, siapa yang menerimanya, dan lama pemasangan per unit.",
 ["Seperti apa dashcam AI bekerja di unit tambang", "Peringatan suara langsung ke kabin operator", "Operator diperingatkan, pengawas menerima notifikasi"],
 p("Minggu lalu kami membahas risiko kelelahan operator di operasi tambang. Kali ini, gambaran dashcam AI McEasy saat sudah terpasang di unit.", 18)
 + rows("CARA KERJA DI SATU UNIT", [("KAMERA", "Kamera depan dan kabin merekam kondisi jalan dan pengemudi."), ("DETEKSI AI", "AI mendeteksi pengemudi yang terdistraksi dan jarak yang terlalu dekat dengan kendaraan di depan."), ("PERINGATAN", "Operator langsung mendengar peringatan suara dari speaker di kabin. Pengawas juga menerima notifikasi di platform McEasy.")])
 + notif("Pengemudi terdistraksi", "Peringatan suara sudah diberikan di kabin operator.")
 + p("Di area sinyal lemah, data disimpan di perangkat dan dikirim begitu sinyal kembali.", 20)
 + inst("2-3 jam", tambang=True),
 CTA_E1, "Jika fitur dan cara kerjanya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))

X.append(("DSC", "logistik", "Logistik", 2, "Cara kerja dashcam di truk",
 "Posisi kamera, cara kerja peringatan AI, dan lama pemasangan per truk.",
 ["Rekaman yang bisa dipakai saat ada klaim", "Seperti apa dashcam bekerja di truk logistik", "Sopir diperingatkan, admin menerima notifikasi"],
 p("Minggu lalu kami membahas sulitnya membuktikan penyebab insiden tanpa rekaman. Berikut gambaran dashcam McEasy saat sudah terpasang di truk.", 18)
 + rows("POSISI KAMERA DI TRUK", [("DEPAN", "Merekam kondisi jalan."), ("KABIN", "Merekam pengemudi."), ("KARGO", "Merekam muatan.")], 90)
 + lst(["AI mendeteksi pengemudi yang terdistraksi dan jarak yang terlalu dekat dengan kendaraan di depan.", "Sopir langsung mendengar peringatan suara di kabin, dan admin menerima notifikasi di platform McEasy."], False)
 + p("Rekaman menjadi bahan saat ada klaim insiden atau kerusakan barang. Peringatan langsung membantu sopir mengoreksi cara mengemudi sebelum insiden terjadi.", 20)
 + inst("2-3 jam"),
 CTA_E1, "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah truk yang dibutuhkan."))

X.append(("DSC", "transportasi", "Transportasi", 2, "Cara kerja dashcam AI di bus",
 "Posisi kamera, cara kerja peringatan AI, dan lama pemasangan per bus.",
 ["Seperti apa dashcam AI bekerja di bus", "Peringatan suara langsung di kabin pengemudi", "Kondisi sopir terpantau tanpa ikut di dalam bus"],
 p("Minggu lalu kami membahas risiko sopir mengantuk dan terdistraksi di perjalanan jauh. Berikut gambaran dashcam AI McEasy setelah terpasang di bus.", 18)
 + timeline("DARI KABIN KE PENGELOLA ARMADA", [("KAMERA", "Kabin dan depan merekam", True), ("PERINGATAN", "Sopir mendengar suara di kabin", True), ("NOTIFIKASI", "Pengelola menerima di platform", True)])
 + lst(["Kamera kabin memantau pengemudi, kamera depan merekam kondisi jalan.", "AI mendeteksi pengemudi yang terdistraksi dan jarak yang terlalu dekat dengan kendaraan di depan.", "Sopir langsung mendengar peringatan suara dari speaker di kabin. Pengelola armada menerima notifikasi di platform McEasy."], False)
 + p("Dengan begitu, pengelola mengetahui kondisi pengemudi selama perjalanan tanpa harus ikut di dalam bus.", 20)
 + inst("2-3 jam"),
 CTA_E1, "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah bus yang dibutuhkan."))

X.append(("DSC", "general", "General", 2, "Cara dashcam mengatasi tiga kondisi",
 "Posisi kamera, deteksi AI, dan siapa yang menerima peringatan.",
 ["Seperti apa dashcam bekerja di armada Anda", "Peringatan untuk pengemudi, notifikasi untuk pengelola", "Pemasangan dashcam sekitar 2-3 jam per unit"],
 p("Minggu lalu kami membahas tiga kondisi yang menandakan armada perlu dashcam. Berikut cara dashcam McEasy membantu mengatasinya.", 18)
 + rows("KONDISI DAN SOLUSINYA", [("INSIDEN SULIT DIBUKTIKAN", "Kamera depan, kabin, dan kargo merekam kejadian di sekitar kendaraan."), ("PERILAKU TIDAK TERPANTAU", "AI mendeteksi pengemudi yang terdistraksi dan jarak yang terlalu dekat dengan kendaraan di depan."), ("PERINGATAN KE DUA PIHAK", "Pengemudi mendengar peringatan suara di kabin, pengelola menerima notifikasi di platform McEasy.")], 140)
 + inst("2-3 jam"),
 CTA_E1, "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))

X.append(("DSC", "tambang", "Tambang", 3, "Studi kasus Tata Bara Utama",
 "Perusahaan tambang ini memakai AI camera TrackVision untuk keselamatan pengemudi.",
 ["Tata Bara Utama menurunkan fatigue driving hingga 90%", "Cerita perusahaan tambang pengguna AI camera McEasy"],
 p("Dua minggu terakhir kami membahas risiko kelelahan operator dan cara kerja dashcam AI di unit tambang. Kali ini, hasilnya di salah satu pelanggan kami.", 20)
 + case("Tata Bara Utama", [("p", "Tata Bara Utama adalah perusahaan tambang. Seperti operasi tambang pada umumnya, pengemudi dan operator bekerja dalam shift panjang sehingga rentan lelah."),
   ("label", "SOLUSI YANG DITERAPKAN"), ("p", "AI camera TrackVision dari McEasy untuk memantau kondisi pengemudi selama bekerja."),
   ("hr", None), ("big", ("hingga 90%", "penurunan angka fatigue driving di Tata Bara Utama"))],
   TATA_BARA, "Baca selengkapnya"),
 CTA_F1_TMB, CTA_F2))

X.append(("DSC", "logistik", "Logistik", 3, "Studi kasus PT Rekso Ratan Indonesia",
 "Kontraktor ini memakai TrackVision untuk memantau pengemudi tanpa harus ke lapangan.",
 ["Cara kontraktor memantau perilaku pengemudi dari jarak jauh", "Cerita PT Rekso Ratan Indonesia bersama McEasy"],
 p("Dua minggu terakhir kami membahas pentingnya rekaman dan pemantauan perilaku sopir di armada logistik. Kali ini, cerita dari pelanggan dengan kebutuhan serupa.", 20)
 + case("PT Rekso Ratan Indonesia", [("p", "PT Rekso Ratan Indonesia adalah kontraktor yang melayani kebersihan kota, kawasan industri, permukiman, dan acara di lapangan. Perusahaan ini memasang GPS dan TrackVision dari McEasy."),
   ("hr", None), ("p", "Menurut tim mereka, TrackVision sangat membantu memantau perilaku pengemudi dari jarak jauh. Dengan GPS, seluruh armada juga dapat dikontrol dari ponsel.")],
   REKSO),
 CTA_F1, CTA_F2))

X.append(("DSC", "transportasi", "Transportasi", 3, "Pelajaran dari tambang: Tata Bara Utama",
 "Hasil AI camera TrackVision di operasi tambang, relevan untuk sopir perjalanan jauh.",
 ["Fatigue driving turun hingga 90% dengan AI camera", "Pelajaran dari tambang untuk keselamatan sopir bus"],
 p("Dua minggu terakhir kami membahas risiko sopir mengantuk dan cara kerja dashcam AI di bus. Kali ini, hasil penerapannya di industri dengan risiko kelelahan yang tinggi.", 20)
 + case("Tata Bara Utama", [("p", "Tata Bara Utama adalah perusahaan tambang. Perusahaan ini memasang AI camera TrackVision dari McEasy untuk memantau kondisi pengemudi selama bekerja."),
   ("hr", None), ("big", ("hingga 90%", "penurunan angka fatigue driving di Tata Bara Utama")),
   ("p", "Sopir bus perjalanan jauh menghadapi risiko yang mirip, yaitu jam mengemudi panjang dan perjalanan malam. Teknologi yang sama dapat dipasang di kabin pengemudi bus.")],
   TATA_BARA, "Baca selengkapnya"),
 "Jika Bapak/Ibu ingin menerapkan hal serupa di armada bus, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi yang sesuai.", CTA_F2))

X.append(("DSC", "general", "General", 3, "Studi kasus PT Rekso Ratan Indonesia",
 "Kontraktor ini memakai GPS dan TrackVision untuk mengawasi armada dari ponsel.",
 ["Cara PT Rekso Ratan Indonesia memantau pengemudi dari jauh", "Cerita pengguna TrackVision McEasy"],
 p("Dua minggu terakhir kami membahas tanda-tanda armada perlu dashcam dan cara kerjanya. Kali ini, cerita dari PT Rekso Ratan Indonesia.", 20)
 + case("PT Rekso Ratan Indonesia", [("p", "Perusahaan ini adalah kontraktor yang melayani kebersihan kota, kawasan industri, permukiman, dan acara di lapangan. Untuk menjaga kualitas layanannya, perusahaan memasang GPS dan TrackVision dari McEasy."),
   ("hr", None), ("p", "Menurut tim mereka, TrackVision sangat membantu memantau perilaku pengemudi dari jarak jauh, dan seluruh armada dapat dikontrol dari ponsel.")],
   REKSO),
 CTA_F1, CTA_F2))

# ======================= FUEL MANAGEMENT =======================
X.append(("FUL", "tambang", "Tambang", 1, "Selisih solar di operasi tambang",
 "Tiga pertanyaan untuk melihat di mana pemakaian solar belum terkendali.",
 ["Berapa liter solar yang dipakai tiap unit hari ini?", "Memetakan kebutuhan fuel management untuk tambang", "Selisih antara solar yang diisi dan yang terpakai"],
 p("Solar adalah salah satu biaya terbesar dalam operasi tambang. Dengan banyak dump truck dan alat berat yang diisi di lokasi berbeda, selisih antara jumlah yang diisi dan yang benar-benar terpakai sering sulit dilacak.", 20)
 + timeline("SOLAR DALAM SATU SHIFT", [("DIISI", "Tercatat saat pengisian", True), ("BEKERJA", "Pemakaian tidak terukur", False), ("UNIT DIAM", "Penurunan tidak diketahui", False)])
 + p("Coba jawab tiga pertanyaan berikut:", 14)
 + lst(["Apakah konsumsi solar per unit per hari bisa diketahui?", "Jika level solar turun saat unit tidak bekerja, apakah ada yang mengetahuinya?", "Apakah catatan pengisian bisa dicocokkan dengan jam kerja unit?"], True)
 + p("Jawaban ini membantu menentukan kebutuhan fuel management: jenis unit (dump truck, alat berat), cara pengisian saat ini, dan jumlah unit.", 24),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis unit dan jumlah armada Bapak/Ibu."))

X.append(("FUL", "logistik", "Logistik", 1, "Nota BBM dan jarak tempuh truk",
 "Tiga pertanyaan untuk melihat seberapa akurat pencatatan BBM armada Anda.",
 ["Apakah nota BBM sesuai dengan jarak tempuh truk?", "Memetakan kebutuhan fuel management untuk logistik", "Truk mana yang paling boros di armada Anda?"],
 p("Pencatatan BBM di banyak armada masih mengandalkan nota pengisian. Nota menunjukkan berapa yang diisi, tetapi tidak menunjukkan ke mana BBM itu terpakai.", 20)
 + compare("YANG TERCATAT DI NOTA PENGISIAN", ("TERCATAT", ["Jumlah BBM yang diisi", "Waktu pengisian"], "known"), ("BELUM TERLIHAT", ["Ke mana BBM terpakai", "Konsumsi setiap truk", "Penurunan saat truk berhenti"], "gap"))
 + p("Coba jawab tiga pertanyaan berikut:", 14)
 + lst(["Apakah nota pengisian bisa dicocokkan dengan jarak tempuh setiap truk?", "Apakah Bapak/Ibu tahu truk mana yang konsumsinya paling tinggi?", "Jika BBM berkurang saat truk berhenti, apakah ada yang mengetahuinya?"], True)
 + p("Jawaban ini menjadi dasar kebutuhan fuel management: jenis truk, jumlah unit, dan pola pengisian saat ini.", 24),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis truk dan jumlah armada Bapak/Ibu."))

X.append(("FUL", "transportasi", "Transportasi", 1, "BBM per bus dan per trayek",
 "Tiga pertanyaan untuk menilai pencatatan BBM per bus dan per trayek.",
 ["Bus mana yang paling boros, dan di trayek mana?", "Memetakan kebutuhan fuel management untuk armada bus", "Selisih pengisian BBM yang belum terjelaskan"],
 p("BBM adalah salah satu biaya terbesar operator bus. Tanpa data per bus, sulit membedakan trayek yang memang berat dengan pemakaian yang tidak wajar.", 20)
 + timeline("BBM DALAM SATU PERJALANAN", [("POOL", "BBM diisi", True), ("TRAYEK", "Konsumsi per bus tidak terlihat", False), ("KEMBALI KE POOL", "Selisih belum terjelaskan", False)])
 + p("Coba jawab tiga pertanyaan berikut:", 14)
 + lst(["Apakah konsumsi BBM per bus dan per trayek bisa diketahui?", "Apakah ada selisih antara jumlah pengisian dan pemakaian yang belum terjelaskan?", "Jika BBM berkurang saat bus di pool, apakah ada yang mengetahuinya?"], True)
 + p("Jawaban ini membantu menentukan kebutuhan fuel management: trayek yang dipantau, jumlah bus, dan cara pengisian saat ini.", 24),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jumlah bus Bapak/Ibu."))

X.append(("FUL", "general", "General", 1, "Tiga tanda armada perlu fuel management",
 "Checklist singkat sebelum memilih sistem pemantauan BBM.",
 ["Tiga tanda armada Anda perlu fuel management", "Memetakan kebutuhan fuel management armada Anda", "Ke mana BBM armada Anda terpakai?"],
 p("Sebelum memilih sistem fuel management, ada baiknya memastikan dulu masalah yang ingin diselesaikan. Tiga kondisi berikut dapat dijadikan acuan:", 14)
 + checklist("CENTANG YANG TERJADI DI ARMADA ANDA", ["BBM hilang atau tidak sesuai dengan pemakaian.", "Konsumsi per unit tidak terlacak.", "Catatan pengisian tidak akurat."])
 + p("Jika salah satunya terjadi di armada Bapak/Ibu, langkah berikutnya adalah mencatat jenis kendaraan (truk, bus, alat berat, pikap, atau mobil), jumlah unit, dan cara pengisian saat ini. Data ini menjadi dasar memilih fitur yang tepat:", 16)
 + rows("FITUR YANG BISA DIPILIH", [("REAL-TIME", "Level BBM di tangki"), ("PERINGATAN", "Penurunan BBM yang tidak wajar"), ("LAPORAN", "Konsumsi per unit")], 110),
 CTA_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis kendaraan dan jumlah armada Bapak/Ibu."))

X.append(("FUL", "tambang", "Tambang", 2, "Cara kerja fuel sensor di alat berat",
 "Fitur pemantauan solar, cara kerja di area sinyal lemah, dan lama pemasangan.",
 ["Seperti apa fuel sensor bekerja di alat berat", "Notifikasi saat solar turun tidak wajar", "Konsumsi solar per unit, tercatat otomatis"],
 p("Minggu lalu kami membahas sulitnya melacak selisih solar di operasi tambang. Kali ini, gambaran fuel management McEasy setelah terpasang di dump truck dan alat berat.", 18)
 + lst(["Level solar di tangki terlihat secara real-time di platform McEasy.", "Notifikasi dikirim saat level solar turun tidak wajar, misalnya ketika unit sedang tidak bekerja.", "Laporan konsumsi per unit untuk membandingkan pemakaian antar-unit."], False)
 + notif("Level solar turun tidak wajar", "Terdeteksi saat unit sedang tidak bekerja.")
 + p("Di area sinyal lemah, data disimpan di perangkat dan dikirim begitu sinyal kembali.", 20)
 + inst("4-5 jam", tambang=True),
 CTA_E1, "Jika fitur dan cara kerjanya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))

X.append(("FUL", "logistik", "Logistik", 2, "Cara kerja fuel sensor di truk",
 "Fitur pemantauan BBM dan lama pemasangan per truk.",
 ["Cocokkan pengisian dan pemakaian BBM tanpa hitung manual", "Seperti apa fuel sensor bekerja di truk logistik", "Notifikasi saat BBM truk turun tidak wajar"],
 p("Minggu lalu kami membahas keterbatasan nota pengisian BBM. Berikut gambaran fuel management McEasy setelah terpasang di truk.", 18)
 + lst(["Level BBM di tangki terlihat secara real-time di platform McEasy.", "Notifikasi dikirim saat BBM turun tidak wajar, misalnya ketika truk sedang berhenti.", "Laporan konsumsi per unit, sehingga pengisian dapat dicocokkan dengan pemakaian tanpa menghitung manual."], False)
 + notif("BBM turun tidak wajar", "Terdeteksi saat truk sedang berhenti.")
 + inst("4-5 jam"),
 CTA_E1, "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah truk yang dibutuhkan."))

X.append(("FUL", "transportasi", "Transportasi", 2, "Cara kerja fuel sensor di bus",
 "Fitur pemantauan BBM dan lama pemasangan per bus.",
 ["Bandingkan konsumsi BBM antar-bus dan antar-trayek", "Seperti apa fuel sensor bekerja di bus", "Notifikasi saat BBM bus turun tidak wajar"],
 p("Minggu lalu kami membahas sulitnya membedakan trayek yang berat dengan pemakaian BBM yang tidak wajar. Berikut gambaran fuel management McEasy setelah terpasang di bus.", 18)
 + rows("YANG TERLIHAT DI PLATFORM McEASY", [("REAL-TIME", "Level BBM di tangki setiap bus."), ("NOTIFIKASI", "Dikirim saat BBM turun tidak wajar, misalnya ketika bus berada di pool."), ("LAPORAN", "Konsumsi per bus, yang dapat dibandingkan antar-trayek.")], 110)
 + notif("BBM turun tidak wajar", "Terdeteksi saat bus berada di pool.")
 + inst("4-5 jam"),
 CTA_E1, "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah bus yang dibutuhkan."))

X.append(("FUL", "general", "General", 2, "Cara fuel management mengatasi tiga kondisi",
 "Level BBM real-time, notifikasi penurunan tidak wajar, dan laporan per unit, dalam praktik.",
 ["Seperti apa fuel sensor bekerja di armada Anda", "Tiga fitur fuel management dan cara memakainya", "Pemasangan fuel sensor sekitar 4-5 jam per unit"],
 p("Minggu lalu kami membahas tiga kondisi yang menandakan armada perlu fuel management. Berikut cara fuel management McEasy membantu mengatasinya.", 18)
 + rows("KONDISI DAN SOLUSINYA", [("BBM HILANG", "Notifikasi dikirim saat level BBM turun tidak wajar."), ("KONSUMSI TIDAK TERLACAK", "Laporan konsumsi tersedia untuk setiap unit."), ("CATATAN TIDAK AKURAT", "Level BBM terlihat secara real-time, sehingga setiap pengisian tercermin di platform McEasy.")], 140)
 + inst("4-5 jam"),
 CTA_E1, "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))

def idealtata(intro, cta1):
    return (p(intro, 20)
     + case("PT Idealtata", [("p", "PT Idealtata adalah produsen material konstruksi."),
       ("label", "KENDALA AWAL"), ("p", "Pemakaian BBM dicatat secara manual, sehingga sulit memastikan pemakaian sebenarnya di lapangan dan memantau posisi kendaraan."),
       ("label", "SOLUSI YANG DITERAPKAN"), ("p", "Fuel Management System McEasy, dengan:"), ("list", ["Pemantauan real-time", "Notifikasi anomali BBM", "Dashboard analitik"]),
       ("hr", None), ("big", ("hingga 50%", "peningkatan efisiensi BBM di PT Idealtata")),
       ("p", "Pemakaian BBM dapat dikendalikan, dan pergerakan armada tetap terawasi.")],
       IDEALTATA, "Baca selengkapnya"), cta1)
FUL_F_SUBJ = ["Efisiensi BBM hingga 50% dengan fuel management", "Cerita PT Idealtata bersama McEasy"]
FUL_F_PV = "Produsen material konstruksi ini beralih dari pencatatan manual ke pemantauan BBM real-time."
for ind, lab, intro, cta1 in [
    ("tambang", "Tambang", "Dua minggu terakhir kami membahas selisih solar dan cara kerja fuel sensor di unit tambang. Kali ini, hasil penerapannya di salah satu pelanggan kami.", "Jika pencatatan solar di lokasi Bapak/Ibu masih manual, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi sesuai kebutuhan di lokasi tambang."),
    ("logistik", "Logistik", "Dua minggu terakhir kami membahas keterbatasan nota BBM dan cara kerja fuel sensor di truk. Kali ini, hasil penerapannya di salah satu pelanggan kami.", "Jika pencatatan BBM armada Bapak/Ibu masih mengandalkan nota, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi yang sesuai."),
    ("transportasi", "Transportasi", "Dua minggu terakhir kami membahas pemakaian BBM per bus dan cara kerja fuel sensor di bus. Kali ini, hasil penerapannya di salah satu pelanggan kami.", "Jika pencatatan BBM armada bus Bapak/Ibu masih manual, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi yang sesuai."),
    ("general", "General", "Dua minggu terakhir kami membahas tanda-tanda armada perlu fuel management dan cara kerjanya. Kali ini, hasil penerapannya di salah satu pelanggan kami.", CTA_F1)]:
    body, c1 = idealtata(intro, cta1)
    X.append(("FUL", ind, lab, 3, "Studi kasus PT Idealtata", FUL_F_PV, FUL_F_SUBJ, body, c1, CTA_F2))

# ======================= GENERAL (lebih dari satu perangkat) =======================
X.append(("GEN", "tambang", "Tambang", 1, "Prioritas kebutuhan armada tambang",
 "Jika armada Anda butuh lebih dari satu perangkat, mulai dari pertanyaan ini.",
 ["Posisi unit, kondisi operator, solar. Mana yang lebih dulu?", "Memetakan kebutuhan armada tambang dalam satu asesmen", "Tiga pertanyaan untuk armada tambang Anda"],
 p("Kebutuhan armada tambang jarang hanya satu. Posisi unit, keselamatan operator, dan pemakaian solar saling berkaitan, tetapi belum tentu perlu ditangani sekaligus.", 16)
 + p("Tiga pertanyaan berikut membantu menentukan prioritas:", 14)
 + rows("TIGA PERTANYAAN, TIGA PRIORITAS", [("POSISI", "Berapa unit yang posisinya bisa dipastikan saat ini juga?" + hint("GPS tracker")), ("KESELAMATAN", "Bagaimana pengawas K3 mengetahui operator mulai lelah?" + hint("Dashcam AI")), ("SOLAR", "Apakah selisih antara solar yang diisi dan yang terpakai bisa dijelaskan?" + hint("Fuel management"))])
 + p("Pertanyaan yang paling sulit dijawab biasanya menjadi titik awal yang tepat.", 24),
 GEN_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga untuk kombinasi perangkat dan jumlah unit Bapak/Ibu."))

X.append(("GEN", "logistik", "Logistik", 1, "Prioritas kebutuhan armada logistik",
 "Jika armada Anda butuh lebih dari satu perangkat, mulai dari pertanyaan ini.",
 ["Posisi kiriman, bukti insiden, BBM. Mana yang lebih dulu?", "Memetakan kebutuhan armada logistik dalam satu asesmen", "Tiga pertanyaan untuk armada logistik Anda"],
 p("Kebutuhan armada logistik jarang hanya satu. Posisi kiriman, keamanan di jalan, dan pemakaian BBM saling berkaitan, tetapi belum tentu perlu ditangani sekaligus.", 16)
 + p("Tiga pertanyaan berikut membantu menentukan prioritas:", 14)
 + rows("TIGA PERTANYAAN, TIGA PRIORITAS", [("POSISI", "Berapa kali sehari admin menelepon sopir untuk menanyakan posisi?" + hint("GPS tracker")), ("KEAMANAN", "Pada insiden terakhir, apakah penyebabnya bisa dibuktikan?" + hint("Dashcam")), ("BBM", "Apakah nota pengisian bisa dicocokkan dengan jarak tempuh setiap truk?" + hint("Fuel management"))])
 + p("Pertanyaan yang paling sulit dijawab biasanya menjadi titik awal yang tepat.", 24),
 GEN_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga untuk kombinasi perangkat dan jumlah truk Bapak/Ibu."))

X.append(("GEN", "transportasi", "Transportasi", 1, "Prioritas kebutuhan armada bus",
 "Jika armada Anda butuh lebih dari satu perangkat, mulai dari pertanyaan ini.",
 ["Jadwal, kondisi sopir, BBM. Mana yang lebih dulu?", "Memetakan kebutuhan armada bus dalam satu asesmen", "Tiga pertanyaan untuk armada bus Anda"],
 p("Kebutuhan armada bus jarang hanya satu. Ketepatan jadwal, kondisi sopir, dan pemakaian BBM saling berkaitan, tetapi belum tentu perlu ditangani sekaligus.", 16)
 + p("Tiga pertanyaan berikut membantu menentukan prioritas:", 14)
 + rows("TIGA PERTANYAAN, TIGA PRIORITAS", [("JADWAL", "Bagaimana Bapak/Ibu mengetahui bus terlambat sebelum penumpang mengeluh?" + hint("GPS tracker")), ("SOPIR", "Bagaimana memastikan sopir tetap fokus di perjalanan malam?" + hint("Dashcam AI")), ("BBM", "Apakah konsumsi BBM per bus dan per trayek bisa diketahui?" + hint("Fuel management"))])
 + p("Pertanyaan yang paling sulit dijawab biasanya menjadi titik awal yang tepat.", 24),
 GEN_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga untuk kombinasi perangkat dan jumlah bus Bapak/Ibu."))

X.append(("GEN", "general", "General", 1, "Checklist sebelum memilih perangkat",
 "Jika armada Anda butuh lebih dari satu perangkat, mulai dari checklist ini.",
 ["Posisi, keselamatan, BBM. Mana yang lebih dulu?", "Memetakan kebutuhan armada Anda dalam satu asesmen", "Checklist sebelum memilih perangkat armada"],
 p("Jika armada membutuhkan lebih dari satu perangkat, langkah pertama adalah menentukan mana yang paling mendesak. Checklist berikut dapat dijadikan acuan:", 14)
 + checklist("CENTANG YANG TERJADI DI ARMADA ANDA", [("Posisi.", "Unit tidak terpantau, dipakai di luar keperluan, atau berisiko hilang."), ("Keselamatan.", "Insiden sulit dibuktikan, ada titik buta, atau perilaku pengemudi tidak terpantau."), ("BBM.", "Ada selisih pemakaian, konsumsi per unit tidak terlacak, atau catatan pengisian tidak akurat.")])
 + p("Bagian dengan centang terbanyak biasanya menjadi titik awal yang tepat.", 24),
 GEN_D1, "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga untuk kombinasi perangkat dan jumlah unit Bapak/Ibu."))

BERTAHAP = "Implementasi dapat dilakukan bertahap, dimulai dari kebutuhan yang paling mendesak."
X.append(("GEN", "tambang", "Tambang", 2, "Tiga perangkat di satu unit tambang",
 "Apa yang dipasang di mana, cara kerja di area sinyal lemah, dan lama pemasangannya.",
 ["GPS, dashcam, dan fuel sensor di satu unit tambang", "Satu platform untuk posisi, kondisi operator, dan solar", "Implementasi bertahap untuk armada tambang"],
 p("Minggu lalu kami membahas cara menentukan prioritas kebutuhan armada tambang. Berikut gambaran saat GPS tracker, dashcam, dan fuel sensor McEasy terpasang bersama.", 18)
 + rows("TERPASANG BERSAMA DI SATU UNIT", [("GPS TRACKER", "Lokasi real-time, riwayat rute, dan geofence area pit dan port."), ("DASHCAM AI", "Kamera depan dan kabin, dengan peringatan suara ke operator dan notifikasi ke pengawas."), ("FUEL SENSOR", "Level solar real-time dan notifikasi saat solar turun tidak wajar.")])
 + p("Semua data masuk ke platform McEasy, dengan dashboard terpisah untuk tiap perangkat. Di area sinyal lemah, data disimpan di perangkat dan dikirim begitu sinyal kembali.", 20)
 + GEN_INST + p(BERTAHAP, 24),
 GEN_E1, "Jika kombinasi perangkatnya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))

X.append(("GEN", "logistik", "Logistik", 2, "Tiga perangkat di satu truk",
 "Apa yang dipasang di mana dan berapa lama pemasangannya.",
 ["GPS, dashcam, dan fuel sensor di satu truk", "Satu platform untuk posisi, rekaman, dan BBM", "Implementasi bertahap untuk armada logistik"],
 p("Minggu lalu kami membahas cara menentukan prioritas kebutuhan armada logistik. Berikut gambaran saat GPS tracker, dashcam, dan fuel sensor McEasy terpasang bersama di truk.", 18)
 + rows("TERPASANG BERSAMA DI SATU TRUK", [("GPS TRACKER", "Lokasi real-time, riwayat perjalanan, dan geofence di gudang serta titik pelanggan."), ("DASHCAM", "Kamera depan, kabin, dan kargo, dengan peringatan suara ke sopir dan notifikasi ke admin."), ("FUEL SENSOR", "Level BBM real-time dan notifikasi saat BBM turun tidak wajar.")])
 + p("Semua data masuk ke platform McEasy, dengan dashboard terpisah untuk tiap perangkat.", 20)
 + GEN_INST + p("Untuk Jabodetabek dan Surabaya, jadwal tersedia mulai H+1. " + BERTAHAP, 24),
 GEN_E1, "Jika kombinasi perangkatnya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah truk yang dibutuhkan."))

X.append(("GEN", "transportasi", "Transportasi", 2, "Tiga perangkat di satu bus",
 "Apa yang dipasang di mana dan berapa lama pemasangannya.",
 ["GPS, dashcam, dan fuel sensor di satu bus", "Satu platform untuk jadwal, kondisi sopir, dan BBM", "Implementasi bertahap untuk armada bus"],
 p("Minggu lalu kami membahas cara menentukan prioritas kebutuhan armada bus. Berikut gambaran saat GPS tracker, dashcam, dan fuel sensor McEasy terpasang bersama di bus.", 18)
 + rows("TERPASANG BERSAMA DI SATU BUS", [("GPS TRACKER", "Lokasi real-time, geofence terminal dan pool, serta riwayat rute untuk mengevaluasi jadwal."), ("DASHCAM AI", "Kamera kabin dan depan, dengan peringatan suara ke sopir dan notifikasi ke pengelola."), ("FUEL SENSOR", "Level BBM real-time, notifikasi penurunan tidak wajar, dan laporan konsumsi per bus.")])
 + p("Semua data masuk ke platform McEasy, dengan dashboard terpisah untuk tiap perangkat.", 20)
 + GEN_INST + p("Untuk Jabodetabek dan Surabaya, jadwal tersedia mulai H+1. " + BERTAHAP, 24),
 GEN_E1, "Jika kombinasi perangkatnya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah bus yang dibutuhkan."))

X.append(("GEN", "general", "General", 2, "Tiga perangkat dalam satu armada",
 "Apa yang dipasang di mana dan berapa lama pemasangannya.",
 ["GPS, dashcam, dan fuel sensor dalam satu armada", "Satu platform untuk posisi, keselamatan, dan BBM", "Implementasi bertahap sesuai kebutuhan armada"],
 p("Minggu lalu kami membahas checklist untuk menentukan kebutuhan yang paling mendesak. Berikut gambaran saat GPS tracker, dashcam, dan fuel sensor McEasy dipakai bersama.", 18)
 + rows("TIGA PERANGKAT, SATU PLATFORM", [("GPS TRACKER", "Lokasi real-time, riwayat rute dan geofence, serta mematikan mesin dari jarak jauh."), ("DASHCAM AI", "Kamera depan, kabin, atau kargo, dengan peringatan suara ke pengemudi dan notifikasi ke pengelola."), ("FUEL SENSOR", "Level BBM real-time, notifikasi penurunan tidak wajar, dan laporan konsumsi per unit.")])
 + p("Semua data masuk ke platform McEasy, dengan dashboard terpisah untuk tiap perangkat.", 20)
 + GEN_INST + p("Untuk Jabodetabek dan Surabaya, jadwal tersedia mulai H+1. " + BERTAHAP, 24),
 GEN_E1, "Jika kombinasi perangkatnya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))

REKSO_GEN = [("p", "PT Rekso Ratan Indonesia adalah kontraktor yang melayani kebersihan kota, kawasan industri, permukiman, dan acara di lapangan. Untuk menjaga kualitas layanannya, perusahaan ini memasang GPS dan TrackVision dari McEasy."),
   ("hr", None), ("p", "Menurut Project Manager-nya, Febry Razzaq Triputra, seluruh armada kini dapat dikontrol dari ponsel. TrackVision juga membantu memantau perilaku pengemudi dari jarak jauh.")]
X.append(("GEN", "tambang", "Tambang", 3, "Studi kasus PT Rekso Ratan Indonesia",
 "Kontraktor ini memakai GPS dan TrackVision untuk mengawasi armada dari ponsel.",
 ["Cara kontraktor memantau armada dan pengemudi sekaligus", "Cerita PT Rekso Ratan Indonesia bersama McEasy"],
 p("Dua minggu terakhir kami membahas prioritas kebutuhan dan cara kerja beberapa perangkat sekaligus di unit tambang. Kali ini, cerita dari pelanggan yang memakai lebih dari satu solusi McEasy.", 20)
 + case("PT Rekso Ratan Indonesia", REKSO_GEN, REKSO),
 CTA_F1_TMB, CTA_F2))

X.append(("GEN", "logistik", "Logistik", 3, "Studi kasus Chandra Ekajaya Logistik",
 "Perusahaan logistik ini memakai VSMS McEasy untuk mengatasi keterlambatan pengiriman.",
 ["Cara Chandra Ekajaya Logistik memantau kiriman, BBM, dan sopir", "Satu sistem untuk pengiriman, BBM, dan kinerja pengemudi"],
 p("Dua minggu terakhir kami membahas prioritas kebutuhan dan cara kerja beberapa perangkat sekaligus di truk logistik. Kali ini, contoh penerapannya di Chandra Ekajaya Logistik.", 20)
 + case("Chandra Ekajaya Logistik", [("label", "KENDALA AWAL"), ("p", "Ada indikasi keterlambatan pengiriman, dan perusahaan belum bisa memberi jaminan keamanan barang kepada pelanggan."),
   ("label", "SOLUSI YANG DITERAPKAN"), ("list", [("Live View", "untuk posisi real-time."), ("Trip History", "untuk riwayat perjalanan."), ("Geofence", "yang memberi notifikasi saat armada memasuki area pengiriman.")]),
   ("hr", None), ("p", "Hasilnya, Chandra Ekajaya Logistik lebih mudah memantau pengiriman, mendapat laporan efisiensi bahan bakar, serta meningkatkan kepuasan pelanggan dan kinerja pengemudi.")],
   CHANDRA),
 CTA_F1, CTA_F2))

X.append(("GEN", "transportasi", "Transportasi", 3, "Studi kasus PO Ladju",
 "Pengalaman PO Ladju memakai fleet management McEasy.",
 ["Cara PO Ladju menjaga efisiensi dan keamanan armada", "Cerita operator bus pengguna fleet management McEasy"],
 p("Dua minggu terakhir kami membahas prioritas kebutuhan dan cara kerja beberapa perangkat sekaligus di armada bus. Kali ini, contoh dari operator bus yang sudah menerapkannya.", 20)
 + case("PO Ladju", [("p", "PO Ladju menggunakan fleet management McEasy untuk meningkatkan efisiensi dan keamanan armadanya."),
   ("label", "KENDALA AWAL"), ("p", "PO Ladju mengoperasikan 50 bus untuk rute Surabaya sampai Denpasar. Karena operasionalnya masih manual, armada sulit dipantau dan kontrol atas armada masih minim."),
   ("label", "SOLUSI YANG DITERAPKAN"), ("list", [("GPS tracker", "untuk memantau posisi dan status setiap bus secara real-time, 24 jam."), ("Sensor bahan bakar iFuel", "untuk mencatat konsumsi dan lokasi pengisian BBM."), ("iBuzzer dan Driver Scorecard", "yang memberi peringatan saat pengemudi melebihi batas kecepatan dan mencatat kinerjanya.")]),
   ("hr", None), ("p", "Hasilnya, PO Ladju dapat mengontrol konsumsi bahan bakar dan rute yang dilalui, serta memberi perkiraan waktu tiba (ETA) yang lebih akurat kepada penumpang.")],
   LADJU),
 CTA_F1, CTA_F2))

X.append(("GEN", "general", "General", 3, "Studi kasus PT Rekso Ratan Indonesia",
 "Kontraktor ini memakai dua solusi McEasy untuk armada dan pengemudinya.",
 ["Cara PT Rekso Ratan Indonesia mengawasi armada dari ponsel", "Cerita pengguna GPS dan TrackVision McEasy"],
 p("Dua minggu terakhir kami membahas cara menentukan prioritas dan memakai beberapa perangkat sekaligus. Kali ini, cerita dari PT Rekso Ratan Indonesia.", 20)
 + case("PT Rekso Ratan Indonesia", REKSO_GEN, REKSO),
 CTA_F1, CTA_F2))
