#!/usr/bin/env bash
# Bangun ulang semua template email. Butuh Python 3 dan Node 20+.
# Jalankan dari folder email-src:  ./build.sh
set -euo pipefail
cd "$(dirname "$0")"
python3 generate.py
npm install --no-audit --no-fund >/dev/null
mkdir -p ../public/email-templates
for f in mjml/*.mjml; do
  n=$(basename "$f" .mjml)
  npx mjml "$f" -o "../public/email-templates/$n.html" --config.minify=true --config.validationLevel=strict
done
echo "Selesai: $(ls ../public/email-templates | wc -l) template di public/email-templates/"
# Perbarui daftar template (DATA) di direktori email.
python3 - <<'PY'
import json, re
m = json.load(open("manifest.json"))
p = "../public/email.html"; s = open(p).read()
s2, n = re.subn(r"^  var DATA = .*;$", lambda _: "  var DATA = " + json.dumps(m, ensure_ascii=False, separators=(",", ":")) + ";", s, count=1, flags=re.M)
assert n == 1, "baris var DATA tidak ditemukan di email.html"
open(p, "w").write(s2)
print("email.html: DATA diperbarui,", len(m), "template")
PY
# Pesan WhatsApp (wa.csv -> public/wa-messages.json). Butuh template email seri F untuk link studi kasus.
python3 wa_build.py
