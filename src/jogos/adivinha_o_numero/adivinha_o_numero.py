"""
jogos/adivinha_o_numero/adivinha_o_numero.py
Mini-jogo "Adivinha o Número" (RF10).
Interface comum da plataforma (RF9): get_name(), get_instructions(), play()
"""

import random 

# Funções partilhadas por todos os jogos
from func_util import ler_inteiro, novo_ecra

# ---- Constantes (maiúsculas = valores fixos) ----
MAX_TENTATIVAS = 10                                  # limite de tentativas por partida (condição de derrota)
DIFICULDADES = {                                     # dicionário: opção -> (nome, limite superior, multiplicador de pontos)
    1: ("Fácil", 10, 1),
    2: ("Médio", 50, 2),
    3: ("Difícil", 100, 3),
}


def get_name():
    """Nome do jogo, usado pela plataforma no catálogo (RF3)."""
    return "Adivinha o Número"


# Instruções do jogo, mostradas no menu "Ver instruções"
def get_instructions():
    return """
    OBJETIVO:
    Adivinhar o número escolhido aleatoriamente pelo computador.

    REGRAS:
    - Dependendo da dificuldade escolhida, o computador seleciona um número dentro do intervalo definido.
    - O jogador tenta descobrir o número secreto no menor número de tentativas possível.
    - Após cada tentativa válida, o computador indica se o número secreto é maior ou menor do que o número introduzido.

    FORMA DE INTERAÇÃO:
    Utilizar o teclado para introduzir números dentro do intervalo escolhido e pressionar ENTER.

    CONDIÇÃO DE VITÓRIA:
    O jogador vence se descobrir o número secreto em até 10 tentativas.

    CONDIÇÃO DE DERROTA:
    O jogador perde quando esgota as 10 tentativas sem descobrir o número.

    PONTUAÇÃO:
    Quanto menos tentativas forem utilizadas, maior será a pontuação.
    Fórmula: (10 - tentativas usadas + 1) x multiplicador da dificuldade (Fácil x1, Médio x2, Difícil x3).
    Se perder, a pontuação é 0.
    """

class AdivinhaONumero:
    """Representa uma partida: número secreto, intervalo, tentativas e resultado."""

    # Os dois underscores (__) tornam os atributos privados: só a própria classe os usa diretamente
    def __init__(self, limite, multiplicador):
        self.__limite = limite                                   # maior número possível (intervalo 1..limite)
        self.__multiplicador = multiplicador                     # fator de pontos da dificuldade
        self.__numero_secreto = random.randint(1, limite)        # número a descobrir (novo em cada partida)
        self.__tentativas = 0                                    # contador de tentativas válidas
        self.__acertou = False                                   # passa a True quando descobre o número

