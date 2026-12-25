# Padrão de guia v2 (Nei, 27/11/2026: "gostei, agora documente o padrão da mudança"; "vale a partir de agora")

**Este é o v2.0** (nome dado pelo Nei em 25/12/2026, quando nasceu o v2.1). **Desde 25/12/2026 todo guia novo segue também o
`padrao-guia-v2.1.md`**, que muda as partes; o resto deste arquivo vale nos dois. Página inteira guardada em `assets/modelos/v2.0/`. As regras de cor e imagem do v2.1 valem aqui também.

Vale para todo guia novo e para todo guia que for mexido a partir de 27/11/2026. Quando conflitar com regra
mais antiga do SKILL.md (ordem de 17/11, "O ganho", "No seu dia", nav antiga), **vale este arquivo**.

**Modelo vigente (desde 09/12/2026):** `inematds/confere-link` → `guia/index.html` (PT), `guia/en/`, `guia/es/`.
Não copie do antigo `assets/historico/template-v1-antigo.html` nem do `espera-sem-voce` (o primeiro está desatualizado; o segundo tem o banner
centralizado e não tem hreflang, e espalhou esses dois defeitos para os guias de 07/12). O esqueleto abaixo é
conferido por `~/projetos/wifi/scripts/pronto-para-revisar.py` (funções `estrutura` e `itens_1012`).

## Itens que não saem (conferidos pela trava desde 10/12/2026)

A "nav antiga" que este arquivo substitui é a lista de itens de seção do topo, não a marca INEMA. Continua obrigatório
(Nei, 10/12/2026: pare-e-pense-2027 e cabe-no-orcamento saíram do Codex sem estes itens e passaram na trava):
1. **Topo:** logo do projeto | **INEMA.CLUB** (`https://inema.club`) - **PRO** (`https://inema.pro`), como no modelo. (confere: pro)
2. **Tema claro/escuro** com a escolha salva no `localStorage`. (confere: tema)
3. **Na prática (`#comecar`):** card "Onde baixar?" com o link do repositório `https://github.com/inematds/<repo>`. (confere: repo)
4. **As partes (seção entre `#passos` e `#importantes`):** animação à esquerda em cada faixa (loop
   `requestAnimationFrame`, Pausar/Repetir; molde em `animacao-prompt.md`) e **tabela de comparação no fim**.
   (confere: partes, animacao, tabela). A animação ilustra aquela parte com os dados dela, nunca o mesmo molde
   repetido em todas (Pare e pense, 10/12: 5 perguntas com as mesmas 3 caixas acendendo).
6. **Banners são artes, não caixas:** `banner(-en|-es).jpg` e `banner-grade(-en|-es).jpg` em 16:9, ≥ 1200 px, feitos
   pelo Codex `image_gen` no estilo dos banners INEMA (título no topo + fileira de cartões com os tópicos + faixa
   INEMA.CLUB), como em `anthropic-89` e `pare-e-pense-2027`. Nunca desenhar com PIL/ffmpeg (Cabe no orçamento,
   10/12: três caixas "1 2 3" em 1280x400). Se o Codex image_gen falhar, PARE e avise o Nei. (confere: banners)
5. **MEDIDO (`#prova`):** por enquanto só aviso; a decisão de barrar é do Nei. (aviso: prova)

7. **Corpo com as peças do modelo** (Nei, 12/12/2026: os 5 guias da série Astra saíram do Codex com o CSS do modelo e o
   corpo inventado, e passaram na trava). A quantidade de itens segue o projeto; a forma de cada seção não muda:
   foto em cada perfil de `#quem` (confere: quem); cada passo diz quem faz (Você / A IA / O programa) e o "Por quê"
   (confere: passos); questões numeradas em `#importantes` (confere: questoes); `#comecar` com a lista de passos e o
   pedido com botão de copiar (confere: pratica); perguntas em `<details>` (confere: faq); fecho com pergunta de
   verdade + "grátis no inema.club" (confere: fecho); rótulo grande (`kicker`) nas seções (confere: rotulos).

