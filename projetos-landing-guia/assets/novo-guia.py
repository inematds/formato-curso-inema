#!/usr/bin/env python3
"""novo-guia.py — guia novo com o layout INTEIRO do modelo (Nei, 12/12/2026). Formato 2.1 por padrão desde 25/12/2026.

Por que existe: em 12/12 o Codex leu 26 linhas do padrão, copiou só o CSS do modelo e inventou o corpo de 5 guias.
Aqui o CSS, o topo, o rodapé, o tema, o botão Copiar e o motor de animação vêm sempre do modelo
(~/projetos/confere-link/guia); quem escreve preenche só o conteúdo, num arquivo à parte.

  novo-guia.py <repo>            cria ~/projetos/output/<repo>-guia/corpo.pt.html com todas as peças do modelo;
                                 cada texto a escrever vem como {{TROCAR: exemplo do modelo}}
  novo-guia.py <repo> --monta    corpo.<lang>.html -> guia/index.html (e guia/en/, guia/es/ se já houver corpo)
  novo-guia.py <repo> --idiomas  traduz o corpo PT para EN e ES pelo inema-traduz (só o trecho que mudou) e monta os 3
  novo-guia.py <repo> --guarda   corrigiu corpo.en/es à mão: guarda a correção e monta (senão o próximo --idiomas a perde)
  novo-guia.py <repo> --partes N quantas partes o assunto tem (1 ou mais; padrão 3). Dá para acrescentar ou tirar depois
  novo-guia.py <repo> --v2.0     cria no formato anterior (só quando o Nei pedir)
  --forcar                       refaz o corpo, ou sobrescreve um guia que foi mexido à mão depois da montagem

Formato 2.1 (references/padrao-guia-v2.1.md): o "formato" do <!--meta--> liga o estilo e o motor de assets/guia21. Corpo antigo, sem
esse campo, continua 2.0. Desenho para mexer sem programar: <div class="ops" data-grupo> com botões data-ver="x" e um
<div data-caso="x"> por resultado (dois grupos: data-caso="x+y").
Atalhos no corpo: @@KIT@@ @@REPO@@ @@README@@ @@PLAYBOOK@@ @@OK@@ (ícone ✓) @@SUB@@ (''|en/|es/) @@SOPT@@ (aviso "em português").
Estilo só das suas animações: <style> no fim do corpo. Cada animação: <div class="scan" data-cena="N"> com N batidas;
o elemento com data-at="k" ganha .on a partir da batida k (.cur só na k). data-ms muda a duração da batida (700 ms).
Quantidade de perfis, passos, partes e questões: a do projeto, nunca a do modelo.
Depois: pronto-para-revisar.py <repo> até PRONTO, prints ao lado do modelo, revisor.
"""
import concurrent.futures as cf
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

P = Path.home() / "projetos"
MODELO = P / "confere-link/guia/index.html"
TRADUZ = P / "wifi/scripts/inema-traduz"
UI = {
    "pt": dict(temaClaro="Tema claro", temaEscuro="Tema escuro", copiado="Copiado", avisoCopiado="Pedido copiado.",
               selecione="Selecione o texto e copie", pausar="Pausar", repetir="Repetir"),
    "en": dict(temaClaro="Light theme", temaEscuro="Dark theme", copiado="Copied", avisoCopiado="Prompt copied.",
               selecione="Select the text and copy", pausar="Pause", repetir="Replay"),
    "es": dict(temaClaro="Tema claro", temaEscuro="Tema oscuro", copiado="Copiado", avisoCopiado="Instrucción copiada.",
               selecione="Selecciona el texto y copia", pausar="Pausar", repetir="Repetir"),
}
FIXO = {"pt": ("Seções", "Idioma", "Rodapé", ""), "en": ("Sections", "Language", "Footer", " (in Portuguese)"),
        "es": ("Secciones", "Idioma", "Pie de página", " (en portugués)")}
OK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
      'stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>')
