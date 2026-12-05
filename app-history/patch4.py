p='/home/claude/rijal-alfajr.html'; s=open(p,encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt, (s.count(a), a[:90]); s=s.replace(a,b)

# ---------- رسائل متنوعة لكل طفل ----------
a=s.index("/** نص البشارة لولي الأمر */"); b=s.index("/** سطر الإهداء أسفل كل الشاشات */")
s=s[:a]+r"""/* رسائل متنوعة: تختلف التحية والصياغة والدعاء من طفل لآخر ومن يوم لآخر،
   حتى لا تبدو رسائل الشيخ مكررة (يقلّل خطر تصنيفها كرسائل مزعجة في واتساب) */
const MSG_GREET = ['السلام عليكم ورحمة الله وبركاته 🌅', 'السلام عليكم، صبّحكم الله بالخير ☀️', 'السلام عليكم ورحمة الله 🤍', 'صباح الخير والنور، السلام عليكم 🌤️', 'السلام عليكم، صباحكم طاعة وبركة 🌅', 'أسعد الله صباحكم، السلام عليكم 🌿'];
const MSG_BODY = [
  (n, m, d) => `نبشّركم أن ابنكم *${n}* صلّى الفجر ${d} في ${m}`,
  (n, m, d) => `بطلنا *${n}* كان معنا في صلاة الفجر ${d} في ${m}، ما شاء الله`,
  (n, m, d) => `نحبّ أن نطمئنكم أن *${n}* حضر صلاة الفجر جماعةً ${d} في ${m}`,
  (n, m, d) => `سعدنا برؤية *${n}* في صلاة الفجر ${d} في ${m}`,
  (n, m, d) => `الحمد لله، *${n}* من رجال الفجر ${d} في ${m}`,
  (n, m, d) => `ابنكم *${n}* شهد صلاة الفجر ${d} معنا في ${m}`
];
const MSG_CLOSE = ['بارك الله فيه وجعله من رجال الفجر 🤲', 'جزاكم الله خيراً على حسن التربية 🤍', 'نسأل الله أن يثبّته ويجعله قرّة عين لكم', 'شجّعوه وادعوا له، حفظه الله 🤍', 'حفظه الله وبارك في خطواته إلى المسجد', 'جعله الله من أهل النور التامّ يوم القيامة 🌙'];
function hashStr(t){ let h = 7; for (const c of t) h = (h * 31 + c.codePointAt(0)) >>> 0; return h; }
/** نص البشارة لولي الأمر */
function waMsg(kid, date, idx = 0){
  const st = kidStats(kid), today = date === todayKey();
  const dayTxt = today ? 'اليوم' : 'يوم ' + weekdayName(date) + ' ' + (hijri(date) || greg(date));
  // نص مخصص من الإعدادات (إن وُجد)
  if (S.msgTpl){
    return S.msgTpl.split('{الاسم}').join(kid.name).split('{المسجد}').join(S.mosque)
      .split('{الأيام}').join(ar(st.total)).split('{السلسلة}').join(ar(st.streak)).split('{التاريخ}').join(hijri(date) || greg(date))
      .split('الفجر اليوم').join('الفجر ' + dayTxt);
  }
  const base = hashStr(date) + idx;                 // اختلاف بين الأطفال في نفس اليوم
  const pick = (arr, k) => arr[(base * (k + 1) + hashStr(kid.id) % 3) % arr.length];
  const g = pick(MSG_GREET, 0), body = pick(MSG_BODY, 1)(kid.name, S.mosque, dayTxt), c = pick(MSG_CLOSE, 2);
  let prog;
  const rem = Math.max(GOAL - (S.mode === 'streak' ? st.streak : st.total), 0);
  if (S.certs[kid.id]) prog = `🏆 وقد أتمّ الأربعينية، ومجموع أيامه ${ar(st.total)} يوماً`;
  else if (st.total === 1) prog = 'وهذا أول يوم له معنا في حملة رجال الفجر 🌱';
  else {
    const opts = [
      `🔥 السلسلة: ${streakTxt(st.streak)}، ومجموع أيامه ${ar(st.total)} من ${ar(GOAL)}`,
      `مجموع أيامه ${ar(st.total)} من ${ar(GOAL)}، وباقي له ${nDays(rem)} على شهادة التكريم 🏆`,
      `وصل إلى ${ar(st.total)} من ${ar(GOAL)} يوماً${st.streak > 1 ? '، منها ' + streakTxt(st.streak) + ' 🔥' : ''}`
    ];
    prog = opts[(base + hashStr(kid.id)) % opts.length];
  }
  return `${g}\n${body} 🤍\n${prog}\n${c}`;
}
/** رسالة البث اليومية (تجريبية): رسالة واحدة بأسماء كل الحاضرين */
function broadcastMsg(date){
  const kids = (S.att[date] || []).map(getKid).filter(Boolean);
  const dayTxt = date === todayKey() ? 'اليوم' : weekdayName(date);
  return `🌅 رجال الفجر — ${S.mosque}\nالحاضرون لصلاة الفجر ${dayTxt} (${hijri(date) || greg(date)}):\n` +
    kids.map((k, i) => { const st = kidStats(k); return `${ar(i + 1)}. ${k.name}${st.streak > 1 ? ' 🔥' + ar(st.streak) : ''}`; }).join('\n') +
    `\n\nبارك الله فيهم وجعلهم من رجال الفجر 🤍\nننتظر بقية أبطالنا غداً بإذن الله 🕌`;
}
/** تصدير أرقام الأهل كجهات اتصال (vCard) لإنشاء قائمة البث في واتساب */
function exportContacts(){
  const list = S.kids.filter(k => phoneOK(normPhone(k.phone)));
  if (!list.length){ toast('لا توجد أرقام أهل مسجّلة بعد', 'err'); return; }
  const vcf = list.map(k => ['BEGIN:VCARD', 'VERSION:3.0', `FN:ولي أمر ${k.name} - رجال الفجر`, `N:رجال الفجر;ولي أمر ${k.name};;;`, `TEL;TYPE=CELL:+${normPhone(k.phone)}`, 'END:VCARD'].join('\r\n')).join('\r\n');
  try {
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([vcf], { type: 'text/vcard' }));
    a.download = 'ahl-rijal-alfajr.vcf'; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 3000);
    toast(`تم تجهيز ${ar(list.length)} جهة اتصال — افتح الملف لحفظها`);
  } catch(e){ toast('تعذّر تصدير جهات الاتصال', 'err'); }
}

"""+s[b:]

# ---------- نافذة البشارة: تمرير ترتيب الطفل + قسم البث التجريبي ----------
R("""    <div class="nt-list">${withPh.map(k => { const n = normPhone(k.phone); const ok = sent.has(k.id); return `
      <a class="nt-row ${ok ? 'done' : ''}" href="https://wa.me/${n}?text=${encodeURIComponent(waMsg(k, date))}" """,
"""    <div class="nt-list">${withPh.map((k, i) => { const n = normPhone(k.phone); const ok = sent.has(k.id); return `
      <a class="nt-row ${ok ? 'done' : ''}" href="https://wa.me/${n}?text=${encodeURIComponent(waMsg(k, date, i))}" """)
R("""    <p class="msg">اضغط زر الإرسال بجانب كل طفل: يفتح واتساب والرسالة جاهزة، اضغط «إرسال» ثم ارجع للتطبيق وأكمل.</p>""",
"""    <p class="msg">اضغط زر الإرسال بجانب كل طفل: يفتح واتساب والرسالة جاهزة، اضغط «إرسال» ثم ارجع وأكمل. نص كل رسالة يختلف عن غيرها تلقائياً.</p>""")
R("""    <div class="row"><a class="btn-ghost" style="text-align:center;text-decoration:none" href="https://wa.me/?text=${encodeURIComponent(groupTxt)}" target="_blank" rel="noopener">👥 رسالة واحدة لمجموعة الأهل</a></div>""",
"""    ${S.broadcast !== false && kids.length ? `<div class="bc-box"><div class="bc-tag">🧪 تجريبي</div><b>رسالة البث اليومية</b>
      <p>رسالة واحدة بأسماء كل الحاضرين، ترسلها لقائمة بث الأهل في واتساب فتصل لكل واحد بشكل خاص.</p>
      <div class="bc-btns"><a class="btn-teal" href="https://wa.me/?text=${encodeURIComponent(broadcastMsg(date))}" target="_blank" rel="noopener">${IC.wa} إرسال للبث</a>
      <button class="btn-ghost" data-act="bc-help">كيف أُنشئ قائمة البث؟</button></div></div>` : ''}""")
R("""  const groupTxt = `🌅 رجال الفجر — ${S.mosque}\\nالحاضرون لصلاة الفجر ${hijri(date) || greg(date)}:\\n` +
    kids.map((k, i) => `${ar(i + 1)}. ${k.name}${kidStats(k).streak > 1 ? ' 🔥' + ar(kidStats(k).streak) : ''}`).join('\\n') + '\\n\\nبارك الله فيهم وجعلهم من رجال الفجر 🤍';
""","")

# ---------- مساعدة قائمة البث ----------
R("function emptyKids(){", """function broadcastHelp(){
  const n = S.kids.filter(k => phoneOK(normPhone(k.phone))).length;
  openModal(`<h3>📢 إنشاء قائمة بث الأهل (مرة واحدة)</h3>
    <ol class="steps">
      <li><b>احفظ أرقام الأهل في جوالك</b> بضغطة واحدة من الزر تحت (${ar(n)} رقم)، ثم افتح الملف واختر «حفظ الكل».</li>
      <li>في واتساب: <b>⋮ ← بث جديد</b> (آيفون: الدردشات ← قوائم ← قائمة جديدة)، واختر كل «ولي أمر … - رجال الفجر».</li>
      <li>سمّ القائمة «أهل رجال الفجر».</li>
      <li>بعد حفظ الحضور كل يوم: <b>إرسال للبث</b> ← اختر القائمة ← إرسال.</li>
    </ol>
    <div class="nt-note">⚠️ شرط واتساب: لا تصل رسالة البث إلا لمن حفظ رقم الشيخ عنده. اطلب من الأهل حفظ الرقم أولاً.</div>
    <div class="row"><button class="btn-ghost" data-act="modal-close">إغلاق</button><button class="btn-gold" data-act="export-vcf">📇 حفظ أرقام الأهل</button></div>`);
}
function emptyKids(){""")
R("      case 'notify': openNotify(); break;", """      case 'notify': openNotify(); break;
      case 'bc-help': broadcastHelp(); break;
      case 'export-vcf': exportContacts(); break;""")

# ---------- CSS ----------
R(".nt-note{", """.bc-box{position:relative;margin-top:16px;padding:14px;border-radius:16px;border:1.5px dashed rgba(20,184,166,.55);background:#F3FBFA}
.bc-box b{display:block;font-size:15px;font-weight:900}
.bc-box p{font-size:12.5px;font-weight:700;color:var(--muted);line-height:1.8;margin-top:2px}
.bc-tag{position:absolute;top:-11px;left:12px;font-size:11px;font-weight:900;background:#fff;border:1px solid rgba(20,184,166,.5);color:#0F8F80;padding:2px 8px;border-radius:8px}
.bc-btns{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.bc-btns a{text-decoration:none;font-size:14px;padding:11px 8px}
.bc-btns button{font-size:12.5px;padding:11px 6px}
.steps{margin:12px 20px 0 0;font-size:13.5px;font-weight:600;line-height:1.9;color:var(--navy)}
.steps li{margin-bottom:6px}
.nt-note{""")

# ---------- الإعدادات: نص اختياري + إظهار البث ----------
R("""      <div class="field"><label for="st-tpl">نص البشارة</label><textarea id="st-tpl">${esc(S.msgTpl || DEFAULT_TPL)}</textarea>
        <div class="hint">الكلمات بين { } تُستبدل تلقائياً: {الاسم} {المسجد} {الأيام} {السلسلة} {التاريخ}</div>
        <button type="button" class="chip-btn" style="margin-top:8px" id="st-tpl-reset">استعادة النص الافتراضي</button></div>""",
"""      <div class="field"><label for="st-tpl">نص مخصص للبشارة (اختياري)</label><textarea id="st-tpl" placeholder="اتركه فارغاً لرسائل متنوعة تلقائياً (موصى به)">${esc(S.msgTpl || '')}</textarea>
        <div class="hint">فارغ = رسالة مختلفة لكل طفل تلقائياً، وهذا أفضل لحماية رقم الشيخ. إن كتبت نصاً ثابتاً، استخدم: {الاسم} {المسجد} {الأيام} {السلسلة} {التاريخ}</div>
        <button type="button" class="chip-btn" style="margin-top:8px" id="st-tpl-reset">العودة للرسائل المتنوعة</button></div>
      <div class="field"><label>رسالة البث اليومية (تجريبية)</label>
        <div class="seg" id="st-bc"><button type="button" data-b="1" class="${S.broadcast !== false ? 'on' : ''}">إظهار</button><button type="button" data-b="0" class="${S.broadcast === false ? 'on' : ''}">إخفاء</button></div>
        <button type="button" class="chip-btn" style="margin-top:8px" data-act="export-vcf">📇 حفظ أرقام الأهل كجهات اتصال</button></div>""")
R("""    const tpl = $('#st-tpl').value.trim(); S.msgTpl = (tpl && tpl !== DEFAULT_TPL) ? tpl : '';""",
"""    const tpl = $('#st-tpl').value.trim(); S.msgTpl = (tpl && tpl !== DEFAULT_TPL) ? tpl : '';
    S.broadcast = bc;""")
R("""  $('#st-tpl-reset').addEventListener('click', () => { $('#st-tpl').value = DEFAULT_TPL; });""",
"""  $('#st-tpl-reset').addEventListener('click', () => { $('#st-tpl').value = ''; });
  let bc = S.broadcast !== false;
  $('#st-bc').addEventListener('click', e => { const b = e.target.closest('[data-b]'); if (!b) return; bc = b.dataset.b === '1'; $('#st-bc').querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b)); });""")
R("const APP_VERSION = '1.2';","const APP_VERSION = '1.3';")
open(p,'w',encoding='utf-8').write(s); print('ok')
