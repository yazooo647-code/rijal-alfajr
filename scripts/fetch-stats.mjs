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
    // 429 = طلبات كثيرة؛ 404/5xx أحياناً عابرة في GoatCounter — نعيد المحاولة
    if (r.status === 429 || r.status === 404 || r.status >= 500) { if (attempt < 3) { await sleep(3000 * (attempt + 1)); continue; } }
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
  while (more && guard++ < 50) {
    const q = { ...base };
    if (hits.length) q.exclude_paths = hits.map(h => h.path_id).join(',');
    const res = await api('/stats/hits', q);
    hits = hits.concat(res.hits || []); more = !!res.more;
    await sleep(400);
  }
  console.log(`فترة ${days} يوم: ${hits.length} مسار، صفحات ${guard}، باقي: ${more}`);
  // نحتفظ فقط بما تحتاجه اللوحة
  return hits.map(h => ({ path: h.path, title: h.title, count: h.count, event: h.event, stats: (h.stats || []).map(s => ({ day: s.day, daily: s.daily })) }));
}

// السحب يوماً بيوم: قائمة الاستثناء (exclude_paths) تبقى صغيرة، بدل آلاف المسارات بطلب واحد (كان يفشل)
async function dayHits(day) {
  const base = { start: day + 'T00:00:00Z', end: day + 'T23:59:59Z', limit: 100, group: 'day' };
  let hits = [], more = true, guard = 0;
  while (more && guard++ < 60) {
    const q = { ...base };
    if (hits.length) q.exclude_paths = hits.map(h => h.path_id).join(',');
    const res = await api('/stats/hits', q);
    hits = hits.concat(res.hits || []); more = !!res.more;
    await sleep(300);
  }
  return hits;
}
const DAYS = 90, all = new Map();
for (let i = DAYS - 1; i >= 0; i--) {
  const day = iso(new Date(Date.now() - i * 864e5));
  const hs = await dayHits(day);
  for (const h of hs) {
    const daily = (h.stats || []).filter(s => s.day === day).reduce((a, s) => a + s.daily, 0) || h.count;
    const e = all.get(h.path) || { path: h.path, title: h.title, event: h.event, stats: [] };
    if (h.title) e.title = h.title;
    e.stats.push({ day, daily });
    all.set(h.path, e);
  }
}
console.log(`مسارات خلال ${DAYS} يوم: ${all.size}`);
const periods = {};
for (const d of [7, 30, 90, 365]) {
  const from = iso(new Date(Date.now() - (d - 1) * 864e5));
  periods[d] = [...all.values()].map(e => { const st = e.stats.filter(s => s.day >= from); return { path: e.path, title: e.title, event: e.event, count: st.reduce((a, s) => a + s.daily, 0), stats: st }; }).filter(e => e.count > 0).sort((a, b) => b.count - a.count);
  console.log(`فترة ${d} يوم: ${periods[d].length} مسار`);
}

// سجلّ تشخيصي بأعداد فقط (بدون أسماء): كم مسجد/جهاز بكل يوم
{
  const H = periods[365], named = new Set(), anon = new Set(), byDay = {};
  const bump = (d, k, n) => { (byDay[d] ||= { snap: 0, msnap: 0, asnap: 0, mids: new Set(), names: new Set() })[k] += n; };
  for (const h of H) {
    let m;
    if ((m = /^\/?mreg\/([a-z0-9]+)\//.exec(h.path))) named.add('mid:' + m[1]);
    if ((m = /^\/?mosque\/(.+)$/.exec(h.path))) named.add('n:' + m[1]);
    if ((m = /^\/?snap\/(\d{4}-\d\d-\d\d)\//.exec(h.path))) bump(m[1], 'snap', h.count);
    if ((m = /^\/?msnap\/(.+)\/(\d{4}-\d\d-\d\d)\/\d+\/\d+\/\d+$/.exec(h.path))) { bump(m[2], 'msnap', h.count); byDay[m[2]].names.add(m[1]); }
    if ((m = /^\/?asnap\/([a-z0-9]+)\/(\d{4}-\d\d-\d\d)\//.exec(h.path))) { bump(m[2], 'asnap', h.count); byDay[m[2]].mids.add(m[1]); anon.add(m[1]); }
  }
  console.log(`أسماء/رموز معرّفة: ${named.size} · رموز asnap: ${anon.size}`);
  // آخر عدد أولاد وحضور لكل مسجد (مجاميع فقط)
  const lastK = new Map();
  for (const h of H) { const m = /^\/?(?:msnap\/(.+)|asnap\/([a-z0-9]+))\/(\d{4}-\d\d-\d\d)\/(\d+)\/(\d+)\/\d+$/.exec(h.path); if (!m) continue; const key = m[1] || 'a:' + m[2]; const p = lastK.get(key); if (!p || m[3] > p.d) lastK.set(key, { d: m[3], k: +m[4], p: +m[5] }); }
  const vals = [...lastK.values()];
  console.log(`مساجد بلقطة: ${vals.length} · مجموع الأولاد (آخر عدد لكل مسجد): ${vals.reduce((a, v) => a + v.k, 0)} · أكبر مسجد: ${Math.max(0, ...vals.map(v => v.k))}`);
  const act = d => vals.filter(v => v.d >= d).length, ago = n => new Date(Date.now() - n * 864e5).toISOString().slice(0, 10);
  console.log(`مساجد نشطة: آخر يوم ${act(ago(1))} · آخر ٣ أيام ${act(ago(3))} · آخر ٧ أيام ${act(ago(7))}`);
  const ev = {}; for (const h of H) { const m = /^\/?event\/([a-z0-9-]+)$/.exec(h.path); if (m) ev[m[1]] = (ev[m[1]] || 0) + h.count; }
  console.log('أحداث: ' + Object.entries(ev).sort((a, b) => b[1] - a[1]).map(([k, v]) => `${k}=${v}`).join(' '));
  const dev = {}; for (const h of H) { if (h.path.replace(/^\//, '') !== 'event/new-device' && h.path.replace(/^\//, '') !== 'event/attendance-saved') continue; for (const st of h.stats) if (st.daily) (dev[st.day] ||= {})[h.path.includes('new') ? 'n' : 'a'] = st.daily; }
  Object.keys(dev).sort().slice(-10).forEach(d => console.log(`يوم ${d}: أجهزة جديدة ${dev[d].n || 0} · حفظ حضور ${dev[d].a || 0}`));
  Object.keys(byDay).sort().slice(-14).forEach(d => { const v = byDay[d]; console.log(`${d}: snap=${v.snap} msnap=${v.msnap}(${v.names.size} مسجد) asnap=${v.asnap}(${v.mids.size} رمز)`); });
}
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
