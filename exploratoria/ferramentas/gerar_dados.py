#!/usr/bin/env python3
"""Gera os arquivos CSV do livro em exploratoria/dados/, sempre iguais (semente fixa).

Uso (a partir da raiz do repositório):  python3 exploratoria/ferramentas/gerar_dados.py

Os dados são do livro, e não do jogo: o mercado é parecido com o da Liga da turma, mas com
colunas e perguntas que as missões não usam. Assim o livro ensina o caminho sem entregar as
respostas das tarefas. Cada função usa o próprio gerador, e acrescentar um arquivo novo não
muda os anteriores.
"""
import csv
import math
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


# ------------------------------------------------------------ Capítulo 2
FORMAS = {
    "livre": ["livre", "Livre", "LIVRE", " livre", "sem clube"],
    "emprestado": ["emprestado", "Emprestado", "emprest.", "EMPRESTADO "],
    "com contrato": ["com contrato", "Com contrato", "contrato", "COM CONTRATO"],
    "sub-17": ["sub-17", "Sub-17", "sub 17", "SUB-17 "],
    "sub-20": ["sub-20", "Sub-20", "sub 20", "SUB-20"],
    "adulto": ["adulto", "Adulto", "ADULTO", " adulto"],
}
CIDADES = ["Lagoa Funda", "Morro Azul", "Serra Baixa", "Porto Novo"]


def observados():
    """A planilha do olheiro: uma linha por observação, digitada por várias pessoas."""
    rnd = random.Random(20262)
    lista = nomes(rnd, 67)
    lista.insert(40, lista[9])  # dois atletas diferentes com o mesmo nome
    registros = rnd.sample(range(1000, 2000), 68)
    linhas, copias = [], []

    def suja(valor):
        return rnd.choice(FORMAS[valor]) if rnd.random() < 0.6 else valor

    for i, nome in enumerate(lista):
        registro = f"F-{registros[i]}" if i % 6 != 5 else ""
        categoria = rnd.choices(["sub-17", "sub-20", "adulto"], [3, 4, 3])[0]
        situacao = rnd.choices(["livre", "emprestado", "com contrato"], [6, 2, 3])[0]
        cidade = rnd.choice(CIDADES)
        contato = f"9{rnd.randint(1000, 9999)}-{rnd.randint(1000, 9999)}" if rnd.random() > 0.13 else ""
        for visita in range(1, 2 + (rnd.random() < 0.28)):
            if visita == 2 and situacao == "livre" and rnd.random() < 0.5:
                situacao = "com contrato"
            nota = "" if rnd.random() < 0.15 else round(min(10, max(2, rnd.gauss(6.3, 1.4))) * 2) / 2
            local = "" if registro and rnd.random() < 0.07 else cidade
            linhas.append([registro, nome, suja(categoria), local, suja(situacao), nota, contato, visita])
    for linha in rnd.sample(linhas, 7):  # copiadas e coladas
        copias.append(list(linha))
    for linha in rnd.sample([x for x in linhas if not x[0]], 4) + rnd.sample([x for x in linhas if x[0]], 3):
        outra = list(linha)  # a mesma observação, digitada de novo com outro texto
        outra[1] = rnd.choice([linha[1].upper(), linha[1] + " ", linha[1].replace(" ", "  ")])
        copias.append(outra)
    # linhas começadas e abandonadas: sem registro e sem nome
    vazias = [["", "", "adulto", "", "", "", "", 1], ["", "", "", "Morro Azul", "", "", "", 1]]
    todas = linhas + copias + vazias
    rnd.shuffle(todas)
    salvar("observados.csv", ["registro", "nome", "categoria", "cidade", "situacao", "nota", "contato", "visita"], todas)


ITENS = {
    "colete": ["colete", "Colete", "COLETE", "coletes"],
    "bola": ["bola", "Bola", " bola", "bolas"],
    "cone": ["cone", "Cone ", "cones", "CONE"],
    "caneleira": ["caneleira", "Caneleira", "caneleira ", "CANELEIRA"],
}


