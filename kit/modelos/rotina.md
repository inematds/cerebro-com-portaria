# Rotina — modelo (confira com: python3 checar/rotina.py rotina.md)

bot: principal
quando: dias úteis às 7h, America/Sao_Paulo
fonte: e-mail da padaria e planilha de pedidos
skill: resumo-da-manha
entrega: lista curta neste chat; dia sem novidade = uma linha só
limite: não responde ninguém, não altera a planilha, só prepara
se faltar dado: se não conseguir ler o e-mail ou a planilha for de ontem, avisa o erro em vez de usar dado velho

# Regras de ouro
# - Primeiro o pedido funciona no chat, depois vira skill, só então vira rotina.
# - Agendar algo que sai "mais ou menos" é ter o "mais ou menos" todo dia.
# - Teste com "executar agora" antes de esperar o horário: o teste faz trabalho de verdade.
# - Gatilho estreito: por remetente ou por alias (ex.: pedidos+notas@…), nunca "qualquer mensagem".
# - O que nasce de rotina sai como rascunho; enviar é com você.
