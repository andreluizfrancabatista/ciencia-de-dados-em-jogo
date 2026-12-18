# Sumário esquemático: Ciência de Dados em Jogo: Limpeza de Dados com pandas

Aprovado em 18/12/2026.

## Princípios deste volume

- Narrativa: Tamanduá F.C., de Vila Serena, na Copa do Planalto (10 clubes, turno e returno). O leitor é "você", a nova pessoa cientista de dados do clube, ao lado de Seu Valdir (técnico), Dona Celeste (presidente) e Tonhão (capitão).
- Fio da história: o livro segue a campanha do jogo. O Capítulo 1 acontece depois da rodada 6 (último lugar, 2 pontos, saldo -7, como na tabela do jogo). Como no jogo, a fase n corresponde à rodada 6 + n: o Capítulo 2 (fases 1 e 2) cobre as rodadas 7 e 8, o Capítulo k (de 3 a 11) corresponde à rodada 6 + k, e o Capítulo 12 é a final contra o Ipê Roxo.
- Eixo "do dado à decisão": cada abertura apresenta a decisão que os dados vão apoiar (escalar, contratar, cobrar o patrocinador) e cada resumo termina mostrando o que mudou depois da limpeza.
- "Regra, não remendo": a limpeza é escrita como regra, não como correção de linhas específicas. Os exercícios de nível 3 trazem dois arquivos (`x.csv` e `x-2.csv`): o leitor escreve a solução no primeiro e confere se ela funciona no segundo sem alterar o código, como o dataset oculto do jogo.
- Dados do livro: exemplos e exercícios usam **setores do clube que não aparecem no jogo** (escolinha, peneira, cantina, loja, patrocínio, Kombi, torcida) e nunca repetem as soluções das fases.
- Limpeza por regra: quem decide o que é sujeira é a regra de negócio, declarada em bloco próprio. A limpeza por estatística (outliers por IQR e z-score) fica para o vol. 2.
- Fora do escopo, como no jogo: `merge`, `groupby` e visualização. Ficam para o vol. 2.
- pandas 3, a mesma versão do jogo. Os comportamentos novos (texto com tipo `str` por padrão, copy-on-write) aparecem nos blocos Erro comum.
- Resultados sempre gerados na compilação com `{.python .resultado}`, a partir dos arquivos de `dados/`. Diferente do SQL, os blocos de um capítulo compartilham a mesma sessão: um `df` criado num bloco continua valendo no seguinte.

## Dados do livro (`dados/`)

CSVs gerados por `ferramentas/gerar_dados.py`, com semente fixa, para que os resultados nunca mudem. Cada capítulo tem também um notebook no Colab (`notebooks/`).

| Arquivo | Setor | Problema | Capítulo |
|---|---|---|---|
| `resultados.csv` e `resultados-2.csv` | campanha | um jogo repetido (o mesmo calendário e os mesmos placares do jogo) | 1 |
| `escolinha.csv` | escolinha | nenhum para limpar: só explorar | 2 |
| `cantina.csv` | cantina | nenhum para limpar: só explorar | 2 (exercícios) |
| `testes_fisicos.csv` | preparação física | ausentes em colunas essenciais e não essenciais | 3 |
| `peneira.csv` | peneira | ausentes nas notas dos avaliadores | 3 (exercícios) |
| `publico.csv` | bilheteria do turno | ausentes cuja decisão muda o uso (média x tendência) | 4 |
| `kombi.csv` | Kombi | hodômetro com leituras faltando (preencher com o anterior faz sentido) | 4 (exercícios) |
| `inscricoes_peneira.csv` | peneira | duplicatas exatas e por nome + nascimento | 5 |
| `pedidos_loja.csv` | loja | pedido enviado duas vezes | 5 (exercícios) |
| `patrocinios.csv` | patrocínio | "R$ 2.500,00", "10%", "-" | 6 |
| `loja.csv` | loja | preços e pesos como texto ("1,5 kg") | 6 (exercícios) |
| `viagens_kombi.csv` | Kombi | datas e horas em quatro formatos | 7 |
| `mensalidades.csv` | escolinha | vencimentos misturados e "a combinar" | 7 (exercícios) |
| `torcida.csv` | torcida | e-mails, telefones e nomes com espaços e maiúsculas | 8 |
| `patrocinadores.csv` | patrocínio | razão social com variações | 8 (exercícios) |
| `turmas_escolinha.csv` | escolinha | "sub-11", "Sub 11", "sub11"; "V. Serena" | 9 |
| `estoque_cantina.csv` | cantina | produtos e fornecedores com muitos nomes | 9 (exercícios) |
| `testes_fisicos_2.csv` | preparação física | tempos impossíveis, idade fora da faixa, minutos acima do limite | 10 |
| `vendas_cantina.csv` | cantina | quantidade negativa, preço zero | 10 (exercícios) |
| `planilha_federacao_base.csv` | categorias de base | colunas com nomes ruins, `Unnamed: 7`, colunas redundantes | 11 |
| `planilha_patrocinio.csv` | patrocínio | idem | 11 (exercícios) |
| `promovidos.csv` e `promovidos-2.csv` | categorias de base | todos os problemas juntos | 12 |
| `scout_ipe.csv` e `scout_ipe-2.csv` | scout do adversário | todos os problemas juntos | 12 (exercícios) |