def estoque(arquivo, semente, n, extra=()):
    """Exercícios: o estoque de material de treino, contado por várias pessoas."""
    rnd = random.Random(semente)
    linhas = []
    for k in range(n):
        item = rnd.choice(list(ITENS))
        tamanho = rnd.choice(["P", "M", "G"]) if item in ("colete", "caneleira") else ""
        if tamanho and rnd.random() < 0.1:
            tamanho = ""
        local = rnd.choice(["vestiário", "campo 1", "campo 2"])
        for contagem in range(1, 2 + (rnd.random() < 0.3)):
            quantidade = "" if rnd.random() < 0.1 else rnd.randint(2, 30)
            linhas.append([f"M{semente}{k + 1:02d}", rnd.choice(ITENS[item]), tamanho, local, quantidade, contagem])
    linhas += [list(x) for x in extra]
    linhas += [list(x) for x in rnd.sample(linhas, 4)]
    rnd.shuffle(linhas)
    salvar(arquivo, ["codigo", "item", "tamanho", "local", "quantidade", "contagem"], linhas)


# ------------------------------------------------------------ Capítulo 3
PRAZOS = {6: ["6 meses", "0,5 ano"], 12: ["12 meses", "1 ano"], 18: ["18 meses", "1,5 ano"],
          24: ["24 meses", "2 anos"], 30: ["30 meses", "2,5 anos"]}


def reais(rnd, valor):
    """O mesmo valor, num dos jeitos de escrever dinheiro no Brasil."""
    milhar = f"{valor:,}".replace(",", ".")
    return rnd.choice([f"R$ {milhar},00", f"R$ {milhar}", milhar, f"{valor},00"])


def propostas():
    """As propostas dos empresários, os exames do departamento médico e as lesões."""
    rnd = random.Random(20263)
    lista = nomes(rnd, 40, {linha[1] for linha in ELENCO})
    codigos = list(range(301, 341))
    linhas = []
    for codigo, nome in zip(codigos, lista):
        salario = rnd.randrange(1400, 6600, 100)
        km = rnd.randrange(30, 1400) / 2  # de 15 a 700 km
        em_metros = rnd.random() < 0.35
        distancia = str(int(km * 1000)) if em_metros else f"{km:g}".replace(".", ",")
        linhas.append([codigo, nome, reais(rnd, salario), rnd.choice(PRAZOS[rnd.choice(list(PRAZOS))]), distancia])
    for k in (8, 27):
        linhas[k][2] = "a combinar"
    salvar("propostas.csv", ["codigo", "nome", "salario", "prazo", "distancia"], linhas)

    rnd = random.Random(4)
    sem_exame = set(rnd.sample(codigos, 7))
    examinados = [c for c in codigos if c not in sem_exame] + [345, 351, 360]
    rnd.shuffle(examinados)
    salvar("exames.csv", ["codigo", "exame"], [[c, "apto" if rnd.random() < 0.8 else "restrição"] for c in examinados])

    partes = ["joelho", "tornozelo", "coxa", "ombro", "virilha"]
    lesoes = [[c, rnd.choice(partes), rnd.randint(5, 60)]
              for c in codigos for _ in range(rnd.choice([0, 0, 1, 1, 2, 3]))]
    rnd.shuffle(lesoes)
    salvar("lesoes.csv", ["codigo", "parte", "dias"], lesoes)


ADVERSARIOS = ["Canoas do Sul", "Real Ladeira", "União da Serra", "Estrela do Vale", "Ferroviário Novo", "Atlético Pinhal",
               "Nacional do Lago", "Operário Azul", "Grêmio Praiano", "Sete de Abril", "Vila Operária", "Barra Funda FC",
               "Esporte Colina", "Juventude Norte"]
VIAGENS = {60: ["60 min", "1 h"], 90: ["90 min", "1,5 h"], 120: ["120 min", "2 h"], 150: ["150 min", "2,5 h"],
           180: ["180 min", "3 h"], 45: ["45 min", "0,75 h"]}


