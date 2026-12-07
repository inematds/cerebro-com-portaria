# Revisão mensal — dia 1, 10 minutos

Rode `python3 portaria/revisao.py cerebro` (a parte do cérebro) e peça ao agente principal a parte das ferramentas.
Vire uma rotina do dia 1 às 9h que **só prepara a lista e não mexe em nada**.

| # | Ponto | O que olhar |
|---|---|---|
| 1 | Apps conectados | algum que ninguém usa mais? desconecte |
| 2 | Rotinas | quais falharam no mês e por quê; pause as que não servem |
| 3 | Regras | continuam curtas? o delicado continua em "perguntar"? |
| 4 | Cofre | logins de sites abandonados; cartão salvo ainda faz sentido? |
| 5 | Arquivos | arquivos sensíveis esquecidos no computador do agente |
| 6 | Sessões | sites em que o agente ficou logado sem precisar |

Mais o cérebro (revisao.py): caixa de entrada parada, barrados do mês, fatos vencidos, contato ou segredo fora do lugar, fichas atrasadas.

Fim de projeto, nesta ordem: pausar rotinas → sair dos sites → desconectar apps e tirar a permissão no próprio serviço → apagar arquivos sensíveis → arquivar o agente. Apagar o agente **não** apaga arquivos nem sessões.