## Pré-textuais e partes iniciais

- **Folha de rosto e verso**: padrão da série Banco de Dados na prática; ISBN, DOI e ficha a definir.
- **Apresentação**: a sala de aula de Ciência de Dados; o jogo Faxineiro de Dados; a série Ciência de Dados em Jogo (três volumes, cada um usado sozinho); os princípios "do dado à decisão" e "regra, não remendo"; o Pare e pense do CRP e a IA na prática.
- **Como usar este livro**: o que se espera saber (Python básico, nenhum pandas); roteiro de estudo (ler, jogar a fase, fazer os exercícios no Colab); como o jogo corrige (dataset visível e oculto); "Para o professor", curto: sequência em aulas e tempo previsto. A narrativa da Vega-3 do jogo não é citada.
- **Convenções usadas neste livro**: blocos (Regra de negócio, Dica, Erro comum, Pare e pense, IA na prática, Exercício, Missão no jogo); código e resultado; os dois arquivos dos exercícios de nível 3.
- **O Tamanduá F.C.** (página do universo): Seu Valdir, Dona Celeste e Tonhão em cartões grandes; o elenco que aparece no livro (Paredão, Rato, Foguinho, Bigode) num quadro; a Copa do Planalto e a tabela depois da rodada 6.

## Capítulo 1. Seis jogos sem vencer: por que limpar dados

- **Abertura**: Dona Celeste mostra a planilha da campanha. A média de gols sofridos assusta, mas a planilha tem sete jogos e foram seis (o jogo da rodada 3 está copiado).
- **Decisão**: o que mudar no time para a rodada 7.
- **Objetivos**: explicar o que é dado sujo e por que ele leva a decisões erradas; abrir um CSV no Colab; reconhecer `DataFrame` e `Series`; selecionar colunas e filtrar linhas com condições; entender a ideia de "regra, não remendo".
- **Seções**:
  1. Dado sujo, decisão errada: a média com o jogo repetido e sem ele.
  2. O ambiente: Colab, `import pandas as pd`, `pd.read_csv`.
  3. `DataFrame` e `Series`: linhas, colunas, índice, tipos.
  4. Selecionar: `df["coluna"]`, `df[["a", "b"]]`, `loc`.
  5. Filtrar com condições: máscaras booleanas, `&`, `|`, `~`.
  6. Regra, não remendo: apagar a linha 4 à mão x escrever a regra que remove jogos repetidos.
  7. O caminho do livro: as 11 rodadas até a final.
