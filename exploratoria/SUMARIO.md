# Sumário esquemático: Ciência de Dados em Jogo: Análise Exploratória de Dados com pandas

Aprovado em 24/12/2026. Situação: Capítulos 1 a 7 e partes iniciais aprovados; apêndices escritos, em revisão. Falta a revisão final.

## Princípios deste volume

- Acompanha as missões 1 a 6 da Liga da turma. O Capítulo n corresponde à missão n; o Capítulo 7 (outliers) não tem missão.
- Volume independente: funciona sozinho para quem nunca leu o vol. 1. Exemplos e dados são novos.
- O leitor ("você") dirige o próprio clube, sem nome nem estado. Só a comentarista Alice tem nome e falas; o técnico e o olheiro são citados, sem falas.
- O livro não diz que o clube venceu ou subiu: a posição na Liga depende do XP do leitor. "O que mudou" fala da decisão.
- Cada capítulo começa por uma decisão e termina em "O que mudou".
- Estrutura do capítulo: abertura, objetivos, seções, "O relatório ao técnico" (curto, com um exemplo), "em detalhe", IA na prática, 6 exercícios (dois de cada nível), Missão no jogo e resumo.
- Exercícios de três estrelas com dois arquivos (`x.csv` e `x-2.csv`): a mesma função, sem mudanças, nos dois.
- Dados próprios, gerados por `ferramentas/gerar_dados.py`: um mercado parecido com o do jogo, com colunas que as missões não usam.

## Partes iniciais

Apresentação; Como usar este livro (com "Se você não está numa turma" e "Para o professor"); Convenções; O seu clube (o jogo em uma página, a Alice e os dados do livro).

## Capítulos

### 1. Abertura: o mercado - primeiras perguntas com pandas (missão 1)

Decisão: que setor do elenco reforçar primeiro. Dados: `elenco.csv`, `vitrine.csv`; exercícios: `academia.csv` e `academia-2.csv`.

1. Pergunta, dado, decisão
2. O ambiente e a primeira tabela
3. Primeiro olhar
4. Selecionar e ordenar
5. Filtrar e contar
6. Comparar grupos
7. Da tabela ao relatório de scouting

### 2. A planilha do olheiro: repetições, ausentes e texto sem padrão (missão 2)

Decisão: quantos atletas chamar para avaliação. Dados: `observados.csv`; exercícios: `material.csv` e `material-2.csv`.

1. Linhas não são jogadores
2. Cópias idênticas
3. O identificador: `subset` e `keep`
4. Ausentes: contar, manter, remover ou preencher
5. Padronizar texto e categorias
6. Cópias disfarçadas
7. A ordem da limpeza, numa função

### 3. Números que vieram como texto: conversão, unidades e junção de tabelas (missão 3)

Decisão: que propostas cabem no planejamento. Dados: `propostas.csv`, `exames.csv`, `lesoes.csv`; exercícios: `amistosos.csv`, `gastos.csv` e os arquivos com `-2`.

1. Quando o número é texto
2. O formato brasileiro
3. Sufixos que multiplicam: uma função e `apply`
4. Unidades misturadas
5. Juntar tabelas com `merge`
6. Conferir a junção: `how`, `indicator`, `isin`
7. Um para muitos: quando as linhas se multiplicam

### 4. Gráficos do mercado: visualização (missão 4)

Decisão: que comparação mostrar ao técnico. Dados: `finalizacoes.csv`, `finalizadores.csv`; exercícios: `publico.csv` e `publico-2.csv`.

1. A pergunta escolhe o gráfico
2. Barras
3. Histograma e o efeito das faixas
4. Contar por faixa: `pd.cut`
5. Mediana, quartis e boxplot
6. Dispersão
7. Um gráfico que o técnico entende

### 5. O que acompanha a reputação: correlação (missão 5)

Decisão: que medidas vale a pena acompanhar. Dados: `monitoramento.csv`; exercícios: `lanchonete.csv` e `lanchonete-2.csv`.

1. Do gráfico ao número
2. Pearson: sinal e força
3. Várias colunas: `corrwith` e matriz
4. O grupo muda a resposta
5. Extremos e curvas: Spearman
6. Correlação não é causa

### 6. Indicadores do olheiro: criação de atributos (missão 6)

Decisão: que goleiro contratar. Dados: `goleiros.csv`, `partidas.csv`; exercícios: `loja.csv` e `loja-2.csv`.

1. O total engana
2. Uma linha por jogador: `groupby` e `agg`
3. Taxas por 90 minutos
4. Razões e divisão por zero
5. O mínimo de minutos
6. Custo por resultado
7. `groupby` em detalhe: primeiro, último e preencher por grupo (cumpre o que os Capítulos 4 e 5 do vol. 1 deixaram para este volume)

### 7. Fora da curva: outliers por IQR e z-score (sem missão; aplica-se ao notebook de scouting)

Decisão: investigar, manter ou descartar um número extremo. Dados: `avaliados.csv`; exercícios: `agua.csv` e `agua-2.csv`.

1. Erro, acaso ou craque
2. IQR e boxplot
3. z-score e o que ele supõe
4. Quando os métodos discordam: assimetria e logaritmo
5. Comparar dentro do grupo
6. Marcar, corrigir ou manter
7. O relatório de scouting completo

## Apêndices

Referência rápida, mensagens de erro, gabarito e glossário. Escritos. O livro não traz nenhum endereço de e-mail.

## O que não aparece resolvido

Regra: a mesma técnica, mas nunca a mesma pergunta sobre a mesma coluna.

| Missão | Fica fora | O livro usa |
|---|---|---|
| 1 | contagem, idade e valor por posição; artilheiro barato; jovem mais caro | jogos fora, tempo de contrato, salário |
| 2 | padronização de `posicao` e `pe`; vazios de altura e peso | situação contratual, cidade, categoria |
| 3 | "R$ 350 mil", "R$ 1,25 mi"; altura em metros e centímetros | prazos ("18 meses", "1,5 ano"), distâncias (km e m) |
| 4 | os 12 gráficos pedidos | finalizações, defesas, público |
| 5 | os pares e alvos pedidos (reputação e valor) | dados de treino; gols e passes |
| 6 | gols, assistências e desarmes por 90; preço por gol e por participação; taxa de passe | defesas e finalizações por 90, custo por defesa |

## Capturas de tela (em `figuras/capturas/`)

Com uma liga de teste e nomes fictícios.

| Arquivo | Tela e estado | Onde |
|---|---|---|
| `clube-como-funciona.png` | Como funciona, com o bloco "Uma missão por vez" visível | O seu clube |
| `cap1-missoes.png` | Missões, com a missão 1 liberada e nada enviado | Capítulo 1 |
| `cap1-mercado.png` | Mercado, com o filtro em atacantes e um jogador "analisado" | Capítulo 1 |
| `cap2-missoes.png` | Missões, missão 2 com uma tarefa concluída e outra "Ainda não acertou" | Capítulo 2 |
| `cap4-relatorio.png` | Missões, missão 4 com gráfico anexado, nota 3 e comentário | Capítulo 4 |
| `cap6-mercado.png` | Mercado, ficha de um volante com as três temporadas (a ficha não mostra defesas) | Capítulo 6 |
| `cap6-gestao.png` | Gestão, departamentos com o scouting no nível 2 | Capítulo 6 |
| `cap7-scouting.png` | Gestão, relatórios de scouting com sequência de 3 missões | Capítulo 7 |
