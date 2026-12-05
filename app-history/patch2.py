import re
p='/home/claude/rijal-alfajr.html'; s=open(p,encoding='utf-8').read()

# ---------- 1) CSS الشهادة الجديدة ----------
start=s.index("/* =========================================================\n   الشهادة")
end=s.index("#print-area{display:none}")
CERT_CSS=r"""/* =========================================================
   الشهادة (A4 عمودي 794×1123) — نمطان: ليلي فاخر / عاجي
   ========================================================= */
.cert{width:794px;height:1123px;position:relative;overflow:hidden;font-family:'Amiri','Traditional Arabic','Times New Roman',serif;
  --ink:#EEF2F8;--soft:#AFBED3;--accent:#E9CF74;--plaque:rgba(255,255,255,.035);--ring:#0B2545;
  --g1:#FBEDB5;--g2:#E2C057;--g3:#A8841A;
  background:radial-gradient(ellipse at 50% 28%,#16386a 0%,#0B2545 42%,#061428 100%);color:var(--ink)}
.cert.ivory{--ink:#0B2545;--soft:#3C5273;--accent:#8E6B0C;--plaque:rgba(201,162,39,.07);--ring:#FBF5E4;
  --g1:#DDB94F;--g2:#B08A1C;--g3:#6F520A;
  background:radial-gradient(ellipse at 50% 35%,#FFFEF9 0%,#FBF5E4 55%,#EFE2BF 100%)}
.cert .wm{position:absolute;inset:0;background-image:var(--pattern);background-size:64px;opacity:.06}
.cert.ivory .wm{opacity:.1}
.cert .f1{position:absolute;inset:16px;border:5px solid;border-image:linear-gradient(135deg,#8C6A0E,#F6E3A1 22%,#B8901E 45%,#F6E3A1 68%,#8C6A0E) 1}
.cert .f2{position:absolute;inset:28px;border:1.3px solid rgba(201,162,39,.95)}
.cert .f3{position:absolute;inset:34px;border:.8px solid rgba(201,162,39,.45)}
.cert .corner{position:absolute;width:176px;height:176px;overflow:visible}
.cert .c-tl{top:28px;left:28px}
.cert .c-tr{top:28px;right:28px;transform:scaleX(-1)}
.cert .c-bl{bottom:28px;left:28px;transform:scaleY(-1)}
.cert .c-br{bottom:28px;right:28px;transform:scale(-1,-1)}
.cert .lantern{position:absolute;top:34px;width:36px;height:150px;overflow:visible}
.cert .lan-r{right:118px} .cert .lan-l{left:118px}
.cert .content{position:absolute;inset:48px 66px 44px;display:flex;flex-direction:column;align-items:center;text-align:center}
.cert .arch{width:530px;height:274px;flex:none;filter:drop-shadow(0 12px 18px rgba(0,0,0,.35))}
.cert.ivory .arch{filter:drop-shadow(0 10px 16px rgba(11,37,69,.28))}
.cert .kicker{display:flex;align-items:center;gap:14px;margin-top:16px;font-family:'Cairo',sans-serif;font-weight:800;font-size:15px;color:var(--accent);letter-spacing:.4px}
.cert .kicker i{display:block;width:80px;height:1.5px;background:linear-gradient(90deg,transparent,#C9A227)}
.cert .kicker i:last-child{background:linear-gradient(-90deg,transparent,#C9A227)}
.cert .gold{background:linear-gradient(180deg,var(--g1) 0%,var(--g2) 50%,var(--g3) 100%);-webkit-background-clip:text;background-clip:text;color:var(--g2);-webkit-text-fill-color:transparent}
.cert .title{font-family:'Aref Ruqaa','Amiri',serif;font-weight:700;font-size:80px;line-height:1.2;filter:drop-shadow(0 3px 6px rgba(0,0,0,.25))}
.cert.ivory .title{filter:drop-shadow(0 2px 1px rgba(122,90,8,.15))}
.cert .plaque{position:relative;width:100%;margin-top:12px;padding:16px 30px 20px;background:var(--plaque);border:1.5px solid #C9A227}
.cert .plaque::before{content:"";position:absolute;inset:-8px;border:1px solid rgba(201,162,39,.5);pointer-events:none}
.cert .dm{position:absolute;width:14px;height:14px;background:linear-gradient(135deg,#F6E3A1,#B8901E);transform:rotate(45deg);box-shadow:0 0 0 4px var(--ring)}
.cert .dm.a{top:-15px;right:-15px} .cert .dm.b{top:-15px;left:-15px} .cert .dm.c{bottom:-15px;right:-15px} .cert .dm.d{bottom:-15px;left:-15px}
.cert .dm.t{top:-15px;left:50%;margin-left:-7px} .cert .dm.u{bottom:-15px;left:50%;margin-left:-7px}
.cert .lead{font-size:23px;color:var(--soft)}
.cert .lead b{color:var(--ink)}
.cert .name{font-family:'Aref Ruqaa','Amiri',serif;font-weight:700;line-height:1.3;max-width:100%;filter:drop-shadow(0 3px 6px rgba(0,0,0,.25))}
.cert.ivory .name{filter:drop-shadow(0 2px 2px rgba(122,90,8,.18))}
.cert .divider{width:340px;height:22px;margin-top:-6px}
.cert .body{font-size:26px;line-height:1.7;margin-top:4px;color:var(--ink)}
.cert .body .hl{color:var(--accent);font-weight:700}
.cert .hadith{margin-top:18px;font-size:19px;color:var(--soft);line-height:1.6}
.cert .hadith small{display:block;font-size:14px;color:var(--accent)}
.cert .foot{margin-top:auto;width:100%;display:grid;grid-template-columns:1fr 156px 1fr;align-items:end;gap:10px}
.cert .sig{font-family:'Cairo',sans-serif;text-align:center;padding-bottom:20px}
.cert .sig .lbl{font-size:14px;font-weight:800;color:var(--accent)}
.cert .sig .val{font-family:'Amiri',serif;font-size:20px;font-weight:700;color:var(--ink);min-height:34px;margin-top:4px;line-height:1.4}
.cert .sig .val.sm{font-size:16.5px}
.cert .sig .ln{height:1.5px;margin:4px 16px 0;background:linear-gradient(90deg,transparent,#C9A227 20%,#C9A227 80%,transparent)}
.cert .seal{width:156px;height:156px;filter:drop-shadow(0 6px 12px rgba(0,0,0,.35))}
.cert .serial{font-family:'Cairo',sans-serif;font-size:12px;font-weight:700;color:var(--soft);margin-top:4px;letter-spacing:.5px}
.cert-theme{margin:14px 14px 0}

"""
s=s[:start]+CERT_CSS+s[end:]