CSS_EXTRA = '''
  /* cenas (novo-guia.py): base comum; o desenho de cada cena vem do <style> do corpo */
  .scan [data-at]{opacity:.16;transition:opacity .3s,transform .3s,background .3s,border-color .3s}
  .scan [data-at].on{opacity:1}
  .scan .ctl>span{min-width:0}.scan .ctl button{flex:none;min-height:32px}
  .q-img{margin:0;border-radius:14px;overflow:hidden;border:1px solid var(--line)}
  .q-img img{display:block;width:100%;height:100%;object-fit:cover}
  /* mapa "O que gasta IA" (#custos, D40): no celular cada etapa vira um bloco, para a variável aparecer sem arrastar */
  #custos .tres-c{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:26px 0}
  #custos code{overflow-wrap:anywhere}#custos table{width:100%;border-collapse:collapse}
  @media(max-width:820px){#custos .tres-c{grid-template-columns:1fr}}
  @media(max-width:540px){#custos table{min-width:0;display:block}#custos tbody,#custos thead{display:block}#custos tr:first-child{display:none}
    #custos tr{display:block;padding:12px 14px;border-bottom:1px solid var(--line)}#custos td{display:block;padding:1px 0;border:0}#custos td:first-child{font-family:Sora;font-weight:800}}
  .cta .btn{text-align:center}.tresv span{color:var(--mut)}.fonte{font-size:.93rem}
'''
JS_CENAS = '''/* Um loop rAF só, parado fora da tela; movimento reduzido = estado final parado. */
(function(){
  var reduz=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches, FIM=3500;
  var cenas=[].slice.call(document.querySelectorAll('[data-cena]')).map(function(el){
    var n=+el.getAttribute('data-cena'),passo=+(el.getAttribute('data-ms')||700),btn=el.querySelector('[data-btn]');
    var s={el:el,passo:passo,total:n*passo+FIM,t:0,vis:false,play:!reduz,btn:btn,its:[].slice.call(el.querySelectorAll('[data-at]'))};
    btn.onclick=function(){if(s.t>=s.total-1){s.t=0;s.play=true}else s.play=!s.play;btn.textContent=s.play?T.pausar:T.repetir;kick()};
    if(reduz){s.t=s.total-1;btn.textContent=T.repetir}
    desenha(s);return s});
  function desenha(s){var k=Math.floor(s.t/s.passo);s.its.forEach(function(e){var a=+e.getAttribute('data-at');e.classList.toggle('on',k>=a);e.classList.toggle('cur',k===a)})}
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){cenas.forEach(function(s){if(s.el===e.target)s.vis=e.isIntersecting})});kick()},{threshold:.2}):null;
  cenas.forEach(function(s){if(io)io.observe(s.el);else s.vis=true});
  var rodando=false,ult=0;
  function kick(){if(!rodando&&cenas.some(function(s){return s.vis&&s.play})){rodando=true;ult=performance.now();requestAnimationFrame(loop)}}
  function loop(now){var dt=Math.min(64,now-ult),algum=false;ult=now;cenas.forEach(function(s){if(!s.vis||!s.play)return;algum=true;s.t+=dt;if(s.t>=s.total){if(reduz){s.t=s.total-1;s.play=false;s.btn.textContent=T.repetir}else s.t=0}desenha(s)});if(algum)requestAnimationFrame(loop);else rodando=false}
  kick();
})();
'''
# D40 (Nei, 22/12/2026): mapa do que gasta IA. Mostra a variável que escolhe o modelo, nunca o modelo.
# D43 (Nei, 24/12/2026): a seção se chama "Quanto custa" e abre com a resposta de preço.
CUSTOS = '''<!-- Projeto sem IA e sem API: troque o id por quanto-custa, tire a tabela e os cartões de IA e de API, e deixe antes da seção o comentário SEM-IA: motivo -->
<section id="custos"><div class="wrap">
<p class="kicker">Quanto custa</p>
<h2>O que é grátis e o que gasta IA</h2>
<p class="sub">{{TROCAR: o que é grátis, o que a pessoa paga ou precisa já ter (assinatura, servidor, peça) e se há cobrança por uso. Preço em número só com fonte e data}}</p>
<div class="tres-c">
<div class="bloco"><h3>🧠 IA por assinatura</h3><p class="mut">{{TROCAR: o que a IA faz aqui. Gasta a cota, o limite de uso que já vem no seu plano.}}</p></div>
<div class="bloco"><h3>⚙️ Programa na sua máquina</h3><p class="mut">{{TROCAR: o que roda no computador, sem gastar cota}}</p></div>
<div class="bloco"><h3>🔌 API de serviço</h3><p class="mut">{{TROCAR: quais serviços são chamados, para quê, e se são grátis ou pagos}}</p></div>
</div>
<table class="tabela">
<tr><th>Etapa</th><th>Quem faz</th><th>O que gasta</th><th>Onde se troca o modelo</th></tr>
<tr><td>{{TROCAR: uma linha por etapa real, levantada no código}}</td><td>{{TROCAR: 🧠 Codex}}</td><td>{{TROCAR: cota da assinatura}}</td><td><code>{{TROCAR: a variável, ex.: INEMA_CODEX_EXECUTOR; nunca o nome do modelo}}</code></td></tr>
<tr><td>{{TROCAR: outra etapa}}</td><td>{{TROCAR: ⚙️ Programa}}</td><td>{{TROCAR: nada}}</td><td>{{TROCAR: não usa modelo}}</td></tr>
</table>
<p class="sub">{{TROCAR: em que arquivo fica cada variável citada}}</p>
</div></section>
'''
# D41 (Nei, 23/12/2026): a lista completa do que a pessoa recebe, no guia e nos READMEs.
KIT = '''<!-- Projeto só de leitura, sem kit: apague esta seção e deixe só o comentário SEM-KIT: motivo -->
<section id="kit"><div class="wrap">
<p class="kicker">O que vem no kit</p>
<h2>Tudo o que você recebe, em uma lista</h2>
<p class="sub">Este kit serve para {{TROCAR: o propósito, o ganho em "você"}}. Para isso, você recebe tudo o que está na lista abaixo. {{TROCAR: é grátis? onde fica? quem usa as peças?}}</p>
<div class="duas">
<div class="bloco"><h3>{{TROCAR: Um programa que faz N coisas}}</h3><ul class="lista sim">
<li><div><strong>{{TROCAR: nome da peça que existe no repo}}</strong><span>{{TROCAR: para que serve, em uma linha}}</span></div></li>
<li><div><strong>{{TROCAR: outra peça}}</strong><span>{{TROCAR: para que serve}}</span></div></li>
</ul></div>
<div class="bloco"><h3>E o que vem junto</h3><ul class="lista sim">
<li><div><strong>{{TROCAR: playbook, ficha, exemplo, testes: só o que existe}}</strong><span>{{TROCAR: para que serve}}</span></div></li>
</ul></div>
</div>
</div></section>
'''
ENG21 = Path(__file__).resolve().parent / "guia21"
UI21 = {"pt": dict(proximo="Próximo: ", voltar="Voltar: ", pegar="Pegar o kit", ainda="Ainda não. "),
        "en": dict(proximo="Next: ", voltar="Back: ", pegar="Get the kit", ainda="Not quite. "),
        "es": dict(proximo="Siguiente: ", voltar="Volver: ", pegar="Conseguir el kit", ainda="Todavía no. ")}