def amistosos(sufixo, semente, n, repetir=False):
    """Exercícios: os convites para amistosos e os gastos já lançados."""
    rnd = random.Random(semente)
    convites, gastos = [], []
    for k, adversario in enumerate(rnd.sample(ADVERSARIOS, n), 1):
        codigo = f"A{k:02d}"
        cota = rnd.randrange(1500, 9000, 250)
        convites.append([codigo, adversario, reais(rnd, cota), rnd.choice(VIAGENS[rnd.choice(list(VIAGENS))])])
        if k % 5 != 0:
            for tipo in rnd.sample(["ônibus", "hotel", "alimentação", "arbitragem"], rnd.randint(1, 3)):
                gastos.append([codigo, tipo, rnd.randrange(300, 2600, 50)])
    if repetir:
        convites.append(list(convites[2]))
    gastos.append(["A20", "ônibus", 800])
    rnd.shuffle(gastos)
    salvar(f"amistosos{sufixo}.csv", ["codigo", "adversario", "cota", "viagem"], convites)
    salvar(f"gastos{sufixo}.csv", ["codigo", "tipo", "valor"], gastos)


# ------------------------------------------------------------ Capítulo 4
def finalizacoes():
    """As finalizações do clube na última temporada: uma linha por chute, cabeceio ou falta."""
    rnd = random.Random(20264)
    jogadores = [linha[1] for linha in ELENCO if linha[2] in ("ataque", "meio")]
    pesos = [linha[3] * (3 if linha[2] == "ataque" else 1) for linha in ELENCO if linha[2] in ("ataque", "meio")]
    linhas = []
    for _ in range(340):
        tipo = rnd.choices(["pé", "cabeça", "falta"], [80, 13, 7])[0]
        if tipo == "cabeça":
            distancia = rnd.gauss(8, 1.8)
        elif tipo == "falta":
            distancia = rnd.gauss(24, 3)
        else:
            distancia = rnd.gauss(11, 2.6) if rnd.random() < 0.38 else rnd.gauss(25, 3.6)
        distancia = max(3, min(38, round(distancia)))
        gol = 0.36 / (1 + math.exp((distancia - 13) / 2.6)) + 0.02
        no_alvo = 0.62 - 0.012 * distancia
        x = rnd.random()
        resultado = "gol" if x < gol else "defendida" if x < gol + no_alvo * 0.6 else rnd.choice(["fora", "fora", "bloqueada"])
        linhas.append([rnd.randint(1, 38), rnd.randint(1, 93), rnd.choices(jogadores, pesos)[0], tipo, distancia, resultado])
    linhas.sort(key=lambda x: (x[0], x[1]))
    salvar("finalizacoes.csv", ["jogo", "minuto", "jogador", "tipo", "distancia", "resultado"], linhas)


def finalizadores():
    """Os atacantes do mercado, com o resumo das finalizações de cada um."""
    rnd = random.Random(42)
    lista = nomes(rnd, 46, {linha[1] for linha in ELENCO})
    linhas = []
    for k, nome in enumerate(lista):
        distancia = round(max(8, min(27, rnd.gauss(17, 4.5))), 1)
        aproveitamento = max(1, rnd.gauss(29 - 1.05 * distancia, 3.6))
        linhas.append([501 + k, nome, rnd.randint(28, 110), distancia, round(aproveitamento, 1)])
    salvar("finalizadores.csv", ["codigo", "nome", "finalizacoes", "distancia_media", "aproveitamento"], linhas)


def publico(arquivo, semente, n, base):
    """Exercícios: o público dos jogos em casa."""
    rnd = random.Random(semente)
    efeito = {"quarta": -500, "sábado": 250, "domingo": 650}
    linhas = []
    for k in range(1, n + 1):
        dia = rnd.choices(list(efeito), [3, 3, 4])[0]
        clima = rnd.choices(["sol", "chuva"], [7, 3])[0]
        ingresso = rnd.choice([15, 20, 25, 30, 35, 40])
        total = base + efeito[dia] - (450 if clima == "chuva" else 0) - 28 * (ingresso - 25) + rnd.gauss(0, 330)
        linhas.append([k, dia, clima, ingresso, max(180, int(total))])
    salvar(arquivo, ["jogo", "dia", "clima", "ingresso", "publico"], linhas)


