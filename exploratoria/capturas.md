# Capturas de tela da Liga da turma

São oito capturas. Cada uma vai para `exploratoria/figuras/capturas/`, com o nome exato indicado aqui. As figuras já estão no texto dos capítulos, dentro de um comentário, e são ativadas quando os arquivos chegarem.

## Regras para todas

| Item | Como fazer |
|---|---|
| Liga | uma liga de teste, criada só para isto, nunca a de uma turma real |
| Aluno | um só, com nome inventado (sugestão: "Aluno Teste"); o nome aparece no cabeçalho da página |
| Clube | qualquer nome inventado, menos Tamanduá F.C.; o mesmo clube em todas as capturas |
| Janela | 1440 pixels de largura, zoom do navegador em 100% |
| Resolução | o dobro (2x), para a imagem ter perto de 2800 pixels de largura, como as do volume 1 |
| Formato | PNG, sem setas, molduras nem marcações |
| Recorte | só o que a ficha pede; sem a barra do navegador, sem o menu do sistema e sem o cursor |
| Não pode aparecer | nome de aluno real, e-mail, PIN, código da liga nem token do Colab |

O jeito mais simples de acertar o tamanho, no Chrome:

1. Abra a tela, aperte F12 e depois Ctrl + Shift + M (modo de dispositivo).
2. Escolha "Responsivo", largura 1440, altura 900 e proporção de pixels (DPR) 2.
3. Para capturar um painel só: na aba *Elements*, clique com o botão direito no elemento e escolha *Capture node screenshot*. Quase todos os painéis são um `<section class="painel">`; o do relatório é um `<form class="painel">`.
4. Quando a captura junta dois painéis, use *Capture full size screenshot*, no menu do modo de dispositivo, e recorte.

## Ordem sugerida

Algumas telas deixam de existir quando o semestre avança. Nesta ordem, um único aluno de teste serve para as oito:

1. Crie a liga, entre como aluno e inicie a liga. Capture `clube-como-funciona.png`.
2. Escolha o estado na aba Carreira. Como professor, libere a missão 1. Capture `cap1-missoes.png` **antes** de enviar qualquer coisa.
3. No Colab, envie o relatório de scouting da missão 1. Capture `cap1-mercado.png`.
4. Envie as três tarefas da missão 1 (certas ou erradas), envie o relatório ao técnico e corrija-o como professor.
5. Libere a missão 2. Mande um relatório de scouting. Envie uma tarefa certa e uma errada. Capture `cap2-missoes.png`. Depois envie a terceira, mande o relatório ao técnico e corrija.
6. Libere a missão 3. Mande outro relatório de scouting **antes** de enviar as tarefas. Envie as três, mande o relatório ao técnico e corrija.
7. Capture `cap7-scouting.png` agora, com a sequência em 3.
8. Na aba Gestão, suba o Scouting para o nível 2 (R$ 300 mil). Capture `cap6-gestao.png` e, no Mercado, `cap6-mercado.png`.
9. Libere a missão 4. Mande o relatório ao técnico, anexe o gráfico, corrija com nota 3 e comentário. Capture `cap4-relatorio.png`.

## 1. `clube-como-funciona.png`

- **Onde entra:** O seu clube, nas partes iniciais.
- **Tela:** aba **Como funciona**, do aluno.
- **Estado:** qualquer um.
- **Precisa aparecer:** o painel "Uma missão por vez" inteiro: o título, a frase de abertura, os três passos (Tarefas no Colab, Relatório ao técnico, Rodadas do estadual) e a nota sobre o prazo.
- **Recorte:** só esse painel.
- **Legenda no livro:** "Os três passos de uma missão."

## 2. `cap1-missoes.png`

- **Onde entra:** Capítulo 1, bloco Missão no jogo.
- **Tela:** aba **Missões**.
- **Estado:** só a missão 1 liberada, com o prazo aberto e nada enviado.
- **Precisa aparecer:** o painel "Missões", com a missão "Abertura: o mercado" e a situação "Prazo aberto"; e o painel "Tarefas no Colab", com o botão "Abrir no Colab" e todas as tarefas em "A fazer".
- **Cuidado:** entre os dois painéis fica o do **Token do Colab**. Não clique em "Mostrar token". Se der, recorte os dois painéis separados e me mande `cap1-missoes-a.png` e `cap1-missoes-b.png`: eu junto. Se for uma imagem só, o token precisa estar escondido.
- **Recorte:** do título "Missões" até o fim da tabela de tarefas; o relatório fica de fora.
- **Legenda no livro:** "A missão 1 na aba Missões da Liga da turma."

## 3. `cap1-mercado.png`

