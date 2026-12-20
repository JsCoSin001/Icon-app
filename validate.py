import json, re, pathlib, xml.etree.ElementTree as ET
p=pathlib.Path(__file__).parent
m=json.loads((p/'manifest.json').read_text()); names=set()
for i in m['icons']:
 n=i['name']; assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',n) and n not in names; names.add(n)
 for v in ('outline','solid'):
  assert i[v]==f'{v}/{n}.svg'; r=ET.parse(p/i[v]).getroot(); assert r.tag.endswith('}svg') and r.get('viewBox')=='0 0 24 24'; assert not any(e.tag.split('}')[-1] in ('script','image','foreignObject') for e in r.iter())
  assert 'currentColor' in (p/i[v]).read_text()
for v in ('outline','solid'): assert {f.stem for f in (p/v).glob('*.svg')}==names
print(f'OK: {len(names)} pairs, {2*len(names)} SVGs (structural checks only)')
