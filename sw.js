// Çevrimdışı çalışma için önbellek. Uygulamayı güncellediğinde SURUM değerini artır.
const SURUM = "kumas-maliyet-v24";
const DOSYALAR = ["./", "./index.html", "./manifest.json",
  "./icon-192.png", "./icon-512.png", "./apple-touch-icon.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(SURUM).then(c => c.addAll(DOSYALAR)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== SURUM).map(x => caches.delete(x))))
    .then(() => self.clients.claim()));
});
// Önce ağ, internet yoksa önbellek
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  // Kendi dosyalarımızda her seferinde sunucuya "değişti mi?" diye sorulur
  const kendi = new URL(e.request.url).origin === location.origin;
  const ag = (kendi || e.request.mode === "navigate") ? fetch(e.request.url, { cache: "no-cache" }) : fetch(e.request);
  e.respondWith(
    ag.then(r => {
      const kopya = r.clone();
      caches.open(SURUM).then(c => c.put(e.request, kopya));
      return r;
    }).catch(() => caches.match(e.request).then(r => r || caches.match("./index.html")))
  );
});
