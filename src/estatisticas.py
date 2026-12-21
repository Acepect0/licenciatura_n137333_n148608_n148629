"""
estatisticas.py
Contas feitas a partir da lista de partidas: resumo de um jogador e rankings.
"""


def resumo(partidas):
    """Devolve um dicionário com os totais das partidas recebidas."""
    total = 0
    vitorias = 0
    melhor = 0
    for partida in partidas:
        total += partida.get_pontuacao()
        if partida.get_resultado() == "Vitória":
            vitorias += 1
        if partida.get_pontuacao() > melhor:
            melhor = partida.get_pontuacao()

    media = 0
    if len(partidas) > 0:                    # evita dividir por zero
        media = round(total / len(partidas), 1)

    return {"Partidas": len(partidas), "Vitórias": vitorias, "Pontos": total,
            "Melhor pontuação": melhor, "Média": media}


def obter_pontos(linha):
    """Usada para ordenar o ranking pela segunda coluna."""
    return linha[1]


def ranking(partidas):
    """Soma os pontos por jogador. Devolve uma matriz [nome, pontos] ordenada."""
    somas = {}
    for partida in partidas:
        nome = partida.get_jogador()
        if nome not in somas:
            somas[nome] = 0
        somas[nome] += partida.get_pontuacao()

    linhas = []
    for nome in somas:
        linhas.append([nome, somas[nome]])
    linhas.sort(key=obter_pontos, reverse=True)
    return linhas