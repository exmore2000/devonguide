#!/usr/bin/env python3
"""Site checks. Run before every commit:  python3 tools/check_site.py
Exit code 1 means a real error. Warnings are things to look at."""
import re, sys, glob, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors, warns = [], []
def err(m): errors.append(m)
def warn(m): warns.append(m)

HOME = (ROOT / 'index.html').read_text()
GUIDES = ['where-to-stay', 'attractions', 'eat-drink', 'family']
PAGES = ['index.html'] + [f'{g}/index.html' for g in GUIDES]
# headings that the daily refresh or dated events manage: not style-checked
DATED = re.compile(r'20\d\d|Latest|Coming up|Dated|Pantomime|Festival|Queen|Concerts and|Food &amp; drink festivals', re.I)

# 1. tags balanced
for p in PAGES:
    s = (ROOT / p).read_text()
    for tag in ('ul', 'div', 'section', 'details'):
        o, c = len(re.findall(rf'<{tag}[\s>]', s)), s.count(f'</{tag}>')
        if o != c: err(f'{p}: <{tag}> opens {o} but closes {c}')

# 2. home copies match the guide pages
r = subprocess.run([sys.executable, str(ROOT / 'tools/sync_home.py'), '--check'], capture_output=True, text=True)
if r.returncode:
    err('home page is out of sync with a guide page. Run: python3 tools/sync_home.py\n  ' + r.stdout.strip().replace('\n', '\n  '))

# 3. headings: short, and "&" escaped
H = re.compile(r'<(?:div class="cat"[^>]*|h3 class="cat"[^>]*|h3 class="vh"|h4 class="subh"|h5 class="subh"|h2)>([^<]*)</(?:div|h3|h2|h4|h5)>')
for p in PAGES:
    for m in H.finditer((ROOT / p).read_text()):
        t = m.group(1)
        if DATED.search(t): continue
        if re.search(r'&(?!amp;|#|[a-z]+;)', t): err(f'{p}: raw & in heading "{t}" (use &amp;)')
        if re.search(r'\b(picks?|best|top \d+|favou?rites?|recommended)\b', t, re.I): warn(f'{p}: hand-picked wording in heading "{t}" (house rule: show all or nothing)')
        if len(t) > 48: warn(f'{p}: long heading ({len(t)}): {t}')

# 4. ids unique on home; every #link on home has a target
ids = re.findall(r'\sid="([^"]+)"', HOME)
dup = {i for i in ids if ids.count(i) > 1}
dup -= {'welcome'}  # none expected, kept for clarity
for d in sorted(dup): err(f'home: duplicate id "{d}"')
idset = set(ids)
DYNAMIC = {'home', 'pubs-directory'}  # created by script at load
for h in set(re.findall(r'href="#([A-Za-z0-9_-]+)"', HOME)):
    if h not in idset and h not in DYNAMIC: warn(f'home: link #{h} has no target id')

# 5. internal page links exist
for p in PAGES:
    for h in set(re.findall(r'href="(/[a-z0-9][^"#?]*)', (ROOT / p).read_text())):
        t = ROOT / h.strip('/')
        if not (t.is_dir() and (t / 'index.html').exists()) and not t.is_file():
            warn(f'{p}: link {h} does not exist')

# 6. one search box, one jump bar per section
if HOME.count('id="q"') != 1 or HOME.count('id="hq"') != 1: err('home: expected exactly one #q and one #hq search input')

# 7. entry rules for guide pages
for g in ('where-to-stay', 'attractions'):
    s = (ROOT / g / 'index.html').read_text()
    for m in re.finditer(r'<li><b>(.*?)</b>(?:<em.*?</em>)*<span>(.*?)</span>', s, re.S):
        name, desc = re.sub('<[^>]+>', '', m.group(1)), re.sub('<[^>]+>', '', m.group(2))
        if '£' in desc: warn(f'{g}: price in entry "{name}" (house rule: no prices)')

# 8. coverage report (info only): entries per guide
for g in ('where-to-stay', 'attractions', 'eat-drink'):
    s = (ROOT / g / 'index.html').read_text()
    print(f'{g}: {len(re.findall(r"<li><b>", s))} entries')

for w in warns: print('WARN ', w)
for e in errors: print('ERROR', e)
print(f'{len(errors)} errors, {len(warns)} warnings')
sys.exit(1 if errors else 0)
