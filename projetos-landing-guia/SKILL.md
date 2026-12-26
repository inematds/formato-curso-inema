---
name: projetos-landing-guia
description: >-
  Pagina unica de LANDING + GUIA DE USO de um projeto, self-contained em guia/index.html, padrao
  INEMA dark ambar, SEMPRE em 3 idiomas (PT + guia/en/ + guia/es/, e README PT/EN/ES), pronta pra
  GitHub Pages. Gatilho: "pagina/landing/site/guia de uso do projeto",
  ou GitHub Pages para um repo.
---

# projetos-landing-guia

Gera uma **pagina unica** (`guia/index.html` self-contained, sem build) que serve como **landing + guia de uso** de um projeto, e publica no **GitHub Pages**. Visual no padrao INEMA: dark premium com acento ambar, responsivo, com light/dark toggle.

## Em 30 segundos (vale para Claude, Codex e bot — Nei, 09/12/2026)

1. **Modelo = `~/projetos/confere-link/guia/`** (PT, `en/`, `es/`). Comece por `python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py <repo>`: ele traz o layout inteiro do modelo e você só preenche o conteúdo (depois `--monta` e `--idiomas`). Nunca invente o corpo da página. Não existe outro template: o antigo foi para `assets/historico/` e não deve ser usado.
1a. **O padrão de guia novo é o v2.1 (Nei, 25/12/2026).** O `novo-guia.py <repo> --partes N` já cria nele; leia `references/padrao-guia-v2.1.md`. **O número e o nome das partes são os do assunto** (uma, três, sete; níveis, passos, perguntas), e a peça que não serve sai com o motivo escrito. O v2.0 só quando o Nei pedir (`--v2.0`). A página é preta e amarela, e a cor vem das imagens (estúdio escuro com contraluz viva que muda com o tema). O que a pessoa procura tem título forte (Como fazer, Quanto custa).
2. Esqueleto fixo do padrão v2 (`references/padrao-guia-v2.md`): manchete de 3 batidas → hero com banner (.f2) e foto (.f1) → resumo → quem → passos (com banner-grade) → … → importantes → precisa → comecar → perguntas, + `#video` (embed ou a marca D21). Banner com texto: um por idioma.
3. **Antes de cada push e depois de cada mudança:** `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py <repo>` até "PRONTO". O mesmo script roda sozinho no `pre-push` global do git (`~/projetos/wifi/git-hooks/`) e barra o push de guia fora do padrão, venha de onde vier o agente.
4. `--sem-estrutura` só vale para os guias de `~/projetos/wifi/scripts/guias-antigos.txt`; em guia novo o script ignora a opção.
5. Sessão longa: se esta skill mudou depois que a sessão começou, releia este bloco antes de mexer no guia.

6. **Itens que não saem** (lista em `references/padrao-guia-v2.md`, cada um conferido pela trava): topo INEMA.CLUB - PRO, tema salvo, card "Onde baixar?" com o repo, partes com animação própria + tabela, e banners que são ARTE (`assets/gerar-banner.sh`, Codex `image_gen`), nunca caixas desenhadas por script.
7. **Antes de dizer "pronto", olhe:** prints de 1366 e 420 px do guia ao lado dos do modelo. Imagem que não aparece não se explica com "lazy load" sem abrir o arquivo.
8. Leia esta skill e o `padrao-guia-v2.md` **inteiros**, não por trechos (`sed`/`rg`): em 10/12 duas sessões leram em pedaços e pularam regras.
9. **FOCO antes de escrever (Nei, 16/12/2026, dez-dimensoes: "não está claro se quero ensinar as 10 dimensões, mostrar o erro ou o quê").** Antes do primeiro texto, grave no rascunho (`~/projetos/output/<repo>-guia/FOCO.md`) quatro linhas:
   - **Pedido:** o pedido do Nei copiado entre aspas, palavra por palavra (do Telegram, do bot ou do terminal; procure com `recall` se veio de outra sessão). Nunca a leitura de outro agente no lugar dele.
   - **Promessa:** UMA frase, em "você", que sai do pedido. É dela que nascem o h1, o lead, o banner e o card do portal.
   - **Público:** UM leitor. Os cartões "É para você se…" são três situações desse leitor, não três públicos.
   - **Travas:** o que a página não pode afirmar (ex.: "não vender metáfora como física"). Trava é cuidado de redação, nunca título, seção ou argumento de venda.
   Toda seção da página serve à promessa. **O foco decide a ordem e o destaque, não o que desaparece (D44, Nei, 25/12/2026: "como vc nao descartar, se na origem isso tinha valor"):** guia feito de uma fonte (refazvideo, vídeo, artigo) ganha antes do foco o mapa `ORIGEM.json` na mesma pasta (item 10 do `padrao-guia-v2.md`; a trava confere), e parte com valor fora da promessa vira bloco curto ou tabela, não some. Assunto MEU, que não está na fonte nem no pedido e não serve à promessa, sai. Pedido que admite dois focos → pergunte ao Nei antes de escrever. **Ao passar o guia para outro agente (subagente, `claude -p`, Codex), o briefing leva o FOCO.md inteiro, com o pedido entre aspas.** O revisor recebe o mesmo pedido entre aspas e responde `foco` (runbook, item 4b).

O resto desta página é o detalhe de cada regra; quando conflitar com o bloco acima ou com o v2, vale o bloco acima. Regras que o v2 substituiu estão em `assets/historico/SKILL-regras-substituidas.md` (não use). O que a trava confere e o que só o revisor vê: `references/inventario-conferencias.md`.

O ponto desta skill: o usuario tem um projeto (engine, CLI, ferramenta, repo) e quer **uma pagina que explica o que e + ensina a usar**, rapida de publicar. Voce nao reinventa o design — parte do modelo vigente (`confere-link/guia/`) e so troca o conteudo.

## PADRAO DE GUIA v2 — vale a partir de 27/11/2026 (Nei: "gostei, agora documente o padrao"; "vale a partir de agora")

**Leia `references/padrao-guia-v2.md` antes de escrever qualquer guia.** Ele manda na ordem das secoes, no topo
(nome forte + titulo de 3 batidas + resumo; banner ao lado do titulo, foto ao lado dos botoes; botao = "Copiar o
pedido e comecar"), nos rotulos grandes por secao (PARA QUE SERVE ESTE KIT, PARA QUEM, COMO FUNCIONA, OS N JEITOS, QUESTOES
IMPORTANTES, ANTES DE INSTALAR, NA PRATICA, VIDEOS, MEDIDO, PERGUNTAS), nas partes com animacao a esquerda + tabela
no fim, e no que sai (O ganho, No seu dia, dia por horario). Quando conflitar com regra mais antiga (ordem de 17/11, itens de
secao da nav, `#explicado`, `#dia`), **vale o padrao v2**. A marca do topo (INEMA.CLUB - PRO) e o tema nao mudaram. **Modelo vigente = UM so (Nei, 09/12/2026): `inematds/confere-link/guia/`** (PT, `en/`, `es/`), que passa
inteiro no validador. O antigo `template.html` (agora em `assets/historico/`) e o `espera-sem-voce` (banner centralizado e sem hreflang) estao
desatualizados: nao copie deles. Decisao D31 no `inema-design/DECISOES.md`.

