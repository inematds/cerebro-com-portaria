#!/bin/bash
# Instala o kit numa pasta: cérebro + portaria + checadores + modelos + regras dos agentes.
# Uso: bash kit/instalar.sh <pasta-destino>
set -euo pipefail
[ $# -eq 1 ] || { echo "uso: bash kit/instalar.sh <pasta-destino>"; exit 2; }
KIT="$(cd "$(dirname "$0")" && pwd)"
D="$1"
mkdir -p "$D"
if [ -e "$D/cerebro" ]; then echo "já existe $D/cerebro — não sobrescrevo"; exit 1; fi
cp -r "$KIT/cerebro-modelo" "$D/cerebro"
mkdir -p "$D/portaria" "$D/checar"
cp "$KIT/portaria/validar.py" "$KIT/portaria/fichas.py" "$KIT/portaria/revisao.py" "$D/portaria/"
cp "$KIT/checar/"*.py "$D/checar/"
cp -r "$KIT/modelos" "$D/modelos"
[ -e "$D/AGENTS.md" ] || cp "$KIT/AGENTS.md" "$D/AGENTS.md"
[ -e "$D/CLAUDE.md" ] || printf '@AGENTS.md\n' > "$D/CLAUDE.md"
echo "instalado em $D"
echo "próximo: python3 $D/portaria/validar.py --checar $D/cerebro"
