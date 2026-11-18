# Auditoria da skill Domínios historiográficos virtuais (18/11/2026)

Auditoria do protocolo de 18/11/2026 e da transposição para a skill. Leitor único (Claude); nada foi medido contra gabarito. Itens para decisão do autor.

## A. Inconsistências no protocolo (decidir)

1. **"Vizinha" tem dois sentidos.**
   - (a) Termo vizinho: termo de ente diferente que conta como campo semântico em qualquer posição (P1.R2; decisão 10, "alforria").
   - (b) Pergunta vizinha: pergunta que não contém o termo nem forma do vocabulário, mantida em lista à parte (P1.R9; Testes 8 a 12).
   - Ainda: P1.R5 diz que termo vizinho em posição fora dos polos fica fora do domínio, e a decisão 21 diz que nenhum vizinho entra na seleção de "mulher".
   - Prática adotada na skill: "vizinha" = pergunta sem o termo (sentido b); "termo vizinho" fica como pendência de definição. Sugestão: chamar o sentido (a) de "termo do campo semântico ampliado" ou aboli-lo.
2. **Contagem de base.** O protocolo diz 14.332 perguntas reconstruídas no corte; o relatório de mulher registra 14.334. Conferir o denominador das taxas por mil.
3. **Estado da base.** A seção 12 diz que a base do site usa v0.3 em 1.805 registros e v0.2 nos demais. Isso vale só até o reprocessamento integral em curso; depois dele, o corte e todas as taxas mudam. Atualizar a seção 12 e refazer os relatórios de mulher, ensino e conceito.
4. **Nomes e códigos de família entre domínios.** Os códigos F seguem o ano da pergunta mais antiga dentro de cada domínio (F1 de mulher não é F1 de ensino). O texto não diz isso; o relatório deve dizê-lo.
5. **Corte de dominância.** "Acima do 3º quartil" com poucas recorrentes é instável; o protocolo já o chama de provisório. Sem calibração na base ampliada, informe sempre o valor do Q3 usado.
6. **Linha.** Código F16.1 é "proposta, a confirmar" (P2.R13); linhas ainda não foram formadas nos testes (por palavras-chave, no máximo).
7. **Terminologia antiga.** A Parte 3 ainda traz seções com "escravo/escravismo" e "babel" em vocabulário anterior (seção 14).

## B. Riscos metodológicos já assumidos pelo protocolo

- Leitor único; precisão e cobertura de 90% não medidas.
- Relações atribuídas por família e regras, sem amostra de verificação (Testes 9, 11, 12).
- Perguntas reconstruídas de resumos: 94% "derivada_objetivo" e 92% de confiança média ou baixa no domínio "mulher".
- Análise longitudinal só com perguntas: ruptura e disrupção não são avaliáveis.
- Mistura v0.2/v0.3 altera a recorrência (grande em "ensino de história").

## C. Auditoria da transposição (SKILL.md)

- Conferido contra o protocolo: 17 tipos de relação mais S0; seis janelas; mínimos de evidência (2, 4 e 10); regra A→B (5 passos); R1 a R13 resumidas; polo e vocabulário antes da leitura.
- Mudanças feitas na transposição, sem alterar regra: (i) adoção do sentido (b) de "vizinha"; (ii) o relatório deve declarar leitor único; (iii) aviso para checar versão do corpus antes de comparar domínios.
- Não incluído de propósito: caminhos de arquivos, nomes de pastas e endereços privados do autor; a skill não leva corpus nem dados pessoais.
- Segurança: sem segredos, tokens ou credenciais. O script lê um CSV local e não faz requisições de rede.
- Pendente de decisão: nome na identificação do relatório (a ferramenta no site pode manter o nome "Domínios historiográficos"). O cabeçalho do protocolo diz "ferramenta Domínios historiográficos"; a skill se chama "Domínios historiográficos virtuais". Se esse for também o nome da ferramenta, o cabeçalho deve mudar.
- Licença: o repositório não traz licença. Sem ela, vale "todos os direitos reservados". Definir antes de tornar público (por exemplo, CC BY 4.0 para o texto e MIT para o script).