- **Blocos**: Regra de negócio (a Copa tem 10 clubes e cada um joga uma vez por rodada); Erro comum (usar `and` no lugar de `&` numa máscara); Pare e pense (antes): que decisão estes dados vão apoiar?
- **IA na prática**: pedir a uma IA a média de gols a partir do CSV colado no chat e comparar com a média calculada no pandas depois de remover o jogo repetido.
- **Exercícios** (5, `resultados.csv`): selecionar colunas (1); filtrar jogos em casa (1); contar derrotas com máscara (2); dizer por que a linha repetida muda a média (2); escrever a regra para achar a linha repetida sem olhar o arquivo (3).
- **Missão no jogo**: abrir o jogo, escolher o Tamanduá e conferir a tabela da Copa (2 pontos, saldo -7). Captura: `cap1-campanha.png`.
- **Resumo**: o que mudou: com seis jogos, a defesa é ruim, mas não tão ruim quanto parecia.

## Capítulo 2. A planilha do elenco: explorar antes de limpar

- **Abertura**: Seu Valdir escala "no feeling". Antes de mexer em qualquer coisa, você quer entender os dados. Rodadas 7 e 8.
- **Decisão**: quantas turmas a escolinha precisa abrir (exemplo do capítulo).
- **Objetivos**: usar `head`, `tail`, `shape`, `info`, `dtypes`, `describe`, `value_counts`, `unique`, `nunique` e `isna().sum()`; responder perguntas sobre um dataset sem alterá-lo; reconhecer sinais de sujeira (tipo `str` numa coluna numérica, contagens estranhas).
- **Seções**:
  1. Primeiro olhar: `head`, `shape`, `info`.
  2. Resumo numérico: `describe`.
  3. Categorias: `value_counts`, `unique`, `nunique`.
  4. Ausentes por coluna: `isna().sum()`.
  5. Lista de suspeitas: o que anotar antes de limpar.
- **Blocos**: Dica (`value_counts(dropna=False)`); Erro comum (`describe` ignorar colunas de texto e esconder números guardados como texto); Pare e pense (antes): o que eu espero encontrar em cada coluna?
- **IA na prática**: pedir a uma IA um "relatório de qualidade" de `escolinha.csv` e conferir cada afirmação com um comando.
- **Exercícios** (5, `cantina.csv`): linhas e colunas (1); tipos (1); produto mais vendido (2); coluna com mais ausentes (2); lista de suspeitas justificada (3).
- **Missão no jogo**: fases 1 e 2. Capturas: `cap2-fase01.png`, `cap2-fase02.png`.
- **Resumo**.

## Capítulo 3. O colete de GPS: valores ausentes

- **Abertura**: a preparação física quer saber quem está pronto para jogar, mas metade dos testes tem buracos. Rodada 9.
- **Decisão**: quem fica no banco por falta de condição física.
- **Objetivos**: reconhecer `NaN`, `None` e `pd.NA`; remover linhas sem informação essencial com `dropna(subset=...)`; preencher com `fillna` (constante, média, mediana); escolher entre média e mediana; converter a coluna de volta para inteiro; entender que a ordem das operações muda o resultado.
- **Seções**:
  1. Como o pandas representa o ausente.
  2. Essencial ou não: `dropna(subset=...)`.
  3. Preencher: `fillna` com constante, média e mediana.
  4. Média ou mediana?
  5. A ordem importa: mediana antes e depois de remover linhas.
  6. De volta ao inteiro: `astype("Int64")` e `astype(int)`.
  7. O `dropna` e o `fillna` em detalhe: `subset`, `how`, `thresh`, `axis`; `fillna` com constante, estatística, dicionário e outra coluna; quando usar e quando evitar cada um.
- **Blocos**: Regra de negócio (teste sem atleta não pode ser atribuído a ninguém); Erro comum (`df.fillna(...)` sem atribuir o resultado); Erro comum (`int` com `NaN` na coluna); Pare e pense (durante): este ausente significa "zero", "não medido" ou "não se aplica"?
- **IA na prática**: pedir a uma IA o código de limpeza e verificar se ela calculou a mediana antes ou depois de remover as linhas.
- **Exercícios** (5, `peneira.csv`): contar ausentes (1); remover sem candidato (1); preencher nota com a mediana (2); justificar média ou mediana (2); regra testada em `peneira-2.csv` (3).
- **Missão no jogo**: fase 3. Captura: `cap3-fase03.png`.
- **Resumo**.

