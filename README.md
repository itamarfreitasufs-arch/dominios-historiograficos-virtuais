# Domínios historiográficos virtuais

Skill para construir e descrever **domínios historiográficos virtuais** a partir de um termo, sobre um corpus de perguntas de pesquisa reconstruídas de teses e dissertações de História.

Projeto IA Educa. Concepção e decisões metodológicas: Itamar Freitas. Situação: experimental; leitor único; precisão e cobertura não medidas.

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

## Licença

A definir pelo autor.
