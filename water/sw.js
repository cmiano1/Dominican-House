/* Service worker for the water site. Written by water/src/sw_build.py: edit that file, not this one. */
'use strict';
const V = '0dc9858f0045';
const SCOPE = new URL('./', self.location).href;
// Cache Storage is shared by the whole github.io origin, so names carry this folder's path and
// cleanup only ever touches this site's own caches.
const PREFIX = 'agua-mogotes:' + new URL(SCOPE).pathname + ':';
const CACHE = PREFIX + V;          // this version: pages, images, icons, manifest
const FONTS = PREFIX + 'fonts';    // Google Fonts, kept from version to version
// Saved on install: [path, first 16 hex digits of the file's SHA-256]
const PRE = [
  ["./", "fc72a485d1d1b2da"],
  ["index.html", "fc72a485d1d1b2da"],
  ["work.html", "1afcffce58dc19d0"],
  ["drinking.html", "705b9a041119363d"],
  ["casa.html", "ad1816ed2132a8a8"],
  ["journal.html", "33a3c0fc3a49427f"],
  ["manifest.webmanifest", "41fcdcda43076131"],
  ["catchment.jpg", "bfa289623c138ab2"],
  ["catchment_es.jpg", "7a17143dfffc2d74"],
  ["icons/apple-touch-icon.png", "62cacb7f5d1f90e3"],
  ["icons/favicon.svg", "e510c3de61b64839"],
  ["icons/icon-192.png", "14e8a3d2cf4124c8"],
  ["icons/icon-32.png", "f657f18e9c34411b"],
  ["icons/icon-512.png", "6b8db18b50d83aa8"],
  ["icons/icon-maskable-512.png", "8b69396b33489f23"],
  ["parts/adp.jpg", "775b61db96cbd8b6"],
  ["parts/bag.jpg", "1a69efd471055715"],
  ["parts/bit.jpg", "c00c1539b5994d79"],
  ["parts/bkt.jpg", "78c9e4d3f6d7b68f"],
  ["parts/bulk.jpg", "2838660ac679b29d"],
  ["parts/cap.jpg", "647a1384c5e9fbea"],
  ["parts/cap2.jpg", "647a1384c5e9fbea"],
  ["parts/cart.jpg", "13f14d30146f1d4b"],
  ["parts/cmp.jpg", "7501ac20e68136bc"],
  ["parts/cpl.jpg", "2cc10e8d8959031c"],
  ["parts/elb.jpg", "41028af62c329a65"],
  ["parts/flt.jpg", "7da8f7706563de8d"],
  ["parts/gau.jpg", "c302b06c87d4767b"],
  ["parts/gau2.jpg", "7ba2cfc0f0acd45b"],
  ["parts/glue.jpg", "d4c6041936540e3f"],
  ["parts/gmt.jpg", "09bd318ae7bc780e"],
  ["parts/hole.jpg", "58df481976d1b26d"],
  ["parts/mesh.jpg", "f174dc792fe6b1bd"],
  ["parts/pipe.jpg", "3e4a8c4e8b8abf56"],
  ["parts/saw.jpg", "21513d41a3c4c8aa"],
  ["parts/seal.jpg", "5d366799427a6b4f"],
  ["parts/sil.jpg", "de9e7b2181d5321c"],
  ["parts/tee.jpg", "ef135f15e766d59f"],
  ["parts/tef.jpg", "69587a68225c8e93"],
  ["parts/tie.jpg", "8223890992a5a2e7"],
  ["parts/uni.jpg", "220b82c8164a01cf"],
  ["parts/vlv.jpg", "49e212110a2f46ba"],
  ["parts_lg/adp.jpg", "f62ca659eba12db3"],
  ["parts_lg/bag.jpg", "04c28e02d0300702"],
  ["parts_lg/bit.jpg", "fe1e792139b0fbd2"],
  ["parts_lg/bkt.jpg", "ba5e4aa7ba9b25fe"],
  ["parts_lg/bulk.jpg", "74823ab309667799"],
  ["parts_lg/cap.jpg", "b81ee4ff942953a0"],
  ["parts_lg/cap2.jpg", "b81ee4ff942953a0"],
  ["parts_lg/cart.jpg", "e81df8a27fc34a53"],
  ["parts_lg/cmp.jpg", "789c3e8bcc4ec38c"],
  ["parts_lg/cpl.jpg", "e7a4729edcdac0fa"],
  ["parts_lg/elb.jpg", "217e65ba1bc140a5"],
  ["parts_lg/flt.jpg", "26b077ec9d4fae1b"],
  ["parts_lg/gau.jpg", "3c71d2f44e2eefd3"],
  ["parts_lg/gau2.jpg", "b09f631b7511855f"],
  ["parts_lg/glue.jpg", "0d26bb6e76734d60"],
  ["parts_lg/gmt.jpg", "50078a2660a4558d"],
  ["parts_lg/hole.jpg", "a3cbfc631ae364ff"],
  ["parts_lg/mesh.jpg", "40de1d8321af9a53"],
  ["parts_lg/pipe.jpg", "d7e6647a80c4cffd"],
  ["parts_lg/saw.jpg", "7916d85b90bdc648"],
  ["parts_lg/seal.jpg", "614137e952b8e26e"],
  ["parts_lg/sil.jpg", "53ed9ac82a1a11df"],
  ["parts_lg/tee.jpg", "f7b81541f2de77f2"],
  ["parts_lg/tef.jpg", "c493812a0401f42b"],
  ["parts_lg/tie.jpg", "b170971c7555cced"],
  ["parts_lg/uni.jpg", "2e648106736f2925"],
  ["parts_lg/vlv.jpg", "7dc20c9e3e8f3cd2"],
  ["preview.jpg", "a619391d08a553c6"],
  ["profile.png", "3ac6889ed1377e12"],
  ["profile_es.png", "c78f470bc1d170bf"],
  ["site/brokenvalve.jpg", "5f9197e742b562e3"],
  ["site/exposedpipe.jpg", "fdf0d1e6e54a20c2"],
  ["site/filters.jpg", "5419e566028be53f"],
  ["site/hole.jpg", "22d115e31755df37"],
  ["site/house.jpg", "26bfff14f6444564"],
  ["site/intake.jpg", "b0f30ffc6b4d4ec8"],
  ["site/leak.jpg", "8c561c0bcac6ad1d"],
  ["site/mesh.jpg", "7d9fc40b7d7f4563"],
  ["site/pool2025.jpg", "363b75fbd7814dbf"],
  ["site/pump2024.jpg", "fb088d52f01edc05"],
  ["site/reducer.jpg", "dab67f1cee5243b1"],
  ["site/stub.jpg", "434b0051b6a7f634"],
  ["site/stubvalve.jpg", "aa3c5794fb290443"],
  ["site/tinaco.jpg", "9de67751bb4ed8a4"],
  ["site/upper.jpg", "a6b61435b2f462ac"],
  ["site/valve.jpg", "a1ea729b9c0cd3bb"],
  ["site/wrap.jpg", "56d38c87f35990bb"],
  ["system_map.jpg", "15165b84608b48a8"],
  ["system_map_es.jpg", "10381ff7ab77d31c"]
];
// The Google Fonts stylesheets the pages link to
const FONT_CSS = [
  "https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Barlow+Condensed:wght@600;700&display=swap",
  "https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Barlow+Condensed:wght@500;600;700&display=swap"
];
const FONT_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com'];
const WAIT = 3000;                 // ms a page waits for the network before showing the saved copy

