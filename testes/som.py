# grava cada música e confere volume e duração dos compassos. Rodar na raiz: python3 testes/som.py [pasta pra salvar wav]
import subprocess,time,sys,wave,base64
import numpy as np
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8129'],stdout=-3,stderr=-3);time.sleep(1)
JS="""async nome=>{const v=__j.MUS[nome].v||1,seg=nome=='npc'?6:16,c=new OfflineAudioContext(1,seg*22050,22050);__j.ac=c;__j.mus.g.gain.value=.34*v;let t=.05,n=0;while(t<seg-.3)t+=__j.bate(nome,n++,t);const b=(await c.startRendering()).getChannelData(0),i=new Int16Array(b.length);let pico=0;b.forEach((x,k)=>{pico=Math.max(pico,Math.abs(x));i[k]=Math.max(-1,Math.min(1,x))*32767});let o='';const u=new Uint8Array(i.buffer);for(let k=0;k<u.length;k+=8192)o+=String.fromCharCode(...u.subarray(k,k+8192));return[pico,btoa(o)]}"""
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://localhost:8129/');g.wait_for_timeout(400)
        for n in g.evaluate('Object.keys(__j.MUS)'):
            pico,d=g.evaluate(JS,n);a=np.frombuffer(base64.b64decode(d),'<i2').astype(float)/32767;rms=20*np.log10(np.sqrt((a**2).mean()));f=np.fft.rfft(a);q=np.fft.rfftfreq(len(a),1/22050);e=abs(f)**2;fx=[round(100*e[(q>=x)&(q<y)].sum()/e.sum()) for x,y in((0,150),(150,600),(600,2500),(2500,11025))]
            print(f'{n:5} pico {pico:.2f}  rms {rms:.1f} dB  graves/médios/agudos/chiado % {fx}');assert pico<.95 and -34<rms<-12,n
            if len(sys.argv)>1:
                w=wave.open(f'{sys.argv[1]}/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(22050);w.writeframes(base64.b64decode(d));w.close()
        # ao vivo: começa no primeiro toque, troca por fase, desliga e lembra
        g=b.new_page(viewport={'width':390,'height':760});g.on('pageerror',lambda e:er.append(str(e)));g.goto('http://localhost:8129/');g.wait_for_timeout(300);assert g.evaluate('!__j.ac')
        g.click('#m6');g.wait_for_timeout(400);v=lambda:g.evaluate('[__j.mus.nome,__j.mus.passo>0,+__j.mus.g.gain.value.toFixed(2)]');print('menu',v());assert v()[1] and v()[2]>.2
        g.click('#o5');g.wait_for_timeout(700);print('desligada',v());assert v()[2]<.02;g.reload();g.wait_for_timeout(300);g.click('#m6');assert 'Desligada' in g.inner_text('#o5');g.click('#o5');g.click('#b1')
        for i in range(6):g.evaluate(f'__j.comeca({i})');g.wait_for_timeout(250);assert v()[0]==f'f{i}',v()
        g.click('#pau');g.wait_for_timeout(500);print('pausa',v());assert v()[2]<.15;g.click('#b1');g.click('#som');g.wait_for_timeout(600);assert v()[2]<.02;assert not er,er;print('ok')
finally:s.kill()
