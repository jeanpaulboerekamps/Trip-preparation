/* Cache the app shell; API pages and saved datasets are separately in IndexedDB. */
const root=self.registration.scope;
const prefix="bv-app-shell-"+root+"-";
const CACHE=prefix+"2.1.0";
self.addEventListener("install",e=>e.waitUntil(caches.open(CACHE).then(c=>c.add(new Request(root,{cache:"reload"}))).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith(prefix)&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{if(e.request.mode!=="navigate"||!e.request.url.startsWith(root))return;e.respondWith((async()=>{try{const r=await fetch(e.request);if(r.ok){let c=await caches.open(CACHE);await c.put(root,r.clone())}return r}catch{let cached=await caches.match(root);return cached||new Response("Open de app eerst met internet.",{status:503,headers:{"Content-Type":"text/plain; charset=utf-8"}})}})())});
