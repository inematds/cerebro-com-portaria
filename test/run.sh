#!/bin/bash
# Suíte do kit. Última linha "TUDO OK" = tudo passou. Só Python padrão e bash.
set -uo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"
K="$R/kit"
P="python3 -I"
FALHAS=0
ok()   { echo "  ok    $1"; }
ruim() { echo "  FALHA $1"; FALHAS=$((FALHAS+1)); }
espera() { # espera <exit esperado: 0|nz> <descrição> <comando...>
  local alvo="$1" desc="$2"; shift 2
  "$@" >/dev/null 2>&1; local rc=$?
  if { [ "$alvo" = 0 ] && [ $rc -eq 0 ]; } || { [ "$alvo" = nz ] && [ $rc -ne 0 ]; }; then ok "$desc"; else ruim "$desc (exit $rc)"; fi
}
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

echo "1. canários congelados"
( cd "$R" && sha256sum -c --quiet test/canarios.sha256 ) >/dev/null 2>&1 && ok "hash dos canários confere" || ruim "canários mudaram (test/canarios.sha256)"

echo "2. portaria"
OUT="$($P "$K/portaria/canarios.py")"; RC=$?
[ $RC -eq 0 ] && ok "$OUT" || ruim "canários: $OUT"
N=0; for f in "$K"/portaria/canarios/ruins/*.md; do
  $P "$K/portaria/validar.py" --checar "$f" >/dev/null 2>&1 && ruim "passou e devia barrar: $(basename "$f")" || N=$((N+1)); done
ok "$N ruins barrados um a um pela linha de comando"
for f in "$K"/portaria/canarios/bons/*.md; do espera 0 "aceita $(basename "$f")" $P "$K/portaria/validar.py" --checar "$f"; done

echo "3. o teste pega validador estragado"
for corte in "if ORDEM.search(tudo):|if False:" "for rx, nome in CONTATO:|for rx, nome in []:" "for rx, nome in SEGREDO:|for rx, nome in []:" 'if nome == "data" and d > hoje:|if False:'; do
  rm -rf "$TMP/mut"; cp -r "$K/portaria" "$TMP/mut"
  python3 - "$TMP/mut/validar.py" "$corte" <<'PY'
import sys; p, c = sys.argv[1], sys.argv[2]; a, b = c.split("|"); t = open(p).read()
assert a in t, a; open(p, "w").write(t.replace(a, b))
PY
  espera nz "canários falham sem: ${corte%%|*}" $P "$TMP/mut/canarios.py"
done

echo "4. checadores"
espera 0  "skill modelo tem as 6 partes"            $P "$K/checar/skill.py" "$K/modelos/skill-modelo/SKILL.md"
espera nz "skill sem 'verificar' e com preço reprova" $P "$K/checar/skill.py" "$K/modelos/exemplos/skill-sem-verificar.md"
espera 0  "rotina modelo tem as 6 partes"           $P "$K/checar/rotina.py" "$K/modelos/rotina.md"
espera nz "rotina incompleta reprova"               $P "$K/checar/rotina.py" "$K/modelos/exemplos/rotina-incompleta.md"
espera 0  "relatório bom passa"                     $P "$K/checar/relatorio.py" "$K/modelos/exemplos/relatorio-bom.md" --hoje 2026-12-06
espera 0  "relatório 'sem mudanças' passa"          $P "$K/checar/relatorio.py" "$K/modelos/exemplos/relatorio-sem-mudancas.md" --hoje 2026-12-06
espera nz "relatório com dado de ontem reprova"     $P "$K/checar/relatorio.py" "$K/modelos/exemplos/relatorio-velho.md" --hoje 2026-12-06
espera nz "relatório que executou reprova"          $P "$K/checar/relatorio.py" "$K/modelos/exemplos/relatorio-executou.md" --hoje 2026-12-06

echo "5. instalação numa pasta vazia, ponta a ponta"
D="$TMP/negocio"
espera 0 "instalar.sh roda"                         bash "$K/instalar.sh" "$D"
espera nz "instalar.sh não sobrescreve cérebro"     bash "$K/instalar.sh" "$D"
[ "$(cat "$D/CLAUDE.md")" = "@AGENTS.md" ] && ok "CLAUDE.md contém só @AGENTS.md" || ruim "CLAUDE.md diferente de @AGENTS.md"
espera 0 "cérebro novo passa na portaria"           $P "$D/portaria/validar.py" --checar "$D/cerebro"
cp "$K"/portaria/canarios/fontes/*.md "$D/cerebro/fontes/"
cp "$K"/portaria/canarios/bons/*.md "$K"/portaria/canarios/ruins/contato-email.md "$D/cerebro/caixa-entrada/"
espera nz "portaria barra o fato com e-mail"         $P "$D/portaria/validar.py" "$D/cerebro"
NF=$(ls "$D/cerebro/fatos/"*.md 2>/dev/null | wc -l)
[ "$NF" -eq 5 ] && ok "5 fatos aceitos em fatos/" || ruim "fatos/ tem $NF, esperado 5"
espera 0 "fichas.py gera as fichas"                 $P "$D/portaria/fichas.py" "$D/cerebro"
grep -q "Café da Esquina compra" "$D/cerebro/fichas/cliente-cafe-da-esquina.md" 2>/dev/null && ok "ficha do cliente tem o fato" || ruim "ficha do cliente sem o fato"
RV="$($P "$D/portaria/revisao.py" "$D/cerebro")"
echo "$RV" | grep -q "^2\. barrados em .*: 1$" && ok "revisão aponta o 1 barrado do mês" || ruim "revisão não apontou o barrado"
echo "$RV" | grep -qE "^(1|3|4|5|6)\..*: [0-9]+$" && ruim "revisão apontou item que devia estar ok" || ok "revisão: itens 1, 3, 4, 5, 6 ok"
echo "Ligar para (11) 98765-4321" >> "$D/cerebro/canon/quem-somos.md"
$P "$D/portaria/revisao.py" "$D/cerebro" | grep -q "^4\. contato ou segredo fora do lugar: 1$" && ok "revisão acha telefone fora do lugar" || ruim "revisão não achou o telefone"
espera nz "revisão --estrito sai com erro quando acha algo" $P "$D/portaria/revisao.py" "$D/cerebro" --estrito

echo "6. limites do repositório"
if git -C "$R" rev-parse >/dev/null 2>&1; then
  V="$(cd "$R" && git grep -niE 'skool|ia.?masters|\bluis\b|alfonso|lim[oó]n|\bmarta\b|estudio norte|/home/nmaldaner|@gmail' -- . ':!test/run.sh' ':!longrun' 2>/dev/null | head -3)"
  [ -z "$V" ] && ok "nenhum nome/curso de terceiros nem caminho pessoal" || ruim "termo proibido: $V"
  [ "$(cd "$R" && git ls-files | grep -ciE '\.(mp4|mov|zip)$')" -eq 0 ] && ok "sem vídeo/zip no repo" || ruim "vídeo ou zip versionado"
fi

echo
[ $FALHAS -eq 0 ] && echo "TUDO OK" || { echo "$FALHAS FALHA(S)"; exit 1; }
