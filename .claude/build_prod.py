"""Production build for the DATUM site.

Reads .claude/deploy.json and writes dist/ with every page served under the base path
(e.g. https://www.solulab.com/datum/manufacturing/...). Root-relative links in HTML, JS and CSS
get the base path prefixed. Also writes:
  dist/vercel.json                      clean URLs, legacy redirects (UTM query strings are kept), headers
  dist/<base>/.htaccess                 the same redirects for Apache hosting
  deploy/preview-redirect/vercel.json   redirects the old preview domain to production, page by page

Run after site_build.py:  python .claude/build_prod.py
"""
import os, re, json, shutil, fnmatch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CFG = json.load(open(os.path.join(HERE, 'deploy.json'), encoding='utf-8'))
ORIGIN = CFG['production_origin'].rstrip('/')
BASE = '/' + CFG['base_path'].strip('/')          # '/datum/manufacturing'
DIST = os.path.join(ROOT, 'dist')
OUT = os.path.join(DIST, *BASE.strip('/').split('/'))

PAGES = ['index', 'product', 'use-cases', 'interactive-demo', 'integrations', 'industries', 'roles', 'challenges',
         'implementation-blueprints', 'roi-calculator', 'readiness-assessment', 'pricing', 'security', 'faqs',
         'brochure', 'book-a-demo']
# Earlier file names and aliases -> current page
LEGACY = {
    'DATUM-Manufacturing-Homepage-v3.html': '', 'home': '', 'index.html': '', 'index': '',
    'DATUM-Manufacturing-Capabilities.html': 'product',
    'DATUM-Manufacturing-Use-Cases-v3.html': 'use-cases',
    'DATUM-Manufacturing-Interactive-Demo.html': 'interactive-demo',
    'DATUM-Manufacturing-Integrations.html': 'integrations',
    'DATUM-Manufacturing-Solutions-by-Segment.html': 'industries',
    'DATUM-Manufacturing-Solutions-by-Role.html': 'roles',
    'DATUM-Manufacturing-Solutions-by-Challenge.html': 'challenges',
    'DATUM-Manufacturing-Case-Studies.html': 'implementation-blueprints', 'case-studies': 'implementation-blueprints',
    'DATUM-Manufacturing-ROI-Calculator.html': 'roi-calculator',
    'DATUM-Manufacturing-ERP-Readiness-Assessment.html': 'readiness-assessment',
    'DATUM-Manufacturing-Pricing-Engagement.html': 'pricing',
    'DATUM-Manufacturing-Security-Trust.html': 'security',
    'DATUM-Manufacturing-FAQs.html': 'faqs',
    'DATUM-Manufacturing-Brochure.html': 'brochure',
    'pages': '', 'pages.html': '',
}
EXCLUDE = ['.git', '.claude', 'dist', 'deploy', 'launch-report', 'node_modules', '.vercelignore', 'vercel.json', '*.py', '*.md',
           'pages.html', 'DATUM-Manufacturing-Website-Review-Pack.pdf', '_*', '.htaccess']
ROOT_ONLY_EXCLUDE = ['datum-logo.svg']   # source copy at the repo root; the site uses assets/img/datum-logo.svg
SEGS = '|'.join(sorted(PAGES[1:] + ['assets', 'videos', 'favicon[\\w.-]*', 'apple-touch-icon[\\w.-]*', 'sitemap\\.xml'], key=len, reverse=True))
# "/x" inside quotes, parentheses, backticks or after '=' where x is a known top-level segment
RX_SEG = re.compile(r'(?<=["\'(`=])/(?=(?:' + SEGS + r')(?:[/?#."\'`)\s]|$))')
RX_HOME = re.compile(r'(href=["\'])/(?=["\'#?])')


def excluded(rel):
    parts = rel.replace('\\', '/').split('/')
    if len(parts) == 1 and parts[0] in ROOT_ONLY_EXCLUDE: return True
    return any(fnmatch.fnmatch(p, pat) for p in parts for pat in EXCLUDE)


def rewrite(text):
    text = RX_SEG.sub(BASE + '/', text)
    text = RX_HOME.sub(lambda m: m.group(1) + BASE + '/', text)
    text = text.replace(CFG['preview_origin'].rstrip('/'), ORIGIN + BASE)
    return text


def page_url(p):
    return BASE + '/' if p in ('', 'index') else BASE + '/' + p


