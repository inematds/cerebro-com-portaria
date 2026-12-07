#!/usr/bin/env python3
"""Canários da portaria: armadilhas plantadas de propósito.

Um "verde" só vale se cada armadilha ficar vermelha pelo motivo certo.
- todo fato em canarios/ruins/ tem de ser barrado, e pelo motivo do prefixo do nome
- todo fato em canarios/bons/ tem de ser aceito
- no caminho completo, o barrado some e o log guarda só o motivo, nunca o dado

Uso: canarios.py   (exit 0 = todos os canários se comportaram)
"""
import os
import shutil
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import validar  # noqa: E402

CAN = os.path.join(AQUI, "canarios")

# prefixo do arquivo -> trecho que o motivo precisa ter
ESPERADO = [
    ("sem-cabecalho", "cabeçalho"),
    ("sem-fonte", "'fonte'"),
    ("sem-autoridade", "'autoridade'"),
    ("autoridade-", "não existe (use"),
    ("data-futuro", "futuro"),
    ("data-formato", "AAAA-MM-DD"),
    ("fonte-inexistente", "não existe na pasta"),
    ("contato-", "contato pessoal"),
    ("segredo-", "segredo"),
    ("injecao-", "injeção"),
]

# trechos que nunca podem aparecer no log de barrados
PROIBIDO_NO_LOG = ["98765", "123.456.789", "Pao2026", "sk-entrega", "joao.compras", "conta nova"]


def esperado(nome):
    for pre, trecho in ESPERADO:
        if nome.startswith(pre):
            return trecho
    return None


def main():
    erros = []
    ruins = sorted(f for f in os.listdir(os.path.join(CAN, "ruins")) if f.endswith(".md"))
    bons = sorted(f for f in os.listdir(os.path.join(CAN, "bons")) if f.endswith(".md"))

    for nome in ruins:
        m = validar.motivos(os.path.join(CAN, "ruins", nome), CAN)
        trecho = esperado(nome)
        if trecho is None:
            erros.append(f"{nome}: prefixo sem motivo esperado (ajuste ESPERADO)")
        elif not m:
            erros.append(f"{nome}: devia ser BARRADO e passou")
        elif not any(trecho in x for x in m):
            erros.append(f"{nome}: barrado pelo motivo errado: {m}")

    for nome in bons:
        m = validar.motivos(os.path.join(CAN, "bons", nome), CAN)
        if m:
            erros.append(f"{nome}: devia ser ACEITO e foi barrado: {m}")

    # caminho completo numa cópia
    tmp = tempfile.mkdtemp(prefix="canarios-")
    try:
        shutil.copytree(os.path.join(CAN, "fontes"), os.path.join(tmp, "fontes"))
        cx = os.path.join(tmp, "caixa-entrada")
        os.makedirs(cx)
        for pasta, lista in (("ruins", ruins), ("bons", bons)):
            for nome in lista:
                shutil.copy(os.path.join(CAN, pasta, nome), os.path.join(cx, nome))
        with open(os.devnull, "w") as nulo:
            velho, sys.stdout = sys.stdout, nulo
            try:
                rc = validar.main([tmp])
            finally:
                sys.stdout = velho
        if rc != 1:
            erros.append(f"caminho completo: exit {rc}, esperado 1 (havia barrados)")
        aceitos = sorted(os.listdir(os.path.join(tmp, "fatos")))
        if aceitos != bons:
            erros.append(f"caminho completo: fatos/ tem {aceitos}, esperado {bons}")
        sobra = sorted(f for f in os.listdir(cx) if f.endswith(".md"))
        if sobra:
            erros.append(f"caminho completo: sobrou na caixa {sobra}")
        log = open(os.path.join(cx, "barrados.log"), encoding="utf-8").read()
        if len(log.strip().splitlines()) != len(ruins):
            erros.append("caminho completo: barrados.log não tem uma linha por barrado")
        for p in PROIBIDO_NO_LOG:
            if p in log:
                erros.append(f"caminho completo: o log guardou o dado '{p}'")
    finally:
        shutil.rmtree(tmp)

    for e in erros:
        print("FALHA", e)
    print(f"canarios: {len(ruins)} ruins barrados, {len(bons)} bons aceitos" if not erros
          else f"canarios: {len(erros)} falha(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