# ------------------------------------------------------------ Capítulo 5
def monitoramento():
    """Medidas de treino de 150 jogadores de clubes parceiros e a nota de desempenho de cada um."""
    rnd = random.Random(20265)
    # o meio-campo corre mais e recebe notas menores: no total, a relação da distância com o desempenho some
    medias = {"defesa": (24, 65), "meio": (36, 51), "ataque": (28, 60)}
    linhas = []
    for k in range(150):
        setor = rnd.choices(list(medias), [5, 5, 3])[0]
        km, base = medias[setor]
        empenho, saude = rnd.gauss(0, 1), rnd.gauss(0, 1)
        distancia = km + 3.2 * (0.85 * empenho + 0.5 * rnd.gauss(0, 1))
        sono = 7.2 + 0.75 * (0.8 * saude + 0.6 * rnd.gauss(0, 1))
        dias = max(0, 22 - 15 * (0.7 * saude + 0.7 * rnd.gauss(0, 1)))
        carga = rnd.uniform(6, 20)
        nota = (base + 6.5 * empenho + 7 * saude - 0.33 * (carga - 13) ** 2 + 4 + rnd.gauss(0, 2.5))
        nota = max(15, min(98, nota))
        sprints = 60 + 14 * rnd.gauss(0, 1) + 0.15 * (nota - 60)
        seguidores = math.exp(0.055 * (nota - 55) + 1.6 + rnd.gauss(0, 0.6))
        linhas.append([601 + k, setor, round(sono, 1), round(distancia, 1), round(sprints), round(carga, 1), round(dias),
                       round(seguidores, 1), round(nota)])
    # um jogador famoso por outros motivos: muitos seguidores e nota baixa
    linhas[17][7], linhas[17][8] = 940.0, 41
    salvar("monitoramento.csv", ["codigo", "setor", "sono", "distancia", "sprints", "carga", "dias_parado", "seguidores",
                                 "desempenho"], linhas)


def lanchonete(arquivo, semente, tarde, noite):
    """Exercícios: as vendas da lanchonete do estádio em cada jogo."""
    rnd = random.Random(semente)
    linhas = []
    for k, periodo in enumerate(rnd.sample(["tarde"] * tarde + ["noite"] * noite, tarde + noite), 1):
        temperatura = rnd.gauss(29, 3.5) if periodo == "tarde" else rnd.gauss(19, 3)
        publico = rnd.gauss(2300, 450)
        lanches = 0.16 * publico + rnd.gauss(0, 38)
        sorvetes = max(0, 9 * (temperatura - 15) + rnd.gauss(0, 18))
        cafes = max(0, 10 * (36 - temperatura) + rnd.gauss(0, 20))
        espera = max(1, 4 + (lanches - 250) / 22 + rnd.gauss(0, 2.2))
        lucro = 3.1 * lanches + 1.6 * sorvetes + 2.0 * cafes + rnd.gauss(0, 60)
        linhas.append([k, periodo, round(temperatura, 1), int(publico), int(lanches), int(sorvetes), int(cafes),
                       round(espera, 1), int(lucro)])
    salvar(arquivo, ["jogo", "periodo", "temperatura", "publico", "lanches", "sorvetes", "cafes", "espera", "lucro"], linhas)


# ------------------------------------------------------------ Capítulo 6
CLUBES = ["Real Ladeira", "Canoas do Sul", "Vila Operária", "Esporte Colina", "Nacional do Lago", "Grêmio Praiano",
          "Barra Funda FC", "União da Serra"]


