/* Service Worker приложения CAVI.
 * Кеширует оболочку SPA и позволяет открыть приложение офлайн.
 * Работает и на GitHub Pages (scope = /cavi-frontend/), и локально (scope = /).
 */
const CACHE_NAME = 'cavi-app-v1'

function scopeUrl(path = '') {
  return new URL(path, self.registration.scope).toString()
}

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) =>
        cache.addAll([
          scopeUrl(''),
          scopeUrl('index.html'),
          scopeUrl('manifest.webmanifest'),
          scopeUrl('favicon.svg'),
          scopeUrl('icons/icon-192.png'),
          scopeUrl('icons/icon-512.png'),
        ]),
      )
      .catch(() => undefined),
  )
  self.skipWaiting()
})

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((key) => key !== CACHE_NAME)
            .map((key) => caches.delete(key)),
        ),
      )
      .then(() => self.clients.claim()),
  )
})

self.addEventListener('fetch', (event) => {
  const { request } = event

  if (request.method !== 'GET') {
    return
  }

  const url = new URL(request.url)

  if (url.origin !== self.location.origin) {
    return
  }

  // API, медиа и статика бэкенда не кешируются — это динамические данные.
  if (
    url.pathname.includes('/api/') ||
    url.pathname.includes('/media/') ||
    url.pathname.includes('/static/')
  ) {
    return
  }

  // Навигация: сначала сеть, при отсутствии сети — кешированный index.html.
  if (request.mode === 'navigate') {
    event.respondWith(
      fetch(request).catch(() => caches.match(scopeUrl('index.html'))),
    )
    return
  }

  // Остальные GET-запросы: кеш, затем сеть с сохранением ответа.
  event.respondWith(
    caches.match(request).then(
      (cached) =>
        cached ||
        fetch(request).then((response) => {
          if (response.ok) {
            const copy = response.clone()
            caches.open(CACHE_NAME).then((cache) => cache.put(request, copy))
          }
          return response
        }),
    ),
  )
})
