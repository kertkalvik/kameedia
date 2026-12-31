// Teavituste näitamine (kameedia.eu/kalender)
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('push', (e) => {
  let d = {};
  try { d = e.data.json(); } catch {}
  e.waitUntil(self.registration.showNotification(d.t || 'Eesti viipekeelsed üritused', { body: d.b || '', icon: 'icon/192.png', badge: 'icon/badge.png', tag: d.g || 'uus', renotify: true, lang: 'et', vibrate: [300, 150, 300, 150, 300], data: { u: d.u || '#kalender' } }));
});
self.addEventListener('notificationclick', (e) => {
  e.notification.close();
  const url = new URL(e.notification.data?.u || '#kalender', self.registration.scope).href;
  if (!url.startsWith(self.registration.scope)) return;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(async (l) => {
    const c = l.find((x) => x.url.startsWith(self.registration.scope));
    if (c) { try { await c.focus(); await c.navigate(url); return; } catch {} }
    return self.clients.openWindow(url);
  }));
});
