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
        if i == 2:
            bairro = "Baduy"  # nome curto, para a primeira tabela do livro caber na largura
        linhas.append([i, nome, nasc.isoformat(), turma, bairro, mensalidade, presenca])
    salvar("escolinha.csv", ["matricula", "nome", "nascimento", "turma", "bairro", "mensalidade", "presenca_pct"], linhas)


def resultados():
    """Capítulo 1: os seis jogos do Tamanduá antes do jogo começar, com o jogo da rodada 3
    copiado duas vezes. Adversários, mandos e placares iguais aos do Faxineiro de Dados
    (src/narrativa/liga.js: calendario() e ANTES), para bater com a tabela do jogo."""
    jogos = [
        (1, "Sabiá E.C.", "casa", 0, 2),
        (2, "Carcará F.C.", "fora", 1, 1),
        (3, "Jatobá A.C.", "casa", 0, 3),
        (3, "Jatobá A.C.", "casa", 0, 3),
        (4, "Lobeira E.C.", "fora", 2, 2),
        (5, "Real Pequi", "casa", 0, 1),
        (6, "Vereda F.C.", "fora", 1, 2),
    ]
    salvar("resultados.csv", ["rodada", "adversario", "mando", "gols_pro", "gols_contra"], [list(j) for j in jogos])
    # segundo arquivo (exercício de nível 3): o time sub-13 da escolinha na Copa Regional de Base,
    # com dois jogos copiados em outras posições
    sub13 = [
        (1, "Ipê Roxo E.C.", "fora", 2, 1),
        (2, "União Buriti", "casa", 3, 0),
        (3, "Carcará F.C.", "fora", 1, 1),
        (4, "Vereda F.C.", "casa", 0, 2),
        (5, "Sabiá E.C.", "fora", 4, 2),
        (5, "Sabiá E.C.", "fora", 4, 2),
        (6, "Real Pequi", "casa", 1, 0),
        (7, "Lobeira E.C.", "fora", 2, 3),
        (8, "Jatobá A.C.", "casa", 2, 2),
        (8, "Jatobá A.C.", "casa", 2, 2),
    ]
    salvar("resultados-2.csv", ["rodada", "adversario", "mando", "gols_pro", "gols_contra"], [list(j) for j in sub13])


PRODUTOS_CANTINA = {"pastel": 7.0, "refrigerante": 5.0, "água": 3.0, "pipoca": 4.5, "espetinho": 9.0, "café": 2.5}


def preco_texto(v):
    return "R$ " + f"{v:.2f}".replace(".", ",")


def cantina():
    """Capítulo 2 (exercícios): vendas da cantina nos três jogos em casa do turno.
    Para explorar, não para limpar. Suspeitas: preço guardado como texto ("R$ 4,50")
    e forma de pagamento vazia em algumas vendas."""
    rnd = random.Random(22)
    linhas, venda = [], 1
    for rodada, n in ((1, 26), (3, 31), (5, 23)):
        for _ in range(n):
            produto = rnd.choices(list(PRODUTOS_CANTINA), weights=[6, 7, 4, 3, 3, 2])[0]
            qtd = rnd.choices([1, 2, 3, 4], weights=[10, 5, 2, 1])[0]
            pagamento = "" if rnd.random() < 0.1 else rnd.choice(["pix", "pix", "dinheiro", "cartão"])
            linhas.append([venda, rodada, produto, qtd, preco_texto(PRODUTOS_CANTINA[produto]), pagamento])
            venda += 1
    salvar("cantina.csv", ["venda", "rodada", "produto", "quantidade", "preco", "pagamento"], linhas)

    # segundo arquivo: a barraca do clube na festa junina de Vila Serena, com outros problemas
    # nas mesmas colunas (quantidade negativa, mais pagamentos vazios, uma coluna quase vazia)
    rnd = random.Random(23)
    linhas = []
    produtos = {"pastel": 7.0, "quentão": 6.0, "pipoca": 4.5, "canjica": 6.5, "refrigerante": 5.0}
    for venda in range(1, 58):
        produto = rnd.choice(list(produtos))
        qtd = rnd.choices([1, 2, 3], weights=[8, 4, 1])[0]
        if venda in (12, 40):
            qtd = -1
        pagamento = "" if rnd.random() < 0.25 else rnd.choice(["pix", "dinheiro"])
        obs = "troco errado" if venda == 33 else ""
        linhas.append([venda, 0, produto, qtd, preco_texto(produtos[produto]), pagamento, obs])
    salvar("cantina-2.csv", ["venda", "rodada", "produto", "quantidade", "preco", "pagamento", "observacao"], linhas)


if __name__ == "__main__":
    resultados()
    escolinha()
    cantina()