PULAR = {"pt": "Pular para o conteúdo", "en": "Skip to content", "es": "Saltar al contenido"}


def parte21(i):
    return f'''<article class="parte" id="parte-{i}" aria-labelledby="p{i}h">
<div class="p-topo"><div>
<h3 class="p-tit" id="p{i}h">{{{{TROCAR: a pergunta desta parte}}}}</h3>
<p class="resposta">{{{{TROCAR: a resposta em 2 ou 3 frases, com <b>o ponto principal</b>}}}}</p>
</div><figure><img alt="{{{{TROCAR: o que a imagem mostra}}}}" height="505" loading="lazy" src="assets/parte-{i}.jpg" width="900"></figure></div>
<!-- Não ajuda a entender? Tire o desenho e deixe: SEM-DESENHO: motivo -->
<div class="lab">
<h4>{{{{TROCAR: Mude X e veja o que acontece com Y}}}}</h4>
<div class="ops" data-grupo role="group" aria-label="{{{{TROCAR: o que se escolhe}}}}"><button type="button" data-ver="a">{{{{TROCAR: opção 1}}}}</button><button type="button" data-ver="b">{{{{TROCAR: opção 2}}}}</button></div>
<div aria-live="polite">
<div class="cx" data-caso="a"><h5>{{{{TROCAR: o que acontece na opção 1}}}}</h5><p>{{{{TROCAR: por quê}}}}</p></div>
<div class="cx" data-caso="b"><h5>{{{{TROCAR: o que acontece na opção 2}}}}</h5><p>{{{{TROCAR: por quê}}}}</p></div>
</div>
</div>
<!-- Parte só para entender, sem nada a fazer? Tire o Como fazer e deixe: SEM-FAZER: motivo -->
<div class="faca-cab"><p class="kicker">Como fazer</p>
<h4 class="faca-t">{{{{TROCAR: o resultado que a pessoa consegue aqui}}}}</h4></div>
<ol class="faz">
<li><div><h5>Você pede à IA</h5><p>{{{{TROCAR: “o pedido pronto”}}}}</p></div><div><h5>Aparece</h5><p>{{{{TROCAR: a mensagem ou o arquivo real}}}}</p></div><div><h5>Se der errado</h5><p>{{{{TROCAR: o sinal e o que fazer}}}}</p></div></li>
</ol>
<!-- Não há o que conferir? Tire a pergunta e deixe: SEM-PERGUNTA: motivo -->
<div class="quiz"><h4>Confira se ficou claro</h4>
<p>{{{{TROCAR: uma situação com uma pessoa e uma dúvida}}}}</p>
<div class="ops"><button type="button" data-q="ok|{{{{TROCAR: Certo. Por quê}}}}">{{{{TROCAR: a resposta certa}}}}</button><button type="button" data-q="{{{{TROCAR: por que não é esta}}}}">{{{{TROCAR: uma errada}}}}</button><button type="button" data-q="{{{{TROCAR: por que não é esta}}}}">{{{{TROCAR: outra errada}}}}</button></div>
<p class="dito" aria-live="polite"></p></div>
<!-- Nada além do que está à vista? Tire o Mais fundo e deixe: SEM-FUNDO: motivo -->
<div class="fundo"><h4>Mais fundo</h4>
<details><summary>{{{{TROCAR: a pergunta de quem quer saber mais}}}}</summary><p>{{{{TROCAR: a resposta}}}}</p></details>
</div>
<p class="analogia"><b>Como no dia a dia:</b> {{{{TROCAR: a comparação}}}}</p>
<p class="guarde"><span>Guarde isto</span> {{{{TROCAR: uma frase}}}}</p>
</article>'''


