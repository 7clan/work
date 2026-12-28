"""Offline preview of this specific module's QWeb template subset.
Not Odoo. Does not implement website.layout, Odoo JS, cookies, DB or editing.
The same XML/CSS/catalog is used, with a small restricted expression evaluator.
"""
import ast
import html
import importlib.util
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / "saudi_fitness_website"
spec = importlib.util.spec_from_file_location("catalog", ROOT / "catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)
TEMPLATES = {t.attrib["id"]: t for t in ET.parse(ROOT / "views/templates.xml").getroot()}
CSS_PATH = "/fitness-preview.css"
STATIC_PREFIX = "/saudi_fitness_website/static/src/"
PUBLIC_ASSETS = {
    STATIC_PREFIX + "img/campaign.webp": ("static/src/img/campaign.webp", "image/webp"),
    STATIC_PREFIX + "img/editorial.webp": ("static/src/img/editorial.webp", "image/webp"),
    STATIC_PREFIX + "img/studio.webp": ("static/src/img/studio.webp", "image/webp"),
    STATIC_PREFIX + "fonts/NotoKufiArabic-Bold.woff2": ("static/src/fonts/NotoKufiArabic-Bold.woff2", "font/woff2"),
    STATIC_PREFIX + "fonts/NotoSansArabic-Regular.woff2": ("static/src/fonts/NotoSansArabic-Regular.woff2", "font/woff2"),
}

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

def expr(source, ctx):
    def walk(node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            return ctx[node.id]
        if isinstance(node, ast.Subscript):
            return walk(node.value)[walk(node.slice)]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            return not walk(node.operand)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return walk(node.left) + walk(node.right)
        if isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], ast.Eq):
            return walk(node.left) == walk(node.comparators[0])
        if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.And):
            result = True
            for item in node.values:
                result = walk(item)
                if not result:
                    break
            return result
        raise ValueError(f"Unsupported local preview expression: {source}")
    return walk(ast.parse(source, mode="eval").body)

def esc(value):
    return html.escape(str(value if value is not None else ""), quote=True)

def children(elem, ctx):
    out = esc(elem.text or "")
    chain = False
    for child in elem:
        if "t-if" in child.attrib:
            chain = bool(expr(child.attrib["t-if"], ctx))
            if chain:
                out += render(child, ctx)
        elif "t-elif" in child.attrib:
            if not chain and expr(child.attrib["t-elif"], ctx):
                out += render(child, ctx)
                chain = True
        elif "t-else" in child.attrib:
            if not chain:
                out += render(child, ctx)
            chain = False
        else:
            chain = False
            out += render(child, ctx)
        out += esc(child.tail or "")
    return out

def render(elem, ctx, loop=True):
    a = elem.attrib
    if "t-foreach" in a and loop:
        return "".join(render(elem, {**ctx, a["t-as"]: item}, False) for item in expr(a["t-foreach"], ctx))
    if "t-set" in a:
        return ""
    if "t-call" in a:
        if a["t-call"] == "website.layout":
            return children(elem, ctx)
        template_name = a["t-call"].split(".")[-1]
        return children(TEMPLATES[template_name], {**ctx, "_slot": children(elem, ctx)})
    if "t-out" in a:
        content = ctx["_slot"] if a["t-out"] == "0" else esc(expr(a["t-out"], ctx))
    else:
        content = children(elem, ctx)
    if elem.tag in {"t", "template"}:
        return content
    attrs = []
    for k, v in a.items():
        if k.startswith("t-att-"):
            name = k[6:]
            value = expr(v, ctx)
            if value is None or value is False:
                continue
            attrs.append(f' {name}="{esc(name if value is True else value)}"')
        elif not k.startswith("t-"):
            attrs.append(f' {k}="{esc(v)}"')
    tag = "main" if a.get("id") == "fitness-main" else elem.tag
    start = f"<{tag}{''.join(attrs)}>"
    return start if tag in VOID else f"{start}{content}</{tag}>"

def render_page(route, query=None):
    if route == "/fitness":
        name, context = "home", {"packages": catalog.PACKAGES}
    elif route == "/fitness/checkout":
        name, context = "checkout", catalog.demo_context(query or {})
    elif route == "/fitness/policies":
        name, context = "policies", {}
    else:
        return None
    result = children(TEMPLATES[name], context)
    return '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>معاينة التصميم (بدون Odoo)</title><style>body{margin:0}</style><link rel="stylesheet" href="/fitness-preview.css"></head><body>' + result + '</body></html>'

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parts = urlsplit(self.path)
        if parts.path == "/":
            self.send_response(302)
            self.send_header("Location", "/fitness")
            self.end_headers()
            return
        if parts.path == CSS_PATH:
            body = (ROOT / "static/src/css/fitness.css").read_bytes()
            kind = "text/css; charset=utf-8"
        elif parts.path in PUBLIC_ASSETS:
            source, kind = PUBLIC_ASSETS[parts.path]
            body = (ROOT / source).read_bytes()
        else:
            result = render_page(parts.path, parse_qs(parts.query, keep_blank_values=True))
            if result is None:
                self.send_error(404)
                return
            body, kind = result.encode("utf-8"), "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Robots-Tag", "noindex, nofollow")
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    print("Layout-only preview: http://127.0.0.1:8070/fitness (not Odoo runtime)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8070), Handler).serve_forever()
