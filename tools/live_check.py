#!/usr/bin/env python3
"""Checks the live site's real server answers. Read only: it never submits a form. Standard library only."""
import http.client, json, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse

H = "accelsmith.com"; S = f"https://{H}"
UA = "Mozilla/5.0 (compatible; accelsmith-site-check)"
out, bad = [], 0

def get(url, ua=UA):
    u = urlparse(url)
    c = (http.client.HTTPSConnection if u.scheme == "https" else http.client.HTTPConnection)(u.netloc, timeout=40)
    c.request("GET", (u.path or "/") + (f"?{u.query}" if u.query else ""), headers={"User-Agent": ua, "Accept": "text/html,*/*"})
    r = c.getresponse()
    return r.status, {k.lower(): v for k, v in r.getheaders()}, r.read().decode("utf-8", "replace")

def report(ok, item, detail=""):
    global bad
    bad += not ok
    out.append(f"{'PASS' if ok else 'FAIL'} | {item} | {detail}")

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.meta, self.links, self.heads, self.ld, self.canon, self.title = {}, [], [], [], "", ""
        self._t = self._ld = False; self.feed(text)
    def handle_starttag(self, t, a):
        a = dict(a)
        if t == "meta": self.meta[a.get("name") or a.get("property") or ""] = a.get("content", "")
        if t == "a" and a.get("href"): self.links.append(a["href"])
        if re.fullmatch("h[1-6]", t): self.heads.append(int(t[1]))
        if t == "link" and a.get("rel") == "canonical": self.canon = a["href"]
        self._t = self._t or (t == "title" and not self.title)
        if t == "script" and a.get("type") == "application/ld+json": self._ld = True; self.ld.append("")
    def handle_endtag(self, t):
        if t == "title": self._t = False
        if t == "script": self._ld = False
    def handle_data(self, d):
        if self._t: self.title += d
        if self._ld: self.ld[-1] += d

TITLES = {
    "": "AI and Automation Consulting in Kolkata | AccelSmith",
    "services.html": "AI Automation and AI Agent Services | AccelSmith",
    "business-process-automation.html": "Business Process Automation Consulting | AccelSmith",
    "ai-agents-for-small-business.html": "AI Agents for Small Business Tasks | AccelSmith",
    "ai-policy-for-companies.html": "AI Governance and AI Policy for Companies | AccelSmith",
    "how-we-work.html": "How We Work: Audit, Training, Build, Handover | AccelSmith",
    "free-ai-audit.html": "Free AI Audit for Your Business | AccelSmith",
    "about.html": "About AccelSmith and Founder Amit Chakraborty",
    "contact.html": "Contact AccelSmith | AI and Automation Consulting",
    "privacy.html": None, "terms.html": None,
}
PHRASES = {"": "AI and automation consulting", "business-process-automation.html": "business process automation",
           "ai-agents-for-small-business.html": "AI agents for small business", "ai-policy-for-companies.html": "AI policy for companies"}
def plain(rx, t):
    m = re.search(rx, t, re.S); return re.sub(r"<[^>]+>", "", m[1]) if m else ""
for src, to in [(f"https://www.{H}/", S + "/"), (S + "/index.html", S + "/"), (f"https://www.{H}/services.html", S + "/services.html"),
                (f"http://{H}/", S + "/"), (f"http://{H}/contact.html", S + "/contact.html")]:
    st, h, _ = get(src); report(st in (301, 308) and h.get("location") == to, src, f"{st} -> {h.get('location', '-')}")