def para_21(txt, n):
    """Troca as peças do corpo 2.0 que mudam no 2.1. n = quantas partes o assunto tem."""
    def troca(sid, novo):
        nonlocal txt
        txt, k = re.subn(rf'<section id="{sid}".*?</section>', lambda _: novo, txt, flags=re.S)
        if k != 1:
            sai(f"o modelo mudou: não achei a seção #{sid}")
    portas = "\n".join(f'<a class="mp" href="#parte-{i}"><img alt="{{{{TROCAR: o que a imagem mostra}}}}" height="507" loading="lazy" src="assets/quem-{i}.jpg" width="760"><span class="mp-n">{i} · {{{{TROCAR: nome da parte}}}}</span><b>{{{{TROCAR: “a frase que a pessoa diria”}}}}</b><span class="mp-d">{{{{TROCAR: a situação dela em uma linha}}}}</span></a>' for i in range(1, n + 1))
    if n > 1:   # com uma parte só, ficam os cartões "É para você se…" do 2.0
        troca("quem", f'''<section id="quem"><div class="wrap">
<p class="kicker">Por onde começar</p>
<h2>{{{{TROCAR: Escolha a frase que é a sua cara}}}}</h2>
<p class="sub">{{{{TROCAR: quantas partes são e se dá para começar por qualquer uma}}}}</p>
<div class="mapa">
{portas}
</div>
</div></section>''')
    trilha = "".join(f'<a href="#parte-{i}">{i}. {{{{TROCAR: nome da parte}}}}</a>' for i in range(1, n + 1))
    linhas = "\n".join(f'<tr><th>{i} · {{{{TROCAR: nome da parte}}}}</th><td data-c="{{{{TROCAR: critério 1}}}}">{{{{TROCAR: valor}}}}</td><td data-c="{{{{TROCAR: critério 2}}}}">{{{{TROCAR: valor}}}}</td></tr>' for i in range(1, n + 1))
    troca("jeitos", f'''<section id="jeitos"><div class="wrap">
<p class="kicker">{{{{TROCAR: o nome que o assunto pede: Os {n} níveis, As {n} perguntas, Os {n} jeitos…}}}}</p>
<h2>{{{{TROCAR: a pergunta que junta as partes}}}}</h2>
<p class="sub">{{{{TROCAR: a ideia em uma comparação do dia a dia}}}}</p>
''' + (f'<nav class="trilha" aria-label="{{{{TROCAR: Os {n} níveis}}}}">{trilha}</nav>\n' if n > 1 else "") + "\n\n".join(parte21(i) for i in range(1, n + 1)) + (f'''
<div class="lado"><h3>{{{{TROCAR: As {n} partes lado a lado}}}}</h3>
<div class="tabela-wrap"><table class="tabela empilha"><thead><tr><th>{{{{TROCAR: Parte}}}}</th><th>{{{{TROCAR: critério 1}}}}</th><th>{{{{TROCAR: critério 2}}}}</th></tr></thead><tbody>
{linhas}
</tbody></table></div></div>''' if n > 1 else "") + "\n</div></section>")
    a, b = txt.index('<section id="passos"'), txt.index("</section>", txt.index('<section id="passos"'))
    s = re.sub(r'(<p class="kicker">)[^<]*(</p>)', r"\1Como fazer\2", txt[a:b], count=1)
    s = re.sub(r"</article>", '<a class="ir" href="#parte-1">{{TROCAR: Fazer agora, na parte 1 (aponte para a parte deste passo)}}</a></article>', s)
    txt = txt[:a] + s + txt[b:]
    a, b = txt.index('<section id="comecar"'), txt.index("</section>", txt.index('<section id="comecar"'))
    return txt[:a] + re.sub(r'(<p class="kicker">)[^<]*(</p>)', r"\1Pegue o kit\2", txt[a:b], count=1) + txt[b:]


META = re.compile(r"\s*<!--meta\s*(\{.*?\})\s*-->\s*", re.S)


def sai(msg):
    sys.exit("novo-guia: " + msg)


def do_modelo():
    """CSS e JS de interface (tema + copiar) do modelo, sem o que é só do Confere Link."""
    m = MODELO.read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", m, re.S).group(1)
    css = "\n".join(l for l in css.splitlines() if not re.match(r"\s*#(verificar|resultado-verificador)\b", l))
    js = re.search(r"(\(function\(\)\{\s*var K='confere-link-theme'.*?)</script>", m, re.S)
    if not js:
        sai("o modelo mudou: não achei o script do tema/copiar em " + str(MODELO))
    return m, css, js.group(1)


# ---------- esqueleto -------------------------------------------------------------------------------------------
MANTEM = ("Você", "A IA", "O programa", "Por quê", "Como no dia a dia:", "É para você se…", "Você precisa de",
          "O kit não promete", "Quer só entender, sem instalar?", "Onde baixar?", "É técnico?", "Copiar o pedido",
          "Copiar o pedido e começar", "Pausar")


