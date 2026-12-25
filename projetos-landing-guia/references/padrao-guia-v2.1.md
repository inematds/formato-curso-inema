# Padrão de guia v2.1 (Nei, 25/12/2026)

É o v2.0 (`padrao-guia-v2.md`) com as partes explicadas a fundo. **Tudo o que o v2.0 manda continua valendo**; aqui está só o que
muda. Modelo: `inematds/ia-sem-dependencia` → `guia/`; cópia em `assets/modelos/v2.1/`.

Pedido que deu origem: "um guia muito completo, fácil de ler e compreender, com visual incrível… o que falta é ter um conteúdo
completo e fácil de absorver".

## Quando usar

**É o padrão de todo guia novo** (Nei, 25/12/2026: "por que não poderiam ser para todos novos" / "mas os níveis podem variar"). O
`novo-guia.py` já cria nele. O v2.0 fica guardado, para quando o Nei pedir (`novo-guia.py <repo> --v2.0`). Guia publicado não muda de
formato sem ele pedir.

**A quantidade e o nome das partes são os do assunto.** Uma, três, sete; níveis, passos, perguntas, regras, jeitos. Os 4 níveis são do
IA Sem Dependência, não do modelo. Conte o que o assunto tem antes de escrever (`--partes N`); nunca estique nem corte para fechar um
número. Com uma parte só, saem a trilha e a tabela "lado a lado", e o `#quem` volta aos cartões "É para você se…".

**A peça que não serve ao assunto sai, com o motivo escrito na parte.** Nunca invente conteúdo para preencher:

| Sai | Quando | Marca |
|---|---|---|
| desenho para mexer | não há escolha com consequência para mostrar | `<!-- SEM-DESENHO: motivo -->` |
| Como fazer | parte só para entender, nada a executar | `<!-- SEM-FAZER: motivo -->` |
| pergunta | não há o que confundir | `<!-- SEM-PERGUNTA: motivo -->` |
| Mais fundo | tudo o que importa já está à vista | `<!-- SEM-FUNDO: motivo -->` |

Resposta, imagem e Guarde isto ficam sempre.

A página se declara no `<head>`: `<meta name="guia-formato" content="2.1">`. É isso que liga a conferência `formato21` da trava.

## Ordem da página (a mesma do v2.0)

resumo → quem → **passos (COMO FAZER)** → jeitos (as partes) → importantes → **custos (QUANTO CUSTA)** → precisa → kit → comecar →
video → prova → perguntas → fecho.

- **Como fazer e Quanto custa são seções próprias, com rótulo grande e h2, e estão no menu** (Nei, 25/12: "como fazer faltou um
  título forte. quanto custa também faltou título forte, ou seja, seções separadas"). Vale o mesmo para "Antes de instalar", "O que
  vem no kit" e "Pegue o kit". O que a pessoa procura pelo título nunca fica dentro de um bloco fechado.
- `#quem` = "Por onde começar": um cartão por parte, com a frase que a pessoa diria, foto do elenco e link para a parte.
- `#passos`: cada passo diz quem faz e o porquê, e termina com "Fazer agora", que abre a parte certa já no Como fazer dela.
- `#video`: o lugar dos vídeos fica guardado com as marcas do guia-videos (`data-gv-secao`), escondido até o primeiro vídeo.
- `#comecar`: o último passo leva de volta às partes.
- Menu também no celular, numa fila que rola de lado.

## As partes (`#jeitos`)

Uma aberta por vez na mesma página, com link próprio (`#parte-1`…), voltar do navegador e busca funcionando. Sem JavaScript,
aparecem todas. Cada `<article class="parte" id="parte-N">` tem, nesta ordem:

1. **Pergunta** como título e a **resposta** em 2 ou 3 frases (`.resposta`), com a imagem da parte ao lado.
2. **Desenho para mexer** (`.lab`): a pessoa troca uma escolha e vê a consequência. Substitui a animação do v2.0. Um por parte,
   nunca o mesmo molde repetido, e só com fato conferido.
3. **COMO FAZER** (`.faca-cab`: rótulo + título forte próprio) e as ações (`.faz`): *você pede* / *aparece* / *se der errado*. O que
   aparece é a mensagem real do programa.
4. **Confira se ficou claro** (`.quiz`): uma situação e três respostas, uma certa (`data-q="ok|…"`). A errada explica por quê.
5. **Mais fundo** (`<details>`): o que é verdade e útil, mas nem todos precisam. É aqui que o guia fica completo.
6. **Como no dia a dia** e **Guarde isto** (`.guarde`): uma frase.

No fim das partes, a tabela "lado a lado".

**Limite: 430 palavras à vista por parte** (o que está fechado não conta). O limite é por parte, não por guia. A trava confere.

## Cor e imagem: a página não muda, a cor vem das imagens

Nei, 25/12/2026: "as imagens e cores podem variar, como sempre fizemos, para não ficar sombrios. só olhar como fazíamos antes" e, quando
a página saiu com uma cor por nível, seções de fundo colorido e cenas em fundo liso vivo: "**não quero colorido assim, apenas comentei
sobre as cores das imagens como antes eram feitas**". Vale também para o v2.0.

- **Página:** preto `#0c0c10` e amarelo, como no v2.0. Nada de cor por parte, fundo colorido de seção ou barra colorida em cartão.
- **Cenas (V18):** estúdio escuro, herói grande, nítido e bem iluminado, contraluz viva que **muda com o tema** (azul, verde, ciano,
  vermelho) e dourado só num detalhe. Reprovado dos dois lados: objeto cinza sem luz de cor (sombrio) e fundo liso colorido (alegre demais).
- **Gente do elenco** (V20), em luz natural, nos cartões de `#quem`.
- **Banner:** cena à direita, título branco (peso forte e fino) com a palavra de destaque em dourado metálico. **Grade:** cena no alto e
  fileira de 6 cartões escuros com borda dourada e ícone de traço. Referências: `plano-b-da-ia`, `confere-link`, `jarvis-v5-intelecto`.
- Confira o print inteiro ao lado do print desses guias.

## Como fazer um guia v2.1

1. `ORIGEM.json` e `FOCO.md`, como no v2.0. Prova que é frase leva uma lista por idioma (`{"PT": […], "EN": […], "ES": […]}`).
2. `novo-guia.py <repo> --partes N` cria o corpo com cada texto marcado; `--monta` e `--idiomas` funcionam como no v2.0. O desenho sai
   sem programar: botões `data-ver` num `.ops[data-grupo]` e um `[data-caso]` por resultado (dois grupos: `data-caso="a+b"`).
   Desenho mais elaborado: veja os quatro do modelo em `assets/modelos/v2.1/`.
3. Traduza também os textos do script, `data-q`, `data-c` e `data-fechada`. A mensagem do programa fica em português dentro de
   `<code>`, com a tradução ao lado.
4. Teste no navegador, nas três línguas: cada opção de cada desenho, a pergunta, o link direto, voltar, Copiar, sem JavaScript, e
   1366, 768, 390 e 320 px sem rolar de lado.
5. `pronto-para-revisar.py <repo>` até PRONTO, revisor em português e uma conferência para EN e outra para ES.

## O que foi medido no primeiro guia (IA Sem Dependência, 25/12/2026)

| | v2.0 | v2.1 |
|---|---|---|
| Palavras à vista em cada parte | 128 a 157 | 354 a 415 |
| Telas no celular (390 px) | 26 | 25 |
| Desenhos em que a pessoa mexe | 0 | 4 |

Prova às cegas da primeira versão (um leitor de IA por página, uma vez só): 10 acertos contra 8. É pouco para afirmar que se aprende mais.