# ---------- 2) رأس التطبيق: سماء ليلية تتحول للفجر ----------
old_hdr=s[s.index(".hdr{\n"):s.index(".hdr-top{")]
new_hdr=""".hdr{
  position:relative;color:#fff;padding:18px 20px 92px;overflow:hidden;
  background:linear-gradient(180deg,#050f22 0%,#0B2545 38%,#162a57 66%,#3a3563 86%,#7a5160 100%);
  border-radius:0 0 30px 30px;
}
.hdr::before{content:"";position:absolute;inset:0;background-image:var(--pattern);background-size:56px;opacity:.05}
.hdr::after{content:"";position:absolute;left:50%;bottom:-70px;width:560px;height:200px;transform:translateX(-50%);
  background:radial-gradient(ellipse at center,rgba(243,198,107,.55) 0%,rgba(201,162,39,.18) 40%,transparent 70%)}
.hdr > *{position:relative;z-index:2}
.hdr .stars{position:absolute;inset:0;width:100%;height:100%;z-index:0}
.hdr .scene{position:absolute;left:0;right:0;bottom:0;width:100%;height:132px;z-index:1}
"""
s=s.replace(old_hdr,new_hdr)
s=s.replace(".skyline{position:absolute;left:0;right:0;bottom:0;width:100%;height:58px;z-index:0;opacity:.9}\n","")