- **Onde entra:** Capítulo 1, depois da captura anterior.
- **Tela:** aba **Mercado**.
- **Estado:** relatório de scouting da missão 1 já enviado, com um atacante entre os alvos.
- **Filtros:** Posição "Atacante"; em Nome, deixe vazio; ordene de modo que o jogador analisado fique entre os primeiros da lista. O jeito mais fácil é escolher como alvo o atacante mais caro e manter a ordem por Valor, decrescente.
- **Precisa aparecer:** o título "Mercado de jogadores", o caixa disponível, os filtros, o total de jogadores encontrados e as 6 a 8 primeiras linhas, com a etiqueta "analisado" em pelo menos uma.
- **Recorte:** do título até a oitava linha da tabela.
- **Legenda no livro:** "Um jogador analisado na aba Mercado."

## 4. `cap2-missoes.png`

- **Onde entra:** Capítulo 2, bloco Missão no jogo.
- **Tela:** aba **Missões**, com a missão 2, "A planilha do olheiro (Limpeza I)", selecionada.
- **Estado:** t1 certa, t2 enviada uma vez com resposta errada, t3 sem envio.
- **Precisa aparecer:** o painel "Tarefas no Colab" com as situações "Concluída", "Ainda não acertou (1 envio)" e "A fazer", e as colunas de XP e R$.
- **Não pode aparecer:** a resposta de nenhuma tarefa. A tela não a mostra; é só não abrir o Colab ao lado.
- **Recorte:** só esse painel.
- **Legenda no livro:** "A missão 2, com uma tarefa concluída e outra em andamento."

## 5. `cap4-relatorio.png`

- **Onde entra:** Capítulo 4, bloco Missão no jogo.
- **Tela:** aba **Missões**, com a missão 4, "Gráficos do mercado (Visualização)", selecionada.
- **Estado:** relatório enviado com um gráfico em anexo e corrigido pelo professor com nota 3 e comentário.
- **Gráfico para anexar:** não use um gráfico que responda a uma tarefa da missão. Serve qualquer um do Capítulo 4 do livro, por exemplo, o de barras dos gols por setor.
- **Texto sugerido para o relatório:** "Comparei os setores do time num gráfico de barras. A diferença entre eles é pequena para mudar o treino agora. Recomendo olhar de novo daqui a cinco jogos."
- **Comentário sugerido do professor:** "Boa leitura do gráfico, e a recomendação diz quando voltar ao assunto."
- **Precisa aparecer:** "Nota do professor: 3 de 3", o comentário, o texto e a imagem anexada.
- **Recorte:** o painel "Relatório ao técnico", do título até o fim da imagem; o campo de arquivo e os botões podem ficar de fora.
- **Legenda no livro:** "Um relatório corrigido, com gráfico em anexo."

## 6. `cap6-mercado.png`

- **Onde entra:** Capítulo 6, bloco Missão no jogo.
- **Tela:** aba **Mercado**, com a ficha de um jogador aberta (clique no nome).
- **Mudança em relação ao sumário:** o sumário pedia um goleiro, mas a ficha não mostra defesas. Use um **volante**, que tem números em todas as colunas.
- **Estado:** escolha um volante com minutos bem diferentes entre as três temporadas (por exemplo, uma com menos de 1.000 e outra com mais de 2.000).
- **Precisa aparecer:** a janela inteira: nome, dados pessoais, a linha com valor, salário e reputação, a tabela com as temporadas 1, 2 e 3, a dica dos números por 90 minutos e o botão "Contratar por...".
- **Recorte:** só a janela, sem o fundo escurecido.
- **Legenda no livro:** "A ficha de um jogador, com três temporadas."

## 7. `cap6-gestao.png`

- **Onde entra:** Capítulo 6, depois da captura anterior.
- **Tela:** aba **Gestão**, painel "Departamentos".
- **Estado:** Scouting no nível 2 e os outros como estiverem.
- **Precisa aparecer:** os seis departamentos, com as marcas de nível e os botões "Subir de nível".
- **Recorte:** só esse painel.
- **Legenda no livro:** "Os departamentos, com o scouting no nível 2."

## 8. `cap7-scouting.png`

- **Onde entra:** Capítulo 7, no fim.
- **Tela:** aba **Gestão**, painel "Relatórios de scouting".
- **Estado:** três missões entregues, cada uma com um relatório de scouting enviado antes da entrega. Conta a data de entrega: um relatório mandado depois da última tarefa vale para a missão seguinte.
- **Precisa aparecer:** "Missões seguidas com relatório: 3", o botão "Abrir o notebook de scouting" e os três relatórios, com data, texto e alvos.
- **Textos sugeridos para os relatórios** (sem números, para não entregar resposta nenhuma):
  1. "Procuramos atacantes jovens que cabem no caixa. Os alvos marcam com regularidade e custam menos do que os colegas da mesma idade."
  2. "Faltam laterais no elenco. Os alvos jogaram quase todas as partidas nas últimas temporadas."
  3. "Queremos um volante para o lugar do titular. Comparamos os desarmes por 90 minutos e descartamos quem jogou pouco."
- **Recorte:** só esse painel.
- **Legenda no livro:** "Três missões seguidas com relatório de scouting."