def build():
    if os.path.isdir(DIST): shutil.rmtree(DIST)
    os.makedirs(OUT)
    n = 0
    for dp, dns, fns in os.walk(ROOT):
        rel_dir = os.path.relpath(dp, ROOT)
        dns[:] = [d for d in dns if not excluded(os.path.join(rel_dir, d) if rel_dir != '.' else d)]
        for fn in fns:
            rel = os.path.normpath(os.path.join(rel_dir, fn)) if rel_dir != '.' else fn
            if excluded(rel): continue
            src, dst = os.path.join(ROOT, rel), os.path.join(OUT, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.splitext(fn)[1].lower() in ('.html', '.js', '.css', '.xml', '.txt', '.svg', '.json'):
                open(dst, 'w', encoding='utf-8', newline='').write(rewrite(open(src, encoding='utf-8').read()))
            else:
                shutil.copy2(src, dst)
            n += 1
    # 404 at the output root too, so any unknown address on the deployment shows the branded page
    shutil.copy2(os.path.join(OUT, '404.html'), os.path.join(DIST, '404.html'))
    # robots.txt: production robots belong to the main domain; keep a copy at the base for reference
    open(os.path.join(DIST, 'robots.txt'), 'w', encoding='utf-8').write(
        f'User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}{BASE}/sitemap.xml\n')

    # Redirects (Vercel keeps the query string, so UTM parameters survive)
    red = [{'source': '/', 'destination': BASE + '/', 'permanent': True}]
    for old, new in LEGACY.items():
        red.append({'source': '/' + old, 'destination': page_url(new), 'permanent': True})
        red.append({'source': BASE + '/' + old, 'destination': page_url(new), 'permanent': True})
    for p in PAGES[1:]:
        red.append({'source': '/' + p, 'destination': page_url(p), 'permanent': True})
        red.append({'source': '/' + p + '.html', 'destination': page_url(p), 'permanent': True})
    red.append({'source': '/assets/:path*', 'destination': BASE + '/assets/:path*', 'permanent': True})
    red.append({'source': '/videos/:path*', 'destination': BASE + '/videos/:path*', 'permanent': True})
    seen, uniq = set(), []
    for r in red:
        if r['source'] not in seen: seen.add(r['source']); uniq.append(r)
    sec = [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'X-Frame-Options', 'value': 'SAMEORIGIN'},
           {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
           {'key': 'Permissions-Policy', 'value': 'camera=(), microphone=(), geolocation=()'}]
    vj = {'$schema': 'https://openapi.vercel.sh/vercel.json', 'cleanUrls': True, 'trailingSlash': False,
          'redirects': uniq,
          'headers': [{'source': '/(.*)', 'headers': sec},
                      {'source': BASE + '/assets/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=604800'}]},
                      {'source': BASE + '/videos/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=604800'}]}]}
    json.dump(vj, open(os.path.join(DIST, 'vercel.json'), 'w', encoding='utf-8'), indent=2)

    # Apache equivalent (placed in the base folder)
    ht = ['# DATUM manufacturing site: clean URLs and legacy redirects. Query strings (UTM) are kept.',
          'Options -MultiViews', 'RewriteEngine On', 'ErrorDocument 404 ' + BASE + '/404.html']
    for old, new in LEGACY.items():
        ht.append(f'RewriteRule ^{re.escape(old)}$ {page_url(new)} [R=301,L]')
    ht += ['# /page.html -> /page', 'RewriteCond %{THE_REQUEST} \\s/+(.+?)\\.html[\\s?]',
           'RewriteRule ^ /%1 [R=301,L]',
           '# /page -> page.html', 'RewriteCond %{REQUEST_FILENAME} !-f', 'RewriteCond %{REQUEST_FILENAME}.html -f',
           'RewriteRule ^(.+?)/?$ $1.html [L]']
    open(os.path.join(OUT, '.htaccess'), 'w', encoding='utf-8', newline='\n').write('\n'.join(ht) + '\n')

    # Old preview domain -> production, page by page (deploy this to the preview project at launch)
    pr = [{'source': '/', 'destination': ORIGIN + BASE + '/', 'permanent': True}]
    for old, new in LEGACY.items():
        pr.append({'source': '/' + old, 'destination': ORIGIN + page_url(new), 'permanent': True})
    for p in PAGES[1:]:
        pr.append({'source': '/' + p, 'destination': ORIGIN + page_url(p), 'permanent': True})
        pr.append({'source': '/' + p + '.html', 'destination': ORIGIN + page_url(p), 'permanent': True})
    pr.append({'source': '/:path*', 'destination': ORIGIN + BASE + '/:path*', 'permanent': True})
    d = os.path.join(ROOT, 'deploy', 'preview-redirect'); os.makedirs(d, exist_ok=True)
    json.dump({'$schema': 'https://openapi.vercel.sh/vercel.json', 'redirects': pr}, open(os.path.join(d, 'vercel.json'), 'w', encoding='utf-8'), indent=2)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
        f'<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={ORIGIN}{BASE}/"><link rel="canonical" href="{ORIGIN}{BASE}/"><title>DATUM by SoluLab</title><a href="{ORIGIN}{BASE}/">DATUM manufacturing ERP</a>\n')

    print(f'dist ready: {n} files under {BASE}/, {len(uniq)} redirects')


if __name__ == '__main__':
    build()
