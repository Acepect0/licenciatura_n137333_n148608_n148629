"""
jogador.py
Classe Jogador e funções para guardar e ler data/jogadores.csv.
"""

import csv
import os

from func_util import agora, avisar, ler_data

CABECALHO = ["nome_utilizador", "nome_apresentado", "data_criacao", "ultima_utilizacao"]

class Jogador:
    """Um jogador registado na plataforma."""

    def __init__(self, nome_utilizador, nome_apresentado, data_criacao, ultima_utilizacao):
        self.__nome_utilizador = nome_utilizador
        self.__nome_apresentado = nome_apresentado
        self.__data_criacao = data_criacao
        self.__ultima_utilizacao = ultima_utilizacao

    # ---- Getters ----
    def get_nome_utilizador(self):
        return self.__nome_utilizador

    def get_nome_apresentado(self):
        return self.__nome_apresentado

    def get_data_criacao(self):
        return self.__data_criacao

    def get_ultima_utilizacao(self):
        return self.__ultima_utilizacao

    # ---- Setters ----
    # O nome de utilizador não tem setter: é ele que liga o jogador às partidas.
    def set_nome_apresentado(self, nome):
        """Muda o nome mostrado. Um nome vazio é ignorado."""
        if nome.strip() != "":
            self.__nome_apresentado = nome.strip()

    def atualizar_utilizacao(self):
        self.__ultima_utilizacao = agora()

    def __str__(self):
        return f"{self.__nome_apresentado} ({self.__nome_utilizador})"


def procurar_jogador(jogadores, nome):
    """Devolve o jogador com este nome de utilizador, ou None."""
    for jogador in jogadores:
        if jogador.get_nome_utilizador().lower() == nome.lower():
            return jogador
    return None


def validar_nome(jogadores, nome):
    """Devolve uma mensagem de erro, ou "" se o nome puder ser usado."""
    if len(nome) < 3 or len(nome) > 20:
        return "O nome tem de ter entre 3 e 20 caracteres."
    if procurar_jogador(jogadores, nome) is not None:
        return "Já existe um jogador com esse nome. Escolha outro."
    return ""


def guardar_jogadores(caminho, jogadores):
    """Escreve todos os jogadores no ficheiro CSV."""
    try:
        with open(caminho, "w", encoding="utf-8", newline="") as ficheiro:
            escritor = csv.writer(ficheiro)
            escritor.writerow(CABECALHO)
            for jogador in jogadores:
                escritor.writerow([jogador.get_nome_utilizador(), jogador.get_nome_apresentado(),
                                   jogador.get_data_criacao(), jogador.get_ultima_utilizacao()])
    except OSError:   # por exemplo, ficheiro aberto no Excel
        avisar("Não foi possível guardar o ficheiro jogadores.csv.")


def carregar_jogadores(caminho):
    """Lê o CSV e devolve a lista de jogadores. Cria o ficheiro se não existir."""
    jogadores = []
    invalidas = 0
    if not os.path.isfile(caminho):
        guardar_jogadores(caminho, jogadores)
        return jogadores

    with open(caminho, "r", encoding="utf-8-sig", errors="replace", newline="") as ficheiro:
        for linha in csv.DictReader(ficheiro):
            try:
                nome = linha["nome_utilizador"]
                ler_data(linha["data_criacao"])         # dá erro se a data for inválida
                ler_data(linha["ultima_utilizacao"])
                if validar_nome(jogadores, nome) != "":
                    raise ValueError
                jogadores.append(Jogador(nome, linha["nome_apresentado"],
                                         linha["data_criacao"], linha["ultima_utilizacao"]))
            except (ValueError, KeyError, TypeError):   # valor inválido ou coluna em falta
                invalidas = invalidas + 1
    if invalidas > 0:
        avisar(f"{invalidas} linha(s) inválida(s) ignorada(s) em jogadores.csv.")
    return jogadores
