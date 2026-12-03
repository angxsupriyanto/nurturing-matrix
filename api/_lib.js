import { timingSafeEqual } from "node:crypto";

const AUD = { NL: ["A", "B", "C"], MQ: ["D", "E", "F"] };
const HW = ["GPS", "DSC", "FUL", "OBD", "MDV", "GEN"];
const IND = ["TMB", "LOG", "BUS", "GEN"];

export function parseId(id) {
  if (typeof id !== "string") return null;
  const p = id.split("-");
  if (p.length === 2 && AUD[p[0]] && AUD[p[0]].includes(p[1])) {
    return { kind: "series", aud: p[0], series: p[1], hw: "", ind: "" };
  }
  if (p.length === 4 && AUD[p[0]] && AUD[p[0]].includes(p[1]) && HW.includes(p[2]) && IND.includes(p[3])) {
    return { kind: "slot", aud: p[0], series: p[1], hw: p[2], ind: p[3] };
  }
  return null;
}

export function pinOk(given) {
  const want = process.env.EDIT_PIN || "";
  if (!want || typeof given !== "string") return false;
  const a = Buffer.from(given), b = Buffer.from(want);
  return a.length === b.length && timingSafeEqual(a, b);
}

export class SetupError extends Error {
  constructor(message, detail) { super(message); this.detail = detail; }
}

// Jenis kunci, tanpa membocorkan isinya.
function keyKind(k) {
  if (k.startsWith("sb_secret_")) return "secret";
  if (k.startsWith("sb_publishable_")) return "publik";
  try {
    const role = JSON.parse(Buffer.from(k.split(".")[1], "base64url").toString()).role;
    if (role === "service_role") return "service_role";
    if (role === "anon" || role === "authenticated") return "publik";
  } catch {}
  return "tidak dikenal";
}

export const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export async function supa(path, init = {}) {
  const url = process.env.SUPABASE_URL, key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !key) throw new SetupError("Environment variable SUPABASE_URL atau SUPABASE_SERVICE_ROLE_KEY belum diisi di Vercel, atau belum di-redeploy setelah diisi.");
  const base = url.trim().replace(/\/+$/, "").replace(/\/rest\/v1$/, "");
  const k = key.trim();
  let res;
  try {
    res = await fetch(`${base}/rest/v1/${path}`, {
    ...init,
      headers: {
        apikey: k,
        // Kunci format baru (sb_secret_...) cukup lewat header apikey; kunci lama (JWT) juga lewat Authorization.
        ...(k.startsWith("sb_") ? {} : { Authorization: `Bearer ${k}` }),
        "content-type": "application/json",
        ...(init.headers || {}),
      },
    });
  } catch (e) {
    throw new SetupError("Tidak bisa menghubungi Supabase. Periksa SUPABASE_URL (contoh: https://abcd.supabase.co).");
  }
  if (!res.ok) {
    const detail = await res.text();
    let info = {}; try { info = JSON.parse(detail); } catch {}
    const msg = String(info.message || info.msg || "").slice(0, 200);
    let hint = `Supabase menjawab ${res.status}${info.code ? " [" + info.code + "]" : ""}${msg ? ": " + msg : ""}.`;
    const kind = keyKind(k);
    if (kind === "publik") hint += " Kunci yang terpasang adalah kunci publik (anon / publishable). Ganti SUPABASE_SERVICE_ROLE_KEY dengan service_role / secret key, lalu Redeploy.";
    else if (info.code === "42501" || /permission denied/i.test(msg)) hint += " Kunci sudah benar (" + kind + "), tapi tabel belum diberi izin: jalankan bagian GRANT di supabase/schema.sql.";
    else if (res.status === 401 || res.status === 403) hint += " Kunci ditolak: pastikan SUPABASE_SERVICE_ROLE_KEY berisi service_role / secret key (bukan anon / publishable key).";
    else if (res.status === 404 || /relation .* does not exist|Could not find the table/i.test(detail)) hint += " Tabel ideas belum ada: jalankan supabase/schema.sql di SQL Editor.";
    throw new SetupError(hint, detail);
  }
  const text = await res.text();
  return text ? JSON.parse(text) : null;
}

export async function readBody(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string") return JSON.parse(req.body || "{}");
  let raw = "";
  for await (const chunk of req) raw += chunk;
  return JSON.parse(raw || "{}");
}