## Capítulo 4. A balança do goleiro: remover, preencher ou marcar?

- **Abertura**: a diretoria quer baixar o ingresso de 15 para 10 reais, porque o público caiu; a catraca quebrou em três jogos e o preço só foi anotado quando mudou. Rodada 10.
- **Decisão**: manter o preço do ingresso ou baixá-lo.
- **Objetivos**: comparar remover, preencher e marcar; `ffill` e `bfill` (com `limit`); `interpolate` (com `limit_area="inside"`); marcar com `isna()`; `diff`; escolher a estratégia pelo uso.
- **Seções**:
  1. O mesmo vazio, várias decisões.
  2. Remover: a média resiste, a sequência quebra (`diff`).
  3. Repetir o vizinho: `ffill` e `bfill` (o preço anotado só quando muda; o `ffill` mente no público).
  4. Interpolar: `interpolate`, e o que ele faz nas pontas.
  5. Marcar: estimar sem esconder.
  6. Decidir pelo uso: receita por temporada e quadro com todas as estratégias dos Capítulos 3 e 4.
- **Blocos**: Regra de negócio (preço anotado só quando muda; público vazio = catraca quebrada); Erro comum (`fillna(method="ffill")`, removido no pandas 3); Erro comum (`interpolate` copia o último valor no fim); Dica (marcar antes de preencher); Pare e pense (depois).
- **IA na prática**: pedir a "melhor forma" de tratar os ausentes e observar se a IA pergunta o uso (e se usa o `method="ffill"`).
- **Exercícios** (5, `kombi.csv` e `kombi-2.csv`, hodômetro e litros): contar (1); litros vazio = 0 (1); `ffill` x `interpolate` com `diff` (2); as pontas (2); função `tratar_kombi` testada no segundo arquivo (3).
- **Missão no jogo**: fase 4. Captura: `cap4-fase04.png`.
- **Resumo**.

## Capítulo 5. Sócios em dobro: duplicatas

- **Abertura**: a peneira tem 40 vagas e 52 inscritos, mas vários se inscreveram duas vezes. Rodada 11.
- **Decisão**: quantos horários de peneira marcar.
- **Objetivos**: distinguir duplicata exata de duplicata por subconjunto de colunas; usar `duplicated` e `drop_duplicates` com `subset` e `keep`; escolher que registro manter; reconhecer duplicatas que só aparecem depois de padronizar o texto.
- **Seções**:
  1. Duplicata exata: `duplicated()`.
  2. A mesma pessoa, duas linhas: `subset`.
  3. Qual manter: `keep="first"`, `"last"` e `False`.
  4. A ordem do arquivo como regra.
  5. Duplicatas escondidas: "Ana Souza" e "ana souza " (ponte para o Capítulo 8).
- **Blocos**: Regra de negócio (a mesma pessoa é nome + data de nascimento; vale a última inscrição); Erro comum (`drop_duplicates()` sem `subset` não pega a mesma pessoa com telefone diferente); Pare e pense (durante): o que torna duas linhas "a mesma coisa" neste problema?
- **IA na prática**: pedir a uma IA para remover duplicatas e verificar qual registro ela manteve.
- **Exercícios** (5, `pedidos_loja.csv`): contar duplicatas exatas (1); remover (1); definir a chave do pedido (2); manter o mais recente (2); regra testada em `pedidos_loja-2.csv` (3).
- **Missão no jogo**: fase 5. Captura: `cap5-fase05.png`.
- **Resumo**.

## Capítulo 6. Bilheteria em reais (e em texto): números que são texto

