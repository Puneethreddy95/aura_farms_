{% load static %}// Aura Farms Service Worker
const CACHE_NAME = 'aura-farms-v1';

const PRECACHE_URLS = [
  '/',
  '/products/',
  '{% static "css/style.css" %}',
  '{% static "js/main.js" %}',
  '{% static "images/icon-192.png" %}',
  '{% static "images/icon-512.png" %}',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(PRECACHE_URLS))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((names) => Promise.all(
      names.map((n) => n !== CACHE_NAME ? caches.delete(n) : undefined)
    ))
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  if (event.request.url.includes('/admin/')) return;

  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response.status === 200) {
          const clone = response.clone();
          caches.open(CACHE_NAME).then((c) => c.put(event.request, clone));
        }
        return response;
      })
      .catch(() => caches.match(event.request).then((r) => r || (event.request.mode === 'navigate' ? caches.match('/') : undefined)))
  );
});
