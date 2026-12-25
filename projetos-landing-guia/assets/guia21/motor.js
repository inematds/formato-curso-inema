/* Formato 2.1: uma parte aberta por vez, desenho por casos e pergunta. Serve para qualquer número de partes. Textos em T. */
(function(){
  var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
  var partes=$$('.parte'), tri=$('.trilha'), links=tri?$$('a',tri):[];
  var nome=function(i){return links[i]?links[i].textContent.replace(/^\d+\.\s*/,''):''};
  document.documentElement.classList.add('js');
  var topo=tri||partes[0], anc=document.createElement('div');
  if(topo){ anc.className='ancora'; topo.parentNode.insertBefore(anc,topo); }
  function abre(n,rola){
    if(partes.length<2) return;
    partes.forEach(function(p,i){ if(i+1===n) p.removeAttribute('hidden'); else p.setAttribute('hidden','onbeforematch' in document.body?'until-found':''); });
    links.forEach(function(a,i){ if(i+1===n){a.setAttribute('aria-current','step');a.classList.add('visto')} else a.removeAttribute('aria-current'); });
    var at=links[n-1]; if(at) tri.scrollLeft=at.offsetLeft-tri.offsetLeft-(tri.clientWidth-at.offsetWidth)/2;   /* muitas partes no celular: a ativa fica à vista */
    if(rola){ anc.scrollIntoView(); var h=$('.p-tit',partes[n-1]); if(h){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})} }
  }
  partes.forEach(function(p,i){
    var d=document.createElement('div'); d.className='passa';
    function bt(h,t,c){var a=document.createElement('a');a.className=c;a.href=h;a.textContent=t;d.appendChild(a)}
    if(i<partes.length-1) bt('#parte-'+(i+2),T.proximo+nome(i+1),'btn'); else if($('#comecar')) bt('#comecar',T.pegar,'btn');
    if(i) bt('#parte-'+i,T.voltar+nome(i-1),'btn ghost');
    p.appendChild(d); p.addEventListener('beforematch',function(){abre(i+1)});
  });
  function daUrl(rola){ var m=/^#parte-(\d+)$/.exec(location.hash); if(m&&partes[m[1]-1]) abre(+m[1],rola); }
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[href^="#parte-"]'); if(!a||!$(a.getAttribute('href'))) return;
    e.preventDefault(); var h=a.getAttribute('href'); if(location.hash!==h) history.pushState(null,'',h);
    daUrl(true);
    if(partes.length<2) $(h).scrollIntoView();
    if(a.classList.contains('ir')){ var f=$(h+' .faca-cab'); if(f) f.scrollIntoView(); }
  });
  addEventListener('popstate',function(){daUrl(true)}); addEventListener('hashchange',function(){daUrl(true)});
  abre(1); daUrl(true);

  /* desenho: a escolha de cada grupo forma o caso ("a" ou "a+b") */
  $$('.lab').forEach(function(L){
    var gs=$$('[data-grupo]',L); if(!gs.length) return;
    function pinta(){ var k=gs.map(function(g){var b=$('[aria-pressed=true]',g);return b?b.dataset.ver:''}).join('+');
      $$('[data-caso]',L).forEach(function(c){ if(c.dataset.caso===k) c.removeAttribute('hidden'); else c.setAttribute('hidden','') }); }
    gs.forEach(function(g){ var bs=$$('[data-ver]',g);
      bs.forEach(function(b,i){ b.setAttribute('aria-pressed',i===0); b.addEventListener('click',function(){ bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)}); pinta(); }); }); });
    pinta();
  });

  $$('.quiz').forEach(function(q){ var bs=$$('[data-q]',q); bs.forEach(function(b){ b.addEventListener('click',function(){
    bs.forEach(function(x){delete x.dataset.r}); var t=b.dataset.q, ok=t.indexOf('ok|')===0;
    b.dataset.r=ok?'certo':'errado'; $('.dito',q).textContent=ok?t.slice(3):T.ainda+t; }) }) });
})();
