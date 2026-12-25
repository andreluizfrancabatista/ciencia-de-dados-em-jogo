--[[
Blocos especiais da série "Ciência de Dados em Jogo".
Adaptado da série "Banco de Dados na prática"; a estrutura dos blocos é a mesma.

No texto (Markdown do Quarto):

  ::: regra                             Regra de negócio
  ::: dica                              Dica
  ::: erro-comum                        Erro comum (inclui as armadilhas do pandas)
  ::: {.pare-e-pense momento="antes"}   Pare e pense (antes | durante | depois), do Ciclo Reflexivo de Programação
  ::: {.exercicio nivel="2"}            Exercício com nível de 1 a 3 (numerado por capítulo)
  ::: {.missao missoes="Fase 3"}        Missão no jogo
  ::: ia                                IA na prática
  ::: abertura                          Abertura narrativa do capítulo
  ::: dados                             Tabela com dados de um arquivo, toda na fonte de código
  ::: {.larguras valores="18,32,50"}    Larguras relativas (%) das colunas da tabela dentro do bloco
  ::: {.resposta exercicio="2.1"}       Resposta no gabarito (apêndice)

  ```python                             só o código (não é executado)
  ```{.python .resultado}               código + resultado, como numa célula do Colab
  ```{.python .resultado linhas="6"}    mostra no máximo 6 linhas do resultado (começo e fim)
  ```{.python .executar}                código executado, sem caixa de resultado
  ```{.python .oculto}                  código executado e não mostrado (preparação)

Se um bloco executado desenhar um gráfico com o matplotlib, o gráfico aparece no Resultado.
Os arquivos ficam em figuras/geradas/ (criada na compilação, fora do repositório).

Avisos do pandas (como o ChainedAssignmentError) aparecem no Resultado, em vermelho,
só com a primeira frase, como o Colab os mostraria.

Os blocos executados de um capítulo rodam em ordem, numa única sessão de Python:
uma variável criada num bloco continua valendo nos blocos seguintes, como num notebook.
Os arquivos são lidos da pasta indicada em `pasta-dados` no _quarto.yml do volume.
Assim o livro nunca mostra um resultado inventado ou desatualizado.

A aparência de cada bloco (cores, fontes) é definida no tema de cada volume;
a estrutura (nomes, ordem, rótulos) é a mesma em toda a série.
]]

local pasta_dados = nil
local referencia_crp = nil

local PASTA_FIGURAS = "figuras/geradas"

local function latex(s) return pandoc.RawBlock("latex", s) end

local function escapar(s)
  s = s:gsub("\\", "\\textbackslash{}")
  s = s:gsub("([%%&#_%$%{%}])", "\\%1")
  s = s:gsub("%^", "\\^{}")
  s = s:gsub("~", "\\textasciitilde{}")
  return s
end

local function caminho_projeto(rel)
  local base = (quarto.project and quarto.project.directory) or "."
  return pandoc.path.join({base, rel})
end

local momentos = {antes = "Antes", durante = "Durante", depois = "Depois"}

local function executavel(el)
  return el.t == "CodeBlock" and el.classes:includes("python") and
    (el.classes:includes("resultado") or el.classes:includes("executar") or el.classes:includes("oculto"))
end

-- Executa todos os blocos do capítulo de uma vez, numa sessão só
local function executar_todos(blocos)
  local script = caminho_projeto("../comum/ferramentas/executar_python.py")
  local entrada = pandoc.json.encode({blocos = blocos})
  local ok, saida
  for _, py in ipairs({"python3", "python", "py"}) do
    ok, saida = pcall(pandoc.pipe, py, {script, caminho_projeto(pasta_dados or "dados"), caminho_projeto(PASTA_FIGURAS)}, entrada)
    if ok then break end
  end
  if not ok then
    io.stderr:write("[blocos.lua] falha ao executar Python: " .. tostring(saida) .. "\n")
    return nil
  end
  return pandoc.json.decode(saida, false)
end

local function celula(v)
  if type(v) == "table" then
    return "\\nuloresultado{" .. escapar(v.nulo or "NaN") .. "}"
  end
  return escapar(tostring(v))
end

local function tabela_latex(r)
  local ncol = #r.colunas
  local t = {}
  table.insert(t, "\\begin{adjustbox}{max width=\\linewidth}\\begin{tabular}{l" .. string.rep("r", ncol) .. "}")
  local cab = {"\\indiceresultado{" .. escapar(r.nome_indice or "") .. "}"}
  for _, c in ipairs(r.colunas) do
    -- numa Series, o pandas não mostra o nome da coluna em cima (ele aparece no rodapé, em Name)
    table.insert(cab, r.serie and "" or ("\\cabecalhoresultado{" .. escapar(c) .. "}"))
  end
  table.insert(t, table.concat(cab, " & ") .. " \\\\ \\hline")
  for i, linha in ipairs(r.linhas) do
    local cel = {"\\indiceresultado{" .. celula(r.indice[i]) .. "}"}
    for _, v in ipairs(linha) do table.insert(cel, celula(v)) end
    table.insert(t, table.concat(cel, " & ") .. " \\\\")
    if r.corte and i == math.floor(r.corte) then
      local p = {"\\reticencias"}
      for _ = 1, ncol do table.insert(p, "\\reticencias") end
      table.insert(t, table.concat(p, " & ") .. " \\\\")
    end
  end
  table.insert(t, "\\end{tabular}\\end{adjustbox}")
  return table.concat(t, "\n")
end

local function verbatim(texto)
  return "\\begin{Verbatim}\n" .. texto .. "\n\\end{Verbatim}"
end

local function bloco_resultado(r)
  local partes, rodape = {}, ""
  if r.aviso then
    table.insert(partes, "{\\color{corerro}\\small\\ttfamily\\raggedright " .. escapar(r.aviso):gsub("\n", "\\\\ ") .. "\\par}")
  end
  if r.saida then table.insert(partes, verbatim(r.saida)) end
  if r.valor then
    if r.valor.tipo == "tabela" then
      table.insert(partes, tabela_latex(r.valor))
      rodape = escapar(r.valor.rodape or "")
    else
      table.insert(partes, verbatim(r.valor.texto))
    end
  end
  for _, f in ipairs(r.figuras or {}) do
    table.insert(partes, "{\\centering\\includegraphics[width=\\ifdim " .. f.largura .. "cm>\\linewidth\\linewidth\\else " ..
      f.largura .. "cm\\fi]{" .. PASTA_FIGURAS .. "/" .. f.arquivo .. "}\\par}")
  end
  local saida = {}
  if #partes > 0 then
    table.insert(saida, latex("\\resultadoaposcodigo\\begin{resultado}{" .. rodape .. "}\n" ..
      table.concat(partes, "\n\\par\\smallskip\n") .. "\n\\end{resultado}"))
  end
  if r.erro then
    local antes = #partes > 0 and "" or "\\resultadoaposcodigo"
    table.insert(saida, latex(antes .. "\\begin{mensagemerro}" .. escapar(r.erro) .. "\\end{mensagemerro}"))
  end
  return saida
end

local function linhas_do(r)
  local n = 0
  if r.saida then n = n + select(2, r.saida:gsub("\n", "")) + 1 end
  if r.valor then
    if r.valor.tipo == "tabela" then n = n + #r.valor.linhas + 2 else n = n + 1 end
  end
  for _, f in ipairs(r.figuras or {}) do n = n + math.ceil(f.altura / 0.5) + 1 end
  if r.erro then n = n + 3 end
  if r.aviso then n = n + 3 end
  return n
end

local function Pandoc(doc)
  if not quarto.doc.is_format("latex") then return nil end
  local codigos = {}
  doc:walk({CodeBlock = function(el)
    if executavel(el) then
      table.insert(codigos, {codigo = el.text, linhas = tonumber(el.attributes["linhas"])})
    end
  end})
  if #codigos == 0 then return nil end
  local resultados = executar_todos(codigos) or {}
  local i = 0
  return doc:walk({CodeBlock = function(el)
    if not executavel(el) then return nil end
    i = i + 1
    local r = resultados[i] or {erro = "Falha ao gerar o resultado."}
    if el.classes:includes("oculto") then
      if r.erro then io.stderr:write("[blocos.lua] erro num bloco oculto: " .. r.erro .. "\n") end
      return {}
    end
    local mostrar_resultado = el.classes:includes("resultado") or r.erro
    el.classes = el.classes:filter(function(c)
      return c ~= "resultado" and c ~= "executar" end)
    el.attributes["linhas"] = nil
    local codigo = select(2, el.text:gsub("\n", "")) + 1
    if not mostrar_resultado then
      return {latex("\\Needspace{" .. (codigo + 3) .. "\\baselineskip}"), el}
    end
    -- mantém o código e o resultado na mesma página
    local blocos = {latex("\\Needspace{" .. (codigo + linhas_do(r) + 6) .. "\\baselineskip}"), el}
    for _, b in ipairs(bloco_resultado(r)) do table.insert(blocos, b) end
    return blocos
  end})
end

local function Meta(m)
  if m["referencia-crp"] then
    local v = m["referencia-crp"]
    if pandoc.utils.type(v) == "Inlines" then
      referencia_crp = pandoc.write(pandoc.Pandoc({pandoc.Plain(v)}), "latex"):gsub("%s+$", "")
    else
      referencia_crp = escapar(pandoc.utils.stringify(v))
    end
  end
  if m["pasta-dados"] then
    pasta_dados = pandoc.utils.stringify(m["pasta-dados"])
  end
end

-- Citações do CRP: [(BATISTA; SILVA, 2027)]{.crp} ganham nota de rodapé com a referência.
-- Dentro de uma caixa, a marca fica no texto (\footnotemark) e a nota vem logo depois da caixa.
local function nota_crp()
  return "\\footnote{" .. (referencia_crp or "") .. "}"
end

local function envolver(div, inicio, fim)
  local notas = 0
  local conteudo = pandoc.walk_block(pandoc.Div(div.content), {Span = function(sp)
    if sp.classes:includes("crp") then
      notas = notas + 1
      local r = sp.content
      r:insert(pandoc.RawInline("latex", "\\footnotemark"))
      return r
    end
  end}).content
  local blocos = {latex(inicio)}
  for _, b in ipairs(conteudo) do table.insert(blocos, b) end
  table.insert(blocos, latex(fim))
  if notas > 0 then
    local t = {}
    for k = notas, 1, -1 do
      table.insert(t, "\\addtocounter{footnote}{-" .. (k - 1) .. "}\\footnotetext{" .. (referencia_crp or "") .. "}\\addtocounter{footnote}{" .. (k - 1) .. "}")
    end
    table.insert(blocos, latex(table.concat(t)))
  end
  return blocos
end

local function Div(div)
  if not quarto.doc.is_format("latex") then return nil end
  local c = div.classes
  if c:includes("regra") then
    return envolver(div, "\\begin{blocoregra}", "\\end{blocoregra}")
  elseif c:includes("dica") then
    return envolver(div, "\\begin{blocodica}", "\\end{blocodica}")
  elseif c:includes("erro-comum") then
    return envolver(div, "\\begin{blocoerro}", "\\end{blocoerro}")
  elseif c:includes("pare-e-pense") then
    local m = momentos[div.attributes["momento"] or ""] or ""
    return envolver(div, "\\begin{blocopense}{" .. m .. "}", "\\end{blocopense}")
  elseif c:includes("exercicio") then
    local n = tonumber(div.attributes["nivel"]) or 1
    return envolver(div, "\\begin{blocoexercicio}{" .. n .. "}", "\\end{blocoexercicio}")
  elseif c:includes("missao") then
    local m = escapar(div.attributes["missoes"] or "")
    return envolver(div, "\\begin{blocomissao}{" .. m .. "}", "\\end{blocomissao}")
  elseif c:includes("larguras") then
    local v = {}
    for n in (div.attributes["valores"] or ""):gmatch("[%d%.]+") do table.insert(v, tonumber(n) / 100) end
    return pandoc.walk_block(div, {Table = function(t)
      for k, spec in ipairs(t.colspecs) do
        if v[k] then t.colspecs[k] = {spec[1], v[k]} end
      end
      return t
    end}).content
  elseif c:includes("dados") then
    local esq = div.attributes["alinhamento"] == "centro" and "\\fill" or "0pt"
    local fonte = (div.attributes["fonte"] or "small"):gsub("[^%a]", "")
    return envolver(div, "\\begingroup\\ttfamily\\" .. fonte .. "\\setlength{\\LTleft}{" .. esq .. "}\\setlength{\\LTright}{\\fill}\\setlength{\\LTpre}{6pt}\\zebrafalse", "\\endgroup")
  elseif c:includes("abertura") then
    return envolver(div, "\\begin{abertura}", "\\end{abertura}")
  elseif c:includes("ia") then
    return envolver(div, "\\begin{blocoia}", "\\end{blocoia}")
  elseif c:includes("resposta") then
    local e = escapar(div.attributes["exercicio"] or "")
    return envolver(div, "\\begin{blocoresposta}{" .. e .. "}", "\\end{blocoresposta}")
  end
end

-- Tabelas: largura natural das colunas e sem quebra de página
local function Table(t)
  if not quarto.doc.is_format("latex") then return nil end
  for k, spec in ipairs(t.colspecs) do
    t.colspecs[k] = {spec[1], pandoc.ColWidthDefault}
  end
  local ncols = math.max(1, #t.colspecs)
  local largura = math.max(8, math.floor(90 / ncols))
  local function linhas_da(row)
    local maior = 1
    for _, cell in ipairs(row.cells) do
      local texto = pandoc.utils.stringify(cell.contents)
      local tam = utf8.len(texto) or #texto
      maior = math.max(maior, math.ceil(tam / largura))
    end
    return maior
  end
  local n = 0
  for _, b in ipairs(t.bodies) do
    for _, row in ipairs(b.body) do n = n + linhas_da(row) end
  end
  n = math.ceil(n * 1.25)
  -- Tabelas longas podem quebrar entre páginas: basta caber o começo
  if n > 30 then n = 8 end
  return {latex("\\Needspace{" .. (n + 5) .. "\\baselineskip}%tabela"), t}
end

local function Span(sp)
  if sp.classes:includes("crp") and quarto.doc.is_format("latex") then
    local r = sp.content
    r:insert(pandoc.RawInline("latex", nota_crp()))
    return r
  end
end

-- Subtítulos não ficam sozinhos no pé da página quando são seguidos de uma tabela
local function needspace_de(b)
  if b.t == "RawBlock" and b.format == "latex" then
    local n = b.text:match("^\\Needspace{(%d+)\\baselineskip}%%tabela$")
    if n then return tonumber(n) end
  end
  return nil
end

local function procurar_tabela(blocos, inicio, limite)
  local extra = 0
  for j = inicio, math.min(#blocos, inicio + limite) do
    local b = blocos[j]
    local n = needspace_de(b)
    if n then return n + extra end
    if b.t == "Div" then
      local m = procurar_tabela(b.content, 1, 3)
      if m then return m + extra end
      return nil
    elseif (b.t == "Para" or b.t == "Plain") and extra == 0 then
      local tam = utf8.len(pandoc.utils.stringify(b)) or 0
      if tam > 200 then return nil end
      extra = 3
    elseif b.t == "RawBlock" and #b.text < 100 then
      -- comando curto de formatação entre o subtítulo e a tabela: segue procurando
    else
      return nil
    end
  end
  return nil
end

local function Blocks(blocos)
  if not quarto.doc.is_format("latex") then return nil end
  local saida = pandoc.Blocks({})
  for k, b in ipairs(blocos) do
    if b.t == "Header" and b.level >= 2 then
      local n = procurar_tabela(blocos, k + 1, 3)
      if n then saida:insert(latex("\\Needspace{" .. (n + 4) .. "\\baselineskip}")) end
    end
    saida:insert(b)
  end
  return saida
end

return {
  {Meta = Meta},
  {Pandoc = Pandoc},
  {Div = Div, Table = Table},
  {Blocks = Blocks},
  {Span = Span},
}
