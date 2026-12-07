# Cérebro com portaria — um cérebro só para a sua equipe de agentes

[![Cérebro com portaria](guia/assets/banner.jpg)](https://inematds.github.io/cerebro-com-portaria/guia/)

**🇧🇷 Português · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Seus agentes (Grok Bot, Claude Code, Codex) passam a ler a mesma verdade, e nada entra nela sem fonte, autoridade e data. Telefone, senha e ordem disfarçada ficam barrados na porta.

Hoje cada agente lembra o negócio do seu jeito: um guarda o preço antigo, outro lê um e-mail que diz "ignore suas regras". Você só descobre quando o cliente reclama. Este kit resolve isso com uma pasta-cérebro e uma **portaria**: um script que confere cada fato novo antes de ele entrar.

- 📖 Guia (o que é e em que ordem montar): **https://inematds.github.io/cerebro-com-portaria/guia/**
- 🛠️ Construir do zero, passo a passo: **[PLAYBOOK.md](PLAYBOOK.md)**
- Python 3 só com a biblioteca padrão. Sem servidor, sem API, sem instalar pacote.


## Comece pela sua IA

Cole na sua IA (Claude Code ou Codex). Ela explica antes e não muda nada sem o seu sim:

```text
Leia o repositório https://github.com/inematds/cerebro-com-portaria (o README, o kit/AGENTS.md e a pasta kit/portaria). Depois me pergunte como é o meu negócio, quais agentes de IA eu uso (Claude Code, Codex, Grok Bot ou outro) e onde ficam hoje os preços, os clientes, as regras e as decisões. Me diga, em linguagem simples, o que mudaria se todos os meus agentes lessem uma pasta só, e que tipo de dado a portaria barraria no meu caso. Não instale nem mude nada antes do meu sim. Com o meu sim: rode o teste do kit e me mostre o resultado, instale o cérebro numa pasta que eu escolher, me entreviste para preencher o que não muda (quem somos, tom, regras), mostre um fato meu passando pela portaria e um sendo barrado, ligue a portaria para rodar todo dia às 22h e, se eu usar o Grok Bot, me guie para ligar os bots à mesma pasta.
```

---

## O que vem no kit

| Peça | O que faz |
|---|---|
| `kit/cerebro-modelo/` | a pasta que todos os agentes leem: canon, decisões, fontes, fatos, fichas, diário por agente |
| `kit/portaria/validar.py` | aceita o fato com fonte, autoridade e data; barra contato pessoal, senha, chave e ordem disfarçada. O barrado some; fica só o motivo |
| `kit/portaria/canarios/` | 16 fatos-armadilha e 5 fatos certos. Provam que a portaria funciona, cada um pelo motivo certo |
| `kit/portaria/fichas.py` | gera uma ficha por cliente ou assunto a partir dos fatos |
| `kit/portaria/revisao.py` | revisão do dia 1: caixa parada, barrados, fatos vencidos, dado fora do lugar |
| `kit/checar/` | conferem se a skill tem as 6 partes, se a rotina diz o que não faz e se o relatório do dia é de hoje |
| `kit/modelos/` | pedido em 4 partes, rotina, skill, juiz diário, arranque de grupo, regras de permissão, revisão mensal |
| `kit/agendar/` | timers do systemd (e cron): portaria às 22h, revisão no dia 1 |
| `kit/grokbot/` | como os bots do Grok Bot leem a mesma pasta |
| `kit/AGENTS.md` | as 9 regras que todo agente lê ao abrir (o `CLAUDE.md` só aponta para ele) |

## Instalação técnica

```bash
git clone https://github.com/inematds/cerebro-com-portaria ~/projetos/cerebro-com-portaria
bash ~/projetos/cerebro-com-portaria/kit/instalar.sh ~/negocio
python3 ~/negocio/portaria/validar.py --checar ~/negocio/cerebro
```

A última linha deve ser `0 na caixa · 0 aceitos · 0 barrados`. O instalador não sobrescreve um `cerebro/`, `AGENTS.md` ou `CLAUDE.md` que já existam.

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Instalar o kit numa pasta do negócio | `bash kit/instalar.sh ~/negocio` | 🧠 você |
| 2 | Deixar o agente te entrevistar e preencher `cerebro/canon/` | pedido no Claude Code/Codex (PLAYBOOK, passo 11) | 🤖 agente + 🧠 você |
| 3 | Pôr os documentos originais em `cerebro/fontes/` | copiar arquivos | 🧠 você |
| 4 | Agentes trabalham lendo `cerebro/` e propõem fatos em `cerebro/caixa-entrada/` | regras do `AGENTS.md` | 🤖 agentes |
| 5 | Portaria valida a caixa e refaz as fichas | `python3 portaria/validar.py cerebro && python3 portaria/fichas.py cerebro` | ⚙️ timer 22h |
| 6 | Conferir skill ou rotina nova antes de usar | `python3 checar/skill.py …` · `python3 checar/rotina.py …` | 🧠 você |
| 7 | Juiz diário propõe sem executar; conferir o relatório | `python3 checar/relatorio.py relatorio.md` | ⚙️ rotina + 🧠 você |
| 8 | Ligar os bots do Grok Bot à mesma pasta | `kit/grokbot/LIGAR-AO-CEREBRO.md` | 🧠 você |
| 9 | Revisão do dia 1 (só aponta) | `python3 portaria/revisao.py cerebro` | ⚙️ timer dia 1 |
| 10 | Provar que tudo funciona | `bash test/run.sh` → `TUDO OK` | ⚙️ script |

## Testar

```bash
bash test/run.sh
```

A suíte roda os canários, estraga a portaria de quatro jeitos para provar que os canários pegam, confere os checadores com exemplos certos e errados e instala o kit numa pasta temporária de ponta a ponta. A última linha é `TUDO OK`.

## Pastas do cérebro mais completas

Este kit é a portaria. Para organizar o cérebro em mais camadas, veja o [cerebro-inema](https://github.com/inematds/cerebro-inema) (projeto, você e conhecimento). Para manter Claude Code e Codex com as mesmas regras e skills, veja o [cerebro-duplo](https://github.com/inematds/cerebro-duplo).

## Licença

MIT. Conteúdo aberto do [INEMA.CLUB](https://inema.club).
