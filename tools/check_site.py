#!/usr/bin/env python3
"""Site checker (read-only). Run from the project root:  python3 tools/check_site.py docs

Fails (exit 1) when it finds a problem that would break the site or weaken its security:
  * every page has the strict Content-Security-Policy and it has no unsafe-inline / unsafe-eval / http: sources
  * the SHA-256 hash in the CSP matches the one inline script on each page
  * no inline style="" attributes, no inline event handlers (onclick=...), no javascript: links
  * every external link that opens a new tab has rel="noopener"
  * every local href / src / preload points to a file that exists
  * ids are unique per page, every page has a <title> and a meta description
  * docs/CNAME is not empty, sitemap URLs match real files, lang/en.json is valid JSON
"""
import base64, hashlib, json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

DOCS = sys.argv[1] if len(sys.argv) > 1 else "docs"
problems = []


def bad(page, msg):
    problems.append(f"{page}: {msg}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.inline_scripts = [], [], []
        self.attrs_seen, self.meta, self.title = [], {}, ""
        self._in_script = None
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.attrs_seen.append((tag, a))
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "meta":
            key = a.get("name") or a.get("http-equiv") or a.get("property")
            if key:
                self.meta[key.lower()] = a.get("content", "")
        if tag == "script":
            self._in_script = {"attrs": a, "text": ""}
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "script" and self._in_script is not None:
            if "src" not in self._in_script["attrs"] and self._in_script["attrs"].get("type", "") != "application/ld+json":
                self.inline_scripts.append(self._in_script["text"])
            self._in_script = None
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_script is not None:
            self._in_script["text"] += data
        if self._in_title:
            self.title += data


def local_target(page_path, ref):
    ref = ref.split("#")[0].split("?")[0]
    if not ref:
        return None
    u = urlparse(ref)
    if u.scheme or ref.startswith("//") or ref.startswith("mailto:") or ref.startswith("tel:"):
        return None
    base = os.path.dirname(page_path)
    return os.path.normpath(os.path.join(base, unquote(ref)))


pages = sorted(f for f in os.listdir(DOCS) if f.endswith(".html"))
if not pages:
    sys.exit("no html pages found in " + DOCS)

for name in pages:
    path = os.path.join(DOCS, name)
    html = open(path, encoding="utf-8").read()
    p = Page()
    p.feed(html)

    csp = p.meta.get("content-security-policy", "")
    if not csp:
        bad(name, "missing Content-Security-Policy meta tag")
    else:
        for word in ("unsafe-inline", "unsafe-eval", "http:", "*"):
            if re.search(r"(?<![\w-])" + re.escape(word) + r"(?![\w-])", csp.replace("'self'", "")) and word != "*":
                bad(name, f"CSP contains '{word}'")
        if re.search(r"(^|[ ;])\*([ ;]|$)", csp):
            bad(name, "CSP contains a wildcard source")
        if "default-src 'none'" not in csp:
            bad(name, "CSP should start from default-src 'none'")
        hashes = re.findall(r"'sha256-([A-Za-z0-9+/=]+)'", csp)
        for script in p.inline_scripts:
            digest = base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode()
            if digest not in hashes:
                bad(name, f"inline script is not covered by a CSP hash (sha256-{digest})")

    if not p.title.strip():
        bad(name, "missing <title>")
    if not p.meta.get("description"):
        bad(name, "missing meta description")
    dup = {i for i in p.ids if p.ids.count(i) > 1}
    if dup:
        bad(name, "duplicate ids: " + ", ".join(sorted(dup)))

    for tag, a in p.attrs_seen:
        if "style" in a:
            bad(name, f"inline style attribute on <{tag}> (blocked by the CSP)")
        for k in a:
            if k.startswith("on"):
                bad(name, f"inline event handler {k} on <{tag}>")
        for k in ("href", "src", "data-src"):
            v = a.get(k)
            if not v:
                continue
            if v.strip().lower().startswith("javascript:"):
                bad(name, "javascript: link")
            if v.startswith("http://"):
                bad(name, f"insecure http:// link {v}")
            t = local_target(path, v)
            if t and not os.path.exists(t):
                bad(name, f"broken local reference {v}")
        if tag == "a" and a.get("target") == "_blank" and "noopener" not in a.get("rel", "") and a.get("href", "") not in ("#",):
            bad(name, f"target=_blank without rel=noopener: {a.get('href')}")
        if tag == "a" and a.get("target") == "_blank" and a.get("href") == "#" and "data-live-link" not in a:
            bad(name, "target=_blank link with empty href")

cname = os.path.join(DOCS, "CNAME")
if os.path.exists(cname) and not open(cname).read().strip():
    bad("CNAME", "empty CNAME file can break GitHub Pages: delete it")

sm = os.path.join(DOCS, "sitemap.xml")
if os.path.exists(sm):
    for loc in re.findall(r"<loc>([^<]+)</loc>", open(sm, encoding="utf-8").read()):
        leaf = urlparse(loc).path.rsplit("/", 1)[-1] or "index.html"
        if not os.path.exists(os.path.join(DOCS, leaf)):
            bad("sitemap.xml", f"{loc} does not match a file")

try:
    json.load(open(os.path.join(DOCS, "lang", "en.json"), encoding="utf-8"))
except Exception as e:  # noqa
    bad("lang/en.json", f"invalid JSON: {e}")

if problems:
    print("PROBLEMS FOUND:")
    for x in problems:
        print("  -", x)
    sys.exit(1)
print(f"OK: {len(pages)} pages checked, no problems.")