- **Abertura**: o patrocinador diz que pagou mais do que o clube registrou, e a soma da planilha dá erro. Rodada 12.
- **Decisão**: cobrar ou não a diferença do patrocinador.
- **Objetivos**: reconhecer números guardados como texto; usar métodos `.str` (`replace`, `strip`); converter com `astype` e `pd.to_numeric(errors="coerce")`; tratar o formato brasileiro (ponto de milhar, vírgula decimal); converter porcentagens; decidir o que vira `NaN` e o que vira zero.
- **Seções**:
  1. Por que a soma dá erro (ou concatena).
  2. Tirar o que não é número: "R$", espaços, "%".
  3. O formato brasileiro: a ordem das trocas de ponto e vírgula.
  4. `astype` x `pd.to_numeric(errors="coerce")`.
  5. Símbolos com significado: "-" como zero.
- **Blocos**: Regra de negócio ("-" significa sem pagamento no mês: zero); Erro comum ("1.315" lido como 1,315 em vez de 1315); Erro comum (`str.replace(".", "")` com regex); Pare e pense (depois): conferi a soma com um valor que eu sei de cabeça?
- **IA na prática**: pedir a uma IA o código de conversão e testar com "1.315" e "1.315,40".
- **Exercícios** (5, `loja.csv`): identificar colunas numéricas em texto (1); converter preço (1); converter peso em "1,5 kg" (2); porcentagem de desconto (2); regra testada em `loja-2.csv` (3).
- **Missão no jogo**: fase 6. Captura: `cap6-fase06.png`.
- **Resumo**.

## Capítulo 7. Quatro jeitos de escrever uma data: datas

- **Abertura**: a Kombi chegou atrasada a dois jogos, e a planilha de viagens tem datas de todo jeito. Rodada 13.
- **Decisão**: a que horas a Kombi precisa sair para os jogos fora de casa.
- **Objetivos**: converter com `pd.to_datetime`; usar `dayfirst`, `format` e `format="mixed"`; tratar textos como "a definir" com `errors="coerce"` (`NaT`); extrair partes da data com `.dt`; calcular diferenças de tempo.
- **Seções**:
  1. Data como texto: o que não dá para fazer.
  2. `pd.to_datetime` e o dia antes do mês.
  3. Formatos misturados: `format="mixed"`.
  4. O que não é data: `errors="coerce"` e `NaT`.
  5. Usar a data: `.dt.day_name()`, `.dt.hour`, diferença entre saída e chegada.
- **Blocos**: Regra de negócio (datas com barra, hífen ou ponto vêm com o dia antes do mês); Erro comum (03/04 virar 4 de março); Pare e pense (durante): esta data ambígua tem um jeito de ser conferida?
- **IA na prática**: pedir a uma IA para converter as datas e verificar o que ela fez com "03/04/2026".
- **Exercícios** (5, `mensalidades.csv`): converter um formato (1); converter os mistos (1); tratar "a combinar" (2); mensalidades vencidas numa data de referência (2); regra testada em `mensalidades-2.csv` (3).
- **Missão no jogo**: fase 7. Captura: `cap7-fase07.png`.
- **Resumo**.

## Capítulo 8. Zagueiro, ZAGUEIRO e “ zagueiro ”: texto padronizado

- **Abertura**: o clube quer mandar um aviso para a torcida, mas metade dos e-mails não serve e há torcedores repetidos. Rodada 14.
- **Decisão**: para quantas pessoas mandar o aviso.
- **Objetivos**: usar `str.strip`, `str.lower`, `str.upper`, `str.title`; reduzir espaços repetidos com `str.replace` e regex; extrair só os dígitos de um telefone; saber quando não mudar a capitalização.
- **Seções**:
  1. Espaços invisíveis: `strip`.
  2. Maiúsculas e minúsculas: quando padronizar e quando não.
  3. Espaços no meio: regex `\s+`.
  4. Só os dígitos: `str.replace(r"\D", "", regex=True)`.
  5. Depois de padronizar: as duplicatas do Capítulo 5 aparecem.
