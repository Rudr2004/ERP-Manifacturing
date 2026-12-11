"""Shared site chrome for the DATUM site. Safe to re-run: renames pages to clean URLs once,
then (re)writes the header, breadcrumbs, footer, mobile booking bar and <head> links on every page."""
import os, re, glob, json

# Public address of the site comes from .claude/deploy.json (production origin + base path).
_DEPLOY = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deploy.json'), encoding='utf-8'))
SITE_URL = (_DEPLOY['preview_origin'].rstrip('/') if _DEPLOY.get('live') == 'preview'
            else _DEPLOY['production_origin'].rstrip('/') + _DEPLOY['base_path'].rstrip('/'))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

RENAME = {
    'DATUM-Manufacturing-Capabilities.html': 'product.html',
    'DATUM-Manufacturing-Use-Cases-v3.html': 'use-cases.html',
    'DATUM-Manufacturing-Interactive-Demo.html': 'interactive-demo.html',
    'DATUM-Manufacturing-Integrations.html': 'integrations.html',
    'DATUM-Manufacturing-Solutions-by-Segment.html': 'industries.html',
    'DATUM-Manufacturing-Solutions-by-Role.html': 'roles.html',
    'DATUM-Manufacturing-Solutions-by-Challenge.html': 'challenges.html',
    'DATUM-Manufacturing-Case-Studies.html': 'implementation-blueprints.html',
    'DATUM-Manufacturing-ROI-Calculator.html': 'roi-calculator.html',
    'DATUM-Manufacturing-ERP-Readiness-Assessment.html': 'readiness-assessment.html',
    'DATUM-Manufacturing-Pricing-Engagement.html': 'pricing.html',
    'DATUM-Manufacturing-Security-Trust.html': 'security.html',
    'DATUM-Manufacturing-FAQs.html': 'faqs.html',
    'DATUM-Manufacturing-Brochure.html': 'brochure.html',
}