def esqueleto(repo, partes=3):
    """partes = 0: corpo do formato 2.0."""
    from bs4 import BeautifulSoup, Comment
    m, _, _ = do_modelo()
    s = BeautifulSoup(m[m.index("<body"):], "html.parser")
    for x in s.find_all(string=lambda t: isinstance(t, Comment)):
        x.extract()
    for sel in ("#verificar", ".gemeas", "script"):
        for x in s.select(sel):
            x.decompose()
    cena = ('<div class="scan" data-cena="4"><div class="ctl"><span>{{TROCAR: nome da cena}}</span>'
            '<button type="button" data-btn>Pausar</button></div>{{TROCAR: a cena desta parte, desenhada com os dados dela; '
            'elementos com data-at="1", "2"… Nunca o mesmo molde nas outras partes}}</div>')
    for x in s.select(".scan"):
        x.replace_with(BeautifulSoup(cena, "html.parser"))
    v = s.select_one("#video")
    if v:
        # D37 (15/12/2026): seção #video com as marcas do guia-videos. A marca solta "<!-- VIDEO: … -->" fazia o
        # guia_videos.py pôr o bloco fora de seção e a trava do pre-push barrar (mostre-em-video e robo-pela-peca, 16/12).
        v.replace_with(BeautifulSoup(
            '<section id="video" data-gv-secao hidden><div class="wrap">\n<p class="kicker">Vídeos</p>\n'
            '<h2>Veja o projeto em vídeo</h2>\n<!-- VIDEOS:INICIO (gerado por guia-videos; não editar à mão) -->\n'
            '<!-- VIDEOS:FIM -->\n</div></section>', "html.parser"))
    curto = lambda t: re.sub(r"\s+", " ", t).strip()
    blocos = ["p", "li", "h2", "h3", "td", "th", "summary", "pre", "strong", "span", "b"]
    feitos = set()
    for el in s.select("header.hero, main")[0].parent.find_all(blocos) if s.select("main") else []:
        if any(id(p) in feitos for p in el.parents) or el.find_parent(class_=("topo",)) or el.find_parent("footer"):
            continue
        cls = set(el.get("class") or [])
        if cls & {"kicker", "n", "tag"} or el.find(["p", "li", "strong", "svg", "h3"]) or (el.name in ("span", "b") and not (
                cls & {"nm", "esp", "l", "num"} or el.find_parent(class_=("numero", "fatos", "lista", "usa")))):
            continue
        t = curto(el.get_text())
        if not t or t in MANTEM or "{{" in t:
            continue
        rot = el.find(["span", "b"], recursive=False)
        resto = "{{TROCAR: " + t.replace("{", "").replace("}", "") + "}}"
        if rot and curto(rot.get_text()) in MANTEM:
            resto = "{{TROCAR: " + curto(t[len(curto(rot.get_text())):]) + "}}"
            rot = rot.extract()
            el.clear(); el.append(rot); el.append(" " + resto)
        else:
            el.clear(); el.append(resto)
        feitos.add(id(el))
    for i in s.find_all("img"):
        i["alt"] = "{{TROCAR: o que a imagem mostra}}"
    cta = s.select("header.hero .cta a")   # botão principal do padrão = a ação (copiar o pedido)
    cta[0]["href"], cta[0].string = "#comecar", "Copiar o pedido e começar"
    cta[1]["href"], cta[1].string = "{{TROCAR: link do segundo botão}}", "{{TROCAR: o segundo botão, ex.: Testar no navegador}}"
    r = s.select_one("#respostas .kicker")
    if r:
        r.string = "{{TROCAR: o que o projeto tem, ex.: Os 3 jeitos}}"
    hero = str(s.select_one("header.hero"))
    main = s.select_one("main").decode_contents()
    txt = hero + "\n\n" + main
    txt = re.sub(r"<svg.*?</svg>", "@@OK@@", txt, flags=re.S)
    txt = re.sub(r"https://github\.com/inematds/confere-link/blob/main/README\.md", "@@README@@", txt)
    txt = re.sub(r"https://github\.com/inematds/confere-link/blob/main/PLAYBOOK\.md", "@@PLAYBOOK@@", txt)
    txt = txt.replace("https://github.com/inematds/confere-link", "@@REPO@@").replace('id="respostas"', 'id="jeitos"')
    txt = txt.replace('href="#respostas"', 'href="#jeitos"').replace('href="#verificar"', 'href="#jeitos"')
    txt = txt.replace("confere-link", repo)
    # o guia_videos.py só reconhece esta forma exata da abertura (o BeautifulSoup escreve data-gv-secao="" hidden="")
    txt = re.sub(r'<section (?=[^>]*id="video")[^>]*>', '<section id="video" data-gv-secao hidden>', txt)
    if txt.count('<section id="precisa">') != 1:
        sai("o modelo mudou: não achei a seção #precisa para pôr o #custos antes dela")
    txt = txt.replace('<section id="precisa">', CUSTOS + '\n<section id="precisa">')
    # D42 (Nei, 23/12/2026): o rótulo do resumo diz que ali está o propósito
    if txt.count('<p class="kicker">Em uma frase</p>') == 1:
        txt = txt.replace('<p class="kicker">Em uma frase</p>', '<p class="kicker">Para que serve este kit</p>')
    elif 'class="kicker">Para que serve' not in txt:
        sai("o modelo mudou: não achei o rótulo do #resumo")
    if txt.count('<section id="comecar">') != 1:
        sai("o modelo mudou: não achei a seção #comecar para pôr o #kit antes dela")
    txt = txt.replace('<section id="comecar">', KIT + '\n<section id="comecar">')
    # o cartão "Onde baixar?" e "É técnico?" já saem com os links certos
    txt = re.sub(r"(<h3>Onde baixar\?</h3>\s*<p[^>]*>).*?</p>", rf'\1{{{{TROCAR: se há instalador ou não}}}} O repositório é <a href="@@REPO@@" target="_blank" rel="noopener">github.com/inematds/{repo}</a>.</p>', txt, flags=re.S)
    txt = re.sub(r"(<h3>É técnico\?</h3>\s*<p[^>]*>).*?</p>", r'\1Os comandos e os arquivos estão no <a href="@@README@@" target="_blank" rel="noopener">README</a>. Para montar do zero, veja o <a href="@@PLAYBOOK@@" target="_blank" rel="noopener">playbook</a>.</p>', txt, flags=re.S)
    meta = {"emoji": "{{TROCAR: emoji}}", "nome": "{{TROCAR: nome do projeto}}",
            "menu": [["#jeitos", "{{TROCAR: 3 jeitos}}"], ["#importantes", "Questões"], ["#comecar", "Na prática"], ["#prova", "Medido"]],
            "title": "{{TROCAR: Nome — a promessa}}", "desc": "{{TROCAR: dor ou desejo + o que a pessoa leva, até 200 letras}}",
            "ogt": "{{TROCAR: título do link compartilhado}}", "ogd": "{{TROCAR: frase curta}} Grátis no inema.club."}
    if partes:
        txt = para_21(txt, partes)
        meta["menu"] = [["#quem", "Por onde começar"], ["#passos", "Como fazer"], ["#jeitos", "{{TROCAR: 3 níveis}}"], ["#custos", "Quanto custa"], ["#comecar", "Pegue o kit"]]
        meta["formato"] = "2.1"
    return "<!--meta " + json.dumps(meta, ensure_ascii=False, indent=1) + " -->\n" + txt + "\n<style>\n/* só as cenas deste guia */\n</style>\n"


