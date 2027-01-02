from pathlib import Path
import ast
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]/'fff_fitness_website'
manifest=ast.literal_eval((root/'__manifest__.py').read_text())
assert manifest['depends']==['website'] and manifest['installable']
for p in root.rglob('*.py'): ast.parse(p.read_text())
for p in manifest['data']: assert (root/p).is_file(); ET.parse(root/p)
for a in manifest['assets']['web.assets_frontend']: assert (root.parent/a).is_file()
doc=ET.parse(root/'views/website.xml')
page=doc.find(".//div[@id='wrap']")
assert page is not None and page.get('lang')=='en' and page.get('dir')=='ltr' and page.find(".//button[@data-fff-language]") is not None
ids={e.get('id') for e in page.iter() if e.get('id')}
for id in ['about','service','journey','packages','trainers','contact']: assert id in ids
for a in page.iter('a'):
    h=a.get('href','')
    assert h.startswith('#') and h[1:] in ids, h
for img in page.iter('img'):
    p=img.get('src').lstrip('/')
    assert (root.parent/p).is_file(), p
assert page.find(".//div[@class='fo-intro']").get('hidden')=='hidden'
assert page.find(".//button[@data-fff-skip-intro]") is not None
assert page.find(".//button[@data-fff-replay-intro]") is not None
assert any(a.endswith('/motion.js') for a in manifest['assets']['web.assets_frontend'])
assert not list(page.iter('form'))
assert '/checkout' not in (root/'controllers/main.py').read_text()
print('PASS: manifest, XML, Python, assets, English default, bilingual switch, anchor targets, informational scope')
