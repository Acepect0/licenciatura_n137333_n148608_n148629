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

    # ---- Partida completa ----
    def jogar(self):
        """Ciclo de tentativas até acertar ou esgotar o limite."""
        print(f"\nO computador escolheu um número entre 1 e {self.__limite}. Tens {MAX_TENTATIVAS} tentativas.")
        while not self.__acertou and self.__tentativas < MAX_TENTATIVAS:   # continua enquanto não acertou e tem tentativas
            valor = self.ler_tentativa()
            self.verificar(valor)

        if not self.__acertou:                                   # saiu do ciclo por esgotar tentativas
            print(f"Esgotaste as tentativas. O número era {self.__numero_secreto}.")

    # ---- Pontuação ----
    def calcular_pontuacao(self):
        """Mais pontos quanto menos tentativas; 0 se perdeu (RF6/RF10)."""
        if not self.__acertou:
            return 0
        return (MAX_TENTATIVAS - self.__tentativas + 1) * self.__multiplicador


    # ---- Funções auxiliares do módulo ----
def escolher_dificuldade():
    """Mostra as dificuldades e devolve (limite, multiplicador) da escolhida."""
    print("\nDificuldade:")
    for opcao in DIFICULDADES:                                   # percorre as chaves 1, 2, 3
        nome, limite, _ = DIFICULDADES[opcao]                    # desempacota o tuplo (o _ ignora o multiplicador)
        print(f"  {opcao} - {nome} (1 a {limite})")

    while True:                                                  # repete até a escolha ser válida
        try:
            escolha = int(input("Escolha a dificuldade: "))
        except ValueError:
            print("Introduza um número.")
            continue
        if escolha in DIFICULDADES:                              # só aceita 1, 2 ou 3
            _, limite, multiplicador = DIFICULDADES[escolha]
            return limite, multiplicador
        print("Opção inválida.")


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
    Corre uma ou mais partidas e devolve a pontuação da última.
    """
    print("\n=== ADIVINHA O NÚMERO ===")
    pontuacao = 0                                                # valor devolvido no fim
    continuar = True                                             # controla o ciclo de partidas

    while continuar:                                             # uma volta = uma partida
        limite, multiplicador = escolher_dificuldade()          # 1. dificuldade
        partida = AdivinhaONumero(limite, multiplicador)         # 2. partida nova (número secreto novo)
        partida.jogar()                                          # 3. ciclo de tentativas
        pontuacao = partida.calcular_pontuacao()                 # 4. pontuação desta partida

        print(f"\n{partida}")                                    # resumo via __str__
        print(f"Pontuação: {pontuacao}")

        continuar = perguntar_repetir()                          # 5. jogar outra vez ou sair?

    print("A voltar ao menu...")
    return pontuacao                                            # a plataforma regista isto no histórico


# ---- Teste isolado do módulo ----
if __name__ == "__main__":
    print(get_instructions())
    play()