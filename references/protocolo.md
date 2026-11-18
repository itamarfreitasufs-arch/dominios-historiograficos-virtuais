# Protocolo Domínios historiográficos (versão completa de 18/11/2026)

Projeto IA Educa · Ferramenta Domínios historiográficos. Autor do modelo e das decisões: Itamar Freitas. Redação, classificação, leitura e contagem: Claude (IA), sob revisão do autor. Situação: em teste; nenhuma meta de acerto foi verificada. Texto de referência da skill `dominios-historiograficos-virtuais`; as inconsistências conhecidas estão em `auditoria.md`.

## 1. Finalidade

Permitir que um pesquisador declare "meu domínio histórico é X" e receba: (1) o pertencimento (N perguntas e progressão anual); (2) o foco e o escopo (incógnitas que se repetem e as que aparecem uma só vez); (3) as relações que as perguntas pedem; (4) a permanência e a mudança dentro de cada família, em nível de candidatas; (5) um relatório com ficha, texto, figuras e listas. Meta: precisão e cobertura de 90% ou mais no pertencimento, com o julgamento do autor como gabarito (não medida). Corpus: perguntas de pesquisa reconstruídas de resumos de teses e dissertações de História (1996–2024); universo previsto de cerca de 40 mil.

## 2. Princípios

1. O domínio é um campo científico (Bourdieu) organizado em torno de perguntas de pesquisa. É sempre virtual.
2. A unidade de análise é a pergunta reconstruída.
3. O domínio parte de uma palavra (ou expressão). Para expressão, o campo semântico é fixado por vocabulário controlado, com a palavra constitutiva ligada ao termo.
4. O polo vem declarado com o termo (ente e relação; mediação epistêmica; mediação contextual), com proposta do algoritmo. A mesma palavra pode ter polos diferentes.
5. Nada se força: nem classe, nome, relação, família ou pertencimento.
6. A máquina auxilia e o historiador decide.
7. Perguntas sempre na íntegra.
8. Malformadas ou de outras áreas não recebem tratamento especial.
9. A reconstrução pode regularizar a pergunta, mas não é preocupação forte; falha sistemática é corrigida no prompt.

## 3. Sintaxe e terminologia

Sintaxe: palavra interrogativa; ente (agente, paciente ou meio); relação (entre ente e predicado, ou entre dois entes); mediação epistêmica (fonte, método, categoria); mediação contextual (tempo, espaço, circunstâncias).

| Termo | Significado |
|---|---|
| Grupo (sintático) | Perguntas com o termo na mesma posição. Uma pergunta pode estar em mais de um grupo. |
| Grupo forte | O grupo do polo declarado; dá o N. |
| Grupos paralelos | Os dos polos não declarados; informados à parte. |
| Incógnita | O que a resposta terá de estabelecer sobre o ente, com as palavras da pergunta. Não é o tipo de relação. |
| Família | Perguntas de um grupo com a mesma incógnita, frequência 2 ou mais. Sem nome; código F + número pelo ano da pergunta mais antiga; descritor. |
| Descritor | Pergunta organizadora da família, escrita depois de formada. Não é critério de pertencimento. |
| Linha | Subdivisão da família: mesma arena ou mesmo ente especificado. Unidade da comparação longitudinal. |
| Pergunta isolada | Incógnita que aparece uma só vez. Sem código. |
| Incógnita dominante | Família com frequência acima do 3º quartil das recorrentes (menos de 4 recorrentes: a de maior frequência). Provisório. |
| Foco | As famílias, a dominante primeiro. |
| Escopo | Todas as incógnitas, com as isoladas na periferia. |
| Agrupamento | Perguntas da mesma relação com ente de mesmo tipo e papel (Parte 5). Só para o perfil. Não é família. |
| Vocabulário controlado | Lista escrita antes da leitura. Para termo composto, só formas em que a palavra constitutiva está ligada. |
| Termo vizinho | Termo que designa ente diferente, mas conta como campo semântico em qualquer posição. Definição pendente (ver auditoria). |

## 4. Parte 1: pertencimento