# ---------- montagem --------------------------------------------------------------------------------------------
def le_corpo(arq):
    t = arq.read_text(encoding="utf-8")
    m = META.match(t)
    if not m:
        sai(f"{arq} precisa começar com <!--meta {{json}} -->")
    try:
        meta = json.loads(m.group(1))
    except ValueError as e:
        sai(f"meta de {arq} não é JSON válido: {e}")
    t = t[m.end():]
    css = "".join(re.findall(r"<style>(.*?)</style>", t, re.S))
    return meta, re.sub(r"<style>.*?</style>", "", t, flags=re.S).strip(), css


def monta(repo, raiz, out, lang, forcar):
    meta, corpo, css_cenas = le_corpo(out / f"corpo.{lang}.html")
    corpo = re.sub(r"<!-- Projeto sem IA e sem API:.*?-->\n?", "", corpo, flags=re.S)   # instrução do esqueleto, não vai para a página
    corpo = re.sub(r"<!-- Projeto só de leitura, sem kit:.*?-->\n?", "", corpo, flags=re.S)
    v21 = str(meta.get("formato", "")) == "2.1"
    if v21:
        corpo = re.sub(r"<!-- (?:Não ajuda a entender\?|Parte só para entender|Não há o que conferir\?|Nada além do que está).*?-->\n?", "", corpo, flags=re.S)
        css_cenas = "\n" + (ENG21 / "estilo.css").read_text(encoding="utf-8") + css_cenas
    _, css, js = do_modelo()
    js = js.replace("confere-link-theme", repo + "-theme")
    pt, f = lang == "pt", FIXO[lang]
    up, suf = ("../", "") if pt else ("../../", "." + lang)
    url, gh = f"https://inematds.github.io/{repo}/guia/", f"https://github.com/inematds/{repo}"
    play = f"PLAYBOOK{suf}.md" if (raiz / f"PLAYBOOK{suf}.md").exists() else "PLAYBOOK.md"
    hrefs = {"pt": ("./", "en/", "es/"), "en": ("../", "./", "../es/"), "es": ("../", "../en/", "./")}[lang]
    seletor = "".join(f'<a {"class=\"on\" aria-current=\"true\" " if c == lang else ""}href="{h}">{c.upper()}</a>'
                      for c, h in zip(("pt", "en", "es"), hrefs))
    menu = "".join(f'<a href="{h}">{r}</a>' for h, r in meta["menu"])
    marca = ('<a class="inema" href="https://inema.club" target="_blank" rel="noopener">INEMA.CLUB</a>')
    b = f'''<div class="topo"><div class="wrap">
  <span class="marca">
    <a class="logo" href="#top">{meta["emoji"]} {meta["nome"]}</a>
    <span class="sep" aria-hidden="true">|</span>
    {marca}
    <span class="sep" aria-hidden="true">-</span>
    <a class="pro" href="https://inema.pro" target="_blank" rel="noopener">PRO</a>
  </span>
  <nav class="menu" aria-label="{f[0]}">{menu}</nav>
  <span class="lang" aria-label="{f[1]}">{seletor}</span>
</div></div>

''' + re.sub(r"(</header>)", r'\1\n\n<main id="conteudo">' if v21 else r"\1\n\n<main>", corpo, count=1) + f'''

</main>

<footer><div class="wrap">
  <nav aria-label="{f[2]}">
    <span>{meta["nome"]} · {{"pt": "kit do INEMA", "en": "an INEMA kit", "es": "kit de INEMA"}}</span>
    {marca}
    <a href="{gh}" target="_blank" rel="noopener">GitHub</a>
  </nav>
  <button class="tema" id="tema" type="button">{UI[lang]["temaClaro"]}</button>
</div></footer>'''.replace('{"pt": "kit do INEMA", "en": "an INEMA kit", "es": "kit de INEMA"}',
                             # meta "tipo": "guia" = projeto só de leitura, sem kit (dez-dimensoes, 16/12/2026)
                             ({"pt": "guia do INEMA", "en": "an INEMA guide", "es": "guía de INEMA"} if str(meta.get("tipo", "")).lower() in ("guia", "guía", "guide")
                              else {"pt": "kit do INEMA", "en": "an INEMA kit", "es": "kit de INEMA"})[lang])
    for a, c in {"@@KIT@@": up + "kit/", "@@REPO@@": gh, "@@README@@": f"{gh}/blob/main/README{suf}.md",
                 "@@PLAYBOOK@@": f"{gh}/blob/main/{play}", "@@OK@@": OK, "@@SUB@@": "" if pt else lang + "/",
                 "@@SOPT@@": f[3]}.items():
        b = b.replace(a, c)
    b = re.sub(r"(<button[^>]*\bdata-btn\b[^>]*>)[^<]*", lambda m: m.group(1) + UI[lang]["pausar"], b)
    if not pt:
        b = b.replace('src="assets/', 'src="../assets/')
        b = re.sub(r"assets/(banner(?:-grade)?)\.jpg", rf"assets/\1-{lang}.jpg", b)
    sobra = re.findall(r"@@.{0,15}", b)
    if sobra:
        sai(f"atalho desconhecido em corpo.{lang}.html: {sobra[:3]}")
    e = lambda x: x.replace('"', "&quot;")
    pag = f'''<!DOCTYPE html>
<html lang="{"pt-BR" if pt else lang}">
<head>
<meta charset="utf-8">{chr(10) + '<meta name="guia-formato" content="2.1">' if v21 else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta["title"]}</title>
<meta name="description" content="{e(meta["desc"])}">
<meta property="og:title" content="{e(meta["ogt"])}">
<meta property="og:description" content="{e(meta["ogd"])}">
<meta property="og:image" content="{url}assets/banner{"" if pt else "-" + lang}.jpg">
<link rel="alternate" hreflang="pt-BR" href="{url}">
<link rel="alternate" hreflang="en" href="{url}en/">
<link rel="alternate" hreflang="es" href="{url}es/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>{css}{CSS_EXTRA}{css_cenas}</style>
</head>
<body>
{f'<a class="pular" href="#conteudo">{PULAR[lang]}</a>' + chr(10) if v21 else ""}{b}
<script>
var T={json.dumps(UI[lang] | UI21[lang] if v21 else UI[lang], ensure_ascii=False)};
{js}
{JS_CENAS}{(ENG21 / "motor.js").read_text(encoding="utf-8") if v21 else ""}</script>
</body>
</html>
'''
    alvo = raiz / "guia" / ("" if pt else lang) / "index.html"
    reg = out / "montado.json"
    feito = json.loads(reg.read_text()) if reg.exists() else {}
    h = lambda x: hashlib.sha256(x.encode()).hexdigest()
    if alvo.exists() and not forcar:
        atual = h(alvo.read_text(encoding="utf-8"))
        if atual != feito.get(lang) and atual != h(pag):
            sai(f"{alvo} foi mexido fora daqui (ex.: entrou o vídeo). Leve a mudança para corpo.{lang}.html e use --forcar.")
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_text(pag, encoding="utf-8")
    feito[lang] = h(pag)
    reg.write_text(json.dumps(feito))
    n = len(re.sub(r"<[^>]+>", " ", corpo).split())
    falta = pag.count("{{TROCAR")
    print(f"{alvo}: {n} palavras" + (f", {falta} textos ainda por trocar" if falta else ""))