## Tres visoes: Roadmap · Playbook · Kit (Nei, 28/11/2026)

Antes de gerar o guia, conferir as tres visoes do projeto e dizer ao Nei qual falta:
- **Roadmap:** o que entender/aprender. E a parte de entendimento desta pagina.
- **Playbook:** da pasta vazia ao sistema funcionando (pastas, arquivos, comandos, prompts, testes, diagramas, agendamento).
  Fica fora da pagina, porque o guia nao leva comando: `PLAYBOOK.md` na raiz do repo, quando faz sentido (Nei, 29/11/2026),
  gerado pela skill `playbook-implementacao`. O guia ganha o link "Construir do zero (playbook)".
- **Kit:** o repo funcional com a suite.
O guia aponta as tres (link para o README/PLAYBOOK e para o repo). Regra global no `~/.claude/CLAUDE.md`.

## Chamada da hero: dor/desejo + nome do metodo (D20, Nei 12/11/2026)

"Nao adianta estar claro e correto se nao chama atencao, nao mexe na dor ou desejo." Regra unica:
`~/projetos/inema-design/regras/chamada.md`. Na pratica, antes de escrever a pagina:

- Escreva o **nucleo** em uma frase: o que a pessoa ganha ou deixa de perder, em "voce". O `h1` sai dele
  e leva o **nome do metodo/kit** quando houver ("Seu agente diz que fez. **Prompt com prova** faz ele mostrar.").
- O `lead` diz a dor ou o desejo e por que importa (o que custa hoje), nao o inventario.
- **Contagem de pecas nunca vai no h1 nem no lead** ("8 tecnicas e 9 solucoes"): isso e o meio da pagina.
- O `#resumo` comeca pela dor/desejo, nao por "Este kit ensina…"; depois o que e, para quem, o que precisa.
  **Excecao: kit que INSTALA um produto/sistema (bot, motor, servidor, Docker) segue a regra abaixo.**

### Kit de instalacao: o titulo diz o produto e o que vem pronto (Nei, 02/12/2026)

"Em vez desta mensagem [Fabrica numa caixa: Voce desliga o PC. A fabrica segue no ar. Tudo pelo Codex]… instale o
INEMACCBOT com outros sistemas completo, ou inemaccbot pronto com sistemas em um Docker, ai explica o que e o Docker."
"Em uma frase… entraria: criar um docker em uma vps…" (reprovacao em `~/projetos/wifi/revisor-falhas.md`).

- **h1 = acao + nome do produto + o que vem dentro.** Ex.: marcao "inemaccbot / completo, num Docker" + manchete
  "Instale o bot com 6 sistemas de video. Tudo pronto num Docker. Numa VPS, pelo Codex." Nunca metafora no lugar do
  nome ("Fabrica numa caixa") nem so o beneficio ("Voce desliga o PC").
- **"Para que serve este kit" (rotulo do `#resumo`, antes "Em uma frase") = o que a pessoa cria/instala, onde e com o que**, em "voce": "Voce cria um Docker numa VPS com o
  inemaccbot e os 6 sistemas de video ja instalados (lista), e tudo roda pelo Codex da sua assinatura, mesmo com o seu
  computador desligado." Nao comecar pelo desejo ("Voce quer que…").
- **Lead** abre com "Este kit instala X junto com Y, dentro de Z", e so depois o beneficio.
- **Tecnologia que o leigo nao conhece (Docker, VPS, servidor, Tailscale) ganha um "O que e X"** logo depois da frase:
  2-3 frases simples + uma comparacao do dia a dia (Docker = conteiner de navio).
- Beneficio e metafora (PC desligado, "fabrica", "so o Codex") descem para as secoes de baixo; podem virar subtitulo.
- O mesmo titulo vai para o card do portal, o topico do Telegram e o video.
- Rotulo de engenharia (nome de tecnica) aparece com a frase comum ao lado.
- O mesmo nucleo vira o titulo do card no portal, do topico no Telegram e do video.
- Revisor: a lista fixa leva o teste da chamada (runbook `revisor-independente.md`).

## Texto breve "o que e" — SEMPRE (regra global desde 2026-10-05)

Todo guia tem, **logo abaixo da hero**, a secao `#resumo` ("Em resumo") com um **paragrafo curto que
explica o que e o projeto** — ja esta no modelo vigente (`#resumo` do `confere-link`), troque o texto. E o README tem o mesmo
texto numa secao `## O que é` logo depois do banner e do seletor de idioma.

- **3 a 5 frases, ~50-100 palavras, linguagem simples, sem jargao.** Quem nunca ouviu falar do projeto
  tem que entender so lendo esse paragrafo.
- Responde, nesta ordem: **o que e** (ferramenta, kit, skill, analise...), **para quem serve**, **que
  problema resolve / o que entrega** e **o que precisa para usar** (ou "e so ler", se for conteudo).
- Nao repete o `lead` da hero (que e o pitch): o resumo explica, o lead vende.
- So o que o projeto faz de verdade; nada inventado. Sigla ou nome tecnico, explique na primeira vez.
- Vai traduzido nas versoes `en/`/`es/` ("In short"/"En resumen") e nos `README.en.md`/`README.es.md`
  ("## What it is"/"## Qué es").
- Guia antigo sem o bloco: ao mexer nele por qualquer motivo, acrescente o resumo.

## Guia = orientacao e convencimento; a parte tecnica fica no README — SEMPRE (Nei, 17/11/2026)

"Temos que tirar as questoes tecnicas do guia e deixar o foco em orientacao e convencimento, texto e visual, para as pessoas." Vale para TODO guia novo (substitui a regra de 12/11 de "zona tecnica embaixo"). Quem le e um leigo que quer saber como aquilo muda o dia dele.

- **Nada tecnico no guia:** nenhum comando, `<pre>` de terminal, nome de arquivo de config, hook, codigo de saida, tabela de arquivos, pre-requisitos ou testes. Sem divisor `#tecnico` nem `.techzone`. Tudo isso vai para o README, na secao `## Instalação técnica` (pre-requisitos, arquivos, como funciona por dentro, testes) + `## O processo, do início ao fim` (passos com comando e quem faz).
- **Mapa "O que gasta IA" (`#custos`) — a unica excecao ao "nada tecnico" (D40, Nei, 22/12/2026: "quero q crie uma sessao no guia onde vc apresenta este mapa em cada projeto… nao precisa aparecer o modelo mas sim a variavel q ela usa").** Em todo guia de projeto que usa IA ou API:
  - **Lugar:** entre `#importantes` e `#precisa` (em guia antigo, logo depois do "Como funciona").
  - **Conteudo:** uma frase que responde "isso gera cobranca?"; 3 cartoes (IA por assinatura, programa na sua maquina, API de servico); tabela com uma linha por etapa real: etapa, quem faz, o que gasta, onde se troca o modelo.
  - **Mostra a variavel** (`INEMA_CODEX_EXECUTOR`, a etapa do `ia.yaml`), **nunca o nome ou a versao do modelo.** Embaixo, diga em que arquivo cada nome fica. Nunca o valor de uma chave.
  - **Levante no codigo, nao no README:** procure as chamadas de IA e de API nos scripts e confira de onde cada uma le o modelo. Chamada sem variavel: escreva "fixo no codigo".
  - **Celular:** tabela empilhada (CSS `#custos` do modelo), sem arrastar para ver a variavel. Molde: `~/projetos/r7ex/guia/index.html`, secao `#custos`.
