"""
catalogo.py
Lê data/jogos.json e liga cada jogo ao seu módulo Python (RF3, RF9).

Todos os jogos têm as mesmas três funções:
    get_name(), get_instructions() e play()
Para juntar um jogo: criar a pasta dele, acrescentar uma linha em MODULOS
e uma entrada no jogos.json.
"""

import json
import os

from func_util import avisar
from jogos.adivinha_o_numero import adivinha_o_numero
from jogos.jogo_da_forca import jogo_da_forca
from jogos.pedra_papel_tesoura import pedra_papel_tesoura
from jogos.wordle import wordle

MODULOS = {
    "adivinha_o_numero": adivinha_o_numero,
    "pedra_papel_tesoura": pedra_papel_tesoura,
    "jogo_da_forca": jogo_da_forca,
    "wordle": wordle,
}
CAMPOS = ["id", "nome", "descricao", "modulo"]


def jogo_valido(jogo):
    """Um jogo só é aceite se tiver todos os campos e o módulo existir."""
    if not isinstance(jogo, dict):
        return False
    for campo in CAMPOS:
        if not isinstance(jogo.get(campo), str):
            return False
    return jogo["modulo"] in MODULOS


def carregar_jogos(caminho):
    """Devolve a lista de jogos disponíveis (vazia se houver problemas no ficheiro)."""
    if not os.path.isfile(caminho):
        avisar("falta o ficheiro jogos.json. Não há jogos disponíveis.")
        return []
    try:
        with open(caminho, "r", encoding="utf-8") as ficheiro:
            dados = json.load(ficheiro)
    except ValueError:
        avisar("o ficheiro jogos.json está mal escrito. Não há jogos disponíveis.")
        return []

    jogos = []
    if isinstance(dados, list):
        for jogo in dados:
            if jogo_valido(jogo):
                jogos.append(jogo)
            else:
                avisar("jogo inválido ignorado em jogos.json.")
    return jogos
