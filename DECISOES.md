# Ciência de Dados em Jogo: decisões

Série de livros didáticos que acompanha os jogos Faxineiro de Dados e Liga da turma.
Autor: André Luiz França Batista. Decisões tomadas em 18/12/2026.

## Estrutura

Série com três volumes independentes:

| Volume | Jogo | Conteúdo | Situação do jogo |
|---|---|---|---|
| 1 (pasta `limpeza/`) | Faxineiro de Dados (12 fases) | limpeza de dados com pandas | pronto |
| 2 | Liga da turma, módulos 1 a 5 | limpeza na Liga, estatística descritiva, visualização, correlação, engenharia de atributos | módulos 1 a 3 prontos |
| 3 | Liga da turma, módulos 6 a 13 | regressão linear e logística, KNN, árvore, random forest, agrupamento, PyCaret, extra (séries temporais e anomalias) | a fazer |

- O vol. 1 começa agora: depende só do Faxineiro, que está pronto.
- Fronteira entre os vols. 1 e 2 (aprovada): o vol. 1 é a limpeza por regra (quem decide o que é sujeira é a regra de negócio); o vol. 2 começa pela limpeza por estatística (outliers por IQR e z-score), junção de tabelas e estatística descritiva. O módulo 1 da Liga entra no vol. 2 só como um capítulo curto de retomada, "Do Tamanduá para o seu clube", com remissões ao vol. 1 e apenas as novidades (mediana por grupo, duplicatas com grafias diferentes).
- Sumário do vol. 1 (aprovado): 12 capítulos casados com as 12 fases do Faxineiro; as fases 1 e 2 ficam juntas no Capítulo 2.
- Títulos dos capítulos: o título da fase do jogo, com o tema técnico como subtítulo (por exemplo, "Sócios em dobro: duplicatas").
- Os vols. 2 e 3 esperam a Liga ficar pronta. Os sumários seguem os módulos da Liga e as semanas da disciplina.
- Os módulos 1 e 2 da Liga repetem a limpeza. No vol. 2 isso vira uma retomada curta, que remete ao vol. 1.

## Público e pedagogia

- Público: só ensino superior (Ciência da Computação e TI), como os jogos.
- Pressupõe Python, sem apêndice de Python essencial.
- Narrativa: futebol em toda a série.
  - Vol. 1: só o Tamanduá F.C. O leitor é "você", o cientista de dados do clube. A colônia Vega-3 não entra na narrativa.
  - Vols. 2 e 3: o leitor é o cientista de dados do próprio clube na Liga.
- Eixo "do dado à decisão": cada capítulo começa pela decisão que o dado vai apoiar e termina mostrando o que mudou. Na Liga, cada módulo já termina numa decisão.
- "Regra, não remendo": exercícios com dois datasets, para o leitor testar a própria solução no segundo.
- Blocos:
  - mantidos da série Banco de Dados na prática: Dica, Erro comum, Pare e pense (baseado no Ciclo Reflexivo de Programação, com o artigo em nota de rodapé) e IA na prática;
  - novo: Regra de negócio;
  - Armadilha do pandas não é um bloco separado: entra no Erro comum, que cobre tanto comportamentos do pandas (como "1.315" lido como 1,315) quanto erros de raciocínio.
  - Ficaram de fora: Antes e depois, Decisão defensável e Diário de limpeza.
- Sem material do professor.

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

## Pendente

- Títulos dos volumes. Sugestões: "Limpeza de Dados com pandas", "Análise Exploratória de Dados" e "Aprendizado de Máquina".
- Sumário esquemático do vol. 1, em detalhe: `limpeza/SUMARIO.md` (em aprovação).
- Paleta e capa do vol. 1.