# ---------- 3) دوال الرسم ----------
a=s.index("/** أفق المسجد أسفل الهيدر */"); b=s.index("/** حلقة تقدّم صغيرة */")
block=s[a:b]
seal=block[block.index("/** رسم ختم ذهبي"):block.index("/** ميدالية القبة")]
SCENES=r"""/** مولّد أرقام عشوائية ثابت (لتبقى النجوم بنفس المكان) */
function rng(seed){ let x = seed; return () => (x = (x * 16807) % 2147483647) / 2147483647; }
function starsSVG(n, w, maxY, seed){
  const r = rng(seed); let o = '';
  for (let i = 0; i < n; i++){
    const x = r() * w, y = r() * maxY, rad = r() * 1.2 + .35, op = r() * .6 + .3;
    o += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rad.toFixed(2)}" fill="#fff" opacity="${op.toFixed(2)}"/>`;
  }
  return o;
}
/** صورة ظلّية لمسجد بقبة ومئذنتين ونوافذ مضاءة (إحداثيات 600×310) */
function mosqueShape(sid, fill = '#050f22'){
  const win = [216, 244, 342, 370].map(x => `<path d="M${x} 296V276Q${x + 7} 264 ${x + 14} 276V296Z"/>`).join('');
  const wing = [130, 182, 408, 460].map(x => `<path d="M${x} 302V290Q${x + 5} 283 ${x + 10} 290V302Z"/>`).join('');
  const minaret = cx => `<rect x="${cx - 8}" y="112" width="16" height="198"/><rect x="${cx - 12}" y="160" width="24" height="5"/><rect x="${cx - 12}" y="206" width="24" height="5"/><path d="M${cx - 8} 112L${cx} 84 ${cx + 8} 112Z"/><rect x="${cx - 1}" y="72" width="2" height="14"/>`;
  return `<defs>
      <linearGradient id="${sid}lit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0BE"/><stop offset="1" stop-color="#E0A93A"/></linearGradient>
      <radialGradient id="${sid}bk" cx=".5" cy="1" r=".6"><stop offset="0" stop-color="#F3C66B" stop-opacity=".55"/><stop offset="1" stop-color="#F3C66B" stop-opacity="0"/></radialGradient></defs>
    <ellipse cx="300" cy="300" rx="300" ry="90" fill="url(#${sid}bk)"/>
    <g fill="${fill}">
      <rect x="0" y="294" width="600" height="16"/>
      <rect x="22" y="282" width="80" height="28"/><rect x="498" y="282" width="80" height="28"/>
      <rect x="120" y="268" width="360" height="42"/>
      <rect x="208" y="226" width="184" height="84"/>
      <path d="M222 230C222 188 258 166 300 156C342 166 378 188 378 230Z"/>
      <rect x="298.6" y="136" width="2.8" height="22"/><circle cx="300" cy="132" r="4"/>
      <path d="M168 270C168 248 182 236 196 232C210 236 224 248 224 270Z"/>
      <path d="M376 270C376 248 390 236 404 232C418 236 432 248 432 270Z"/>
      ${minaret(159)}${minaret(441)}
    </g>
    <g fill="url(#${sid}lit)">
      ${win}${wing}
      <path d="M286 310V270Q300 252 314 270V310Z"/>
      <rect x="157" y="128" width="4" height="11" rx="2"/><rect x="157" y="180" width="4" height="11" rx="2"/>
      <rect x="439" y="128" width="4" height="11" rx="2"/><rect x="439" y="180" width="4" height="11" rx="2"/>
      <rect x="222" y="226" width="156" height="3" opacity=".7"/>
    </g>`;
}
/** مشهد الرأس في التطبيق: نجوم + هلال + مسجد مضاء عند الفجر */
function headerScene(){
  return `<svg class="stars" viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <defs><radialGradient id="hmg"><stop offset="0" stop-color="#F6E3A1" stop-opacity=".45"/><stop offset="1" stop-color="#F6E3A1" stop-opacity="0"/></radialGradient>
      <mask id="hmm"><rect width="400" height="260" fill="#fff"/><circle cx="128" cy="62" r="11" fill="#000"/></mask></defs>
      ${starsSVG(46, 400, 170, 7)}
      <circle cx="122" cy="66" r="26" fill="url(#hmg)"/><circle cx="122" cy="66" r="13" fill="#F6E3A1" mask="url(#hmm)"/>
    </svg>
    <svg class="scene" viewBox="0 70 600 240" preserveAspectRatio="xMidYMax slice" aria-hidden="true">${mosqueShape('hs', '#040e1e')}</svg>`;
}
const ARCH_IN = 'M24 310V172C24 100 205 60 300 18C395 60 576 100 576 172V310Z';
const ARCH_OUT = 'M10 310V170C10 92 200 46 300 3C400 46 590 92 590 170V310';
/** نافذة المحراب: سماء الفجر + البسملة + المسجد المضاء */
function archScene(sid){
  return `<svg class="arch" viewBox="0 0 600 312"><defs>
      <linearGradient id="${sid}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040d1f"/><stop offset=".42" stop-color="#0B2545"/><stop offset=".66" stop-color="#1c2c58"/><stop offset=".84" stop-color="#4b3b66"/><stop offset="1" stop-color="#c5824b"/></linearGradient>
      <linearGradient id="${sid}gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8C6A0E"/><stop offset=".3" stop-color="#F6E3A1"/><stop offset=".55" stop-color="#C9A227"/><stop offset=".8" stop-color="#F6E3A1"/><stop offset="1" stop-color="#8C6A0E"/></linearGradient>
      <radialGradient id="${sid}mg"><stop offset="0" stop-color="#F6E3A1" stop-opacity=".5"/><stop offset="1" stop-color="#F6E3A1" stop-opacity="0"/></radialGradient>
      <clipPath id="${sid}cl"><path d="${ARCH_IN}"/></clipPath>
      <mask id="${sid}mm"><rect width="600" height="312" fill="#fff"/><circle cx="102" cy="144" r="17" fill="#000"/></mask></defs>
    <g clip-path="url(#${sid}cl)">
      <rect width="600" height="312" fill="url(#${sid}sky)"/>
      ${starsSVG(80, 600, 220, 11)}
      <circle cx="94" cy="150" r="44" fill="url(#${sid}mg)"/>
      <circle cx="94" cy="150" r="20" fill="#F6E3A1" mask="url(#${sid}mm)"/>
      <text x="300" y="104" text-anchor="middle" font-family="Amiri,serif" font-weight="700" font-size="25" fill="#F1D98A">بسم الله الرحمن الرحيم</text>
      ${mosqueShape(sid, '#040e1e')}
    </g>
    <path d="${ARCH_IN}" fill="none" stroke="url(#${sid}gd)" stroke-width="4"/>
    <path d="${ARCH_OUT}" fill="none" stroke="url(#${sid}gd)" stroke-width="1.4"/>
    <path d="M2 310H598" stroke="url(#${sid}gd)" stroke-width="4"/>
    <path d="M300 3l6 7-6 7-6-7z" fill="url(#${sid}gd)"/>
  </svg>`;
}
/** فانوس رمضاني ذهبي مضاء */
function lanternSVG(cls, sid){
  return `<svg class="lantern ${cls}" viewBox="0 0 40 150"><defs>
      <radialGradient id="${sid}lg"><stop offset="0" stop-color="#FFE7A3" stop-opacity=".85"/><stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></radialGradient>
      <linearGradient id="${sid}lm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6E3A1"/><stop offset=".5" stop-color="#C9A227"/><stop offset="1" stop-color="#8C6A0E"/></linearGradient></defs>
    <line x1="20" y1="0" x2="20" y2="62" stroke="#C9A227" stroke-width="1.2"/>
    <circle cx="20" cy="94" r="30" fill="url(#${sid}lg)"/>
    <path d="M12 71L20 59 28 71Z" fill="url(#${sid}lm)"/>
    <path d="M11 72H29L34 92 29 114H11L6 92Z" fill="#FFE7A3" fill-opacity=".9" stroke="url(#${sid}lm)" stroke-width="2"/>
    <path d="M20 72V114M8 92H32M14 72L11 114M26 72L29 114" stroke="url(#${sid}lm)" stroke-width=".9"/>
    <path d="M12 114L20 127 28 114Z" fill="url(#${sid}lm)"/><circle cx="20" cy="131" r="2.4" fill="#C9A227"/></svg>`;
}
/** زخرفة زاوية على شكل مروحة بتلات */
function cornerSVG(pos, sid){
  let petals = '';
  for (const a of [0, 22.5, 45, 67.5, 90]){
    petals += `<path d="M10 10C38-2 76 4 100 10C76 16 38 22 10 10Z" transform="rotate(${a} 10 10)" fill="url(#${sid})" fill-opacity=".16" stroke="url(#${sid})" stroke-width="1.1"/>
      <path d="M10 10C30 4 54 7 66 10C54 13 30 16 10 10Z" transform="rotate(${a} 10 10)" fill="url(#${sid})"/>`;
  }
  let dots = '';
  for (const a of [11.25, 33.75, 56.25, 78.75]){ const t = a * Math.PI / 180; dots += `<circle cx="${(10 + 116 * Math.cos(t)).toFixed(1)}" cy="${(10 + 116 * Math.sin(t)).toFixed(1)}" r="2.6" fill="url(#${sid})"/>`; }
  return `<svg class="corner ${pos}" viewBox="0 0 176 176" fill="none"><defs><linearGradient id="${sid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6E3A1"/><stop offset=".5" stop-color="#C9A227"/><stop offset="1" stop-color="#8C6A0E"/></linearGradient></defs>
    ${petals}
    <path d="M10 118A108 108 0 0 0 118 10" stroke="url(#${sid})" stroke-width="1.5"/>
    <path d="M10 134A124 124 0 0 0 134 10" stroke="url(#${sid})" stroke-width=".8"/>
    ${dots}
    <path d="M146 10H176M10 146V176" stroke="url(#${sid})" stroke-width="1.2"/>
    <path d="M152 4l6 6-6 6-6-6zM4 152l6-6 6 6-6 6z" fill="url(#${sid})"/>
    <circle cx="10" cy="10" r="9" fill="url(#${sid})"/><circle cx="10" cy="10" r="4" fill="#0B2545"/></svg>`;
}
"""
DIV=block[block.index("const DIVIDER"):]
s=s[:a]+SCENES+seal+DIV+s[b:]
s=s.replace("${nav}${SKYLINE}</header>","${nav}${headerScene()}</header>")

