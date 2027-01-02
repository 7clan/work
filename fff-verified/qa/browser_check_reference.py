from pathlib import Path
from playwright.sync_api import sync_playwright
import json,time
root=Path(__file__).resolve().parent
url=(root/'odoo/preview.html').resolve().as_uri()
results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'],env={'PATH':'/usr/bin:/bin','LD_LIBRARY_PATH':'/tmp','HOME':'/home/agent'})
 for width,height in [(320,844),(390,844),(768,1024),(1440,1000)]:
  page=b.new_page(viewport={'width':width,'height':height},device_scale_factor=1,reduced_motion='no-preference')
  errors=[];outside=[]
  page.on('pageerror',lambda e: errors.append(str(e)))
  page.on('request',lambda r:outside.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto(url,wait_until='load')
  intro=page.locator('.fo-intro');skip=page.locator('.fo-intro-skip')
  assert intro.is_visible()
  assert page.locator('.fo-header').evaluate('(e)=>e.inert')
  assert skip.evaluate('(e)=>e===document.activeElement')
  assert page.locator('.fo-intro-mark').evaluate('(e)=>getComputedStyle(e).animationName')=='fo-brand-reveal'
  page.wait_for_timeout(1180)
  if width in (390,1440):
   page.screenshot(path=str(root/'previews'/f'intro_{width}.png'))
  if width==320:
   page.keyboard.press('Escape')
  elif width==390:
   skip.click()
  else:
   # Timed intro closes automatically.
   pass
  intro.wait_for(state='hidden', timeout=5000)
  assert page.locator('.fo-header').evaluate('(e)=>!e.inert')
  assert page.evaluate('document.documentElement.style.overflow!== "hidden"')
  page.wait_for_timeout(1350)
  assert page.locator('.fo-hero-image img').evaluate('(e)=>getComputedStyle(e).animationName')=='fo-photo-drift'
  assert page.locator('.fo-hero-copy h1').evaluate('(e)=>getComputedStyle(e).opacity')=='1'
  initial=page.locator('h1').inner_text()
  assert 'Your home.' in initial
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  # Verify movement from below viewport and completed journey progression.
  target=page.locator('.fo-package').first
  assert 'fo-motion-pending' in target.get_attribute('class')
  target.scroll_into_view_if_needed()
  page.wait_for_function("!document.querySelector('.fo-package').classList.contains('fo-motion-pending')")
  assert 'fo-motion-shown' in target.get_attribute('class')
  page.wait_for_timeout(1050)
  assert target.evaluate('(e)=>getComputedStyle(e).opacity')=='1'
  assert float(page.locator('.fff-odoo').evaluate("(e)=>e.style.getPropertyValue('--fo-scroll')"))>0
  # Check full-page navigation and the Arabic switch independently of motion.
  page.evaluate('window.scrollTo(0,0)')
  page.locator('.fo-language').click()
  assert page.locator('html').get_attribute('dir')=='rtl'
  assert page.locator('h1').inner_text()!=initial
  assert page.evaluate("getComputedStyle(document.querySelector('.fo-benefits')).backgroundColor")=='rgb(217, 142, 161)'
  page.locator('.fo-language').click()
  assert page.locator('html').get_attribute('dir')=='ltr'
  assert page.locator('h1').inner_text()==initial
  if width==390:
   page.locator('.fo-replay').click()
   assert intro.is_visible()
   assert page.evaluate('scrollY')==0
   skip.click()
   intro.wait_for(state='hidden',timeout=4000)
  page.emulate_media(reduced_motion='reduce')
  page.wait_for_timeout(100)
  assert not page.locator('.fo-replay').is_visible()
  assert not intro.is_visible()
  assert page.locator('.fo-hero-image img').evaluate('(e)=>getComputedStyle(e).animationName')=='none'
  page.goto(url,wait_until='load')
  assert not intro.is_visible()
  assert not page.locator('.fo-header').evaluate('(e)=>e.inert')
  assert page.locator('.fo-replay').is_hidden()
  page.evaluate("""async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await Promise.all([...document.images].map(i=>i.decode()));await document.fonts.ready;}""")
  for lang in ['en','ar']:
   if lang=='ar': page.locator('.fo-language').click()
   assert page.locator('.fff-odoo').get_attribute('lang')==lang
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert page.evaluate("""(lang)=>Array.from(document.querySelectorAll('[data-fff-en]')).every(e=>e.firstChild.nodeValue===e.getAttribute('data-fff-'+lang))""",lang)
   assert page.evaluate("Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)")
   assert page.evaluate("Array.from(document.querySelectorAll('a[href^=\"#\"]')).every(a=>document.getElementById(a.getAttribute('href').slice(1)))")
   assert page.locator('form').count()==0
   page.evaluate('window.scrollTo(0,0);document.activeElement.blur()')
   page.mouse.move(0,0)
   if width in (390,1440):
    suffix='Mobile' if width==390 else 'Desktop'
    page.screenshot(path=str(root/'previews'/f'{lang}_{suffix}_full.png'),full_page=True,animations='disabled')
    page.screenshot(path=str(root/'previews'/f'{lang}_{suffix}_hero.png'),animations='disabled')
  assert not errors and not outside,(errors,outside)
  results.append({'width':width,'intro':'escape' if width==320 else ('skip/replay' if width==390 else 'automatic'),'hero_motion':True,'scroll_reveal':True,'reduced_motion':True,'language_switch':True,'no_external_requests':True,'no_js_errors':True})
  print('PASS',width,'intro/hero/scroll/reduced motion/bilingual/no network',flush=True)
  page.close()
 # Hash link does not block navigation with intro.
 page=b.new_page(reduced_motion='no-preference')
 page.goto(url+'#packages')
 assert page.locator('.fo-intro').is_hidden()
 page.close()
 b.close()
(root/'previews/test-results.json').write_text(json.dumps(results,indent=2))
