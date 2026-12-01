// يسحب إحصائيات رجال الفجر من GoatCounter ويحفظها مشفّرة في stats.enc.json
// يعمل داخل GitHub Actions — المتغيرات: GC_TOKEN (مفتاح GoatCounter) و DASH_PASS (كلمة سر اللوحة)
import { webcrypto as crypto, createHash } from 'node:crypto';
import { readFileSync, writeFileSync, existsSync } from 'node:fs';

const SITE = 'rijal-alfajr';
const API = process.env.GC_API || `https://${SITE}.goatcounter.com/api/v0`;
const { GC_TOKEN, DASH_PASS } = process.env;
if (!GC_TOKEN || !DASH_PASS) { console.error('GC_TOKEN أو DASH_PASS غير موجود في Secrets'); process.exit(1); }

const sleep = ms => new Promise(r => setTimeout(r, ms));
async function api(path, params) {
  for (let attempt = 0; attempt < 4; attempt++) {
    const r = await fetch(`${API}${path}?${new URLSearchParams(params)}`, { headers: { Authorization: `Bearer ${GC_TOKEN}`, 'Content-Type': 'application/json' } });
    if (r.status === 429) { await sleep(3000 * (attempt + 1)); continue; }
    if (!r.ok) throw new Error(`GoatCounter ${r.status}: ${await r.text()}`);
    return r.json();
  }
  throw new Error('GoatCounter: طلبات كثيرة');
}
const iso = d => d.toISOString().slice(0, 10);
async function hitsFor(days) {
  const end = new Date(), start = new Date(Date.now() - (days - 1) * 864e5);
  const base = { start: iso(start) + 'T00:00:00Z', end: iso(end) + 'T23:59:59Z', limit: 100, group: 'day' };
  let hits = [], more = true, guard = 0;
  while (more && guard++ < 20) {
    const q = { ...base };
    if (hits.length) q.exclude_paths = hits.map(h => h.path_id).join(',');
    const res = await api('/stats/hits', q);
    hits = hits.concat(res.hits || []); more = !!res.more;
    await sleep(400);
  }
  // نحتفظ فقط بما تحتاجه اللوحة
  return hits.map(h => ({ path: h.path, title: h.title, count: h.count, event: h.event, stats: (h.stats || []).map(s => ({ day: s.day, daily: s.daily })) }));
}

// فحص سريع للاتصال (يظهر في سجل التشغيل)
for (const ep of ['/me', '/stats/total', '/paths']) {
  const r = await fetch(`${API}${ep}`, { headers: { Authorization: `Bearer ${GC_TOKEN}`, 'Content-Type': 'application/json' } });
  console.log('probe', ep, r.status, (await r.text()).slice(0, 160).replace(/"(token|email)":"[^"]*"/g, '"$1":"…"'));
}
const periods = {};
for (const d of [7, 30, 90, 365]) { periods[d] = await hitsFor(d); await sleep(800); }
const plain = JSON.stringify({ periods });
const hash = createHash('sha256').update(plain).digest('hex');

if (existsSync('stats.enc.json')) {
  try { if (JSON.parse(readFileSync('stats.enc.json', 'utf8')).hash === hash) { console.log('لا تغيير في الأرقام'); process.exit(0); } } catch {}
}

// تشفير AES-GCM بمفتاح مشتق من كلمة السر (PBKDF2-SHA256)
const enc = new TextEncoder();
const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
const baseKey = await crypto.subtle.importKey('raw', enc.encode(DASH_PASS), 'PBKDF2', false, ['deriveKey']);
const key = await crypto.subtle.deriveKey({ name: 'PBKDF2', salt, iterations: 200000, hash: 'SHA-256' }, baseKey, { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, enc.encode(plain)));
const b64 = u => Buffer.from(u).toString('base64');
writeFileSync('stats.enc.json', JSON.stringify({ v: 1, generatedAt: new Date().toISOString(), hash, salt: b64(salt), iv: b64(iv), data: b64(ct) }) + '\n');
console.log('تم تحديث stats.enc.json');
