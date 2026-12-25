#!/usr/bin/env python3
"""Gera os arquivos CSV do livro em exploratoria/dados/, sempre iguais (semente fixa).

Uso (a partir da raiz do repositório):  python3 exploratoria/ferramentas/gerar_dados.py

Os dados são do livro, e não do jogo: o mercado é parecido com o da Liga da turma, mas com
colunas e perguntas que as missões não usam. Assim o livro ensina o caminho sem entregar as
respostas das tarefas. Cada função usa o próprio gerador, e acrescentar um arquivo novo não
muda os anteriores.
"""
import csv
import random
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent / "dados"
MAX_NOME = 15  # para as tabelas caberem na largura da página, contando os espaços

PRENOMES = ["Adriel", "Breno", "Cauã", "Danilo", "Eder", "Fábio", "Gael", "Hugo", "Ícaro", "Jairo", "Kleber",
            "Luan", "Mauro", "Nando", "Orlando", "Paulo", "Ramon", "Saulo", "Tiago", "Vítor", "Willian", "Yago",
            "Alan", "Beto", "Cássio", "Dênis", "Everton", "Flávio", "Giovani", "Igor"]
SOBRENOMES = ["Abreu", "Bastos", "Campos", "Duarte", "Faria", "Goulart", "Leal", "Machado", "Neves", "Prado",
              "Queiroz", "Ramos", "Sales", "Teixeira", "Vargas", "Xavier"]


def salvar(nome, colunas, linhas):
    PASTA.mkdir(exist_ok=True)
    with open(PASTA / nome, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(colunas)
        w.writerows(linhas)
    print(f"{nome}: {len(linhas)} linhas")


def nomes(rnd, n, fora=()):
    todos = [f"{p} {s}" for p in PRENOMES for s in SOBRENOMES]
    todos = [x for x in todos if len(x) <= MAX_NOME and x not in fora]
    return rnd.sample(todos, n)


# ------------------------------------------------------------ Capítulo 1
COLUNAS_ELENCO = ["camisa", "nome", "setor", "jogos", "jogos_fora", "cartoes", "contrato_meses", "salario"]
ELENCO = [
    # O elenco do clube do livro. A defesa tem a maior soma de jogos fora; o ataque, a maior média.
    (1, "Orlando Prado", "goleiro", 35, 1, 2, 14, 5200),
    (12, "Gael Neves", "goleiro", 3, 4, 0, 20, 2100),
    (23, "Beto Sales", "goleiro", 0, 6, 0, 8, 1500),
    (2, "Ramon Bastos", "defesa", 31, 5, 6, 10, 4100),
    (3, "Kleber Abreu", "defesa", 28, 9, 9, 16, 4800),
    (4, "Hugo Teixeira", "defesa", 24, 12, 7, 5, 4400),
    (6, "Alan Goulart", "defesa", 30, 6, 4, 22, 3900),
    (13, "Mauro Leal", "defesa", 17, 11, 5, 9, 2800),
    (14, "Cauã Ramos", "defesa", 12, 7, 2, 28, 1900),
    (15, "Eder Vargas", "defesa", 9, 14, 3, 4, 2300),
    (16, "Saulo Campos", "defesa", 15, 8, 4, 12, 2500),
    (22, "Igor Machado", "defesa", 6, 5, 1, 30, 1700),
    (5, "Dênis Faria", "meio", 33, 3, 8, 18, 5000),
    (8, "Paulo Queiroz", "meio", 29, 7, 7, 7, 5600),
    (10, "Vítor Duarte", "meio", 32, 4, 3, 11, 7400),
    (17, "Jairo Xavier", "meio", 18, 9, 5, 15, 3000),
    (18, "Nando Prado", "meio", 14, 6, 2, 24, 2200),
    (20, "Yago Leal", "meio", 11, 8, 3, 6, 2400),
    (21, "Fábio Ramos", "meio", 8, 5, 1, 26, 1800),
    (7, "Tiago Goulart", "ataque", 19, 17, 4, 6, 6200),
    (9, "Cássio Bastos", "ataque", 22, 14, 5, 13, 8100),
    (11, "Danilo Sales", "ataque", 25, 10, 3, 9, 6700),
    (19, "Breno Vargas", "ataque", 10, 16, 2, 19, 2900),
    (25, "Luan Abreu", "ataque", 7, 13, 1, 21, 2000),
]


def elenco():
    salvar("elenco.csv", COLUNAS_ELENCO, ELENCO)


def _jogador(rnd, setor):
    fora = min(30, int(rnd.expovariate(1 / 5)))
    jogos = max(0, min(38 - fora, int(rnd.gauss(23, 8))))
    taxa = {"goleiro": 0.05, "defesa": 0.20, "meio": 0.17, "ataque": 0.10}[setor]
    cartoes = sum(rnd.random() < taxa for _ in range(jogos))
    salario = round(rnd.lognormvariate(8.3, 0.5) * (1.25 if setor == "ataque" else 1), -2)
    return [jogos, fora, cartoes, rnd.randint(1, 36), int(salario)]


def vitrine():
    """O mercado do livro: jogadores que os outros clubes aceitam negociar."""
    rnd = random.Random(20261)
    lista = nomes(rnd, 160, {linha[1] for linha in ELENCO})
    linhas = []
    for i, nome in enumerate(lista, 1):
        setor = rnd.choices(["goleiro", "defesa", "meio", "ataque"], [10, 34, 32, 24])[0]
        linhas.append([100 + i, nome, setor, *_jogador(rnd, setor)])
    salvar("vitrine.csv", ["codigo", *COLUNAS_ELENCO[1:]], linhas)


def academia(arquivo, semente, grupos):
    """Exercícios: a frequência dos jovens da academia de base."""
    rnd = random.Random(semente)
    lista = nomes(rnd, sum(n for _, n, _ in grupos))
    linhas = []
    for categoria, n, media in grupos:
        for _ in range(n):
            faltas = max(0, min(20, int(rnd.gauss(media, 2.5))))
            linhas.append([lista.pop(), categoria, 40 - faltas, faltas, rnd.randint(0, 12)])
    rnd.shuffle(linhas)
    salvar(arquivo, ["nome", "categoria", "treinos", "faltas", "jogos"], linhas)


def conferir():
    problemas = []
    for arquivo in sorted(PASTA.glob("*.csv")):
        with open(arquivo, encoding="utf-8") as f:
            for linha in csv.DictReader(f):
                if len(linha.get("nome") or "") > MAX_NOME:
                    problemas.append(f"{arquivo.name}: {linha['nome']}")
    print("conferência:", "ok" if not problemas else problemas)


if __name__ == "__main__":
    elenco()
    vitrine()
    academia("academia.csv", 11, [("sub-15", 26, 4), ("sub-17", 18, 5), ("sub-20", 8, 8)])
    academia("academia-2.csv", 12, [("sub-15", 20, 5), ("sub-17", 21, 4), ("sub-20", 9, 5), ("sub-23", 1, 13)])
    conferir()
