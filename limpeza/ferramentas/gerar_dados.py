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
from datetime import date, datetime, timedelta
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent / "dados"

PRENOMES = ["Ana", "Bruno", "Carla", "Davi", "Elisa", "Felipe", "Gabriela", "Heitor", "Isadora", "João",
            "Kaique", "Larissa", "Miguel", "Nina", "Otávio", "Pietra", "Rafael", "Sofia", "Thiago", "Valentina",
            "Wesley", "Yasmin", "Arthur", "Beatriz", "Caio", "Laura", "Enzo", "Lívia", "Gustavo", "Manuela"]
SOBRENOMES = ["Souza", "Oliveira", "Santos", "Lima", "Ferreira", "Alves", "Pereira", "Costa", "Rodrigues",
              "Martins", "Gomes", "Ribeiro", "Carvalho", "Rocha", "Almeida", "Nunes", "Mendes", "Barbosa"]
# Limites de tamanho, para as tabelas do livro caberem na largura da página:
# bairros com até 9 caracteres e nomes de pessoas com até 15, contando os espaços.
MAX_BAIRRO = 9
MAX_NOME = 15
BAIRROS = ["Centro", "Vila Nova", "Baduy", "Platina", "São Bento", "Buritis"]
SOBRENOMES_CURTOS = ["Lima", "Costa", "Gomes", "Rocha", "Nunes", "Alves", "Souza", "Mendes"]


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
    # nomes longos trocam o sobrenome por um curto (sem consumir sorteios, para os
    # outros dados do arquivo continuarem iguais)
    for i, nome in enumerate(saida):
        if len(nome) > MAX_NOME:
            prenome = nome.split()[0]
            for k in range(len(SOBRENOMES_CURTOS)):
                novo = f"{prenome} {SOBRENOMES_CURTOS[(i + k) % len(SOBRENOMES_CURTOS)]}"
                if len(novo) <= MAX_NOME and novo not in vistos:
                    vistos.add(novo)
                    saida[i] = novo
                    break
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


def testes_fisicos():
    """Capítulo 3: avaliação física do elenco antes da rodada 9.
    Problemas: testes sem atleta (eram calibrações da plataforma de salto, com valores altos),
    salto e sprint ausentes (o atleta faltou ao teste) e dias de lesão vazios (vazio = sem lesão)."""
    rnd = random.Random(3)
    elenco = [("Paredão", "goleiro"), ("Jonas", "goleiro"), ("Bigode", "zagueiro"), ("Tião", "zagueiro"),
              ("Marcão", "zagueiro"), ("Dudu", "lateral"), ("Neném", "lateral"), ("Cris", "lateral"),
              ("Rato", "volante"), ("Pernambuco", "volante"), ("Zé Carlos", "volante"), ("Foguinho", "meia"),
              ("Lelê", "meia"), ("Juninho", "meia"), ("Pipoca", "meia"), ("Baixinho", "atacante"),
              ("Careca", "atacante"), ("Toninho", "atacante"), ("Fumaça", "atacante"), ("Bruninho", "atacante"),
              ("Galego", "zagueiro"), ("Tatu", "lateral"), ("Mineiro", "volante"), ("Gaúcho", "meia"),
              ("Sorriso", "atacante")]
    linhas = []
    teste = 1
    calibracoes = {6: 71, 15: 74, 27: 69}  # posições das linhas de calibração
    i = 0
    while i < len(elenco) or calibracoes:
        if teste in calibracoes:
            linhas.append([teste, "", "", calibracoes.pop(teste), "", ""])
            teste += 1
            continue
        nome, pos = elenco[i]
        salto = rnd.randint(36, 50) + (8 if pos == "goleiro" else 0)
        sprint = round(rnd.uniform(4.0, 4.6), 2)
        lesao = rnd.choice([3, 5, 7, 12]) if rnd.random() < 0.25 else ""
        if nome in ("Tião", "Pipoca", "Careca", "Gaúcho"):
            salto = ""
        if nome in ("Neném", "Sorriso"):
            sprint = ""
        linhas.append([teste, nome, pos, salto, sprint, lesao])
        teste += 1
        i += 1
    salvar("testes_fisicos.csv", ["teste", "atleta", "posicao", "salto_cm", "sprint_30m_s", "dias_lesao"], linhas)


def peneira():
    """Capítulo 3 (exercícios): notas dos avaliadores na peneira da base.
    Problemas: avaliação sem candidato, notas ausentes, inscrição que vira float por causa dos vazios."""
    def gerar(semente, n, sem_candidato, nomes_semente):
        rnd = random.Random(semente)
        candidatos = nomes(random.Random(nomes_semente), n)
        linhas = []
        for k in range(1, n + 1):
            inscricao = 100 + k
            nome = candidatos[k - 1]
            pos = rnd.choice(["goleiro", "zagueiro", "lateral", "meia", "atacante"])
            tecnica = round(rnd.uniform(5.0, 9.0), 1)
            fisica = round(rnd.uniform(5.0, 9.5), 1)
            if rnd.random() < 0.12:
                tecnica = ""
            if rnd.random() < 0.1:
                fisica = ""
            if k in sem_candidato:
                nome, inscricao, tecnica, fisica = "", "", round(rnd.uniform(1.0, 2.5), 1), round(rnd.uniform(1.0, 2.5), 1)
            linhas.append([inscricao, nome, pos, tecnica, fisica])
        return linhas
    colunas = ["inscricao", "candidato", "posicao", "nota_tecnica", "nota_fisica"]
    salvar("peneira.csv", colunas, gerar(31, 36, {9, 22}, 32))
    salvar("peneira-2.csv", colunas, gerar(33, 30, {3, 17, 28}, 34))


