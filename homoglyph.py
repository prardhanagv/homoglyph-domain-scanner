# Cell 1 — imports & helpers
import socket
import itertools
from concurrent.futures import ThreadPoolExecutor, as_completed
from IPython.display import display, Markdown
import pandas as pd

# Simple homoglyph map (extend if you want)
HOMOGLYPHS = {
    'a': ['а','@','4'],   # note: first 'а' is Cyrillic a
    'o': ['0','ο'],       # Greek omicron 'ο'
    'e': ['3'],
    'i': ['1','|','l'],
    's': ['5','$'],
    'l': ['1','|'],
    'c': ['с'],           # Cyrillic es
    'd': ['cl'],
    'm': ['rn']
}

# small keyboard neighbor typos
NEIGHBOR_SWAP = [('q','w'),('w','e'),('e','r'),('r','t'),('t','y'),
                 ('a','s'),('s','d'),('d','f'),('f','g'),('g','h'),
                 ('z','x'),('x','c')]

def generate_homoglyph_variants(domain, max_variants=200):
    name, dot, tld = domain.partition('.')
    chars = list(name)
    variants = set()
    # replace each char with its homoglyphs one by one
    for i,ch in enumerate(chars):
        subs = HOMOGLYPHS.get(ch.lower(), [])
        for s in subs:
            new = chars.copy()
            new[i] = s
            variants.add(''.join(new) + ('.' + tld if tld else ''))
    # add doubled letters and neighbor swaps
    for i in range(len(chars)):
        new = chars.copy()
        new[i] = chars[i]*2
        variants.add(''.join(new)+('.'+tld if tld else ''))
    for a,b in NEIGHBOR_SWAP:
        for i,ch in enumerate(chars):
            if ch.lower() == a:
                new = chars.copy()
                new[i] = b
                variants.add(''.join(new)+('.'+tld if tld else ''))
    # keep size reasonable
    variants = list(variants)[:max_variants]
    return variants

def dns_resolve(domain):
    try:
        ip = socket.gethostbyname(domain)
        return domain, ip
    except Exception:
        return domain, None
# Cell 2 — run scanner (change target_domain below)
target_domain = "example.com"   # <-- replace with the domain you want to test
print("Generating variants for:", target_domain)
variants = generate_homoglyph_variants(target_domain, max_variants=300)
print("Variants generated:", len(variants))

results = []
with ThreadPoolExecutor(max_workers=30) as ex:
    futures = {ex.submit(dns_resolve, v): v for v in variants}
    for fut in as_completed(futures):
        dom, ip = fut.result()
        results.append((dom, ip))

df = pd.DataFrame(results, columns=['domain','resolved_ip'])
df_sorted = df.sort_values(by=['resolved_ip','domain'], na_position='last')
display(df_sorted.head(50))
# Cell 3 — save a CSV (optional)
csv_name = "typo_homoglyph_scan_results.csv"
df_sorted.to_csv(csv_name, index=False)
print("Saved results to", csv_name)
