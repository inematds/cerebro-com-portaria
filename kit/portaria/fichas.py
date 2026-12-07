#!/usr/bin/env python3
"""Refaz as fichas a partir dos fatos aceitos.

Uma ficha por assunto (campo 'sobre'), sempre uma só, nunca copiada à mão.
O fato mais recente vem primeiro; fato vencido (valido_ate no passado) vai para
o fim, marcado. A ficha é gerada: quem quiser mudar, muda o fato.

Uso: fichas.py <cerebro>
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validar  # noqa: E402


def main(argv):
    if len(argv) != 1:
        print(__doc__.strip().splitlines()[-1])
        return 2
    cerebro = argv[0]
    pasta = os.path.join(cerebro, "fatos")
    hoje = datetime.date.today()
    grupos = {}
    for nome in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else []:
        if not nome.endswith(".md"):
            continue
        campos, _ = validar.ler_fato(os.path.join(pasta, nome))
        grupos.setdefault(campos.get("sobre") or "geral", []).append((campos, nome))
    destino = os.path.join(cerebro, "fichas")
    os.makedirs(destino, exist_ok=True)
    for sobre, itens in sorted(grupos.items()):
        vigentes, vencidos = [], []
        for c, nome in itens:
            v = c.get("valido_ate")
            (vencidos if v and datetime.date.fromisoformat(v) < hoje else vigentes).append((c, nome))
        vigentes.sort(key=lambda x: x[0]["data"], reverse=True)
        linhas = [f"# Ficha: {sobre}", "",
                  f"> Gerada por fichas.py em {hoje} a partir de fatos/. Não edite à mão: mude o fato.", ""]
        for c, nome in vigentes:
            linhas.append(f"- {c['fato']} — *{c['autoridade']}, {c['data']}, fonte: {c['fonte']}* (`fatos/{nome}`)")
        if vencidos:
            linhas += ["", "## Vencidos (confirmar ou arquivar)"]
            for c, nome in vencidos:
                linhas.append(f"- ~~{c['fato']}~~ — venceu em {c['valido_ate']} (`fatos/{nome}`)")
        with open(os.path.join(destino, f"{sobre}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(linhas) + "\n")
        print(f"ficha {sobre}: {len(vigentes)} vigente(s), {len(vencidos)} vencido(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
