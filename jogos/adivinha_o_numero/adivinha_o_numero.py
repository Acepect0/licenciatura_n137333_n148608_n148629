"""
jogos/adivinha_o_numero/adivinha_o_numero.py
Mini-jogo "Adivinha o Número" (RF10).
Interface comum da plataforma (RF9): get_name(), get_instructions(), play()
"""

import random   # biblioteca padrão: gera o número secreto ao acaso

# ---- Constantes (maiúsculas = valores fixos, aula 2) ----
MAX_TENTATIVAS = 10                                  # limite de tentativas por partida (condição de derrota)
DIFICULDADES = {                                     # dicionário: opção -> (nome, limite superior, multiplicador de pontos)
    1: ("Fácil", 10, 1),
    2: ("Médio", 50, 2),
    3: ("Difícil", 100, 3),
}


def get_name():
    """Nome do jogo, usado pela plataforma no catálogo (RF3)."""
    return "Adivinha o Número"


def get_instructions():
    return """
    ========================== INSTRUÇÃO DO ADIVINHA O NÚMERO ==========================

    OBJETIVO:
    Adivinhar o número escolhido pelo computador aleatóriamente.

    REGRAS:
    - Dependendo da dificuldade escolhida, o computador irá escolher um número denro do intervalo escolhido.
    - O jogador tenta adivinhar o número escolhido no menor número de tenativas possíveis.
    - A cada tentaiva, o computador dirá se o número é maior, menor ou igual ao escolhido.

    FORMA DE INTERAÇÃO:
    Utilizar o teclado para introduzir números dentro do intervalo escolhido.

    CONDIÇÃO DE VITÓRIA:
    Vence quem adivinhar o número secreto no menor número de tentativas possiveis

    CONDIÇÃO DE DERROTA:
    O jogador perde quando esgota as 10 tentativas dadas para adivinhar o número.

    PONTUAÇÃO:
    A pontuação depende do número de tentativas utilizadas, isto é, quanto menos tentativas utilizadas maior será a pontuação.
    Fórmula: (10 - tentativas usadas + 1) x multiplicador da dificuldade (Fácil x1, Médio x2, Difícil x3).
    Se perder, a pontuação é 0.
    """