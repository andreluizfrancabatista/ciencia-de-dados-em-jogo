#!/usr/bin/env python3
"""Gera um notebook do Colab por capítulo, em exploratoria/notebooks/capNN.ipynb.

Uso (a partir da raiz do repositório):  python3 exploratoria/ferramentas/gerar_notebooks.py

Cada notebook tem:
  1. uma célula que baixa do GitHub os arquivos de dados citados no capítulo;
  2. os títulos das seções e todos os códigos executados no livro
     ({.python .executar} e {.python .resultado}), na mesma ordem;
  3. os enunciados dos exercícios, cada um seguido de uma célula vazia.

O texto do livro não entra no notebook: o notebook acompanha a leitura do PDF.
Requer o pandoc (o do Quarto serve: quarto pandoc).
"""
import json
import re
import subprocess
from pathlib import Path

VOLUME = Path(__file__).resolve().parent.parent
REPO = "andreluizfrancabatista/ciencia-de-dados-em-jogo"
DADOS_URL = f"https://raw.githubusercontent.com/{REPO}/main/exploratoria/dados/"
COLAB_URL = f"https://colab.research.google.com/github/{REPO}/blob/main/exploratoria/notebooks/"


def pandoc_json(arquivo):
    for cmd in (["quarto", "pandoc"], ["pandoc"]):
        try:
            saida = subprocess.run(cmd + ["-f", "markdown", "-t", "json", str(arquivo)],
                                   capture_output=True, text=True, check=True).stdout
            return json.loads(saida)
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue
    raise SystemExit("pandoc não encontrado")


def texto(inlines):
    """Converte inlines do pandoc em Markdown simples."""
    partes = []
    for i in inlines:
        t = i["t"]
        if t == "Str":
            partes.append(i["c"])
        elif t in ("Space", "SoftBreak"):
            partes.append(" ")
        elif t == "Code":
            partes.append(f"`{i['c'][1]}`")
        elif t in ("Strong",):
            partes.append(f"**{texto(i['c'])}**")
        elif t in ("Emph",):
            partes.append(f"*{texto(i['c'])}*")
        elif t == "Link":
            partes.append(texto(i["c"][1]))
        elif t == "Quoted":
            partes.append(f"\"{texto(i['c'][1])}\"")
        elif t == "Span":
            partes.append(texto(i["c"][1]))
    return "".join(partes)


def celula_md(fonte):
    return {"cell_type": "markdown", "metadata": {}, "source": fonte}


def celula_codigo(fonte):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": fonte}


def percorrer(blocos, celulas, estado):
    for b in blocos:
        t = b["t"]
        if t == "Header":
            nivel, (ident, classes, _), conteudo = b["c"]
            if nivel == 2:
                celulas.append(celula_md(f"## {texto(conteudo)}"))
        elif t == "CodeBlock":
            (_, classes, _), codigo = b["c"]
            if "python" in classes and ({"executar", "resultado"} & set(classes)):
                celulas.append(celula_codigo(codigo))
        elif t == "Div":
            (_, classes, attrs), conteudo = b["c"]
            if "exercicio" in classes:
                estado["exercicio"] += 1
                nivel = dict(attrs).get("nivel", "1")
                enunciado = " ".join(texto(p["c"]) for p in conteudo if p["t"] == "Para")
                celulas.append(celula_md(f"**Exercício {estado['cap']}.{estado['exercicio']}** "
                                         f"({'★' * int(nivel)})\n\n{enunciado}"))
                celulas.append(celula_codigo(""))
            elif "erro-comum" in classes or "dica" in classes:
                percorrer(conteudo, celulas, estado)


def main():
    pasta = VOLUME / "notebooks"
    pasta.mkdir(exist_ok=True)
    # só os arquivos que estão no repositório (os gerados pelos exemplos ficam de fora)
    ignorados = subprocess.run(["git", "check-ignore"] + [str(p) for p in (VOLUME / "dados").glob("*.csv")],
                               capture_output=True, text=True).stdout.split()
    existentes = {p.name for p in (VOLUME / "dados").glob("*.csv") if str(p) not in ignorados}
    for qmd in sorted((VOLUME / "capitulos").glob("[0-9][0-9]-*.qmd")):
        cap = int(qmd.name[:2])
        doc = pandoc_json(qmd)
        titulo = texto(doc["blocks"][0]["c"][2]) if doc["blocks"][0]["t"] == "Header" else qmd.stem
        conteudo = qmd.read_text(encoding="utf-8")
        arquivos = sorted({a for a in re.findall(r"[\w-]+\.csv", conteudo) if a in existentes})
        nome = f"cap{cap:02d}.ipynb"
        celulas = [
            celula_md(f"# Capítulo {cap}. {titulo}\n\n*Ciência de Dados em Jogo: Análise Exploratória de Dados com pandas*, "
                      "de André Luiz França Batista (CC BY-NC-SA 4.0).\n\n"
                      "Este notebook acompanha o capítulo do livro: ele traz os códigos dos exemplos, na mesma "
                      "ordem, e os exercícios. Execute primeiro a célula abaixo, que baixa os arquivos de dados."),
            celula_codigo("\n".join(f"!wget -q -N {DADOS_URL}{a}" for a in arquivos) +
                          "\n\nimport pandas as pd\nprint(\"pandas\", pd.__version__)"),
        ]
        estado = {"cap": cap, "exercicio": 0}
        percorrer(doc["blocks"], celulas, estado)
        nb = {"cells": celulas, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python",
              "name": "python3"}, "language_info": {"name": "python"}, "colab": {"provenance": []}},
              "nbformat": 4, "nbformat_minor": 5}
        for c in nb["cells"]:
            linhas = c["source"].split("\n")
            c["source"] = [l + "\n" for l in linhas[:-1]] + [linhas[-1]]
        (pasta / nome).write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{nome}: {len(celulas)} células; dados: {', '.join(arquivos)}")


if __name__ == "__main__":
    main()
