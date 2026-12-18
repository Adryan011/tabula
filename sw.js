/* Tabula offline copy.
   Keeps Tabula's own files (the app, the resources and the font) on this device so they open without internet.
   It only downloads those files. It never sends data anywhere, and it never touches learner data, which the page keeps in its own storage.
   It leaves library/ (Tabula Kids) alone: that has its own service worker.
   Change CACHE on every release (the tests check it matches the newest version in CHANGELOG.md); old copies are then deleted. */
const CACHE='tabula-app-2.4.0';
const SLOW=4000; // ms to wait for the network before showing the saved copy of a page
const PDFS=['abc','chain','dtt','duration','frequency','interval','latency'];
const CORE=['./','index.html','manifest.json','icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png',
  'resources/','resources/index.html','resources/sheets.html','resources/ioa.html','resources/measurement.html','resources/definitions.html',
  'resources/quick-start.html','resources/glossary.html','resources/style.css','resources/site.js',
  ...PDFS.flatMap(p=>['resources/pdf/en/'+p+'.pdf','resources/pdf/es/'+p+'.pdf'])];
const FONT_HOSTS=['fonts.googleapis.com','fonts.gstatic.com'];

self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys()
  .then(ks=>Promise.all(ks.filter(k=>k.startsWith('tabula-app-')&&k!==CACHE).map(k=>caches.delete(k))))
  .then(()=>self.clients.claim()))});

const base=()=>new URL(self.registration.scope).pathname;
const store=(r,res)=>{if(res&&(res.ok||res.type==='opaque')){const c=res.clone();caches.open(CACHE).then(x=>x.put(r,c)).catch(()=>{})}return res};
const saved=r=>caches.match(r,{ignoreSearch:true,cacheName:CACHE});

// Pages: newest from the network, so fixes reach people at once. The saved copy is used offline, or when the network is too slow.
function networkFirst(e){
  const r=e.request,net=fetch(r).then(res=>store(r,res));
  e.waitUntil(net.catch(()=>{}));
  return new Promise(resolve=>{
    let done=false;const finish=res=>{if(!done&&res){done=true;clearTimeout(timer);resolve(res)}};
    const timer=setTimeout(()=>saved(r).then(finish),SLOW);
    net.then(finish,()=>saved(r).then(hit=>finish(hit||Response.error())));
  });
}
// Other files: the saved copy at once, refreshed in the background for next time.
function savedThenRefresh(e){
  const r=e.request;
  return saved(r).then(hit=>{const net=fetch(r).then(res=>store(r,res));if(hit){e.waitUntil(net.catch(()=>{}));return hit}return net}).catch(()=>Response.error());
}

self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(FONT_HOSTS.includes(u.hostname)){e.respondWith(saved(r).then(hit=>hit||fetch(r).then(res=>store(r,res))).catch(()=>Response.error()));return}
  if(u.origin!==location.origin||!u.pathname.startsWith(base()))return;
  if(u.pathname.startsWith(base()+'library/'))return; // Tabula Kids
  if(r.mode==='navigate'||/\.html$|\/$/.test(u.pathname)){e.respondWith(networkFirst(e));return}
  e.respondWith(savedThenRefresh(e));
});
