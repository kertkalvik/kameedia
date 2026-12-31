// Paneb viipekeelsete ürituste kalendri ühingu kodulehele ja hoiab raami õiges kõrguses.
// Näide: <script src="https://kameedia.eu/kalender/embed.js" data-yhing="ekno" async></script>
(() => {
  const s = document.currentScript;
  if (!s) return;
  const u = new URL('./', s.src), f = document.createElement('iframe'), q = new URLSearchParams({ embed: '1' });
  if (s.dataset.yhing) q.set('yhing', s.dataset.yhing);
  if (s.dataset.varv) q.set('varv', s.dataset.varv.replace('#', ''));
  f.src = u.href + '?' + q;
  f.title = 'Viipekeelsete ürituste kalender';
  f.allow = 'autoplay; fullscreen; encrypted-media; picture-in-picture';
  f.allowFullscreen = true;
  f.style.cssText = 'display:block;width:100%;height:900px;border:0;color-scheme:light';
  addEventListener('message', (e) => {
    const h = e.source === f.contentWindow && e.origin === u.origin && e.data && e.data.viipekalender;
    if (Number.isFinite(h) && h > 0) f.style.height = Math.min(h, 30000) + 'px';
  });
  s.after(f);
})();