- **"Quanto custa" em todo guia E nos 3 READMEs (D43, Nei, 24/12/2026: "veja se todos tem quanto custa e coloca" / "sim").** O mapa `#custos` passa a se chamar "Quanto custa" (EN "How much it costs", ES "Cuánto cuesta").
  - **Abre com a resposta:** o que e gratis, o que a pessoa paga ou precisa ja ter (assinatura, servidor, peca) e se ha cobranca por uso. Depois vem o mapa da D40.
  - **Projeto sem IA e sem API:** mesma secao com `id="quanto-custa"`, so a resposta e o que a pessoa usa, sem tabela, e o comentario `<!-- SEM-IA: motivo -->` antes dela.
  - **Preco em numero** so com fonte e data; sem isso, "confira o preco no site oficial". Nunca inventar nem estimar.
  - **README:** `## Quanto custa` / `## How much it costs` / `## Cuánto cuesta`, com a mesma resposta, antes de "O que vem no kit".
  - Molde: `~/projetos/anthropic-89/guia/index.html`, secao `#custos`.
- **Lista "O que vem no kit" (`#kit`) em todo guia E nos 3 READMEs (D41, Nei, 23/12/2026: "no guia tem uma sessao clara sobre o q tem no kit tipo uma lista" / "sim, inclui a seção no guia e nos READMEs de todos guias, a partir de agora").**
  - **Lugar:** no guia, entre `#precisa` e `#comecar`; no README, `## O que vem no kit` (EN `## What's in the kit`, ES `## Qué incluye el kit`), depois de "Peça para a sua IA" e antes da parte técnica.
  - **Conteudo:** um item por peca que a pessoa recebe, nome + para que serve em uma linha de gente. Dois blocos: o que o programa faz e o que vem junto (ficha, playbook, exemplo, testes). No README pode ter o comando de cada peca; no guia nao.
  - **Levante no repo, nao de memoria:** so entra o que existe la hoje. Mudou o kit, atualize a lista no mesmo commit.
  - **O proposito tem nome (D42, Nei, 23/12/2026: "tem no guia o q faz o kit ou seja qual o proposito"):** o rotulo do `#resumo` e "Para que serve este kit" (EN "What this toolkit is for", ES "Para qué sirve este kit"; so de leitura: "…este guia"), e a lista abre com "Este kit serve para [o ganho]. Para isso, voce recebe…", no guia e nos READMEs.
  - Nao substitui o `#resumo`, que diz o que o projeto faz. Projeto so de leitura: `<!-- SEM-KIT: motivo -->`.
  - Molde: `~/projetos/plano-b-da-ia/guia/index.html`, secao `#kit`. Guia publicado antes de 23/12 so ganha quando for mexido.
