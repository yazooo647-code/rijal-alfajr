p='/home/claude/rijal-alfajr.html'; s=open(p,encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt, (s.count(a), a[:90]); s=s.replace(a,b)

R("/* ---------- تنبيه الأهل عبر واتساب", r"""/* ---------- إحصائيات استخدام مجهولة الهوية (GoatCounter) ----------
   تُرسل أسماء أحداث وأرقاماً عامة فقط — لا أسماء أطفال ولا أرقام هواتف ولا اسم المسجد.
   الطلبات تُحفظ في طابور محلي إذا لم يتوفر إنترنت وتُرسل لاحقاً. */
const GC_CODE = 'rijal-alfajr';
const GC_URL = `https://${GC_CODE}.goatcounter.com/count`;
const TQ_KEY = 'rijalAlFajr.tq';
const trackOK = () => /^https?:$/.test(location.protocol) && !/^(localhost|127\.|192\.168\.|\[::1\])/.test(location.hostname);
function lsGet(k, d){ try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch(e){ return d; } }
function lsSet(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
function sendHit(h){
  return new Promise(res => {
    const q = new URLSearchParams({ p: h.p, t: h.t || h.p, e: h.e ? 'true' : 'false', s: `${screen.width},${screen.height},${window.devicePixelRatio || 1}`, rnd: Math.random().toString(36).slice(2) });
    const img = new Image(); let done = false;
    const fin = ok => { if (!done){ done = true; res(ok); } };
    img.onload = () => fin(true); img.onerror = () => fin(navigator.onLine); setTimeout(() => fin(false), 8000);
    img.src = GC_URL + '?' + q.toString();
  });
}
let flushing = false;
async function flushTrack(){
  if (flushing || !trackOK() || !navigator.onLine) return;
  flushing = true;
  try {
    let q = lsGet(TQ_KEY, []);
    while (q.length){
      const ok = await sendHit(q[0]);
      if (!ok) break;
      q.shift(); lsSet(TQ_KEY, q);
    }
  } finally { flushing = false; }
}
/** تسجيل حدث: name مثل 'event/attendance-saved' */
function track(name, title, isEvent = true){
  if (!trackOK()) return;
  const q = lsGet(TQ_KEY, []);
  if (q.length > 300) q.splice(0, q.length - 300);
  q.push({ p: name, t: title || name, e: isEvent });
  lsSet(TQ_KEY, q); flushTrack();
}
/** تسجيل حدث مرة واحدة فقط لكل مفتاح على هذا الجهاز */
function trackOnce(key, name, title){
  const flags = lsGet('rijalAlFajr.tf', {});
  if (flags[key]) return; flags[key] = 1; lsSet('rijalAlFajr.tf', flags);
  track(name, title);
}
const isStandalone = () => (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
function trackLaunch(){
  track('/app', 'فتح التطبيق', false);                                   // زيارة/جلسة
  trackOnce('device', 'event/new-device', 'جهاز جديد');                   // عدد الأجهزة (المستخدمين)
  trackOnce('day-' + todayKey(), 'event/active-day', 'جهاز نشط اليوم');   // نشاط يومي
  if (isStandalone()) trackOnce('installed', 'event/installed', 'تثبيت على الشاشة الرئيسية');
}
window.addEventListener('appinstalled', () => trackOnce('installed', 'event/installed', 'تثبيت على الشاشة الرئيسية'));
window.addEventListener('online', flushTrack);

/* ---------- تنبيه الأهل عبر واتساب""")

# حفظ الحضور (مرة لكل يوم على الجهاز) + الشهادات
R("""  const hasPh = arr.some(id => { const k = getKid(id); return k && phoneOK(normPhone(k.phone)); });""",
"""  const hasPh = arr.some(id => { const k = getKid(id); return k && phoneOK(normPhone(k.phone)); });
  if (!S.demo){
    trackOnce('att-' + date, 'event/attendance-saved', 'حفظ حضور يوم');
    if (arr.length) track('event/kids-present', 'أطفال حاضرون (' + Math.min(arr.length, 50) + ')');
    newCerts.forEach(() => track('event/certificate', 'شهادة أربعينية صدرت'));
  }""")
# بشارة مرسلة
R("""    if (!arr.includes(id)) arr.push(id);
    save();""", """    if (!arr.includes(id)){ arr.push(id); if (!S.demo) track('event/notify-sent', 'بشارة لولي أمر'); }
    save();""")
# إضافة ولد
R("""      S.kids.push({ id: uid(), name, phone, joined });""", """      S.kids.push({ id: uid(), name, phone, joined });
      track('event/kid-added', 'إضافة ولد');""")
# مشاركة / طباعة / واتساب الشهادة / البث / مسح التجريبي
R("async function shareApp(){", "async function shareApp(){\n  track('event/share-app', 'مشاركة التطبيق');")
R("function printCert(id){\n  const k = getKid(id); if (!k || !S.certs[k.id]) return;", "function printCert(id){\n  const k = getKid(id); if (!k || !S.certs[k.id]) return;\n  track('event/cert-print', 'طباعة شهادة');")
R("function shareWA(id){\n  const k = getKid(id); if (!k) return;", "function shareWA(id){\n  const k = getKid(id); if (!k) return;\n  track('event/cert-whatsapp', 'مشاركة شهادة واتساب');")
R("""          clearDemo(); save(); closeModal(); render();""", """          clearDemo(); save(); closeModal(); render(); trackOnce('demo-cleared', 'event/started-real', 'بدء الاستخدام الفعلي');""")
# عند التشغيل
R("""  if (!storageOK) setTimeout(""", """  setTimeout(trackLaunch, 1500);
  if (!storageOK) setTimeout(""")
# سطر الخصوصية في الإعدادات
R("""    <div class="ver">رجال الفجر · الإصدار""", """    <div class="nt-note" style="margin-top:18px">🔒 يرسل التطبيق إحصائيات استخدام مجهولة الهوية فقط (مثل عدد مرات حفظ الحضور وعدد الشهادات) لنعرف عدد المستفيدين. لا تُرسل أسماء الأطفال ولا أرقام الأهل ولا اسم المسجد أبداً.</div>
    <div class="ver">رجال الفجر · الإصدار""")
R("const APP_VERSION = '1.4';","const APP_VERSION = '1.5';")
open(p,'w',encoding='utf-8').write(s); print('ok')
