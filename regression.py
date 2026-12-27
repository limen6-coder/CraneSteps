from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME'),args=['--no-sandbox','--disable-gpu']);t=b.new_page();t.set_default_timeout(1500);errors=[];t.on('pageerror',lambda e:errors.append(str(e)));t.goto('file://'+os.path.abspath('index.html'));ev=t.evaluate
 assert not errors,errors
 t.keyboard.type('shuangpinulpb');assert '完成' in t.inner_text('#experiment');t.click('#advance');t.keyboard.type('hac');t.click('#advance');t.keyboard.type('mc');t.click('#advance');t.locator('input').fill('2000');assert '2400' in t.inner_text('#daily');t.click('#advance');t.click('#advance');ev('finish(-1);show("prefs")')
 for i in range(6): t.locator('#themes button').nth(i).click()
 t.reload();assert ev('db.theme')==5;assert not errors,errors
 print('intro themes OK')
 for i in range(15):
  ev('start('+str(i)+')')
  for code in ev('run.list.map(q=>q.code)'):t.keyboard.type(code)
  assert ev('run.done&&run.acc===100'),i
 assert ev('catalog.音双.code+catalog.音拼.code')=='ULPB'
 assert ev('catalog.音昂.code+catalog.音爱.code')=='AHAI'
 print('15 lessons OK')
 import json
 import urllib.request
 official=json.load(open(os.environ['SHAPE'])) if 'SHAPE' in os.environ else json.load(urllib.request.urlopen('https://flypy.cc/if/ifdata.json',timeout=30))
 codes=ev('Object.values(catalog).filter(q=>q.id.startsWith("音"))')
 assert all(q['code'].lower()==official[q['c']]['2'] for q in codes if q['c'] in official)
 print('official',sum(q['c'] in official for q in codes),[(q['c'],q['code'],official[q['c']]['2']) for q in codes if q['c'] in official and q['code'].lower()!=official[q['c']]['2']])
 ev("start(0)");t.keyboard.type('zhclcmcdcpczcgcbc');assert ev('run.done&&run.acc===94')
 t.reload();ev("show('stats')");assert '94%' in t.inner_text('main') and ev('db.history.length')==16
 print('history OK')
 ev('show("review")');assert ev('due()')==['音好'];ev('revise(true)');t.keyboard.type('hc');assert ev('due().length')==0
 ev('db.skills.音好.due=Date.now()-1');assert ev('queue()[0]')=='音好'
 print('review OK')
 shapes=ev('Object.values(catalog).filter(q=>q.parts)')
 for q in shapes:
  a=official[q['c']]
  assert (q['code'].lower(),q['parts'][0],q['parts'][-1])==(a['1'],a['4'],a['5']),q
 for i in range(15,23):
  ev('start('+str(i)+')')
  for code in ev('run.list.map(q=>q.code)'):t.keyboard.type(code)
  assert ev('run.done&&run.acc===100'),i
 print('shapes OK',len(shapes))
 ev('show("map")');t.click('summary');t.locator('details button').first.click();assert ev('run.list.length>0')
 ev("start(15)");t.click('#demoBtn');t.wait_for_timeout(1250);t.click('#demoBtn');assert '首形' in t.inner_text('#parts');t.locator('.pieces button').last.click();assert '末形' in t.inner_text('#parts')
 ev('demo()');t.keyboard.type('h');assert ev('!demoTimer')
 for width in (1280,375):
  t.set_viewport_size({'width':width,'height':850})
  for page in ['intro','home','map','play','stats','review','prefs']:
   ev("show('"+page+"')")
   assert ev('document.documentElement.scrollWidth')<=width,(page,width)

 assert not errors,errors
 print('demo and layout OK')
 ev('start(0)');t.click('#keyH');ev('show("home")');t.click('#hero .primary');assert ev('run.k===1')
 t.click('#keyC');assert ev('run.pos')==1
 ev('show("prefs")');t.click('#help');ev('show("play")');assert t.locator('.hot').count()==0
 ev('slide(5)');t.get_by_text('了解音形').click();assert ev('run.j')==15
 assert not errors,errors
 print('resume, mouse, no hints, route OK')