- **O nome tem que dizer o ganho.** Metafora ou jargao no nome do projeto/kit ("fora do volante", "tres trocas", "saida 2") deixa tudo sem clareza; o nome diz o que a pessoa ganha ("IA sem estrago"). Se o nome nao diz, proponha outro ao Nei antes de publicar.
- **`#quem` "Para quem / O que cada um ganha" com imagem em cada perfil (Nei, 24/11/2026: "deveria ter uma imagem junta para ilustrar cada um e se identificar, isso tinha que ser padrao do guia").** Todo card de perfil leva, acima do titulo, uma ilustracao propria da pessoa na cena dela (dono no balcao, contador no escritorio, dev no codigo, curioso em casa): Codex `image_gen`, 3:2, sem nenhum texto (serve aos 3 idiomas), no **retrato natural da regra V20 do kit** (Nei, 13 e 16/12/2026; referencia `~/projetos/wifi/figuras-humanas/`: rosto grande, olhar na camera, pele com textura, luz suave, fundo neutro desfocado, roupa lisa, gente variada, expressao segue a cena; nunca luz azul/neon no rosto, holograma ou cara de poster). **Primeiro olhe o banco `~/projetos/wifi/figuras-humanas/elenco-agnes/` (D47, Nei, 25/12/2026: "usa este banco sempre q precisar e usar o agnes"; `folha.jpg` mostra as 15): se o cenario serve, use a foto pronta cortada em 3:2 pelo topo (`crop=iw:iw*2/3:0:0,scale=760:507`); se nao, mande a foto como referencia (Agnes `gerar.py --ref`, Codex `-i`).** Sem ninguem que sirva la, elenco = as pessoas da grade `~/projetos/wifi/figuras-humanas/` (Nei, 16/12/2026: "quero as que mandei"): escolha quem combina com o perfil, mande a foto dela como referencia (`codex exec "<prompt>" -i <foto>`, prompt antes do -i), mesmo rosto e cabelo, foto profissional (85mm, fundo desfocado), NO AMBIENTE DE TRABALHO do perfil (loja, escritorio, home office com codigo). Nunca rosto inventado fora do banco aprovado. Vale para toda foto com rosto no guia, inclusive as das questoes; a V18 (publicidade de impacto) fica para cena sem rosto. Gerador pronto: `~/projetos/fim-emprego/ferramentas/gerar-foto.sh <nome> "<cena>" pessoa`, em `guia/assets/quem-<perfil>.jpg` (~760 px, `ffmpeg -q:v 4`), `<img class="quem-img" loading="lazy">` com `.quem-img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:12px}`. Nas copias en/es, `../assets/`.
- **Fonte oficial com logo e link (Nei, 24/11/2026).** Quando o projeto roda sobre codigo publicado por orgao ou empresa com conta publica (ex.: github.com/ReceitaFederal), mostrar o logo da conta (o avatar dela no GitHub) com link para ela na hero e na `#base`, sempre com a frase "o logo indica de onde vem o codigo; este kit nao e oficial". Nunca como selo de aprovacao.
- **Usar sem instalar e onde baixar (Nei, 24/11/2026: "nao vi onde baixa o programa ou como poderia rodar online").** No `#comecar`, dois cards: "Quer so usar, sem instalar nada?" (versao online oficial, se existir, com a data em que foi conferida e o que vai para o site) e "Onde baixar o programa?" (instalador pronto, se houver; senao dizer que nao ha e dar o **link do repositorio** do projeto). Mesmo bloco no README. **Sempre o repo, nunca ZIP (Nei, 29/11/2026, claudeapps-armadilha: "pq nao tem repo em vez do zip, sempre repo"):** o card aponta `https://github.com/inematds/<repo>` com o endereco visivel; nada de link `archive/...zip`.
- **A base aparece em cima, nao so no fim (Nei, 17/11/2026: "nao vi em nenhum lugar que isso foi baseado em documentos da Anthropic e recomendacao dos engenheiros dela").** Quando o projeto se apoia em fonte de peso (documentacao oficial, artigo de engenharia, palestra do time que fez a ferramenta), dizer isso no chip da hero e no `#resumo`, e ter uma secao `#base` "De onde vem" entre `#quem` e `#passos`, com cards por fonte (o que ela diz, com numero, + link) e um card ligando cada peca do projeto a pagina oficial que a sustenta. Numero so com fonte publicada; o que so apareceu em palestra, dizer que foi so na palestra. Mesmo bloco no README (`## Baseado em …`).
- **Visual em toda secao** (cards com emoji, antes/depois, linha do tempo, numeros grandes); texto curto por card, frases curtas.
- **Vídeo explicativo SEMPRE (Nei, 13/11/2026, D21)**: todo guia tem a seção `#video` com o explicavideo do projeto (explicavideos v2 + avatar do Nei pelo estúdio HeyGen; nunca a skill video-explicativo sem avatar), nos 3 idiomas. **Um não tranca o outro (Nei, 13/11/2026):** o guia é publicado assim que o projeto está pronto; o vídeo entra depois, quando publicado.
- **Área de vídeo padrão e automática (Nei, 15/12/2026, D37: "estrutura tudo isso no guia como um padrão e automatizar o processo de depois ir atualizando (procurar sempre o vídeo estar no yt)")**: a seção `#video` (chip "Vídeos"/"Videos", título "Veja o projeto em vídeo"/"See the project on video"/"Mira el proyecto en video") leva só as marcas `<!-- VIDEOS:INICIO -->` e `<!-- VIDEOS:FIM -->`; **não escrever vídeo, iframe nem texto "em produção" à mão.** O conteúdo é gerado pelo `~/projetos/guia-videos` (timer a cada 30 min) a partir de `guia/videos.json`, com 5 grupos: explicativo (destaque 16:9), demo ("Veja funcionando"), exemplo ("O que ele produz", 3 últimos), short (divulgação 9:16, 6 últimos) e relacionado ("Veja também", só com aprovação). Só entra vídeo no ar no YouTube, de canal INEMA (oEmbed). Vídeo publicado que o timer não reconheceu sozinho (ou relacionado): `python3 ~/projetos/guia-videos/guia_videos.py vincular <url> <repo> --tipo explicativo|demo|exemplo|short|relacionado [--idioma en|es]`; isso substitui a troca manual da marca na fase 2 do `continua`. Linha "🎬 Vídeo:" no README continua com a fase 2. Detalhe: `~/projetos/guia-videos/README.md`.
- **Dois vídeos por guia (Nei, 16/12/2026, D38: "todo guia tem que ter um vídeo que explica o projeto e um promocional do projeto… sempre curto direto e promovendo o projeto, guia e kit direto no inema.club e o nome do guia" / "sempre publicando no yt canal apropriado")**: o explicativo 16:9 e o promocional 9:16 de 25–45 s (gancho de 1 frase, nome do guia dito e escrito, o que vem no guia e no kit, fecho "o guia e o kit estão grátis no inema.club, direto na internet"), no canal do público do projeto. Guia novo: depois do push do guia, `python3 ~/projetos/guia-videos/produzir.py um <repo>` põe os dois vídeos na fila `guia-videos` do continua (ou faça os dois na fase 2 e ligue com `guia_videos.py vincular`).
- **Topo = duas imagens alinhadas NA HERO (Nei, 25/11/2026: "a primeira parte parece a imagem perdida, já que tem uma manchete e um texto abaixo… ter duas imagens alinhadas"):** grid 2×2 na hero: chip + h1 | `banner.jpg` (o banner com o nome, ao lado da manchete); lead + botões | foto do projeto SEM texto (o `hero.png` cru da capa). **Banner em cima, foto embaixo (Nei, 25/11/2026: "o padrão tem inverter as imagens, por exemplo o painel do empresário em cima e a imagem da mulher embaixo, fica melhor").** No HTML a foto é `.f1` e o banner `.f2`; CSS: `grid-template-areas:"top f2" "bot f1"`, no celular uma coluna (top, f2, bot, f1). O `#resumo` fica só com o texto e o `banner-grade` vai para o topo de `#como`. Referência: inematds/contabilidade2027.
- **Banner SEMPRE no topo da hero, nunca centralizado na vertical (Nei, 02/12/2026: "o banner ficou no meio, tem sempre ficar no topo e espaço para o resumo, senão fica muito poluído").** CSS: `.hero .f2,.hero .f1{align-self:start}`; nunca `align-self:center` no `.f2` (com h1 longo ele cai para o meio). Celular: `grid-template-areas:"top" "f2" "bot" "f1"` (banner logo abaixo do título). O `lead` da hero é o resumo curto: 2–3 frases (o que instala/faz + onde + o ganho); data de montagem, travas e medição vão nos `fatos` ou nas seções, nunca no lead. Conferir com print 1440 px e 420 px antes do push.
- Guia antigo: so muda quando o Nei pedir ou quando for mexido por outro motivo (ai segue o padrao v2 inteiro).
- **README** abre com o mesmo texto simples + o pedido para colar na IA, e so depois um `---` e a parte tecnica.

## Tres idiomas — SEMPRE (padrao desde 2026-09-25)

Todo guia sai em **portugues, ingles e espanhol**, e o README tambem. Nao espere o usuario pedir.

| Superficie | PT (fonte) | EN | ES |
|---|---|---|---|
| Guia | `guia/index.html` | `guia/en/index.html` | `guia/es/index.html` |
| README | `README.md` | `README.en.md` | `README.es.md` |

- **PT e a fonte.** Escreva e revise o PT primeiro; so entao traduza. Mudou o PT, retraduza o trecho nos dois.
- **Traducao = copia do HTML com o texto traduzido.** Mesma estrutura, CSS, JS, ids/ancoras, URLs,
  comandos, flags, numeros e nomes proprios. Traduzir: title, meta description, nav, titulos, texto,
  badges, alt/aria, legendas, rodape, comentarios e valores de exemplo que forem prosa.
- **Nas copias en/ e es/:** `<html lang="en">`/`"es"`; imagens `assets/x` -> `../assets/x`; seletor com
  `a.on` no idioma (`<a href="../">PT</a><a class="on" href="./">EN</a><a href="../es/">ES</a>`);
  links pra documentos que so existem em PT ganham "(in Portuguese)" / "(en portugués)".