- P1.R1. O pesquisador declara termo e polo. O algoritmo propõe o polo mostrando em quantas perguntas o termo aparece em cada posição.
- P1.R2. Antes de ler, escrevem-se duas listas: formas e sinônimos; termos vizinhos.
- P1.R3. Leem-se todas as candidatas, uma a uma. A busca por palavra não decide.
- P1.R4. Dois registros independentes por ocorrência: o termo e a posição na sintaxe. O método só é buscado no polo epistêmico.
- P1.R5. O grupo forte é o do polo declarado e dá o N. Para ente e relação, o termo ocupa posição de ente, inclusive ente composto e qualificador ("ex-escrava"). Grupos paralelos não entram no N. Termo vizinho em posição fora dos polos informados fica fora do domínio. Conta-se uma vez em cada grupo.
- P1.R6. A resposta traz polo, N, lista com ano, termo e posição, progressão anual e os grupos paralelos à parte.
- P1.R7. Perguntas na íntegra.
- P1.R8. Malformadas e não históricas sem tratamento especial.
- P1.R9 (18/11/2026). Pergunta sem o termo nem forma do vocabulário não é forçada: fica em lista separada (vizinhas ou sem termo). Se a falta vem da reconstrução, o problema é dela; se vem do resumo, é insuficiência do resumo.
- Medida: precisão e cobertura de 90% ou mais sobre o grupo forte.

## 5. Parte 2: incógnita, família, foco e escopo

- P2.R1. Entram as perguntas de cada grupo sintático.
- P2.R2. Para cada pergunta, a incógnita com as palavras dela, o papel do ente e a relação principal.
- P2.R3. Observação a testar: com o ente paciente e um agente, a incógnita tende a ficar no sintagma do ente; com o ente agente, no predicado.
- P2.R4. Recorrente: frequência 2 ou mais; isolada: 1. Dominante: acima do 3º quartil das recorrentes. Corte provisório.
- P2.R5. Família não tem nome; tem código e descritor. A pergunta nova é comparada com as perguntas da família, nunca com o descritor.
- P2.R6. Não se força família; não se criam classes gerais para incógnitas diferentes.
- P2.R7. Pergunta com duas incógnitas de famílias diferentes é registrada nas duas; conta-se uma vez e, à parte, os vínculos.
- P2.R8. Mediações anotadas ao lado; não definem a família.
- P2.R9. Leitura provisória dentro da família, por ano. Repetição: mesma incógnita, muda a mediação contextual. Variação: mesma incógnita, muda a mediação epistêmica ou o ente é especificado. Inovação candidata: pergunta isolada sem antecedente no domínio.
- P2.R10. "Candidata" é o grau máximo. A primeira ocorrência na amostra não é a primeira no domínio.
- P2.R11. Foco = famílias (dominante primeiro). Escopo = todas as incógnitas. A razão sobre o corpus é hipótese pendente.
- P2.R12. Perguntas na íntegra.
- P2.R13 (17/11/2026). Linha é subdivisão da família. Código: o da família mais número (F16.1), pela ordem do ano mais antigo (proposta, a confirmar).

## 6. Parte 3: relações

Aplica-se a todas as perguntas, independentemente do domínio. Serve ao perfil do corpus e como aproximação da incógnita.

| Grupo | Código | Tipo |
|---|---|---|
| Classe | 2 | Identidade |
| Classe | 3 | Inclusão (espécie e gênero) |
| Classe | 4 | Parte e todo |
| Comparação | 5 | Semelhança e diferença |
| Comparação | 6 | Grau ou ordem |
| Comparação | 7 | Oposição |
| Comparação | 8 | Analogia |
| Dependência | 9 | Causa e consequência |
| Dependência | 10 | Condição e condicionado |
| Dependência | 11 | Meio e fim (função) |
| Dependência | 12 | Reciprocidade (intercomplementaridade) |
| Ação | 13 | Agente e paciente |
| Ação | 14 | Agente e instrumento |
| Ação | 15 | Interação entre agentes |
| Tempo e espaço | 16 | Sucessão e simultaneidade (inclui permanência e ruptura) |
| Tempo e espaço | 17 | Localização e contiguidade |
| Signo | 18 | Representação |
| Sem relação | S0 | Predicação ou verificação sim/não |

