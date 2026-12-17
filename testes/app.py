# instala o service worker, corta a internet e confere que abre, joga e guarda os pontos. Rodar na raiz: python3 testes/app.py
import subprocess,time,json,os
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8128'],stdout=-3,stderr=-3);time.sleep(1)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');x=b.new_context(viewport={'width':390,'height':760});g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
        g.goto('http://localhost:8128/');g.evaluate("navigator.serviceWorker.ready");g.wait_for_timeout(1500)
        c=x.new_cdp_session(g);print('instalável, erros:',c.send('Page.getInstallabilityErrors')['installabilityErrors'])
        n=g.evaluate("caches.open('chico').then(c=>c.keys()).then(k=>k.length)");lista=len(json.loads(open('sw.js').read().split(',A=')[1].split(';\n')[0]));assert n==lista==7+len(os.listdir('arte')),(n,lista)
        s.kill();s.wait();x.set_offline(True);g.reload();g.wait_for_timeout(900);assert g.locator('#b2').count()
        g.click('#b2');g.fill('#nome','Offline');g.click('#ok');g.wait_for_timeout(700);assert g.evaluate('__j.S.treino')==0;g.click('#pula');g.screenshot(path='/tmp/off.png')
        g.evaluate('__j.comeca(5);__j.G.pts=777;__j.S.venceu=1;__j.S.fim=.05');g.wait_for_timeout(500);g.click('#b2');g.wait_for_timeout(500);print(g.inner_text('#rs'));assert g.evaluate('__j.prog.pend[0].pontos')==777 and not er,er
        ok=[];x.set_offline(False);g.route('**/rest/v1/**',lambda r:(ok.append(r.request.post_data) if r.request.method=='POST' else 0,r.fulfill(status=201 if r.request.method=='POST' else 200,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'},content_type='application/json',body='[]')))
        g.click('#b1');g.wait_for_timeout(600);assert len(ok)==1 and g.evaluate('__j.prog.pend.length')==0;print('pontos foram depois:',ok)
finally:s.kill()