- **Seletor + hreflang** ja estao no modelo vigente `confere-link/guia/` (`.lang` no nav e 3 `<link rel="alternate">`).
- **Como traduzir:** pelo tradutor central `echo "<pedido>" | ~/projetos/wifi/scripts/inema-traduz`, nunca
  traduzindo "de cabeca" nem por API. Dentro de um Codex isolado (`exec -s workspace-write`) ligue a rede
  (`-c sandbox_workspace_write.network_access=true`); o tradutor se vira com a pasta da conta (10/12/2026).
- **Verificar os tres:** mesma contagem de tags (`<div`, `<section`, `<li`) que o PT, nenhuma palavra
  PT sobrando (`grep -E "ção|não| você"`), imagens carregando em `en/` e `es/`, seletor navegando
  entre os tres, sem rolagem horizontal em 360px.
- **Imagens com texto (banner):** desde 2026-10-01, **um banner por idioma** (o usuario reclamou
  do texto em PT nas paginas EN/ES). Gere com `--lang en|es` e `--saida <nome>-<lang>`, passando
  os textos ja traduzidos: `banner-en.jpg`, `banner-es.jpg`, `banner-grade-en.jpg`,
  `banner-grade-es.jpg`. Em `guia/en/` e `guia/es/` aponte `../assets/banner-<lang>.jpg` e
  `../assets/banner-grade-<lang>.jpg`; `README.en.md`/`README.es.md` usam `banner-<lang>.jpg`.
  Sao 6 geracoes por guia (2 estilos x 3 idiomas); rode em paralelo e confira o texto de cada uma.
- **Portal:** o card PT entra pelo `atualiza-portal` normal; as versoes EN/ES entram em
  `portal/src/data/translated-courses.ts` (secao "Versao traduzida" daquela skill).

## Regra de repositorio (nao quebrar)

**O guia e UMA pagina em `guia/index.html` DENTRO do repo do PROPRIO projeto — nunca um repo separado.**

- **Padrao de local: pasta `guia/`.** O guia mora em `guia/index.html` (com `guia/assets/` ao lado), **nao na raiz** — a raiz fica pro app/codigo/README do projeto. Isso deixa o guia coexistir com o app e torna a deteccao deterministica: `https://inematds.github.io/<repo>/guia/`.
- **Nao crie um repo so pro guia** (nada de `projeto-guia`, `projeto-landing`). **Nao crie 2 repos.** O guia mora dentro do repo do projeto, ao lado do codigo.
- **Nome do repo remoto = nome da PASTA LOCAL do projeto**, a menos que o usuario diga explicitamente outro nome. Ex.: pasta `~/projetos/videosavatar` → repo `inematds/videosavatar` (NAO `videosavatar-guia`).
- Se a pasta local ainda nao e um repo git, `git init` **nela mesma** e cria o remoto com o nome dela (`gh repo create inematds/<nome-da-pasta> --source=. ...`). Se ja e um repo, so adiciona `guia/index.html` e publica — nao clone/crie outro.
- GitHub Pages serve da **raiz** do repo (branch `main`, `/`); como o guia esta em `guia/`, a URL do card no portal e `https://inematds.github.io/<nome-da-pasta>/guia/`.
- **Compatibilidade (migracao A):** guias antigos publicados na **raiz** (`https://inematds.github.io/<repo>/`) continuam validos — nao migre em massa. O padrao `guia/` vale para guias **novos** daqui pra frente.

## Fluxo

1. **Reuna o conteudo do projeto.** Antes de escrever, junte: nome + emoji do projeto, uma frase-pitch, o **texto breve "o que e"** (3-5 frases simples — ver regra acima), o ganho (antes x depois), 2-3 situacoes do dia a dia de um leigo, como funciona por analogia, o pedido para colar na IA, a prova, as perguntas comuns e a URL do repo GitHub. Pre-requisitos, comandos reais, arquivos e testes vao para o README ("Instalação técnica"), nao para o guia. Leia o README/docs do projeto se existirem — nao invente recursos; descreva o que existe.
2. **Copie o modelo vigente** (`~/projetos/confere-link/guia/`: `index.html`, `en/`, `es/`), nunca o antigo `assets/historico/template-v1-antigo.html`. Ele traz o CSS, o nav INEMA, o seletor de idioma e o esqueleto v2. **Nao reescreva o CSS.** Troque o conteudo, as imagens e os links; a quantidade de passos, partes e perfis segue o projeto.
3. **Preencha as secoes** (veja "Estrutura" abaixo). Remova secoes que nao se aplicam; nunca remova o nav nem o footer.
4. **Banners (padrao desde 2026-10-01: DOIS estilos em todo guia).** Gere com `assets/gerar-banner.sh` (ver secao "Banner hero" abaixo): `--estilo live` → `banner.jpg`, que vai no `<figure>` da hero E no topo do README; e `--estilo grade --saida banner-grade` → `banner-grade.jpg`, que abre a secao Como funciona (`#passos`), como no modelo. **Os dois sao arte do Codex pelo script; nunca desenhe banner com PIL/ffmpeg** (Cabe no orcamento, 10/12: tres caixas "1 2 3"); se o Codex falhar, pare e avise o Nei. Os 6 cartoes do grade mostram o que a pagina entrega (para leigo), nao so os scripts. Se o usuario pedir mais, acrescente `--estilo opus --saida banner-opus` em outra secao. Se falhar, o `<figure>` usa `assets/hero.png` (a imagem crua da capa — tambem gerada pelo Codex desde 2026-09-21).
5. **Imagens (opcional).** Se houver imagens de exemplo, gere versoes leves (`ffmpeg -i fonte.png -vf scale=760:-1 -q:v 4 guia/assets/x.jpg`) numa pasta `guia/assets/` ao lado do `guia/index.html` (referencie-as no HTML como `assets/x.jpg`, relativo ao guia). Se nao houver, troque o `<figure>` do hero por nada ou por um bloco de codigo.
6. **Salve** o guia em **`guia/index.html`** no repo do PROPRIO projeto (e `guia/assets/` ao lado) — ver "Regra de repositorio" acima. Nunca num repo separado so pro guia.
7. **Traduza** o guia para `guia/en/` e `guia/es/` (veja "Tres idiomas" acima) — obrigatorio.
8. **Referencie o guia no README** (veja "Referencia no README" abaixo), nos 3 READMEs — obrigatorio.
8a. **Pronto para revisar (Nei, 20/11/2026): o autor confere antes de gastar o revisor.** 34 de 48 reprovações com persona tinham causa que o autor via sozinho.
   - Rode `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py <repo>`. O que ele barra e o que fica só para o revisor está em `references/inventario-conferencias.md`. Saiu 1 → corrija antes; não chame o revisor. PRONTO não quer dizer bonito: o print ainda é obrigatório.
   - **Compare com o modelo pelo print** (Nei, 09/12/2026: "a página funciona e segue o padrão?" são duas perguntas; 10/12: o banner falso passou porque ninguém olhou): `chromium --headless --window-size=1366,5200 --screenshot=~/tmp-prints/<repo>-1366.png file://…/guia/index.html` e o mesmo em 420 px, lado a lado com o print do `confere-link`. Topo e sequência das seções iguais na forma; só o conteúdo muda.
   - Escreva no seu rascunho (não no pedido do revisor) um trecho da página que prove cada item, ou o item não está pronto:
     1. o teste da chamada: hero + título fazem a persona parar, pela dor ou pelo desejo, e dizem o nome do método;
     2. cada termo explicado no 1º uso;
     3. antes do passo 1, o que precisa ter, o custo (valor e data) e o sistema testado;
     4. cada promessa da hero aponta o passo que a cumpre.
   - Percorra o "Como começar" como a persona, do primeiro clique ao resultado prometido. Pagina com comando para copiar: `python3 ~/.claude/skills/formato-curso-v73/scripts/conferir-aluno.py <repo>` tem de sair PRONTO.
   - Teste rápido do que a página promete:
     - **app:** clique em cada botão principal: abrir → usar → fechar, concluir → desmarcar, em 360 px e pelo teclado;
     - **kit:** rode a suíte e diga no README os casos que ela cobre;
     - **vídeo:** um quadro por cena contra a fala.
   - Rolagem horizontal: confira em 360 e 390 px.
