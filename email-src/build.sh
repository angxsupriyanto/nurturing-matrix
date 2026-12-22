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