# ---------- tradução --------------------------------------------------------------------------------------------
TAG = re.compile(r"<(/?[a-zA-Z][a-zA-Z0-9]*)")
PEDIDO = '''Traduza do português do Brasil para {lingua} o trecho de página HTML abaixo. Devolva SÓ o trecho traduzido, sem cerca de código nem comentário.
Regras: mesma estrutura, tags, classes, ids, data-*, src, href, números, comentários <!-- --> e atalhos @@…@@ sem mudar. Traduza texto, alt e aria-label{extra}.
Público leigo: frases curtas e naturais, sem tradução literal. Nomes próprios (INEMA, GPT-6.3 Astra, Claude Code, Codex, nomes de modelos e testes) não mudam.
Datas por extenso no padrão da língua (13/12/2026 = {data}). Decimais: {dec}. Um termo só para cada coisa, do começo ao fim. O kit está em português: só o nome de botão ou opção da tela dele fica em português, entre aspas; todo o resto se traduz, inclusive nomes de modos e o texto do pedido. Frases dentro de <span class="l"> têm no máximo 25 caracteres cada uma, completas e naturais.
Glossário: {glos}

{texto}'''
LING = {"en": ("inglês (EUA)", "ponto (67.3%), dólar como US$44", "'você'='you'; 'Como no dia a dia:'='Like in everyday life:'; 'Por quê'='Why'; 'O programa'='The program'; 'Você'='You'; 'A IA'='The AI'; 'EM UMA FRASE'='In one sentence'; 'PARA QUEM'='Who it is for'; 'NA PRÁTICA'='In practice'; 'MEDIDO'='Measured'; 'PERGUNTAS'='Questions'; 'o pedido' para a IA='the prompt'; 'É técnico?'='Are you technical?'; medidas e expressões no uso dos EUA", "December 13, 2026"),
        "es": ("espanhol da América Latina (tú)", "vírgula (67,3%)", "'Como no dia a dia:'='Como en el día a día:'; 'Por quê'='Por qué'; 'O programa'='El programa'; 'Você'='Tú'; 'A IA'='La IA'; 'EM UMA FRASE'='En una frase'; 'PARA QUEM'='Para quién'; 'NA PRÁTICA'='En la práctica'; 'MEDIDO'='Medido'; 'PERGUNTAS'='Preguntas'; 'o pedido' para a IA='la instrucción'; 'É técnico?'='¿Tienes perfil técnico?'; nota de prova='puntaje'; sem repetir o pronome 'tú' antes do verbo", "13 de diciembre de 2026")}


