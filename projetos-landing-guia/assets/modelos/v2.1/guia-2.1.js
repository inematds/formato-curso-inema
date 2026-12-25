/* Guia completo: uma parte aberta por vez + os quatro desenhos em que a pessoa mexe. */
(function(){
  var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
  var partes=$$('.parte'), links=$$('.trilha a'), nomes=links.map(function(a){return a.textContent.replace(/^\d\.\s*/,'')});
  document.documentElement.classList.add('js');

  /* ---- uma parte por vez ---- */
  function abre(n,rola){
    partes.forEach(function(p){
      var sim=+p.dataset.parte===n;
      if(sim) p.removeAttribute('hidden');
      else p.setAttribute('hidden','onbeforematch' in document.body?'until-found':'');   /* a busca do navegador ainda acha */
    });
    links.forEach(function(a){
      var k=+a.dataset.ir;
      if(k===n) a.setAttribute('aria-current','step'); else a.removeAttribute('aria-current');
      if(k===n) a.classList.add('visto');
    });
    if(rola){ $('.trilha').parentNode.querySelector('.ancora').scrollIntoView(); $('#p'+n+'h').focus({preventScroll:true}); }
  }
  var anc=document.createElement('div'); anc.className='ancora'; $('.trilha').parentNode.insertBefore(anc,$('.trilha'));
  partes.forEach(function(p,i){
    var d=document.createElement('div'); d.className='passa';
    var prox=i<3?'<a class="btn" href="#parte-'+(i+2)+'">Próximo nível: '+nomes[i+1]+'</a>':'<a class="btn" href="#comecar">Pegar o kit</a>';
    d.innerHTML=prox+(i?'<a class="btn ghost" href="#parte-'+i+'">Voltar: '+nomes[i-1]+'</a>':'');
    p.appendChild(d);
    p.addEventListener('beforematch',function(){abre(i+1)});
  });
  function daUrl(rola){
    var m=/^#parte-([1-4])$/.exec(location.hash);
    if(m){abre(+m[1],rola);return}
    var alvo=location.hash.length>1&&document.getElementById(location.hash.slice(1));
    if(alvo&&alvo.tagName==='DETAILS'){alvo.open=true;alvo.scrollIntoView()}
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[href^="#parte-"]'); if(!a) return;
    e.preventDefault();
    if(location.hash!==a.getAttribute('href')) history.pushState(null,'',a.getAttribute('href'));
    daUrl(true);
    if(a.classList.contains('ir')){ var f=$(a.getAttribute('href')+' .faca-cab'); if(f) f.scrollIntoView(); }   /* do passo direto ao Como fazer do nível */
  });
  addEventListener('popstate',function(){daUrl(true)});
  addEventListener('hashchange',function(){daUrl(true)});
  abre(1); daUrl(true);

  /* ---- ajudas ---- */
  function escolhe(lab,attr,fn){
    var bs=$$('[data-'+attr+']',lab);
    bs.forEach(function(b){b.addEventListener('click',function(){marca(bs,b);fn(b.dataset[attr])})});
    return function(v){marca(bs,bs.filter(function(b){return b.dataset[attr]===v})[0])};
  }
  function marca(bs,b){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)})}
  function lista(ul,xs){ul.innerHTML=xs.map(function(x){return '<li>'+x+'</li>'}).join('')}

  /* ---- 1: onde está ---- */
  (function(){
    var L=$('[data-lab=onde]'), v='cowork', fechada=false, ch=$('[data-conta]',L);
    var D={
      site:{pc:['O que você já baixou'],em:['As conversas','O que a IA fez e você não baixou'],m:'Sobra só o que você baixou.'},
      cowork:{pc:['Suas pastas'],em:['As conversas','A tarefa que estava rodando'],m:'As pastas ficam. As conversas e a tarefa vão junto com a conta.'},
      nuvem:{pc:['O que você já trouxe para o computador'],em:['As conversas','O trabalho que ainda está lá'],m:'O que não desceu para o seu computador fica do outro lado da porta.'},
      local:{pc:['Suas pastas','As conversas (no Claude Code, por 30 dias)'],em:['O acesso à IA'],m:'O trabalho fica com você. Falta só outra IA para continuar.'}};
    function pinta(){var d=D[v];lista($('[data-pc]',L),d.pc);lista($('[data-em]',L),d.em);
      L.classList.toggle('fechada',fechada);ch.setAttribute('aria-pressed',fechada);
      $('span',ch).textContent=fechada?'Conta fechada: toque para abrir':'Conta aberta: toque para fechar';
      $('[data-moral]',L).textContent=fechada?d.m:'Com a conta aberta, você nem percebe a diferença. Feche a conta ali em cima.';}
    escolhe(L,'onde',function(x){v=x;pinta()})(v);
    ch.addEventListener('click',function(){fechada=!fechada;pinta()}); pinta();
  })();

  /* ---- 2: o que o programa lê ---- */
  (function(){
    var L=$('[data-lab=programa]'), p='codex', kit=false, ch=$('[data-kit]',L);
    var N={claude:'Claude Code',codex:'Codex',agy:'Antigravity',open:'OpenCode'};
    function pinta(){
      var le=kit?(p==='claude'?['CLAUDE.md','AGENTS.md']:['AGENTS.md']):(p==='claude'||p==='open'?['CLAUDE.md']:[]);
      $('[data-arqs]',L).innerHTML=['CLAUDE.md','AGENTS.md'].map(function(a){
        var falta=!kit&&a==='AGENTS.md', lido=le.indexOf(a)>=0;
        return '<div class="arq'+(lido?' lido':'')+(falta?' sumiu':'')+'">'+a+'<span>'+(falta?'não existe':lido?'✓ lido':'não lido')+'</span></div>'}).join('');
      L.classList.toggle('corta',!le.length); ch.setAttribute('aria-pressed',kit);
      $('span',ch).textContent=kit?'Pasta preparada: toque para desfazer':'Pasta como nasceu: toque para preparar';
      $('[data-pn]',L).textContent=N[p];
      $('[data-fala]',L).textContent=le.length?'“Já li as regras do projeto. Pode pedir.”':'“Não achei instruções. O que é este projeto?”';
      $('[data-pq]',L).textContent=kit?(p==='claude'?'Ele abre o CLAUDE.md, que agora aponta para o AGENTS.md.':'Ele lê o AGENTS.md, que o kit criou com as suas instruções.')
        :p==='claude'?'O CLAUDE.md é o arquivo dele.':p==='open'?'Sem o AGENTS.md, ele aceita o CLAUDE.md.':p==='agy'?'Ele procura o AGENTS.md ou o GEMINI.md, e a pasta não tem.':'Ele procura o AGENTS.md, e a pasta não tem.';
    }
    escolhe(L,'p',function(x){p=x;pinta()})(p);
    ch.addEventListener('click',function(){kit=!kit;pinta()}); pinta();
  })();

  /* ---- 3: quem recebe ---- */
  (function(){
    var L=$('[data-lab=modelo]'), m='deepinfra';
    var D={
      claude:['Anthropic','sede nos Estados Unidos','Anthropic','é a mesma empresa',1,'Só se essa opção estiver ligada na sua conta.','Sim: 30 dias, ou 5 anos se você deixar usar para treinar.','Você perde o programa e o modelo juntos.'],
      deepseek:['DeepSeek','sede na China','DeepSeek','é a mesma empresa',1,'Sim.','Sim.','O modelo é aberto: outra empresa pode rodar.'],
      deepinfra:['DeepInfra','sede nos Estados Unidos','DeepSeek','não recebe o seu pedido',0,'Não.','Não.','Você troca por outra que rode o mesmo modelo, como a Fireworks.'],
      local:['Você','no seu computador','Quem publicou o modelo','não recebe o seu pedido',0,'Não. O pedido não sai da sua máquina.','Só no seu computador.','O modelo já está com você e continua funcionando.']};
    function pinta(){var d=D[m];
      ['roda','sede','criou','recebe'].forEach(function(k,i){$('[data-'+k+']',L).textContent=d[i]});
      $('.criou',L).classList.toggle('igual',!!d[4]);
      ['treina','guarda','fecha'].forEach(function(k,i){$('[data-'+k+']',L).textContent=d[5+i]});}
    escolhe(L,'m',function(x){m=x;pinta()})(m); pinta();
  })();

  /* ---- 4: o robô das 8h ---- */
  (function(){
    var L=$('[data-lab=robo]'), S={pc:true,a:true,b:true};
    function poe(k,cl,t){var li=$('[data-f='+k+']',L);li.className=cl;$('span',li).textContent=t}
    function pinta(){
      $$('[data-r]',L).forEach(function(b){b.setAttribute('aria-pressed',S[b.dataset.r])});
      var T={pc:['Computador ligado','Computador desligado'],a:['1ª IA disponível','1ª IA sem cota'],b:['2ª IA disponível','2ª IA sem cota']};
      $$('[data-r]',L).forEach(function(b){$('span',b).textContent=T[b.dataset.r][S[b.dataset.r]?0:1]});
      var ok=S.pc&&(S.a||S.b);
      poe('pc',S.pc?'sim':'nao',S.pc?'o robô acorda':'o robô não acorda');
      poe('a',!S.pc?'pula':S.a?'sim':'nao',!S.pc?'não foi chamada':S.a?'respondeu':'sem cota');
      poe('b',!S.pc||S.a?'pula':S.b?'sim':'nao',!S.pc||S.a?(S.pc?'não precisou':'não foi chamada'):S.b?'respondeu':'sem cota');
      poe('fim',ok?'sim':'nao',ok?'salvo na sua pasta':'não saiu');
      $('[data-moral]',L).textContent=!S.pc?'O robô mora no seu computador. Desligado, ele não trabalha.':S.a?'Tudo certo na primeira. Agora desligue a 1ª IA.':S.b?'A primeira falhou, e você nem precisou acordar.':'Nenhuma respondeu. O robô anota a falha, e você vê o motivo no registro.';
    }
    $$('[data-r]',L).forEach(function(b){b.addEventListener('click',function(){S[b.dataset.r]=!S[b.dataset.r];pinta()})}); pinta();
  })();

  /* ---- confira ---- */
  $$('.quiz').forEach(function(q){
    var bs=$$('[data-q]',q);
    bs.forEach(function(b){b.addEventListener('click',function(){
      bs.forEach(function(x){delete x.dataset.r});
      var t=b.dataset.q, ok=t.indexOf('ok|')===0;
      b.dataset.r=ok?'certo':'errado'; $('.dito',q).textContent=ok?t.slice(3):'Ainda não. '+t;
    })});
  });
})();
