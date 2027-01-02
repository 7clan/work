"""Local layout preview from the actual QWeb XML. Not an Odoo runtime."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from xml.etree import ElementTree as ET
import os
ROOT = Path(__file__).resolve().parents[1]
PAGE = ET.parse(ROOT / 'fff_fitness_website/views/website.xml').find(".//div[@id='wrap']")
HTML = ('<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">'
        '<title>FFF | Odoo layout preview</title><style>body{margin:0}</style>'
        '<link rel="stylesheet" href="/fff_fitness_website/static/src/css/fff.css"></head><body>'
        + ET.tostring(PAGE, encoding='unicode',method='html') + '<script src="/fff_fitness_website/static/src/js/language.js"></script><script src="/fff_fitness_website/static/src/js/motion.js"></script></body></html>').encode('utf-8')
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        route=self.path.split('?')[0]
        if route in ('/', '/fff'):
            self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Length',str(len(HTML))); self.send_header('X-Robots-Tag','noindex, nofollow')
            self.end_headers(); self.wfile.write(HTML)
        elif route.startswith('/fff_fitness_website/static/src/'):
            super().do_GET()
        else:
            self.send_error(404)
if __name__ == '__main__':
    os.chdir(ROOT)
    print('Odoo layout-only preview: http://127.0.0.1:8070/fff',flush=True)
    ThreadingHTTPServer(('127.0.0.1',8070),Handler).serve_forever()