def publico():
    """Capítulo 4: público dos jogos em casa (Copa de 2025 e jogos em casa de 2026 até a rodada 9).
    Problemas: catraca eletrônica quebrada em três jogos (público vazio, um deles no primeiro jogo)
    e preço do ingresso anotado só quando muda (vazio = igual ao anterior)."""
    adversarios = {1: "Sabiá E.C.", 3: "Jatobá A.C.", 5: "Real Pequi", 7: "União Buriti", 9: "Ipê Roxo E.C.",
                   11: "Carcará F.C.", 13: "Lobeira E.C.", 15: "Vereda F.C.", 17: "Atlético Serra Azul"}
    p2025 = [None, 640, 655, 700, 690, None, 720, 745, 760]
    p2026 = [480, 455, None, 520, 560]
    linhas = []
    for k, rodada in enumerate(range(1, 18, 2)):
        linhas.append([2025, rodada, adversarios[rodada], 10 if k == 0 else "", "" if p2025[k] is None else p2025[k]])
    for k, rodada in enumerate(range(1, 10, 2)):
        linhas.append([2026, rodada, adversarios[rodada], 15 if k == 0 else "", "" if p2026[k] is None else p2026[k]])
    salvar("publico.csv", ["temporada", "rodada", "adversario", "preco_ingresso", "publico"], linhas)


def kombi():
    """Capítulo 4 (exercícios): diário de bordo da Kombi do clube, em ordem de viagem.
    Problemas: leituras do hodômetro faltando (no começo, no meio e no fim) e litros vazios
    (vazio = não abasteceu)."""
    def gerar(semente, inicio, n, faltam, destinos):
        rnd = random.Random(semente)
        km = inicio
        linhas = []
        for k in range(n):
            km += rnd.randint(35, 160)
            litros = rnd.choice([30, 35, 40]) if rnd.random() < 0.35 else ""
            leitura = "" if k in faltam else km
            linhas.append([k + 1, rnd.choice(destinos), leitura, litros])
        return linhas
    colunas = ["viagem", "destino", "hodometro_km", "litros"]
    salvar("kombi.csv", colunas, gerar(41, 152300, 16, {0, 5, 6, 15},
           ["Serra Azul", "Buriti", "Lobeira", "Vereda", "Pequi", "treino"]))
    salvar("kombi-2.csv", colunas, gerar(42, 158900, 14, {3, 9, 12, 13},
           ["Carcará", "Jatobá", "Sabiá", "Ipê Roxo", "treino"]))


def inscricoes_peneira():
    """Capítulo 5: inscrições para a peneira, em ordem de chegada.
    Problemas: 3 linhas exportadas duas vezes (cópias exatas), 6 pessoas que se inscreveram de novo
    (outra inscrição, outro horário, às vezes outro telefone ou posição), 2 reinscrições escondidas
    por maiúsculas e espaços, e um par de homônimos (mesmo nome, nascimentos diferentes),
    que não é duplicata."""
    rnd = random.Random(5)
    pessoas = []
    for nome in nomes(random.Random(51), 41):
        nasc = date(rnd.choice([2010, 2011, 2012]), 1, 1) + timedelta(days=rnd.randrange(365))
        pos = rnd.choice(["goleiro", "zagueiro", "lateral", "meia", "atacante"])
        tel = f"(34) 9{rnd.randint(8000, 9999)}-{rnd.randint(1000, 9999)}"
        pessoas.append([nome, nasc.isoformat(), pos, tel])
    pessoas[29][0] = pessoas[11][0]  # homônimos: mesmo nome, outro nascimento
    while pessoas[29][1] == pessoas[11][1]:
        pessoas[29][1] = date(2011, 6, 1).isoformat()
    eventos = [list(p) for p in pessoas]
    # reinscrições: a mesma pessoa, mais tarde
    for k in (3, 8, 15, 22, 27, 33):
        p = list(pessoas[k])
        if k in (8, 27):
            p[3] = f"(34) 9{rnd.randint(8000, 9999)}-{rnd.randint(1000, 9999)}"
        if k == 15:
            p[2] = "meia"
        eventos.append(p)
    # reinscrições escondidas: nome com outra grafia
    for k, transforma in ((5, lambda n: n.lower()), (19, lambda n: " " + n.upper() + " ")):
        p = list(pessoas[k])
        p[0] = transforma(p[0])
        eventos.append(p)
    # mistura as reinscrições no meio das inscrições, depois da original
    ordem = eventos[:41]
    for e in eventos[41:]:
        original = next(i for i, x in enumerate(ordem) if x[1] == e[1] and x[0].strip().lower() == e[0].strip().lower())
        pos = rnd.randint(original + 2, len(ordem))
        ordem.insert(pos, e)
    inicio = datetime(2026, 4, 1, 8, 0)
    linhas = []
    for i, e in enumerate(ordem, start=1):
        quando = inicio + timedelta(minutes=37 * i + rnd.randint(0, 20))
        linhas.append([i, quando.strftime("%Y-%m-%d %H:%M")] + e)
    for k in (7, 20, 34):  # exportadas duas vezes: cópia exata logo depois
        linhas.insert(linhas.index(next(l for l in linhas if l[0] == k)) + 1, list(next(l for l in linhas if l[0] == k)))
    salvar("inscricoes_peneira.csv", ["inscricao", "data_hora", "nome", "nascimento", "posicao", "telefone"], linhas)


def pedidos_loja():
    """Capítulo 5 (exercícios): pedidos da loja virtual do clube.
    Problemas: pedidos exportados duas vezes (cópias exatas) e pedidos que aparecem de novo
    com o status atualizado (vale a linha mais recente de cada pedido)."""
    def gerar(semente, n, copias, atualizados, primeiro):
        rnd = random.Random(semente)
        produtos = ["camisa 1", "camisa 2", "boné", "caneca", "chaveiro", "agasalho"]
        clientes = nomes(random.Random(semente + 100), n)
        linhas = []
        for k in range(n):
            linhas.append([primeiro + k, clientes[k], rnd.choice(produtos),
                           rnd.choice(["P", "M", "G", "GG", "único"]), rnd.choice([1, 1, 1, 2]), "recebido"])
        for k in atualizados:
            novo = list(linhas[k])
            novo[5] = rnd.choice(["enviado", "entregue", "cancelado"])
            linhas.insert(rnd.randint(k + 2, len(linhas)), novo)
        for k in copias:
            linhas.insert(k + 1, list(linhas[k]))
        return linhas
    colunas = ["pedido", "cliente", "produto", "tamanho", "quantidade", "status"]
    salvar("pedidos_loja.csv", colunas, gerar(52, 30, (4, 17), (2, 9, 13, 21), 501))
    salvar("pedidos_loja-2.csv", colunas, gerar(53, 26, (1, 10, 20), (5, 6, 18), 801))


