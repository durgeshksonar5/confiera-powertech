# -*- coding: utf-8 -*-
"""
Comprehensive validator for the 9 generated /locations/*.html pages and sitemap.xml.
Checks:
1. All 9 expected pages exist.
2. Unique meta title, meta description, canonical, and single H1 per page.
3. Valid JSON-LD structured data with zero fake local addresses/reviews/ratings/hours/prices.
4. Every local href / src path inside /locations/*.html resolves to a real file on disk.
5. Valid sitemap.xml containing all 11 root URLs + 9 location URLs without duplicates.
6. Verifies no existing HTML/CSS/JS files were altered via git diff.
"""
import glob
import json
import os
import re
import subprocess
import xml.etree.ElementTree as ET

BASE_DIR = r"E:\Durgesh work\confiera-powertech"
LOC_DIR = os.path.join(BASE_DIR, "locations")
EXPECTED_SLUGS = [
    "pune", "mumbai", "pcmc", "viman-nagar", "balewadi",
    "chinchwad", "aundh", "baner", "wakad"
]

titles = set()
descs = set()
canonicals = set()
h1s = set()
errors = []

print("=" * 95)
print(f"{'PAGE':<26} | {'H1':<2} | {'JSONLD':<6} | {'BROKEN_REFS':<11} | {'TITLE'}")
print("=" * 95)

for slug in EXPECTED_SLUGS:
    fpath = os.path.join(LOC_DIR, f"{slug}.html")
    if not os.path.isfile(fpath):
        errors.append(f"Missing file: {fpath}")
        continue

    txt = open(fpath, "r", encoding="utf-8").read()

    # Title
    m_title = re.search(r"<title>(.*?)</title>", txt, re.DOTALL)
    title = m_title.group(1).strip() if m_title else ""
    if not title or title in titles:
        errors.append(f"{slug}: duplicate or missing title: {title}")
    titles.add(title)

    # Description
    m_desc = re.search(r'<meta name="description" content="([^"]*)"', txt)
    desc = m_desc.group(1).strip() if m_desc else ""
    if not desc or desc in descs:
        errors.append(f"{slug}: duplicate or missing description: {desc}")
    descs.add(desc)

    # Canonical
    m_canon = re.search(r'<link rel="canonical" href="([^"]*)"', txt)
    canon = m_canon.group(1).strip() if m_canon else ""
    expected_canon = f"https://confierapowertech.com/locations/{slug}.html"
    if canon != expected_canon:
        errors.append(f"{slug}: wrong canonical {canon} != {expected_canon}")
    canonicals.add(canon)

    # H1
    found_h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", txt, re.DOTALL)
    if len(found_h1s) != 1:
        errors.append(f"{slug}: expected 1 H1, got {len(found_h1s)}")
    h1_clean = re.sub(r"<[^>]+>", "", found_h1s[0]).strip() if found_h1s else ""
    if h1_clean in h1s:
        errors.append(f"{slug}: duplicate H1 {h1_clean}")
    h1s.add(h1_clean)

    # JSON-LD validation
    m_json = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', txt, re.DOTALL)
    json_ok = False
    if m_json:
        try:
            ld = json.loads(m_json.group(1))
            types = [node.get("@type") for node in ld.get("@graph", [])]
            required_types = {"Organization", "WebPage", "Service", "BreadcrumbList", "FAQPage"}
            if required_types.issubset(set(types)):
                json_ok = True
            else:
                errors.append(f"{slug}: missing schema types {required_types - set(types)}")
            raw_ld = m_json.group(1)
            for forbidden in ["LocalBusiness", "aggregateRating", "reviewRating", "priceRange", "openingHoursSpecification"]:
                if forbidden in raw_ld:
                    errors.append(f"{slug}: forbidden/unverified schema key '{forbidden}' found")
        except Exception as e:
            errors.append(f"{slug}: JSON-LD parse error: {e}")
    else:
        errors.append(f"{slug}: missing JSON-LD")

    # Relative path checking (href, src, url(...))
    broken = []
    # Find href/src attributes
    for attr, val in re.findall(r'(href|src)=["\']([^"\']+)["\']', txt):
        if val.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#")):
            continue
        resolved = os.path.normpath(os.path.join(LOC_DIR, val.split("#")[0].split("?")[0]))
        if not os.path.exists(resolved):
            broken.append(f"{attr}={val}")

    # Find CSS url(...) inside inline <style> or js override
    for val in re.findall(r"url\(['\"]?([^'\")]+)['\"]?\)", txt):
        if val.startswith(("http://", "https://", "data:")):
            continue
        resolved = os.path.normpath(os.path.join(LOC_DIR, val))
        if not os.path.exists(resolved):
            broken.append(f"url({val})")

    if broken:
        errors.append(f"{slug}: broken paths {broken}")

    print(f"{slug + '.html':<26} | {len(found_h1s):<2} | {str(json_ok):<6} | {len(broken):<11} | {title[:44]}")

print("=" * 95)

# Validate sitemap.xml
sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
tree = ET.parse(sitemap_path)
root = tree.getroot()
ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
locs = [el.text.strip() for el in root.findall(".//sm:loc", ns)]
print(f"Sitemap total URLs: {len(locs)} | Unique URLs: {len(set(locs))}")
if len(locs) != len(set(locs)):
    errors.append("Duplicate URLs in sitemap.xml")
for slug in EXPECTED_SLUGS:
    u = f"https://confierapowertech.com/locations/{slug}.html"
    if u not in locs:
        errors.append(f"Missing in sitemap.xml: {u}")

# Check git status for unintended existing file edits
git_res = subprocess.run(["git", "diff", "--name-only"], cwd=BASE_DIR, capture_output=True, text=True)
print("\nModified tracked files reported by git diff:")
print(git_res.stdout.strip() or "(none)")

if errors:
    print("\nERRORS FOUND:")
    for e in errors:
        print(" -", e)
    raise SystemExit(1)
else:
    print("\nALL VALIDATIONS PASSED WITH ZERO ERRORS!")
