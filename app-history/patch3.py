p='/home/claude/rijal-alfajr.html'; s=open(p,encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt, (s.count(a), a[:80]); s=s.replace(a,b)

# ---------- الحالة ----------
R("mosque:'مسجد ببيلا الكبير', imam:'', certTheme:'night'",
  "mosque:'مسجد ببيلا الكبير', imam:'', certTheme:'night', startDate:'', cc:'963', msgTpl:'', sent:{}")

# ---------- أدوات الهاتف والرسائل ----------
R("/** سطر الإهداء أسفل كل الشاشات */", r"""/* ---------- تنبيه الأهل عبر واتساب (بدون API: روابط wa.me برسالة جاهزة) ---------- */
const DEFAULT_TPL = 'السلام عليكم ورحمة الله 🌅\nنبشّركم أن ابنكم *{الاسم}* صلّى الفجر اليوم في {المسجد} 🤍\nمجموع أيامه: {الأيام} من ٤٠ — السلسلة: {السلسلة} 🔥\nبارك الله فيه وجعله من رجال الفجر.';
/** تحويل الأرقام العربية والفارسية إلى لاتينية */
function latinDigits(v){ return String(v || '').replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/[۰-۹]/g, d => '۰۱۲۳۴۵۶۷۸۹'.indexOf(d)); }
/** توحيد رقم الهاتف بالصيغة الدولية بدون + (مثال: 0933123456 ← 963933123456) */
function normPhone(raw){
  let d = latinDigits(raw).replace(/\D/g, '');
  if (!d) return '';
  const cc = String(S.cc || '963').replace(/\D/g, '');
  if (d.startsWith('00')) d = d.slice(2);
  else if (d.startsWith('0')) d = cc + d.slice(1);
  else if (d.length <= 9) d = cc + d;
  return d;
}
const phoneOK = n => n.length >= 9 && n.length <= 15;
function fmtPhone(n){ return '+' + n; }
/** نص البشارة لولي الأمر */
function waMsg(kid, date){
  const st = kidStats(kid);
  return (S.msgTpl || DEFAULT_TPL).split('{الاسم}').join(kid.name).split('{المسجد}').join(S.mosque)
    .split('{الأيام}').join(ar(st.total)).split('{السلسلة}').join(ar(st.streak)).split('{التاريخ}').join(hijri(date) || greg(date));
}

/** سطر الإهداء أسفل كل الشاشات */""")

# ---------- CSS ----------
R(".manage{", """.saved-row{display:flex;gap:8px}
.saved-row .btn-saved{flex:1;font-size:14px;padding:14px 10px}
.saved-row .btn-teal{flex:1.25;border-radius:16px;font-size:15px;box-shadow:0 10px 22px -10px rgba(15,159,143,.9)}
.alert-banner{margin:14px 16px 0;padding:12px 14px;border-radius:var(--r-sm);background:#FFF7E6;border:1.5px solid rgba(201,162,39,.55);display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:13px;font-weight:700;color:#6d5410;line-height:1.7}
.alert-banner button{flex:none;font-size:12.5px;font-weight:900;color:var(--gold-l);background:var(--navy);padding:8px 12px;border-radius:10px}
.nt-list{display:flex;flex-direction:column;gap:8px;margin-top:14px}
.nt-row{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:14px;border:1.5px solid var(--line);background:#fff;text-decoration:none;color:var(--navy)}
.nt-row .avatar{width:40px;height:40px;font-size:16px}
.nt-row .mt bdi{font-family:var(--font);direction:ltr;unicode-bidi:isolate}
.nt-btn{flex:none;display:flex;align-items:center;gap:6px;font-size:13px;font-weight:900;color:#fff;background:linear-gradient(145deg,#25D366,#128C7E);padding:9px 12px;border-radius:11px}
.nt-btn svg{width:16px;height:16px}
.nt-row.done{background:#F1FBF9;border-color:rgba(20,184,166,.4)}
.nt-row.done .nt-btn{background:#E2E8F0;color:var(--teal)}
.nt-prog{height:8px;border-radius:9px;background:#E8EDF3;overflow:hidden;margin-top:12px}
.nt-prog i{display:block;height:100%;background:linear-gradient(90deg,#25D366,#128C7E);border-radius:9px}
.nt-note{margin-top:12px;font-size:12.5px;font-weight:700;color:var(--muted);line-height:1.8;background:var(--bg);border-radius:12px;padding:10px 12px}
.day-list{display:flex;flex-direction:column;gap:6px;margin-top:12px;max-height:55vh;overflow:auto}
.day-row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 14px;border-radius:13px;border:1.5px solid var(--line);background:#fff;font-weight:800;font-size:14px;text-align:right;width:100%}
.day-row small{display:block;font-size:11.5px;color:var(--muted);font-weight:700}
.day-row .st{flex:none;font-size:12px;font-weight:900;padding:5px 9px;border-radius:9px}
.day-row .st.ok{background:var(--teal-bg);color:#0F8F80}
.day-row .st.no{background:#FFF1E6;color:#B45309}
.day-row.cur{border-color:var(--gold);box-shadow:0 0 0 2px rgba(201,162,39,.2)}
.phone-card{margin:14px 16px 0;display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:var(--r-md);background:#fff;border:1px solid var(--line);box-shadow:var(--shadow-sm)}
.phone-card .ico{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:#E8FBF0;color:#128C7E;flex:none}
.phone-card .ico svg{width:20px;height:20px}
.phone-card b{display:block;font-size:12.5px;color:var(--muted);font-weight:800}
.phone-card span{display:block;font-size:15px;font-weight:900;direction:ltr;text-align:right}
.phone-card a,.phone-card button.lnk{margin-right:auto;font-size:12.5px;font-weight:900;color:#fff;background:linear-gradient(145deg,#25D366,#128C7E);padding:8px 12px;border-radius:10px;text-decoration:none}
.phone-card button.lnk{background:var(--navy);color:var(--gold-l)}
.field textarea{width:100%;min-height:120px;padding:12px 14px;border-radius:13px;border:1.5px solid var(--line);font-family:inherit;font-size:14.5px;font-weight:600;line-height:1.8;color:var(--navy);background:var(--bg);outline:none;resize:vertical}
.field input[type=date],.field input[type=tel]{width:100%;padding:13px 14px;border-radius:13px;border:1.5px solid var(--line);font-family:inherit;font-size:16px;font-weight:700;color:var(--navy);background:var(--bg);outline:none}
.field input[type=tel]{direction:ltr;text-align:right}
.two{display:grid;grid-template-columns:1fr 110px;gap:10px}
.datenav button.pill{border:1px solid rgba(233,207,116,.3);width:auto;height:auto;display:block;background:rgba(201,162,39,.14)}
.manage{""")

# ---------- شريط التاريخ: زر لاختيار اليوم + حد بداية الحملة ----------
R("""    nav = `<div class="datenav"><button data-act="day-prev" aria-label="اليوم السابق">${IC.chevR}</button>
      <div class="pill">${esc(label)}</div>""",
"""    const atStart = S.startDate && d <= S.startDate;
    nav = `<div class="datenav"><button data-act="day-prev" aria-label="اليوم السابق" ${atStart ? 'disabled' : ''}>${IC.chevR}</button>
      <button class="pill" data-act="day-pick">📅 ${esc(label)} ▾</button>""")

# ---------- تنبيه أيام الحملة غير المسجلة ----------
R("""  ${S.demo ? `<div class="demo-banner">""", """  ${campaignBanner()}
  ${S.demo ? `<div class="demo-banner">""")
R("function emptyKids(){", r"""/** أيام الحملة (من تاريخ البداية حتى اليوم) */
function campaignDays(){
  const t = todayKey(), out = [];
  let d = S.startDate && S.startDate <= t ? S.startDate : addDays(t, -13);
  while (d <= t && out.length < 400){ out.push(d); d = addDays(d, 1); }
  return out;
}
function missingDays(){ return S.startDate ? campaignDays().filter(d => d < todayKey() && !S.att[d]) : []; }
function campaignBanner(){
  if (S.demo || !S.kids.length) return '';
  if (!S.startDate) return `<div class="alert-banner"><span>📅 متى بدأت حملة الفجر في مسجدكم؟ حدّد التاريخ لتسجيل حضور الأيام السابقة.</span><button data-act="set-start">تحديد</button></div>`;
  const m = missingDays();
  if (m.length) return `<div class="alert-banner"><span>⚠️ ${m.length === 1 ? 'يوم واحد' : nDays(m.length)} من الحملة بدون تسجيل حضور</span><button data-act="day-pick">سجّلها الآن</button></div>`;
  return '';
}
function dayPicker(){
  const days = campaignDays().reverse(), t = todayKey();
  openModal(`<h3>📅 اختر اليوم</h3>
    <p class="msg">${S.startDate ? 'أيام الحملة منذ ' + esc(greg(S.startDate)) + '.' : 'آخر أسبوعين. يمكنك تحديد تاريخ بداية الحملة من الإعدادات.'} اضغط على أي يوم لتسجيل حضوره أو تعديله.</p>
    <div class="day-list">${days.map(d => { const rec = S.att[d]; return `<button class="day-row ${d === UI.viewDate ? 'cur' : ''}" data-act="go-day" data-day="${d}">
      <span>${d === t ? 'اليوم · ' : (d === addDays(t, -1) ? 'أمس · ' : '')}${esc(weekdayName(d))}<small>${esc(greg(d))} — ${esc(hijri(d))}</small></span>
      <span class="st ${rec ? 'ok' : 'no'}">${rec ? '✓ ' + ar(rec.length) + ' حاضر' : 'لم يُسجَّل'}</span></button>`; }).join('')}</div>
    <div class="row"><button class="btn-ghost" data-act="modal-close">إغلاق</button></div>`);
}
function startForm(){
  openModal(`<h3>📅 بداية الحملة</h3><p class="msg">اختر اليوم الذي بدأت فيه حملة رجال الفجر في المسجد، ليظهر لك كل يوم لم يُسجَّل حضوره بعد.</p>
    <div class="field"><label for="sd">تاريخ البداية</label><input type="date" id="sd" max="${todayKey()}" value="${S.startDate || addDays(todayKey(), -4)}"></div>
    <div class="row"><button class="btn-ghost" data-act="modal-close">إلغاء</button><button class="btn-gold" id="sd-ok">حفظ</button></div>`);
  $('#sd-ok').addEventListener('click', () => {
    const v = $('#sd').value;
    if (!/^\d{4}-\d{2}-\d{2}$/.test(v) || v > todayKey()){ toast('اختر تاريخاً صحيحاً لا يتجاوز اليوم', 'err'); return; }
    S.startDate = v;
    // الأولاد المسجلون حالياً يُعتبرون مشاركين منذ بداية الحملة
    S.kids.forEach(k => { if (k.joined > v) k.joined = v; });
    syncAchievements();
    if (save()){ closeModal(); render(); if (missingDays().length) setTimeout(dayPicker, 250); }
  });
}
/** نافذة بشارة الأهل: زر واتساب لكل طفل حاضر برسالة جاهزة */
function openNotify(date = UI.viewDate){
  const kids = (S.att[date] || []).map(getKid).filter(Boolean);
  const sent = new Set((S.sent && S.sent[date]) || []);
  const withPh = kids.filter(k => phoneOK(normPhone(k.phone)));
  const noPh = kids.filter(k => !phoneOK(normPhone(k.phone)));
  const done = withPh.filter(k => sent.has(k.id)).length;
  const groupTxt = `🌅 رجال الفجر — ${S.mosque}\nالحاضرون لصلاة الفجر ${hijri(date) || greg(date)}:\n` +
    kids.map((k, i) => `${ar(i + 1)}. ${k.name}${kidStats(k).streak > 1 ? ' 🔥' + ar(kidStats(k).streak) : ''}`).join('\n') + '\n\nبارك الله فيهم وجعلهم من رجال الفجر 🤍';
  openModal(`<h3>📲 بشارة الأهل</h3>
    <p class="msg">اضغط زر الإرسال بجانب كل طفل: يفتح واتساب والرسالة جاهزة، اضغط «إرسال» ثم ارجع للتطبيق وأكمل.</p>
    ${withPh.length ? `<div class="nt-prog"><i style="width:${Math.round(done / withPh.length * 100)}%"></i></div>
      <div style="font-size:12.5px;font-weight:800;color:var(--muted);margin-top:6px">أُرسلت ${ar(done)} من ${ar(withPh.length)}</div>` : ''}
    <div class="nt-list">${withPh.map(k => { const n = normPhone(k.phone); const ok = sent.has(k.id); return `
      <a class="nt-row ${ok ? 'done' : ''}" href="https://wa.me/${n}?text=${encodeURIComponent(waMsg(k, date))}" target="_blank" rel="noopener" data-nt="${k.id}">
        <div class="avatar">${initial(k.name)}</div>
        <div class="kid-info"><div class="nm">${esc(k.name)}</div><div class="mt"><bdi>${fmtPhone(n)}</bdi></div></div>
        <span class="nt-btn">${ok ? '✓ أُرسلت' : IC.wa + ' إرسال'}</span></a>`; }).join('') || '<div class="nt-note">لا يوجد أرقام أهل للأطفال الحاضرين بعد.</div>'}</div>
    ${noPh.length ? `<div class="nt-note">بدون رقم: ${noPh.map(k => esc(k.name)).join('، ')} — أضف رقم ولي الأمر من صفحة الولد.</div>` : ''}
    <div class="row"><a class="btn-ghost" style="text-align:center;text-decoration:none" href="https://wa.me/?text=${encodeURIComponent(groupTxt)}" target="_blank" rel="noopener">👥 رسالة واحدة لمجموعة الأهل</a></div>
    <div class="row" style="margin-top:8px"><button class="btn-gold" data-act="modal-close">تم</button></div>`);
  document.querySelectorAll('#modal-root [data-nt]').forEach(a => a.addEventListener('click', () => {
    const id = a.dataset.nt; S.sent = S.sent || {}; const arr = S.sent[date] || (S.sent[date] = []);
    if (!arr.includes(id)) arr.push(id);
    save();
    setTimeout(() => { if ($('#modal-root').classList.contains('open')) openNotify(date); updateAttUI(); }, 600);
  }));
}
function emptyKids(){""")

# ---------- شريط الحفظ: زر بشارة الأهل ----------
R("""    bar.innerHTML = `<div class="btn-saved">${IC.check} تم حفظ حضور هذا اليوم — يمكنك التعديل في أي وقت</div>`;""",
"""    const pres = (S.att[UI.viewDate] || []).map(getKid).filter(k => k && phoneOK(normPhone(k.phone)));
    const sent = new Set((S.sent && S.sent[UI.viewDate]) || []);
    const left = pres.filter(k => !sent.has(k.id)).length;
    bar.innerHTML = pres.length
      ? `<div class="saved-row"><div class="btn-saved">${IC.check} الحضور محفوظ</div><button class="btn-teal" data-act="notify">${IC.wa} ${left ? 'بشارة الأهل (' + ar(left) + ')' : 'أُرسلت البشارات ✓'}</button></div>`
      : `<div class="btn-saved">${IC.check} تم حفظ حضور هذا اليوم — يمكنك التعديل في أي وقت</div>`;""")

# ---------- بعد الحفظ: فتح نافذة البشارة تلقائياً ----------
R("""  if (newCerts.length) setTimeout(() => celebrate(newCerts), 450);
}""", """  const hasPh = arr.some(id => { const k = getKid(id); return k && phoneOK(normPhone(k.phone)); });
  if (newCerts.length) setTimeout(() => celebrate(newCerts), 450);
  else if (hasPh) setTimeout(() => openNotify(date), 500);
}""")

# ---------- الأحداث ----------
R("      case 'save-att': saveAttendance(); break;", """      case 'save-att': saveAttendance(); break;
      case 'notify': openNotify(); break;
      case 'set-start': startForm(); break;
      case 'day-pick': dayPicker(); break;
      case 'go-day': {
        const nd = el.dataset.day; closeModal();
        if (nd === UI.viewDate) break;
        if (UI.dirty && !(await confirmBox('لديك تعديلات غير محفوظة على حضور هذا اليوم. هل تريد تجاهلها؟', 'تجاهل التعديلات', true))) return;
        UI.viewDate = nd; UI.draft = null; UI.tab = 'att'; render(); window.scrollTo({ top: 0 }); break;
      }""")
R("        if (nd > todayKey()) return;", "        if (nd > todayKey() || (S.startDate && nd < S.startDate)) return;")

# ---------- نموذج الولد: رقم ولي الأمر ----------
R("""  openModal(`<h3>${edit ? 'تعديل اسم الولد' : 'إضافة ولد جديد'}</h3>""", """  openModal(`<h3>${edit ? 'تعديل بيانات الولد' : 'إضافة ولد جديد'}</h3>""")
R("""        <div class="hint">الاسم فقط — يظهر كما هو على الشهادة.</div><div class="err-msg" id="kid-err"></div></div>""",
"""        <div class="hint">يظهر كما هو على الشهادة.</div></div>
      <div class="field"><label for="kid-phone">رقم ولي الأمر (واتساب) — اختياري</label>
        <input type="tel" id="kid-phone" inputmode="tel" maxlength="20" placeholder="09xxxxxxxx" value="${edit ? esc(kid.phone || '') : ''}">
        <div class="hint">لإرسال بشارة للأهل عند حضور ابنهم صلاة الفجر.</div><div class="err-msg" id="kid-err"></div></div>""")
R("""    if (edit){ kid.name = name; }
    else { S.kids.push({ id: uid(), name, joined: UI.viewDate < todayKey() ? UI.viewDate : todayKey() }); }""",
"""    const phRaw = $('#kid-phone').value.trim();
    if (phRaw && !phoneOK(normPhone(phRaw))){ err.textContent = 'رقم الهاتف غير صحيح — اكتبه مثل 0933123456'; return; }
    const phone = phRaw ? normPhone(phRaw) : '';
    if (edit){ kid.name = name; kid.phone = phone; }
    else {
      let joined = UI.viewDate < todayKey() ? UI.viewDate : todayKey();
      if (S.startDate && S.startDate < joined) joined = S.startDate;
      S.kids.push({ id: uid(), name, phone, joined });
    }""")
R("toast(edit ? 'تم تعديل الاسم' :", "toast(edit ? 'تم حفظ التعديلات' :")

# ---------- صفحة الولد: بطاقة الهاتف ----------
R("""  ${p.earned ? `<div class="cert-cta">""", """  ${(() => { const n = normPhone(k.phone); return phoneOK(n)
      ? `<div class="phone-card"><div class="ico">${IC.wa}</div><div><b>ولي الأمر</b><span>${fmtPhone(n)}</span></div><a href="https://wa.me/${n}" target="_blank" rel="noopener">مراسلة</a></div>`
      : `<div class="phone-card"><div class="ico">${IC.wa}</div><div><b>ولي الأمر</b><span style="direction:rtl;color:var(--muted);font-size:13px">لا يوجد رقم</span></div><button class="lnk" data-act="rename-kid" data-id="${k.id}">+ إضافة رقم</button></div>`; })()}
  ${p.earned ? `<div class="cert-cta">""")
R("""data-act="rename-kid" data-id="${k.id}">✏️ تعديل الاسم</button>""", """data-act="rename-kid" data-id="${k.id}">✏️ تعديل البيانات</button>""")

# ---------- الإعدادات ----------
R("""    <div class="row"><button class="btn-gold" id="st-save">حفظ الإعدادات</button></div>""",
"""    <div class="field"><label for="st-start">تاريخ بداية الحملة</label><input type="date" id="st-start" max="${todayKey()}" value="${S.startDate || ''}">
      <div class="hint">يظهر لك تنبيه بأي يوم من الحملة لم يُسجَّل حضوره.</div></div>
    <div class="set-group"><h4>بشارة الأهل عبر واتساب</h4>
      <div class="field" style="margin-top:0"><label for="st-cc">رمز الدولة الافتراضي</label><input type="tel" id="st-cc" maxlength="4" value="${esc(S.cc || '963')}">
        <div class="hint">يُضاف تلقائياً للأرقام المحلية (مثل 09…). سوريا 963، السعودية 966، الأردن 962.</div></div>
      <div class="field"><label for="st-tpl">نص البشارة</label><textarea id="st-tpl">${esc(S.msgTpl || DEFAULT_TPL)}</textarea>
        <div class="hint">الكلمات بين { } تُستبدل تلقائياً: {الاسم} {المسجد} {الأيام} {السلسلة} {التاريخ}</div>
        <button type="button" class="chip-btn" style="margin-top:8px" id="st-tpl-reset">استعادة النص الافتراضي</button></div>
    </div>
    <div class="row"><button class="btn-gold" id="st-save">حفظ الإعدادات</button></div>""")
R("""    S.mosque = m; S.imam = $('#st-imam').value.trim();""",
"""    S.mosque = m; S.imam = $('#st-imam').value.trim();
    const sd = $('#st-start').value;
    if (sd && sd > todayKey()){ toast('تاريخ بداية الحملة لا يمكن أن يكون بعد اليوم', 'err'); return; }
    if (sd && sd !== S.startDate){ S.kids.forEach(k => { if (k.joined > sd) k.joined = sd; }); }
    S.startDate = sd;
    const cc = latinDigits($('#st-cc').value).replace(/\\D/g, ''); S.cc = cc || '963';
    const tpl = $('#st-tpl').value.trim(); S.msgTpl = (tpl && tpl !== DEFAULT_TPL) ? tpl : '';""")
R("""  $('#st-export').addEventListener('click', () => {""", """  $('#st-tpl-reset').addEventListener('click', () => { $('#st-tpl').value = DEFAULT_TPL; });
  $('#st-export').addEventListener('click', () => {""")
R("const APP_VERSION = '1.1';","const APP_VERSION = '1.2';")
open(p,'w',encoding='utf-8').write(s); print('patched')