const sleep = ms => new Promise(r => setTimeout(r, ms));
const bare = url => { const u = new URL(url); u.search = ''; u.hash = ''; return u.href; };
const hex = buf => Array.from(new Uint8Array(buf), b => b.toString(16).padStart(2, '0')).join('');
const digest = async res => hex(await crypto.subtle.digest('SHA-256', await res.arrayBuffer())).slice(0, 16);
// a redirected response cannot answer a page request, so keep only its body and headers
const plain = res => res.redirected ? new Response(res.body, {status: res.status, statusText: res.statusText, headers: res.headers}) : res;
const noFont = () => new Response('', {headers: {'Content-Type': 'text/css'}});
const cors = url => fetch(url, {mode: 'cors', credentials: 'omit'});

// One precache entry: reuse an identical copy saved earlier (this version or an older one), else download.
async function fill(cache, saved, path, rev) {
  const url = new URL(path, SCOPE).href;
  for (const c of saved) {
    const hit = await c.match(url);
    if (hit && await digest(hit.clone()) === rev) {
      if (c !== cache) await cache.put(url, hit);
      return;
    }
  }
  let res = await fetch(url);                                   // may come from the browser's HTTP cache
  if (!res.ok || await digest(res.clone()) !== rev) res = await fetch(url, {cache: 'reload'});
  if (!res.ok) throw new Error('precache ' + path + ': HTTP ' + res.status);
  await cache.put(url, plain(res));
}