8b. **Revisor independente antes de publicar (21/10/2026; regra em `~/.claude/runbooks/revisor-independente.md`).** O `~/projetos/wifi/scripts/revisor.sh --autor <quem escreveu> -i <prints>` (cruzado em todo projeto; sem cota do Codex cai no Claude e avisa com saída 3, Nei 22/12/2026) ou, na falta dele, um `Agent` `general-purpose` NOVO (nunca `fork`, nunca quem escreveu) recebe só o modelo do runbook: persona (alguém que nunca viu o projeto e quer usá-lo hoje), a especificação (o que o projeto faz, 1–3 linhas do README), o caminho `guia/index.html` + captura em 390 px, os prints lado a lado com o modelo (runbook, item 4a: banners, animação própria, topo, sequência) o texto do pedido do Nei na especificação, e esta lista fixa (as 4 perguntas do Nei, oferta/imagem/pedido/promessa, já vêm no modelo do runbook): (1) dá para começar sem saber programar, e não sobrou nenhum comando ou termo técnico na página (os comandos do README rodam do zero)?; (2) recurso descrito que não está no repo; (3) termo sem explicação; (4) link quebrado ou placeholder `{{…}}`. Sem notas do autor no pedido. Defeito → corrige e pede só a CONFERENCIA (runbook, item 6): os defeitos apontados e o que mudou. EN/ES: uma conferencia cada, depois do PT aprovado. Registre: `python3 ~/projetos/wifi/scripts/revisor-nota.py registra --fluxo guia --item <repo> --quem revisor --veredito … --nota …` (e `--quem dono` quando o Nei julgar).
9. **Trava antes do push (Nei, 09/12/2026):** só publique com `pronto-para-revisar.py` saindo 0 nas 3 línguas e o revisor aprovado. Saiu 1 = não há push, nem por pressa nem por pedido vindo do bot (v3) ou do Codex: o padrão é um só.
   **Publique no GitHub Pages** (veja "Publicar" abaixo).
10. **Verifique** que as 3 URLs (`/guia/`, `/guia/en/`, `/guia/es/`) respondem 200 e que o nav tem o link INEMA.CLUB.
11. **Portal e Telegram, sem perguntar (Nei, 23/12/2026):** card pela skill `atualiza-portal` (com EN e ES) e tópico pela `postar-telegram`, no grupo do assunto. Só fica de fora se o Nei disser que não; grupo citado por ele vence.

## Referencia no README (obrigatorio)

Sempre que gerar `guia/index.html`, adicione (ou atualize) no **`README.md`** do
proprio projeto um link para o guia publicado. Assim quem chega pelo repo acha a
pagina de uso.

- Se ja existir um `README.md`, insira uma linha/secao proxima ao topo apontando
  para a URL do Pages: `https://inematds.github.io/<nome-da-pasta>/guia/`.
  Nao duplique se ja houver o link; atualize a URL se estiver diferente.
- Se **nao** existir README, crie um minimo com titulo do projeto + a linha do guia.
- **Banner no topo do README (padrao):** se `guia/assets/banner.jpg` existe, a primeira
  linha depois do `# titulo` e o banner clicavel apontando pro guia:
  `[![<titulo>](guia/assets/banner.jpg)](https://inematds.github.io/<nome-da-pasta>/guia/)`.
- **README trilingue:** `README.md` (PT) + `README.en.md` + `README.es.md`, mesmo conteudo. A linha
  logo abaixo do titulo em cada um e o seletor:
  `**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**`.
  No EN/ES o link do guia aponta pra `.../guia/en/` e `.../guia/es/`.
- **Texto "o que e" (obrigatorio):** logo apos o banner e o seletor de idioma, a secao `## O que é` com o mesmo paragrafo do `#resumo` do guia.
- Formato sugerido:

  ```markdown
  ## 📖 Guia de uso

  Guia completo (landing + passo a passo): **https://inematds.github.io/<nome-da-pasta>/guia/**
  ```

## Invariantes de design (nao quebrar)

Estes elementos sao a identidade do padrao — mantenha sempre:

- **Acento ambar** `#E2A23B` (`--amb`) como cor primaria; **sky** `#38bdf8` (`--sky`) so para o link INEMA.CLUB.
- **Nav INEMA**, identico em qualquer pagina: `logo ambar (emoji + nome)` + separador `|` + **`INEMA.CLUB` em sky** (`target="_blank"` → `https://inema.club`) + separador `-` + **`PRO` em dourado/prateado** (`target="_blank"` → `https://inema.pro`) + itens de secao + **theme toggle** (🌙/☀️, preferencia salva no `localStorage`) + botao GitHub. Os links **INEMA.CLUB e PRO no nav sao obrigatorios** (mesmo padrao do formato-curso v1/v2).
- **Cor do PRO**: variavel `--pro` — `#cbd5e1` (prateado) no dark (`:root`), `#b45309` (dourado) no light (`body.light`). Classe `.pro` no topo (ja no modelo `confere-link`, ao lado de `.inema`).
- **Light/dark** via `body.light` sobrescrevendo as variaveis CSS — nunca hard-code cores fora das variaveis.
- **Fontes Google**: Sora (titulos), Inter (corpo), JetBrains Mono (codigo).
- **Responsivo**: o template ja colapsa grids e esconde itens de secao no mobile. Mantenha.
- **Self-contained**: tudo inline (CSS + JS no proprio `guia/index.html`). So as imagens em `guia/assets/` sao externas (referenciadas como `assets/...`, relativo ao guia). Isso e o que faz funcionar em GitHub Pages sem build.
- **Animacao (efeito interativo, demo animada, hero com movimento):** antes de escrever ou pedir o
  codigo, monte o prompt pelo molde `references/animacao-prompt.md` (Aparencia com valores exatos,
  Movimento numerado com ms, Regras: um loop rAF pausado fora da tela, nunca capturar rolagem,
  `prefers-reduced-motion` com estado final parado, modo demonstracao com cursor fantasma). (2026-10-07)

