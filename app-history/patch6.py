p='/home/claude/rijal-alfajr.html'; s=open(p,encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)

R("function broadcastHelp(){", r"""/* ---------- رسائل من المطوّر + «عرّفنا بمسجدك» ----------
   التطبيق يقرأ ملف announce.json من نفس الرابط عند الفتح (إذا توفر إنترنت)،
   ويعرض الرسالة مرة واحدة لكل رقم رسالة. لا يوجد خادم ولا حسابات. */
const DEV_WA = '963933029074';
async function checkAnnounce(){
  if (!/^https?:$/.test(location.protocol) || !navigator.onLine) return;
  try {
    const r = await fetch('announce.json?t=' + Date.now(), { cache: 'no-store' });
    if (!r.ok) return;
    const a = await r.json();
    if (!a || !a.id || !a.active) return;
    if (a.until && todayKey() > a.until) return;
    const seen = lsGet('rijalAlFajr.ann', []);
    if (seen.includes(a.id)) return;
    if (a.cta === 'register' && S.registered) return;
    if (S.demo && a.skipDemo !== false) return;           // لا نزعج من يجرّب التطبيق لأول مرة
    if ($('#modal-root').classList.contains('open')) { setTimeout(checkAnnounce, 20000); return; }
    seen.push(a.id); lsSet('rijalAlFajr.ann', seen);
    track('event/announce-shown', 'عرض رسالة: ' + a.id);
    openModal(`<h3>${esc(a.title || 'رسالة من فريق رجال الفجر')}</h3>
      <p class="msg" style="white-space:pre-line">${esc(a.body || '')}</p>
      <div class="row">${a.cta === 'register'
        ? `<button class="btn-ghost" data-act="modal-close">لاحقاً</button><button class="btn-gold" data-act="register">🤍 عرّفنا بمسجدك</button>`
        : a.link ? `<button class="btn-ghost" data-act="modal-close">إغلاق</button><a class="btn-gold" style="text-decoration:none" href="${esc(a.link)}" target="_blank" rel="noopener">${esc(a.linkText || 'فتح')}</a>`
        : `<button class="btn-gold" data-act="modal-close">حسناً</button>`}</div>`);
  } catch(e){ console.warn('تعذّر جلب الرسائل:', e); }
}
/** نموذج «عرّفنا بمسجدك»: يُرسل باختيار الشيخ اسم المسجد والمدينة وعدد الأولاد فقط */
function registerForm(){
  const reg = S.registered;
  openModal(`<h3>🤍 عرّفنا بمسجدك</h3>
    <p class="msg">نفرح بمعرفة المساجد التي تستخدم «رجال الفجر» لندعو لكم ونطوّر التطبيق. يُرسَل <b>اسم المسجد والمدينة وعدد الأولاد فقط</b> — لا أسماء أطفال ولا أرقام هواتف.</p>
    <div class="field"><label for="rg-m">اسم المسجد</label><input type="text" id="rg-m" maxlength="60" value="${esc((reg && reg.mosque) || S.mosque)}"></div>
    <div class="field"><label for="rg-c">المدينة / المنطقة</label><input type="text" id="rg-c" maxlength="50" placeholder="مثال: ريف دمشق - ببيلا" value="${esc((reg && reg.city) || '')}">
      <div class="err-msg" id="rg-err"></div></div>
    <div class="row"><button class="btn-ghost" data-act="modal-close">إلغاء</button><button class="btn-gold" id="rg-ok">${reg ? 'تحديث' : 'إرسال'}</button></div>
    <div class="row" style="margin-top:8px"><button class="btn-ghost" id="rg-wa">${IC.wa} أو أرسلها لنا على واتساب</button></div>`);
  const vals = () => ({ m: $('#rg-m').value.replace(/\s+/g, ' ').trim(), c: $('#rg-c').value.replace(/\s+/g, ' ').trim() });
  const valid = v => { if (v.m.length < 3 || v.c.length < 2){ $('#rg-err').textContent = 'اكتب اسم المسجد والمدينة'; return false; } return true; };
  const kidsBand = n => n === 0 ? '٠' : n <= 10 ? '١-١٠' : n <= 25 ? '١١-٢٥' : n <= 50 ? '٢٦-٥٠' : '+٥٠';
  $('#rg-ok').addEventListener('click', () => {
    const v = vals(); if (!valid(v)) return;
    const clean = t => t.replace(/[\/?#&]/g, ' ');
    track(`mosque/${clean(v.c)}/${clean(v.m)}`, `${v.m} — ${v.c} — أولاد: ${kidsBand(S.kids.length)}`);
    S.registered = { mosque: v.m, city: v.c, date: todayKey() };
    if (!S.mosque || S.mosque === 'مسجد ببيلا الكبير' && v.m !== S.mosque && S.demo) S.mosque = v.m;
    save(); closeModal(); render();
    toast(navigator.onLine ? 'وصلتنا بيانات مسجدكم، جزاكم الله خيراً 🤍' : 'ستُرسل البيانات عند اتصالك بالإنترنت 🤍');
  });
  $('#rg-wa').addEventListener('click', () => {
    const v = vals(); if (!valid(v)) return;
    const txt = `السلام عليكم 🌅\nمسجدنا يستخدم تطبيق «رجال الفجر»:\nالمسجد: ${v.m}\nالمدينة: ${v.c}\nعدد الأولاد المسجلين: ${ar(S.kids.length)}`;
    S.registered = { mosque: v.m, city: v.c, date: todayKey(), via: 'wa' }; save();
    track('event/register-whatsapp', 'تعريف مسجد عبر واتساب');
    window.open(`https://wa.me/${DEV_WA}?text=${encodeURIComponent(txt)}`, '_blank');
    closeModal(); render();
  });
}
function broadcastHelp(){""")
R("      case 'share-app': shareApp(); break;", "      case 'share-app': shareApp(); break;\n      case 'register': registerForm(); break;")
R("""      <button class="btn-ghost" id="st-export">⬇️ تصدير نسخة احتياطية</button>""",
"""      <button class="btn-ghost" data-act="register">🤍 ${S.registered ? 'تحديث بيانات مسجدك لدينا' : 'عرّفنا بمسجدك'}</button>
      <button class="btn-ghost" id="st-export">⬇️ تصدير نسخة احتياطية</button>""")
R("لا تُرسل أسماء الأطفال ولا أرقام الأهل ولا اسم المسجد أبداً.</div>",
  "لا تُرسل أسماء الأطفال ولا أرقام الأهل أبداً، ولا يُرسل اسم المسجد إلا إذا اخترت «عرّفنا بمسجدك».</div>")
R("  setTimeout(trackLaunch, 1500);", "  setTimeout(trackLaunch, 1500);\n  setTimeout(checkAnnounce, 2500);")
R("const APP_VERSION = '1.5';","const APP_VERSION = '1.6';")
open(p,'w',encoding='utf-8').write(s); print('ok')
