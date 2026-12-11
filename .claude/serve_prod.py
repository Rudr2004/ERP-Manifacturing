"""Serve dist/ locally the way Vercel would: redirects from dist/vercel.json (query string kept),
clean URLs (/page -> page.html, /page.html -> 308 /page), Range requests and the 404 page.
Usage: python .claude/serve_prod.py 5600"""
import os, re, sys, json, io
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist')
VJ = json.load(open(os.path.join(ROOT, 'vercel.json'), encoding='utf-8'))


def match(src, path):
    if ':path*' in src:
        pre = src.split('/:path*')[0]
        if path == pre or path.startswith(pre + '/'):
            return path[len(pre) + 1:]
        return None
    return '' if src == path else None


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def redirect(self, loc, code=308):
        self.send_response(code); self.send_header('Location', loc); self.send_header('Content-Length', '0'); self.end_headers()

    def send_head(self):
        path, _, qs = self.path.partition('?')
        q = ('?' + qs) if qs else ''
        for r in VJ['redirects']:
            m = match(r['source'], path)
            if m is not None:
                self.redirect(r['destination'].replace(':path*', m) + q, 308 if r.get('permanent') else 307); return None
        if path.endswith('.html'):
            self.redirect(path[:-5] + q); return None
        if path != '/' and path.endswith('/') and not os.path.isdir(self.translate_path(path)):
            self.redirect(path.rstrip('/') + q); return None
        fs = self.translate_path(path)
        if os.path.isdir(fs) and os.path.isfile(os.path.join(fs, 'index.html')):
            self.path = path.rstrip('/') + '/index.html'
        elif not os.path.splitext(path)[1] and os.path.isfile(fs + '.html'):
            self.path = path + '.html'
        if not os.path.exists(self.translate_path(self.path)):
            body = open(os.path.join(ROOT, '404.html'), 'rb').read()
            self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body))); self.end_headers(); return io.BytesIO(body)
        rng = self.headers.get('Range'); fp = self.translate_path(self.path)
        m = re.match(r'bytes=(\d*)-(\d*)', rng or '')
        if not m or not os.path.isfile(fp): return super().send_head()
        size = os.path.getsize(fp); a = int(m.group(1) or 0); b = int(m.group(2) or size - 1); b = min(b, size - 1)
        f = open(fp, 'rb'); f.seek(a); data = f.read(b - a + 1); f.close()
        self.send_response(206); self.send_header('Content-Type', self.guess_type(fp))
        self.send_header('Content-Range', f'bytes {a}-{b}/{size}'); self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Length', str(len(data))); self.end_headers(); return io.BytesIO(data)

    def log_message(self, *a): pass


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5600
    print(f'http://localhost:{port}/datum/manufacturing/')
    ThreadingHTTPServer(('', port), H).serve_forever()
