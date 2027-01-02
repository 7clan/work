"""Create self-contained bilingual preview of native module markup and assets."""
from pathlib import Path
from lxml import etree as ET
import base64,mimetypes
root=Path(__file__).resolve().parents[1]
assetroot=root/'fff_fitness_website/static/src'
prefix='/fff_fitness_website/static/src/'
page=ET.parse(str(root/'fff_fitness_website/views/website.xml')).xpath("//div[@id='wrap']")[0]
# t-translation is a native QWeb instruction, not a browser attribute.
page.attrib.pop('t-translation',None)
markup=ET.tostring(page,encoding='unicode',method='html')
css=(assetroot/'css/fff.css').read_text()
js=(assetroot/'js/language.js').read_text()+'\n'+(assetroot/'js/motion.js').read_text()
for f in sorted(assetroot.rglob('*')):
 if not f.is_file() or f.suffix not in ['.jpg','.png','.webp','.woff2','.ttf']:continue
 name=prefix+f.relative_to(assetroot).as_posix()
 mime=mimetypes.guess_type(f.name)[0] or 'application/octet-stream'
 uri='data:'+mime+';base64,'+base64.b64encode(f.read_bytes()).decode()
 markup=markup.replace(name,uri);css=css.replace(name,uri)
result='<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>FFF | Private in-home EMS for women</title><style>body{margin:0}'+css+'</style></head><body>'+markup+'<script>'+js+'</script></body></html>'
assert prefix not in result
(root/'preview.html').write_text(result)
print('Offline preview',len(result),'characters')