ICONS = {
    'grid': '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    'list': '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>',
    'play': '<rect x="2.5" y="4" width="19" height="16" rx="3"/><path d="m10 9 5 3-5 3z"/>',
    'plug': '<path d="M9 2v5M15 2v5M6 7h12v4a6 6 0 0 1-12 0z"/><path d="M12 17v5"/>',
    'car': '<path d="M5 17h14M5 17a2 2 0 1 0 4 0M15 17a2 2 0 1 0 4 0M3 17v-4l2-5h14l2 5v4"/><path d="M3 13h18"/>',
    'cog': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
    'layers': '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    'package': '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/>',
    'chip': '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    'leaf': '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19 13 11"/>',
    'flask': '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/><path d="M7 15h10"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    'alert': '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/>',
    'map': '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    'calc': '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M8 6.5h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 18.5h8"/>',
    'check': '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
    'tag': '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="8" cy="8" r="1.5"/>',
    'shield': '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    'help': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 0 1 5 .5c0 2-2.5 2-2.5 4M12 17h.01"/>',
    'file': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    'tick': '<path d="m5 12 4 4 10-10"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    'phone': '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/>',
    'linkedin': '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7h.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
}
def icon(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

PRODUCT = [('/product', 'Platform overview', 'Every module from order to cash, with AI built in', 'grid'),
           ('/use-cases', 'Use cases', '20 everyday plant and finance workflows', 'list'),
           ('/interactive-demo', 'Interactive demo', 'Explore a working DATUM workspace', 'play'),
           ('/integrations', 'Integrations', 'Works with your ERP, accounting and machines', 'plug')]
SEGMENTS = [('auto', 'Automotive components', 'car'), ('machinery', 'Industrial machinery', 'cog'),
            ('metal', 'Metal fabrication', 'layers'), ('plastics', 'Plastics & packaging', 'package'),
            ('electronics', 'Electrical & electronics', 'chip'), ('food', 'Food & beverage', 'leaf'),
            ('chem', 'Chemicals & pharma', 'flask')]
INDUSTRY_EXTRA = [('/roles', 'By role', 'What DATUM gives each leader', 'user'),
                  ('/challenges', 'By business challenge', 'Margin, delays, shortages, downtime', 'alert')]
RESOURCES = [('/implementation-blueprints', 'Implementation blueprints', 'How DATUM is rolled out, step by step', 'map'),
             ('/roi-calculator', 'ROI calculator', 'Estimate savings and payback', 'calc'),
             ('/readiness-assessment', 'ERP readiness check', '8 questions, instant score', 'check'),
             ('/pricing', 'Pricing & engagement', 'How projects are scoped and priced', 'tag'),
             ('/security', 'Security & trust', 'Data protection, access and AI controls', 'shield'),
             ('/faqs', 'FAQs', 'Answers to common questions', 'help'),
             ('/brochure', 'Product brochure', 'A short overview to share with your team', 'file')]

# page file -> (breadcrumb section, page name, path, 'from' key for booking)
PAGES = {
    'index.html': (None, 'Home', '/', 'home'),
    'product.html': ('Product', 'Platform overview', '/product', 'product'),
    'use-cases.html': ('Product', 'Use cases', '/use-cases', 'use-cases'),
    'interactive-demo.html': ('Product', 'Interactive demo', '/interactive-demo', 'interactive-demo'),
    'integrations.html': ('Product', 'Integrations', '/integrations', 'integrations'),
    'industries.html': ('Industries', 'Manufacturing segments', '/industries', 'industries'),
    'roles.html': ('Industries', 'By role', '/roles', 'roles'),
    'challenges.html': ('Industries', 'By business challenge', '/challenges', 'challenges'),
    'implementation-blueprints.html': ('Resources', 'Implementation blueprints', '/implementation-blueprints', 'blueprints'),
    'roi-calculator.html': ('Resources', 'ROI calculator', '/roi-calculator', 'roi'),
    'readiness-assessment.html': ('Resources', 'ERP readiness check', '/readiness-assessment', 'readiness'),
    'pricing.html': ('Resources', 'Pricing & engagement', '/pricing', 'pricing'),
    'security.html': ('Resources', 'Security & trust', '/security', 'security'),
    'faqs.html': ('Resources', 'FAQs', '/faqs', 'faqs'),
    'brochure.html': ('Resources', 'Product brochure', '/brochure', 'brochure'),
    'book-a-demo.html': (None, 'Book a demo', '/book-a-demo', 'book'),
}
SECTION_HOME = {'Product': '/product', 'Industries': '/industries', 'Resources': '/implementation-blueprints'}


def link(href, title, desc, ic, cur):
    c = ' class="cur" aria-current="page"' if href == cur else ''
    return f'<a href="{href}"{c}>{icon(ic)}<div><b>{title}</b><span>{desc}</span></div></a>'


def header(f):
    sec, name, path, frm = PAGES[f]
    def item(label, body, wide=False):
        cur = ' cur' if sec == label else ''
        return (f'<div class="dh-item{cur}"><button class="dh-top" type="button" aria-expanded="false">{label}</button>'
                f'<div class="dh-panel{" wide" if wide else ""}">{body}</div></div>')
    prod = ''.join(link(*p, path) for p in PRODUCT)
    ind = ('<div class="dh-sub">Manufacturing segments</div>'
           + ''.join(link(f'/industries#{k}', t, '', ic, None).replace('<span></span>', '') for k, t, ic in SEGMENTS)
           + '<div class="dh-sub">Also browse by</div>' + ''.join(link(*p, path) for p in INDUSTRY_EXTRA))
    res = ''.join(link(*p, path) for p in RESOURCES)
    crumbs = ''
    if sec or f == 'book-a-demo.html':
        parts = ['<li><a href="/">Home</a></li>']
        if sec: parts.append(f'<li><a href="{SECTION_HOME[sec]}">{sec}</a></li>')
        parts.append(f'<li aria-current="page">{name}</li>')
        crumbs = f'\n<nav class="dh-crumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'
    cta = '' if f == 'book-a-demo.html' else f'<a class="dh-cta" href="/book-a-demo?from={frm}" data-track="cta_header">Book a Demo</a>'
    return (f'<!-- SITE:HEADER -->\n<header class="dh" id="dh"><div class="dh-wrap">'
            f'<a class="dh-logo" href="/" aria-label="DATUM manufacturing ERP home"><img class="dh-mark" src="/assets/img/datum-logo.svg" alt="" width="34" height="34"><span>DATUM<small>by SoluLab</small></span></a>'
            f'<nav class="dh-nav" id="dhNav" aria-label="Main">{item("Product", prod)}{item("Industries", ind, True)}{item("Resources", res)}</nav>'
            f'{cta}<button class="dh-burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="dhNav">{icon("menu")}</button>'
            f'</div></header>{crumbs}\n<!-- /SITE:HEADER -->')


def footer(f):
    frm = PAGES[f][3]
    col = lambda items: ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t, *_ in items)
    segs = ''.join(f'<li><a href="/industries#{k}">{t}</a></li>' for k, t, _ in SEGMENTS[:5])
    mob = '' if f == 'book-a-demo.html' else f'\n<div class="dm-cta"><a href="/book-a-demo?from={frm}" data-track="cta_mobile_bar">Book a Demo</a></div>'
    return f'''<!-- SITE:FOOTER -->
<footer class="df"><div class="df-in">
  <div class="df-grid">
    <div class="df-brand">
      <a class="dh-logo" href="/"><img class="dh-mark" src="/assets/img/datum-logo.svg" alt="" width="34" height="34"><span>DATUM<small>by SoluLab</small></span></a>
      <p>AI-powered manufacturing ERP, built and delivered by SoluLab. Rated 4.9/5 on Clutch from 55 client reviews.</p>
      <div class="df-soc">
        <a href="https://www.linkedin.com/company/solulab" target="_blank" rel="noopener" aria-label="SoluLab on LinkedIn">{icon("linkedin")}</a>
        <a href="https://clutch.co/profile/solulab" target="_blank" rel="noopener" aria-label="SoluLab reviews on Clutch">{icon("star")}</a>
        <a href="mailto:sales@solulab.com" aria-label="Email SoluLab sales">{icon("mail")}</a>
      </div>
    </div>
    <div><h4>Product</h4><ul>{col(PRODUCT)}<li><a href="/book-a-demo?from={frm}">Book a demo</a></li></ul></div>
    <div><h4>Industries</h4><ul>{segs}<li><a href="/roles">By role</a></li><li><a href="/challenges">By challenge</a></li></ul></div>
    <div><h4>Resources</h4><ul>{col(RESOURCES)}</ul></div>
  </div>
  <div class="df-bottom">
    <span>© 2026 SoluLab. All rights reserved. DATUM is a SoluLab product built on the open-source ERPNext framework.</span>
    <span><a href="https://www.solulab.com/" target="_blank" rel="noopener">solulab.com</a> · <a href="https://www.solulab.com/about-us/" target="_blank" rel="noopener">About SoluLab</a> · <a href="https://www.solulab.com/privacy-policy/" target="_blank" rel="noopener">Privacy policy</a> · <a href="mailto:sales@solulab.com">sales@solulab.com</a> · <a href="tel:+14244049371">+1 424 404 9371</a></span>
  </div>
</div></footer>{mob}
<!-- /SITE:FOOTER -->'''