def reais(v, espacos=False, sem_espaco=False):
    """Formata um valor em reais no formato brasileiro: R$ 2.500,00."""
    inteiro, centavos = f"{v:.2f}".split(".")
    inteiro = f"{int(inteiro):,}".replace(",", ".")
    texto = ("R$" if sem_espaco else "R$ ") + f"{inteiro},{centavos}"
    return f" {texto}  " if espacos else texto


def milhar(n):
    return f"{n:,}".replace(",", ".")


def patrocinios():
    """Capítulo 6: pagamentos mensais dos dois patrocinadores, de janeiro a agosto.
    Problemas: valores em reais como texto ("R$ 2.500,00"), espaços e cifrão colado, "-" para mês
    sem pagamento, desconto em porcentagem ("10%") e alcance com ponto de milhar ("1.315"),
    que o pandas lê como 1,315."""
    rnd = random.Random(6)
    linhas = []
    for mes in range(1, 9):
        # Mercado Pequi: contrato de 2.500, sem desconto
        pago = 2500.0
        if mes == 3:
            pago_txt = "-"
        elif mes in (6, 7):
            pago_txt = reais(1250.0, espacos=(mes == 6), sem_espaco=(mes == 7))
        else:
            pago_txt = reais(pago, sem_espaco=(mes == 4))
        alcance = rnd.choice([980, 1315, 1450, 2040, 1720, 1180])
        linhas.append([mes, "Mercado Pequi", reais(2500.0), "0%", pago_txt, milhar(alcance)])
        # Auto Peças Zé: contrato de 1.200, com 10% de desconto
        pago_txt = "-" if mes == 5 else reais(1080.0, espacos=(mes == 2))
        alcance = rnd.choice([640, 715, 860, 990])
        linhas.append([mes, "Auto Peças Zé", reais(1200.0), "10%", pago_txt, milhar(alcance)])
    salvar("patrocinios.csv", ["mes", "patrocinador", "valor_contrato", "desconto", "valor_pago", "alcance"], linhas)


def loja():
    """Capítulo 6 (exercícios): catálogo da loja do clube.
    Problemas: preço em reais como texto, peso com unidade ("1,5 kg"), estoque com ponto de
    milhar ("1.020", que o pandas lê como 1,02) e desconto em porcentagem."""
    def gerar(semente, itens, variante):
        rnd = random.Random(semente)
        linhas = []
        for produto, preco, peso in itens:
            estoque = rnd.choice([40, 85, 120, 260, 1020, 1350, 2400])
            desconto = rnd.choice(["0%", "10%", "15%", "20%"])
            if variante and rnd.random() < 0.3:
                desconto = "-"
            preco_txt = reais(preco, sem_espaco=variante and rnd.random() < 0.5)
            peso_txt = f"{peso:.2f}".rstrip("0").rstrip(".").replace(".", ",") + " kg"
            linhas.append([produto, preco_txt, peso_txt, milhar(estoque), desconto])
        return linhas
    itens = [("camisa 1", 189.9, 0.25), ("camisa 2", 179.9, 0.25), ("agasalho", 249.0, 0.8),
             ("boné", 59.9, 0.15), ("caneca", 39.9, 0.35), ("chaveiro", 15.0, 0.05),
             ("bola oficial", 129.9, 0.45), ("mochila", 149.0, 1.1), ("bandeira", 89.9, 0.6),
             ("cachecol", 69.9, 0.2)]
    itens2 = [("camisa retrô", 199.9, 0.3), ("short", 99.9, 0.2), ("meião", 39.9, 0.1),
              ("squeeze", 34.9, 0.25), ("toalha", 79.9, 0.5), ("almofada", 59.9, 0.4),
              ("chinelo", 49.9, 0.3), ("pôster", 25.0, 0.1)]
    colunas = ["produto", "preco", "peso", "estoque", "desconto"]
    salvar("loja.csv", colunas, gerar(61, itens, False))
    salvar("loja-2.csv", colunas, gerar(62, itens2, True))


def data_em(d, formato):
    """Escreve uma data (date ou datetime) num dos formatos encontrados nas planilhas do clube."""
    hora = f" {d:%H:%M}" if isinstance(d, datetime) else ""
    if formato == "iso":
        return f"{d:%Y-%m-%d}" + hora
    if formato == "barra":
        return f"{d:%d/%m/%Y}" + hora
    if formato == "hifen":
        return f"{d:%d-%m-%Y}" + hora
    if formato == "ponto":
        return f"{d.day}.{d.month}.{d.year}" + hora
    raise ValueError(formato)


def viagens_kombi():
    """Capítulo 7: saída e chegada da Kombi nos jogos fora de casa (2025 e 2026).
    Problemas: datas e horas em quatro formatos (ISO, barra, hífen e ponto), muitas com o dia
    menor ou igual a 12 (ambíguas), e a próxima viagem ainda "a definir"."""
    rnd = random.Random(7)
    duracao = {"Carcará": 95, "Lobeira": 70, "Vereda": 120, "Atlético Serra Azul": 150,
               "Pequi": 135, "Sabiá": 85, "Jatobá": 110, "Buriti": 60, "Ipê Roxo": 100}
    viagens = [
        (date(2025, 3, 9), "Buriti"), (date(2025, 4, 6), "Pequi"), (date(2025, 5, 4), "Sabiá"),
        (date(2025, 6, 1), "Vereda"), (date(2025, 7, 6), "Pequi"), (date(2025, 8, 3), "Lobeira"),
        (date(2025, 9, 7), "Carcará"), (date(2025, 10, 5), "Pequi"), (date(2026, 3, 15), "Carcará"),
        (date(2026, 4, 12), "Lobeira"), (date(2026, 5, 10), "Vereda"), (date(2026, 6, 7), "Atlético Serra Azul"),
        (date(2026, 7, 5), "Sabiá"), (date(2026, 8, 9), "Jatobá"),
    ]
    formatos = ["barra", "iso", "hifen", "ponto"]
    linhas = []
    for k, (dia, destino) in enumerate(viagens, start=1):
        saida = datetime(dia.year, dia.month, dia.day, rnd.choice([10, 11, 12]), rnd.choice([0, 15, 30]))
        atraso = rnd.choice([-10, 0, 5, 15, 25]) if destino == "Pequi" else rnd.choice([-5, 0, 10])
        chegada = saida + timedelta(minutes=duracao[destino] + atraso)
        f = formatos[k % 4]
        linhas.append([k, destino, data_em(saida, f), data_em(chegada, f)])
    linhas.append([len(viagens) + 1, "Pequi", "a definir", "a definir"])
    salvar("viagens_kombi.csv", ["viagem", "destino", "saida", "chegada"], linhas)


