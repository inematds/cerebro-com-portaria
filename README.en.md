# A brain with a gatekeeper — one brain for your whole agent team

[![A brain with a gatekeeper](guia/assets/banner-en.jpg)](https://inematds.github.io/cerebro-com-portaria/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 English · 🇪🇸 [Español](README.es.md)**

## What it is

Your agents (Grok Bot, Claude Code, Codex) all read the same truth, and nothing gets into it without a source, an authority and a date. Phone numbers, passwords and disguised commands are stopped at the door.

Today each agent remembers the business in its own way: one keeps the old price, another reads an email that says "ignore your rules". You only find out when the customer complains. This kit fixes that with a brain folder and a **gatekeeper**: a script that checks every new fact before it gets in.

- 📖 Guide (what it is and in which order to set it up): **https://inematds.github.io/cerebro-com-portaria/guia/en/**
- 🛠️ Build it from scratch, step by step: **[PLAYBOOK.md](PLAYBOOK.md)** (in Portuguese)
- Python 3 with the standard library only. No server, no API, no packages to install.


## Start with your AI

Paste this into your AI (Claude Code or Codex). It explains first and changes nothing without your yes:

```text
Read the repository https://github.com/inematds/cerebro-com-portaria (the README, kit/AGENTS.md and the kit/portaria folder). Then ask me what my business is like, which AI agents I use (Claude Code, Codex, Grok Bot or another) and where my prices, customers, rules and decisions live today. Tell me, in plain language, what would change if all my agents read a single folder, and what kind of data the gatekeeper would block in my case. Don't install or change anything before I say yes. Once I say yes: run the kit's test and show me the result, install the brain in a folder I choose, interview me to fill in what doesn't change (who we are, tone, rules), show one of my facts passing through the gatekeeper and one being blocked, set the gatekeeper to run every day at 22h and, if I use Grok Bot, guide me through connecting the bots to the same folder.
```

---

## What's in the kit

| Piece | What it does |
|---|---|
| `kit/cerebro-modelo/` | the folder every agent reads: canon, decisions, sources, facts, profiles, a journal per agent |
| `kit/portaria/validar.py` | accepts a fact with source, authority and date; blocks personal contact info, passwords, keys and disguised commands. The blocked item is deleted; only the reason remains |
| `kit/portaria/canarios/` | 16 trap facts and 5 correct facts. They prove the gatekeeper works, each one for the right reason |
| `kit/portaria/fichas.py` | generates one profile per client or topic from the facts |
| `kit/portaria/revisao.py` | day-1 review: stale inbox, blocked items, expired facts, data in the wrong place |
| `kit/checar/` | check that a skill has the 6 parts, that a routine states what it doesn't do, and that the daily report is from today |
| `kit/modelos/` | 4-part request, routine, skill, daily judge, group kickoff, permission rules, monthly review |
| `kit/agendar/` | systemd timers (and cron): gatekeeper at 10 PM, review on day 1 |
| `kit/grokbot/` | how Grok Bot bots read the same folder |
| `kit/AGENTS.md` | the 9 rules every agent reads on startup (`CLAUDE.md` just points to it) |

## Technical installation

```bash
git clone https://github.com/inematds/cerebro-com-portaria ~/projetos/cerebro-com-portaria
bash ~/projetos/cerebro-com-portaria/kit/instalar.sh ~/negocio
python3 ~/negocio/portaria/validar.py --checar ~/negocio/cerebro
```

The last line should be `0 na caixa · 0 aceitos · 0 barrados`. The installer does not overwrite an existing `cerebro/`, `AGENTS.md` or `CLAUDE.md`.

## The process, from start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Install the kit in a business folder | `bash kit/instalar.sh ~/negocio` | 🧠 you |
| 2 | Let the agent interview you and fill in `cerebro/canon/` | request in Claude Code/Codex (PLAYBOOK, step 11) | 🤖 agent + 🧠 you |
| 3 | Put the original documents in `cerebro/fontes/` | copy files | 🧠 you |
| 4 | Agents work by reading `cerebro/` and propose facts in `cerebro/caixa-entrada/` | rules in `AGENTS.md` | 🤖 agents |
| 5 | Gatekeeper validates the inbox and rebuilds the profiles | `python3 portaria/validar.py cerebro && python3 portaria/fichas.py cerebro` | ⚙️ 10 PM timer |
| 6 | Check a new skill or routine before using it | `python3 checar/skill.py …` · `python3 checar/rotina.py …` | 🧠 you |
| 7 | Daily judge proposes without executing; check the report | `python3 checar/relatorio.py relatorio.md` | ⚙️ routine + 🧠 you |
| 8 | Connect the Grok Bot bots to the same folder | `kit/grokbot/LIGAR-AO-CEREBRO.md` | 🧠 you |
| 9 | Day-1 review (only flags issues) | `python3 portaria/revisao.py cerebro` | ⚙️ day-1 timer |
| 10 | Prove everything works | `bash test/run.sh` → `TUDO OK` | ⚙️ script |

## Testing

```bash
bash test/run.sh
```

The suite runs the canaries, breaks the gatekeeper in four ways to prove the canaries catch it, checks the checkers against right and wrong examples, and installs the kit end to end in a temporary folder. The last line is `TUDO OK`.

## More complete brain folders

This kit is the gatekeeper. To organize the brain in more layers, see [cerebro-inema](https://github.com/inematds/cerebro-inema) (project, you and knowledge). To keep Claude Code and Codex on the same rules and skills, see [cerebro-duplo](https://github.com/inematds/cerebro-duplo).

## License

MIT. Open content from [INEMA.CLUB](https://inema.club).
