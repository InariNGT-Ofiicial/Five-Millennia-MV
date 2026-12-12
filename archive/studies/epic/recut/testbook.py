from playwright.sync_api import sync_playwright
from pathlib import Path
out=Path.cwd()/'outputs/上下五千年·重剪'
tmp=Path(__file__).parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True,args=['--mute-audio'])
 p=b.new_page(viewport=dict(width=1440,height=900))
 p.set_default_timeout(20000)
 errors=[]
 p.on('pageerror',lambda ex:errors.append(str(ex)))
 p.goto((out/'分章试映.html').as_uri(),wait_until='domcontentloaded')
 p.wait_for_function('video.readyState >= 1')
 assert p.locator("nav button").count()==31
 print(p.evaluate('[video.duration,video.videoWidth,video.videoHeight,document.body.scrollWidth]'))
 p.screenshot(path=str(tmp/'watchpage.jpg'),quality=87)
 p.get_by_role('button',name='俯冲朱雀街',exact=False).click()
 p.wait_for_function('video.currentTime>=166.14 && video.readyState>=2 && !video.paused && !video.seeking')
 print('city',p.evaluate('video.currentTime'))
 p.get_by_role('button',name='河洛穿云',exact=False).click()
 p.wait_for_function('video.currentTime>=127.38 && video.readyState>=2 && !video.paused && !video.seeking')
 print('chapter1',p.evaluate('video.currentTime'))
 p.evaluate('video.pause();video.currentTime=129.37')
 p.wait_for_function('video.readyState>=2 && !video.seeking')
 p.get_by_role('button',name='无歌词版',exact=True).click()
 p.wait_for_function('video.readyState>=2 && !video.seeking && video.paused && Math.abs(video.currentTime-129.37)<.09 && decodeURI(video.src).includes("无歌词")')
 p.screenshot(path=str(tmp/'watchpage2.jpg'),quality=87)
 p.get_by_role('button',name='一笔乾坤',exact=False).click()
 p.wait_for_function('video.currentTime>=272.8 && video.readyState>=2 && !video.paused && !video.seeking')
 p.get_by_role('button',name='歌词版',exact=True).click()
 p.wait_for_function('video.currentTime>=272.8 && video.readyState>=2 && !video.paused && !video.seeking && !decodeURI(video.src).includes("无歌词")')
 print('resume',p.evaluate('video.currentTime'))
 p.evaluate('video.pause()')
 p.set_viewport_size(dict(width=390,height=844))
 assert p.evaluate('document.documentElement.scrollWidth<=390 && !notice.textContent')
 p.screenshot(path=str(tmp/'watchmobile.jpg'),quality=83)
 print('errors',errors)
 assert not errors
 b.close()
