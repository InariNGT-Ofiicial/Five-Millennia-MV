from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path(__file__).parent
link=(Path.cwd()/'outputs/河洛入淮/山河对读.html').as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True,args=['--mute-audio'])
 p=b.new_page(viewport=dict(width=1376,height=850))
 p.set_default_timeout(6500)
 errs=[]
 p.on('pageerror',lambda e:errs.append(str(e)))
 p.goto(link);p.wait_for_function('film.readyState>=1')
 print(p.evaluate('[film.duration,film.videoWidth,film.videoHeight,document.documentElement.scrollWidth]'))
 p.screenshot(path=out/'book.jpg',quality=85,full_page=True)
 for i,seek in enumerate([0,1.67,5.63,9.30]):
  p.locator('.cue').nth(i).click()
  p.wait_for_function(f'!film.paused&&!film.seeking&&film.currentTime>{seek}+.1&&film.currentTime<{seek}+.8')
  print(i,p.evaluate('film.currentTime'))
 p.locator('#toggle').click()
 p.wait_for_function('!film.paused&&!film.seeking&&film.readyState>=2&&film.currentTime>9.4')
 print('clean',p.evaluate('[decodeURI(film.currentSrc),film.currentTime]'))
 p.evaluate('film.pause()')
 for mode in ('jin','sui'):
  p.locator('[data-mode='+mode+']').click()
  print(p.evaluate('[film.paused,document.querySelector("img:not([hidden])").naturalWidth,decodeURI(full.href)]'))
  assert p.locator('#'+mode).is_visible()
  assert p.evaluate('film.paused')
  p.screenshot(path=out/(mode+'.jpg'),quality=82)
 p.locator('[data-mode=film]').click()
 p.locator('#toggle').click();p.wait_for_function('!film.seeking&&film.readyState>=2&&film.currentTime>9.4')
 print('pause',p.evaluate('[decodeURI(film.currentSrc),film.paused,film.currentTime]'))
 for width in (1112,955,830,390,360):
  p.set_viewport_size(dict(width=width,height=824));p.wait_for_timeout(100)
  print(width,p.evaluate('[document.documentElement.scrollWidth,film.clientWidth,film.clientHeight]'))
  assert p.evaluate('document.documentElement.scrollWidth')<=width
  if width==390:p.screenshot(path=out/'mobile.jpg',quality=82)
 print(errs)
 assert not errs
 b.close()
