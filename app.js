// Web-App: offline spielen, neue Versionen übernehmen, Hinweis zum Installieren
(()=>{
  const alsApp=matchMedia('(display-mode: standalone),(display-mode: fullscreen)').matches||navigator.standalone===true;
  const ipad=/iPad|iPhone/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1;
  if(ipad&&!alsApp){const p=document.createElement('p');p.textContent='Als App: unten oder oben auf „Teilen“ tippen, dann „Zum Home-Bildschirm“.';p.style.cssText='color:#fff1de;margin:0 auto 14px;max-width:none;text-align:center;font-size:17px;padding:0 20px';document.querySelector('#start .b').before(p)}
  navigator.storage?.persist?.().catch(()=>{});
  if(!('serviceWorker'in navigator))return;
  const hatte=!!navigator.serviceWorker.controller;let neu=false;
  const spielt=()=>window.LL&&LL.laeuft;
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(hatte&&neu&&!spielt())location.reload()});
  const bereit=w=>{neu=true;if(spielt())LL.toast('Eine neue Version ist geladen. Sie startet beim nächsten Öffnen.','goal');else w.postMessage('jetzt')};
  navigator.serviceWorker.register('sw.js').then(r=>{
    if(r.waiting&&navigator.serviceWorker.controller)bereit(r.waiting);
    r.addEventListener('updatefound',()=>{const w=r.installing;w?.addEventListener('statechange',()=>{if(w.state==='installed'&&navigator.serviceWorker.controller)bereit(w)})});
    setInterval(()=>r.update().catch(()=>{}),36e5);
    document.addEventListener('visibilitychange',()=>{if(!document.hidden)r.update().catch(()=>{})});
  }).catch(()=>{});
})();
