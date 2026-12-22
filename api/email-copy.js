import { pinOk, sleep, supa, readBody, SetupError } from "./_lib.js";

// Riwayat versi copy email (tabel email_copy_versions).
//   GET                 -> versi terbaru per kode
//   GET ?code=KODE      -> riwayat kode itu (terbaru dulu, maks 50)
//   POST {code, edits, note, by}   (butuh PIN) -> simpan sebagai versi baru
// edits = { body: [...], sign: [...], cta1: [...], cta2: [...] }, tiap item { i, orig, html }.
const CODE = /^(NL|MQ)-[A-F]-(GPS|DSC|FUL|OBD|MDV|GEN)-(TMB|LOG|BUS|GEN)$/;
const PARTS = ["body", "sign", "cta1", "cta2"];
const INLINE = new Set(["b", "strong", "i", "em", "u", "br", "a", "span", "font", "sup", "sub", "small"]);

function htmlOk(h) {
  if (typeof h !== "string" || h.length > 6000) return false;
  if (/\son[a-z]+\s*=|<!--|<\?/i.test(h)) return false;
  if (/\s(href|src)\s*=\s*["']?\s*(javascript|data|vbscript):/i.test(h)) return false;
  for (const m of h.matchAll(/<\/?\s*([a-z0-9]+)/gi)) if (!INLINE.has(m[1].toLowerCase())) return false;
  return true;
}
function cleanEdits(e) {
  if (!e || typeof e !== "object" || Array.isArray(e)) return null;
  const out = {};
  for (const part of PARTS) {
    const list = e[part];
    if (list == null) continue;
    if (!Array.isArray(list) || list.length > 300) return null;
    const items = [];
    for (const it of list) {
      if (!it || !Number.isInteger(it.i) || it.i < 0 || it.i > 1000) return null;
      if (typeof it.orig !== "string" || it.orig.length > 3000 || !htmlOk(it.html)) return null;
      items.push({ i: it.i, orig: it.orig, html: it.html });
    }
    if (items.length) out[part] = items;
  }
  return out;
}

export default async function handler(req, res) {
  res.setHeader("cache-control", "no-store");
  try {
    if (req.method === "GET") {
      const code = typeof req.query?.code === "string" ? req.query.code : new URL(req.url, "http://x").searchParams.get("code");
      if (code) {
        if (!CODE.test(code)) return res.status(400).json({ error: "Kode tidak valid" });
        const rows = await supa(`email_copy_versions?select=id,code,edits,note,created_by,created_at&code=eq.${code}&order=id.desc&limit=50`);
        return res.status(200).json(rows);
      }
      const rows = await supa("email_copy_versions?select=id,code,edits,note,created_by,created_at&order=id.desc&limit=5000");
      const latest = {};
      for (const r of rows || []) if (!latest[r.code]) latest[r.code] = r;
      return res.status(200).json(Object.values(latest));
    }
    if (req.method === "POST") {
      if (!pinOk(req.headers["x-edit-pin"])) { await sleep(600); return res.status(401).json({ error: "PIN salah" }); }
      const body = await readBody(req);
      if (typeof body.code !== "string" || !CODE.test(body.code)) return res.status(400).json({ error: "Kode tidak valid" });
      const edits = cleanEdits(body.edits);
      if (!edits) return res.status(400).json({ error: "Isi copy ditolak: hanya teks dan format sederhana (tebal, miring, link) yang diizinkan" });
      const row = {
        code: body.code, edits,
        note: typeof body.note === "string" ? body.note.replace(/[\r\n]+/g, " ").slice(0, 200) : "",
        created_by: typeof body.by === "string" ? body.by.slice(0, 60) : ""
      };
      const saved = await supa("email_copy_versions?select=id,code,edits,note,created_by,created_at", { method: "POST", headers: { Prefer: "return=representation" }, body: JSON.stringify(row) });
      return res.status(200).json(Array.isArray(saved) ? saved[0] : saved);
    }
    res.setHeader("allow", "GET, POST");
    return res.status(405).json({ error: "Method not allowed" });
  } catch (e) {
    console.error(e, e.detail || "");
    const msg = e instanceof SetupError ? e.message.replace(/Tabel ideas belum ada: jalankan supabase\/schema\.sql/, "Tabel email_copy_versions belum ada: jalankan supabase/email_copy.sql") : "Server error";
    return res.status(500).json({ error: msg });
  }
}