## Publicar no GitHub Pages (via GitHub Actions)

> ⚠️ **NAO use o build "legacy" (Deploy from a branch).** A fila legacy do GitHub Pages **trava** (builds presos em `building` por horas/dias; o passo de deploy retorna `##[error]Deployment failed, try again later.`). Publique por **GitHub Actions** (`build_type=workflow`): o `upload-pages-artifact` **nao roda Jekyll**, entao `{{ }}` sobe **literal** (sem depender de `.nojekyll`), o deploy tem fila propria + logs visiveis, e nao empanca junto com os builds legacy.

GitHub Pages no plano gratuito **so funciona em repo publico**. Passos (via `gh`):

```bash
cd <repo>

# 1. garanta que nao ha segredos versionados
git grep -nIiE "api[_-]?key|secret|password|token|bearer " -- . | head

# 2. NAO deixe placeholder do template sem preencher
git grep -nE "\{\{[A-Z_]+\}\}" -- guia index.html 2>/dev/null && echo "!! placeholders soltos — preencha antes" || echo "ok"

# 3. workflow de deploy estatico (path:'.', serve da raiz — guia fica em .../<repo>/guia/)
mkdir -p .github/workflows
cat > .github/workflows/pages.yml <<'YML'
name: Deploy static site to Pages
on:
  push: { branches: [main, master] }   # cobre repos com branch default master
  workflow_dispatch:
permissions: { contents: read, pages: write, id-token: write }
concurrency: { group: pages, cancel-in-progress: false }
jobs:
  # build e deploy SEPARADOS (25/11/2026): num job só, em repo novo, o deploy-pages não achava o artefato
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v4
        with: { path: '.' }
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment: { name: github-pages, url: "${{ steps.deployment.outputs.page_url }}" }
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
YML
touch .nojekyll   # cinto+suspensorio: inofensivo; cobre se alguem voltar pro legacy

# 4. commit + push (add -A cobre guia/, raiz/migracao A, .nojekyll e .github/)
git add -A && git commit -m "site: landing + guia (GitHub Pages via Actions)" && git push

# 5. repo publico (confirme com o usuario antes — e uma acao de publicacao)
gh repo edit <owner>/<repo> --visibility public --accept-visibility-change-consequences

# 6. aponta o source do Pages pro GitHub Actions (IDEMPOTENTE: POST cria; se ja existe, PUT)
gh api -X POST repos/<owner>/<repo>/pages -f build_type=workflow 2>/dev/null \
  || gh api -X PUT  repos/<owner>/<repo>/pages -f build_type=workflow

# 7. acompanhe o run e pegue a URL
gh run list --repo <owner>/<repo> --limit 3
gh api repos/<owner>/<repo>/pages -q .html_url   # -> https://<owner>.github.io/<repo>/  (guia em .../<repo>/guia/)
```

**Se ja havia um build legacy preso** (`gh run list` mostra "pages build and deployment" em `queued`/`in_progress` ha muito tempo, ou `.../pages/builds/latest` em `building` com `duration:0`): cancele-o (`gh run cancel <id> --repo <owner>/<repo>`) e mude pro Actions (passo 6). Enquanto houver deploy legacy preso, os novos falham com "Deployment failed, try again later" — **empty-commit NAO resolve**, so enfileira outro build travado.

**Importante:** tornar um repo privado em publico e uma acao de publicacao (vira mundo-visivel, pode ser indexado). **Confirme com o usuario** e **verifique que nao ha segredos** antes. O primeiro run leva ~1 min; ate la a URL pode responder 404.

Para verificar o conteudo publicado quando `curl` estiver bloqueado no ambiente, use `fetch` dentro de uma ferramenta de execucao de codigo (ex.: context-mode `ctx_execute`), nao Bash inline.

## Checklist final

0. `pronto-para-revisar.py` PRONTO nas 3 linguas E prints de 1366/420 px conferidos ao lado do modelo (banners sao arte, cada parte com animacao propria).
1. Nav tem logo ambar + **INEMA.CLUB em sky** (`target="_blank"`) + **PRO em dourado(claro)/prateado(dark)** (`target="_blank"` → `https://inema.pro`) + theme toggle + GitHub.
2. Toggle dark/light funciona e salva preferencia.
3. Footer tem **INEMA.CLUB**.
4. **Guia sem parte tecnica** (nenhum comando/arquivo/config na pagina, menos o mapa `#custos`, que todo projeto com IA ou API tem); tem `#comecar` com o pedido para colar na IA e botao "Copiar"; o README tem `## Instalação técnica` com **comandos reais** do projeto.
5. So o que existe no projeto e descrito (sem features inventadas).
6. `guia/index.html` + `guia/assets/`; **deploy via GitHub Actions** (`.github/workflows/pages.yml` + `build_type=workflow`) — NAO legacy. `.nojekyll` na raiz por garantia. Nenhum `{{PLACEHOLDER}}` solto no HTML.
7. Pages no ar (HTTP 200, run do Actions verde) e repo publico (com consentimento + sem segredos).
8. **README do projeto tem link para o guia** (`https://inematds.github.io/<nome-da-pasta>/guia/`).
9. **Tres idiomas:** `guia/en/index.html` e `guia/es/index.html` existem, respondem 200, seletor PT/EN/ES navega entre os tres (com `a.on` certo), imagens carregam, zero texto PT sobrando; `README.en.md` e `README.es.md` existem e os 3 READMEs tem o seletor de idioma.
10. **Texto breve "o que e":** secao `#resumo` preenchida logo abaixo da hero (3-5 frases simples, sem `{{RESUMO}}` sobrando) nas 3 linguas, e `## O que é` / `## What it is` / `## Qué es` nos 3 READMEs.

## Capa oficial + imagem hero — SEMPRE gerar (via skill `capa-inema`)

**Invoque direto, não por linguagem natural** — rode o comando abaixo (ou
`Skill(skill="capa-inema", args="<repo>")`), sem descrever o pedido em prosa.

Rode isto **antes** de escrever `guia/index.html`. A capa continua obrigatoria (o portal e
o PRO leem `capa/capa.png`). O `hero.png` que sai junto e o **fallback** da hero: desde
2026-09-14 a hero usa o **banner promocional** (secao seguinte); so use `hero.png` no
`<figure>` se o banner falhar. Nunca invente SVG ilustrativo nem troque por bloco de codigo.

```bash
node ~/.claude/skills/capa-inema/assets/gerar-capa.cjs --repo <pasta-do-repo> \
  --title "<título do projeto>" --cat "<categoria>" \
  --save-raw <pasta-do-repo>/guia/assets/hero.png --gerador auto
```

