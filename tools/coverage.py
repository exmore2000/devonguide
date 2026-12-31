#!/usr/bin/env python3
"""How many entries mention each town, per guide. Thin towns need research."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
TOWNS = ['Salcombe','Kingsbridge','Totnes','Dartmouth','Torquay','Paignton','Brixham','Exeter','Exmouth','Sidmouth','Plymouth','Tavistock','Okehampton','Ilfracombe','Barnstaple','Bideford','Lynton','Woolacombe','Croyde','Newton Abbot','Teignmouth','Dawlish','Honiton','Tiverton','Seaton','Budleigh Salterton','Bovey Tracey','Ashburton','Buckfastleigh','Ivybridge','Crediton','Cullompton','Axminster','Holsworthy','Great Torrington','South Molton','Braunton','Appledore','Westward Ho']
GUIDES = {'stay': 'where-to-stay', 'attractions': 'attractions', 'eat-drink': 'eat-drink'}
text = {}
for k, g in GUIDES.items():
    s = (ROOT / g / 'index.html').read_text()
    text[k] = [re.sub('<[^>]+>', '', m).lower() for m in re.findall(r'<li><b>.*?</li>', s, re.S)]
print(f'{"town":20}' + ''.join(f'{k:>12}' for k in GUIDES))
for t in TOWNS:
    row = [sum(t.lower() in e for e in text[k]) for k in GUIDES]
    print(f'{t:20}' + ''.join(f'{n:>12}' for n in row) + ('   <- thin' if row[0] < 8 else ''))
