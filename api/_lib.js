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

export const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export async function supa(path, init = {}) {
  const url = process.env.SUPABASE_URL, key = process.env.SUPABASE_SERVICE_ROLE_KEY;
  if (!url || !key) throw new Error("SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY belum diset");
  const res = await fetch(`${url.replace(/\/$/, "")}/rest/v1/${path}`, {
    ...init,
    headers: { apikey: key, Authorization: `Bearer ${key}`, "content-type": "application/json", ...(init.headers || {}) },
  });
  if (!res.ok) throw new Error(`Supabase ${res.status}: ${await res.text()}`);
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
