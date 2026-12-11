"""Render one 1200x630 social-share image per page into assets/img/og/<key>.jpg.
Needs the local preview server (python .claude/serve.py 5500) and Playwright.  Usage: python .claude/build_og.py"""
import os, html
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'assets', 'img', 'og'); os.makedirs(OUT, exist_ok=True)
# key: (eyebrow, headline, screenshot)
OG = {
    'home': ('AI-powered manufacturing ERP', 'See where every plant loses margin, and fix it', 'operations-overview'),
    'product': ('Platform overview', 'Every module from order to cash, with AI built in', 'operations-overview'),
    'use-cases': ('Use cases', '20 everyday plant and finance workflows on DATUM', 'orders-at-risk'),
    'interactive-demo': ('Interactive demo', 'Explore a DATUM workspace for your plant', 'ai-insights'),
    'integrations': ('Integrations', 'Works with your ERP, accounting, machines and CAD', 'operations-overview'),
    'industries': ('By industry', 'Configured for how you make things', 'margin-forecast'),
    'roles': ('By role', 'What DATUM gives every manufacturing leader', 'ai-insights'),
    'challenges': ('By business challenge', 'Margin, delays, shortages, downtime: solved at the source', 'orders-at-risk'),
    'blueprints': ('Implementation blueprints', 'How DATUM is rolled out, step by step', 'operations-overview'),
    'roi': ('ROI calculator', 'Estimate your savings and payback in two minutes', 'cash-working-capital'),
    'readiness': ('ERP readiness check', '8 questions. An instant readiness score.', 'margin-forecast'),
    'pricing': ('Pricing & engagement', 'How DATUM projects are scoped and priced', 'cash-working-capital'),
    'security': ('Security & trust', 'Data protection, access control and governed AI', 'ask-datum'),
    'faqs': ('FAQs', 'Answers to common questions about DATUM', 'ask-datum'),
    'brochure': ('Product brochure', 'DATUM Manufacturing ERP at a glance', 'operations-overview'),
    'book': ('Book a demo', 'Discover where your manufacturing business is losing money', 'margin-forecast'),
}
TPL = '''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:I;src:local("Inter"),local("Segoe UI")}
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;font-family:Inter,"Segoe UI",system-ui,sans-serif;
background:radial-gradient(60% 90% at 100% 0%,rgba(197,34,66,.42),transparent 60%),linear-gradient(135deg,#0E1A2E,#14233C 60%,#1B2F52);color:#fff;position:relative}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:40px 40px}
.l{position:absolute;left:64px;top:56px;width:560px}
.logo{display:flex;align-items:center;gap:14px;font-weight:800;font-size:30px}.logo img{width:52px;height:52px;background:#fff;border-radius:12px;padding:6px}
.logo small{display:block;font-size:15px;font-weight:600;color:#C9D2E3}
.eb{margin-top:74px;font-size:19px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#FF8FA6}
h1{margin-top:16px;font-size:50px;line-height:1.08;letter-spacing:-.02em;font-weight:800}
.ft{position:absolute;left:64px;bottom:50px;font-size:19px;color:#C9D2E3}.ft b{color:#fff}
.shot{position:absolute;right:-60px;top:92px;width:600px;border-radius:16px;border:8px solid #0B1628;box-shadow:0 40px 90px rgba(0,0,0,.45);transform:perspective(1400px) rotateY(-12deg)}
.bar{position:absolute;left:0;right:0;bottom:0;height:8px;background:#C52242}
</style></head><body><div class="grid"></div>
<div class="l"><div class="logo"><img src="/assets/img/datum-logo.svg"><div>DATUM<small>by SoluLab</small></div></div>
<p class="eb">{eb}</p><h1>{h}</h1></div>
<img class="shot" src="/assets/img/product/{img}.webp">
<p class="ft"><b>Manufacturing ERP</b> · Book a 30-minute session</p><div class="bar"></div></body></html>'''

tmp = os.path.join(ROOT, '_og.html')
try:
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630})
        for k, (eb, h, img) in OG.items():
            open(tmp, 'w', encoding='utf-8').write(TPL.replace('{eb}', html.escape(eb)).replace('{h}', html.escape(h)).replace('{img}', img))
            pg.goto('http://127.0.0.1:5500/_og.html', wait_until='networkidle')
            pg.screenshot(path=os.path.join(OUT, k + '.jpg'), type='jpeg', quality=86)
            print('og', k)
        b.close()
finally:
    if os.path.exists(tmp): os.remove(tmp)