O tipo 1 (inerência) foi absorvido pela predicação.

- P3.R1. Entram todas as perguntas.
- P3.R2. Relação principal: a que a resposta terá de estabelecer, pelo que a pergunta interroga e não pela palavra interrogativa.
- P3.R3. Relações secundárias à parte. Contam-se as perguntas pela principal e os vínculos pela soma.
- P3.R4. Predicação e sim/não que só atribui predicado ficam em S0. Se predica e declara relação, vale a relação.
- P3.R5. Sim/não é forma, não tipo: coluna própria.
- P3.R6. A palavra interrogativa não decide. "Em que medida" modaliza.
- P3.R7. Mediação não é relação.
- P3.R8. Perguntas na íntegra no anexo.
- P3.R9 (provisória, 18/11/2026). Pergunta propositiva recebe o código P, fora do inventário. Se pequena ou residual, fica separada para decisão do autor.

## 7. Parte 4: grupos paralelos

- P4.R1. Entram as perguntas em que um termo do campo ocupa posição de mediação (fonte, categoria, espaço, tempo, circunstância). O método não é buscado.
- P4.R2. Uma pergunta do grupo forte entra também aqui quando o termo ocupa posição de mediação. Conta-se uma vez em cada grupo.
- P4.R3. Dois registros por ocorrência: termo e posição; transcreve-se o trecho.
- P4.R4. Mesma incógnita e mesma posição do termo formam família. Corte e dominante seguem P2.R4.
- P4.R5. Códigos FE (epistêmico) e FC (contextual). Isoladas sem código.
- P4.R6. Perguntas na íntegra.
- P4.R7 (17/11/2026, noite). Os usos em mediação epistêmica e contextual não constituem o domínio; aparecem em texto separado.

## 8. Parte 5: perfil por relação

Árvore de agrupamentos (47 no piloto: 22 fortes e 25 frouxos) cortada pela relação principal. Por decisão de 17/11/2026, fica como perfil das relações, não como identificação de domínios. O que a versão 1 chamava de "família" chama-se "agrupamento".

## 9. Parte 6: análise temporal dentro da família

A dinâmica entre famílias é só descrição. Permanência, inovação e disrupção são analisadas no interior de cada família dominante. Fontes: Protocolo de análise temporal das proposições v2 (21/09/2026) e o artigo sobre o pós-abolição; onde divergem, vale o artigo.

### 9.1 Definições

- Permanência (repetição relacional): retomada do núcleo de uma resposta em trabalhos distintos. A frequência não demonstra verdade nem estagnação.
- Ampliação cumulativa: o núcleo é preservado e recebe novos meios, agentes, condições, escalas ou efeitos.
- Inovação combinatória: articulação de componentes antes separados que reorganiza a explicação de uma questão comparável. Exige antecedentes e diferença explicativa. Nova fonte, localidade ou associação temática não basta.
- Modificação crítica: corrige, restringe ou altera um componente relevante de interpretação anterior identificável.
- Ruptura proposicional local: alternativa incompatível com relação antes sustentada.
- Disrupção longitudinal: ruptura local, mais retomada da alternativa por trabalhos posteriores comparáveis, mais deslocamento da relação antes dominante.
- Deslocamento não comparável e marco inicial (protocolo v2).

### 9.2 O que a unidade "pergunta" muda

A base tem perguntas, não respostas. `resposta_minima` descreve o tipo de resposta pedido. (1) Permanência e ampliação podem ser lidas nas perguntas. (2) Modificação crítica, ruptura e disrupção dependem do que as pesquisas afirmam: no máximo, candidata. (3) Força da afirmação não existe em pergunta; substitutos: `marcador`, `qualificador_compromisso`, `lacuna`. (4) A maioria das perguntas é "derivada_objetivo", com confiança média ou baixa.

### 9.3 Mínimos de evidência

Permanência: duas respostas de trabalhos distintos, em anos diferentes. Mudança familiar: quatro trabalhos (duas anteriores e duas posteriores comparáveis). Comparação densa: dez ou mais. Os limiares dimensionam a evidência; não são testes estatísticos.

### 9.4 Ordem e contagem

