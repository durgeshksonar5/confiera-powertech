import glob
import re

print("=" * 80)
print(f"{'FILE':<28} | {'GA':<4} | {'GSC':<4} | {'SCHEMA':<6} | {'CANON':<5} | {'H1s':<3} | {'TITLE'}")
print("=" * 80)

for f in sorted(glob.glob('*.html')):
    txt = open(f, encoding='utf-8', errors='ignore').read()
    title = re.search(r'<title>(.*?)</title>', txt, re.DOTALL)
    h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.DOTALL)
    has_ga = 'G-4VQZPR2SEB' in txt
    has_gsc = 'qe7cig2px53aKU_KDNvAuEquLdTioA5a8a3h0toDW_Q' in txt
    has_schema = 'application/ld+json' in txt and 'LocalBusiness' in txt
    has_canonical = 'rel="canonical"' in txt or "rel='canonical'" in txt
    
    t_str = title.group(1).strip() if title else 'NO TITLE'
    h1_count = len(h1s)
    h1_str = re.sub(r'<[^>]+>', ' ', h1s[0]).strip() if h1s else 'NO H1'
    
    print(f"{f:<28} | {str(has_ga):<4} | {str(has_gsc):<4} | {str(has_schema):<6} | {str(has_canonical):<5} | {h1_count:<3} | {t_str[:40]}")
    if h1_count != 1:
        print(f"  WARNING: {f} has {h1_count} H1 tags! -> {h1s}")

print("=" * 80)
