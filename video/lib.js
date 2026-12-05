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
function sealSVG(cls = 'seal', sid = 's'){
  const n = 36, pts = [];
  for (let i = 0; i < n * 2; i++){ const r = i % 2 ? 69 : 78; const a = Math.PI * i / n; pts.push((80 + r * Math.sin(a)).toFixed(1) + ',' + (80 - r * Math.cos(a)).toFixed(1)); }
  return `<svg class="${cls}" viewBox="0 0 160 160"><defs>
    <linearGradient id="${sid}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6E3A1"/><stop offset=".45" stop-color="#C9A227"/><stop offset="1" stop-color="#7A5A08"/></linearGradient>
    <radialGradient id="${sid}n" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#1d4479"/><stop offset="1" stop-color="#0B2545"/></radialGradient></defs>
    <polygon points="${pts.join(' ')}" fill="url(#${sid}g)"/>
    <circle cx="80" cy="80" r="63" fill="url(#${sid}n)" stroke="url(#${sid}g)" stroke-width="2.5"/>
    <circle cx="80" cy="80" r="56" fill="none" stroke="#C9A227" stroke-width=".9" stroke-dasharray="2 3"/>
    <text x="80" y="57" text-anchor="middle" font-family="Cairo,sans-serif" font-weight="800" font-size="12" fill="#E9CF74">رجال الفجر</text>
    <text x="80" y="98" text-anchor="middle" font-family="Cairo,sans-serif" font-weight="900" font-size="44" fill="url(#${sid}g)">٤٠</text>
    <text x="80" y="117" text-anchor="middle" font-family="Cairo,sans-serif" font-weight="800" font-size="12" fill="#E9CF74">يوماً</text>
    <path d="M58 64h44" stroke="#C9A227" stroke-width=".8"/><path d="M60 124h40" stroke="#C9A227" stroke-width=".8"/>
  </svg>`;
}
const ar = v => String(v).replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]);