def mensalidades():
    """Capítulo 7 (exercícios): vencimentos e pagamentos das mensalidades da escolinha.
    Problemas: vencimentos em quatro formatos, "a combinar" para quem negocia a data, e
    pagamentos vazios (ainda não pagou)."""
    def gerar(semente, arquivo, nomes_semente, n):
        rnd = random.Random(semente)
        formatos = ["barra", "iso", "hifen", "ponto"]
        linhas = []
        for k, nome in enumerate(nomes(random.Random(nomes_semente), n), start=1):
            venc = date(2026, rnd.choice([3, 4]), rnd.choice([5, 10, 15]))
            if rnd.random() < 0.1:
                venc_txt = "a combinar"
                pago = ""
            else:
                venc_txt = data_em(venc, rnd.choice(formatos))
                r = rnd.random()
                pago = "" if r < 0.2 else data_em(venc + timedelta(days=rnd.choice([-3, -1, 0, 2, 9, 16])), "iso")
            linhas.append([k, nome, venc_txt, pago])
        salvar(arquivo, ["matricula", "nome", "vencimento", "pagamento"], linhas)
    gerar(71, "mensalidades.csv", 72, 30)
    gerar(73, "mensalidades-2.csv", 74, 26)


# Os atletas da base que treinam com o time profissional (Capítulos 10 e 12) são do time
# masculino: os prenomes femininos são trocados depois do sorteio, sem consumir sorteios.
MASCULINOS = {"Ana": "André", "Carla": "Ciro", "Elisa": "Elias", "Gabriela": "Gabriel",
              "Isadora": "Igor", "Larissa": "Lucas", "Nina": "Noel", "Pietra": "Pedro",
              "Sofia": "Samuel", "Valentina": "Vitor", "Yasmin": "Yuri", "Beatriz": "Bento",
              "Laura": "Leandro", "Lívia": "Luan", "Manuela": "Mauro"}


def masculino(texto):
    """Troca o prenome feminino pelo masculino, mantendo os espaços sobrando."""
    for fem, masc in MASCULINOS.items():
        texto = texto.replace(fem + " ", masc + " ", 1) if texto.strip().startswith(fem + " ") else texto
    return texto


def sujar_espacos(rnd, texto, limite=None):
    """Põe espaços sobrando nas pontas e entre as palavras, sem passar do limite de tamanho."""
    for _ in range(10):
        t = texto
        if rnd.random() < 0.5:
            t = t.replace(" ", "  ", 1)
        t = " " * rnd.choice([0, 1, 2]) + t + " " * rnd.choice([0, 1, 2])
        if limite is None or len(t) <= limite:
            return t
    return texto


def torcida():
    """Capítulo 8: cadastro da torcida para o aviso da rodada 14.
    Problemas: nomes com espaços sobrando e capitalização variada, e-mails com maiúsculas e
    espaços (e alguns sem @), telefones em vários formatos (com +55, com espaços, com o 9 separado)
    e pessoas cadastradas duas vezes que só aparecem depois de padronizar o e-mail."""
    rnd = random.Random(8)
    pessoas = nomes(random.Random(81), 34)
    linhas = []
    for k, nome in enumerate(pessoas, start=1):
        login = nome.lower().replace(" ", ".").translate(str.maketrans("áâãéêíóôõúç", "aaaeeiooouc"))
        email = f"{login}@{rnd.choice(['gmail.com', 'hotmail.com', 'yahoo.com.br'])}"
        numero = f"9{rnd.randint(8000, 9999)}{rnd.randint(1000, 9999)}"
        ddd = rnd.choice(["34", "34", "34", "64"])
        linhas.append([k, nome, email, ddd, numero])
    saida = []
    for k, nome, email, ddd, numero in linhas:
        r = rnd.random()
        if r < 0.2:
            nome_txt = sujar_espacos(rnd, nome, MAX_NOME)
        elif r < 0.3:
            nome_txt = nome.upper()
        elif r < 0.35:
            nome_txt = nome.lower()
        else:
            nome_txt = nome
        r = rnd.random()
        email_txt = email.upper() if r < 0.15 else (f" {email} " if r < 0.3 else email)
        if k in (9, 27):
            email_txt = email.replace("@", "")
        formato = rnd.choice(["parenteses", "digitos", "espacos", "mais55"])
        if formato == "parenteses":
            tel = f"({ddd}) {numero[:5]}-{numero[5:]}"
        elif formato == "digitos":
            tel = ddd + numero
        elif formato == "espacos":
            tel = f"{ddd} {numero[0]} {numero[1:5]} {numero[5:]}"
        else:
            tel = f"+55 {ddd} {numero[:5]}-{numero[5:]}"
        if k == 14:
            tel = f"({ddd}) {numero[1:5]}-{numero[5:]}"  # número antigo, sem o 9
        saida.append([k, nome_txt, email_txt, tel])
    # cadastrados duas vezes, com outra grafia do e-mail e do nome
    for k in (5, 12, 21, 30):
        _, nome, email, ddd, numero = linhas[k - 1]
        saida.append([len(saida) + 1, nome.upper() if k % 2 else sujar_espacos(rnd, nome, MAX_NOME),
                      email.upper() if k % 2 else f"  {email}", ddd + numero])
    salvar("torcida.csv", ["cadastro", "nome", "email", "telefone"], saida)


