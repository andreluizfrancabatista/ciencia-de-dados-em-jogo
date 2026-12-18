#!/usr/bin/env python3
"""Gera os arquivos CSV do livro em limpeza/dados/, sempre iguais (semente fixa).

Uso (a partir da raiz do repositório):  python3 limpeza/ferramentas/gerar_dados.py

Os dados são do livro, e não do jogo: setores do Tamanduá F.C. que não aparecem nas fases
do Faxineiro de Dados (escolinha, peneira, cantina, loja, patrocínio, Kombi, torcida).
Assim o livro ensina o caminho sem entregar as soluções das fases.

Cada função gera um arquivo. Os exercícios de nível 3 têm um segundo arquivo (x-2.csv),
com os mesmos tipos de problema em outras linhas, para o leitor conferir que a sua
solução é uma regra, e não um remendo.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent / "dados"

PRENOMES = ["Ana", "Bruno", "Carla", "Davi", "Elisa", "Felipe", "Gabriela", "Heitor", "Isadora", "João",
            "Kaique", "Larissa", "Miguel", "Nina", "Otávio", "Pietra", "Rafael", "Sofia", "Thiago", "Valentina",
            "Wesley", "Yasmin", "Arthur", "Beatriz", "Caio", "Laura", "Enzo", "Lívia", "Gustavo", "Manuela"]
SOBRENOMES = ["Souza", "Oliveira", "Santos", "Lima", "Ferreira", "Alves", "Pereira", "Costa", "Rodrigues",
              "Martins", "Gomes", "Ribeiro", "Carvalho", "Rocha", "Almeida", "Nunes", "Mendes", "Barbosa"]
BAIRROS = ["Centro", "Vila Nova", "Jardim das Flores", "Alto da Serra", "São Bento", "Buritis"]


def salvar(nome, colunas, linhas):
    PASTA.mkdir(exist_ok=True)
    with open(PASTA / nome, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(colunas)
        w.writerows(linhas)
    print(f"{nome}: {len(linhas)} linhas")


def nomes(rnd, n):
    vistos, saida = set(), []
    while len(saida) < n:
        nome = f"{rnd.choice(PRENOMES)} {rnd.choice(SOBRENOMES)}"
        if nome not in vistos:
            vistos.add(nome)
            saida.append(nome)
    return saida


def escolinha():
    """Capítulo 2: alunos da escolinha de futebol. Nada para limpar, só explorar.
    Suspeitas para anotar: mensalidades vazias (bolsistas?) e presença acima de 100."""
    rnd = random.Random(2)
    turmas = {"sub-9": (2017, 2018), "sub-11": (2015, 2016), "sub-13": (2013, 2014)}
    linhas = []
    for i, nome in enumerate(nomes(rnd, 64), start=1):
        turma = rnd.choices(list(turmas), weights=[5, 7, 4])[0]
        ano = rnd.choice(turmas[turma])
        nasc = date(ano, 1, 1) + timedelta(days=rnd.randrange(365))
        bairro = rnd.choices(BAIRROS, weights=[6, 5, 3, 2, 3, 2])[0]
        mensalidade = "" if rnd.random() < 0.12 else rnd.choice([60.0, 60.0, 75.0, 90.0])
        presenca = rnd.randint(45, 100)
        if i in (17, 41):
            presenca = rnd.choice([108, 112])
        linhas.append([i, nome, nasc.isoformat(), turma, bairro, mensalidade, presenca])
    salvar("escolinha.csv", ["matricula", "nome", "nascimento", "turma", "bairro", "mensalidade", "presenca_pct"], linhas)


def resultados():
    """Capítulo 1: os seis jogos do turno, com um jogo copiado duas vezes e o placar como texto."""
    jogos = [
        (1, "Ipê Roxo E.C.", "fora", "0 x 2"),
        (2, "Vereda F.C.", "casa", "1 x 1"),
        (3, "Atlético Serra Azul", "fora", "0 x 3"),
        (4, "Real Pequi", "casa", "2 x 2"),
        (4, "Real Pequi", "casa", "2 x 2"),
        (5, "Carcará F.C.", "fora", "0 x 1"),
        (6, "União Buriti", "casa", "1 x 2"),
    ]
    salvar("resultados.csv", ["rodada", "adversario", "mando", "placar"], [list(j) for j in jogos])


if __name__ == "__main__":
    resultados()
    escolinha()
