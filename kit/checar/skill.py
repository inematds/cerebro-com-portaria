#!/usr/bin/env python3
"""Confere se uma skill tem as 6 partes e não guarda dado que muda.

As 6 partes (títulos ## em PT, EN ou ES):
  1. Quando usar        2. O que precisa      3. Passos (2+ itens numerados)
  4. Como verificar     5. O que entrega      6. O que pede permissão
Mais: cabeçalho com name e description; nenhum preço/valor dentro da skill
(dado que muda vai num documento, e a skill diz onde ler).

Uso: skill.py <SKILL.md> [...]   exit 0 = todas certas
"""
import re
import sys

PARTES = [
    ("quando usar", ["quando usar", "when to use", "cuándo usar", "cuando usar"]),
    ("o que precisa", ["o que precisa", "what it needs", "qué necesita", "que necesita", "entradas"]),
    ("passos", ["passos", "steps", "pasos"]),
    ("como verificar", ["como verificar", "how to check", "cómo comprobar", "como comprobar", "verificação"]),
    ("o que entrega", ["o que entrega", "what it delivers", "qué entrega", "que entrega", "entrega"]),
    ("o que pede permissão", ["o que pede permissão", "what needs permission", "qué pide permiso", "permissão", "permiso"]),
]
DINHEIRO = re.compile(r"(R\$|US\$|\$|€|£)\s?\d|\d+[.,]?\d*\s?(reais|euros|dólares|dolares)\b", re.I)


def secoes(texto):
    out, atual = {}, None
    for linha in texto.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", linha)
        if m:
            atual = m.group(1).strip().lower()
            out[atual] = []
        elif atual is not None:
            out[atual].append(linha)
    return out


def checar(caminho):
    texto = open(caminho, encoding="utf-8").read()
    erros = []
    fm = re.match(r"^---\s*\n(.*?)\n---", texto, re.S)
    if not fm or not re.search(r"^name:\s*\S", fm.group(1), re.M) or not re.search(r"^description:\s*\S", fm.group(1), re.M):
        erros.append("cabeçalho sem 'name' e 'description' (é a description que diz ao agente quando usar)")
    sec = secoes(texto)
    for nome, sinonimos in PARTES:
        achou = [k for k in sec if any(k.startswith(s) for s in sinonimos)]
        if not achou:
            erros.append(f"falta a parte '{nome}'")
            continue
        corpo = [l for l in sec[achou[0]] if l.strip()]
        if not corpo:
            erros.append(f"a parte '{nome}' está vazia")
        if nome == "passos" and len([l for l in corpo if re.match(r"^\s*\d+[.)]\s", l)]) < 2:
            erros.append("os passos precisam de pelo menos 2 itens numerados")
    if DINHEIRO.search(texto):
        erros.append("tem preço/valor dentro da skill: dado que muda vai num documento e a skill diz onde ler")
    return erros


def main(argv):
    if not argv:
        print(__doc__.strip().splitlines()[-1])
        return 2
    ruim = 0
    for c in argv:
        e = checar(c)
        if e:
            ruim += 1
            print(f"SKILL INCOMPLETA {c}:\n  - " + "\n  - ".join(e))
        else:
            print(f"SKILL OK {c}")
    return 1 if ruim else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
