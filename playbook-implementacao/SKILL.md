---
name: playbook-implementacao
description: >-
  Gera o PLAYBOOK.md de um projeto: o manual que vai da pasta vazia ao sistema funcionando, com arvore de pastas,
  conteudo de cada arquivo, comandos, prompts para Claude Code/Codex, testes, diagrama e agendamento. E a visao
  "Playbook" das tres visoes INEMA (Roadmap, Playbook, Kit). Gatilho: "playbook", "manual de implementacao",
  "da pasta vazia", "passo a passo para construir", ou ao criar projeto/guia quando o projeto tem construcao a ensinar.
---

# playbook-implementacao

Tres visoes de todo projeto (Nei, 28/11/2026; regra no `~/.claude/CLAUDE.md`):
- **Roadmap:** o que entender. Fica no guia (`projetos-landing-guia`) e na trilha dos cursos.
- **Playbook:** como construir. E esta skill: `PLAYBOOK.md` na raiz do repo.
- **Kit:** o repo funcionando, com a suite de testes.

## Quando faz sentido (Nei, 29/11/2026: "o playbook quando faz sentido cria la")

Criar quando o projeto tem uma construcao que alguem pode repetir: um sistema, um motor, um agente, um pipeline,
um bot ou uma automacao com agendamento. **Nao criar** quando o projeto e so conteudo (video, pagina, curso), um
script unico ou um app que a pessoa so instala e usa. Nesses casos o README basta. Ao decidir, dizer ao Nei em uma
linha se o playbook entrou ou por que ficou de fora.

## Onde fica

- `PLAYBOOK.md` na raiz do repo do projeto, em PT. Nunca em repo separado e nunca dentro do guia, porque o guia
  nao leva comando (regra de 17/11).
- Link no topo do README (nos 3 READMEs, quando houver EN/ES) e um botao ou link no guia: "Construir do zero (playbook)".
- EN/ES (`PLAYBOOK.en.md`, `PLAYBOOK.es.md`) so quando o projeto ja for trilingue. Tradutor: `inema-traduz`.
- PDF so quando o Nei pedir.

## Estrutura do PLAYBOOK.md

1. **O que voce vai construir:** uma frase com o ganho, o resultado final (o que roda, quando e onde) e um
   diagrama do fluxo (Mermaid ou ASCII).
2. **Antes de comecar:** o que precisa ter (versoes), o custo (valor e data) e o sistema em que foi testado.
3. **A arvore final de pastas**, com uma linha por arquivo dizendo para que ele serve.
4. **Passos numerados.** Cada passo tem:
   - o objetivo, em uma frase;
   - quem faz: 🧠 voce · ⚙️ script/timer · 🤖 Claude Code/Codex;
   - o comando;
   - o arquivo criado: conteudo completo se tiver ate ~60 linhas; se for maior, caminho no repo + o trecho que importa;
   - o prompt para o Claude Code/Codex, quando o passo for construido por agente (o prompt de verdade, copiavel);
   - a conferencia: `comando → saida esperada`.
5. **Agendamento e monitoramento:** timer/cron/systemd, onde ficam os logs, como saber se rodou e como parar.
6. **Quando der errado:** os erros reais do `FALHAS.md`/`LESSONS.md` do projeto, com a correcao.
7. **Proximos passos:** como adaptar o kit para outro uso.

## Regras

- Tudo sai do repo real: arquivos, comandos e saidas existem e foram rodados. Nada inventado.
- **Rodar do zero antes de entregar:** seguir o playbook numa pasta vazia no scratchpad, ate o ultimo teste passar.
  Se um passo nao fechar, corrigir o playbook (ou o projeto) e rodar de novo. Dizer ao Nei o que foi rodado e o que
  nao deu para rodar (ex.: passo que depende de login ou de API nao autorizada).
- Nao colocar chave, token, e-mail ou caminho pessoal. Usar `<SUA_CHAVE>`, `~/projetos/<projeto>`.
- Passo que usa API ou modelo local segue as regras duras do CLAUDE.md: o playbook mostra o passo, mas eu nao o executo
  sem autorizacao.
- Coerente com o README: a secao `## O processo, do início ao fim` continua como resumo de operacao, e o PLAYBOOK e a
  construcao completa. Mudou o fluxo → atualizar os dois no mesmo commit.
- Texto: `~/projetos/inema-design/regras/texto.md` (frases curtas, termo explicado no primeiro uso).
- Revisor independente (`~/.claude/runbooks/revisor-independente.md`) com a persona "quer construir isso hoje a
  partir de uma pasta vazia", com a lista: (1) da para seguir sem pular nada?; (2) algum comando ou arquivo nao existe
  no repo?; (3) algum termo sem explicacao?; (4) cada passo tem conferencia?
- Commit + push com o autor da conta de destino (padrao inematds).