// Save the Google Fonts CSS the pages use and its Latin font files, so the first visit is enough.
async function warmFonts() {
  const cache = await caches.open(FONTS);
  await Promise.all(FONT_CSS.map(async href => {
    let css = await cache.match(href, {ignoreVary: true});
    if (!css) {
      const res = await cors(href);
      if (!res.ok) return;
      await cache.put(href, res.clone());
      css = res;
    }
    const files = [];
    (await css.text()).replace(/\/\*\s*latin\s*\*\/\s*@font-face\s*\{[^}]*?url\((https:\/\/fonts\.gstatic\.com\/[^)\s'"]+)\)/g, (m, u) => files.push(u));
    await Promise.all(files.map(async u => {
      if (await cache.match(u, {ignoreVary: true})) return;
      const res = await cors(u);
      if (res.ok) await cache.put(u, res);
    }));
  }));
}

self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    const names = (await caches.keys()).filter(n => n.startsWith(PREFIX) && n !== CACHE && n !== FONTS);
    const saved = [cache].concat(await Promise.all(names.map(n => caches.open(n))));
    await Promise.all(PRE.map(([path, rev]) => fill(cache, saved, path, rev)));
    await Promise.race([warmFonts().catch(() => {}), sleep(15000)]);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    for (const n of await caches.keys())
      if (n.startsWith(PREFIX) && n !== CACHE && n !== FONTS) await caches.delete(n);
    if (self.registration.navigationPreload) await self.registration.navigationPreload.enable().catch(() => {});
    await self.clients.claim();
  })());
});

// Pages: network first; after WAIT ms, or when the network fails, the saved copy.
async function page(key, net) {
  let res;
  try { res = await Promise.race([net, sleep(WAIT)]); } catch (e) {}
  if (res && res.status < 500) return res;
  const hit = await (await caches.open(CACHE)).match(key, {ignoreSearch: true, ignoreVary: true});
  if (hit) return hit;
  return res || net;
}

// Images, icons, manifest: saved copy first.
async function asset(event) {
  const cache = await caches.open(CACHE);
  const key = bare(event.request.url);
  const hit = await cache.match(key, {ignoreVary: true});
  if (hit) return hit;
  const res = await fetch(event.request);
  if (res.ok && res.type === 'basic') event.waitUntil(cache.put(key, res.clone()).catch(() => {}));
  return res;
}

// Google Fonts: saved copy first, refreshed in the background. A stylesheet that is not saved yet
// holds up the first paint, so after WAIT ms (or on failure) the page goes on without it.
async function fonts(event) {
  const url = event.request.url;
  const cache = await caches.open(FONTS);
  const hit = await cache.match(url, {ignoreVary: true});
  const net = cors(url).then(res => res.ok ? cache.put(url, res.clone()).then(() => res) : res);
  event.waitUntil(net.catch(() => {}));
  if (hit) return hit;
  if (new URL(url).hostname === FONT_HOSTS[0])
    return Promise.race([net.then(res => res.ok ? res : noFont()), sleep(WAIT).then(noFont)]).catch(noFont);
  return net;
}

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;
  if (req.cache === 'only-if-cached' && req.mode !== 'same-origin') return;
  const url = new URL(req.url);
  if (FONT_HOSTS.includes(url.hostname)) { event.respondWith(fonts(event)); return; }
  if (!req.url.startsWith(SCOPE)) return;
  if (req.mode === 'navigate') {
    const key = bare(req.url);
    let save = Promise.resolve();
    const net = (async () => {
      const res = (await event.preloadResponse) || await fetch(req);
      if (res.ok && res.type === 'basic') {
        const copy = res.clone();
        save = caches.open(CACHE).then(c => c.put(key, plain(copy)));
      }
      return res;
    })();
    event.waitUntil(net.then(() => save, () => {}).catch(() => {}));
    event.respondWith(page(key, net));
    return;
  }
  if (req.destination === 'image' || req.destination === 'manifest' || /\.(jpe?g|png|svg|webp|gif|ico|webmanifest)$/i.test(url.pathname))
    event.respondWith(asset(event));
});
