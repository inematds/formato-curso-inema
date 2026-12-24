# Inventário: regra do guia × conferência (10/12/2026)

Nei, 10/12/2026: "como fazer para não acontecer mais". Regra sem conferência não chega à trava. Esta tabela lista
cada regra da skill e do padrão v2, quem confere hoje e a proposta. **Proposta ≠ decisão:** o Nei escolhe o que
barra; o que ele aprovar entra no `pronto-para-revisar.py` com chave em `CONFERIDOS` e `(confere: chave)` no
`padrao-guia-v2.md`, no mesmo commit (o `teste-pronto-para-revisar.sh` barra se faltar um dos dois).

Legenda: **script** = barra no `pronto-para-revisar.py` · **aviso** = imprime e não barra · **revisor** = só olho
humano/revisor pelo print lado a lado com o modelo (runbook do revisor, item 4a) · **—** = ninguém confere.

## Já conferidas

| Regra | Como |
|---|---|
| Manchete de 3 batidas, cada uma ≤ 34 caracteres | script |
| Hero com banner (.f2) e foto (.f1); banner no topo, nunca `align-self:center` | script |
| Ordem resumo → quem → passos → … → importantes → precisa → comecar → perguntas | script |
| `#kit` (O que vem no kit) entre precisa e comecar, com pelo menos 3 itens, e a mesma lista nos 3 READMEs | script (23/12, chave kit) |
| `#resumo` com o rótulo "Para que serve…" e `#kit` abrindo com o propósito | script (23/12, chave proposito) |
| `banner-grade` no topo de `#passos`; banner com texto, um por idioma | script |
| `#video` com embed ou a marca D21 | script |
| 3 hreflang; EN/ES existem; links respondem; nada de `{{…}}`; aspa aberta | script |
| PRO no topo, tema, repo no `#comecar`, partes com tabela, animação, banners 16:9 ≥ 1200 px | script (10/12, chaves) |
| Corpo: foto por perfil, quem faz cada passo, questões numeradas, pedido com copiar, `<details>`, fecho, rótulos (itens 1, 2, 4, 6 e 8 abaixo) | script (12/12, chaves) |
| MEDIDO (`#prova`) | aviso (decisão pendente) |
| Chamada D20 (inventário/superlativo no título) | aviso |
| README PT/EN/ES, "O processo", card no portal, autor dos commits | auditoria diária 23:50 |

## Sem conferência hoje

| # | Regra (onde está) | Hoje | Proposta |
|---|---|---|---|
| 1 | `#quem`: imagem própria em cada perfil, `quem-<perfil>.jpg` (SKILL, 24/11) | — | **script**: cada card de `#quem` tem `<img>` |
| 2 | `#comecar`: pedido pronto + botão "Copiar" (SKILL, 17/11; v2 item 8) | — | **script**: `<pre>`/bloco do pedido + botão de copiar |
| 3 | `#comecar`: cartões "Quer só entender…?", "Onde baixar?", "É técnico?" → README (v2 item 8) | só o repo | **script**: link para o README |
| 4 | FAQ em `<details>` (v2 item 11) | — | **script** |
| 5 | Footer com INEMA.CLUB (checklist 3) | — | **script** |
| 6 | Fecho: pergunta de verdade + "grátis no inema.club, direto na internet" (v2 item 12, D20) | — | **aviso** |
| 7 | Nada técnico no guia: sem comando/`<pre>` de terminal fora do pedido (SKILL, 17/11) | — | **aviso** (procura `$ `, `npm `, `git clone`, `pip `) |
| 8 | Rótulo grande por seção (kicker em caixa alta) (v2, forma) | — | **aviso** |
| 9 | Tabela com pista "arraste para os lados" no celular (v2 item 5) | — | **aviso** |
| 10 | Animação com `prefers-reduced-motion` e pausa fora da tela (`animacao-prompt.md`) | — | **aviso** |
| 11 | EN/ES sem texto em português sobrando (SKILL, três idiomas) | — | **aviso** (`ção`, `não`, ` você`) |
| 12 | Fontes Sora/Inter (invariantes) | — | **aviso** |
| 13 | Deploy por Actions (`.github/workflows/pages.yml`), não legacy | — | **aviso** |
| 14 | Animação própria por parte, com os dados dela (não o mesmo molde repetido) | — | **revisor** (não dá para medir por script) |
| 15 | Banner é arte INEMA (título + cartões), não foto com texto colado | tamanho só | **revisor** |
| 16 | Sem rolagem horizontal em 360/390 px | — | **revisor** (precisa navegador) |
| 17 | Fonte oficial com logo; seção `#base` quando há fonte de peso | — | **revisor** (depende do projeto) |
| 18 | Link "Construir do zero (playbook)" quando há `PLAYBOOK.md` | — | **script** só se o repo tiver `PLAYBOOK.md` |
| 19 | Seção "Quanto custa" no guia e `## Quanto custa` nos 3 READMEs (D43, 24/12/2026) | **script** (`preco`) | **script** |