HEAD = '''<!-- SITE:HEAD -->
<link rel="icon" href="/favicon.svg?v=3" type="image/svg+xml"><link rel="icon" href="/favicon-32.png?v=3" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=3">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DATUM by SoluLab">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/assets/img/og/{og}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<link rel="canonical" href="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}/assets/img/og/{og}.jpg">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/config.js" defer></script>
<script src="/assets/site.js" defer></script>
<!-- /SITE:HEAD -->'''


def replace_block(s, name, new, fallback):
    pat = re.compile(rf'<!-- SITE:{name} -->.*?<!-- /SITE:{name} -->', re.S)
    if pat.search(s): return pat.sub(lambda m: new, s, count=1)
    return fallback(s, new)


def run():
    # 1. rename once
    for old, new in RENAME.items():
        if os.path.exists(old) and not os.path.exists(new): os.replace(old, new)
    import sys
    only = sys.argv[1:]
    files = [f for f in glob.glob('*.html') if f in PAGES and (not only or f in only)]
    for f in files:
        s = open(f, encoding='utf-8').read(); o = s
        # 2. links: old file names -> clean URLs (in hrefs and in JS strings)
        for old, new in RENAME.items(): s = s.replace(old, '/' + new[:-5])
        s = re.sub(r'(href=["\'])index\.html(#[^"\']*)?(["\'])', lambda m: f'{m.group(1)}/{m.group(2) or ""}{m.group(3)}', s)
        s = s.replace('href="favicon.svg"', 'href="/favicon.svg"')
        s = re.sub(r'(["\'(])videos/', r'\1/videos/', s)
        s = re.sub(r'(["\'(])assets/', r'\1/assets/', s)
        # 3. remove old chrome
        s = re.sub(r'<header class="site">.*?</header>\s*', '', s, flags=re.S)
        s = re.sub(r'<style id="site-nav">.*?</style>\s*', '', s, flags=re.S)
        s = re.sub(r'<link rel="icon" href="/favicon.svg" type="image/svg\+xml">\s*(?=</head>)', '', s)
        s = re.sub(r'<div class="sticky-cta">.*?</div>\s*', '', s, flags=re.S)
        s = re.sub(r'<footer>.*?</footer>\s*', '', s, flags=re.S)
        # 4. head
        title = re.search(r'<title>(.*?)</title>', s, re.S); desc = re.search(r'<meta name="description" content="([^"]*)"', s)
        url = SITE_URL + PAGES[f][2].rstrip('/') if PAGES[f][2] != '/' else SITE_URL + '/'
        head = HEAD.format(site=SITE_URL, url=url, og=PAGES[f][3], title=(title.group(1).strip() if title else 'DATUM by SoluLab').replace('"', '&quot;'), desc=desc.group(1) if desc else '')
        s = replace_block(s, 'HEAD', head, lambda s, n: s.replace('</head>', n + '\n</head>', 1))
        # 5. header after <body>
        s = replace_block(s, 'HEADER', header(f), lambda s, n: re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + n, s, count=1))
        # 6. footer before the first script after the main content (or before </body>)
        def put_footer(s, n):
            body_start = s.find('<body')
            m = None
            for m2 in re.finditer(r'\n<script', s):
                if m2.start() > body_start: m = m2
            # last top-level script block run at the end of the body
            tail = re.search(r'(\n(?:<div class="toast"[^>]*></div>\s*)?(?:<script(?:(?!</script>)[\s\S])*</script>\s*)+</body>)', s)
            if tail: return s[:tail.start()] + '\n' + n + s[tail.start():]
            return s.replace('</body>', n + '\n</body>', 1)
        s = re.sub(r'<!-- SITE:FOOTER -->.*?<!-- /SITE:FOOTER -->\s*', '', s, flags=re.S)
        s = put_footer(s, footer(f))
        # 6b. one <main> landmark around the page content (for screen readers and skip navigation)
        if '<main' not in s:
            s = s.replace('<!-- /SITE:HEADER -->', '<!-- /SITE:HEADER -->\n<main id="content">', 1)
            s = s.replace('<!-- SITE:FOOTER -->', '</main>\n<!-- SITE:FOOTER -->', 1)
        if s != o: open(f, 'w', encoding='utf-8').write(s); print('updated', f)

    # 7. old addresses keep working on Vercel
    vj = json.load(open('vercel.json', encoding='utf-8'))
    vj['cleanUrls'] = True
    red = [{'source': '/DATUM-Manufacturing-Homepage-v3.html', 'destination': '/', 'permanent': True},
           {'source': '/home', 'destination': '/', 'permanent': True}]
    red += [{'source': '/' + old, 'destination': '/' + new[:-5], 'permanent': True} for old, new in RENAME.items()]
    red += [{'source': '/case-studies', 'destination': '/implementation-blueprints', 'permanent': True}]
    vj['redirects'] = red
    json.dump(vj, open('vercel.json', 'w', encoding='utf-8'), indent=2)

    # 8. sitemap + robots
    urls = ''.join(f'  <url><loc>{SITE_URL}{path}</loc></url>\n' for _, _, path, _ in PAGES.values())
    open('sitemap.xml', 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    open('robots.txt', 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\nDisallow: /pages\n\nSitemap: {SITE_URL}/sitemap.xml\n')


if __name__ == '__main__':
    run()
