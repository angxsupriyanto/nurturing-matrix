"""Bangun public/wa-messages.json dari wa.csv (pesan WA nurturing MQ).

Kolom CSV: Kode, Pesan WA CTA 1 (belum kontak sales), Pesan WA CTA 2 (sudah kontak sales), Catatan.
Kode FMS di CSV disamakan dengan FUL (kode di matriks dan email).
Link studi kasus untuk tombol kedua seri F diambil dari template email seri F yang sama.
"""
import csv, json, re, os

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "..", "public", "email-templates")
OUT = os.path.join(HERE, "..", "public", "wa-messages.json")
CODE = re.compile(r"^MQ-[DEF]-(GPS|DSC|FUL|GEN)-(TMB|LOG|BUS|GEN)$")

def case_url(code):
    p = os.path.join(TPL, code + "-cta1.html")
    if not os.path.exists(p):
        return ""
    m = re.search(r'href="(https://www\.mceasy\.com/[^"?]+)\?[^"]*utm_content=' + re.escape(code) + r'-studi-kasus', open(p, encoding="utf-8").read())
    return m.group(1) if m else ""

out = {}
with open(os.path.join(HERE, "wa.csv"), encoding="utf-8") as f:
    rows = list(csv.reader(f))
for r in rows[1:]:
    if not r or not r[0].strip():
        continue
    code = r[0].strip().replace("-FMS-", "-FUL-")
    assert CODE.match(code), code
    t1, t2 = r[1].strip(), r[2].strip()
    assert t1 and t2 and len(t1) <= 1024 and len(t2) <= 1024, code
    item = {"cta1": t1, "cta2": t2}
    if len(r) > 3 and r[3].strip():
        item["note"] = r[3].strip()
    if code.startswith("MQ-F-"):
        u = case_url(code)
        assert u, "link studi kasus tidak ditemukan untuk " + code
        item["case"] = u
    out[code] = item

assert len(out) == 48, len(out)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("wa-messages.json:", len(out), "kode,", 2 * len(out), "pesan")
