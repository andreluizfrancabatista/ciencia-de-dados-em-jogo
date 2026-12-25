#!/usr/bin/env python3
"""Executa os blocos de Python de um capítulo, em ordem, numa única sessão.

Uso: python3 executar_python.py <pasta-dos-dados> [<pasta-das-figuras>]
     (os blocos chegam pela entrada padrão, em JSON)

Entrada: {"blocos": ["codigo 1", "codigo 2", ...]}
Saída:   [resultado do bloco 1, resultado do bloco 2, ...]

Cada resultado é um dicionário com:
  "saida":  o que o bloco imprimiu (print, df.info(), ...), se houver
  "valor":  o valor da última linha, se ela for uma expressão, como no Jupyter e no Colab:
            {"tipo": "tabela", "colunas", "indice", "linhas", "rodape"}  DataFrame ou Series
            {"tipo": "texto", "texto"}                                    qualquer outro valor
  "erro":   a última linha da mensagem de erro do Python ("KeyError: 'idade'")
  "figuras": os gráficos do matplotlib criados no bloco, um arquivo PDF para cada um:
            [{"arquivo", "largura", "altura"}], com as medidas em centímetros

Gráficos: o matplotlib só é usado se o próprio capítulo desenhar alguma coisa. Se existir o
arquivo graficos.matplotlibrc na pasta do volume, ele define a aparência (cores, tamanho).

O filtro comum/filtros/blocos.lua chama este script uma vez por capítulo. Os blocos de um
capítulo compartilham as variáveis: um df criado num bloco continua valendo no seguinte,
como num notebook. Um capítulo não enxerga as variáveis de outro. Os arquivos de dados
são lidos da pasta indicada, por isso o texto pode escrever pd.read_csv("escolinha.csv").

Nenhum resultado do livro é digitado à mão: todos saem daqui, com a versão do pandas
instalada na máquina que gera o PDF (a mesma do jogo, pandas 3).
"""
import ast
import contextlib
import hashlib
import io
import json
import math
import os
import sys
import traceback
import warnings

import pandas as pd

LIMITE_PADRAO = 10  # acima disso, mostra o começo e o fim, como o pandas


def coluna_em_texto(s):
    """Converte os valores de uma Series em textos, no formato que o pandas mostra."""
    if pd.api.types.is_float_dtype(s.dtype):
        validos = [v for v in s if not pd.isna(v)]
        casas = 1
        for v in validos:
            t = f"{v:.6f}".rstrip("0")
            casas = max(casas, len(t.split(".")[1]) if "." in t else 0)
        casas = max(1, min(casas, 6))
        return [None if pd.isna(v) else f"{v:.{casas}f}" for v in s]
    saida = []
    for v in s:
        if v is pd.NaT or (not isinstance(v, (list, dict)) and pd.isna(v)):
            saida.append({"nulo": "NaT" if (pd.api.types.is_datetime64_any_dtype(s.dtype) or pd.api.types.is_timedelta64_dtype(s.dtype)) else
                          ("<NA>" if v is pd.NA else ("None" if v is None else "NaN"))})
        elif isinstance(v, pd.Timestamp):
            saida.append(str(v.date()) if v == v.normalize() else str(v))
        elif isinstance(v, float):
            saida.append(f"{v:g}")
        else:
            saida.append(str(v))
    return [x if x is not None else {"nulo": "NaN"} for x in saida]


def recortar(obj, limite):
    n = len(obj)
    if limite is None or n <= limite:
        return obj, None
    meio = limite // 2
    return pd.concat([obj.iloc[:meio], obj.iloc[n - (limite - meio):]]), meio


def tabela(obj, limite):
    eh_serie = isinstance(obj, pd.Series)
    df = obj.to_frame(name=obj.name if obj.name is not None else "") if eh_serie else obj
    parte, corte = recortar(df, limite)
    colunas = [str(c) for c in parte.columns]
    valores = [coluna_em_texto(parte[c]) for c in parte.columns]
    indice = [{"nulo": "NaN"} if not isinstance(i, (tuple, list)) and pd.isna(i) else str(i)
              for i in parte.index]
    linhas = [[valores[j][i] if valores[j][i] is not None else {"nulo": "NaN"}
               for j in range(len(colunas))] for i in range(len(indice))]
    n = len(df)
    plural = "linha" if n == 1 else "linhas"
    if eh_serie:
        rodape = f"{n} {plural} · dtype: {obj.dtype}"
        if obj.name is not None:
            rodape = f"Name: {obj.name} · " + rodape
    else:
        rodape = f"{n} {plural} × {df.shape[1]} {'coluna' if df.shape[1] == 1 else 'colunas'}"
    nome_indice = obj.index.name or ""
    r = {"tipo": "tabela", "serie": eh_serie, "colunas": colunas, "indice": indice,
         "nome_indice": str(nome_indice), "linhas": linhas, "rodape": rodape}
    if corte is not None:  # sem null no JSON (o Lua o recebe como um valor especial)
        r["corte"] = corte
    return r