st, h, _ = get(f"http://www.{H}/"); report(st in (301, 308), f"http://www.{H}/", f"{st} -> {h.get('location', '-')}")
report(get(S + "/no-such-page-check")[0] == 404, "wrong address returns 404")
st, h, r = get(S + "/robots.txt"); report(st == 200 and S + "/sitemap.xml" in r, "robots.txt", str(st))
st, h, sm = get(S + "/sitemap.xml"); urls = re.findall(r"<loc>(.*?)</loc>", sm)
report(st == 200 and sorted(urls) == sorted(f"{S}/{n}" for n in TITLES), "AS-01 sitemap without Insights", f"{st}, {len(urls)} pages")
for n in [*TITLES, "insights.html"]:
    u = f"{S}/{n}"; st, h, t = get(u); p = Page(t); want = TITLES.get(n)
    old = [l for l in p.links if "index.html" in l or "insights" in l]
    report(st == 200 and p.canon == u and p.heads.count(1) == 1 and not old, "/" + n, f"{st}, h1 {p.heads.count(1)}, old links {old or 'none'}")
    if want: report(p.title == want, "AS-03 title /" + n, p.title)
    report(p.meta.get("og:image") == S + "/img/share.png" and p.meta.get("twitter:card") == "summary_large_image", "ALL-04 share tags /" + n)
    left = [x for x in ("claude:search", "Draft for review", "Step 3 preview") if x in t]
    report("<h4" not in t and not left, "ALL-10 no h4, no preview leftovers /" + n, str(left or "none"))
    report(p.meta.get("og:title") == p.title and p.meta.get("og:url") == u, "P-05 share tags describe the page /" + n)
    if n in PHRASES:
        ph = PHRASES[n].lower(); where = [ph in x.lower() for x in (p.title, plain("<h1.*?>(.*?)</h1>", t), plain('<p class="lead.*?>(.*?)</p>', t))]
        report(all(where), "P-10 phrase in title, heading, first paragraph /" + n, PHRASES[n])
    report(h.get("cache-control") == "no-cache", "browsers check for a newer page /" + n, str(h.get("cache-control")))
    if n == "how-we-work.html":
        report(t.count("<summary>") == 4 == len(re.findall(r"<summary><h3>.*?</h3>", t)), "A-04 FAQ questions are h3 /" + n)
    if n in PHRASES and n:
        q = t.count("<summary>"); report(q == 4 == len(re.findall(r"<summary><h3>.*?</h3>", t)), "A-04 FAQ questions are h3 /" + n, f"{q} questions")
        report("free-ai-audit.html" in t and not re.search(r"\d+\+? years", t), "links to the free audit, no years of experience /" + n)
    if n == "services.html":
        report(all(x in p.links for x in PHRASES if x) and any("accelpro.academy" in l for l in p.links), "AS-04 services links to the 3 pages and AccelPro Academy")
    if n == "":
        report("business-process-automation.html" in p.links and "ai-agents-for-small-business.html" in p.links and "services.html#automation" not in t and "services.html#agents" not in t, "home cards link to the new pages")
        d = json.loads(p.ld[0]) if len(p.ld) == 1 else {}
        report(d.get("@id") == S + "/#org" and d.get("founder", {}).get("name") == "Amit Chakraborty" and d.get("address", {}).get("postalCode") == "700038", "ALL-05 structured data")
        report("AccelSmith, based in Kolkata" in t, "ALL-06 based in Kolkata")
    if n == "contact.html":
        report("tel:+919330352283" in t and "wa.me/919330352283" in t and "390 S N Roy Road<br>Kolkata 700038" in t, "AS-02 phone, WhatsApp and address")
# Repeat the home page request with compression on, because the CDN has several edge servers.
import gzip
seen = {}
for i in range(30):
    c = http.client.HTTPSConnection(H, timeout=40)
    c.request("GET", "/", headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,*/*;q=0.8", "Accept-Encoding": "gzip"})
    x = c.getresponse(); b = x.read(); b = gzip.decompress(b) if x.getheader("content-encoding") == "gzip" else b
    k = "new" if "AI and automation consulting for the work" in b.decode("utf-8", "replace") else f"not new, status {x.status}"; seen[k] = seen.get(k, 0) + 1
report(set(seen) == {"new"}, "home page, 30 compressed requests", str(seen))
st, h, _ = get(S + "/img/share.png"); report(st == 200, "share image", f"{st} {h.get('content-type')}")
st, h, t = get(S + "/free-ai-audit.html"); report('id="cf"' in t and "script.js" in t, "ALL-07 audit form on the page")
report(get(S + "/contact.php")[0] == 405, "ALL-07 form handler is running (no message sent)")
report(all(get(S + "/" + f)[0] == 200 for f in ("styles.css?v=2", "script.js", "img/amit.jpg", "img/accelsmith-logo.webp", "img/accelsmith-mark.webp")), "styles, script and images load")
report(get("https://start.accelsmith.com/")[0] in (200, 301, 302, 307, 308), "start.accelsmith.com still answers", str(get("https://start.accelsmith.com/")[0]))
out.append(f"INFO | GPTBot request | {get(S + '/', 'Mozilla/5.0 (compatible; GPTBot/1.2; +https://openai.com/gptbot)')[0]}")
print("\n".join(out))
print("::notice title=Live check::" + f"{bad} failed%0A" + "%0A".join(x.replace("%", "%25") for x in out))
sys.exit(1 if bad else 0)