def patrocinadores():
    """Capítulo 8 (exercícios): empresas que já patrocinaram o clube, de várias planilhas.
    Problemas: razão social com espaços e capitalização variada, CNPJ com e sem pontuação, e um
    CNPJ digitado com um algarismo a menos."""
    def gerar(semente, empresas, errado):
        rnd = random.Random(semente)
        linhas, k = [], 1
        for nome, cnpj in empresas:
            for _ in range(rnd.choice([1, 2, 2, 3])):
                r = rnd.random()
                nome_txt = nome if r < 0.3 else (nome.lower() if r < 0.5 else (nome.title() if r < 0.7 else sujar_espacos(rnd, nome)))
                digitos = cnpj
                cnpj_txt = (f"{digitos[:2]}.{digitos[2:5]}.{digitos[5:8]}/{digitos[8:12]}-{digitos[12:]}"
                            if rnd.random() < 0.6 else digitos)
                linhas.append([k, nome_txt, cnpj_txt, rnd.choice([2023, 2024, 2025, 2026])])
                k += 1
        linhas[errado][2] = linhas[errado][2].replace("0", "", 1)
        return linhas
    empresas = [("MERCADO PEQUI LTDA", "12345678000190"), ("AUTO PECAS ZE ME", "23456789000101"),
                ("PADARIA SERENA LTDA", "34567890000112"), ("FARMACIA VIDA ME", "45678901000123"),
                ("OTICA FOCO LTDA", "56789012000134"), ("POSTO BURITI LTDA", "67890123000145")]
    empresas2 = [("ACADEMIA FORCA ME", "78901234000156"), ("LOJA DO ESPORTE LTDA", "89012345000167"),
                 ("CONSTRUTORA VALE LTDA", "90123456000178"), ("SORVETERIA POLO ME", "11223344000189")]
    colunas = ["registro", "empresa", "cnpj", "ano"]
    salvar("patrocinadores.csv", colunas, gerar(82, empresas, 4))
    salvar("patrocinadores-2.csv", colunas, gerar(83, empresas2, 2))


def turmas_escolinha():
    """Capítulo 9: matrículas do segundo semestre, juntadas das planilhas dos três professores.
    Problemas: a turma escrita de muitos jeitos ("sub-11", "Sub 11", "SUB11", "sub-11 (manhã)"),
    a cidade com abreviação e sem acento, e o turno com abreviação."""
    rnd = random.Random(9)
    turma_var = {
        "9": ["sub-9", "Sub 9", "sub9", "SUB-9"],
        "11": ["sub-11", "Sub 11", "sub11", "SUB-11", "Sub-11 ", "sub 11"],
        "13": ["sub-13", "Sub 13", "sub13", "SUB 13"],
    }
    cidade_var = {"Vila Serena": ["Vila Serena", "V. Serena", "vila serena", "VILA SERENA", "Vila  Serena"],
                  "Ituiutaba": ["Ituiutaba", "Ituiutaba-MG", "ituiutaba"],
                  "Capinópolis": ["Capinópolis", "Capinopolis", "CAPINÓPOLIS"]}
    turno_var = {"manhã": ["manhã", "Manhã", "manha", "M"], "tarde": ["tarde", "Tarde", "T"]}
    linhas = []
    for k, nome in enumerate(nomes(random.Random(91), 52), start=1):
        idade = rnd.choices(["9", "11", "13"], weights=[5, 8, 4])[0]
        cidade = rnd.choices(list(cidade_var), weights=[8, 3, 1])[0]
        turno = rnd.choice(list(turno_var))
        turma_txt = rnd.choice(turma_var[idade])
        if k in (7, 33):
            turma_txt = f"sub-{idade} ({turno})"
        linhas.append([k, nome, turma_txt, rnd.choice(cidade_var[cidade]), rnd.choice(turno_var[turno])])
    salvar("turmas_escolinha.csv", ["matricula", "aluno", "turma", "cidade", "turno"], linhas)


def estoque_cantina():
    """Capítulo 9 (exercícios): entradas de mercadoria no estoque da cantina.
    Problemas: produtos e fornecedores escritos de muitos jeitos (abreviações, acentos, pontos,
    maiúsculas) e o tamanho da embalagem misturado ao nome do produto. O segundo arquivo tem
    uma grafia de fornecedor que não aparece no primeiro."""
    produtos = {
        "Refrigerante lata 350 ml": ["Refrigerante lata 350ml", "REFRI LATA 350 ML", "refrigerante lata 350 ml", "Refri lata 350ml"],
        "Água mineral 500 ml": ["Água mineral 500ml", "agua mineral 500 ml", "ÁGUA MINERAL 500ML"],
        "Suco caixinha 200 ml": ["Suco caixinha 200ml", "suco cx 200 ml", "SUCO CAIXINHA 200ML"],
        "Pipoca saco": ["Pipoca saco", "PIPOCA SACO", "pipoca  saco"],
    }
    fornecedores = {
        "Distribuidora Pequi": ["Distribuidora Pequi", "Dist. Pequi", "DISTRIBUIDORA PEQUI", "distribuidora  pequi"],
        "Atacadão Serena": ["Atacadão Serena", "Atacadao Serena", "ATACADÃO SERENA", "Atac. Serena"],
        "Sítio Boa Vista": ["Sítio Boa Vista", "Sitio Boa Vista", "SÍTIO BOA VISTA"],
    }
    de_quem = {"Refrigerante lata 350 ml": "Distribuidora Pequi", "Água mineral 500 ml": "Atacadão Serena",
               "Suco caixinha 200 ml": "Atacadão Serena", "Pipoca saco": "Sítio Boa Vista"}

    def gerar(semente, n, extra):
        rnd = random.Random(semente)
        linhas = []
        for k in range(1, n + 1):
            produto = rnd.choice(list(produtos))
            fornecedor = de_quem[produto]
            forn_txt = rnd.choice(fornecedores[fornecedor])
            if extra and k in (6, 15):
                forn_txt = "Dist Pequi Ltda"
                produto = "Refrigerante lata 350 ml"
            linhas.append([k, rnd.choice(produtos[produto]), forn_txt, rnd.choice([12, 24, 48, 60])])
        return linhas
    colunas = ["entrada", "produto", "fornecedor", "quantidade"]
    salvar("estoque_cantina.csv", colunas, gerar(92, 30, False))
    salvar("estoque_cantina-2.csv", colunas, gerar(93, 24, True))


