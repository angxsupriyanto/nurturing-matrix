import { parseId, pinUser, sleep, supa, readBody, SetupError } from "./_lib.js";

const MAX = 4000;
const clean = (v) => (typeof v === "string" ? v.slice(0, MAX) : "");

export default async function handler(req, res) {
  res.setHeader("cache-control", "no-store");
  try {
    if (req.method === "GET") {
      const rows = await supa("ideas?select=id,text,cta,cta2,updated_by,updated_at&order=id");
      return res.status(200).json(rows);
    }
    if (req.method === "POST") {
      const user = pinUser(req.headers["x-edit-pin"]);
      if (!user) { await sleep(600); return res.status(401).json({ error: "PIN salah" }); }
      const body = await readBody(req);
      const meta = parseId(body.id);
      if (!meta) return res.status(400).json({ error: "Kode tidak dikenal" });
      const text = clean(body.text), cta = clean(body.cta), cta2 = clean(body.cta2);
      if (!text.trim() && !cta.trim() && !cta2.trim()) {
        await supa(`ideas?id=eq.${encodeURIComponent(body.id)}`, { method: "DELETE" });
        return res.status(200).json({ ok: true, deleted: true });
      }
      const row = { id: body.id, text, cta, cta2, ...meta, updated_by: user, updated_at: new Date().toISOString() };
      await supa("ideas?on_conflict=id", { method: "POST", headers: { Prefer: "resolution=merge-duplicates,return=minimal" }, body: JSON.stringify(row) });
      return res.status(200).json({ ok: true });
    }
    res.setHeader("allow", "GET, POST");
    return res.status(405).json({ error: "Method not allowed" });
  } catch (e) {
    console.error(e, e.detail || "");
    return res.status(500).json({ error: e instanceof SetupError ? e.message : "Server error" });
  }
}
