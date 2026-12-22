"""
jogos/adivinha_o_numero/adivinha_o_numero.py
Mini-jogo "Adivinha o Número" (RF10).
Interface comum da plataforma (RF9): get_name(), get_instructions(), play()
"""

import random   # biblioteca padrão: gera o número secreto ao acaso

from func_util import ler_inteiro, titulo
from func_util import novo_ecra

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
    def ler_tentativa(self, numeros_tentados):
        """Pede um número válido ou permite desistir com 0."""
        return ler_inteiro(f"Tentativa {self.__tentativas + 1}/{MAX_TENTATIVAS} (1 a {self.__limite}, 0 para sair): ",0,self.__limite,numeros_tentados)
    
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

    # ---- Partida completa ----
    def jogar(self):
        """Ciclo de tentativas até acertar, perder ou desistir."""
        numeros_tentados = set()

        print(f"\nO computador escolheu um número entre 1 e {self.__limite}. Tens {MAX_TENTATIVAS} tentativas.")

        while not self.__acertou and self.__tentativas < MAX_TENTATIVAS:
            if self.__tentativas > 0:
                print()

            valor = self.ler_tentativa(numeros_tentados)

            if valor == 0:
                if self.__tentativas == 0:
                    return "cancelada"
                return "desistencia"

            numeros_tentados.add(valor)
            self.verificar(valor)

        if not self.__acertou:
            print(f"Esgotaste as tentativas. O número era {self.__numero_secreto}.")

        return "terminada"

    # ---- Pontuação ----
    def calcular_pontuacao(self):
        """Mais pontos quanto menos tentativas; 0 se perdeu (RF6/RF10)."""
        if not self.__acertou:
            return 0
        return (MAX_TENTATIVAS - self.__tentativas + 1) * self.__multiplicador


    # ---- Funções auxiliares do módulo ----
def escolher_dificuldade():
    """Mostra as dificuldades e devolve (limite, multiplicador) da escolhida"""
    print("Dificuldade:")

    for opcao in DIFICULDADES:
        nome, limite, _ = DIFICULDADES[opcao]
        print(f"{opcao} - {nome} (1 a {limite})")

    print("0 - Voltar atrás")

    print()
    escolha = ler_inteiro("Escolha a dificuldade: ", 0, 3)

    if escolha == 0:
        return None

    _, limite, multiplicador = DIFICULDADES[escolha]
    return limite, multiplicador


def perguntar_repetir():
    """Pergunta se quer jogar outra vez. Devolve True (s) ou False (n), validado."""
    while True:                                                  # repete até responder s ou n
        resposta = input("\nJogar outra vez? (s/n): ").strip().lower()
        if resposta == "s":
            return True
        elif resposta == "n":
            return False
        print("Responda apenas com s ou n.")


def play():
    """
    Ponto de entrada chamado pela plataforma (RF5).
    Joga UMA partida e devolve (pontuacao, resultado, detalhes).
    É o main.py que pergunta se o jogador quer jogar outra vez.
    """
    novo_ecra("ADIVINHA O NÚMERO")
    escolha = escolher_dificuldade()
    if escolha is None:
        return None
    limite, multiplicador = escolha
    partida = AdivinhaONumero(limite, multiplicador)         # 2. partida nova (número secreto novo)
    novo_ecra("ADIVINHA O NÚMERO")
    estado = partida.jogar()

    if estado == "cancelada":
        return None

    if estado == "desistencia":
        pontuacao = 0
        resultado = "Desistência"
    else:
        pontuacao = partida.calcular_pontuacao()

        if partida.get_acertou():
            resultado = "Vitória"
        else:
            resultado = "Derrota"

    print(f"\n{partida}")

    return pontuacao, resultado, str(partida)

# ---- Teste isolado do módulo ----
if __name__ == "__main__":
    print(get_instructions())
    play()