def testes_fisicos_2():
    """Capítulo 10: avaliação da base sub-20 para subir ao profissional.
    Problemas: idade fora da faixa (3, 160), sprint impossível (1,2 s; 0 s), salto digitado sem a
    vírgula (412 no lugar de 41,2), minutos no mês acima do possível pelos jogos disputados e
    minutos negativos."""
    rnd = random.Random(10)
    linhas = []
    for k, nome in enumerate(nomes(random.Random(101), 26), start=1):
        nome = masculino(nome)
        idade = rnd.randint(16, 20)
        sprint = round(rnd.uniform(4.0, 4.7), 2)
        salto = round(rnd.uniform(36, 52), 1)
        jogos = rnd.randint(2, 5)
        minutos = rnd.randint(0, jogos * 90)
        if k == 4:
            idade = 3
        if k == 18:
            idade = 160
        if k == 9:
            sprint = 1.2
        if k == 22:
            sprint = 0.0
        if k == 13:
            salto = 412.0
        if k in (6, 20):
            minutos = jogos * 90 + rnd.choice([12, 27])
        if k == 25:
            minutos = -45
        if k == 9:  # o atleta do sprint impossível parece o melhor da base
            salto, minutos, idade = 50.5, 300, 18
        linhas.append([k, nome, idade, sprint, salto, jogos, minutos])
    salvar("testes_fisicos_2.csv", ["teste", "atleta", "idade", "sprint_30m_s", "salto_cm", "jogos_mes", "minutos_mes"], linhas)


def vendas_cantina():
    """Capítulo 10 (exercícios): vendas da cantina, com quantidade, preço unitário e total.
    Problemas: quantidade negativa ou zero, preço zero, preço sem a vírgula (700 no lugar de 7,00)
    e total que não bate com quantidade vezes preço."""
    precos = {"pastel": 7.0, "refrigerante": 5.0, "água": 3.0, "pipoca": 4.5, "espetinho": 9.0, "café": 2.5}

    def gerar(semente, n, neg, zero_preco, sem_virgula, total_errado):
        rnd = random.Random(semente)
        linhas = []
        for k in range(1, n + 1):
            produto = rnd.choice(list(precos))
            qtd = rnd.choices([1, 2, 3], weights=[6, 3, 1])[0]
            preco = precos[produto]
            total = round(qtd * preco, 2)
            if k in neg:
                qtd = rnd.choice([-1, -2, 0])
                total = round(qtd * preco, 2)
            if k in zero_preco:
                preco, total = 0.0, 0.0
            if k in sem_virgula:
                preco = preco * 100
                total = round(qtd * preco, 2)
            if k in total_errado:
                total = round(total + rnd.choice([1.0, 2.5, 10.0]), 2)
            linhas.append([k, produto, qtd, preco, total])
        return linhas
    colunas = ["venda", "produto", "quantidade", "preco_unit", "total"]
    salvar("vendas_cantina.csv", colunas, gerar(102, 40, {5, 23}, {11}, {17, 30}, {8, 26, 35}))
    salvar("vendas_cantina-2.csv", colunas, gerar(103, 34, {2, 14, 29}, {20}, {9}, {12, 31}))


def planilha_federacao_base():
    """Capítulo 11: planilha da federação para inscrever a base no Estadual.
    Problemas: nomes de colunas com espaços, acentos e símbolos; uma coluna "Unnamed: 0" (índice salvo
    no arquivo); uma coluna constante (Clube); uma quase vazia (Observação); uma calculada (Idade)
    e uma cópia de outra (o nome repetido, que o pandas lê como "Nome Completo.1")."""
    import pandas as pd
    rnd = random.Random(11)
    ref = date(2026, 9, 1)
    linhas = []
    for k, nome in enumerate(nomes(random.Random(111), 22), start=1):
        categoria = rnd.choice(["sub-17", "sub-20"])
        ano = rnd.choice([2009, 2010]) if categoria == "sub-17" else rnd.choice([2006, 2007, 2008])
        nasc = date(ano, 1, 1) + timedelta(days=rnd.randrange(365))
        idade = ref.year - nasc.year - ((ref.month, ref.day) < (nasc.month, nasc.day))
        obs = {5: "falta foto", 16: "conferir RG"}.get(k, "")
        linhas.append([2600 + k, nome, nasc.isoformat(), categoria, idade, "Tamanduá F.C.", obs, nome])
    df = pd.DataFrame(linhas, columns=["Inscrição Nº", "Nome Completo", "Data de Nascimento", "Categoria ",
                                       "Idade", "Clube", "Observação", "Nome Completo"])
    PASTA.mkdir(exist_ok=True)
    df.to_csv(PASTA / "planilha_federacao_base.csv")  # sem index=False, de propósito
    print(f"planilha_federacao_base.csv: {len(df)} linhas")


