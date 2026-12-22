import { pinUser, sleep, readBody } from "./_lib.js";

export default async function handler(req, res) {
  res.setHeader("cache-control", "no-store");
  if (req.method !== "POST") return res.status(405).json({ error: "Method not allowed" });
  let body = {};
  try { body = await readBody(req); } catch { return res.status(400).json({ error: "Body tidak valid" }); }
  const name = pinUser(body.pin);
  if (name) return res.status(200).json({ ok: true, name });
  await sleep(600);
  return res.status(401).json({ ok: false });
}
