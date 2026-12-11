/* Shared DATUM behaviour: menu, booking links with campaign context, analytics events. */
(function () {
  var C = window.DATUM_CONFIG || {};
  window.dataLayer = window.dataLayer || [];
  function track(name, params) {
    params = params || {};
    params.page = location.pathname;
    if (BOT) return;
    // Milestone events count once per page view, even if a visitor repeats the action
    if (ONCE.test(name)) { var dk = name + '|' + (params.video || params.tool || ''); if (SEEN[dk]) return; SEEN[dk] = 1; }
    // Attribution on every event: campaign parameters, first landing page and chosen context
    var cx = window.datumContext || {};
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'landing', 'segment', 'role', 'challenge'].forEach(function (k) { if (cx[k] && params[k] == null) params[k] = cx[k]; });
    if (INTERNAL) params.traffic_type = 'internal';
    window.dataLayer.push(Object.assign({ event: name }, params));
    if (typeof window.gtag === 'function') window.gtag('event', name, params);
  }
  var ONCE = /^(campaign_landing|demo_start|demo_complete|assessment_start|assessment_complete|roi_completed|video_start|video_complete|booking_start|meeting_booked|consultation_request_submitted)$/, SEEN = {};
  window.datumTrack = track;

  // Traffic that should not count as conversions: automated browsers and link scanners, plus internal visits.
  // Visit any page once with ?internal=1 to mark this browser as internal (?internal=0 clears it).
  var BOT = navigator.webdriver || /bot|crawl|spider|slurp|preview|scan|headless|lighthouse|facebookexternalhit|linkedinbot|skypeuripreview|proofpoint|mimecast|barracuda/i.test(navigator.userAgent);
  try { var iq = new URLSearchParams(location.search).get('internal'); if (iq === '1') localStorage.setItem('datum_internal', '1'); if (iq === '0') localStorage.removeItem('datum_internal'); } catch (e) {}
  var INTERNAL = false; try { INTERNAL = localStorage.getItem('datum_internal') === '1'; } catch (e) {}

  // Analytics load only after the visitor accepts (and never for bots). Without IDs configured, nothing loads and no banner shows.
  var HAS_AN = !!(C.ga4Id || C.clarityId), CKEY = 'datum_consent';
  function consent() { try { return localStorage.getItem(CKEY); } catch (e) { return null; } }
  function loadAnalytics() {
    if (BOT || window.__datumAn) return; window.__datumAn = 1;
    if (C.ga4Id) {
      var g = document.createElement('script'); g.async = true; g.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(C.ga4Id);
      document.head.appendChild(g);
      window.gtag = function () { window.dataLayer.push(arguments); };
      window.gtag('js', new Date());
      // No personal data is sent: page paths and campaign/context parameters only
      var gc = { anonymize_ip: true }; if (INTERNAL) gc.traffic_type = 'internal';
      window.gtag('config', C.ga4Id, gc);
    }
    if (C.clarityId) {
      (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, 'clarity', 'script', C.clarityId);
      if (INTERNAL) window.clarity('set', 'internal', '1');
    }
  }
  function banner() {
    if (document.getElementById('ck')) return;
    var b = document.createElement('div'); b.id = 'ck'; b.className = 'ck'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', 'Cookie preferences');
    b.innerHTML = '<p><b>Cookies on this site</b>We use analytics cookies to see which pages help manufacturers, so we can improve them. Nothing is tracked unless you accept. <a href="https://www.solulab.com/privacy-policy/" target="_blank" rel="noopener">Privacy policy</a></p>' +
      '<div class="ck-b"><button type="button" class="ck-no">Decline</button><button type="button" class="ck-yes">Accept analytics</button></div>';
    b.querySelector('.ck-yes').addEventListener('click', function () { try { localStorage.setItem(CKEY, 'yes'); } catch (e) {} b.remove(); loadAnalytics(); });
    b.querySelector('.ck-no').addEventListener('click', function () { try { localStorage.setItem(CKEY, 'no'); } catch (e) {} b.remove(); });
    document.body.appendChild(b);
  }
  if (HAS_AN && !BOT) {
    if (consent() === 'yes') loadAnalytics();
    else if (consent() !== 'no') document.addEventListener('DOMContentLoaded', banner);
    // "Cookie settings" in the footer lets visitors change their mind
    document.addEventListener('DOMContentLoaded', function () {
      var leg = document.querySelector('.df-legal span'); if (!leg) return;
      var l = document.createElement('a'); l.href = '#'; l.textContent = 'Cookie settings';
      l.addEventListener('click', function (e) { e.preventDefault(); try { localStorage.removeItem(CKEY); } catch (x) {} banner(); });
      leg.appendChild(document.createTextNode(' \u00b7 ')); leg.appendChild(l);
    });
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

  // Industry, role and challenge picked on a page are remembered for the whole visit and passed to booking
  function saveCtx(k, v) {
    if (!v || saved[k] === v) return;
    saved[k] = String(v).slice(0, 80);
    try { sessionStorage.setItem('datum_ctx', JSON.stringify(saved)); } catch (e) {}
    track('context_select', { context: k, value: saved[k] });
  }
  window.datumSetContext = saveCtx;
  function syncFromBookLinks() {
    var a = document.querySelector('#cbBtn, .cta-band a.cb-btn'); if (!a) return;
    try { var u = new URL(a.getAttribute('href'), location.href); ['segment', 'role', 'challenge'].forEach(function (k) { saveCtx(k, u.searchParams.get(k)); }); } catch (e) {}
  }
  if (typeof window.setBookLinks === 'function') {
    var sbl = window.setBookLinks;
    window.setBookLinks = function () { var r = sbl.apply(this, arguments); syncFromBookLinks(); return r; };
    // A deep link (#cfo, ?segment=auto) counts as a selection; the page default does not
    if (location.hash.length > 1 || /[?&](role|segment|challenge)=/.test(location.search)) syncFromBookLinks();
  }

  // Tool usage events
  var once = {};
  function first(name, params) { if (once[name]) return; once[name] = 1; track(name, params); }
  var path = location.pathname;
  if (/interactive-demo$/.test(path)) {
    var views = {};
    document.addEventListener('click', function (e) {
      if (!e.target.closest('#workspace')) return;
      first('demo_start');
      var v = e.target.closest('[data-view]'); if (v) views[v.dataset.view] = 1;
      if (e.target.closest('#assistQs button')) views.assistant = 1;
      if (Object.keys(views).length >= 3) first('demo_complete', { views: Object.keys(views).join(',') });
    }, true);
    document.addEventListener('click', function (e) { var n = e.target.closest('#tourNext'); if (n && /Finish/.test(n.textContent)) first('demo_complete', { via: 'tour' }); }, true);
  }
  if (/roi-calculator$/.test(path)) {
    // Completed = the visitor tailored at least three inputs to their plant, or produced the report
    var touched = {};
    document.addEventListener('input', function (e) {
      var i = e.target.closest('input[id^="i-"]'); if (!i) return; first('roi_used'); touched[i.id] = 1;
      if (Object.keys(touched).length >= 3) first('roi_completed', { inputs_changed: Object.keys(touched).length });
    }, true);
    window.addEventListener('beforeprint', function () { track('roi_report', { inputs_changed: Object.keys(touched).length }); first('roi_completed', { via: 'report' }); });
    document.addEventListener('click', function (e) { var c = e.target.closest('[data-cur]'); if (c) track('roi_currency', { currency: c.dataset.cur }); }, true);
  }
  if (/readiness-assessment$/.test(path)) {
    document.addEventListener('click', function (e) { if (e.target.closest('#quizCard')) first('assessment_start'); }, true);
    if (typeof window.showResults === 'function') {
      var sr = window.showResults;
      window.showResults = function () { var r = sr.apply(this, arguments); first('assessment_complete'); return r; };
    }
  }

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
        '<div class="em-alt"><span>Prefer to talk it through?</span><a class="em-cta" href="/datum/manufacturing/book-a-demo">Book a Demo ' + IC.arrow + '</a></div>' +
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

  // Campaign landing: on the page a tagged link opens, once per campaign per visit (reloads and internal clicks don't repeat it)
  try {
    if (qs.get('utm_source') || qs.get('utm_campaign')) {
      var ck = [qs.get('utm_source'), qs.get('utm_medium'), qs.get('utm_campaign'), qs.get('utm_content')].join('|');
      if (sessionStorage.getItem('datum_cl') !== ck) { sessionStorage.setItem('datum_cl', ck); track('campaign_landing', { landing_hash: location.hash.slice(0, 60) }); }
    }
  } catch (e) {}
  track('page_view_context', { segment: saved.segment || '', role: saved.role || '', utm_campaign: saved.utm_campaign || '' });
})();
