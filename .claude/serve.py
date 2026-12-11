"""Local preview server for the DATUM site, with Range support so videos can seek (like Vercel)."""
import os, re, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def send_head(self):
        # Clean URLs like Vercel: /product -> product.html, unknown paths -> 404.html
        path0 = self.path.split('?', 1)[0].split('#', 1)[0]
        if path0 != '/' and not os.path.splitext(path0)[1]:
            if os.path.isfile(self.translate_path(path0.rstrip('/') + '.html')):
                q = self.path[len(path0):]
                self.path = path0.rstrip('/') + '.html' + q
        if not os.path.exists(self.translate_path(self.path)) and os.path.isfile(os.path.join(ROOT, '404.html')):
            body = open(os.path.join(ROOT, '404.html'), 'rb').read()
            self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body))); self.end_headers()
            import io; return io.BytesIO(body)
        rng = self.headers.get('Range')
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path):
            return super().send_head()
        m = re.match(r'bytes=(\d*)-(\d*)', rng)
        size = os.path.getsize(path)
        if not m:
            return super().send_head()
        start, end = m.group(1), m.group(2)
        if start == '':
            start, end = max(0, size - int(end)), size - 1
        else:
            start, end = int(start), (int(end) if end else size - 1)
        if start >= size:
            self.send_error(416); return None
        end = min(end, size - 1)
        f = open(path, 'rb'); f.seek(start)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(end - start + 1))
        self.send_header('Accept-Ranges', 'bytes')
        self.end_headers()
        self._remaining = end - start + 1
        return f

    def copyfile(self, src, dst):
        rem = getattr(self, '_remaining', None)
        if rem is None:
            return super().copyfile(src, dst)
        while rem > 0:
            chunk = src.read(min(65536, rem))
            if not chunk: break
            dst.write(chunk); rem -= len(chunk)
        self._remaining = None

    def end_headers(self):
        if not self.headers.get('Range'):
            self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5500
    ThreadingHTTPServer(('127.0.0.1', port), Handler).serve_forever()
