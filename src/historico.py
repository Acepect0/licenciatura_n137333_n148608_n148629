"""
historico.py
Classe Partida e funções para guardar, ler e filtrar data/partidas.csv (RF6, RF7, RF8).
"""

import csv
import os

from func_util import CORES_RESULTADO, NORMAL, avisar, colorir, ler_data

CABECALHO = ["id", "jogo", "data", "jogador", "pontuacao", "resultado", "detalhes"]


class Partida:
    """Registo de uma partida. Não tem setters: uma partida jogada não se altera."""

    def __init__(self, id_partida, jogo, data, jogador, pontuacao, resultado, detalhes):
        self.__id = int(id_partida)
        self.__jogo = jogo
        self.__data = data
        self.__jogador = jogador
        self.__pontuacao = int(pontuacao)
        self.__resultado = resultado
        self.__detalhes = detalhes

    # ---- Getters ----
    def get_id(self):
        return self.__id

    def get_jogo(self):
        return self.__jogo

    def get_data(self):
        return self.__data

    def get_jogador(self):
        return self.__jogador

    def get_pontuacao(self):
        return self.__pontuacao

    def get_resultado(self):
        return self.__resultado

    def get_detalhes(self):
        return self.__detalhes

    def __str__(self):
        return (f"{self.__data} | {self.__jogo} | {self.__jogador} | "
                f"{self.__pontuacao} pontos | {self.__resultado}")


# ---- Ficheiro CSV ----
def carregar_partidas(caminho):
    """Lê o CSV e devolve a lista de partidas. Cria o ficheiro se não existir."""
    partidas = []
    invalidas = 0
    if not os.path.isfile(caminho) or os.path.getsize(caminho) == 0:
        with open(caminho, "w", encoding="utf-8", newline="") as ficheiro:
            csv.writer(ficheiro).writerow(CABECALHO)
        return partidas

    with open(caminho, "r", encoding="utf-8-sig", errors="replace", newline="") as ficheiro:
        for linha in csv.DictReader(ficheiro):
            try:
                ler_data(linha["data"])                 # dá erro se a data for inválida
                partida = Partida(linha["id"], linha["jogo"], linha["data"], linha["jogador"],
                                  linha["pontuacao"], linha["resultado"], linha["detalhes"])
                if partida.get_pontuacao() < 0:
                    raise ValueError
                partidas.append(partida)
            except (ValueError, KeyError, TypeError):
                invalidas = invalidas + 1
    if invalidas > 0:
        avisar(f"{invalidas} linha(s) inválida(s) ignorada(s) em partidas.csv.")
    return partidas


def guardar_partida(caminho, partida):
    """Acrescenta uma partida ao fim do ficheiro ("a" não apaga as anteriores)."""
    try:
        with open(caminho, "a", encoding="utf-8", newline="") as ficheiro:
            csv.writer(ficheiro).writerow([partida.get_id(), partida.get_jogo(), partida.get_data(),
                                           partida.get_jogador(), partida.get_pontuacao(),
                                           partida.get_resultado(), partida.get_detalhes()])
        return True    
    except OSError:
        avisar("Não foi possível guardar a partida em partidas.csv.")
        return False


def proximo_id(partidas):
    """Devolve o maior id existente mais um."""
    maior = 0
    for partida in partidas:
        if partida.get_id() > maior:
            maior = partida.get_id()
    return maior + 1


# ---- Filtros e ordenação ----
def filtrar_jogador(partidas, nome):
    filtradas = []
    for partida in partidas:
        if partida.get_jogador().lower() == nome.lower():
            filtradas.append(partida)
    return filtradas


def filtrar_jogo(partidas, jogo):
    filtradas = []
    for partida in partidas:
        if partida.get_jogo().lower() == jogo.lower():
            filtradas.append(partida)
    return filtradas


def obter_data(partida):
    """Usada para ordenar. O id desempata partidas no mesmo segundo."""
    return ler_data(partida.get_data()), partida.get_id()


def ordenar_partidas(partidas):
    """Da mais recente para a mais antiga."""
    return sorted(partidas, key=obter_data, reverse=True)


def mostrar_partidas(partidas):
    if len(partidas) == 0:
        print("Não existem partidas para apresentar.")
        return
    for partida in ordenar_partidas(partidas):
        cor = CORES_RESULTADO.get(partida.get_resultado(), NORMAL)
        print(colorir(partida, cor))

def guardar_partidas(caminho, partidas):
    """Guarda todas as partidas, substituindo o histórico anterior"""
    temporario = caminho + ".tmp"

    try:
        with open(temporario, "w", encoding="utf-8", newline="") as ficheiro:
            escritor = csv.writer(ficheiro)
            escritor.writerow(CABECALHO)

            for partida in partidas:
                escritor.writerow([
                    partida.get_id(),
                    partida.get_jogo(),
                    partida.get_data(),
                    partida.get_jogador(),
                    partida.get_pontuacao(),
                    partida.get_resultado(),
                    partida.get_detalhes()
                ])

        os.replace(temporario, caminho)
        return True

    except OSError:
        avisar("Não foi possível atualizar o histórico de partidas.")
        return False