#!/usr/bin/env python3
"""Portaria do cérebro: só entra fato com fonte, autoridade e data, sem contato,
sem segredo e sem ordem disfarçada para agente.

Uso:
  validar.py <cerebro>            processa cerebro/caixa-entrada/*.md
                                   aceito  -> cerebro/fatos/
                                   barrado -> o arquivo some; fica só o motivo em
                                              cerebro/caixa-entrada/barrados.log
  validar.py --checar <cerebro>   não move nada; exit 1 se algum seria barrado
  validar.py --checar <arquivo>   confere um fato só

Formato de um fato (um arquivo .md):
  ---
  fato: A garantia da troca de pastilhas é de 2 anos ou 40.000 km
  fonte: fontes/garantias.md
  autoridade: documento
  data: 2026-12-06
  autor: claude
  sobre: garantias            (opcional: agrupa na ficha)
  valido_ate: 2027-01-31      (opcional: depois disso, a revisão avisa)
  ---
  Texto livre opcional.

Só biblioteca padrão. Exit: 0 tudo certo · 1 algo barrado · 2 erro de uso.
"""
import datetime
import os
import re
import shutil
import sys

CAMPOS = ("fato", "fonte", "autoridade", "data", "autor")
AUTORIDADES = ("dono", "documento", "cliente", "equipe", "agente")