# ---------- 4) الشهادة ----------
a=s.index("/** تصميم الشهادة الكامل */"); b=s.index("/** تكبير/تصغير الشهادة")
CERT_JS=r"""/** تصميم الشهادة الكامل */
function certHTML(k, sid){
  const c = S.certs[k.id];
  const nameLen = [...k.name].length;
  const nameSize = nameLen > 22 ? 56 : nameLen > 16 ? 66 : nameLen > 11 ? 78 : 88;
  const h = hijri(c.date), g = greg(c.date);
  const streakWord = c.mode === 'streak' ? ' متتالياً' : '';
  const theme = S.certTheme === 'ivory' ? 'ivory' : 'night';
  return `<div class="cert ${theme}">
    <div class="wm"></div>
    <div class="f1"></div><div class="f2"></div><div class="f3"></div>
    ${cornerSVG('c-tl', sid + 'c1')}${cornerSVG('c-tr', sid + 'c2')}${cornerSVG('c-bl', sid + 'c3')}${cornerSVG('c-br', sid + 'c4')}
    ${lanternSVG('lan-r', sid + 'l1')}${lanternSVG('lan-l', sid + 'l2')}
    <div class="content">
      ${archScene(sid + 'a')}
      <div class="kicker"><i></i>حملة رجال الفجر · ${esc(S.mosque)}<i></i></div>
      <div class="title gold">شهادة تكريم</div>
      <div class="plaque"><span class="dm a"></span><span class="dm b"></span><span class="dm c"></span><span class="dm d"></span><span class="dm t"></span><span class="dm u"></span>
        <div class="lead">يتشرّف <b>${esc(S.mosque)}</b> بمنح البطل</div>
        <div class="name gold" style="font-size:${nameSize}px">${esc(k.name)}</div>
        ${DIVIDER}
        <div class="body">تقديراً لمواظبته على <span class="hl">صلاة الفجر في المسجد</span><br>لمدة <span class="hl">أربعين يوماً${streakWord}</span>، جعله الله من رجال الفجر</div>
      </div>
      <div class="hadith">«بشّر المشّائين في الظُّلَم إلى المساجد بالنور التامّ يوم القيامة»<small>رواه أبو داود والترمذي</small></div>
      <div class="foot">
        <div class="sig"><div class="lbl">إمام المسجد</div><div class="val">${esc(S.imam) || '&nbsp;'}</div><div class="ln"></div></div>
        ${sealSVG('seal', sid + 'sl')}
        <div class="sig"><div class="lbl">تاريخ الإصدار</div><div class="val sm">${esc(h)}${h ? '<br>' : ''}${esc(g)}</div><div class="ln"></div></div>
      </div>
      <div class="serial">رقم الشهادة: ${ar(String(c.no).padStart(3, '0'))}</div>
    </div></div>`;
}
"""
s=s[:a]+CERT_JS+s[b:]

# ---------- 5) اختيار نمط الشهادة ----------
s=s.replace("""    <div class="cert-stage" id="cert-stage">${certHTML(k, 'v')}</div>""","""    <div class="cert-stage" id="cert-stage">${certHTML(k, 'v')}</div>
    <div class="seg cert-theme"><button data-act="cert-theme" data-t="night" class="${S.certTheme !== 'ivory' ? 'on' : ''}">🌙 ليلي فاخر</button><button data-act="cert-theme" data-t="ivory" class="${S.certTheme === 'ivory' ? 'on' : ''}">📜 عاجي (يوفّر الحبر)</button></div>""")
s=s.replace("      case 'imam': imamForm(); break;","      case 'imam': imamForm(); break;\n      case 'cert-theme': S.certTheme = el.dataset.t; save(); render(); break;")
s=s.replace("mosque:'مسجد ببيلا الكبير', imam:''","mosque:'مسجد ببيلا الكبير', imam:'', certTheme:'night'")
s=s.replace(".cert-stage{margin:-40px 14px 0;",".cert-stage{margin:-56px 14px 0;")
open(p,'w',encoding='utf-8').write(s)
print('ok', 'SKYLINE' in s, 'medallionSVG' in s)
