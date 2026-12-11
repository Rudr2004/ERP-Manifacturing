"""Print brochure.html to assets/DATUM-Manufacturing-ERP-Brochure.pdf with production links.
Needs the local preview server running (python .claude/serve.py 5500) and Playwright.
Usage: python .claude/build_brochure.py"""
import os, re, json
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CFG = json.load(open(os.path.join(HERE, 'deploy.json'), encoding='utf-8'))
SITE = (CFG['preview_origin'].rstrip('/') if CFG.get('live') == 'preview'
        else CFG['production_origin'].rstrip('/') + '/' + CFG['base_path'].strip('/'))
src = open(os.path.join(ROOT, 'brochure.html'), encoding='utf-8').read()
# Page links point at the live site; assets stay local so the PDF renders from this copy
src = re.sub(r'href="/(?!/|assets/|favicon|apple-touch)', 'href="' + SITE + '/', src)
tmp = os.path.join(ROOT, '_brochure_print.html')
open(tmp, 'w', encoding='utf-8').write(src)
out = os.path.join(ROOT, 'assets', 'DATUM-Manufacturing-ERP-Brochure.pdf')
try:
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto('http://127.0.0.1:5500/_brochure_print.html', wait_until='networkidle')
        pg.emulate_media(media='print')
        pg.pdf(path=out, prefer_css_page_size=True, print_background=True)
        b.close()
finally:
    os.remove(tmp)
print('wrote', out)