def goleiros():
    """O cadastro dos goleiros e as partidas de cada um, uma linha por goleiro e rodada."""
    rnd = random.Random(20266)
    lista = nomes(rnd, 32, {linha[1] for linha in ELENCO})
    # partidas, chutes no gol por partida, chance de defender e preço pedido (em milhares de reais)
    perfis = {0: (34, 7.6, 0.665, 420), 1: (30, 3.6, 0.795, 690), 2: (27, 4.4, 0.775, 260), 3: (1, 4.0, 1.0, 90),
              4: (3, 3.0, 0.90, 120), 5: (2, 0.0, 0.7, 60)}
    cadastro, partidas = [], []
    for k, nome in enumerate(lista):
        n, chutes, defesa, preco = perfis.get(k) or (
            rnd.randint(6, 34), rnd.uniform(3.2, 6.2), min(0.765, max(0.60, rnd.gauss(0.695, 0.03))), 0)
        if not preco:
            preco = max(80, round((60 + (defesa - 0.6) * 2600 + rnd.gauss(0, 70)) / 10) * 10)
        codigo = 701 + k
        cadastro.append([codigo, nome, rnd.randint(19, 36), preco * 1000])
        clube = rnd.choice(CLUBES)
        rodadas = sorted(rnd.sample(range(1, 39), n))
        troca = rodadas[n // 2] if n > 12 and rnd.random() < 0.3 else None
        for i, rodada in enumerate(rodadas):
            anotado = clube if i == 0 else ""
            if rodada == troca:
                clube = anotado = rnd.choice([c for c in CLUBES if c != clube])
            minutos = 90 if rnd.random() < 0.94 or n < 4 else rnd.randint(20, 80)
            media = chutes * minutos / 90
            total = 0 if chutes == 0 else max(1 if n < 4 else 0, min(14, round(rnd.gauss(media, 1.7))))
            defendidos = total if defesa == 1.0 else sum(rnd.random() < defesa for _ in range(total))
            partidas.append([codigo, rodada, anotado, minutos, total, defendidos])
    partidas.sort(key=lambda x: (x[0], x[1]))
    rnd.shuffle(cadastro)
    salvar("goleiros.csv", ["codigo", "nome", "idade", "pedida"], cadastro)
    salvar("partidas.csv", ["codigo", "rodada", "clube", "minutos", "chutes", "defesas"], partidas)


def loja(arquivo, semente, produtos):
    """Exercícios: as vendas da loja do clube, uma linha por produto e mês."""
    rnd = random.Random(semente)
    linhas = []
    for produto, (meses, por_dia, devolucao) in produtos.items():
        fornecedor = rnd.choice(["Malharia Sol", "Têxtil Norte"])
        for i, mes in enumerate(meses):
            anotado = fornecedor if i == 0 else ""
            if i == len(meses) // 2 and len(meses) > 5:
                fornecedor = anotado = "Têxtil Norte" if fornecedor == "Malharia Sol" else "Malharia Sol"
            dias = rnd.choice([30, 30, 30, 22, 12, 8]) if por_dia else 0
            unidades = max(0, round(rnd.gauss(por_dia * dias, 0.12 * por_dia * dias + 1))) if dias else 0
            taxa = devolucao * (2.2 if fornecedor == "Malharia Sol" else 0.8)
            linhas.append([produto, mes, dias, unidades, sum(rnd.random() < taxa for _ in range(unidades)), anotado])
    salvar(arquivo, ["produto", "mes", "dias", "unidades", "devolvidas", "fornecedor"], linhas)


# ------------------------------------------------------------ Capítulo 7
def avaliados():
    """Jogadores de um campeonato regional: velocidade (quase simétrica), salário (assimétrico) e dribles por setor."""
    rnd = random.Random(20277)
    lista = nomes(rnd, 180, {linha[1] for linha in ELENCO})
    dribles = {"defesa": 0.62, "meio": 1.15, "ataque": 1.95}
    linhas = []
    for k, nome in enumerate(lista):
        setor = "defesa" if k < 70 else "meio" if k < 130 else "ataque"
        media = dribles[setor]
        linhas.append([k, nome, setor, rnd.randint(18, 34), rnd.randint(92, 306) * 10,
                       round(min(35.2, max(28.9, rnd.gauss(32, 1.25))), 1),
                       round(min(media * 1.75, max(media * 0.3, rnd.gauss(media, media * 0.32))), 2),
                       round(min(19000, max(1500, rnd.lognormvariate(8.35, 0.55))) / 50) * 50])
    # os casos do capítulo: (linha, minutos, velocidade, dribles_90, salário); None mantém o sorteado
    for i, minutos, vel, dri, sal in [(12, 2410, 33.4, 1.96, 3900), (31, None, 8.9, None, None), (88, None, 62.4, None, None),
                                      (104, None, None, None, 420), (141, 2520, 34.1, 4.31, 27500), (152, 130, 32.2, 6.23, 2900),
                                      (165, 1980, 36.4, None, None)]:
        for coluna, valor in ((4, minutos), (5, vel), (6, dri), (7, sal)):
            if valor is not None:
                linhas[i][coluna] = valor
    rnd.shuffle(linhas)
    for i, linha in enumerate(linhas):
        linha[0] = 1001 + i
    salvar("avaliados.csv", ["codigo", "nome", "setor", "idade", "minutos", "velocidade", "dribles_90", "salario"], linhas)


def agua(arquivo, semente, ano, casos, eventos=()):
    """Exercícios: o consumo de água do centro de treinamento, uma linha por dia, por cinco meses."""
    import datetime
    rnd = random.Random(semente)
    perfis = {"folga": (3.1, 0.35), "treino": (14.5, 1.6), "jogo": (24.0, 2.2), "evento": (30.0, 3.0)}
    dia, linhas = datetime.date(ano, 2, 1), []
    for i in range(150):
        uso = "folga" if dia.weekday() == 0 else "jogo" if dia.weekday() == 6 and rnd.random() < 0.6 else "treino"
        if i in eventos:
            uso = "evento"
        media, dp = perfis[uso]
        consumo = round(min(media + 2.2 * dp, max(media - 2.2 * dp, rnd.gauss(media, dp))), 1)
        linhas.append([dia.isoformat(), uso, consumo, round(min(4000, max(60, rnd.lognormvariate(5.9, 0.75))))])
        dia += datetime.timedelta(days=1)
    for i, uso, consumo in casos:
        linhas[i][1:3] = [uso, consumo]
    salvar(arquivo, ["dia", "uso", "consumo", "gasto"], linhas)


def conferir():
    problemas = []
    for arquivo in sorted(PASTA.glob("*.csv")):
        with open(arquivo, encoding="utf-8") as f:
            for linha in csv.DictReader(f):
                if len((linha.get("nome") or "").strip()) > MAX_NOME + 1:
                    problemas.append(f"{arquivo.name}: {linha['nome']}")
    print("conferência:", "ok" if not problemas else problemas)


if __name__ == "__main__":
    elenco()
    vitrine()
    academia("academia.csv", 11, [("sub-15", 26, 4), ("sub-17", 18, 5), ("sub-20", 8, 8)])
    academia("academia-2.csv", 12, [("sub-15", 20, 5), ("sub-17", 21, 4), ("sub-20", 9, 5), ("sub-23", 1, 13)])
    observados()
    estoque("material.csv", 3, 28)
    estoque("material-2.csv", 4, 24, [("M490", "canelera", "M", "campo 1", 12, 1), ("M491", "apito", "", "campo 2", 6, 1)])
    propostas()
    amistosos("", 5, 12)
    amistosos("-2", 6, 11, repetir=True)
    finalizacoes()
    finalizadores()
    publico("publico.csv", 8, 57, 2300)
    publico("publico-2.csv", 9, 57, 3300)
    monitoramento()
    lanchonete("lanchonete.csv", 10, 26, 24)
    lanchonete("lanchonete-2.csv", 11, 37, 5)
    goleiros()
    ano = range(1, 13)
    loja("loja.csv", 13, {"camisa": (ano, 3.1, 0.05), "boné": (ano, 1.2, 0.03), "caneca": (range(3, 13), 1.6, 0.04),
                          "cachecol": (range(5, 9), 2.4, 0.02), "chaveiro": (range(11, 13), 0.25, 0.09)})
    loja("loja-2.csv", 14, {"camisa": (ano, 3.4, 0.05), "boné": (ano, 1.0, 0.03), "caneca": (ano, 1.3, 0.05),
                            "cachecol": (range(4, 10), 2.0, 0.02), "bandeira": (range(12, 13), 0, 0)})
    avaliados()
    agua("agua.csv", 15, 2025, [(40, "treino", 146.0), (71, "folga", 9.8), (72, "treino", 21.6)])
    agua("agua-2.csv", 16, 2026, [(23, "folga", 7.4), (90, "treino", 1.5)], eventos=(55, 118))
    conferir()