def planilha_patrocinio():
    """Capítulo 11 (exercícios): contratos de patrocínio exportados de duas planilhas diferentes.
    Problemas: os mesmos do exemplo do capítulo, com as colunas em outra ordem no segundo arquivo."""
    import pandas as pd
    def gerar(semente, empresas, arquivo, ordem):
        rnd = random.Random(semente)
        linhas = []
        for nome, cnpj in empresas:
            inicio = date(rnd.choice([2025, 2026]), rnd.choice([1, 3, 7]), 1)
            meses = rnd.choice([6, 12, 24])
            fim_mes = inicio.month - 1 + meses
            fim = date(inicio.year + fim_mes // 12, fim_mes % 12 + 1, 1)
            linhas.append({"Empresa ": nome, "CNPJ": cnpj, "Valor Mensal (R$)": rnd.choice([800, 1200, 2500]),
                           "Início Contrato": inicio.isoformat(), "Fim Contrato": fim.isoformat(),
                           "Duração (meses)": meses, "Clube": "Tamanduá F.C.", "Obs.": ""})
        df = pd.DataFrame(linhas)[ordem]
        df.to_csv(PASTA / arquivo)
        print(f"{arquivo}: {len(df)} linhas")
    empresas = [("MERCADO PEQUI LTDA", "12345678000190"), ("AUTO PECAS ZE ME", "23456789000101"),
                ("PADARIA SERENA LTDA", "34567890000112"), ("FARMACIA VIDA ME", "45678901000123"),
                ("OTICA FOCO LTDA", "56789012000134"), ("POSTO BURITI LTDA", "67890123000145")]
    empresas2 = [("ACADEMIA FORCA ME", "78901234000156"), ("LOJA DO ESPORTE LTDA", "89012345000167"),
                 ("CONSTRUTORA VALE LTDA", "90123456000178"), ("SORVETERIA POLO ME", "11223344000189")]
    ordem1 = ["Empresa ", "CNPJ", "Valor Mensal (R$)", "Início Contrato", "Fim Contrato", "Duração (meses)", "Clube", "Obs."]
    ordem2 = ["Clube", "CNPJ", "Empresa ", "Início Contrato", "Duração (meses)", "Fim Contrato", "Obs.", "Valor Mensal (R$)"]
    gerar(112, empresas, "planilha_patrocinio.csv", ordem1)
    gerar(113, empresas2, "planilha_patrocinio-2.csv", ordem2)


def nota_texto(v):
    return f"{v:.1f}".replace(".", ",").replace(",0", "")


def promovidos():
    """Capítulo 12: avaliações dos jovens da base nos treinos com o profissional, antes da final.
    Todos os problemas do livro juntos: colunas com nomes ruins e um índice salvo, uma coluna
    constante, atletas com espaços sobrando, linhas sem atleta, datas em quatro formatos (a do último
    treino, 2026-10-01, também no formato aaaa-mm-dd), posições escritas de vários jeitos, notas com
    vírgula, "-" para quem faltou e uma nota sem a vírgula (75), minutos acima do máximo,
    cópias exatas e notas corrigidas depois (vale a última linha de cada atleta e treino)."""
    import pandas as pd
    treinos = [date(2026, 9, 10), date(2026, 9, 17), date(2026, 9, 24), date(2026, 10, 1)]
    atletas = [("Gabriela Costa", "meia"), ("Pietra Pereira", "lateral"), ("Gabriela Lima", "atacante"),
               ("Kaique Almeida", "atacante"), ("Davi Lima", "zagueiro"), ("Rafael Nunes", "meia"),
               ("Lívia Rocha", "lateral")]
    pos_var = {"meia": ["meia", "Meia", "MEIA ", "Meio-campo"], "lateral": ["lateral", "Lateral", "Lat."],
               "atacante": ["atacante", "Atacante", "Atac.", "ATACANTE"], "zagueiro": ["zagueiro", "Zagueiro", "Zag."]}
    ultimo = {"Gabriela Costa": (8.5, 90), "Pietra Pereira": (7.0, 90), "Gabriela Lima": (8.0, 75),
              "Kaique Almeida": (8.2, 100), "Davi Lima": ("75", 90), "Rafael Nunes": (7.5, 90),
              "Lívia Rocha": (7.8, 45)}

    def gerar(semente, atletas, ultimo, treinos, formato_ultimo, copias, corrigir, sem_atleta, faltas):
        rnd = random.Random(semente)
        formatos = ["barra", "hifen", "ponto", "iso"]
        linhas = []
        for t, dia in enumerate(treinos):
            for nome, pos in atletas:
                if t == len(treinos) - 1:
                    nota, minutos = ultimo[nome]
                    fmt = formato_ultimo.get(nome, "barra")
                else:
                    nota, minutos = round(rnd.uniform(5.5, 8.5), 1), rnd.choice([45, 60, 75, 90])
                    fmt = rnd.choice(formatos)
                nota_txt = nota if isinstance(nota, str) else nota_texto(nota)
                if (nome, t) in faltas:
                    nota_txt, minutos = "-", 0
                atleta_txt = sujar_espacos(rnd, nome, MAX_NOME) if rnd.random() < 0.3 else nome
                linhas.append([atleta_txt, data_em(dia, fmt), rnd.choice(pos_var[pos]), nota_txt, minutos, "Comissão técnica", ""])
        for nome, t, nova in corrigir:  # nota corrigida pelo avaliador: linha nova, mais tarde no arquivo
            dia = treinos[t]
            pos = dict(atletas)[nome]
            minutos = ultimo[nome][1] if t == len(treinos) - 1 else 90
            linhas.append([nome, data_em(dia, "barra"), pos, nota_texto(nova), minutos, "Comissão técnica", ""])
        for k in sem_atleta:
            linhas.insert(k, ["", data_em(treinos[1], "barra"), "goleiro", "6", 90, "Comissão técnica", ""])
        for k in copias:
            linhas.insert(k + 1, list(linhas[k]))
        return pd.DataFrame(linhas, columns=[" Atleta ", "Data do Treino", "Posição", "Nota (0 a 10)",
                                             "Minutos", "Avaliador", "Obs."])
    df = gerar(12, atletas, ultimo, treinos,
               {"Gabriela Lima": "iso", "Kaique Almeida": "iso", "Gabriela Costa": "hifen"},
               copias=(4, 19), corrigir=[("Rafael Nunes", 3, 6.5)], sem_atleta=(9, 16),
               faltas={("Lívia Rocha", 1), ("Davi Lima", 0)})
    df[" Atleta "] = df[" Atleta "].map(masculino)
    df.to_csv(PASTA / "promovidos.csv")
    print(f"promovidos.csv: {len(df)} linhas")
    # segundo arquivo: a avaliação de agosto, com outros atletas e os problemas em outras linhas
    treinos2 = [date(2026, 8, 6), date(2026, 8, 13), date(2026, 8, 20), date(2026, 8, 27)]
    atletas2 = [("Heitor Gomes", "zagueiro"), ("Sofia Lima", "meia"), ("Caio Rocha", "atacante"),
                ("Nina Costa", "lateral"), ("Enzo Alves", "meia")]
    ultimo2 = {"Heitor Gomes": (7.1, 90), "Sofia Lima": ("81", 90), "Caio Rocha": (8.4, 110),
               "Nina Costa": (7.9, 90), "Enzo Alves": (6.8, 30)}
    df2 = gerar(13, atletas2, ultimo2, treinos2, {"Nina Costa": "iso", "Caio Rocha": "ponto"},
                copias=(2, 11), corrigir=[("Heitor Gomes", 3, 8.0)], sem_atleta=(6,),
                faltas={("Sofia Lima", 2)})
    df2[" Atleta "] = df2[" Atleta "].map(masculino)
    df2.to_csv(PASTA / "promovidos-2.csv")
    print(f"promovidos-2.csv: {len(df2)} linhas")


def scout_ipe():
    """Capítulo 12 (exercícios): scout do Ipê Roxo nos últimos quatro jogos, anotado por dois olheiros.
    Problemas: índice salvo, coluna constante, jogador com espaços, linhas sem jogador, datas em
    quatro formatos, posições abreviadas, gols maiores do que finalizações, minutos acima de 90
    e cópias exatas."""
    import pandas as pd
    pos_var = {"atacante": ["atacante", "Atac.", "ATACANTE"], "meia": ["meia", "Meia", "Meio-campo"],
               "lateral": ["lateral", "Lat."], "zagueiro": ["zagueiro", "Zag."]}

    def gerar(semente, jogadores, jogos, impossiveis, acima, copias, sem_jogador):
        rnd = random.Random(semente)
        formatos = ["barra", "hifen", "ponto", "iso"]
        linhas = []
        for g, dia in enumerate(jogos):
            for nome, pos in jogadores:
                fin = rnd.randint(0, 5)
                gols = rnd.randint(0, min(fin, 2))
                minutos = rnd.choice([60, 75, 90])
                if (nome, g) in impossiveis:
                    gols = fin + rnd.choice([2, 3])
                if (nome, g) in acima:
                    minutos = rnd.choice([97, 105])
                nome_txt = sujar_espacos(rnd, nome, MAX_NOME) if rnd.random() < 0.3 else nome
                linhas.append([nome_txt, data_em(dia, rnd.choice(formatos)), rnd.choice(pos_var[pos]),
                               gols, fin, minutos, "olheiros"])
        for k in sem_jogador:
            linhas.insert(k, ["", data_em(jogos[0], "barra"), "", 0, 0, 0, "olheiros"])
        for k in copias:
            linhas.insert(k + 1, list(linhas[k]))
        return pd.DataFrame(linhas, columns=["Jogador ", "Data do Jogo", "Posição", "Gols", "Finalizações",
                                             "Minutos", "Fonte"])
    jogadores = [("Bruno Lima", "atacante"), ("Thiago Rocha", "atacante"), ("Caio Mendes", "meia"),
                 ("Enzo Gomes", "meia"), ("Davi Nunes", "lateral"), ("Miguel Costa", "zagueiro")]
    jogos = [date(2026, 9, 6), date(2026, 9, 13), date(2026, 9, 20), date(2026, 9, 27)]
    gerar(121, jogadores, jogos, {("Caio Mendes", 3), ("Davi Nunes", 1)}, {("Bruno Lima", 3), ("Enzo Gomes", 0)},
          (3, 15), (8,)).to_csv(PASTA / "scout_ipe.csv")
    jogadores2 = [("Rafael Souza", "atacante"), ("Heitor Lima", "meia"), ("Arthur Costa", "meia"),
                  ("Felipe Rocha", "lateral"), ("Gustavo Alves", "zagueiro")]
    jogos2 = [date(2026, 8, 2), date(2026, 8, 9), date(2026, 8, 16), date(2026, 8, 23)]
    gerar(122, jogadores2, jogos2, {("Heitor Lima", 2)}, {("Rafael Souza", 1), ("Arthur Costa", 3)},
          (5,), (3, 12)).to_csv(PASTA / "scout_ipe-2.csv")
    print("scout_ipe.csv e scout_ipe-2.csv")


def conferir():
    """Confere os limites de tamanho de nomes e bairros em todos os arquivos de dados."""
    problemas = []
    for arquivo in sorted(PASTA.glob("*.csv")):
        with open(arquivo, encoding="utf-8") as f:
            for linha in csv.DictReader(f):
                for coluna, limite in (("bairro", MAX_BAIRRO), ("nome", MAX_NOME), ("atleta", MAX_NOME), ("candidato", MAX_NOME), ("cliente", MAX_NOME), ("aluno", MAX_NOME), ("Nome Completo", MAX_NOME), (" Atleta ", MAX_NOME), ("Jogador ", MAX_NOME)):
                    valor = linha.get(coluna)
                    if valor and len(valor) > limite:
                        problemas.append(f"{arquivo.name}: {coluna} {valor!r} ({len(valor)})")
    for p in problemas:
        print("LONGO:", p)
    print("conferência:", "ok" if not problemas else f"{len(problemas)} problemas")


if __name__ == "__main__":
    resultados()
    escolinha()
    cantina()
    testes_fisicos()
    peneira()
    publico()
    kombi()
    inscricoes_peneira()
    pedidos_loja()
    patrocinios()
    loja()
    viagens_kombi()
    mensalidades()
    torcida()
    patrocinadores()
    turmas_escolinha()
    estoque_cantina()
    testes_fisicos_2()
    vendas_cantina()
    planilha_federacao_base()
    planilha_patrocinio()
    promovidos()
    scout_ipe()
    conferir()
