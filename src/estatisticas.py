"""
estatisticas.py
Contas feitas a partir da lista de partidas: resumo de um jogador e rankings.
"""


def resumo(partidas):
    """Devolve um dicionário com os totais das partidas recebidas."""

    # Contadores, todos a começar em 0
    total = 0
    vitorias = 0
    melhor = 0

    # Percorre as partidas uma a uma e atualiza os contadores
    for partida in partidas:
        total += partida.get_pontuacao()

        # Só as vitórias contam aqui; derrotas e desistências ficam de fora
        if partida.get_resultado() == "Vitória":
            vitorias += 1

        # Se esta pontuação for maior do que a melhor até agora, substitui-a
        if partida.get_pontuacao() > melhor:
            melhor = partida.get_pontuacao()

    # Média de pontos por partida, arredondada a 1 casa decimal
    media = 0
    if len(partidas) > 0:                    # evita dividir por zero
        media = round(total / len(partidas), 1)

    # Os nomes das chaves são os textos que aparecem no ecrã das estatísticas
    return {"Partidas": len(partidas), "Vitórias": vitorias, "Pontos": total,
            "Melhor pontuação": melhor, "Média": media}


def obter_pontos(linha):
    """Usada para ordenar o ranking pela segunda coluna."""
    return linha[1]


def ranking(partidas):
    """Soma os pontos por jogador. Devolve uma matriz [nome, pontos] ordenada."""

    # Dicionário que liga cada jogador à soma dos seus pontos
    somas = {}
    for partida in partidas:
        nome = partida.get_jogador()

        # Na primeira partida de um jogador, cria a entrada dele a 0
        if nome not in somas:
            somas[nome] = 0
        somas[nome] += partida.get_pontuacao()

    # Passa o dicionário para uma lista de listas, porque esta pode ser ordenada
    linhas = []
    for nome in somas:
        linhas.append([nome, somas[nome]])

    # Ordena pelos pontos. O reverse=True põe a maior pontuação em primeiro
    linhas.sort(key=obter_pontos, reverse=True)
    return linhas