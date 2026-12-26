#!/usr/bin/env bash
# orientar-banner.sh <guia/index.html> — escreve em JSON a orientação do banner (title, destaque, sub, line, tiles, sides)
# com o modelo/esforço do arquivo central (INEMA_BANNER_MODELO / INEMA_BANNER_EFFORT), pela assinatura.
set -euo pipefail
CENTRAL="${INEMA_MODELOS:-$HOME/.config/inema/modelos.env}"
val(){ grep -E "^$1=" "$CENTRAL" 2>/dev/null | tail -1 | cut -d= -f2- || true; }
M="$(val INEMA_BANNER_MODELO)"; E="$(val INEMA_BANNER_EFFORT)"
[ -n "$M" ] || { echo "INEMA_BANNER_MODELO vazio em $CENTRAL" >&2; exit 2; }
PEDIDO="$(python3 - "${1:?uso: orientar-banner.sh <guia/index.html>}" <<'P'
import re,html,sys
t=open(sys.argv[1],encoding='utf-8').read()
t=re.sub(r'(?s)<(style|script|svg)\b.*?</\1>',' ',t); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))[:14000]
print("""Você está criando o guia do projeto abaixo e agora vai gerar o banner (16:9: título, subtítulo, cartões com ícones, cena ao fundo, faixa INEMA.CLUB). O banner é desenhado por um gerador de imagem a partir dos seus parâmetros.
Responda SOMENTE com um JSON, sem comentários e sem usar ferramentas, com as chaves: title, destaque (palavra(s) do título que ficam grandes em dourado), sub, line (frase curta de apoio, pode ser vazia), tiles (rótulos dos cartões separados por vírgula), sides (descrição da cena de fundo, sem pessoas). Português do Brasil. Valor em API é equivalente, nunca gasto real. Não invente números.

TEXTO DO GUIA:
"""+t)
P
)"
unset ANTHROPIC_API_KEY
cd /tmp
printf '%s' "$PEDIDO" | timeout 600 "$(val INEMA_CLAUDE_BIN)" -p --model "$M" ${E:+--effort "$E"}
