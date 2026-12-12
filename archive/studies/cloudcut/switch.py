from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path(__file__).parent
link=(Path.cwd()/'outputs/河洛穿云/穿云·三版对照.html').as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True,args=['--mute-audio'])
 p=b.new_page(viewport=dict(width=1400,height=880))
 p.set_default_timeout(10000);errs=[]
 p.on('pageerror',lambda e:errs.append(str(e)))
 p.goto(link);p.wait_for_function('[vd,vc,vb].every(v=>v.readyState>=2)')
 print(p.evaluate('[vd,vc,vb].map(v=>[v.duration,v.videoWidth,v.videoHeight,v.muted])'))
 p.screenshot(path=out/'compare.jpg',quality=82)
 p.locator('[data-t="5.64"]').click()
 p.wait_for_function('vd.currentTime>6.23&&!vd.paused')
 p.keyboard.press('Space')
 p.wait_for_function('[vd,vc,vb].every(v=>v.paused&&!v.seeking)')
 print('stopped',p.evaluate('[vd,vc,vb].map(v=>v.currentTime)'))
 for key in 'BCD':
  p.keyboard.press(key.lower())
  p.wait_for_function('[vd,vc,vb].every(v=>!v.seeking)')
  result=p.evaluate('[view.dataset.cut,...[vb,vc,vd].map(v=>getComputedStyle(v).opacity)]')
  print(result)
  assert result[0]==key and result[1+'BCD'.index(key)]=='1' and result[1:].count('1')==1
 initial=p.evaluate('Math.floor(vd.currentTime*30+.001)')
 p.keyboard.press('ArrowRight')
 p.wait_for_function('[vd,vc,vb].every(v=>v.paused&&!v.seeking)')
 assert p.evaluate('Math.floor(vd.currentTime*30+.001)')==initial+1
 p.keyboard.press('ArrowLeft');p.wait_for_function('[vd,vc,vb].every(v=>v.paused&&!v.seeking)')
 assert p.evaluate('Math.floor(vd.currentTime*30+.001)')==initial
 p.locator('#repeat').click()
 p.locator('[data-t="10.82"]').click()
 p.wait_for_function('vd.currentTime<2.2&&vd.currentTime>.02&&!vd.paused')
 print('loop',p.evaluate('[vd,vc,vb].map(v=>v.currentTime)'))
 p.keyboard.press('Space');p.locator('#repeat').click()
 p.locator('[data-t="3.90"]').click()
 for m in 'CBD':
  p.locator('[data-v='+m+']').click()
  p.wait_for_timeout(270)
  print('switch',p.evaluate('[view.dataset.cut,vd.currentTime,vc.currentTime,vb.currentTime]'))
 p.wait_for_function('vd.currentTime>6.71');p.keyboard.press('Space')
 p.wait_for_function('[vd,vc,vb].every(v=>!v.seeking)')
 for width in (985,799,720,390,360):
  p.set_viewport_size(dict(width=width,height=760))
  print(width,p.evaluate('[document.documentElement.scrollWidth,vd.clientWidth,vd.clientHeight]'))
  if width==390:p.screenshot(path=out/'mobile.jpg',quality=85)
  assert p.evaluate('document.documentElement.scrollWidth')<=width
 print(errs)
 assert not errs
 b.close()
