# Regras da skill substituídas pelo padrão v2 (tiradas do SKILL.md em 10/12/2026)

Guardadas para consulta. **Não use em guia novo**: vale `references/padrao-guia-v2.md` e o modelo `confere-link`.

- **Ordem da pagina:**
  1. **hero**: h1 = o ganho em uma frase (kit de instalacao: acao + nome do produto + o que vem dentro, ver regra acima); lead = a cena de quem usa ("voce pede, sai de perto e volta com…"). CTAs: "O que voce ganha" → `#explicado` e "Como comecar" → `#comecar`.
  2. **`#resumo` "Em uma frase"** (o que o projeto faz, em linguagem simples) + `banner-grade.jpg`.
  3. **`#explicado` "O ganho"**: antes x depois (2 cards) + 3 ganhos concretos.
  4. **`#dia` "Como isso muda o seu dia"**: 2-3 situacoes comuns de leigo (Hoje: … / Com o projeto: …) + um dia contado por horario.
  5. **`#video`** (marca ou embed — regra D21 abaixo).
  6. **`#como` "Como funciona, sem jargao"**: cada peca explicada por analogia do dia a dia (porta trancada, inspetor no fim da linha) + o que o projeto NAO promete.
  7. **`#comecar` "Como comecar"**: a pessoa nao instala nada a mao. 3 passos (abrir o Claude Code ou o Codex no projeto → colar o pedido → dizer sim ao que fizer sentido) + **um pedido pronto para colar, com botao "Copiar"**, que manda a IA ler o repo, analisar o projeto da pessoa, dizer em linguagem simples o que vale a pena e **nao mudar nada antes do sim**. Depois, um card "E tecnico?" com botao para `README#instalação-técnica`.
  8. **`#prova`** (teste real contado sem codigo) e **`#faq`** (preciso programar? serve para X? custa? e se eu ja tenho…?) fechando com a pergunta do CTA (D20).

---

- **Nav:** O ganho · No seu dia · Como funciona · Como comecar · Base (fonte) · A prova (+ idiomas, tema, GitHub).

---

- **Dois banners no topo** (substituído pela regra acima na posição): `banner.jpg` (live) na hero e `banner-grade.jpg` abaixo do `#resumo`; os 6 cartoes do grade sao as secoes de orientacao (o problema, o que muda no seu dia, como funciona, como comecar…), nunca scripts.

---

- Referencia: `inematds/ia-sem-estrago` (guia/index.html + README, 17/11/2026). Guia antigo: so muda quando o Nei pedir ou quando for mexido por outro motivo.

---

## Estrutura (histórico do template antigo — o esqueleto vigente é o do bloco "Em 30 segundos")

**Desde 17/11/2026 a ordem e o conteudo seguem a regra "Guia = orientacao e convencimento" acima; a tabela abaixo e do template antigo: "Pre-requisitos", "Guia de uso" (comandos) e "Roadmap" vao para o README, nao para a pagina.**

| Secao | O que vai |
|-------|-----------|
| **nav** | logo, INEMA.CLUB, PRO, itens de secao (ancoras), toggle, GitHub. So troca nome/emoji e URL do repo. |
| **hero** | `chip` (subtitulo curto), `h1` (pitch com 1 palavra em `.amb`), `lead` (1-2 frases), 2 CTAs (ex.: "Comecar o guia" → `#guia`; "Ver no GitHub"), e uma `<figure>` com imagem (ou remova). |
| **Em resumo** (`#resumo`, obrigatoria) | Paragrafo breve que explica o que e o projeto: o que e, para quem, que problema resolve, o que precisa pra usar. 3-5 frases simples. Nunca remover. |
| **O que e** | 3 `.card` com os pontos fortes (emoji + titulo + 1 frase). |
| **Como funciona** | um `.flow` (chips com `→`) mostrando o fluxo/pipeline + opcional grid de cards agrupando etapas. |
| **Pre-requisitos** | cards com o que precisa estar instalado/no ar, com `<pre>` de comandos. |
| **Guia de uso** | `.step` numerados (b = numero) com titulo, 1 frase e um `<pre>` de comando/codigo **real**. Este e o coracao — passos concretos e copiaveis. |
| **Exemplos** | `.ex` com figuras + legenda do que foi feito com o projeto. |
| **Roadmap** | `.phase` (tag da fase + titulo + descricao). |
| **footer** | `.pill`s de stack + linha com link do repo e **INEMA.CLUB**. |

Realce sintaxe nos `<pre>` com `<span class="c">` (comentario), `<span class="k">` (comando/keyword), `<span class="s">` (string/URL).