def traduz(txt, lang, json_=False):
    l = LING[lang]
    ped = PEDIDO.format(lingua=l[0], dec=l[1], glos=l[2], data=l[3], texto=txt,
                        extra=", e os valores do JSON (as chaves e os #links não)" if json_ else
                        ". Traduza também o valor de data-q (mantendo o começo ok|) e de data-c; os outros data-* não" if "data-q=" in txt or "data-c=" in txt else "")
    for _ in range(3):
        r = subprocess.run([str(TRADUZ)], input=ped, capture_output=True, text=True, timeout=900)
        s = re.sub(r"^```\w*\n|\n```$", "", r.stdout.strip())
        if json_:
            try:
                d = json.loads(s)
                if d.keys() == json.loads(txt).keys():
                    return s
            except ValueError:
                pass
        elif s and TAG.findall(s) == TAG.findall(txt) and s.count("@@") == txt.count("@@"):
            return s
    sai(f"tradução {lang} falhou 3 vezes (tags ou atalhos mudaram): {txt[:90]!r} {r.stderr[-200:]}")


def partes_de(corpo):
    return [x for x in re.split(r"(?=<section|<!-- VIDEO|<article class=\"parte\b|<div class=\"lado\">)", corpo) if x.strip()]


def guarda(out):
    """Correção feita à mão em corpo.en/es.html entra na memória da tradução, para o próximo --idiomas não a perder."""
    arq = out / "traducao.json"
    cache = json.loads(arq.read_text()) if arq.exists() else {}
    mp, cp, _ = le_corpo(out / "corpo.pt.html")
    for l in LING:
        ml, cl, _ = le_corpo(out / f"corpo.{l}.html")
        a, b = [json.dumps(mp, ensure_ascii=False)] + partes_de(cp), [json.dumps(ml, ensure_ascii=False)] + partes_de(cl)
        if len(a) != len(b):
            sai(f"corpo.{l}.html tem {len(b)} trechos e o PT tem {len(a)}")
        for x, y in zip(a, b):
            if TAG.findall(x) != TAG.findall(y):
                sai(f"corpo.{l}.html: as tags deste trecho não são as do PT: {x[:80]!r}")
            cache[l + hashlib.sha256(x.encode()).hexdigest()] = y
    arq.write_text(json.dumps(cache, ensure_ascii=False))
    print("correções de EN/ES guardadas")


def idiomas(out):
    pt = (out / "corpo.pt.html").read_text(encoding="utf-8")
    if "{{TROCAR" in pt:
        sai("o corpo em português ainda tem {{TROCAR…}}; termine o PT antes de traduzir")
    meta, corpo, css = le_corpo(out / "corpo.pt.html")
    partes = partes_de(corpo)
    cache_arq = out / "traducao.json"
    cache = json.loads(cache_arq.read_text()) if cache_arq.exists() else {}
    mj = json.dumps(meta, ensure_ascii=False)
    itens = [(l, x, x is mj) for l in LING for x in [mj] + partes if not x.startswith("<!-- VIDEO")]
    ch = lambda l, x: l + hashlib.sha256(x.encode()).hexdigest()
    falta = [i for i in itens if ch(i[0], i[1]) not in cache]
    with cf.ThreadPoolExecutor(4) as ex:
        for (l, x, _), r in zip(falta, ex.map(lambda i: traduz(i[1], i[0], i[2]), falta)):
            cache[ch(l, x)] = r
            cache_arq.write_text(json.dumps(cache, ensure_ascii=False))
    for l in LING:
        g = lambda x: x if x.startswith("<!-- VIDEO") else cache[ch(l, x)]
        (out / f"corpo.{l}.html").write_text(f"<!--meta {g(mj)} -->\n" + "\n\n".join(g(x) for x in partes) + f"\n<style>{css}</style>\n", encoding="utf-8")
    print(f"traduzidos {len(falta)} trechos, {len(itens) - len(falta)} já prontos")


def main(a):
    if not a or a[0].startswith("-"):
        sys.exit(__doc__)
    raiz = Path(a[0]).expanduser()
    raiz = raiz if raiz.is_dir() else P / a[0]
    if not raiz.is_dir():
        sai(f"não achei a pasta do projeto {a[0]}")
    raiz = raiz.resolve()
    repo, forcar = raiz.name, "--forcar" in a
    out = P / "output" / f"{repo}-guia"
    out.mkdir(parents=True, exist_ok=True)
    if "--guarda" in a:
        guarda(out)
    if "--idiomas" in a:
        idiomas(out)
    if "--guarda" in a or "--idiomas" in a or "--monta" in a:
        for l in ("pt", "en", "es"):
            if (out / f"corpo.{l}.html").exists():
                monta(repo, raiz, out, l, forcar)
        return
    alvo = out / "corpo.pt.html"
    if alvo.exists() and not forcar:
        sai(f"{alvo} já existe (use --monta, ou --forcar para recomeçar)")
    n = int(a[a.index("--partes") + 1]) if "--partes" in a else 3
    if n < 1:
        sai("--partes precisa ser 1 ou mais")
    t = esqueleto(repo, 0 if "--v2.0" in a else n)
    alvo.write_text(t, encoding="utf-8")
    print(f"{alvo}: {t.count('{{TROCAR')} textos para trocar. Preencha e rode: novo-guia.py {repo} --monta")


if __name__ == "__main__":
    main(sys.argv[1:])
