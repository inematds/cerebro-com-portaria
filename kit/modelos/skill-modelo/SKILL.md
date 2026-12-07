---
name: resumo-da-manha
description: Prepara o resumo da manhã da padaria (pedidos novos, pendentes e entregas do dia). Use quando pedirem o resumo do dia ou na rotina das 7h.
---

# Resumo da manhã

## Quando usar
Todo dia útil de manhã, ou quando o dono pedir "o resumo de hoje".

## O que precisa
- Acesso de leitura ao e-mail da padaria.
- A planilha de pedidos (o caminho está em `cerebro/fontes/onde-fica-cada-coisa.md`).
- A ficha de cada cliente em `cerebro/fichas/` para saber o pedido normal dele.

## Passos
1. Leia `cerebro/fontes/onde-fica-cada-coisa.md` para achar a planilha de hoje.
2. Liste os pedidos que chegaram por e-mail desde o último resumo.
3. Cruze cada pedido com a planilha: confirmado ou pendente.
4. Compare a quantidade com a ficha do cliente e marque o que fugir do normal.
5. Monte a lista na ordem do horário de entrega.

## Como verificar
- A soma dos pedidos da lista bate com o total da planilha de hoje.
- Cada linha diz de onde veio (e-mail ou planilha).
- A planilha usada é de hoje; se for de ontem, pare e avise.

## O que entrega
Uma lista curta neste chat: horário · cliente · quantidade · confirmado/pendente · alerta. Dia sem novidade: uma linha.

## O que pede permissão
Nada é enviado a cliente. Qualquer resposta vira rascunho e espera o dono. Não altera a planilha.
