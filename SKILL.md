---
name: dominios-historiograficos-virtuais
description: Constrói e descreve domínios historiográficos a partir de um termo, sobre um corpus de perguntas de pesquisa reconstruídas de teses e dissertações de História. Use quando o historiador declarar "meu domínio é X", pedir pertencimento, famílias de perguntas, relações, análise temporal ou o relatório do domínio.
---

# Domínios historiográficos virtuais

Skill do Projeto IA Educa. Concepção e decisões metodológicas: Itamar Freitas. A skill executa o protocolo; quem decide é o historiador. O texto integral do protocolo e o registro de decisões estão em `references/protocolo.md`. Pendências e inconsistências conhecidas estão em `references/auditoria.md`: leia antes de aplicar uma regra marcada como provisória.

## O que entrega

Dado um termo declarado pelo pesquisador:
1. **Pertencimento:** N perguntas, com ano, termo e posição, e progressão anual.
2. **Foco e escopo:** famílias de perguntas por incógnita (dominante primeiro) e perguntas isoladas.
3. **Relações** que as perguntas pedem (relação principal).
4. **Permanência e mudança dentro de cada família dominante**, sempre como candidatas.
5. **Relatório** no formato da Parte 7 (DOCX e, se pedido, página).

## Entrada necessária

Corpus com uma pergunta reconstruída por registro (id, ano de defesa, pergunta, e se houver: título, confiança, `qualificador_compromisso`, `lacuna`). A skill não contém corpus. Se faltar o ano, o registro entra no domínio e fica fora das contagens por janela. Se faltar o autor (o corpus de resumos não o traz), cita-se (ano, id de 8 caracteres) e explica-se a ausência em "Referências bibliográficas".

## Regras que não mudam

- **Nada se força:** nem classe, nome, relação, família ou pertencimento. Pergunta de incógnita única fica isolada. Pergunta sem o termo nem forma do vocabulário não entra: vai para a lista de vizinhas.
- **O domínio parte de uma palavra ou expressão.** Para expressão (ex.: "ensino de história"), a palavra constitutiva fica ligada ao termo; "ensino" sozinho não entra.
- **Polo declarado com o termo.** O algoritmo propõe, o pesquisador decide. N = grupo forte (polo declarado). Os usos em mediação epistêmica ou contextual não constituem o domínio: vão em texto separado.
- **Vocabulário escrito antes da leitura.** "Gênero" não é "mulher" e fica fora do campo.
- **Leitura de cada candidata, uma a uma.** Busca por palavra não decide.
- **Perguntas sempre na íntegra** em qualquer tabela.
- **Família não tem nome:** tem código (F + número, pelo ano da pergunta mais antiga) e descritor escrito depois de formada. O descritor não é critério de pertencimento.
- **Um só leitor.** Declare, em todo relatório, que precisão e cobertura (meta de 90%) não foram medidas e que um só leitor classificou.
- **Candidata é o grau máximo** para ampliação, combinação, deslocamento e modificação crítica. Ruptura e disrupção não se avaliam com perguntas.
- **O relatório descreve; não explica causas nem avalia o campo.**

## Procedimento (um domínio)

1. Declarar termo e polo (mostrar em quantas perguntas o termo aparece em cada posição).
2. Escrever o vocabulário controlado (formas, sinônimos) e a lista de vizinhos antes de ler.
3. Varrer o corpus inteiro pelo vocabulário (`scripts/varredura.py`). Obter candidatas.
4. Triar uma a uma: **E** ente da relação; **A** ambígua (decisão do autor); **X** homônimo, cenário, categoria ou fonte; **O** outro objeto. Sem o termo: lista de vizinhas.
5. Famílias por incógnita entre as E (incógnita com as palavras da pergunta; frequência ≥ 2 forma família). Dominante: frequência acima do 3º quartil das recorrentes (com menos de 4 recorrentes, a maior). Descritor, código, linhas, isoladas.
6. Relação principal de cada E (inventário abaixo). Propositivas ("como propor", "que possibilidades…") recebem **P**, fora do inventário.
7. Dinâmica entre famílias: perguntas por mil reconstruídas nas janelas 1996–2000, 2001–05, 2006–10, 2011–15, 2016–20, 2021–24. Só descreve.
8. Dentro de cada família dominante: aplicar a regra A→B (abaixo).
9. Redigir o relatório e registrar teste, decisões e pendências no Projeto.