8. **QUANTO CUSTA (`#custos`, D40, 22/12/2026; o nome é da D43)**, entre `#importantes` e `#precisa`: tabela por etapa com a variável que
   escolhe o modelo, nunca o nome do modelo. Projeto sem IA e sem API: `#quanto-custa`, sem tabela, com `<!-- SEM-IA: motivo -->`.
   (confere: custos)
   **A RESPOSTA VEM PRIMEIRO (D43, 24/12/2026):** a seção se chama "Quanto custa" e abre dizendo o que é grátis e o que a
   pessoa paga ou precisa já ter; a mesma resposta vai em `## Quanto custa` nos 3 READMEs. (confere: preco)

   **O QUE VEM NO KIT (`#kit`, D41, 23/12/2026)**, entre `#precisa` e `#comecar`, e a mesma lista no README (`## O que vem
   no kit`), nos 3 idiomas: um item por peça que a pessoa recebe, com o nome e para que serve. Só o que está no repo.
   Projeto só de leitura, sem kit: `<!-- SEM-KIT: motivo -->` no lugar da seção. (confere: kit)

   **O PROPÓSITO TEM NOME (D42, 23/12/2026):** o rótulo do `#resumo` é "Para que serve este kit" (projeto só de leitura:
   "Para que serve este guia"), e a lista do `#kit` abre com "Este kit serve para…", no guia e nos READMEs. (confere: proposito)

9. **EN e ES IGUAIS AO PT (22/12/2026)** no que não se traduz: nome e link do projeto, opções e scripts dos comandos; o
   README e o PLAYBOOK levam à versão do idioma da página. A resposta do kit aparece como ele responde de verdade, com o
   aviso de que é em português. (confere: idiomas)

10. **O QUE TINHA VALOR NA ORIGEM NÃO SOME (D44, 25/12/2026).** Guia feito de uma fonte (refazvideo, vídeo, artigo) tem o mapa
   `~/projetos/output/<repo>-guia/ORIGEM.json`, escrito ANTES do foco: cada parte da fonte, o tempo que ela ocupa, onde entrou
   (`destino` = id no guia, `prova` = nomes e números que aparecem lá, nos 3 idiomas). Comparação de 3 ou mais itens na origem
   = tabela à vista no guia (`compara`). Parte só sai se for falsa, repetida ou proibida, com o motivo; com 10% ou mais da
   fonte, só com o sim do Nei. "Outro projeto cobre" → resumo com link. "Número duvidoso" → conferir, corrigir ou escrever
   "não confirmado". O mapa cita a fonte: nunca vai para o repo público. Formato: `wifi/scripts/cobertura_origem.py`.
   (confere: origem)

11. **FORMATO 2.1 (25/12/2026).** Página com `<meta name="guia-formato" content="2.1">` segue o `padrao-guia-v2.1.md`: cada parte com
   resposta, imagem, desenho para mexer, Como fazer com título forte, pergunta, Mais fundo e Guarde isto (a peça que não serve sai com
   `SEM-…: motivo`); quantas partes o assunto tiver, a partir de 1; até 430 palavras à
   vista por parte; Como fazer e Quanto custa em seção própria. Página sem o marcador é v2.0 e não muda. (confere: formato21)

**Guia novo começa pelo comando**, não por cópia à mão:
`python3 ~/.claude/skills/projetos-landing-guia/assets/novo-guia.py <repo>` cria o corpo com todas as peças e um
`{{TROCAR: …}}` em cada texto; `--monta` gera o PT; `--idiomas` traduz e monta os três.

Leia o `SKILL.md` e este arquivo **inteiros** (sem `rg`/`sed` por trechos) antes de escrever: as duas sessões de
10/12 leram em pedaços e pularam essas regras. Comece copiando o modelo e troque só o conteúdo.

## Por que mudou

