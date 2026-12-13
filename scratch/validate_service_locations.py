# -*- coding: utf-8 -*-
"""
Comprehensive validator for:
- All 90 /services/*.html pages (10 SEO services x 9 SEO locations)
- All 9 /locations/*.html hub pages (including links to all 10 location services)
- sitemap.xml (all 110 unique URLs, valid XML, zero duplicates)
"""

import json
import os
import re
import xml.etree.ElementTree as ET

BASE_DIR = r"E:\Durgesh work\confiera-powertech"
SERVICES_DIR = os.path.join(BASE_DIR, "services")
LOCATIONS_DIR = os.path.join(BASE_DIR, "locations")

LOC_SLUGS = [
    "pune", "mumbai", "pcmc", "viman-nagar", "balewadi",
    "chinchwad", "aundh", "baner", "wakad"
]

SVC_SLUGS = [
    "solar-epc",
    "solar-installation",
    "solar-pv-systems",
    "residential-solar-installation",
    "industrial-solar-installation",
    "commercial-solar-power-plant",
    "hybrid-solar-system",
    "subsidy-solar-installation",
    "industrial-rooftop-solar",
    "industrial-solar-power-plant"
]

errors = []
titles = set()
descs = set()
canonicals = set()
h1s = set()

expected_files = []
for svc in SVC_SLUGS:
    for loc in LOC_SLUGS:
        expected_files.append(f"{svc}-{loc}.html")

print(f"Checking {len(expected_files)} service-location pages in {SERVICES_DIR}...")

for fname in expected_files:
    fpath = os.path.join(SERVICES_DIR, fname)
    if not os.path.isfile(fpath):
        errors.append(f"Missing file: {fpath}")
        continue

    txt = open(fpath, "r", encoding="utf-8").read()

    # Check for uncleaned DOCX typos
    for bad in ["Solutions Pvt Ltd, Solutions Pvt Ltd", "Pvt Ltd, is", "Pvt Ltd, offers", "Pvt Ltd, provides", "{loc}", "{region}"]:
        if bad in txt:
            errors.append(f"{fname}: unwanted string '{bad}' found")

    # Title
    m_title = re.search(r"<title>(.*?)</title>", txt, re.DOTALL)
    title = m_title.group(1).strip() if m_title else ""
    if not title or title in titles:
        errors.append(f"{fname}: missing or duplicate title '{title}'")
    titles.add(title)

    # Description
    m_desc = re.search(r'<meta name="description" content="([^"]*)"', txt)
    desc = m_desc.group(1).strip() if m_desc else ""
    if not desc or desc in descs:
        errors.append(f"{fname}: missing or duplicate description '{desc}'")
    descs.add(desc)

    # Canonical
    m_canon = re.search(r'<link rel="canonical" href="([^"]*)"', txt)
    canon = m_canon.group(1).strip() if m_canon else ""
    expected_canon = f"https://confierapowertech.com/services/{fname}"
    if canon != expected_canon or canon in canonicals:
        errors.append(f"{fname}: wrong/duplicate canonical '{canon}' != '{expected_canon}'")
    canonicals.add(canon)

    # GA & GSC
    if "G-4VQZPR2SEB" not in txt:
        errors.append(f"{fname}: missing Google Analytics tag")
    if "qe7cig2px53aKU_KDNvAuEquLdTioA5a8a3h0toDW_Q" not in txt:
        errors.append(f"{fname}: missing GSC meta tag")

    # Single unique H1
    found_h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", txt, re.DOTALL)
    if len(found_h1s) != 1:
        errors.append(f"{fname}: expected 1 H1, got {len(found_h1s)}")
    else:
        h1_clean = re.sub(r"<[^>]+>", "", found_h1s[0]).strip()
        if not h1_clean or h1_clean in h1s:
            errors.append(f"{fname}: missing or duplicate H1 '{h1_clean}'")
        h1s.add(h1_clean)

    # JSON-LD check
    m_json = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', txt, re.DOTALL)
    if not m_json:
        errors.append(f"{fname}: missing JSON-LD")
    else:
        try:
            ld = json.loads(m_json.group(1))
            types = {node.get("@type") for node in ld.get("@graph", [])}
            req = {"Organization", "WebPage", "Service", "BreadcrumbList", "FAQPage"}
            if not req.issubset(types):
                errors.append(f"{fname}: missing schema types {req - types}")
            raw_ld = m_json.group(1)
            for forbidden in ["LocalBusiness", "aggregateRating", "reviewRating", "priceRange", "openingHoursSpecification"]:
                if forbidden in raw_ld:
                    errors.append(f"{fname}: forbidden schema key '{forbidden}'")
        except Exception as e:
            errors.append(f"{fname}: JSON-LD error: {e}")

    # Image alt check
    for img_tag in re.findall(r"<img\b[^>]*>", txt):
        m_alt = re.search(r'alt=["\']([^"\']*)["\']', img_tag)
        if not m_alt or not m_alt.group(1).strip():
            errors.append(f"{fname}: image missing alt text: {img_tag}")

    # Relative path check (href, src, url(...))
    for attr, val in re.findall(r'(href|src)=["\']([^"\']+)["\']', txt):
        if val.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#")):
            continue
        resolved = os.path.normpath(os.path.join(SERVICES_DIR, val.split("#")[0].split("?")[0]))
        if not os.path.exists(resolved):
            errors.append(f"{fname}: broken {attr}={val} -> {resolved}")

    for val in re.findall(r"url\(['\"]?([^'\")]+)['\"]?\)", txt):
        if val.startswith(("http://", "https://", "data:")):
            continue
        resolved = os.path.normpath(os.path.join(SERVICES_DIR, val))
        if not os.path.exists(resolved):
            errors.append(f"{fname}: broken url({val})")