def mostrar(valor, limite):
    if isinstance(valor, (pd.DataFrame, pd.Series)):
        return tabela(valor, limite)
    if valor is None:
        return None
    return {"tipo": "texto", "texto": repr(valor) if not isinstance(valor, str) else repr(valor)}


def eh_dado(valor):
    """Falso para o que os comandos de gráfico devolvem (Axes, ou uma Series de Axes)."""
    if isinstance(valor, pd.Series) and len(valor):
        return not type(valor.iloc[0]).__module__.startswith("matplotlib")
    return isinstance(valor, (pd.DataFrame, pd.Series))


def guardar_figuras(pasta, prefixo):
    """Salva os gráficos abertos em PDF e os fecha. Sem matplotlib no capítulo, não faz nada."""
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is None or not pasta:
        return []
    figuras = []
    for k, numero in enumerate(plt.get_fignums(), 1):
        fig = plt.figure(numero)
        nome = f"{prefixo}-{k}.pdf"
        largura, altura = fig.get_size_inches()
        os.makedirs(pasta, exist_ok=True)
        fig.savefig(os.path.join(pasta, nome), metadata={"CreationDate": None})
        figuras.append({"arquivo": nome, "largura": round(largura * 2.54, 2), "altura": round(altura * 2.54, 2)})
    plt.close("all")
    return figuras


def executar(codigo, ambiente, limite, pasta_figuras=None, prefixo="figura"):
    resultado = {}
    buffer = io.StringIO()
    try:
        arvore = ast.parse(codigo)
        ultima = None
        if arvore.body and isinstance(arvore.body[-1], ast.Expr):
            ultima = ast.Expression(arvore.body.pop().value)
        with contextlib.redirect_stdout(buffer), warnings.catch_warnings(record=True) as avisos:
            warnings.simplefilter("always")
            exec(compile(arvore, "<livro>", "exec"), ambiente)
            if ultima is not None:
                valor = eval(compile(ultima, "<livro>", "eval"), ambiente)
                figuras = guardar_figuras(pasta_figuras, prefixo)
                # num bloco com gráfico, a última linha devolve só um objeto do matplotlib: não aparece no livro
                v = None if figuras and not eh_dado(valor) else mostrar(valor, limite)
                if v:
                    resultado["valor"] = v
            else:
                figuras = guardar_figuras(pasta_figuras, prefixo)
            if figuras:
                resultado["figuras"] = figuras
    except Exception as e:  # o erro faz parte do exemplo
        # só a primeira linha da mensagem (algumas mensagens do pandas trazem sugestões em várias linhas)
        resultado["erro"] = traceback.format_exception_only(type(e), e)[-1].strip().split("\n")[0]
        avisos = []
    # avisos do pandas aparecem no Colab, em destaque; aqui, só a primeira frase de cada um
    vistos = []
    for a in avisos:
        frase = str(a.message).split("\n")[0]
        texto = f"{a.category.__name__}: {frase}"
        if texto not in vistos:
            vistos.append(texto)
    if vistos:
        resultado["aviso"] = "\n".join(vistos)
    if buffer.getvalue().strip():
        resultado["saida"] = buffer.getvalue().rstrip()
    return resultado


def main():
    pasta = sys.argv[1]
    pasta_figuras = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else None
    estilo = os.path.abspath(os.path.join(pasta, "..", "graficos.matplotlibrc"))
    os.environ["MPLBACKEND"] = "agg"
    if os.path.exists(estilo):
        os.environ["MATPLOTLIBRC"] = estilo
    entrada = json.load(sys.stdin)
    os.chdir(pasta)
    pd.set_option("display.width", 100)
    ambiente = {"__name__": "__main__"}
    saida = []
    capitulo = hashlib.sha1(json.dumps(entrada, sort_keys=True).encode()).hexdigest()[:10]
    for n, bloco in enumerate(entrada["blocos"], 1):
        if isinstance(bloco, dict):
            codigo, limite = bloco["codigo"], bloco.get("linhas") or LIMITE_PADRAO
        else:
            codigo, limite = bloco, LIMITE_PADRAO
        saida.append(executar(codigo, ambiente, limite, pasta_figuras, f"{capitulo}-{n:02d}"))
    json.dump(saida, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
