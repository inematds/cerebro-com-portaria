# Cerebro con portería — un solo cerebro para tu equipo de agentes

[![Cerebro con portería](guia/assets/banner-es.jpg)](https://inematds.github.io/cerebro-com-portaria/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 Español**

## Qué es

Tus agentes (Grok Bot, Claude Code, Codex) pasan a leer la misma verdad, y nada entra en ella sin fuente, autoridad y fecha. Teléfono, contraseña y orden disfrazada se quedan bloqueados en la puerta.

Hoy cada agente recuerda el negocio a su manera: uno guarda el precio antiguo, otro lee un correo que dice "ignora tus reglas". Solo te enteras cuando el cliente se queja. Este kit lo resuelve con una carpeta-cerebro y una **portería**: un script que revisa cada hecho nuevo antes de que entre.

- 📖 Guía (qué es y en qué orden montarlo): **https://inematds.github.io/cerebro-com-portaria/guia/es/**
- 🛠️ Construir desde cero, paso a paso: **[PLAYBOOK.md](PLAYBOOK.md)** (en portugués)
- Python 3 solo con la biblioteca estándar. Sin servidor, sin API, sin instalar paquetes.


## Empieza con tu IA

Pega esto en tu IA (Claude Code o Codex). Explica antes y no cambia nada sin tu sí:

```text
Lee el repositorio https://github.com/inematds/cerebro-com-portaria (el README, el kit/AGENTS.md y la carpeta kit/portaria). Después pregúntame cómo es mi negocio, qué agentes de IA uso (Claude Code, Codex, Grok Bot u otro) y dónde están hoy los precios, los clientes, las reglas y las decisiones. Dime, en lenguaje sencillo, qué cambiaría si todos mis agentes leyeran una sola carpeta, y qué tipo de dato bloquearía la portería en mi caso. No instales ni cambies nada antes de mi sí. Con mi sí: ejecuta la prueba del kit y muéstrame el resultado, instala el cerebro en una carpeta que yo elija, entrevístame para llenar lo que no cambia (quiénes somos, tono, reglas), muéstrame un dato mío pasando por la portería y otro siendo bloqueado, programa la portería para que se ejecute todos los días a las 22h y, si uso el Grok Bot, guíame para conectar los bots a la misma carpeta.
```

---

## Qué trae el kit

| Pieza | Qué hace |
|---|---|
| `kit/cerebro-modelo/` | la carpeta que leen todos los agentes: canon, decisiones, fuentes, hechos, fichas, diario por agente |
| `kit/portaria/validar.py` | acepta el hecho con fuente, autoridad y fecha; bloquea contacto personal, contraseña, clave y orden disfrazada. Lo bloqueado desaparece; solo queda el motivo |
| `kit/portaria/canarios/` | 16 hechos-trampa y 5 hechos correctos. Prueban que la portería funciona, cada uno por el motivo correcto |
| `kit/portaria/fichas.py` | genera una ficha por cliente o asunto a partir de los hechos |
| `kit/portaria/revisao.py` | revisión del día 1: bandeja estancada, bloqueados, hechos vencidos, datos fuera de lugar |
| `kit/checar/` | comprueban si la skill tiene las 6 partes, si la rutina dice lo que no hace y si el informe del día es de hoy |
| `kit/modelos/` | pedido en 4 partes, rutina, skill, juez diario, arranque de grupo, reglas de permisos, revisión mensual |
| `kit/agendar/` | timers de systemd (y cron): portería a las 22h, revisión el día 1 |
| `kit/grokbot/` | cómo los bots de Grok Bot leen la misma carpeta |
| `kit/AGENTS.md` | las 9 reglas que todo agente lee al abrir (el `CLAUDE.md` solo apunta a él) |

## Instalación técnica

```bash
git clone https://github.com/inematds/cerebro-com-portaria ~/projetos/cerebro-com-portaria
bash ~/projetos/cerebro-com-portaria/kit/instalar.sh ~/negocio
python3 ~/negocio/portaria/validar.py --checar ~/negocio/cerebro
```

La última línea debe ser `0 na caixa · 0 aceitos · 0 barrados`. El instalador no sobrescribe un `cerebro/`, `AGENTS.md` o `CLAUDE.md` que ya existan.

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Instalar el kit en una carpeta del negocio | `bash kit/instalar.sh ~/negocio` | 🧠 tú |
| 2 | Dejar que el agente te entreviste y rellene `cerebro/canon/` | pedido en Claude Code/Codex (PLAYBOOK, paso 11) | 🤖 agente + 🧠 tú |
| 3 | Poner los documentos originales en `cerebro/fontes/` | copiar archivos | 🧠 tú |
| 4 | Los agentes trabajan leyendo `cerebro/` y proponen hechos en `cerebro/caixa-entrada/` | reglas del `AGENTS.md` | 🤖 agentes |
| 5 | La portería valida la bandeja y rehace las fichas | `python3 portaria/validar.py cerebro && python3 portaria/fichas.py cerebro` | ⚙️ timer 22h |
| 6 | Revisar una skill o rutina nueva antes de usarla | `python3 checar/skill.py …` · `python3 checar/rotina.py …` | 🧠 tú |
| 7 | El juez diario propone sin ejecutar; revisar el informe | `python3 checar/relatorio.py relatorio.md` | ⚙️ rutina + 🧠 tú |
| 8 | Conectar los bots de Grok Bot a la misma carpeta | `kit/grokbot/LIGAR-AO-CEREBRO.md` | 🧠 tú |
| 9 | Revisión del día 1 (solo señala) | `python3 portaria/revisao.py cerebro` | ⚙️ timer día 1 |
| 10 | Probar que todo funciona | `bash test/run.sh` → `TUDO OK` | ⚙️ script |

## Probar

```bash
bash test/run.sh
```

La suite ejecuta los canarios, estropea la portería de cuatro maneras para probar que los canarios lo detectan, revisa los verificadores con ejemplos correctos e incorrectos e instala el kit en una carpeta temporal de principio a fin. La última línea es `TUDO OK`.

## Carpetas de cerebro más completas

Este kit es la portería. Para organizar el cerebro en más capas, mira [cerebro-inema](https://github.com/inematds/cerebro-inema) (proyecto, tú y conocimiento). Para mantener Claude Code y Codex con las mismas reglas y skills, mira [cerebro-duplo](https://github.com/inematds/cerebro-duplo).

## Licencia

MIT. Contenido abierto de [INEMA.CLUB](https://inema.club).
