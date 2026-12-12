from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
d=Path(sys.argv[1])
tmp=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True,args=['--mute-audio'])
 pg=b.new_page(viewport=dict(width=1440,height=960), device_scale_factor=1)
 pg.set_default_timeout(5000);issues=[];pg.on('pageerror',lambda err:issues.append(str(err)))
 pg.add_init_script("Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>{window.copied=text}},configurable:true});")
 pg.goto((d/'发布预览.html').as_uri());pg.screenshot(path=str(tmp/'desktop.jpg'),quality=86)
 for i in range(2):
  pg.locator(f'[data-i="{i}"]').click()
  for r,(w,h) in enumerate([(2560,1440),(1920,1440),(1440,1920)]):
   pg.locator(f'[data-r="{r}"]').click()
   pg.wait_for_function(f"document.querySelector('#cover').complete && document.querySelector('#cover').naturalWidth=={w} && document.querySelector('#cover').naturalHeight=={h} && document.querySelector('#cover').src===document.querySelector('#file').href")
   print(pg.locator('#file').get_attribute('href'))
 pg.locator('.jump-link').click()
 pg.wait_for_function("document.querySelector('#kai-image').naturalWidth===768")
 pg.locator('#kai-demo').scroll_into_view_if_needed()
 pg.screenshot(path=str(tmp/'test-d.jpg'),quality=88)
 frame=pg.locator('#kai-frame')
 for n in range(4827,4843):
  frame.fill(str(n))
  pg.locator('#kai-image').evaluate('(img)=>img.decode()')
  assert pg.locator('#kai-at').text_content().endswith(str(n))
  assert pg.locator('#kai-image').evaluate('(img)=>img.naturalWidth')==768
 assert pg.locator('#kai-next').is_disabled()
 for n in [4836,4832,4833]:
  pg.locator(f'[data-frame="{n}"]').click()
  assert frame.input_value()==str(n)
 for name,n in [('prev',4832),('next',4833)]:
  pg.locator('#kai-'+name).click()
  assert frame.input_value()==str(n)
 assert '02:41.10' in pg.locator('#kai-at').text_content()
 print('16 stills, jumps and step controls OK')
 pg.locator('details summary').click()
 txt=(d/'发布文案.txt').read_text('utf-8-sig')
 for key in ['title','intro','pin','tags','short','original','named','alternate','how','story']:
  pg.locator(f'[data-copy="{key}"]').click()
  s=pg.locator('#'+key).text_content();assert s in txt and pg.evaluate('window.copied')==s,key
 pg.set_viewport_size(dict(width=390,height=844)); pg.locator('[data-i="0"]').click();pg.locator('[data-r="0"]').click();pg.evaluate('window.scrollTo(0,0)'); pg.screenshot(path=str(tmp/'mobile.jpg'),quality=90)
 print('Copy strings checked: 10; mobile width',pg.evaluate('document.documentElement.scrollWidth'),issues)
 assert pg.evaluate('document.documentElement.scrollWidth')<=390 and not issues
 pg.locator('#kai-demo').evaluate("e=>e.scrollIntoView({block:'center'})")
 pg.locator('#toast').evaluate("e=>e.textContent=''")
 pg.screenshot(path=str(tmp/'test-m.jpg'),quality=90)
 b.close()

