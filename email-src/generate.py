"""Generator template email nurturing MQ (MQL -> SQL): GPS, Dashcam, Fuel Management, General.

Menulis file .mjml ke email-src/mjml/ lalu build.sh meng-compile-nya ke
public/email-templates/{KODE}-cta{1,2}.html. Kode mengikuti matriks:
{audience}-{seri}-{hardware}-{industri}, misalnya MQ-D-GPS-LOG atau MQ-E-FUL-TMB.
Konten GPS ada di file ini; Dashcam, Fuel, General di konten_dsc_ful_gen.py.
Penanda %%IMG_TOP%%, %%IMG_BOTTOM%%, %%CTA_END%%, %%SIGN_END%% dipakai email.html untuk
menyisipkan gambar dan menentukan bagian yang bisa diedit (body, CTA, tanda tangan); footer tidak bisa diedit.
Seri D = minggu 1 (kenali kebutuhan), E = minggu 2 (cara kerja), F = minggu 3 (studi kasus).
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "mjml")
os.makedirs(OUT, exist_ok=True)
LOGO = "https://www.mceasy.com/wp-content/uploads/2024/03/McEasy-Logo1.png"
F = "Roboto, Arial, Helvetica, sans-serif"
BLUE, RED = "#0D4694", "#E1251B"
TXT = f"font-family:{F};font-size:15px;line-height:1.6;color:#202124;"
LBL = f"font-family:{F};font-size:11px;font-weight:700;letter-spacing:1px;color:#5F6368;"
AS, QT = "https://www.mceasy.com/asesmen/general/", "https://www.mceasy.com/asesmen/general/quotation"

IND_CODE = {"logistik": "LOG", "transportasi": "BUS", "tambang": "TMB", "general": "GEN"}
SERIES = {1: "D", 2: "E", 3: "F"}
HW_LABEL = {"GPS": "GPS", "DSC": "Dashcam", "FUL": "Fuel Management", "GEN": "General"}
def code_of(ind, week, hw="GPS"): return f"MQ-{SERIES[week]}-{hw}-{IND_CODE[ind]}"
def utm(url, code, content):
    hw = code.split("-")[2].lower()
    return f"{url}?utm_source=zoho_campaigns&amp;utm_medium=email&amp;utm_campaign=nurturing_mq_{hw}&amp;utm_content={code}-{content}"

def head(title, preview):
    return f"""<mjml lang="id"><mj-head>