## Relações (Parte 3): 17 tipos mais S0

Identidade (2); inclusão (3); parte e todo (4); semelhança e diferença (5); grau ou ordem (6); oposição (7); analogia (8); causa e consequência (9); condição e condicionado (10); meio e fim (11); reciprocidade (12); agente e paciente (13); agente e instrumento (14); interação entre agentes (15); sucessão e simultaneidade (16); localização e contiguidade (17); representação (18); **S0** predicação ou sim/não, sem relação.

A relação principal é a que a resposta tem de estabelecer, identificada pelo que a pergunta interroga, não pela palavra interrogativa. "Em que medida" modaliza e não define tipo. Mediação não é relação. Relações secundárias à parte. Fronteiras instáveis: 11/13/14, 16/predicação, 13/18. A classe 12 é suspeita de receptáculo.

## Regra A (anterior) → B (posterior), dentro da família

1. B tem o mesmo núcleo de A? A resposta que A pede serviria a B sem reformulação? Não: não comparável (ou combinação candidata, se articula com outra família).
2. Mesmo núcleo: só ente empírico, arena, tempo ou espaço = **repetição**; novos meios, agentes, condições, escalas ou efeitos = **ampliação**; só categoria ou fonte = **variação**.
3. Muda a posição do sujeito ou B declara contestar o dado = **deslocamento de formulação** (candidata a modificação crítica).
4. Participação secundária ou outro ente = não comparável.
5. Ruptura e disrupção: não avaliáveis.

Mínimos: permanência = 2 trabalhos em anos diferentes; mudança familiar = 4 (2 antes, 2 depois); comparação densa = 10 ou mais. A primeira ocorrência na amostra não é a primeira no domínio.

## Relatório (Parte 7)

Cabeçalho (natureza experimental, responsabilidade, data, como foi feito); ficha de até 8 linhas; texto sem subtópicos, listas ou tabelas, com um parágrafo por pergunta básica na ordem: introdução, método, material e seleção, desde quando e quanto, foco, escopo, relações, dinâmica (Figura 1 no texto), análise de cada família dominante, o que o termo faz fora do polo, principais respostas, limites; árvore dos problemas em figura; Referências bibliográficas (ano, id, título); listas finais com perguntas na íntegra (famílias, isoladas, ambíguas, fora do polo, vizinhas), em ordem de ano. Formato: A4, margens 3 cm (laterais) e 2,5 cm (superior e inferior), Times New Roman 12, espaçamento simples, sem recuo, justificado; tabelas e legendas em corpo 10; cabeçalho corrente e numeração no rodapé. Números exatos com o recorte; verbos de cautela; cerca de 3.000 palavras com cinco famílias analisadas. Em cada análise de família dominante, nesta ordem: tamanho e contagens por janela; permanência do núcleo; repetição com outro ente, fonte ou recorte (≥ 2 perguntas citadas); variações; candidatas; indício de deslocamento; observação de que só as conclusões confirmariam.

## Reconstrução das perguntas (contexto)

O corpus vem do Jason-Resumo. A versão v0.2 copiava o verbo de ato do autor para a pergunta ("Como propor…"); a v0.3 corrige isso. Antes de comparar domínios, confira se todo o corpus está na mesma versão: misturar v0.2 e v0.3 altera a recorrência (efeito pequeno em "mulher", grande em "ensino de história").

## Limites

Skill de leitura única e experimental. Não decide casos ambíguos, não atribui autoria a partir de resumos e não afirma resultados de pesquisa a partir de perguntas.
