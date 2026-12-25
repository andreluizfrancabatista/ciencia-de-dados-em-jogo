# Ciência de Dados em Jogo: decisões

Série de livros didáticos que acompanha os jogos Faxineiro de Dados e Liga da turma.
Autor: André Luiz França Batista. Decisões tomadas em 18/12/2026 e atualizadas em 24/12/2026 (vol. 2).

## Estrutura

Série com três volumes independentes:

| Volume | Jogo | Conteúdo | Situação |
|---|---|---|---|
| 1 (pasta `limpeza/`) | Faxineiro de Dados (12 fases) | limpeza de dados com pandas | livro escrito e revisado |
| 2 (pasta `exploratoria/`) | Liga da turma, missões 1 a 6 | primeiras perguntas com pandas, limpeza, junção de tabelas, visualização, correlação, criação de atributos e outliers | jogo pronto; livro em escrita |
| 3 | Liga da turma, missões 7 a 14 | regressão linear e logística, KNN, árvore, random forest, agrupamento, PyCaret e "A janela final" (combinações no orçamento) | jogo pronto; livro a fazer |

- A missão 15 da Liga (Festa da torcida) não tem conteúdo e não entra em nenhum volume.
- Os volumes são independentes, como os jogos: o vol. 2 funciona sozinho para quem nunca leu o vol. 1. A sobreposição é permitida, principalmente nos capítulos das missões 1 a 3, sempre com exemplos e dados novos. Remissões ao vol. 1 só como leitura complementar.
- Outliers: a limpeza por estatística (IQR e z-score), prometida no Capítulo 10 do vol. 1, é o Capítulo 7 do vol. 2, sem missão correspondente. Os Capítulos 1 a 6 têm o mesmo número da missão.
- O vol. 1 também deixa para o vol. 2 usos do `groupby` (somar por produto, juntar informações de linhas repetidas, preencher por atleta): eles ficam no Capítulo 6 do vol. 2.
- Sumário do vol. 1 (aprovado): 12 capítulos casados com as 12 fases do Faxineiro; as fases 1 e 2 ficam juntas no Capítulo 2.
- Títulos dos capítulos: no vol. 1, o título da fase do jogo; nos vols. 2 e 3, o título da missão. O tema técnico vem como subtítulo (por exemplo, "Sócios em dobro: duplicatas").
- Títulos dos volumes: "Limpeza de Dados com pandas" (vol. 1) e "Análise Exploratória de Dados com pandas" (vol. 2). O do vol. 3 está em aberto.

## Público e pedagogia

- Público: só ensino superior (Ciência da Computação e TI), como os jogos.
- Pressupõe Python, sem apêndice de Python essencial.
- Narrativa: futebol em toda a série.
  - Vol. 1: só o Tamanduá F.C. O leitor é "você", o cientista de dados do clube. A colônia Vega-3 não entra na narrativa.
  - Vols. 2 e 3: o leitor ("você") dirige o próprio clube na Liga, sem nome fixo de clube nem de estado. O Tamanduá F.C. não aparece. A comentarista Alice é a única personagem com nome e com falas.
  - Nos vols. 2 e 3, o livro não diz que o clube venceu ou subiu: isso depende do XP do leitor. "O que mudou" fala da decisão.
- Eixo "do dado à decisão": cada capítulo começa pela decisão que o dado vai apoiar e termina mostrando o que mudou. Na Liga, cada módulo já termina numa decisão.
- "Regra, não remendo": exercícios com dois datasets, para o leitor testar a própria solução no segundo.
- Blocos:
  - mantidos da série Banco de Dados na prática: Dica, Erro comum, Pare e pense (baseado no Ciclo Reflexivo de Programação, com o artigo em nota de rodapé) e IA na prática;
  - novo: Regra de negócio;
  - Armadilha do pandas não é um bloco separado: entra no Erro comum, que cobre tanto comportamentos do pandas (como "1.315" lido como 1,315) quanto erros de raciocínio.
  - Ficaram de fora: Antes e depois, Decisão defensável e Diário de limpeza.
- Relatório ao técnico (vols. 2 e 3): uma seção curta por capítulo, com um exemplo de relatório.
- O livro nunca resolve as tarefas dos jogos: ensina a mesma técnica com outros dados, outras colunas e outras perguntas.
- Exercícios: 5 por capítulo no vol. 1; 6 no vol. 2 (dois de cada nível).
- Sem material do professor, só a seção curta "Para o professor" dentro de "Como usar".

## Material de apoio

- Datasets e notebooks por capítulo neste repositório, abertos no Colab direto do GitHub.
- Versão arquivada no Zenodo, com DOI.

## Produção

- Quarto, PDF A4 digital, sem versão web, só português.
- Pasta `comum/` copiada da série Banco de Dados na prática e adaptada. As duas séries evoluem separadas.
  - `comum/filtros/blocos.lua`: blocos da série (com Regra de negócio) e execução do Python.
  - `comum/ferramentas/executar_python.py`: roda os blocos de um capítulo em ordem, numa sessão só, como um notebook.
  - Código: `{.python .resultado}` mostra código e resultado; `{.python .executar}` só executa; `{.python .oculto}` executa sem mostrar.
- Dados do livro: nomes de bairros com até 9 caracteres e nomes de pessoas com até 15, contando os espaços (conferido por `gerar_dados.py` em todos os CSV).
- Avisos do pandas (como o `ChainedAssignmentError`) aparecem no Resultado, em vermelho, só com a primeira frase.
- Paleta do vol. 1: a do Faxineiro (`src/css/estilo.css`): azul-marinho, laranja, papel creme, verde-água, ouro.
- Fontes: Source Serif 4 no texto, Oswald nos títulos, JetBrains Mono no código.
- Visual de cada volume segue o seu jogo: álbum de figurinhas retrô no vol. 1, transmissão esportiva de TV nos vols. 2 e 3. Estrutura dos blocos e fontes iguais nos três.
- Regras de diagramação: sem hifenização, sem travessão, legendas curtas, blocos e quadros que não quebram de página.
- Resultados gerados na hora de compilar (`{.python .resultado}` roda o pandas) e capturas de tela automatizadas dos jogos.
- Apêndices: referência rápida de pandas, mensagens de erro comuns, gabarito e glossário.
- Edição (a confirmar): Ituiutaba, 2027, CC BY-NC-SA 4.0, ISBN pela CBL, DOI no Zenodo, capa no Canva.
- Gráficos: o código do matplotlib é executado na compilação, como os outros resultados, e o gráfico entra no Resultado. A máquina que gera o PDF precisa do matplotlib (`pip install matplotlib`). A aparência fica em `graficos.matplotlibrc`, na pasta do volume; as imagens geradas ficam fora do repositório.

## Pendente

- Vol. 1: ISBN, DOI e ficha catalográfica.
- Vol. 2: escrita, capítulo por capítulo (sumário aprovado em `exploratoria/SUMARIO.md`); capturas de tela, capa, ISBN, DOI e ficha catalográfica.
- Vol. 3: título e sumário.