<mj-title>{title}</mj-title><mj-preview>{preview}</mj-preview>
<mj-font name="Roboto" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&amp;display=swap" />
<mj-attributes><mj-all font-family="{F}" />
<mj-text font-size="15px" line-height="1.65" color="#3C4043" padding="0 40px 16px 40px" />
<mj-section padding="0" />
<mj-class name="foot" font-size="12px" line-height="1.6" color="#5F6368" align="center" padding="0 40px 6px 40px" />
</mj-attributes>
<mj-style inline="inline">.foot a {{ color: #5F6368; text-decoration: underline; }}</mj-style>
</mj-head><mj-body background-color="#F1F3F4" width="600px">
<mj-section padding="32px 0 0 0"><mj-column><mj-spacer height="1px" /></mj-column></mj-section>
"""
END = """<mj-section padding="24px 0 32px 0"><mj-column>
<mj-text mj-class="foot" css-class="foot">Email ini dikirim oleh PT Otto Menara Globalindo (McEasy)<br />Jl. Cikini Raya No. 71, Menteng, Jakarta Pusat 10330<br />Sinarmas Land Plaza Lt. 8 Unit 801-803, Jl. Pemuda No. 60-70, Surabaya 60271</mj-text>
<mj-text mj-class="foot" css-class="foot" padding="6px 40px 0 40px"><a href="$[LI:UNSUBSCRIBE]$">Berhenti berlangganan</a> &middot; <a href="$[LI:UPDATEPROFILE]$">Perbarui profil</a> &middot; <a href="https://www.mceasy.com">mceasy.com</a></mj-text>
</mj-column></mj-section></mj-body></mjml>
"""
LOGO_BLOCK = f"""<mj-image src="{LOGO}" alt="McEasy" width="150px" align="center" padding="22px 40px 4px 40px" />
<mj-divider border-width="1px" border-color="#E8EAED" padding="0 40px 32px 40px" />"""
SIGN = '<mj-text padding="8px 40px 40px 40px">Salam,<br /><span style="color:#202124;font-weight:500;">Tim McEasy</span></mj-text>'

def p(t, pb=16): return f'<mj-text padding="0 40px {pb}px 40px">{t}</mj-text>'
def circ(inner, size=28):
    return f'<div style="width:{size}px;height:{size}px;line-height:{size}px;border-radius:{size//2}px;background:#E8EEF8;color:{BLUE};font-weight:700;font-size:{14 if size==28 else 12}px;text-align:center;font-family:Arial,sans-serif;">{inner}</div>'
def item(x):
    return f'<strong style="color:{BLUE};">{x[0]}</strong> {x[1]}' if isinstance(x, tuple) else x
def lst(items, numbered):
    rows = "".join(f'<tr><td width="40" valign="top" style="padding:0 0 14px 0;">{circ(i+1 if numbered else "&#10003;")}</td><td valign="top" style="{TXT}padding:3px 0 14px 0;">{item(t)}</td></tr>' for i,t in enumerate(items))
    return f'<mj-table padding="0 40px 6px 40px" width="100%" cellpadding="0" cellspacing="0">{rows}</mj-table>'
def panel(title, inner):
    return f"""<mj-text padding="0 40px 24px 40px"><table width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation" style="border-collapse:separate;"><tr><td style="background:#F8F9FA;border-radius:10px;padding:22px 12px 18px 12px;">
<div style="{LBL}padding:0 0 16px 8px;">{title}</div>{inner}</td></tr></table></mj-text>"""
def stop(name, status, left, right, ok):
    line = 'border-top:2px dashed #BDC1C6;'
    dot = f"background:{BLUE};border:2px solid {BLUE};" if ok else f"background:#FFFFFF;border:2px dashed {RED};"
    sc = BLUE if ok else RED
    return f"""<td width="33%" valign="top" align="center"><table width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation"><tr>
<td style="{line if left else ''}font-size:0;line-height:0;">&nbsp;</td><td width="18" style="padding:0;"><div style="width:14px;height:14px;border-radius:9px;{dot}"></div></td>
<td style="{line if right else ''}font-size:0;line-height:0;">&nbsp;</td></tr></table>
<div style="font-family:{F};font-size:12px;font-weight:700;letter-spacing:1px;color:#202124;padding-top:10px;">{name}</div>
<div style="font-family:{F};font-size:12px;line-height:1.4;color:{sc};padding:4px 6px 0 6px;">{status}</div></td>"""
def timeline(title, stops):
    tds = "".join(stop(n, s, i>0, i<2, ok) for i,(n,s,ok) in enumerate(stops))
    return panel(title, f'<table width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation"><tr>{tds}</tr></table>')
def stats(pairs, title="PEMASANGAN"):
    tds = "".join(f'<td width="50%" valign="top" style="padding:0 8px;"><div style="font-family:{F};font-size:26px;font-weight:700;color:{BLUE};line-height:1.2;">{b}</div><div style="font-family:{F};font-size:13px;line-height:1.45;color:#3C4043;padding-top:4px;">{s}</div></td>' for b,s in pairs)
    return panel(title, f'<table width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation"><tr>{tds}</tr></table>')
def case(name, blocks, link, link_text="Baca cerita lengkapnya"):
    out = ""
    for kind, v in blocks:
        if kind == "p": out += f'<div style="{TXT}padding-bottom:16px;">{v}</div>'
        elif kind == "label": out += f'<div style="{LBL}padding-bottom:8px;">{v}</div>'
        elif kind == "quote": out += f'<div style="{TXT}font-style:italic;color:{BLUE};border-left:3px solid {BLUE};padding:2px 0 2px 14px;margin-bottom:16px;">{v}</div>'
        elif kind == "big": out += f'<div style="padding:0 0 16px 0;"><div style="font-family:{F};font-size:40px;font-weight:700;color:{BLUE};line-height:1.1;">{v[0]}</div><div style="font-family:{F};font-size:14px;line-height:1.5;color:#3C4043;padding-top:2px;">{v[1]}</div></div>'
        elif kind == "hr": out += '<div style="border-top:1px solid #E0E3E7;margin:4px 0 16px 0;font-size:0;line-height:0;">&nbsp;</div>'
        elif kind == "list":
            rows = "".join(f'<tr><td width="30" valign="top" style="padding:0 0 10px 0;">{circ("&#10003;",22)}</td><td valign="top" style="{TXT}padding:1px 0 10px 0;">{item(t)}</td></tr>' for t in v)
            out += f'<table width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation" style="margin-bottom:6px;">{rows}</table>'
    return f"""<mj-text padding="0 40px 24px 40px"><table width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation" style="border-collapse:separate;"><tr><td style="background:#F8F9FA;border-radius:10px;padding:22px 22px 20px 22px;">
<div style="{LBL}">STUDI KASUS</div>
<div style="font-family:{F};font-size:18px;font-weight:700;color:#202124;padding:4px 0 18px 0;">{name}</div>
{out}<a href="{link}" style="font-family:{F};font-size:14px;font-weight:500;color:{BLUE};text-decoration:underline;">{link_text} &rarr;</a>
</td></tr></table></mj-text>"""

def email(title, preview, body, cta_text, label, href):
    return head(title, preview) + f"""<mj-wrapper background-color="#FFFFFF" border-radius="8px" padding="0">
<mj-section><mj-column>{LOGO_BLOCK}
<mj-text padding="0 40px 0 40px" line-height="1">%%IMG_TOP%%</mj-text>
<mj-text>Bapak/Ibu,</mj-text>
{body}
<mj-text padding="0 40px 0 40px" line-height="1">%%IMG_BOTTOM%%</mj-text>
</mj-column></mj-section>
<mj-section padding="0 40px"><mj-column background-color="#F1F5FB" border-radius="8px" padding="20px 0 4px 0">
<mj-text padding="0 24px 14px 24px" color="#202124">{cta_text}</mj-text>
<mj-button href="{href}" background-color="{RED}" color="#FFFFFF" font-size="15px" font-weight="500" border-radius="24px" inner-padding="12px 28px" align="left" padding="0 24px 16px 24px">{label}</mj-button>
</mj-column></mj-section>
<mj-section padding="24px 0 0 0"><mj-column><mj-text padding="0" line-height="1">%%CTA_END%%</mj-text>{SIGN}<mj-text padding="0" line-height="1">%%SIGN_END%%</mj-text></mj-column></mj-section>
</mj-wrapper>""" + END

# ---- Komponen tambahan (Dashcam, Fuel, General) ----
TBL = 'width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation"'
def rows(title, items, tag_w=118):
    """Panel baris: label biru di kiri, teks di kanan. items: [(label, teks)]."""
    tr = "".join(f'<tr><td width="{tag_w}" valign="top" style="padding:0 10px 16px 8px;"><div style="{LBL}color:{BLUE};padding-top:3px;">{a}</div></td><td valign="top" style="font-family:{F};font-size:14px;line-height:1.55;color:#202124;padding:0 8px 16px 0;">{b}</td></tr>' for a, b in items)
    return panel(title, f'<table {TBL}>{tr}</table>')
def hint(t): return f'<br /><span style="font-size:12px;color:#5F6368;">{t}</span>'
def compare(title, left, right):
    """Dua kolom. left/right: (label, [teks], gaya) dengan gaya 'known' (centang abu), 'gap' (tanya merah), 'need' (centang biru)."""
    mark = {"known": ("&#10003;", "#5F6368", "#E8EAED", "#5F6368"), "gap": ("?", RED, "#F6D3D1", RED), "need": ("&#10003;", BLUE, "#D2E3FC", BLUE)}
    def col(lab, items, kind):
        m, mc, bc, lc = mark[kind]
        its = "".join(f'<tr><td width="20" valign="top" style="font-family:Arial,sans-serif;font-size:13px;font-weight:700;color:{mc};padding:0 0 10px 0;">{m}</td><td valign="top" style="font-family:{F};font-size:13px;line-height:1.45;color:#3C4043;padding:0 0 10px 0;">{t}</td></tr>' for t in items)
        return f'<td width="50%" valign="top" style="padding:0 5px;"><table {TBL} style="border-collapse:separate;"><tr><td style="background:#FFFFFF;border:1px solid {bc};border-radius:8px;padding:14px 12px 6px 12px;"><div style="{LBL}color:{lc};padding-bottom:10px;">{lab}</div><table {TBL}>{its}</table></td></tr></table></td>'
    return panel(title, f'<table {TBL}><tr>{col(*left)}{col(*right)}</tr></table>')
def notif(head, sub, label="CONTOH NOTIFIKASI &middot; PLATFORM McEASY"):
    return f"""<mj-text padding="0 40px 24px 40px"><table {TBL} style="border-collapse:separate;"><tr><td style="background:#FFFFFF;border:1px solid #E8EAED;border-left:4px solid {RED};border-radius:8px;padding:14px 16px;">
<div style="{LBL}">{label}</div><div style="font-family:{F};font-size:15px;font-weight:700;color:#202124;padding:6px 0 2px 0;">{head}</div><div style="font-family:{F};font-size:13px;line-height:1.5;color:#5F6368;">{sub}</div></td></tr></table></mj-text>"""
def checklist(title, items):
    """Daftar dengan kotak centang kosong untuk diisi pembaca. items: teks atau (label, teks)."""
    box = '<div style="width:16px;height:16px;border:2px solid #9AA0A6;border-radius:4px;background:#FFFFFF;"></div>'
    tr = "".join(f'<tr><td width="32" valign="top" style="padding:2px 0 14px 8px;">{box}</td><td valign="top" style="font-family:{F};font-size:14px;line-height:1.55;color:#202124;padding:0 8px 14px 0;">{item(t)}</td></tr>' for t in items)
    return panel(title, f'<table {TBL}>{tr}</table>')

INSTALL_H1 = stats([("2-3 jam", "Waktu pemasangan per unit"), ("H+1", "Jadwal pemasangan tersedia untuk Jabodetabek dan Surabaya")])
CTA = {
 1: ("Form asesmen kami membantu memetakan kebutuhan tersebut dalam sekitar 2 menit. Setelah diisi, tim kami akan menghubungi Bapak/Ibu dengan rekomendasi solusi.", None),
 2: ("Untuk menentukan jumlah unit dan fitur yang dibutuhkan, Bapak/Ibu dapat mengisi asesmen singkat (sekitar 2 menit). Tim kami akan menghubungi dengan rekomendasi solusi.", None),
}
E = []  # (industri_key, industri_label, week, topic, preview, body, cta_asesmen, cta_penawaran)

# ---------------- LOGISTIK ----------------
E.append(("logistik","Logistik",1,"Admin melacak kiriman lewat telepon",
 "Satu telepon ke sopir terasa ringan, tetapi jika dikalikan dengan semua truk dalam sehari...",
 p("Pertanyaan &ldquo;barangnya sudah sampai mana?&rdquo; biasanya dijawab dengan menelepon sopir. Satu telepon terasa ringan, tetapi jika dikalikan dengan semua truk dalam sehari, banyak waktu admin terpakai di sini. Jawabannya pun sulit dibuktikan.",20)
 + timeline("POSISI KIRIMAN DALAM SATU PERJALANAN",[("GUDANG","Truk berangkat",True),("PERJALANAN","Posisi dicek lewat telepon sopir",False),("PELANGGAN","Waktu tiba dari keterangan sopir",False)])
 + p("Coba jawab tiga pertanyaan berikut untuk armada Bapak/Ibu:",14)
 + lst(["Berapa kali sehari admin menghubungi sopir hanya untuk menanyakan posisi?","Apakah keterlambatan pengiriman bisa dijelaskan dengan data, atau hanya berdasarkan keterangan sopir?","Apakah ada truk yang keluar dari rute rutin tanpa diketahui?"], True)
 + p("Jawaban atas pertanyaan ini menjadi dasar kebutuhan GPS tracker: titik muat dan bongkar yang perlu dipantau, rute yang menjadi acuan, dan jumlah unit.",24),
 CTA[1][0],
 "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis truk dan jumlah armada Bapak/Ibu."))
E.append(("logistik","Logistik",2,"Cara kerja GPS tracker di truk",
 "Gambaran GPS tracker McEasy saat sudah terpasang di truk Bapak/Ibu.",
 p("Minggu lalu kami membahas berapa banyak waktu admin yang terpakai untuk melacak kiriman. Berikut gambaran GPS tracker McEasy saat sudah terpasang di truk Bapak/Ibu.",18)
 + lst([("Geofence di gudang dan titik pelanggan.","Platform mengirim notifikasi saat truk masuk area."),("Riwayat perjalanan.","Rute yang dilalui setiap truk tersimpan dan dapat dibuka kembali saat pelanggan bertanya."),("Lokasi real-time.","Posisi semua truk terlihat di satu layar.")], False)
 + p("Dengan begitu, pertanyaan pelanggan dapat dijawab dari data, dan keterlambatan dapat dijelaskan dengan riwayat rute.",20)
 + INSTALL_H1,
 CTA[2][0],
 "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah truk yang dibutuhkan."))
E.append(("logistik","Logistik",3,"Studi kasus Chandra Ekajaya Logistik",
 "Contoh penerapan GPS tracker McEasy di Chandra Ekajaya Logistik.",
 p("Dua minggu terakhir kami membahas kebutuhan dan cara kerja GPS tracker di truk logistik. Kali ini, contoh penerapannya di Chandra Ekajaya Logistik.",20)
 + case("Chandra Ekajaya Logistik",[("label","KENDALA AWAL"),("p","Ada indikasi keterlambatan pengiriman, dan perusahaan belum bisa memberi jaminan keamanan barang kepada pelanggan."),
   ("label","SOLUSI YANG DITERAPKAN"),("list",[("Live View","untuk melihat posisi pengiriman secara real-time."),("Trip History","untuk membuka kembali riwayat perjalanan."),("Geofence","yang memberi notifikasi saat armada memasuki area pengiriman.")]),
   ("hr",None),("p","Hasilnya, Chandra Ekajaya Logistik lebih mudah memantau pengiriman, mendapat laporan efisiensi bahan bakar, serta meningkatkan kepuasan pelanggan dan kinerja pengemudi.")],
   "https://www.mceasy.com/studi-kasus/chandra-ekajaya-logistik/"),
 "Jika kondisi armada Bapak/Ibu serupa, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi yang sesuai.",
 "Jika Bapak/Ibu ingin membahas biaya untuk armada sendiri, tim kami dapat menyiapkan penawaran harga."))

# ---------------- TRANSPORTASI ----------------
E.append(("transportasi","Transportasi",1,"Semua pihak menelepon sopir bus",
 "Agen, penumpang, dan tim operasional sama-sama butuh posisi bus.",
 p("Dalam operasional bus, informasi posisi dibutuhkan banyak pihak: agen di terminal, penumpang yang menunggu, dan tim operasional yang mengatur jadwal. Tanpa sumber data yang sama, setiap pihak akhirnya menelepon sopir yang sedang mengemudi.",20)
 + timeline("POSISI BUS DALAM SATU TRAYEK",[("POOL","Bus berangkat",True),("TRAYEK","Posisi ditanya lewat telepon sopir",False),("TERMINAL","Agen dan penumpang menunggu kabar",False)])
 + p("Coba jawab tiga pertanyaan berikut:",14)
 + lst(["Bagaimana Bapak/Ibu mengetahui bus terlambat sebelum penumpang mengeluh?","Apakah ada bus yang keluar dari trayek tanpa diketahui?","Berapa lama waktu yang dibutuhkan untuk menjawab pertanyaan agen tentang posisi bus?"], True)
 + p("Dari jawaban ini, kebutuhan GPS tracker dapat dipetakan: trayek yang dipantau, terminal dan pool yang perlu ditandai, serta jumlah bus.",24),
 CTA[1][0],
 "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jumlah bus dan trayek Bapak/Ibu."))
E.append(("transportasi","Transportasi",2,"Cara kerja GPS tracker di bus",
 "Gambaran GPS tracker McEasy setelah terpasang di armada bus.",
 p("Minggu lalu kami membahas kebutuhan informasi posisi bus dari agen, penumpang, dan tim operasional. Berikut gambaran GPS tracker McEasy setelah terpasang di armada bus.",18)
 + lst(["Lokasi real-time setiap bus di satu layar.","Geofence terminal dan pool, dengan notifikasi saat bus masuk area.","Riwayat rute untuk mengevaluasi ketepatan jadwal tiap trayek."], False)
 + p("Tim operasional dapat menjawab pertanyaan agen langsung dari data, tanpa perlu menelepon sopir yang sedang mengemudi.",20)
 + INSTALL_H1,
 CTA[2][0],
 "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah bus yang dibutuhkan."))
E.append(("transportasi","Transportasi",3,"Studi kasus PO Ladju",
 "Contoh penerapan fleet management McEasy di PO Ladju.",
 p("Dua minggu terakhir kami membahas kebutuhan dan cara kerja GPS tracker di armada bus. Kali ini, contoh dari operator bus yang sudah menerapkannya.",20)
 + case("PO Ladju",[("p","PO Ladju menggunakan fleet management McEasy untuk meningkatkan efisiensi dan keamanan armadanya."),
   ("label","KENDALA AWAL"),("p","PO Ladju mengoperasikan 50 bus untuk rute Surabaya sampai Denpasar. Karena operasionalnya masih manual, armada sulit dipantau dan kontrol atas armada masih minim."),
   ("label","SOLUSI YANG DITERAPKAN"),("list",[("GPS tracker","untuk memantau posisi dan status setiap bus secara real-time, 24 jam."),("Sensor bahan bakar iFuel","untuk mencatat konsumsi dan lokasi pengisian BBM."),("iBuzzer dan Driver Scorecard","yang memberi peringatan saat pengemudi melebihi batas kecepatan dan mencatat kinerjanya.")]),
   ("hr",None),("p","Hasilnya, PO Ladju dapat mengontrol konsumsi bahan bakar dan rute yang dilalui, serta memberi perkiraan waktu tiba (ETA) yang lebih akurat kepada penumpang.")],
   "https://www.mceasy.com/blog/studi-kasus/ladju/"),
 "Jika kondisi armada Bapak/Ibu serupa, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi yang sesuai.",
 "Jika Bapak/Ibu ingin membahas biaya untuk armada sendiri, tim kami dapat menyiapkan penawaran harga."))

# ---------------- TAMBANG ----------------
E.append(("tambang","Tambang",1,"Tiga pertanyaan untuk armada tambang",
 "Berapa unit yang posisinya bisa Bapak/Ibu pastikan saat ini juga?",
 p("Di area tambang, dump truck dan alat berat bekerja tersebar dari pit sampai port. Laporan posisi biasanya baru masuk lewat radio atau rekap akhir shift, sehingga keputusan di lapangan sering diambil tanpa data terbaru.",20)
 + timeline("POSISI UNIT DALAM SATU SHIFT",[("PIT","Update lewat radio",True),("HAULING","Posisi tidak terpantau",False),("PORT","Masuk di rekap akhir shift",False)])
 + p("Sebelum memilih perangkat, coba jawab tiga pertanyaan berikut:",14)
 + lst(["Berapa unit yang posisinya bisa Bapak/Ibu pastikan saat ini juga?","Berapa lama unit berhenti di satu titik dalam satu shift?","Apakah ada unit yang bergerak di luar jam operasional atau di luar area kerja?"], True)
 + p("Jika salah satunya sulit dijawab, armada Bapak/Ibu membutuhkan pemantauan yang lebih rapat. Langkah berikutnya adalah memetakan rute hauling, area yang perlu dibatasi, dan jumlah unit yang perlu dipantau.",24),
 CTA[1][0],
 "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis unit dan jumlah armada Bapak/Ibu."))
E.append(("tambang","Tambang",2,"Cara kerja GPS tracker di unit tambang",
 "Gambaran GPS tracker McEasy saat sudah terpasang di dump truck dan alat berat.",
 p("Minggu lalu kami membahas cara memetakan kebutuhan pemantauan unit tambang. Kali ini, gambaran GPS tracker McEasy saat sudah terpasang di dump truck dan alat berat.",16)
 + p("Yang dapat dipantau dari platform McEasy:",14)
 + lst(["Lokasi setiap unit secara real-time.","Riwayat rute, serta geofence untuk area pit, jalan hauling, dan port.","Mesin dapat dimatikan dari jarak jauh, misalnya untuk unit yang bergerak di luar jam operasional."], False)
 + p("Area tambang sering memiliki sinyal lemah. Saat itu terjadi, data disimpan di memori perangkat dan dikirim ke platform begitu sinyal kembali, sehingga riwayat perjalanan tetap lengkap. Platform juga memberi notifikasi saat sinyal GPS lemah.",20)
 + timeline("SAAT SINYAL DI AREA TAMBANG LEMAH",[("SINYAL LEMAH","Perangkat tetap merekam",False),("TERSIMPAN","Data di memori perangkat",True),("TERKIRIM","Riwayat rute tetap lengkap",True)])
 + p("Pemasangan membutuhkan sekitar 2-3 jam per unit. Jadwalnya dapat didiskusikan bersama tim kami agar sesuai dengan pola shift di lokasi Bapak/Ibu.",24),
 CTA[2][0],
 "Jika fitur dan cara kerjanya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))
E.append(("tambang","Tambang",3,"Studi kasus PT Rekso Ratan Indonesia",
 "Cerita dari pelanggan yang mengelola armada di banyak lokasi kerja.",
 p("Dua minggu terakhir kami membahas kebutuhan dan cara kerja GPS tracker di unit tambang. Kali ini, cerita dari pelanggan yang juga mengelola armada di banyak lokasi kerja.",20)
 + case("PT Rekso Ratan Indonesia",[("p","PT Rekso Ratan Indonesia adalah kontraktor yang melayani kebersihan kota, kawasan industri, permukiman, dan acara di lapangan. Untuk menjaga kualitas layanannya, perusahaan ini memasang GPS dan TrackVision dari McEasy."),
   ("hr",None),("p","Menurut Project Manager-nya, Febry Razzaq Triputra, seluruh armada kini dapat dikontrol dari ponsel. TrackVision juga membantu tim memantau perilaku pengemudi dari jarak jauh.")],
   "https://www.mceasy.com/blog/studi-kasus/success-story-pengguna-mceasy/"),
 "Jika kondisi armada Bapak/Ibu serupa, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi sesuai kebutuhan di lokasi tambang.",
 "Jika Bapak/Ibu ingin membahas biaya untuk armada sendiri, tim kami dapat menyiapkan penawaran harga."))

# ---------------- GENERAL ----------------
E.append(("general","General",1,"Tiga tanda armada perlu GPS tracker",
 "Sebelum memilih GPS tracker, pastikan dulu masalah apa yang ingin diselesaikan.",
 p("Sebelum memilih GPS tracker, ada baiknya memastikan dulu masalah apa yang ingin diselesaikan. Tiga kondisi berikut dapat dijadikan acuan:",14)
 + lst(["Unit tidak terpantau setelah keluar dari pool.","Unit dipakai di luar keperluan atau di luar jam kerja.","Ada risiko unit hilang atau dicuri."], True)
 + p("Jika salah satunya terjadi di armada Bapak/Ibu, langkah berikutnya adalah mencatat jenis kendaraan, jumlah unit, dan area operasinya. Data ini menjadi dasar memilih fitur yang tepat, misalnya lokasi real-time, riwayat rute dan geofence, atau mematikan mesin dari jarak jauh.",24),
 CTA[1][0],
 "Jika gambaran kebutuhannya sudah ada, tim kami dapat menyiapkan penawaran harga sesuai jenis kendaraan dan jumlah armada Bapak/Ibu."))
E.append(("general","General",2,"Cara GPS tracker mengatasinya",
 "Cara GPS tracker McEasy membantu mengatasi tiga kondisi tersebut.",
 p("Minggu lalu kami membahas tiga kondisi yang menandakan armada perlu GPS tracker. Berikut cara GPS tracker McEasy membantu mengatasinya.",18)
 + lst([("Unit tidak terpantau.","Lokasi setiap unit terlihat secara real-time di platform McEasy."),("Unit dipakai di luar keperluan.","Riwayat rute dan geofence menunjukkan kapan unit keluar dari area atau jalur yang ditentukan."),("Risiko unit hilang.","Mesin dapat dimatikan dari jarak jauh.")], False)
 + INSTALL_H1,
 CTA[2][0],
 "Jika fitur dan jadwal pemasangannya sudah sesuai, Bapak/Ibu dapat meminta penawaran harga untuk jumlah unit yang dibutuhkan."))
E.append(("general","General",3,"Studi kasus CV Anugrah Mandiri",
 "Cerita CV Anugrah Mandiri, dari telepon satu per satu ke pemantauan real-time.",
 p("Dua minggu terakhir kami membahas tanda-tanda armada perlu GPS tracker dan cara kerjanya. Kali ini, cerita dari CV Anugrah Mandiri.",20)
 + case("CV Anugrah Mandiri",[("p","Perusahaan di Sentul, Bogor, ini mengirim air minum, air laut, dan air mineral sejak tahun 2000. Sebelumnya, semua dikelola manual. Posisi truk dan sopir hanya bisa diketahui lewat telepon satu per satu, dan laporan lokasi dari sopir tidak selalu sesuai kenyataan."),
   ("p","Pemilik kemudian memakai VSMS McEasy. Posisi setiap truk kini terlihat secara real-time selama 24 jam, dan tampilan lokasinya juga dapat dibagikan kepada pelanggan."),
   ("hr",None),("p","Hasilnya, pemilik dapat memeriksa armada langsung dari ponsel. Dalam kata-katanya sendiri:"),
   ("quote","&ldquo;Sekarang sejak memakai VSMS, saya lebih gampang mengontrol mobil.&rdquo;")],
   "https://www.mceasy.com/blog/studi-kasus/kisah-bisnis-sukses-anugrah-mandiri-kurangi-masalah-driver/"),
 "Jika kondisi armada Bapak/Ibu serupa, isi asesmen singkat agar tim kami dapat menyiapkan rekomendasi yang sesuai.",
 "Jika Bapak/Ibu ingin membahas biaya untuk armada sendiri, tim kami dapat menyiapkan penawaran harga."))

# GPS: (industri_key, label, minggu, topik, preview, body, cta1, cta2). Hardware lain dari konten_dsc_ful_gen.py.
ALL = [("GPS", ind, lab, w, topic, pv, [], body, ca, cp) for ind, lab, w, topic, pv, body, ca, cp in E]
exec(open(os.path.join(HERE, "konten_dsc_ful_gen.py"), encoding="utf-8").read())
ALL += X

LINK = re.compile(r'href="(https://www\.mceasy\.com/(?!asesmen)[^"?]+)"')
manifest = []
for hw, ind, lab, w, topic, pv, subjects, body, ca, cp in ALL:
    code = code_of(ind, w, hw)
    b = LINK.sub(lambda m: f'href="{utm(m.group(1), code, "studi-kasus")}"', body)
    for n, txt, label, url in [(1, ca, "Isi Asesmen Armada", AS), (2, cp, "Minta Penawaran Harga", QT)]:
        name = f"{code}-cta{n}"
        with open(os.path.join(OUT, f"{name}.mjml"), "w") as f:
            f.write(email(f"Email {lab} - {HW_LABEL[hw]} - Seri {SERIES[w]}", pv, b, txt, label, utm(url, code, f"cta{n}")))
        manifest.append(dict(code=code, cta=n, file=f"{name}.html", industri=lab, ind=IND_CODE[ind], series=SERIES[w], hw=hw, topic=topic, preview=pv, subjects=subjects))
codes = [m["code"] for m in manifest]
dup = {c for c in codes if codes.count(c) != 2}
assert not dup, f"kode ganda/kurang: {dup}"
with open(os.path.join(HERE, "manifest.json"), "w") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)
print(len(manifest), "template ditulis ke", OUT)