Ordem pelo ano de defesa. Trabalhos do mesmo ano são contemporâneos. Cada registro é um trabalho. Janelas: 1996–2000, 2001–05, 2006–10, 2011–15, 2016–20, 2021–24, com taxas por mil reconstruídas.

### 9.5 Componentes de cada pergunta

Ente (em geral especificado ou nominal); núcleo (relação e incógnita, incluindo a posição do sujeito); mediação contextual; mediação epistêmica; modalidade (`lacuna`, `marcador`, `qualificador_compromisso`).

### 9.6 Regra A → B

1. O núcleo de B é o de A? Se não, não comparável; se B articula o núcleo de A com o de outra família, combinação candidata.
2. Mesmo núcleo: só ente empírico, arena, tempo ou espaço = repetição; novos meios, agentes, condições, escalas ou efeitos = ampliação; só categoria ou fonte = variação.
3. Muda a posição do sujeito (participar para protagonizar) ou B declara contestar o dado: deslocamento de formulação, candidata a modificação crítica.
4. Participação secundária ou outro ente: não comparável.
5. Ruptura e disrupção não se avaliam com perguntas.

## 10. Parte 7: forma da resposta (relatório)

Estrutura: cabeçalho; ficha (até 8 linhas); relatório em prosa sem subtópicos, listas ou tabelas (um parágrafo por pergunta básica; Figura 1 da dinâmica depois do parágrafo de dinâmica); árvore dos problemas (figura); Referências bibliográficas (ano, id, título); listas finais (famílias, isoladas, ambíguas, fora do polo, vizinhas), em ordem de ano.

Formato: A4; margens 3 cm (esq./dir.) e 2,5 cm (sup./inf.); Times New Roman 12; espaçamento simples; sem recuo; justificado; tabelas e legendas em corpo 10; cabeçalho corrente "Projeto IA Educa · Domínios historiográficos · Relatório experimental · data" e numeração no rodapé.

Retórica: primeiro parágrafo de introdução; dois últimos de conclusão, sem esses títulos; logo depois da introdução, parágrafo de método.

| Parágrafo | Pergunta básica |
|---|---|
| 1 | Do que trata o relatório e como se organiza? |
| 2 | Como o domínio foi construído? |
| 3 | Sobre que material e com que seleção? |
| 4 | Desde quando e quanto? |
| 5 | O que mais se pergunta? |
| 6 | O que se pergunta menos? |
| 7 | Que relações as perguntas pedem? |
| 8 | Como as famílias entram e para onde tendem? (Figura 1) |
| 9 em diante | O que permanece, o que se acrescenta e o que muda dentro de cada família dominante? |
| seguinte | O que o termo faz fora do polo? |
| penúltimo | Quais as principais respostas? |
| último | Quanto vale a resposta? |

Regras: R1 um parágrafo por pergunta básica; R2 números exatos com recorte; R3 cada família com descritor e exemplos, com citação (ano, id curto); R4 família sem nome; R5 verbos de cautela; R6 descrever sem explicar causas nem avaliar o campo; R7 módulo sem resultado é dito; R8 cerca de 3.000 palavras com cinco famílias; R9 relação principal atribuída por um leitor; R10 análise longitudinal nas dominantes (ordem: tamanho e contagens por janela; permanência; repetição com ao menos duas perguntas; variações; candidatas; deslocamento; observação de que só as conclusões confirmariam; ruptura e disrupção não avaliáveis uma vez, no fim); R11 fonte como única diferença é variação; categoria em aberto; R12 mais exemplos por família; R13 Referências antes das listas.

Árvore: nível 1 família (descritor, número, ano mais antigo); nível 2 linhas; até cerca de 25 nós por figura. Dinâmica: linhas por janela, perguntas por mil, famílias dominantes. Listas: ano, id, pergunta íntegra e confiança.

## 11. Procedimento operacional

1. Declarar termo e polo. 2. Escrever o vocabulário (formas, sinônimos, vizinhos) antes de ler. 3. Varrer o corpus completo. 4. Triagem uma a uma: E, A, X, O; sem o termo, vizinhas. 5. Famílias por incógnita entre as E; descritor; código; linhas; isoladas. 6. Relação principal; marcar P. 7. Dinâmica entre famílias e análise dentro das dominantes. 8. Relatório (DOCX e página). 9. Registro no Projeto.