# ---- Getters ----
    # Número de tentativas já usadas
    def get_tentativas(self):
        return self.__tentativas

    # True se o jogador descobriu o número
    def get_acertou(self):
        return self.__acertou

    def __str__(self):
        """Resumo da partida (usado no ecrã final)."""
        return f"Número secreto: {self.__numero_secreto} | Tentativas: {self.__tentativas}/{MAX_TENTATIVAS}"

    # ---- Entrada do jogador ----
    def ler_tentativa(self, numeros_tentados):
        """Pede um número válido ou SAIR"""

        # ler_inteiro trata das validações: intervalo, números repetidos e SAIR (que devolve 0)
        return ler_inteiro(f"Tentativa {self.__tentativas + 1}/{MAX_TENTATIVAS} (1 a {self.__limite}, SAIR para desistir): ",1, self.__limite, numeros_tentados, permitir_sair=True)
    
    # ---- Lógica de uma tentativa ----
    def verificar(self, valor):
        """Compara com o número secreto, dá a pista e conta a tentativa."""
        self.__tentativas += 1                                   # só conta tentativas válidas

        # Dá a pista, comparando o número do jogador com o secreto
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

        # Guarda os números já usados. Um set não tem repetidos e é rápido a procurar
        numeros_tentados = set()

        print(f"\nO computador escolheu um número entre 1 e {self.__limite}. Tens {MAX_TENTATIVAS} tentativas.")

        # Repete enquanto não acertar e ainda houver tentativas
        while not self.__acertou and self.__tentativas < MAX_TENTATIVAS:
            # Linha em branco para separar as tentativas (a primeira não precisa)
            if self.__tentativas > 0:
                print()

            valor = self.ler_tentativa(numeros_tentados)

            # O 0 significa que o jogador escreveu SAIR
            # Sem tentativas feitas, a partida é cancelada; caso contrário, é uma desistência
            if valor == 0:
                if self.__tentativas == 0:
                    return "cancelada"
                return "desistencia"

            # Regista o número, para não ser repetido, e compara-o com o secreto
            numeros_tentados.add(valor)
            self.verificar(valor)

        # Se saiu do ciclo sem acertar, esgotou as tentativas
        if not self.__acertou:
            print(f"Esgotaste as tentativas. O número era {self.__numero_secreto}.")

        return "terminada"

    # ---- Pontuação ----
    def calcular_pontuacao(self):
        """Mais pontos quanto menos tentativas; 0 se perdeu (RF6/RF10)."""

        # Quem perde fica com 0 pontos
        if not self.__acertou:
            return 0

        # O + 1 garante pontos a quem acerta na última tentativa
        return (MAX_TENTATIVAS - self.__tentativas + 1) * self.__multiplicador


    # ---- Funções auxiliares do módulo ----
def escolher_dificuldade():
    """Mostra as dificuldades e devolve (limite, multiplicador) da escolhida"""
    print("Dificuldade:")

    # Percorre o dicionário e mostra cada dificuldade
    # O "_" recebe o multiplicador, que aqui não é preciso
    for opcao in DIFICULDADES:
        nome, limite, _ = DIFICULDADES[opcao]
        print(f"{opcao} - {nome} (1 a {limite})")

    print("0 - Voltar atrás")

    print()

    # Só aceita números de 0 a 3
    escolha = ler_inteiro("Escolha a dificuldade: ", 0, 3)

    # None é o sinal de que o jogador quis voltar atrás
    if escolha == 0:
        return None

    # Desta vez é o nome que não é preciso
    _, limite, multiplicador = DIFICULDADES[escolha]
    return limite, multiplicador

def play():
    """
    Ponto de entrada chamado pela plataforma (RF5).
    Joga UMA partida e devolve (pontuacao, resultado, detalhes).
    É o main.py que pergunta se o jogador quer jogar outra vez.
    """

    # Limpa a consola, mostra o título e pede a dificuldade
    novo_ecra("ADIVINHA O NÚMERO")
    escolha = escolher_dificuldade()
    if escolha is None:
        return None

    # Separa o par devolvido em duas variáveis
    limite, multiplicador = escolha
    partida = AdivinhaONumero(limite, multiplicador)         #Cria uma partida com um novo número secreto 

    # Limpa o menu das dificuldades e começa a partida
    novo_ecra("ADIVINHA O NÚMERO")
    estado = partida.jogar()

    # Partida cancelada: devolve None para não ser gravada no histórico
    if estado == "cancelada":
        return None

    # Define a pontuação e o resultado conforme a forma como a partida acabou
    if estado == "desistencia":
        pontuacao = 0
        resultado = "Desistência"
    else:
        pontuacao = partida.calcular_pontuacao()

        if partida.get_acertou():
            resultado = "Vitória"
        else:
            resultado = "Derrota"

    # Mostra o resumo da partida, criado pelo __str__
    print(f"\n{partida}")

    return pontuacao, resultado, str(partida)

# ---- Teste isolado do módulo ----
# Este bloco só corre se o ficheiro for executado diretamente, e não quando é importado
if __name__ == "__main__":
    print(get_instructions())
    play()