#!/usr/bin/env python3
"""Confere o relatório do juiz diário: formato fixo e dado de hoje.

Formato aceito (sempre igual, para você ver de relance o que mudou):

  # Relatório — <assunto> — AAAA-MM-DD
  Dados de: AAAA-MM-DD HH:MM
  ## Alertas            (primeira seção; "Nenhum." se não houver)
  ## Propostas (não executadas)
  ## Números
  ## Fontes             (pelo menos um item)

ou, em dia sem novidade, uma linha só:

  AAAA-MM-DD — sem mudanças. Dados de: AAAA-MM-DD HH:MM

Reprova se "Dados de" não for de hoje: relatório com dado velho é pior que nenhum.

Uso: relatorio.py <arquivo> [--hoje AAAA-MM-DD]   exit 0 = certo
"""
import datetime
import re
import sys

ORDEM = ["alertas", "propostas", "números", "fontes"]


def checar(texto, hoje):
    erros = []
    linhas = [l for l in texto.strip().splitlines() if l.strip()]
    if not linhas:
        return ["relatório vazio"]
    m1 = re.match(r"^(\d{4}-\d{2}-\d{2}) — sem mudanças\. Dados de: (\d{4}-\d{2}-\d{2}) \d{2}:\d{2}$", linhas[0])
    if len(linhas) == 1 and m1:
        if m1.group(2) != hoje:
            erros.append(f"dado velho: 'Dados de' é {m1.group(2)}, hoje é {hoje}")
        return erros
    if not re.match(r"^# Relatório — .+ — \d{4}-\d{2}-\d{2}$", linhas[0]):
        erros.append("primeira linha fora do formato '# Relatório — <assunto> — AAAA-MM-DD'")
    m = re.match(r"^Dados de: (\d{4}-\d{2}-\d{2}) \d{2}:\d{2}$", linhas[1] if len(linhas) > 1 else "")
    if not m:
        erros.append("segunda linha precisa ser 'Dados de: AAAA-MM-DD HH:MM'")
    elif m.group(1) != hoje:
        erros.append(f"dado velho: 'Dados de' é {m.group(1)}, hoje é {hoje}")
    titulos = [l[3:].strip().lower() for l in linhas if l.startswith("## ")]
    achados = [next((t for t in titulos if t.startswith(o)), None) for o in ORDEM]
    for o, a in zip(ORDEM, achados):
        if a is None:
            erros.append(f"falta a seção '## {o.capitalize()}'")
    presentes = [titulos.index(a) for a in achados if a]
    if presentes != sorted(presentes):
        erros.append("seções fora da ordem: Alertas, Propostas, Números, Fontes")
    if achados[1] and "não executad" not in achados[1]:
        erros.append("a seção de propostas precisa dizer '(não executadas)': o juiz propõe, você decide")
    if achados[3]:
        i = next(n for n, l in enumerate(linhas) if l.startswith("## ") and l[3:].strip().lower() == achados[3])
        depois = []
        for l in linhas[i + 1:]:
            if l.startswith("## "):
                break
            depois.append(l)
        if not any(l.lstrip().startswith("-") for l in depois):
            erros.append("a seção Fontes está vazia: cada número precisa dizer de onde veio")
    return erros


def main(argv):
    hoje = datetime.date.today().isoformat()
    if "--hoje" in argv:
        i = argv.index("--hoje")
        hoje = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 1:
        print(__doc__.strip().splitlines()[-1])
        return 2
    e = checar(open(argv[0], encoding="utf-8").read(), hoje)
    if e:
        print(f"RELATÓRIO FORA DO PADRÃO {argv[0]}:\n  - " + "\n  - ".join(e))
        return 1
    print(f"RELATÓRIO OK {argv[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
