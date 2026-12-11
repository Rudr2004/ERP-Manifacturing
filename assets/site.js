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
  // Show a branded modal: Gmail, Outlook, default app, copy address, or book a demo instead.
  var em = null, emLast = null;
  var IC = {
    mail: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    copy: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
    check: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>',
    arrow: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    ext: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
    gmail: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#EA4335" stroke="none" d="M3 7.5 12 14l9-6.5V6.2a1.6 1.6 0 0 0-2.6-1.3L12 9.6 5.6 4.9A1.6 1.6 0 0 0 3 6.2z"/><path fill="#4285F4" stroke="none" d="M3 7.5V18a1 1 0 0 0 1 1h3v-8.3z"/><path fill="#34A853" stroke="none" d="M21 7.5V18a1 1 0 0 1-1 1h-3v-8.3z"/></svg>',
    outlook: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="12" height="14" rx="2" fill="#0A64C9" stroke="none"/><path d="M14 8h7v9h-7" fill="#28A8EA" stroke="none"/><ellipse cx="8" cy="12" rx="2.6" ry="3.2" stroke="#fff" stroke-width="1.8" fill="none"/></svg>'
  };
  function closeEm() {
    if (!em) return;
    var m = em; em = null; m.classList.remove('in');
    document.documentElement.classList.remove('em-lock');
    setTimeout(function () { m.remove(); }, 180);
    if (emLast) try { emLast.focus(); } catch (e) {}
  }
  function openEm(a) {
    closeEm(); emLast = a;
    var u = new URL(a.href), to = decodeURIComponent(u.pathname), subj = u.searchParams.get('subject') || '', body = u.searchParams.get('body') || '';
    var enc = encodeURIComponent;
    var gmail = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + enc(to) + (subj ? '&su=' + enc(subj) : '') + (body ? '&body=' + enc(body) : '');
    var outlook = 'https://outlook.office.com/mail/deeplink/compose?to=' + enc(to) + (subj ? '&subject=' + enc(subj) : '') + (body ? '&body=' + enc(body) : '');
    em = document.createElement('div'); em.className = 'em-modal';
    em.innerHTML =
      '<div class="em-back" data-close></div>' +
      '<div class="em-card" role="dialog" aria-modal="true" aria-labelledby="emT">' +
        '<button type="button" class="em-x" data-close aria-label="Close">&times;</button>' +
        '<div class="em-top"><span class="em-badge">' + IC.mail + '</span>' +
          '<p class="em-eye">Talk to our team</p><h3 id="emT">Email DATUM sales</h3>' +
          '<p class="em-sub">A manufacturing specialist replies within one business day.</p></div>' +
        '<div class="em-addr"><span class="em-to"></span><button type="button" class="em-copy">' + IC.copy + '<span>Copy</span></button></div>' +
        '<p class="em-lbl">Write from</p>' +
        '<div class="em-opts">' +
          '<a class="em-o" target="_blank" rel="noopener" data-m="gmail"><span class="em-oi">' + IC.gmail + '</span><span>Gmail</span><i>' + IC.ext + '</i></a>' +
          '<a class="em-o" target="_blank" rel="noopener" data-m="outlook"><span class="em-oi">' + IC.outlook + '</span><span>Outlook</span><i>' + IC.ext + '</i></a>' +
          '<a class="em-o" data-m="app"><span class="em-oi em-oi-n">' + IC.mail + '</span><span>Mail app</span><i>' + IC.arrow + '</i></a>' +
        '</div>' +
        '<div class="em-alt"><span>Prefer to talk it through?</span><a class="em-cta" href="/book-a-demo">Book a Demo ' + IC.arrow + '</a></div>' +
      '</div>';
    em.querySelector('.em-to').textContent = to;
    em.querySelector('[data-m=gmail]').href = gmail;
    em.querySelector('[data-m=outlook]').href = outlook;
    em.querySelector('[data-m=app]').href = a.href;
    decorate(em.querySelector('.em-cta'));
    em.querySelectorAll('[data-close]').forEach(function (x) { x.addEventListener('click', closeEm); });
    em.querySelectorAll('a.em-o').forEach(function (o) { o.addEventListener('click', function () { track('email_click', { method: o.dataset.m }); setTimeout(closeEm, 80); }); });
    var cp = em.querySelector('.em-copy');
    cp.addEventListener('click', function () {
      var done = function () { cp.classList.add('ok'); cp.innerHTML = IC.check + '<span>Copied</span>'; track('email_click', { method: 'copy' });
        setTimeout(function () { cp.classList.remove('ok'); cp.innerHTML = IC.copy + '<span>Copy</span>'; }, 2200); };
      if (navigator.clipboard) navigator.clipboard.writeText(to).then(done, function () { prompt('Copy this address:', to); });
      else prompt('Copy this address:', to);
    });
    document.body.appendChild(em);
    document.documentElement.classList.add('em-lock');
    requestAnimationFrame(function () { em && em.classList.add('in'); });
    em.querySelector('.em-o').focus();
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="mailto:"]');
    if (a && !a.classList.contains('em-o')) { e.preventDefault(); openEm(a); }
  });
  document.addEventListener('keydown', function (e) {
    if (!em) return;
    if (e.key === 'Escape') { closeEm(); return; }
    if (e.key === 'Tab') {
      var f = em.querySelectorAll('.em-card a[href], .em-card button'), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  track('page_view_context', { segment: saved.segment || '', role: saved.role || '', utm_campaign: saved.utm_campaign || '' });
})();
