import { pinUser, sleep, supa, readBody, SetupError } from "./_lib.js";

// Riwayat versi teks pesan WhatsApp (tabel wa_copy_versions).
//   GET                -> versi terbaru per pesan
//   GET ?key=KUNCI     -> riwayat pesan itu (terbaru dulu, maks 50)
//   POST {key, text, note}   (butuh PIN) -> simpan sebagai versi baru
// key = kode topik + varian CTA, misalnya MQ-D-GPS-LOG-cta1. text kosong = kembali ke teks awal dari CSV.
const KEY = /^MQ-[DEF]-(GPS|DSC|FUL|GEN)-(TMB|LOG|BUS|GEN)-cta[12]$/;
const MAX = 1024;

export default async function handler(req, res) {
  res.setHeader("cache-control", "no-store");
  try {
    if (req.method === "GET") {
      const key = typeof req.query?.key === "string" ? req.query.key : new URL(req.url, "http://x").searchParams.get("key");
      if (key) {
        if (!KEY.test(key)) return res.status(400).json({ error: "Kunci tidak valid" });
        const rows = await supa(`wa_copy_versions?select=id,key,text,note,created_by,created_at&key=eq.${key}&order=id.desc&limit=50`);
        return res.status(200).json(rows);
      }
      const rows = await supa("wa_copy_versions?select=id,key,text,note,created_by,created_at&order=id.desc&limit=5000");
      const latest = {};
      for (const r of rows || []) if (!latest[r.key]) latest[r.key] = r;
      return res.status(200).json(Object.values(latest));
    }
    if (req.method === "POST") {
      const user = pinUser(req.headers["x-edit-pin"]);
      if (!user) { await sleep(600); return res.status(401).json({ error: "PIN salah" }); }
      const body = await readBody(req);
      if (typeof body.key !== "string" || !KEY.test(body.key)) return res.status(400).json({ error: "Kunci tidak valid" });
      if (typeof body.text !== "string") return res.status(400).json({ error: "Teks tidak valid" });
      const text = body.text.replace(/\r\n?/g, "\n").replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, "").trim();
      if (text.length > MAX) return res.status(400).json({ error: `Teks lebih dari ${MAX} karakter` });
      const row = {
        key: body.key, text,
        note: typeof body.note === "string" ? body.note.replace(/[\r\n]+/g, " ").slice(0, 200) : "",
        created_by: user
      };
      const saved = await supa("wa_copy_versions?select=id,key,text,note,created_by,created_at", { method: "POST", headers: { Prefer: "return=representation" }, body: JSON.stringify(row) });
      return res.status(200).json(Array.isArray(saved) ? saved[0] : saved);
    }
    res.setHeader("allow", "GET, POST");
    return res.status(405).json({ error: "Method not allowed" });
  } catch (e) {
    console.error(e, e.detail || "");
    const msg = e instanceof SetupError ? e.message.replace(/Tabel ideas belum ada: jalankan supabase\/schema\.sql/, "Tabel wa_copy_versions belum ada: jalankan supabase/wa_copy.sql") : "Server error";
    return res.status(500).json({ error: msg });
  }
}
