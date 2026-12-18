# Domínios historiográficos virtuais | Virtual historiographic domains

Skill para construir e descrever **domínios historiográficos virtuais** a partir de um termo, sobre um corpus de perguntas de pesquisa reconstruídas de teses e dissertações de História. Entrada: um termo e o corpus. Saída: o domínio descrito, com as perguntas candidatas que a varredura encontrou.

Projeto [IAEduca](https://iaeduca.online/), tarefa "Situar no domínio". Concepção e decisões metodológicas: Itamar Freitas. Situação: experimental. Leitor único; precisão e cobertura ainda não medidas.

## Como usar

Forneça ao assistente o `SKILL.md`, o corpus e o termo. Exemplo: "Use Domínios historiográficos virtuais para descrever o domínio de [termo] neste corpus."

## Conteúdo

- `SKILL.md`: instruções operacionais.
- `references/protocolo.md`: protocolo completo (versão de 18/11/2026).
- `references/auditoria.md`: inconsistências e pendências.
- `references/fundamentacao.md`: filiação teórica proposta para princípios e categorias, com estatuto e nível de acesso a cada obra.
- `scripts/varredura.py`: varredura lexical do corpus pelo vocabulário controlado, com contagem por janela e taxa por mil. Só gera candidatas; a triagem é do leitor.

## Uso do script

```
python3 scripts/varredura.py corpus.csv vocabulario.txt --id id_local --pergunta pergunta --ano ano_defesa
```

## Limites

As perguntas do corpus foram reconstruídas por IA a partir dos resumos e podem conter erros. A varredura gera candidatas, não resultados.

## Autoria e licença

© 2026 Itamar Freitas. Protocolo e documentação sob [CC BY 4.0](LICENSE.md): compartilhar e adaptar é permitido com atribuição e indicação de alterações.