- **Blocos**: Regra de negócio (e-mail sempre em minúsculas; nome de pessoa mantém a capitalização); Erro comum (`str.title()` em "da Silva" e "McDonald"); Pare e pense (depois): a padronização mudou alguma informação?
- **IA na prática**: pedir a uma IA uma regex para telefones e testá-la em cinco formatos diferentes.
- **Exercícios** (5, `patrocinadores.csv`): remover espaços (1); padronizar maiúsculas (1); reduzir espaços repetidos (2); contar patrocinadores distintos depois de padronizar (2); regra testada em `patrocinadores-2.csv` (3).
- **Missão no jogo**: fase 8. Captura: `cap8-fase08.png`.
- **Resumo**.

## Capítulo 9. Ipê Roxo, ipe roxo, IPÊ ROXO: categorias com muitos nomes

- **Abertura**: a escolinha tem "sub-11", "Sub 11" e "sub11", e o relatório para a prefeitura mostra seis turmas onde há três. Rodada 15.
- **Decisão**: quanto pedir de verba para cada turma.
- **Objetivos**: listar as variações com `value_counts`; unificar com `replace` e `map` (dicionário de nomes oficiais); usar `str.extract` para tirar a informação útil; usar o tipo `category`; tratar o que não está no dicionário.
- **Seções**:
  1. Uma categoria, muitos nomes.
  2. Normalizar primeiro: minúsculas, acentos, espaços.
  3. O dicionário de nomes oficiais: `replace` x `map`.
  4. Extrair o número da turma: `str.extract`.
  5. O que sobrou fora do dicionário.
  6. O tipo `category`.
- **Blocos**: Regra de negócio (as turmas oficiais são sub-9, sub-11 e sub-13); Erro comum (`map` transformar em `NaN` tudo o que não está no dicionário); Dica (conferir com `value_counts` antes e depois); Pare e pense (durante): esta variação é a mesma categoria ou outra?
- **IA na prática**: pedir a uma IA o dicionário de nomes e conferir se ela inventou alguma categoria.
- **Exercícios** (5, `estoque_cantina.csv`): listar variações (1); unificar um fornecedor (1); dicionário de produtos (2); `str.extract` do tamanho da embalagem (2); regra testada em `estoque_cantina-2.csv` (3).
- **Missão no jogo**: fase 9. Captura: `cap9-fase09.png`.
- **Resumo**.

## Capítulo 10. Trinta e sete gols numa partida: valores impossíveis e regras de negócio

- **Abertura**: um atleta da base correu 30 metros em 1,2 segundo. Rodada 16.
- **Decisão**: quem da base sobe para treinar com o profissional.
- **Objetivos**: transformar uma regra de negócio em máscara booleana; decidir entre remover, limitar com `clip` ou trocar por `NaN`; validar relações entre colunas; usar `between`.
- **Seções**:
  1. Impossível x improvável (e por que o improvável fica para o vol. 2).
  2. A regra vira máscara: `between`, comparações.
  3. Remover a linha.
  4. Limitar com `clip`.
  5. Trocar por `NaN` e tratar como ausente.
  6. Regras entre colunas: gols ≤ finalizações, chegada depois da saída.
- **Blocos**: Regra de negócio (idade entre 16 e 45 anos; tempo de 30 m acima de 3,5 s); Erro comum (aplicar a regra numa coluna que ainda é texto); Pare e pense (antes): quem definiu esta regra e ela vale para todo o arquivo?
- **IA na prática**: pedir a uma IA para "remover os outliers" e mostrar que ela usa estatística onde havia uma regra de negócio.
- **Exercícios** (5, `vendas_cantina.csv`): achar quantidades negativas (1); remover (1); limitar com `clip` (2); regra entre preço e total (2); regra testada em `vendas_cantina-2.csv` (3).
- **Missão no jogo**: fase 10. Captura: `cap10-fase10.png`.
- **Resumo**.

## Capítulo 11. O relatório da federação: colunas

