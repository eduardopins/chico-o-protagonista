// Guarda o jogo no aparelho pra abrir sem internet. Arquivo novo em arte/ entra na lista abaixo.
const C='chico',A=["./", "bangers.woff2", "comic-neue.woff2", "pixelify.woff2", "icone.png", "icone-512.png", "manifest.webmanifest", "arte/avatar.webp", "arte/boa.webp", "arte/capa.webp", "arte/chefe.webp", "arte/ctrl1.webp", "arte/ctrl2.webp", "arte/f1.webp", "arte/f2.webp", "arte/f3.webp", "arte/f4.webp", "arte/f5.webp", "arte/f6.webp", "arte/fabrica.webp", "arte/faltou.webp", "arte/fim.webp", "arte/guria.webp", "arte/i0.webp", "arte/i1.webp", "arte/i2.webp", "arte/i3.webp", "arte/i4.webp", "arte/i5.webp", "arte/i6.webp", "arte/i7.webp", "arte/i8.webp", "arte/lixa1.webp", "arte/lixa2.webp", "arte/mec.webp", "arte/moedas.webp", "arte/peca47.webp", "arte/poder.webp", "arte/puf.webp", "arte/rh.webp", "arte/rua.webp", "arte/velho.webp"];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(A.map(u=>new Request(u,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET'||new URL(r.url).origin!=location.origin)return;
 const rede=fetch(r).then(x=>{if(x.ok){const k=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r.mode=='navigate'?'./':r,k)))}return x});
 // página: sempre a mais nova, guardada só se cair a rede. Arte: a guardada na hora, e atualiza por trás
 if(r.mode=='navigate')e.respondWith(rede.catch(()=>caches.match('./')));
 else{e.waitUntil(rede.catch(()=>{}));e.respondWith(caches.match(r).then(h=>h||rede))}});
