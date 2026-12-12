from playwright.sync_api import sync_playwright
from pathlib import Path
import os
out=Path(os.environ['MV_OUTPUT'])
tmp=Path(__file__).parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True,args=['--mute-audio'])
 p=b.new_page(viewport=dict(width=1440,height=900))
 p.set_default_timeout(20000)
 errors=[]
 p.on('pageerror',lambda ex:errors.append(str(ex)))
 p.goto((out/'分章试映.html').as_uri(),wait_until='domcontentloaded')
 p.wait_for_function('video.readyState >= 1')
 assert p.locator("nav button").count()==44
 print(p.evaluate('[video.duration,video.videoWidth,video.videoHeight,document.body.scrollWidth]'))
 p.screenshot(path=str(tmp/'avenue/render/watchpage.jpg'),quality=87)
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
 p.screenshot(path=str(tmp/'avenue/render/watchpage2.jpg'),quality=87)
 p.get_by_role('button',name='一笔乾坤',exact=False).click()
 p.wait_for_function('video.currentTime>=272.8 && video.readyState>=2 && !video.paused && !video.seeking')
 p.get_by_role('button',name='人物与典籍',exact=True).click()
 p.wait_for_function('video.currentTime>=272.8 && video.readyState>=2 && !video.paused && !video.seeking && !decodeURI(video.src).includes("无歌词")')
 print('resume',p.evaluate('video.currentTime'))
 p.evaluate('video.pause()')
 print("all",p.locator("#list tr").count())
 assert p.locator("#list tr").count()==34
 for opt,num in [('画中',29),('延读',5),('全部条目',34)]:
  p.select_option('#where',label=opt)
  assert p.locator("#list tr:visible").count()==num
  print(opt,num)
 p.get_by_role('button',name='无歌词版',exact=True).click()
 p.wait_for_function('video.readyState>=2 && !video.seeking && decodeURI(video.src).includes("无歌词")')
 p.locator('#list tr',has_text='常衔西山之木石').locator('button').click()
 p.wait_for_function('video.currentTime>=12.41 && video.currentTime<14.72 && video.readyState>=2 && !video.seeking && !video.paused && !decodeURI(video.src).includes("无歌词")')
 p.evaluate('video.pause()')
 print('jingwei',p.evaluate('video.currentTime'))
 p.locator('#books').scroll_into_view_if_needed()
 p.screenshot(path=str(tmp/'avenue/render/shelf.jpg'),quality=85)
 assert p.locator('#roll article').count()==47
 assert p.locator('#roll article svg,.dates').count()==0
 assert p.locator('#holds button').count()==17
 for name,t in [('飞白题名',2.53),('天门',76.90),('悬印',77.55),('落印',78.46),('汉初八王印',98.67),('盛世大唐',140.78),('花开',161.11),('清风',244.5),('鸿鹄',246.92),('追骑',171.68),('迎风',172.88),('落叶',222.43),('崤函',54.33)]:
  p.locator('#holds button',has_text=name).click()
  p.wait_for_function(f'video.paused && Math.abs(video.currentTime-{t})<.08 && video.readyState>=2 && !video.seeking')
  print('stopped',name,p.evaluate('video.currentTime'))
 p.locator('#list tr',has_text='前途似海').locator('button').click()
 p.wait_for_function('video.currentTime>=246.33 && video.currentTime<247.97 && !video.seeking && video.readyState>=2')
 p.evaluate('video.pause()')
 print('梁启超',p.evaluate('video.currentTime'))
 p.fill('#seekname','卢绾')
 assert p.locator('#roll article:visible').count()==1
 p.fill('#seekname','')
 assert not p.locator('#roll .dates, #roll i, #roll svg').count()
 assert p.locator('#roll article a[href^="https"]').count()==47
 assert p.evaluate("people.every(h=>h.end>h.start && h.end<video.duration)")
 p.locator('#people').scroll_into_view_if_needed()
 p.screenshot(path=str(tmp/'avenue/render/roll.jpg'),quality=88)
 p.select_option('#period',label='明清')
 print('late',p.locator('#roll article:visible').count())
 p.select_option('#period',label='历代')
 p.fill('#seekname','姜太公')
 assert p.locator('#roll article:visible').count()==1
 p.locator('#roll article:visible button').click(modifiers=['Shift'])
 p.wait_for_function('video.currentTime>40.72 && video.currentTime<41.12 && !video.seeking && video.paused && video.readyState>=2')
 p.screenshot(path=str(tmp/'avenue/render/held.jpg'),quality=87)
 print('hold',p.evaluate('video.currentTime'))
 p.fill('#seekname','岳飞')
 p.get_by_role('button',name='无歌词版',exact=True).click()
 p.wait_for_function('video.readyState>=2 && !video.seeking && decodeURI(video.src).includes("无歌词")')
 p.locator('#roll article:visible button').click()
 p.wait_for_function('video.currentTime>=193.63 && video.currentTime<196.27 && video.readyState>=2 && !video.seeking && !video.paused && !decodeURI(video.src).includes("无歌词")')
 p.evaluate('video.pause()')
 print('Yue',p.evaluate('video.currentTime'))
 p.fill('#seekname','')
 assert p.locator('#roll article:visible').count()==47
 p.set_viewport_size(dict(width=390,height=844))
 p.evaluate('window.scrollTo(0,document.getElementById("people").offsetTop-35)')
 print('mobile',p.evaluate('document.documentElement.scrollWidth'))
 p.screenshot(path=str(tmp/'avenue/render/rolly.jpg'),quality=83)
 assert p.evaluate('document.documentElement.scrollWidth<=390 && !notice.textContent')
 p.screenshot(path=str(tmp/'avenue/render/watchmobile.jpg'),quality=83)
 print('errors',errors)
 assert not errors
 p.set_viewport_size(dict(width=1600,height=900))
 p.goto((out/'后羿·九道金线.svg').as_uri())
 assert not p.locator('parsererror').count()
 p.evaluate("document.documentElement.pauseAnimations();document.documentElement.setCurrentTime(1.008);document.documentElement.style.background='#172635'")
 assert p.locator('path').count()==27
 print('solar',p.evaluate('[...document.querySelectorAll("path")].map(e=>Math.round(e.getTotalLength())).slice(0,9)'))
 p.screenshot(path=str(tmp/'avenue/render/solar.jpg'),quality=85)
 p.set_viewport_size(dict(width=1600,height=746))
 p.goto((out/'上下五千年·片名分笔稿.svg').as_uri())
 assert not p.locator('parsererror').count()
 p.evaluate("document.documentElement.style.background='#162734'")
 assert p.locator('path').count()==19
 print('brush',p.evaluate('[...document.querySelectorAll("g[id^=glyph]")].map(e=>[e.getBBox().width,e.getBBox().height])'))
 p.screenshot(path=str(tmp/'avenue/render/inktitle.jpg'),quality=87)
 p.goto((out/'无名骑将.svg').as_uri())
 assert not p.locator('parsererror, image').count()
 assert p.locator('path').count()>1000
 p.evaluate("document.documentElement.style.background='#815233'")
 p.screenshot(path=str(tmp/'avenue/render/rider.svg.jpg'),quality=90)
 b.close()