Isso grava **duas coisas na mesma chamada** (uma única geração de imagem, sem desperdiçar
uma segunda chamada ao gerador):
- `<repo>/capa/capa.png` — a capa oficial do catálogo (com marca/título por cima).
- `<repo>/guia/assets/hero.png` — a MESMA imagem, sem texto, pra usar no `<figure>` da
  hero da própria página de guia (o template já referencia esse caminho).

- **Layout default = `split`** (texto à esquerda + imagem à direita). Se o usuário pediu **"capa fb"** (full-bleed), acrescente `--layout fb`.
- **A arte da capa/hero sai do Codex CLI (`image_gen`)** (`--gerador auto`, o default da engine; Nei,
  22/12/2026). Se ele falhar, entra so a reserva escolhida no painel (`INEMA_IMAGEM_RESERVA`); sem
  reserva o comando para com erro: PARE e avise o Nei. O inemaimg/flux2-klein nao entra sozinho: so com
  `--gerador flux`, a pedido dele. Custo: uma geracao de imagem na conta OpenAI do Codex.
- Detalhes, opções e uso em lote: skill `capa-inema`.

## Banner hero + README — padrao desde 2026-09-14 (via Codex CLI)

A hero do guia e o topo do README usam um **banner promocional 16:9**. Desde 2026-10-01 o
**estilo padrao e `live`**, igual ao banner "Hoje tem live" do portal: sans geometrica limpa
(tipo Montserrat), contraste de peso extra-bold x thin em branco, a palavra de `--destaque`
enorme em dourado metalico chanfrado, texto a esquerda com filete dourado e cena
de publicidade de impacto a direita (`--sides`; regra V18 do kit: luz de estudio limpa, cor viva do tema, nunca banho ambar), `INEMA.CLUB · inematds.github.io/<repo>`
discreto no canto. **Segundo banner obrigatorio:** `--estilo grade --saida banner-grade` —
layout classico (titulo no topo centralizado, fileira de 6 cartoes com objetos 3D dourados,
faixa `INEMA.CLUB · ...` embaixo) com a tipografia e a imagem do live (dourado fotografico,
sem neon azul); abre a secao Como funciona (`#passos`), como no modelo. Terceiro, opcional: `--estilo opus` (como o banner do claude-opus55: titulo
dourado metalico limpo + tiles com icones). **Nunca** fonte "de jogo" (condensada, inflada,
cartunesca, dourado+ciano no titulo) — padrao antigo, reprovado pelo usuario. Exemplo do
padrao novo: `inematds/dot`. E gerado pelo **Codex CLI** (`codex exec` +
`image_gen`), porque ele escreve texto em portugues corretamente — o flux2-klein nao, por
isso a capa continua sem texto. **A capa do catalogo NAO muda** (segue `capa-inema`).

Rode **depois** da capa e **antes** de escrever o `guia/index.html`:

**Antes, a orientação (Nei, 26/12/2026):** título, destaque, subtítulo, linha, tiles e cena NÃO são escritos pela sessão.
Rodar `assets/orientar-banner.sh <pasta-do-repo>/guia/index.html > orientacao.json` (modelo e esforço em `INEMA_BANNER_MODELO` /
`INEMA_BANNER_EFFORT` do `modelos.env`), conferir os fatos e passar os valores abaixo. EN/ES: traduzir pelo `inema-traduz`.

```bash
bash ~/.claude/skills/projetos-landing-guia/assets/gerar-banner.sh \
  --repo <pasta-do-repo> \
  --title "<TITULO CURTO EM CAIXA ALTA>" \
  [--destaque "<PALAVRA DO TITULO EM DOURADO; default: a ultima>"] \
  --sub "<SUBTITULO / PROMESSA>" \
  --line "<uma frase de apoio>" \
  --tiles "<4 a 6 legendas separadas por virgula, tiradas das secoes do guia>" \
  [--sides "<cena/objeto 3D da direita (live) ou elementos laterais (opus)>"] \
  [--estilo live|opus] [--selo "<NomeDoProjeto>"] [--dry-run]
```

- `--selo "Nome"` (inema-design V11, 13/10/2026): quando o banner cita o projeto/produto,
  escreve o nome em azul (`#3B9EFF`, Sora) acima do titulo. Se o nome ja esta no `--title`,
  o selo e pulado. Banner pronto sem o script: `python3 assets/selo-banner.py <img> "Nome" --titulo "<titulo>"`.

- `--dry-run` so imprime o prompt montado (nao gera nem gasta credito).
- No `live`, `--tiles` vira uma linha discreta de rotulos (sem caixas); prefira titulo curto
  (2-3 palavras) com uma palavra forte de destaque.

- Saida: `<repo>/guia/assets/<saida>.jpg` (1400px, JPG leve; default `banner`). O modelo ja
  aponta `assets/banner.jpg` na hero e `assets/banner-grade.jpg` no topo de `#passos` (EN/ES usam `../assets/`). Rode o script duas vezes com os mesmos textos:
  ```bash
  G=~/.claude/skills/projetos-landing-guia/assets/gerar-banner.sh
  bash $G --repo <repo> --title ... --sub ... --line ... --tiles ...                       # live -> banner.jpg
  bash $G --repo <repo> --title ... --sub ... --line ... --tiles ... --estilo grade --saida banner-grade
  ```
  No `grade`, `--sub` pode ser mais longo e `--tiles` deve ter 6 itens (viram cartoes).
  Depois repita os dois com `--lang en --saida banner-en` / `--saida banner-grade-en` (e `es`),
  com `--title/--sub/--line/--tiles` traduzidos.
  **Paleta (os dois estilos):** contida como no "Hoje tem live" — preto/grafite e branco, dourado
  so como acento (destaque, filete, poucos pontos de luz). Nada de tudo dourado e saturado.
  **Cena (V18 do kit, 30/11/2026):** publicidade de impacto, nao retro: heroi nitido, luz de estudio com
  contraluz, cor viva que varia com o tema; nunca a cena inteira lavada de ambar/laranja/sepia.
  Exemplo dos dois: `inematds/dot`.
- **README:** logo abaixo do `# titulo`, insira `[![<titulo>](guia/assets/banner.jpg)](<url do guia>)`.
- **Confira a imagem** (Read no arquivo) antes de publicar: o Codex acerta o texto principal,
  mas pode inventar frases decorativas pequenas nas bordas. Se algum texto principal saiu
  errado, rode de novo ajustando `--title/--sub/--tiles`.
- **Fallback:** o script sai com 1 e nao cria arquivo se o `codex` nao existir ou a geracao
  falhar. Nesse caso troque o `<figure>` pra `assets/hero.png` (a imagem crua da capa) e nao
  ponha banner no README.
- **Custo:** uma geracao de imagem na conta OpenAI do Codex por chamada (autorizado pelo
  usuario em 2026-09-14 como custo padrao por guia).
- Exemplo real: `inematds/agente-claude-codex` (guia + README).