Exemplo de vocabulário por expressão ("ensino de história"): ensino de história, aprendizagem histórica, educação histórica, ensinar história, disciplina história (ou disciplina escolar história), professor de história, aluno de história, currículo de história, livro didático de história, aula de história, didática da história. "Ensino" sozinho não entra. Modelo "mulher": mulher, mulheres, feminino e derivados; "gênero" fora; feminismo e maternidade pendentes.

## 12. Reconstrução das perguntas (Jason-Resumo)

O prompt v0.2 induzia o modelo a copiar o verbo de ato do autor para dentro da pergunta (12,8% começavam por "Como" + infinitivo). A v0.3: a pergunta não pode ser "Como + verbo do ato do autor" (o verbo vai para `qualificador_compromisso`); propostas viram pergunta sobre o objeto, e se só há um produto o modelo se abstém; lacuna "outra" exige justificativa; rejeição programática de resultados fora do padrão, exceto `explicita`. Estado em 18/11/2026: 1.805 registros reprocessados em v0.3, todos válidos; reprocessamento integral do universo em andamento.

## 13. Decisões do autor

15/11/2026: (1) guardar o protocolo anterior e construir novo; (2) padronizar categorias da sintaxe, "borda" rejeitada; (3) "marco" vira "mediação contextual"; (4) toda tabela com pergunta completa; (5) classe não obrigatória; (6) família sem nome; (7) inventariar relações pela lógica; (8) predicação e sim/não sem relação; (9) hipótese pendente da dispersão de relações ("babel").

17/11/2026: (10) "alforria" é termo vizinho e conta em qualquer posição; (11) mediação epistêmica informada à parte; (12) método fora da lista; (13) classificação por mediação só com termo como fonte, categoria ou contexto; (14) polo declarado com o termo; (15) domínios partem de uma palavra, a relação serve ao perfil; (16) camada 1 grupo, camada 2 incógnita, família incógnita recorrente; (17) incógnitas explícitas; (18) viés da reconstrução não é preocupação forte; (19) corte por quartis; (20) hipótese pendente foco, escopo e razão; (21) "gênero" não é "mulher"; (22) Parte 5 como perfil; (23) "mulher" restrito ao ente na relação; (24) teste sobre cerca de 14 mil perguntas; (25) análise de permanência, inovação e disrupção por família; (26) descritor depois de formada; (27) linha subdivisão da família; (28) participar e protagonizar separados por ora, categoria em aberto; (29) forma da resposta; (30) o produto é um relatório.

18/11/2026: (31) "ensino de história" é expressão; (32) não se força: sem "história" (ou "memória") fica em lista; (33) "como propor" residual fica separado; (34) corrigir o prompt (v0.3), varrer e só depois voltar ao relatório de ensino; (35) relatório com parágrafo de método, mais exemplos, citação e Referências; (36) site: seletor dentro de Filtros e base de 14.850 registros; (37) novo domínio "conceito" ("História dos conceitos").

## 14. Pendências

Gerais: metas de 90% não testadas (falta segundo juiz e concordância); redefinir "termo vizinho"; classe 12 como receptáculo; fronteiras 11/13/14, 16/predicação, 13/18; tipos 2, 3, 6 e 17 sem ocorrência principal; confirmar se classificação usa só a pergunta ou também título e resumo; termos de polo epistêmico e contextual; nível de abstração do inventário de incógnitas; calibração do corte por quartis; comparação como relação ou método; hipóteses I1–I3 e L não calculadas; Parte 3 com terminologia antiga em seções de "escravo/escravismo" e "babel"; Parte 6: participar/protagonizar, categoria, fonte (R11), código da linha, unificar Variação e ampliação; Parte 7: aprovar R10, medir precisão e cobertura, formar linhas, revisar descritores, segundo leitor.

Mulher: 163 ambíguas (A); feminismo e maternidade; F16 e linhas pela relação.

Ensino de História: perguntas propositivas ("ensino como fim"?); regra para resumos com proposta e diagnóstico; F4 do piloto; refazer triagens com v0.3 (feito nos Testes 10 e 11).
