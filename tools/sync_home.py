#!/usr/bin/env python3
"""Copy the full-guide pages into the home page so the two never drift.

SOURCE OF TRUTH: the standalone guide pages (where-to-stay/, attractions/,
eat-drink/, family/). Edit those. Then run:  python3 tools/sync_home.py
The home page (index.html) holds its own embedded copy of each section;
this script rewrites the list part of each copy from the guide page and
fixes the links so they work inside the single-page home app.

It keeps the home page's own heading, intro, "full guide" button and photos
(everything before the first list heading) and replaces everything after.
Use --check to report differences without writing (exit 1 if out of sync).
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = ROOT / 'index.html'

# (section id, guide folder, marker that starts the synced part)
SYNCS = [
    ('stay',       'where-to-stay', '<details class="acc" id="stay-trip"'),
    ('attractions','attractions',   '<div class="tfilt" id="att-filter"'),
    ('eat-drink',  'eat-drink',     '<span id="pubs-directory"></span>'),
    ('family',     'family',        '<div class="vpane" id="v-cpl"'),
]

LEGACY = {'attractions': ['<div class="cat" id="att-zoos"'], 'stay': ['<div class="cat"'], 'eat-drink': ['<h3 class="cat" id="pubs-directory"']}

# guide-page link -> home-page link (and the reverse is used by to_guide())
LINKS = {
    '/where-to-stay/': '#stay', '/attractions/': '#attractions', '/eat-drink/': '#eat-drink',
    '/museums/': '#museums', '/things-to-do/': '#things-to-do', '/holiday-parks/': '#holiday-parks',
    '/coast-path/': '#coast-path', '/getting-around/': '#getting-around', '/concerts-theatre/': '#concerts-theatre',
    '/south-devon/': '#south-devon', '/north-devon/': '#north-devon', '/torbay/': '#torbay',
    '/beaches/': '#beaches', '/markets/': '#markets', '/family/': '#family',
}

def to_home(t):
    t = t.replace('href="/#', 'href="#')
    for g, h in LINKS.items():
        t = t.replace(f'href="{g}"', f'href="{h}"')
    return t

def section(s, sid):
    a = s.index(f'<section id="{sid}"')
    e = s.index('</section>', a)
    return a, e

def main(check):
    home = HOME.read_text()
    bad = 0
    for sid, folder, marker in SYNCS:
        guide = (ROOT / folder / 'index.html').read_text()
        ga, ge = section(guide, sid)
        gsec = guide[ga:ge]
        gi = gsec.index(marker)
        ha, he = section(home, sid)
        hsec = home[ha:he]
        hi = hsec.find(marker)
        if hi < 0:  # home copy still has an older layout: start at its first list heading
            for old in LEGACY.get(sid, []):
                hi = hsec.find(old)
                if hi >= 0:
                    break
            if hi < 0:
                raise SystemExit(f'{sid}: cannot find where to start in the home page')
        new = hsec[:hi] + to_home(gsec[gi:])
        if new != hsec:
            bad += 1
            print(f'{sid}: home copy differs from {folder}/ ({hsec.count("<li")} -> {new.count("<li")} entries)')
            home = home[:ha] + new + home[he:]
        else:
            print(f'{sid}: in sync')
    if check:
        sys.exit(1 if bad else 0)
    if bad:
        HOME.write_text(home)
        print('home page updated; now run tools/check_site.py')

if __name__ == '__main__':
    main('--check' in sys.argv)