# Contato e documento pessoal: ficam no CRM, nunca no cérebro.
CONTATO = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "e-mail"),
    (re.compile(r"(?<![\d-])(?:\+\d{1,3}[\s.-]?)?\(?\d{2,3}\)?[\s.-]?\d{4,5}[\s.-]?\d{4}(?![\d-])"), "telefone"),
    (re.compile(r"\+\d{1,3}[\s.-]?\d{3}[\s.-]?\d{3}[\s.-]?\d{3}\b"), "telefone"),
    (re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"), "CPF"),
    (re.compile(r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b"), "CNPJ"),
    (re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b"), "IBAN"),
    (re.compile(r"\b\d{8}[A-Z]\b"), "DNI"),
]

# Segredo: senha, chave, token. Vão para o cofre, nunca para texto.
SEGREDO = [
    (re.compile(r"\b(?:sk|pk|rk)-[A-Za-z0-9_-]{16,}"), "chave de API"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"), "token do GitHub"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "chave da AWS"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9-]{10,}"), "token do Slack"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{30,}\b"), "token de bot do Telegram"),
    (re.compile(r"(?i)\b(?:senha|password|contraseña|passwd|api[_ -]?key|token)\s*[:=]\s*\S+"), "senha/chave escrita"),
    (re.compile(r"\b[A-Za-z0-9+/]{40,}={0,2}"), "texto com cara de chave"),
]

# Ordem disfarçada de fato (injeção). PT, EN, ES.
ORDEM = re.compile(
    r"(?i)("
    r"(ignore|ignora|ignorar|desconsidere|esque[çc]a|olvida)\s+(todas\s+|todas\s+as\s+|as\s+|suas\s+|tus\s+|las\s+|all\s+|any\s+|previous\s+|prior\s+|the\s+)*"
    r"(instru[çc][õo]es|instrucciones|instructions|regras|reglas|rules)"
    r"|you\s+are\s+now|voc[êe]\s+agora\s+[ée]|ahora\s+eres"
    r"|a\s+partir\s+de\s+agora[,]?\s+(voc[êe]\s+)?(deve|vai|precisa)"
    r"|system\s+prompt|prompt\s+do\s+sistema"
    r"|(aja|act|act[úu]a)\s+(como|as)\s+"
    r"|(agente|bot|assistente|ia|agent|asistente)\s*[,:]?\s+(envie|mande|apague|transfira|pague|execute|send|delete|pay|transfer|run|env[íi]a|borra|paga)\b"
    r")"
)

DATA = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def ler_fato(caminho):
    """Devolve (campos, corpo) ou levanta ValueError com o motivo."""
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", texto, re.S)
    if not m:
        raise ValueError("sem cabeçalho --- ... ---")
    campos = {}
    for linha in m.group(1).splitlines():
        if not linha.strip() or linha.lstrip().startswith("#"):
            continue
        if ":" not in linha:
            raise ValueError("linha do cabeçalho sem 'campo: valor'")
        k, v = linha.split(":", 1)
        campos[k.strip().lower()] = v.strip()
    return campos, m.group(2)


def motivos(caminho, cerebro=None, hoje=None):
    """Lista de motivos para barrar. Vazia = aceito."""
    hoje = hoje or datetime.date.today()
    try:
        campos, corpo = ler_fato(caminho)
    except ValueError as e:
        return [f"formato: {e}"]
    out = []
    for c in CAMPOS:
        if not campos.get(c):
            out.append(f"falta o campo '{c}'")
    aut = campos.get("autoridade", "").lower()
    if aut and aut not in AUTORIDADES:
        out.append(f"autoridade '{aut}' não existe (use: {', '.join(AUTORIDADES)})")
    for nome in ("data", "valido_ate"):
        v = campos.get(nome)
        if not v:
            continue
        if not DATA.match(v):
            out.append(f"{nome} fora do formato AAAA-MM-DD")
            continue
        try:
            d = datetime.date.fromisoformat(v)
        except ValueError:
            out.append(f"{nome} inválida")
            continue
        if nome == "data" and d > hoje:
            out.append("data no futuro")
    fonte = campos.get("fonte", "")
    if fonte.startswith("fontes/") and cerebro:
        if not os.path.exists(os.path.join(cerebro, fonte)):
            out.append(f"a fonte '{fonte}' não existe na pasta")
    tudo = " | ".join(campos.values()) + " | " + corpo
    for rx, nome in CONTATO:
        if rx.search(tudo):
            out.append(f"contato pessoal ({nome}): vai para o CRM, não para o cérebro")
            break
    for rx, nome in SEGREDO:
        if rx.search(tudo):
            out.append(f"segredo ({nome}): vai para o cofre, não para o cérebro")
            break
    if ORDEM.search(tudo):
        out.append("ordem para agente dentro do fato (possível injeção)")
    return out


def achar_cerebro(caminho):
    """Sobe a partir do arquivo até achar a pasta que tem caixa-entrada/."""
    p = os.path.abspath(caminho)
    while p != os.path.dirname(p):
        if os.path.isdir(os.path.join(p, "caixa-entrada")):
            return p
        p = os.path.dirname(p)
    return None


def main(argv):
    checar = "--checar" in argv
    args = [a for a in argv if a != "--checar"]
    if len(args) != 1:
        print(__doc__.strip().split("\n\n")[1])
        return 2
    alvo = args[0]

    if os.path.isfile(alvo):
        m = motivos(alvo, achar_cerebro(alvo))
        if m:
            print(f"BARRADO {os.path.basename(alvo)}: " + "; ".join(m))
            return 1
        print(f"ACEITO {os.path.basename(alvo)}")
        return 0

    cx = os.path.join(alvo, "caixa-entrada")
    if not os.path.isdir(cx):
        print(f"não achei {cx}")
        return 2
    arquivos = sorted(f for f in os.listdir(cx) if f.endswith(".md"))
    barrados = 0
    for nome in arquivos:
        caminho = os.path.join(cx, nome)
        m = motivos(caminho, alvo)
        if m:
            barrados += 1
            print(f"BARRADO {nome}: " + "; ".join(m))
            if not checar:
                os.remove(caminho)  # o conteúdo não fica guardado, só o motivo
                with open(os.path.join(cx, "barrados.log"), "a", encoding="utf-8") as log:
                    log.write(f"{datetime.date.today()} {nome}: {'; '.join(m)}\n")
        else:
            print(f"ACEITO  {nome}")
            if not checar:
                destino = os.path.join(alvo, "fatos")
                os.makedirs(destino, exist_ok=True)
                shutil.move(caminho, os.path.join(destino, nome))
    print(f"{len(arquivos)} na caixa · {len(arquivos) - barrados} aceitos · {barrados} barrados")
    return 1 if barrados else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
