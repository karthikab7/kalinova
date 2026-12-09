from playwright.sync_api import sync_playwright
import os,json
base=os.environ.get('SITE_BASE','http://127.0.0.1:8006/kalinova-site/')
with sync_playwright() as p:
 b=p.chromium.launch(headless=True)
 page=b.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(base);page.wait_for_function("document.querySelector('#demo-status').textContent.includes('Interactive demo ready')")
 assert page.locator('#metrics').inner_text().find('81.8%')>=0
 for line,count,rate in [('B',4,'66.7%'),('A',5,'100.0%'),('C',3,'66.7%')]:
  page.select_option('#line-filter',line)
  with page.expect_download() as d:page.click('#download-view')
  result=json.load(open(d.value.path()))
  assert result['totals']['records']==count and abs(result['totals']['pass_rate']-float(rate[:-1]))<.04
  assert len(result['records'])==count and result['data_kind']=='synthetic'
 page.select_option('#line-filter','ALL')
 # Preview assets are captured separately; checks do not mutate the site.
 page.locator('#audit-list a').first.click();assert page.locator('.source-details').evaluate('(e)=>e.open')
 assert page.locator('form').count()==0
 assert page.locator('#contact a[href*="linkedin.com/in/kab2421"]').count()>0
 for width in [320,390,768,1440]:
  page.set_viewport_size({'width':width,'height':900});page.goto(base)
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
  if width==390:
   page.locator('.nav-toggle').click();assert page.locator('.nav-toggle').get_attribute('aria-expanded')=='true'
   page.keyboard.press('Escape');assert page.locator('.nav-toggle').get_attribute('aria-expanded')=='false'
   page.screenshot(path='/tmp/kalinova-mobile.png')
 page.goto(base+'astronomy.html');assert page.locator('h1').count()==1
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 for img in page.locator('img').all():assert img.evaluate('(e)=>e.complete&&e.naturalWidth>0')
 page.goto(base);page.screenshot(path='/tmp/kalinova-desktop.png')
 nojs=b.new_context(java_script_enabled=False).new_page();nojs.goto(base)
 assert '81.8%' in nojs.locator('#metrics').inner_text()
 assert nojs.locator('#line-filter').is_disabled()
 assert not errors,errors
 b.close()
print('PASS: filters, downloaded counts/rates, provenance, source links, no-JS fallback, mobile widths, menu/Escape, images, enquiry link, no JS errors')
