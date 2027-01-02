from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu'])
 for w,h in [(390,844),(1440,900),(320,730),(768,1024)]:
  q=b.new_page(viewport=dict(width=w,height=h),reduced_motion='reduce')
  q.goto(Path('odoo/preview.html').resolve().as_uri())
  q.evaluate('document.fonts.ready')
  for lang in ['en','ar']:
   q.locator('.scene').first.click()
   q.evaluate('scrollTo(0,0);document.activeElement.blur()')
   q.screenshot(path=f'previews/{w}{lang}.jpg')
   for i in [1,2,0]:
    q.locator('.scene').nth(i).click()
    assert q.locator('.scene').nth(i).get_attribute('aria-pressed')=='true'
   for i in range(4):
    pin=q.locator('.pin').nth(i);pin.click();assert pin.get_attribute('aria-expanded')=='true';q.keyboard.press('Escape')
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   q.locator('.fo-language').click()
  print(w,'passed')
 b.close()
