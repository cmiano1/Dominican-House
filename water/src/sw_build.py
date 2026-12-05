#!/usr/bin/env python3
# Writes water/sw.js, the service worker that keeps the water site usable up the hill with weak or no
# signal. Run it last in every build, after the pages and images are final:
#     python3 water/src/sw_build.py
#
# What the worker does:
# - Saves the site on the first visit: ./, the five pages, the manifest, the icons, the WhatsApp preview and
#   every image under water/ (src/ excluded), except the journal's own photos and maps (water/journal/).
# - The journal's photos are saved the first time they are viewed (the "saved copy first" rule for images
#   below), not on the first visit, so the first download stays small as the journal grows. They count in
#   the version hash all the same, so a changed journal photo still ships a new cache.
# - The cache name carries a hash of all those files, so any change to a page or an image ships a new
#   cache. Files that did not change are copied over from the old cache instead of downloaded again,
#   which matters on mobile data. An install cut off by weak signal resumes where it stopped.
# - Pages: network first, but after 3 seconds without an answer the saved copy is shown (the network
#   answer still updates the saved copy for next time). ?lang= and other query strings are ignored
#   when looking up a saved page.
# - Images, icons and the manifest: saved copy first.
# - Google Fonts (CSS and font files): saved copy first, refreshed in the background, in a cache that
#   survives new versions. The first install also saves the fonts the pages use, so text keeps its
#   fonts offline after one visit.
# - Old caches of this site are deleted on activate; the new worker takes over at once.
import hashlib, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
WATER = os.path.dirname(HERE)
PAGES = ['index.html', 'work.html', 'drinking.html', 'casa.html', 'journal.html']
IMAGES = ('.jpg', '.jpeg', '.png', '.svg', '.webp', '.gif', '.ico')
SKIP_DIRS = {'src'}
LAZY_DIRS = {'journal'}   # images saved when first viewed, not on install

JS = r"""/* Service worker for the water site. Written by water/src/sw_build.py: edit that file, not this one. */
'use strict';
const V = '__VERSION__';
const SCOPE = new URL('./', self.location).href;
// Cache Storage is shared by the whole github.io origin, so names carry this folder's path and
// cleanup only ever touches this site's own caches.
const PREFIX = 'agua-mogotes:' + new URL(SCOPE).pathname + ':';
const CACHE = PREFIX + V;          // this version: pages, images, icons, manifest
const FONTS = PREFIX + 'fonts';    // Google Fonts, kept from version to version
// Saved on install: [path, first 16 hex digits of the file's SHA-256]
const PRE = __PRECACHE__;
// The Google Fonts stylesheets the pages link to
const FONT_CSS = __FONT_CSS__;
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
"""


def rev(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]


def images(lazy=False):
    """Every image under water/ (src/ excluded), relative to water/, sorted: those in LAZY_DIRS when lazy, else the rest."""
    out = []
    for root, dirs, files in os.walk(WATER):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith('.'))
        for f in sorted(files):
            if f.lower().endswith(IMAGES):
                rel = os.path.relpath(os.path.join(root, f), WATER).replace(os.sep, '/')
                if (rel.split('/')[0] in LAZY_DIRS) == lazy:
                    out.append(rel)
    return sorted(out)


def precache_list():
    """Paths relative to water/, in a stable order: pages, manifest, then every image (icons included) outside LAZY_DIRS."""
    out = [p for p in PAGES if os.path.exists(os.path.join(WATER, p))]
    for p in ['index.html', 'manifest.webmanifest']:
        if not os.path.exists(os.path.join(WATER, p)):
            raise SystemExit('sw_build: missing water/%s' % p)
    out.append('manifest.webmanifest')
    return out + images()


def font_css(pages):
    """The Google Fonts stylesheets the built pages link to."""
    found = []
    for p in pages:
        for href in re.findall(r'href="(https://fonts\.googleapis\.com/css2?\?[^"]+)"', open(os.path.join(WATER, p), encoding='utf-8').read()):
            href = html.unescape(href)
            if href not in found:
                found.append(href)
    return found


def build():
    paths = precache_list()
    entries = [['./', rev(os.path.join(WATER, 'index.html'))]] + [[p, rev(os.path.join(WATER, p))] for p in paths]
    lazy = [[p, rev(os.path.join(WATER, p))] for p in images(lazy=True)]
    fonts = font_css([p for p in paths if p.endswith('.html')])
    # the journal's photos are not precached, but a change to one still makes a new version (and so a fresh copy)
    version = hashlib.sha256((JS + json.dumps(entries) + json.dumps(fonts) + (json.dumps(lazy) if lazy else '')).encode()).hexdigest()[:12]
    pre = '[\n' + ',\n'.join('  ' + json.dumps(e) for e in entries) + '\n]'
    js = JS.replace('__VERSION__', version).replace('__PRECACHE__', pre).replace('__FONT_CSS__', json.dumps(fonts, indent=2))
    with open(os.path.join(WATER, 'sw.js'), 'w', encoding='utf-8') as fh:
        fh.write(js)
    size = sum(os.path.getsize(os.path.join(WATER, p)) for p in paths)
    lsize = sum(os.path.getsize(os.path.join(WATER, p)) for p, _ in lazy)
    print('sw.js: version %s, %d files precached (%.2f MB), %d font stylesheets; %d journal pictures saved when viewed (%.2f MB)'
          % (version, len(entries), size / 1e6, len(fonts), len(lazy), lsize / 1e6))
    return version


if __name__ == '__main__':
    build()
