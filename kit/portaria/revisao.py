#!/usr/bin/env python3
"""Revisão mensal do cérebro: só aponta, não mexe em nada.

  1. caixa de entrada parada (fatos propostos que ninguém validou)
  2. barrados no mês (quem anda tentando pôr o quê)
  3. fatos vencidos (valido_ate no passado)
  4. contato ou segredo fora do lugar (em qualquer .md, menos fontes/)
  5. fichas atrasadas (fato mais novo que a ficha)
  6. diário sem autor no nome (dois agentes no mesmo arquivo apagam um ao outro)

Uso: revisao.py <cerebro> [--estrito]   (--estrito: exit 1 se achar algo)
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validar  # noqa: E402


def mds(pasta):
    for raiz, _, arqs in os.walk(pasta):
        for a in arqs:
            if a.endswith(".md"):
                yield os.path.join(raiz, a)


def main(argv):
    estrito = "--estrito" in argv
    args = [a for a in argv if a != "--estrito"]
    if len(args) != 1:
        print(__doc__.strip().splitlines()[-1])
        return 2
    c = args[0]
    hoje = datetime.date.today()
    achados = 0

    def ponto(n, titulo, itens):
        nonlocal achados
        achados += len(itens)
        print(f"{n}. {titulo}: " + ("ok" if not itens else f"{len(itens)}"))
        for i in itens[:10]:
            print(f"   - {i}")

    cx = os.path.join(c, "caixa-entrada")
    parados = [f for f in os.listdir(cx) if f.endswith(".md")] if os.path.isdir(cx) else []
    ponto(1, "caixa de entrada parada", parados)

    log = os.path.join(cx, "barrados.log")
    mes = hoje.strftime("%Y-%m")
    barr = [l.strip() for l in open(log, encoding="utf-8")] if os.path.exists(log) else []
    ponto(2, f"barrados em {mes}", [l for l in barr if l.startswith(mes)])

    vencidos = []
    for p in mds(os.path.join(c, "fatos")):
        campos, _ = validar.ler_fato(p)
        v = campos.get("valido_ate")
        if v and datetime.date.fromisoformat(v) < hoje:
            vencidos.append(f"{os.path.basename(p)} venceu em {v}")
    ponto(3, "fatos vencidos", vencidos)

    fora = []
    for p in mds(c):
        rel = os.path.relpath(p, c)
        if rel.startswith("fontes" + os.sep) or rel.startswith("caixa-entrada" + os.sep):
            continue
        texto = open(p, encoding="utf-8").read()
        for rx, nome in validar.CONTATO + validar.SEGREDO:
            if rx.search(texto):
                fora.append(f"{rel}: {nome}")
                break
    ponto(4, "contato ou segredo fora do lugar", fora)

    atrasadas = []
    fatos = os.path.join(c, "fatos")
    fichas = os.path.join(c, "fichas")
    if os.path.isdir(fatos):
        ult = max((os.path.getmtime(p) for p in mds(fatos)), default=0)
        fich = [os.path.getmtime(p) for p in mds(fichas)] if os.path.isdir(fichas) else []
        if ult and (not fich or min(fich) < ult):
            atrasadas.append("há fato mais novo que alguma ficha: rode portaria/fichas.py")
    ponto(5, "fichas atrasadas", atrasadas)

    diario = os.path.join(c, "diario")
    sem_autor = [os.path.basename(p) for p in mds(diario)
                 if not re.match(r"^\d{4}-\d{2}-\d{2}-[\w-]+\.md$", os.path.basename(p))] if os.path.isdir(diario) else []
    ponto(6, "diário sem autor no nome (use AAAA-MM-DD-<agente>.md)", sem_autor)

    print(f"total: {achados} ponto(s) para olhar" if achados else "total: nada para olhar")
    return 1 if (estrito and achados) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
