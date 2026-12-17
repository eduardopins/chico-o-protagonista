# joga tudo com toque de verdade, com o rank simulado. Rodar na raiz: python3 testes/jogo.py
import json,http.server,threading,functools
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='.');H.log_message=lambda*a:None
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('localhost',8124),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
banco=[{'nome':'<b>Hacker','pontos':9000,'mortas':0},{'nome':'Léo','pontos':8000,'mortas':1},{'nome':'Pins','pontos':7000,'mortas':2},{'nome':'Andriel','pontos':20000,'mortas':3}];cai=[True];envios=[]
def rota(r):
    q=r.request;h={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if q.method=='OPTIONS':return r.fulfill(status=204,headers=h)
    if q.method=='POST':
        if cai[0]:cai[0]=False;return r.fulfill(status=500,headers=h,body='{}')
        d=json.loads(q.post_data);envios.append(d);banco.append(d);return r.fulfill(status=201,headers=h)
    r.fulfill(status=200,headers=h,content_type='application/json',body=json.dumps(sorted(banco,key=lambda x:-x['pontos'])))
LE="()=>{const S=__j.S,G=__j.G,p=S&&S.p;return{m:G.m,f:G.fase,p:p&&{v:p.p,a:p.alvo,z:p.z,i:p.inv,ok:!p.fora&&!p.morta&&p.x<=0},mina:S&&S.mina?S.mina.t:null,fim:S?S.fim:0}}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((390,760),(360,600)):
        x=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True);g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/rest/v1/**',rota);g.goto('http://localhost:8124/');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/m{w}.png')
        d=x.new_cdp_session(g);T=lambda t:d.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':w/2,'y':h/2}] if t=='touchStart' else []})
        assert g.locator('#rank li').count()==3 and '<b>Hacker' in g.inner_text('#rank')
        g.tap('#b1');assert g.evaluate('__j.G.m')=='menu','sem nome não joga'
        g.fill('#nome',' Chico ');g.tap('#b1');g.tap('#b1')
        # perder de propósito depois de pontuar: pontos da tentativa não ficam
        g.evaluate('__j.G.pts=500;__j.S.vidas=0;__j.S.fim=-.1');g.wait_for_timeout(400);assert g.evaluate('__j.G.m')=='falha';g.tap('#b1');assert g.evaluate('__j.G.pts')==0,'farm'
        baixo=False
        while True:
            s=g.evaluate(LE);q=s['p']
            if s['m'] in('intro','falha'):
                if baixo:T('touchEnd');baixo=False
                g.wait_for_timeout(100);g.tap('#b1')
            elif s['m']=='fim':break
            elif s['m']=='duelo':
                if s['mina'] is None or s['mina']>=2.15:T('touchStart');T('touchEnd')
                g.wait_for_timeout(120)
            elif q and q['ok'] and not s['fim']:
                c=q['a']-q['z']*.3
                if q['i']:
                    if q['v']>=c:T('touchStart');T('touchEnd')
                elif not baixo and q['v']<c:T('touchStart');baixo=True
                elif baixo and q['v']>=c:T('touchEnd');baixo=False
        cai[0]=True;g.tap('#b1');g.tap('#b2');g.wait_for_timeout(400);assert 'não respondeu' in g.inner_text('#rs');g.tap('#b3');g.wait_for_timeout(400)
        print(w,h,g.inner_text('#tela').replace('\n',' | '),er);assert 'Chico tá em' in g.inner_text('#rs') and not er
        ultimo=g.evaluate("(e=>[e.scrollHeight,e.clientHeight])(document.getElementById('tela'))");print('rola',ultimo);g.screenshot(path=f'/tmp/r{w}.png');x.close()
    print('envios',envios);assert len(envios)==2
    g=b.new_page(viewport={'width':1200,'height':630});g.goto('http://localhost:8124/');g.wait_for_timeout(600)
    if not __import__('os').path.exists('capa.jpg'):
        g.evaluate("""()=>{document.body.innerHTML='<div style="position:relative;width:1200px;height:630px;background:#fff;overflow:hidden"><img id=i style="position:absolute;right:20px;top:0;height:630px"><div style="position:absolute;left:60px;top:130px;font:150px/1 Bangers;color:#111318">CHICO</div><div style="position:absolute;left:64px;top:285px;font:74px/1 Bangers;color:#e0151c">O PROTAGONISTA</div><div style="position:absolute;left:64px;top:390px;width:560px;font:700 34px/1.3 Comic Neue;color:#111318">Ele jura que não é NPC. Prova que tu lixa melhor que ele.</div></div>'}""")
        k=b.new_page(viewport={'width':560,'height':903});k.goto('http://localhost:8124/');k.wait_for_timeout(600);k.evaluate("__j.intro(0)");k.wait_for_timeout(200);k.evaluate("document.getElementById('tela').hidden=true");k.wait_for_timeout(200);k.locator('#cv').screenshot(path='/tmp/c.png')
        import base64;g.evaluate("s=>{document.getElementById('i').src=s}",'data:image/png;base64,'+base64.b64encode(open('/tmp/c.png','rb').read()).decode());g.wait_for_timeout(300);g.screenshot(path='capa.jpg',type='jpeg',quality=85)
