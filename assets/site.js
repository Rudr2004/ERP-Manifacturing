/* Shared DATUM behaviour: menu, booking links with campaign context, analytics events. */
(function () {
  var C = window.DATUM_CONFIG || {};
  window.dataLayer = window.dataLayer || [];
  function track(name, params) {
    params = params || {};
    params.page = location.pathname;
    window.dataLayer.push(Object.assign({ event: name }, params));
    if (typeof window.gtag === 'function') window.gtag('event', name, params);
  }
  window.datumTrack = track;

  // Analytics loaders (only when IDs are configured)
  if (C.ga4Id) {
    var g = document.createElement('script'); g.async = true; g.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(C.ga4Id);
    document.head.appendChild(g);
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date()); window.gtag('config', C.ga4Id);
  }
  if (C.clarityId) {
    (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, 'clarity', 'script', C.clarityId);
  }

  // Keep campaign parameters for the whole visit so the booking form can pass them on
  var KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'segment', 'role', 'challenge'];
  var qs = new URLSearchParams(location.search), saved = {};
  try { saved = JSON.parse(sessionStorage.getItem('datum_ctx') || '{}'); } catch (e) {}
  KEYS.forEach(function (k) { if (qs.get(k)) saved[k] = qs.get(k).slice(0, 80); });
  if (!saved.landing) saved.landing = location.pathname;
  try { sessionStorage.setItem('datum_ctx', JSON.stringify(saved)); } catch (e) {}
  window.datumContext = saved;

  function decorate(a) {
    try {
      var u = new URL(a.getAttribute('href'), location.href);
      // Only same-site booking links; full addresses to another domain (e.g. in the printed brochure) stay untouched
      if (u.origin !== location.origin || !/\/book-a-demo(\.html)?$/.test(u.pathname)) return;
      KEYS.concat(['landing']).forEach(function (k) { if (saved[k] && !u.searchParams.get(k)) u.searchParams.set(k, saved[k]); });
      a.setAttribute('href', u.pathname + u.search + u.hash);
    } catch (e) {}
  }
  document.querySelectorAll('a[href*="book-a-demo"]').forEach(decorate);

  // Header menu
  var dh = document.getElementById('dh');
  if (dh) {
    var burger = dh.querySelector('.dh-burger');
    burger && burger.addEventListener('click', function () {
      var open = dh.classList.toggle('menu');
      document.body.classList.toggle('menu-open', open);
      burger.setAttribute('aria-expanded', open);
    });
    dh.querySelectorAll('.dh-top').forEach(function (b) {
      b.addEventListener('click', function () {
        var item = b.parentElement, open = !item.classList.contains('open');
        dh.querySelectorAll('.dh-item.open').forEach(function (x) { x.classList.remove('open'); x.querySelector('.dh-top').setAttribute('aria-expanded', 'false'); });
        if (open) { item.classList.add('open'); b.setAttribute('aria-expanded', 'true'); }
      });
    });
    document.addEventListener('click', function (e) { if (!dh.contains(e.target)) dh.querySelectorAll('.dh-item.open').forEach(function (x) { x.classList.remove('open'); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { dh.querySelectorAll('.dh-item.open').forEach(function (x) { x.classList.remove('open'); }); dh.classList.remove('menu'); document.body.classList.remove('menu-open'); } });
  }

  // Click tracking: every booking link, plus anything marked data-track
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a,button'); if (!a) return;
    if (a.matches('a[href*="book-a-demo"]')) track('cta_click', { cta: a.dataset.track || 'book_demo', label: (a.textContent || '').trim().slice(0, 60) });
    else if (a.dataset.track) track(a.dataset.track, { label: (a.textContent || '').trim().slice(0, 60) });
  });

  // Video start / completion
  document.addEventListener('play', function (e) {
    var v = e.target; if (v.tagName !== 'VIDEO' || v._tracked) return; v._tracked = 1;
    var name = (v.currentSrc || '').split('/').pop();
    track('video_start', { video: name });
    v.addEventListener('ended', function () { track('video_complete', { video: name }); }, { once: true });
  }, true);

  // Email links: many visitors have no desktop mail app, so a bare mailto: opens nothing.
  // Offer Gmail, Outlook, the default app, or copying the address.
  var em = null;
  function closeEm() { if (em) { em.remove(); em = null; } }
  function openEm(a) {
    closeEm();
    var u = new URL(a.href), to = decodeURIComponent(u.pathname), subj = u.searchParams.get('subject') || '', body = u.searchParams.get('body') || '';
    var enc = encodeURIComponent;
    var gmail = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + enc(to) + (subj ? '&su=' + enc(subj) : '') + (body ? '&body=' + enc(body) : '');
    var outlook = 'https://outlook.office.com/mail/deeplink/compose?to=' + enc(to) + (subj ? '&subject=' + enc(subj) : '') + (body ? '&body=' + enc(body) : '');
    em = document.createElement('div'); em.className = 'em-pop'; em.setAttribute('role', 'dialog'); em.setAttribute('aria-label', 'Email ' + to);
    em.innerHTML = '<div class="em-h"><b>Email us</b><span></span><button type="button" class="em-x" aria-label="Close">&times;</button></div>' +
      '<a class="em-o" target="_blank" rel="noopener" data-m="gmail">Open in Gmail</a>' +
      '<a class="em-o" target="_blank" rel="noopener" data-m="outlook">Open in Outlook</a>' +
      '<a class="em-o" data-m="app">Use my email app</a>' +
      '<button type="button" class="em-o em-copy">Copy address</button>';
    em.querySelector('.em-h span').textContent = to;
    em.querySelector('[data-m=gmail]').href = gmail;
    em.querySelector('[data-m=outlook]').href = outlook;
    em.querySelector('[data-m=app]').href = a.href;
    em.querySelectorAll('a.em-o').forEach(function (o) { o.addEventListener('click', function () { track('email_click', { method: o.dataset.m }); setTimeout(closeEm, 50); }); });
    em.querySelector('.em-x').addEventListener('click', closeEm);
    var cp = em.querySelector('.em-copy');
    cp.addEventListener('click', function () {
      var done = function () { cp.textContent = 'Copied: ' + to; track('email_click', { method: 'copy' }); };
      if (navigator.clipboard) navigator.clipboard.writeText(to).then(done, function () { prompt('Copy this address:', to); });
      else prompt('Copy this address:', to);
    });
    document.body.appendChild(em);
    var r = a.getBoundingClientRect(), w = em.offsetWidth, h = em.offsetHeight;
    var left = Math.min(Math.max(12, r.left), window.innerWidth - w - 12);
    var top = r.bottom + 8 + h > window.innerHeight ? r.top - h - 8 : r.bottom + 8;
    em.style.left = left + 'px'; em.style.top = Math.max(12, top) + 'px';
    em.querySelector('.em-o').focus();
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="mailto:"]');
    if (a && !a.classList.contains('em-o')) { e.preventDefault(); openEm(a); return; }
    if (em && !em.contains(e.target)) closeEm();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeEm(); });
  window.addEventListener('scroll', closeEm, { passive: true });
  window.addEventListener('resize', closeEm);

  track('page_view_context', { segment: saved.segment || '', role: saved.role || '', utm_campaign: saved.utm_campaign || '' });
})();