O guia antigo contava a mesma história 4–5 vezes ("em uma frase", "o ganho", "no seu dia", "um dia por
horário"), tinha título de 20+ palavras com o nome no meio e a ação lá embaixo (~4.000 palavras). Duas análises
independentes (Fable e Astra) e três rodadas com o Nei chegaram a este formato (~2.500 palavras).
Comparação antes × depois: `~/projetos/output/explica-tYBXBUG0g0g/analise/espera/comparar/`.

## O teste dos 5 segundos (topo)

Lendo só o topo, a pessoa sabe: o que é, se é para ela, o que ganha, o que faz agora.

## Ordem da página

1. **Topo (hero), grade 2×2:**
   - esquerda em cima: **nome forte** (ex.: `VIGIA` grande na cor do banner + nome do kit menor ao lado),
     **título de 3 batidas** (frases curtas de quem faz o quê; a última em amarelo — ex.: "Você sai da tela. A IA
     termina. O aviso chega."), e o **resumo** (≤ 60 palavras: a dor, o que você faz, o que ele faz, o resultado), **sem negrito** (Nei, 27/11/2026, edita-conversando: "o resumo abaixo poderia ser sem negrito"; o destaque fica só na manchete);
   - direita em cima: **`banner.jpg`** (a imagem padrão com o nome), com o **topo alinhado ao topo do nome** (CSS `.hero .f2{align-self:start}`, nunca `center`; Nei, 27/11/2026, apps-do-claude: "a imagem da direita ao lado tem alinhar no topo");
   - **título de 3 batidas = frases completas** que se entendem sozinhas (sujeito + o quê + sobre o quê). Reprovado: "O Claude virou app. Você não precisa de trinta. O filtro deixa os que trabalham por você." (Nei: "o q quer dizer"). Aprovado no lugar: "As páginas que o Claude faz agora viram app no seu computador. Criar app para tudo vira bagunça. O filtro do app mostra quais valem a pena criar."
   - **…e curtas: cada batida em UMA linha no computador (≤ ~30 caracteres, 3–6 palavras), o título inteiro em 3 linhas ao lado do banner** (Nei, 27/11/2026, triagem-do-claude: "olha como ficou feio a manchete… não podemos ter assim"). Reprovado: "A Anthropic lançou doze novidades no Claude em duas semanas. Quem tenta testar tudo acaba não testando nada. A triagem das novidades mostra as três que valem para a sua semana." (8 linhas, buraco embaixo do banner). Aprovado: "Doze novidades no Claude. Você não precisa de todas. A triagem acha as suas três." Completa (dá para entender sozinha) E curta; o fato longo e a dor vão para o resumo logo abaixo. Vale também para EN/ES. Na prática, com a fonte do topo `.manchete{font-size:clamp(1.7rem,3.6vw,2.5rem)}` e no celular `clamp(1.6rem,6.4vw,2.2rem)`, a batida cabe até ~25 caracteres (o `text-wrap:balance` quebra as de 30); guia feito antes de 27/11 com 3.6rem/3.2rem dá 6 linhas mesmo com batida curta (edita-conversando: "a manchete ficou texto").
   - **Conferir pelo print**, não só a rolagem: `chromium --headless --window-size=1366,900 --screenshot=<pasta em ~>/h.png file://…/guia/index.html` (o chromium snap não grava em /tmp) e olhar se o título tem 3 linhas e não deixa buraco ao lado do banner.
   - esquerda embaixo: botão principal = **a ação** ("Copiar o pedido e começar" → `#comecar`) + secundário
     ("Ver os vídeos"), e 3 fatos curtos com ✓ (grátis/sem programar; o que precisa; um número medido);
   - direita embaixo: **`hero.jpg`** (foto sem texto), com o topo alinhado aos botões.
   - celular: título → resumo → botões → fatos → banner → foto (o texto vem antes das imagens).
2. **PARA QUE SERVE ESTE KIT** (`#resumo`; antes da D42, "Em uma frase"): ~60 palavras que explicam o projeto — o desejo em negrito, o que o kit traz,
   as partes que o definem numa lista curta (uma linha cada), a condição de uso ("o computador fica ligado;
   quem sai é você").
3. **PARA QUEM** (`#quem`): "É para você se…" — 2 a 4 cartões com foto (um por público real) (regra das imagens de perfil), 2–3 linhas
   cada e "Usa: <qual parte>".
4. **COMO FUNCIONA** (`#passos`): abre com `banner-grade.jpg` largo + uma **linha divisória com respiro**; os
   passos **um abaixo do outro** (quantos o processo tiver, de 2 a 7), todos com a mesma forma (número, título, quem faz — etiquetas Você / A IA /
   O programa —, "Por quê"). Sem animação aqui se a mesma animação aparece na seção seguinte.
5. **AS PARTES / OS N JEITOS** (`#jeitos`; o rótulo diz o que o projeto tem: OS 3 JEITOS, AS 3 PERGUNTAS, AS 5 REGRAS…): **cada parte numa faixa própria, animação à esquerda e texto à
   direita** (número, nome, "para quê" em negrito, explicação, analogia "Como no dia a dia", prazos em chips,
   de onde vem). Espaço e linha entre as faixas. **Tabela de comparação no fim**, com pista de arrastar no
   celular. Cada animação aparece **uma vez só** na página.
6. **QUESTÕES IMPORTANTES** (`#importantes`): as dúvidas que travam a decisão, **numeradas** (1, 2…) dentro de
   uma seção só, cada uma com imagem, os blocos de resposta e a analogia (ex.: "E se o trabalho nunca voltar?",
   "Como a IA nova sabe o que já foi feito?").
   Depois dela: **QUANTO CUSTA** (`#custos`, D40 e D43; sem IA, `#quanto-custa`), que abre com a resposta de preço e, em projeto que usa IA ou API, segue com 3 cartões e a tabela
   por etapa que mostra a variável, nunca o modelo. Regras no `SKILL.md`; molde em `r7ex/guia`.
7. **ANTES DE INSTALAR** (`#precisa`): "Você precisa de" × "O kit não promete".
   Depois dela: **O QUE VEM NO KIT** (`#kit`, D41, 23/12/2026), a lista completa do que a pessoa recebe: o que o programa
   faz e o que vem junto (ficha, playbook, exemplo, testes). Molde em `plano-b-da-ia/guia`.
8. **NA PRÁTICA** (`#comecar`): os passos curtos que a pessoa faz (2 a 4) + o **pedido para copiar** (botão Copiar) + 3 cartões:
   "Quer só entender, sem instalar?", "Onde baixar?", "É técnico?" (→ README).
9. **VÍDEOS** (`#video`): só as marcas `<!-- VIDEOS:INICIO -->`/`<!-- VIDEOS:FIM -->`; o `~/projetos/guia-videos` gera as capas com play (o vídeo toca na página ao clicar) em 5 grupos: explicativo, funcionando, o que produz, Shorts e veja também (D37, 15/12/2026).
10. **MEDIDO** (`#prova`): números grandes com a fonte e a data; nada sem medição.
11. **PERGUNTAS** (`#perguntas`): FAQ em `<details>`.
12. **Fecho:** pergunta de verdade + "grátis no inema.club, direto na internet" + botão para o pedido.

## Regras de forma

- **Cada seção abre com um rótulo grande** (Sora 800, caixa alta, amarelo, traço embaixo): PARA QUE SERVE ESTE KIT,
  PARA QUEM, COMO FUNCIONA, OS 3 JEITOS, QUESTÕES IMPORTANTES, ANTES DE INSTALAR, NA PRÁTICA, VÍDEOS, MEDIDO,
  PERGUNTAS — e o `h2` com a frase logo abaixo. Dividir bem as partes.
- **Imagens padrão do projeto nunca saem:** `banner.jpg` e `hero.jpg` no topo, `banner-grade.jpg` em Como
  funciona, fotos dos perfis, imagens das questões.
- **A quantidade segue o projeto, nunca a referência (Nei, 27/11/2026: "o como funciona pode variar (hoje é fixo 4), mesma coisa triagem").** Passos do Como funciona, partes/jeitos, perfis, questões importantes e passos do Na prática: conte o que o projeto tem de verdade e use esse número (o h2 diz o número certo). Nunca esticar para 4 nem cortar para 3 só porque o guia de referência tem assim; nunca inventar passo ou parte para fechar a grade. A forma de cada item (número, título, quem faz, por quê; faixa com animação) é que é fixa.
- **As partes que definem o projeto nunca saem** (ex.: os 3 jeitos); o topo vende uma, o meio explica todas.
- **Animação/fluxo:** os diagramas animados do projeto (um loop rAF, pausa fora da tela, botão Pausar/Repetir,
  `prefers-reduced-motion` = estado final parado). Fluxo em diagrama é bem-vindo onde ilustra melhor que texto
  (a evoluir para modelos que ajudem a compreender).
- **Cada coisa dita uma vez.** Saem: "O ganho" com antes/depois, "Como isso muda o seu dia", dia por horário,
  "Três sistemas que rodam todo dia" (a origem vai dentro de cada parte), números sem fonte.
- **Menu do topo:** só as seções de decisão (ex.: 3 jeitos · Questões · Na prática · Vídeos · Medido) + idiomas.
- **Jargão:** termo técnico só com a explicação ao lado (ex.: "o número do pedido com 'continue de onde
  parou' (o comando /job)").
- **Tamanho-alvo:** ~2.000–2.600 palavras com tudo; o topo cabe em uma tela.
- 3 idiomas como sempre (en/es com `banner-en/-es`, `banner-grade-en/-es`, `../assets/`).

## Revisão

Revisor independente (runbook `revisor-independente.md`) com persona leiga e a lista fixa: teste da chamada,
ação principal no topo, números × fonte, repetição/jargão, celular, links/botões, fecho, português.
Nota do revisor e do Nei em `revisor-nota.py`.
