import { pinUser, sleep, supa, readBody, SetupError } from "./_lib.js";

// Pengaturan direktori email yang dipakai bersama tim:
//   "links"                      -> { asesmen, penawaran }   URL dasar tombol CTA 1 dan CTA 2
//   "img:MQ-D-GPS-LOG-cta1"      -> { top: {url, alt}, bottom: {url, alt} }   gambar per template
//   "meta:MQ-D-GPS-LOG-cta1"     -> { subject, status }   status: draft | siap | aktif
//   "wa:MQ-D-GPS-LOG-cta1"       -> { status, image, label1, btn2off, btn2: {label, url} }   pesan WhatsApp
const KEY = /^(links|(img|meta|wa):(NL|MQ)-[A-F]-(GPS|DSC|FUL|OBD|MDV|GEN)-(TMB|LOG|BUS|GEN)-cta[12])$/;
const MAX_ITEMS = 100;
const isUrl = (v) => typeof v === "string" && v.length <= 1000 && /^https?:\/\/([a-z0-9-]+\.)+[a-z]{2,}(:\d+)?([\/?#][^\s"'<>]*)?$/i.test(v);
const STATUS = ["draft", "siap", "aktif"];

function cleanValue(key, v) {
  if (!v || typeof v !== "object" || Array.isArray(v)) return null;
  const out = {};
  if (key.startsWith("meta:")) {
    if (v.subject != null && typeof v.subject !== "string") return null;
    if (v.status != null && !STATUS.includes(v.status)) return null;
    const subject = (v.subject || "").replace(/[\r\n\t]+/g, " ").trim().slice(0, 200);
    if (subject) out.subject = subject;
    if (v.status && v.status !== "draft") out.status = v.status;
    return out;
  }
  if (key.startsWith("wa:")) {
    if (v.status != null && !STATUS.includes(v.status)) return null;
    if (v.status && v.status !== "draft") out.status = v.status;
    if (v.image != null && v.image !== "") { if (!isUrl(v.image)) return null; out.image = v.image; }
    const label = (x) => typeof x === "string" ? x.replace(/[\r\n\t]+/g, " ").trim().slice(0, 25) : "";
    if (v.label1 != null && typeof v.label1 !== "string") return null;
    if (label(v.label1)) out.label1 = label(v.label1);
    if (v.btn2off === true) out.btn2off = true;
    else if (v.btn2 != null) {
      if (typeof v.btn2 !== "object" || Array.isArray(v.btn2) || !isUrl(v.btn2.url) || !label(v.btn2.label)) return null;
      out.btn2 = { label: label(v.btn2.label), url: v.btn2.url };
    }
    return out;
  }
  if (key === "links") {
    for (const k of ["asesmen", "penawaran"]) {
      if (v[k] == null || v[k] === "") continue;
      if (!isUrl(v[k])) return null;
      out[k] = v[k];
    }
    return out;
  }
  for (const s of ["top", "bottom"]) {
    const x = v[s];
    if (x == null) continue;
    if (typeof x !== "object" || (x.url && !isUrl(x.url))) return null;
    if (x.url) out[s] = { url: x.url, alt: typeof x.alt === "string" ? x.alt.slice(0, 200) : "" };
  }
  return out;
}

export default async function handler(req, res) {
  res.setHeader("cache-control", "no-store");
  try {
    if (req.method === "GET") {
      const rows = await supa("email_settings?select=key,value,updated_by,updated_at&order=key");
      return res.status(200).json(rows);
    }
    if (req.method === "POST") {
      const user = pinUser(req.headers["x-edit-pin"]);
      if (!user) { await sleep(600); return res.status(401).json({ error: "PIN salah" }); }
      const body = await readBody(req);
      const items = Array.isArray(body.items) ? body.items : [];
      if (!items.length || items.length > MAX_ITEMS) return res.status(400).json({ error: "Isian kosong atau terlalu banyak" });
      const by = user;
      const now = new Date().toISOString();
      const upserts = [], deletes = [];
      for (const it of items) {
        if (!it || typeof it.key !== "string" || !KEY.test(it.key)) return res.status(400).json({ error: "Kunci tidak dikenal" });
        const value = cleanValue(it.key, it.value);
        if (!value) return res.status(400).json({ error: "Nilai tidak valid (URL harus diawali http:// atau https://)" });
        if (Object.keys(value).length) upserts.push({ key: it.key, value, updated_by: by, updated_at: now });
        else deletes.push(it.key);
      }
      if (upserts.length) {
        await supa("email_settings?on_conflict=key", { method: "POST", headers: { Prefer: "resolution=merge-duplicates,return=minimal" }, body: JSON.stringify(upserts) });
      }
      if (deletes.length) {
        const list = deletes.map((k) => '"' + k + '"').join(",");
        await supa("email_settings?key=in.(" + encodeURIComponent(list) + ")", { method: "DELETE" });
      }
      return res.status(200).json({ ok: true, saved: upserts.length, deleted: deletes.length });
    }
    res.setHeader("allow", "GET, POST");
    return res.status(405).json({ error: "Method not allowed" });
  } catch (e) {
    console.error(e, e.detail || "");
    const msg = e instanceof SetupError ? e.message.replace("Tabel ideas belum ada: jalankan supabase/schema.sql", "Tabel email_settings belum ada: jalankan supabase/email_settings.sql") : "Server error";
    return res.status(500).json({ error: msg });
  }
}
