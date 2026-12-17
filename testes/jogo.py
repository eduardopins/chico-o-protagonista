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
LE="()=>{const S=__j.S,G=__j.G,p=S&&S.p;return{m:G.m,f:G.fase,p:p&&{v:p.p,a:p.alvo,z:p.z,i:p.inv,g:S.guia,ok:!p.fora&&!p.morta&&p.x<=0},mina:S&&S.mina?S.mina.t:null,fim:S?S.fim:0}}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((390,760),(360,600)):
        x=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,service_workers='block');g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route('**/rest/v1/**',rota);g.goto('http://localhost:8124/');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/m{w}.png')
        d=x.new_cdp_session(g);T=lambda t:d.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':w/2,'y':h/2}] if t=='touchStart' else []})
        foto=lambda n:(g.wait_for_timeout(180),g.screenshot(path=f'/tmp/s{w}_{n}.png'))
        MED="()=>{const S=__j.S,p=S&&S.p;return p?{v:p.p,a:p.alvo,z:p.z,ok:!p.fora&&!p.morta&&p.x<=0,n:S.treino}:null}"
        def peca(ate):
            while not g.evaluate(MED)['ok']:g.wait_for_timeout(30)
            T('touchStart')
            while True:
                q=g.evaluate(MED)
                if not q['ok'] or ate and q['v']>=q['a']-q['z']*.3:break
            T('touchEnd')
        # rank cheio, nome com html não vira html
        g.tap('#m3');g.wait_for_timeout(300);assert g.locator('#rank li').count()>=4 and 'npc_<b>hacker' in g.inner_text('#rank');foto('rank');g.tap('#b1')
        g.tap('#m2');assert g.locator('.fase:not([disabled])').count()==0;foto('fases0');g.tap('#b1');g.tap('#m1');foto('ajuda');g.tap('#b1')
        # primeira vez: nome, depois treino
        g.tap('#b2');g.tap('#ok');assert 'Bota um nome' in g.inner_text('#rs');foto('nome');assert g.evaluate("['Pins','npc_lenon','NPC Léo','Goulart','gustavo','Gustavo Goul','Chico','npc_goulart','npc_','Chicória','Zé do Pé'].map(__j.apelido)")==['npc_pins','npc_lenon','npc_léo','Goulart','gustavo','Gustavo Goul','Chico','npc_goulart','npc_47','npc_chicória','npc_zé_do_pé'];g.fill('#nome','Pins');assert 'npc_pins' in g.inner_text('#vira');foto('nome2');g.fill('#nome',' Chico ');assert 'Protagonista detectado' in g.inner_text('#vira');g.tap('#ok');g.wait_for_timeout(600)
        assert g.evaluate('__j.S.treino')==0;foto('t0')
        T('touchStart');g.wait_for_timeout(2600);assert 'AGORA' in g.inner_text('#dica'),'trava no verde';foto('t0b');T('touchEnd');g.wait_for_timeout(900);assert g.evaluate('__j.S.treino')==1
        peca(False);g.wait_for_timeout(1300);assert g.evaluate('__j.S.treino')==1 and 'Tenta de novo' in g.inner_text('#dica');foto('t1')
        peca(True);g.wait_for_timeout(900);assert g.evaluate('__j.S.treino')==2
        peca(True);g.wait_for_timeout(900);assert g.evaluate('__j.S.treino')==2 and 'Não era' in g.inner_text('#dica')
        peca(False);g.wait_for_timeout(1300);assert g.evaluate('__j.S.treino')==3;foto('t3');g.tap('#moe');g.wait_for_timeout(1000);foto('tf');assert g.evaluate('__j.G.m')=='fimtreino'
        g.tap('#b1');assert g.evaluate('[__j.G.m,__j.G.fase,__j.G.pts,__j.G.mortas,__j.prog.mortas]')==['intro',0,0,0,0]
        g.tap('#b1')
        # perder de propósito depois de pontuar: pontos da tentativa não ficam
        g.evaluate('__j.G.pts=500;__j.S.vidas=0;__j.S.fim=-.1');g.wait_for_timeout(400);assert g.evaluate('__j.G.m')=='falha';g.tap('#b1');assert g.evaluate('__j.G.pts')==0,'farm'
        baixo=False;vistos=set()
        while True:
            s=g.evaluate(LE);q=s['p']
            if s['m'] in('intro','falha'):
                if baixo:T('touchEnd');baixo=False
                g.wait_for_timeout(100);g.tap('#b1')
            elif s['m']=='fim':break
            elif s['m']=='duelo':
                if s['mina'] is not None and 'd' not in vistos:vistos.add('d');foto('g5')
                if s['mina'] is None or s['mina']>=2.15:T('touchStart');T('touchEnd')
                g.wait_for_timeout(120)
            elif q and q['ok'] and not s['fim']:
                if q['g'] and (s['f'],'g') not in vistos:vistos.add((s['f'],'g'));foto(f"g{s['f']}")
                c=q['a']-q['z']*.3
                if q['i']:
                    if q['v']>=c:T('touchStart');T('touchEnd')
                elif not baixo and q['v']<c:T('touchStart');baixo=True
                elif baixo and q['v']>=c:T('touchEnd');baixo=False
        cai[0]=True;g.tap('#b1');g.tap('#b2');g.wait_for_timeout(400);assert 'Sem conexão' in g.inner_text('#rs') and g.evaluate('__j.prog.pend.length')==1;g.tap('#b3');g.wait_for_timeout(400)
        print(w,h,g.inner_text('#tela').replace('\n',' | '),er);assert 'Chico tá em' in g.inner_text('#rs') and not er
        foto('fim');g.tap('#b1');assert g.evaluate('[__j.G.m,__j.prog.ponto,__j.prog.chegou]')==['menu',None,5]
        g.tap('#m2');assert g.locator('.fase:not([disabled])').count()==6;foto('fases');g.locator('.fase').nth(3).tap();g.wait_for_timeout(300);assert g.evaluate('__j.G.avulso');g.tap('#b1');g.wait_for_timeout(300)
        n=len(envios);g.evaluate('__j.S.fim=.05');g.wait_for_timeout(400);assert g.evaluate('__j.G.m')=='concluida' and len(envios)==n;foto('conc');g.tap('#b2');g.tap('#b1')
        g.tap('#m4');foto('cq');g.tap('#b1');g.tap('#m6');foto('op');g.tap('#o1');g.tap('#b1')
        # progresso volta depois de fechar
        g.evaluate('__j.G.avulso=false;__j.G.pts=1234;__j.intro(2)');g.reload();g.wait_for_timeout(700);foto('menu');assert 'Continuar' in g.inner_text('#tela');g.tap('#b1');g.wait_for_timeout(500);assert g.evaluate('[__j.G.m,__j.G.fase,__j.G.pts]')==['intro',2,1234]
        g.tap('#b1');g.wait_for_timeout(500);g.tap('#pau');foto('pausa');g.tap('#b4');assert 'Três corações' in g.inner_text('#tela');g.tap('#b1');assert 'Pausa' in g.inner_text('#tela');r0=g.evaluate('__j.S.t');g.wait_for_timeout(300);assert r0==g.evaluate('__j.S.t');g.tap('#b3');assert g.evaluate('__j.G.m')=='jogo' and g.evaluate('__j.S.t')>r0-.2
        g.tap('#pau');g.tap('#b2');assert g.evaluate('__j.G.m')=='menu' and not er,er
        ultimo=g.evaluate("(e=>[e.scrollHeight,e.clientHeight])(document.getElementById('tela'))");print('rola',ultimo);g.screenshot(path=f'/tmp/r{w}.png');x.close()
    print('envios',envios);assert len(envios)==2