- **Abertura**: a federação manda a planilha das categorias de base com colunas a mais e nomes impossíveis de digitar. Rodada 17.
- **Decisão**: inscrever a base no campeonato estadual.
- **Objetivos**: renomear com `rename` e com funções; levar nomes para `snake_case`; remover colunas com `drop`; reconhecer colunas inúteis (constantes, vazias, `Unnamed`) e redundantes (calculáveis a partir de outras); reordenar colunas.
- **Seções**:
  1. Nomes ruins: espaços, acentos, maiúsculas.
  2. `rename` com dicionário e com função.
  3. `snake_case` para todas: `str` sobre `df.columns`.
  4. Colunas inúteis: constantes, vazias, `Unnamed`.
  5. Colunas redundantes: idade calculada a partir do nascimento.
  6. A ordem das colunas.
- **Blocos**: Regra de negócio (colunas finais na ordem pedida pela federação); Erro comum (`Unnamed: 0` vindo de um índice salvo sem `index=False`); Pare e pense (depois): alguém ainda precisa da coluna que eu removi?
- **IA na prática**: pedir a uma IA para renomear as colunas e verificar se ela trocou o significado de alguma.
- **Exercícios** (5, `planilha_patrocinio.csv`): listar colunas (1); renomear (1); `snake_case` em todas (2); remover redundantes justificando (2); regra testada em `planilha_patrocinio-2.csv` (3).
- **Missão no jogo**: fase 11. Captura: `cap11-fase11.png`.
- **Resumo**.

## Capítulo 12. A final: do arquivo sujo à tabela confiável

- **Abertura**: véspera da final contra o Ipê Roxo. O técnico pode subir três jovens da base, e a planilha tem tudo de errado ao mesmo tempo.
- **Decisão**: quais três jovens sobem para a final.
- **Objetivos**: planejar a ordem das etapas de limpeza; escrever uma função `limpar(df)` que só depende das regras; encadear etapas com `pipe` ou encadeamento de métodos; verificar o resultado com `assert`; aplicar a mesma função a um segundo arquivo.
- **Seções**:
  1. Planejar antes de codificar: a lista de suspeitas do Capítulo 2.
  2. A ordem das etapas e por que ela importa.
  3. Uma função para cada regra.
  4. `limpar(df)`: a limpeza inteira numa função.
  5. Conferir com `assert`: tipos, faixas, ausentes, duplicatas.
  6. Regra, não remendo: `promovidos-2.csv`.
  7. A decisão: os três que sobem.
- **Blocos**: Regra de negócio (todas as regras da planilha, num quadro); Erro comum (limpar a cópia e esquecer de devolver o resultado da função); Pare e pense (antes, durante e depois): o ciclo completo.
- **IA na prática**: pedir a uma IA a função de limpeza completa e usar o segundo arquivo e os `assert` para descobrir onde ela falha.
- **Exercícios** (4, `scout_ipe.csv` e `scout_ipe-2.csv`, o scout do Ipê Roxo): lista de suspeitas e ordem das etapas (2); os `assert` (2); a função completa com `pipe` (3); o que muda na decisão se uma regra for ignorada (3).
- **Missão no jogo**: fase 12, a final. Captura: `cap12-fase12.png` e `cap12-campeao.png`.
- **Resumo**: o que mudou na campanha, do último lugar ao título; o próximo passo (vol. 2: o seu clube na Liga da turma).

## Apêndices

- **Apêndice A. Referência rápida de pandas**: os comandos do livro, por capítulo, num quadro.
- **Apêndice B. Mensagens de erro comuns**: `KeyError`, `ValueError` na conversão, `TypeError` ao somar texto, `SettingWithCopyWarning` (e o que mudou no pandas 3), `IntCastingNaNError`.
- **Apêndice C. Gabarito**.
- **Apêndice D. Glossário**.

## Decisões confirmadas

1. Título: **Ciência de Dados em Jogo: Limpeza de Dados com pandas**.
2. "Para o professor": seção curta dentro de "Como usar este livro". A Vega-3 não aparece em nenhuma parte do livro.
3. O Capítulo 1 traz uma introdução rápida a `DataFrame`, seleção e filtros.
4. Notebooks no Colab: um por capítulo, com os exemplos e os exercícios.
