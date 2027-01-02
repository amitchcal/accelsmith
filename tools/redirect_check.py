#!/usr/bin/env python3
"""Checks that accelsmith.in and accel-pro.in redirect to their main sites, and that the accelsmith.in email records are in place. Read only."""
import http.client, json, socket, sys, urllib.request
out, bad = [], 0
def report(ok, item, detail=""):
    global bad; bad += not ok; out.append(f"{'PASS' if ok else 'FAIL'} | {item} | {detail}")
for scheme in ("http", "https"):
    for host, to in (("accelsmith.in", "https://accelsmith.com"), ("www.accelsmith.in", "https://accelsmith.com"),
                     ("accel-pro.in", "https://accelpro.academy"), ("www.accel-pro.in", "https://accelpro.academy")):
        for path in ("/", "/contact.html"):
            try:
                c = (http.client.HTTPSConnection if scheme == "https" else http.client.HTTPConnection)(host, timeout=30)
                c.request("GET", path, headers={"User-Agent": "accelsmith-site-check"}); r = c.getresponse(); loc = r.getheader("location") or "-"
                report(r.status == 301 and loc.rstrip("/") == to, f"{scheme}://{host}{path}", f"{r.status} -> {loc}")
            except Exception as e: report(False, f"{scheme}://{host}{path}", type(e).__name__ + " " + str(e)[:90])
def dns(name, t):
    d = json.load(urllib.request.urlopen(f"https://dns.google/resolve?name={name}&type={t}", timeout=20)); return sorted(a["data"] for a in d.get("Answer", []))
mx = dns("accelsmith.in", "MX"); report(mx == ["10 mx.zoho.in.", "20 mx2.zoho.in.", "30 mx3.zoho.in."], "MX", str(mx))
t = " ".join(dns("accelsmith.in", "TXT")); report("v=spf1 include:zohomail.in -all" in t and "zoho-verification" in t, "SPF and Zoho verification")
report("v=DMARC1" in " ".join(dns("_dmarc.accelsmith.in", "TXT")), "DMARC"); report("v=DKIM1" in " ".join(dns("zmail._domainkey.accelsmith.in", "TXT")), "DKIM")
out.append("INFO | A | " + str(dns("accelsmith.in", "A")))
print("\n".join(out)); print(f"::notice title=Redirect check::{bad} failed%0A" + "%0A".join(x.replace("%", "%25") for x in out)); sys.exit(1 if bad else 0)
