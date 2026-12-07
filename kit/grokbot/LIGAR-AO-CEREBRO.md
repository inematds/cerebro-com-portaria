# Grok Bot lendo o mesmo cérebro

O Grok Bot (app de agentes da xAI) roda cada bot num computador na nuvem, com navegador, arquivos e apps conectados. Ele não enxerga a sua máquina. Para ele ler o mesmo `cerebro/` que o Claude Code e o Codex leem aqui, a pasta precisa estar num lugar que os dois alcancem.

> Os nomes de menu mudam rápido. Confira na documentação oficial do app antes de seguir; o que importa é o desenho abaixo.

## O desenho

```
             cerebro/  (pasta sincronizada: Google Drive, OneDrive ou um repositório Git)
            ┌──────────────┬───────────────┬────────────────┐
            │              │               │                │
     Claude Code        Codex         Grok Bot (bots)     você
     (lê + propõe)   (lê + propõe)    (lê + propõe)    (aprova)
            │              │               │
            └──────► caixa-entrada/ ◄──────┘
                          │
                  portaria/validar.py   ← roda na sua máquina (ou num timer)
                          │
                       fatos/ → fichas/
```

Ninguém escreve direto em `fatos/`, `canon/` ou `decisoes/`. Todos propõem na `caixa-entrada/`; a portaria decide.

## Passo a passo

1. **Ponha `cerebro/` numa pasta sincronizada.** Google Drive ou OneDrive (o Grok Bot conecta como app) ou um repositório Git privado (se o bot tiver acesso).
2. **Conecte essa pasta no Grok Bot** como app (Drive/OneDrive) com leitura. Escrita só se você quiser que ele proponha fatos: aí crie uma regra de permissão "perguntar antes de modificar qualquer arquivo fora de cerebro/caixa-entrada/".
3. **Primeira mensagem de cada bot**: use `modelos/primeira-mensagem-especialista.md`. A linha que liga ao cérebro:
   > Antes de trabalhar, leia o que precisar de cerebro/. Se algo chocar com o que você lembra, vale a pasta. Fato novo você propõe em cerebro/caixa-entrada/ no formato de fato.
4. **A portaria roda do seu lado**: um timer (ou você, no fim do dia) roda `python3 portaria/validar.py cerebro && python3 portaria/fichas.py cerebro`. O bot da nuvem não precisa rodar Python.
5. **Rotinas do Grok Bot**: confira cada uma com `checar/rotina.py` antes de criar. Para o juiz diário, cole `modelos/juiz-diario.md` como instrução e confira a saída com `checar/relatorio.py`.

## O que a memória do bot é, e o que não é

A memória de cada bot guarda preferências e o que ele aprendeu conversando. Ela é útil, mas é um **cache**: guarda o que você disse no dia em que disse. Preço, cliente, prazo e regra mudam; vão em `cerebro/` e o bot lê de lá. Para decisão importante, peça: "de qual arquivo você tirou isso?".

## Cuidados que valem para qualquer equipe de agentes

- Bots do mesmo usuário costumam dividir o computador da nuvem, as sessões abertas e o cofre. Separar em vários bots organiza o trabalho, mas **não é barreira de segurança**: a barreira são as regras de permissão.
- Senha, código e chave só no campo seguro do app (cofre), nunca colados no chat.
- O que nasce de rotina sai como rascunho; enviar, publicar e pagar ficam com você.
- Rotina de hora em hora, gatilho "qualquer mensagem" e grupo grande de bots são o que mais consome a cota.
