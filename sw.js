/* Cuaderno de plantas medicinales: funciona sin conexión.
   Lo básico se guarda al instalar; las láminas, al abrirlas o con el botón «Guardar todas las láminas».
   Siempre muestra lo guardado y lo actualiza en segundo plano.
   Las láminas van en una caché aparte que NO se borra al cambiar de versión. */
const CACHE = 'cuaderno-plantas-v32';
const LAMINAS = 'cuaderno-plantas-laminas'; // el mismo nombre se usa en index.html
const CORE = ['./', 'index.html', 'datos.js', 'rem.js', 'packs.js', 'confus.js', 'fuentes.js', 'cultivo.js', 'farma.js', 'glosario.js', 'ilus/index.js', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png'];
const esLamina = u => /\/ilus\/[^/]+\.js$/.test(new URL(u).pathname) && !/\/ilus\/index\.js$/.test(new URL(u).pathname);
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    // Solo las versiones viejas de ESTA app: las demás apps comparten el mismo almacén (github.io)
    const viejas = (await caches.keys()).filter(k => k.startsWith('cuaderno-plantas-v') && k !== CACHE);
    const lam = await caches.open(LAMINAS);
    for (const k of viejas) {
      try {
        const c = await caches.open(k);
        for (const r of await c.keys()) if (esLamina(r.url) && !(await lam.match(r.url))) await lam.put(r.url, await c.match(r));
      } catch (err) { /* si no se pueden rescatar, se volverán a descargar */ }
      await caches.delete(k);
    }
    await self.clients.claim();
  })());
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(caches.open(esLamina(req.url) ? LAMINAS : CACHE).then(async c => {
    const hit = await c.match(req, {ignoreSearch: true});
    const net = fetch(req).then(r => { if (r && r.ok) c.put(req, r.clone()).catch(() => {}); return r; }).catch(() => hit || Response.error());
    return hit || net;
  }));
});
