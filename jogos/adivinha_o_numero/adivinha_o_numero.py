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

class AdivinhaONumero:
    """Representa uma partida: número secreto, intervalo, tentativas e resultado."""

    def __init__(self, limite, multiplicador):
        self.__limite = limite                                   # maior número possível (intervalo 1..limite)
        self.__multiplicador = multiplicador                     # fator de pontos da dificuldade
        self.__numero_secreto = random.randint(1, limite)        # número a descobrir (novo em cada partida)
        self.__tentativas = 0                                    # contador de tentativas válidas
        self.__acertou = False                                   # passa a True quando descobre o número

# ---- Getters (métodos de acesso pedidos na secção 4 do enunciado) ----
    def get_tentativas(self):
        return self.__tentativas

    def get_acertou(self):
        return self.__acertou

    def __str__(self):
        """Resumo da partida (usado no ecrã final)."""
        return f"Número secreto: {self.__numero_secreto} | Tentativas: {self.__tentativas}/{MAX_TENTATIVAS}"

    # ---- Entrada do jogador ----
    def ler_tentativa(self):
        """Pede um número e só devolve quando for inteiro E estiver no intervalo."""
        while True:                                              # repete até o input ser válido
            try:
                valor = int(input(f"Tentativa {self.__tentativas + 1}/{MAX_TENTATIVAS} (1 a {self.__limite}): "))
            except ValueError:                                   # letras ou vazio -> não rebenta (aula 5)
                print("Tem de introduzir um número inteiro.")
                continue                                         # volta a pedir

            if valor < 1 or valor > self.__limite:               # fora do intervalo -> rejeita (RF10)
                print(f"O número tem de estar entre 1 e {self.__limite}.")
                continue

            return valor

     # ---- Lógica de uma tentativa ----
    def verificar(self, valor):
        """Compara com o número secreto, dá a pista e conta a tentativa."""
        self.__tentativas += 1                                   # só conta tentativas válidas
        if valor < self.__numero_secreto:
            print("O número secreto é MAIOR.")
        elif valor > self.__numero_secreto:
            print("O número secreto é MENOR.")
        else:
            print("Acertou!")
            self.__acertou = True                                # marca a vitória