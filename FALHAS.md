# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-07 | Prompt do passo 4 não fixava interface nem palavras dos motivos: validador de agente novo seria incompatível com os canários | prompt diz `motivos()`, `main()` e as palavras exatas; teste com `claude -p` em pasta vazia passou 16+5 | prompt |
| 2026-12-07 | `claude -p --allowedTools "…" "<prompt>"` leu o prompt como ferramenta | `--` antes do prompt | prompt |
| 2026-12-07 | Teste esperava "nada para olhar" na revisão, mas ela aponta de propósito o barrado do mês | teste confere item por item | prompt |
| 2026-12-07 | `barrados.log` podia guardar trecho do fato (mensagem citava a linha malformada) | motivo nunca cita conteúdo; canários procuram dado no log | prompt |
| 2026-12-07 | Duas datas juntadas por quebra de linha viravam "telefone" | juntar campos com " \| " e padrão real de telefone | prompt |
