#!/usr/bin/env python3
"""Confere se a descrição de uma rotina tem as 6 partes antes de você agendá-la.

Arquivo com linhas 'campo: valor' (veja modelos/rotina.md):
  bot:            quem faz
  quando:         horário com fuso (ex.: "dias úteis 8h, America/Sao_Paulo")
                  ou gatilho estreito (ex.: "quando chegar e-mail no alias +notas")
  fonte:          de onde tira os dados
  entrega:        o que devolve e onde
  limite:         até onde vai sozinha (não envia / só rascunho / pergunta antes)
  se faltar dado: o que faz se a fonte falhar ou vier velha
Opcional: skill: (o "como"; a rotina é o "quando")

Avisos (não reprovam): rotina de hora em hora ou mais frequente gasta ~24x uma diária;
gatilho "qualquer mensagem" enche de ruído.

Uso: rotina.py <arquivo> [...]   exit 0 = todas certas
"""
import re
import sys

CAMPOS = ["bot", "quando", "fonte", "entrega", "limite", "se faltar dado"]
FUSO = re.compile(r"[A-Z][a-z]+/[A-Z][A-Za-z_]+|UTC|GMT|hor[áa]rio de bras[íi]lia|fuso", re.I)
GATILHO = re.compile(r"\bquando (chegar|entrar|receber|alguém|alguem|o webhook|houver)\b", re.I)
FREIO = re.compile(r"\b(n[ãa]o|nunca|rascunho|pergunt|aprova|s[óo] prepara|sem enviar)\b", re.I)
FREQUENTE = re.compile(r"a cada (minuto|\d+\s*min|hora)|de hora em hora|toda hora|cada minuto", re.I)
AMPLO = re.compile(r"qualquer (mensagem|e-?mail|coment[áa]rio)|toda mensagem|cada mensagem nova", re.I)


def ler(caminho):
    campos = {}
    for linha in open(caminho, encoding="utf-8"):
        m = re.match(r"^\s*-?\s*([a-zA-Zçãéíóú ]+?)\s*:\s*(.*)$", linha)
        if m:
            campos[m.group(1).strip().lower()] = m.group(2).strip()
    return campos


def checar(caminho):
    c = ler(caminho)
    erros, avisos = [], []
    for k in CAMPOS:
        if not c.get(k):
            erros.append(f"falta '{k}'")
    q = c.get("quando", "")
    if q and not (FUSO.search(q) or GATILHO.search(q)):
        erros.append("'quando' sem fuso horário (ex.: America/Sao_Paulo) e sem gatilho 'quando chegar…'")
    if c.get("limite") and not FREIO.search(c["limite"]):
        erros.append("'limite' não diz o que a rotina NÃO faz sozinha (não envia, só rascunho, pergunta antes…)")
    if FREQUENTE.search(q):
        avisos.append("frequência alta: de hora em hora gasta ~24x uma rotina diária")
    if AMPLO.search(q):
        avisos.append("gatilho amplo: estreite por remetente ou alias")
    return erros, avisos


def main(argv):
    if not argv:
        print(__doc__.strip().splitlines()[-1])
        return 2
    ruim = 0
    for a in argv:
        e, av = checar(a)
        for x in av:
            print(f"AVISO {a}: {x}")
        if e:
            ruim += 1
            print(f"ROTINA INCOMPLETA {a}:\n  - " + "\n  - ".join(e))
        else:
            print(f"ROTINA OK {a}")
    return 1 if ruim else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
