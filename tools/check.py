#!/usr/bin/env python3
"""Post-deploy check:  python3 tools/check.py https://your-site.netlify.app [--test-submit]
Verifies pages, motion files, security headers and that Netlify detected the forms. --test-submit sends one clearly-labelled
test quote; then confirm it appears in Netlify > Forms > quote (and in your email) and delete it."""
import sys, re, urllib.request, urllib.parse, urllib.error
base = sys.argv[1].rstrip("/"); ok = True
def get(p):
    try:
        r = urllib.request.urlopen(base + p, timeout=20); return r.status, r.headers, r.read().decode("utf8", "replace")
    except urllib.error.HTTPError as e: return e.code, e.headers, ""
def res(good, msg):
    global ok; ok &= good; print(("PASS " if good else "FAIL ") + msg)
for p in ["/", "/haulage/", "/moving/", "/logistics/", "/landscaping/", "/cleaning/", "/quote/", "/privacy/", "/sitemap.xml", "/robots.txt",
          "/motion.js", "/js-flag.js", "/vendor/gsap-3.15.1.min.js", "/vendor/ScrollTrigger-3.15.1.min.js", "/vendor/lenis-1.1.13.min.js", "/fonts/dm-sans.woff2", "/fonts/inter.woff2",
          "/logo.png", "/globe.png", "/editor.js", "/editor.css"]:
    s, h, b = get(p); res(s == 200, f"{p} -> {s}")
s, h, b = get("/quote/")
res("content-security-policy" in {k.lower() for k in h.keys()}, "CSP header present")
res(h.get("X-Content-Type-Options") == "nosniff", "nosniff header present")
res('data-netlify="true"' in b and 'name="form-name" value="quote"' in b, "quote form markup includes Netlify attributes")
s, h, b = get("/sitemap.xml"); res(base.split("//")[1].split("/")[0] in b or "princeways" in b, "sitemap lists absolute URLs (check domain matches yours)")
if "--test-submit" in sys.argv:
    d = urllib.parse.urlencode({"form-name": "quote", "service": "Moving", "pickup": "TEST - please delete", "fullname": "Deploy check", "phone": "0000000", "details": "Automated deploy check"}).encode()
    try:
        r = urllib.request.urlopen(urllib.request.Request(base + "/", d, {"Content-Type": "application/x-www-form-urlencoded"}), timeout=20)
        res(r.status in (200, 303), f"test submission accepted ({r.status}). NOW confirm it shows in Netlify > Forms > quote.")
    except urllib.error.HTTPError as e: res(False, f"test submission rejected ({e.code}): Forms not detected. Netlify > Site configuration > Forms > enable form detection, then redeploy.")
print("\nALL CHECKS PASSED" if ok else "\nSOME CHECKS FAILED"); sys.exit(0 if ok else 1)
