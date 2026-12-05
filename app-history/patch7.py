p='/home/claude/rijal-alfajr.html'; s=open(p,encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)
R("/* ---------- رسائل من المطوّر + «عرّفنا بمسجدك» ----------", r"""/* ---------- الإشعارات (OneSignal Web Push) ----------
   تعمل فقط بعد وضع معرّف التطبيق ONESIGNAL_APP_ID، وعلى رابط https.
   على الآيفون: يجب تثبيت التطبيق على الشاشة الرئيسية وفتحه من الأيقونة. */
const ONESIGNAL_APP_ID = '';
const PUSH_SCOPE = '/rijal-alfajr/push/onesignal/';
let pushReady = false;
function pushAvailable(){ return !!ONESIGNAL_APP_ID && /^https:$/.test(location.protocol) && 'Notification' in window && 'serviceWorker' in navigator; }
function initPush(){
  if (!pushAvailable()) return;
  window.OneSignalDeferred = window.OneSignalDeferred || [];
  const sc = document.createElement('script'); sc.src = 'https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js'; sc.defer = true;
  document.head.appendChild(sc);
  OneSignalDeferred.push(async OneSignal => {
    try {
      await OneSignal.init({ appId: ONESIGNAL_APP_ID, serviceWorkerPath: 'push/onesignal/OneSignalSDKWorker.js', serviceWorkerParam: { scope: PUSH_SCOPE } });
      pushReady = true;
      if (S.mosque) OneSignal.User.addTag('mosque', S.mosque.slice(0, 60));
      OneSignal.User.addTag('registered', S.registered ? 'yes' : 'no');
      OneSignal.Notifications.addEventListener('permissionChange', () => render());
      render();
    } catch(e){ console.warn('تعذّر تشغيل الإشعارات:', e); }
  });
}
function pushState(){
  if (!pushAvailable()) return 'na';
  if (Notification.permission === 'granted') return 'on';
  if (Notification.permission === 'denied') return 'blocked';
  return 'off';
}
async function enablePush(){
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
  if (ios && !isStandalone()){
    openModal(`<h3>🔔 تفعيل التنبيهات على الآيفون</h3><p class="msg">على الآيفون تعمل التنبيهات فقط بعد تثبيت التطبيق:<br>١. من Safari اضغط زر المشاركة.<br>٢. اختر «إضافة إلى الشاشة الرئيسية».<br>٣. افتح التطبيق من الأيقونة الجديدة، ثم اضغط «تفعيل التنبيهات».</p><div class="row"><button class="btn-gold" data-act="modal-close">حسناً</button></div>`);
    return;
  }
  if (!pushReady || !window.OneSignal){ toast('جاري تجهيز التنبيهات… حاول بعد لحظات'); return; }
  try {
    await OneSignal.Notifications.requestPermission();
    if (Notification.permission === 'granted'){ track('event/push-enabled', 'تفعيل التنبيهات'); toast('تم تفعيل التنبيهات 🔔'); }
    else toast('لم تُفعَّل التنبيهات — يمكنك تفعيلها من إعدادات الجوال', 'err');
  } catch(e){ toast('تعذّر تفعيل التنبيهات', 'err'); }
  render();
}
function pushBanner(){
  if (S.demo || pushState() !== 'off' || lsGet('rijalAlFajr.pushLater', '') === todayKey()) return '';
  return `<div class="alert-banner" style="background:#EEF8F7;border-color:rgba(20,184,166,.5);color:#0B5F56"><span>🔔 فعّل التنبيهات لتصلك رسائل فريق «رجال الفجر» والتحديثات المهمة.</span><button data-act="push-on">تفعيل</button></div>`;
}

/* ---------- رسائل من المطوّر + «عرّفنا بمسجدك» ----------""")
R("  ${campaignBanner()}\n", "  ${campaignBanner()}\n  ${pushBanner()}\n")
R("      case 'register': registerForm(); break;", "      case 'register': registerForm(); break;\n      case 'push-on': enablePush(); break;")
R("""      <button class="btn-ghost" data-act="register">""", """      ${pushAvailable() ? `<button class="btn-ghost" data-act="push-on">🔔 ${pushState() === 'on' ? 'التنبيهات مفعّلة ✓' : pushState() === 'blocked' ? 'التنبيهات محظورة — فعّلها من إعدادات الجوال' : 'تفعيل التنبيهات'}</button>` : ''}
      <button class="btn-ghost" data-act="register">""")
R("  setTimeout(checkAnnounce, 2500);", """  setTimeout(checkAnnounce, 2500);
  initPush();
  // فتح نافذة «عرّفنا بمسجدك» مباشرة عند الضغط على إشعار يحمل ?register=1
  try { const q = new URLSearchParams(location.search); if (q.get('register') === '1'){ history.replaceState(null, '', location.pathname); setTimeout(registerForm, 900); } } catch(e){}""")
R("لا تُرسل أسماء الأطفال ولا أرقام الأهل أبداً، ولا يُرسل اسم المسجد إلا إذا اخترت «عرّفنا بمسجدك».</div>",
  "لا تُرسل أسماء الأطفال ولا أرقام الأهل أبداً، ولا يُرسل اسم المسجد إلا إذا اخترت «عرّفنا بمسجدك» أو فعّلت التنبيهات (عبر خدمة OneSignal).</div>")
R("const APP_VERSION = '1.6';","const APP_VERSION = '1.7';")
open(p,'w',encoding='utf-8').write(s); print('ok')