# Check all 9 location hub pages link to all 10 services and have zero broken refs
print(f"Checking {len(LOC_SLUGS)} location hub pages in {LOCATIONS_DIR}...")
for loc in LOC_SLUGS:
    lpath = os.path.join(LOCATIONS_DIR, f"{loc}.html")
    ltxt = open(lpath, "r", encoding="utf-8").read()
    for svc in SVC_SLUGS:
        expected_href = f"../services/{svc}-{loc}.html"
        if expected_href not in ltxt:
            errors.append(f"locations/{loc}.html: missing link to {expected_href}")
    for attr, val in re.findall(r'(href|src)=["\']([^"\']+)["\']', ltxt):
        if val.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#")):
            continue
        resolved = os.path.normpath(os.path.join(LOCATIONS_DIR, val.split("#")[0].split("?")[0]))
        if not os.path.exists(resolved):
            errors.append(f"locations/{loc}.html: broken {attr}={val}")

# Check sitemap.xml
sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
tree = ET.parse(sitemap_path)
root = tree.getroot()
ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
locs_xml = [el.text.strip() for el in root.findall(".//sm:loc", ns)]
print(f"Sitemap total URLs: {len(locs_xml)} | Unique URLs: {len(set(locs_xml))}")
if len(locs_xml) != len(set(locs_xml)):
    errors.append("Duplicate URLs found in sitemap.xml")
if len(locs_xml) != 110:
    errors.append(f"Expected 110 URLs in sitemap.xml (11 root + 9 locations + 90 services), got {len(locs_xml)}")
for fname in expected_files:
    u = f"https://confierapowertech.com/services/{fname}"
    if u not in locs_xml:
        errors.append(f"Missing in sitemap.xml: {u}")

if errors:
    print(f"\nERRORS FOUND ({len(errors)}):")
    for e in errors[:50]:
        print(" -", e)
    raise SystemExit(1)
else:
    print(f"\nALL 90 SERVICE-LOCATION PAGES + 9 LOCATION HUBS + SITEMAP (110 URLs) VALIDATED WITH ZERO ERRORS!")
