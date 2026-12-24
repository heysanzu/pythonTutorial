const VERSION = "c95417a10e";
const SHELL_CACHE = `shell-${VERSION}`;
const RUNTIME_CACHE = "runtime-v1";
const RUNTIME_LIMIT = 500;

const SHELL = [
  "./",
  "index.html",
  "manifest.webmanifest",
  "css/style.css",
  "js/icons.js",
  "js/markdown.js",
  "js/highlight.js",
  "js/diagrams.js",
  "js/news.js",
  "js/export.js",
  "js/runtime.js",
  "js/ide.js",
  "js/visualizer.js",
  "js/cheats.js",
  "js/app.js",
  "js/static-page.js",
  "js/pwa.js",
  "js/pyodide-worker.js",
  "fonts/comic_sans_regular.ttf",
  "assets/icon-192.png",
  "assets/favicon-32.png",
  "lessons.json"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(SHELL_CACHE)
      .then((cache) => Promise.allSettled(SHELL.map((url) => cache.add(url))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((names) =>
        Promise.all(names.filter((n) => n.startsWith("shell-") && n !== SHELL_CACHE).map((n) => caches.delete(n)))
      )
      .then(() => self.clients.claim())
  );
});

async function trim(cache) {
  const keys = await cache.keys();
  if (keys.length > RUNTIME_LIMIT) {
    await Promise.all(keys.slice(0, keys.length - RUNTIME_LIMIT).map((key) => cache.delete(key)));
  }
}

async function store(cacheName, request, response) {
  if (!response || !response.ok) return;
  const copy = response.clone();
  const cache = await caches.open(cacheName);
  await cache.put(request, copy);
  if (cacheName === RUNTIME_CACHE) trim(cache);
}

async function networkFirst(request, cacheName) {
  try {
    const response = await fetch(request);
    store(cacheName, request, response);
    return response;
  } catch (error) {
    const cached = await caches.match(request);
    if (cached) return cached;
    throw error;
  }
}

async function staleWhileRevalidate(request, cacheName) {
  const cached = await caches.match(request);
  const refresh = fetch(request)
    .then((response) => {
      store(cacheName, request, response);
      return response;
    })
    .catch(() => null);
  return cached || (await refresh) || Response.error();
}

function appRoute(request) {
  const scope = self.registration.scope;
  const path = new URL(request.url).pathname.slice(new URL(scope).pathname.length);
  const lesson = path.match(/^learn\/([^/]+)\/([^/]+)\/?$/);

  if (lesson) return `#/${lesson[1]}/${lesson[2]}`;
  if (path.startsWith("ide")) return "#/ide";
  if (path.startsWith("news")) return "#/news";
  return "";
}

async function page(request) {
  try {
    return await networkFirst(request, RUNTIME_CACHE);
  } catch (error) {
    return Response.redirect(self.registration.scope + appRoute(request), 302);
  }
}

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET") return;

  const url = new URL(request.url);

  if (url.origin === self.location.origin) {
    if (request.mode === "navigate") {
      event.respondWith(page(request));
    } else if (/\/(lessons|news)\.json$/.test(url.pathname)) {
      event.respondWith(networkFirst(request, RUNTIME_CACHE));
    } else {
      event.respondWith(staleWhileRevalidate(request, SHELL_CACHE));
    }
    return;
  }

  if (url.hostname === "raw.githubusercontent.com" || url.hostname === "cdn.jsdelivr.net") {
    event.respondWith(staleWhileRevalidate(request, RUNTIME_CACHE));
  }
});
