// خدمة العمل بدون إنترنت: تحفظ ملفات التطبيق والخطوط على الجهاز
const CACHE = 'rijal-alfajr-v47';
const FILES = ['./', './index.html', './manifest.json', './icon-192.png', './icon-512.png', './apple-touch-icon.png', './vendor/jsqr.min.js', './vendor/qrcode.min.js'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  // الخطوط: من الذاكرة أولاً ثم الشبكة
  if (url.host.includes('fonts.googleapis.com') || url.host.includes('fonts.gstatic.com')){
    e.respondWith(caches.open(CACHE).then(c => c.match(e.request).then(r => r || fetch(e.request).then(res => { c.put(e.request, res.clone()); return res; }))));
    return;
  }
  // ملفات التطبيق: الشبكة أولاً (لتصل التحديثات) ثم الذاكرة عند انقطاع الإنترنت
  if (url.origin === location.origin && !url.pathname.endsWith('.apk')){
    e.respondWith(fetch(e.request).then(res => { const cp = res.clone(); caches.open(CACHE).then(c => c.put(e.request, cp)); return res; })
      .catch(() => caches.match(e.request).then(r => r || caches.match('./index.html'))));
  }
});
