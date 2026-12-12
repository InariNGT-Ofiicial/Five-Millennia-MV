from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path(__file__).parent
url=(Path.cwd()/'outputs/运河风雷/运河·双版试映.html').as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:/Program Files/Google/Chrome/Application/chrome.exe',headless=True,args=['--mute-audio'])
 try:
  tab=b.new_page(viewport={'width':1280,'height':810})
  errors=[]
  tab.on("pageerror",lambda e:errors.append(str(e)))
  tab.goto(url)
  tab.wait_for_function("va.readyState>1&&vb.readyState>1",timeout=5500)
  tab.screenshot(path=str(out/'screen.jpg'),quality=86)
  tab.click('#view')
  tab.wait_for_function("vb.currentTime>.22",timeout=4200)
  tab.keyboard.press('a')
  tab.wait_for_timeout(240)
  def report():
   return tab.evaluate("()=>[view.dataset.cut,va.currentTime,vb.currentTime,va.muted,vb.muted,vb.paused,document.documentElement.scrollWidth,innerWidth,document.body.scrollHeight,innerHeight]")
  print(report())
  assert report()[0]=='A' and abs(report()[1]-report()[2])<.15
  tab.keyboard.press('b');tab.click('[data-t="4.38"]')
  tab.wait_for_function("vb.currentTime>4.92")
  tab.keyboard.press('Space')
  print(report()); assert report()[0]=='B' and report()[5]
  prev=report()[2]
  tab.keyboard.press('ArrowRight')
  tab.wait_for_timeout(160)
  print(report());assert report()[2]>prev and report()[2]-prev<.05
  tab.click('#repeat');tab.click('[data-t="11.20"]')
  tab.wait_for_function('vb.currentTime>12.2')
  tab.wait_for_function('vb.currentTime<1.6',timeout=4000)
  print('Loop',report())
  tab.set_viewport_size({'width':390,'height':844})
  tab.keyboard.press('Space');tab.keyboard.press('a')
  print(report());assert report()[6]<=report()[7]
  tab.screenshot(path=str(out/'small.jpg'),quality=86)
  print('Errors:',errors);assert not errors
 finally:b.close()
