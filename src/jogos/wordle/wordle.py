"""
wordle.py
Jogo escolhido pelo grupo: Wordle. As palavras vêm de data/wordle_palavras.txt.
O tabuleiro é uma matriz de 6 linhas (tentativas) por 5 colunas (letras).
"""

# Biblioteca usada para sortear a palavra secreta
import random

# Funções e cores partilhadas por todos os jogos
from func_util import (AMARELO, CINZENTO, VERDE, VERMELHO, colorir, ler_palavras,
                       mostrar_erro, novo_ecra, sem_acentos)

# Constantes dos jogos fixas
LETRAS = 5
TENTATIVAS = 6
PONTOS_POR_TENTATIVA = 20

# -------- Getters --------

# Nome do jogo
def get_name():
    return "Wordle"

# Instruções do Wordle
def get_instructions():
    return f"""
    OBJETIVO:
    Descobrir a palavra secreta de {LETRAS} letras em {TENTATIVAS} tentativas.

    REGRAS:
    Depois de cada tentativa, cada letra recebe uma pista:
    - [A] a verde: a letra está no sítio certo;
    - (A) a amarelo: a letra existe, mas noutro sítio;
    -  A  a cinzento: a letra não existe na palavra (ou já não existe mais vezes).

    FORMA DE INTERAÇÃO:
    Escrever uma palavra de {LETRAS} letras. Escrever SAIR para desistir.

    CONDIÇÃO DE VITÓRIA / DERROTA:
    Vences ao acertar na palavra. Perdes ao esgotar as {TENTATIVAS} tentativas.

    PONTUAÇÃO:
    {PONTOS_POR_TENTATIVA} pontos por cada tentativa que sobra, contando a última usada
    (à 1.ª = {TENTATIVAS * PONTOS_POR_TENTATIVA}, à 6.ª = {PONTOS_POR_TENTATIVA}). Perder ou desistir dá 0 pontos.
    """

def avaliar(tentativa, secreta):
    """
    Devolve uma lista de pistas: "V" (sítio certo), "A" (noutro sítio), "C" (não existe).
    São precisas duas passagens por causa das letras repetidas: primeiro os "V",
    e só depois os "A", com as letras da palavra secreta que sobraram.
    """

    # Começa por assumir que nenhuma letra existe (tudo "C") e corrige a seguir
    pistas = ["C"] * LETRAS

    # Letras da palavra secreta que ainda podem dar uma pista "A"
    sobram = []

    # 1ª passagem: procura as letras que estão no sítio certo
    for i in range(LETRAS):
        if tentativa[i] == secreta[i]:
            pistas[i] = "V"
        else:
            # Se não acertou, a letra da palavra secreta fica disponível para a 2ª passagem
            sobram.append(secreta[i])

    # 2ª passagem: procura as letras que existem, mas noutro sítio
    # As que já têm "V" são ignoradas, porque já estão resolvidas
    for i in range(LETRAS):
        if pistas[i] != "V" and tentativa[i] in sobram:
            pistas[i] = "A"
            sobram.remove(tentativa[i])      # cada letra só dá uma pista
    return pistas

def criar_tabuleiro():
    """Matriz vazia. Cada linha é uma lista nova, para serem independentes."""

    # Lista principal, onde cada elemento vai ser uma linha do tabuleiro
    tabuleiro = []

    # Cria uma linha por tentativa, cada uma com 5 espaços por preencher
    # O "_" é usado como nome da variável porque o seu valor não interessa
    for _ in range(TENTATIVAS):
        tabuleiro.append([" _ "] * LETRAS)
    return tabuleiro

def preencher_linha(tabuleiro, linha, tentativa, pistas):
    """Escreve a tentativa e os símbolos das pistas numa linha do tabuleiro."""

    # Percorre as 5 colunas, isto é, uma letra de cada vez
    for coluna in range(LETRAS):
        letra = tentativa[coluna]

        # Letra no sítio certo: entre [ ] e a verde
        if pistas[coluna] == "V":
            tabuleiro[linha][coluna] = colorir(f"[{letra.upper()}]", VERDE)

        # Letra noutro sítio: entre ( ) e a amarelo
        elif pistas[coluna] == "A":
            tabuleiro[linha][coluna] = colorir(f"({letra.upper()})", AMARELO)

        # Letra que não existe: sem símbolos e a cinzento
        else:
            tabuleiro[linha][coluna] = colorir(f" {letra.upper()} ", CINZENTO)

def mostrar_tabuleiro(tabuleiro):
    """Limpa o ecrã e desenha o tabuleiro, para ficar sempre no mesmo sítio."""

    # Limpa a consola e volta a mostrar o título
    novo_ecra("WORDLE")
    print()

    # O primeiro ciclo percorre as linhas e o segundo as letras de cada linha
    # O end=" " mantém as letras lado a lado, e o print() vazio muda de linha
    for linha in tabuleiro:
        for celula in linha:
            print(celula, end=" ")
        print()

def ler_tentativa(numero, tabuleiro):
    """Pede uma palavra válida sem acumular perguntas ou erros"""

    # Guarda a pergunta, porque pode ter de ser escrita mais do que uma vez
    mensagem = f"Tentativa {numero}/{TENTATIVAS} (SAIR para desistir): "

    # Indica se há uma mensagem de erro no ecrã
    erro_visivel = False

    print()

    # Repete até o jogador escrever uma palavra válida ou desistir
    while True:
        # Se houver um erro no ecrã, a pergunta já lá está, por isso não se repete
        entrada = input(mensagem if not erro_visivel else "")

        # Depois do ENTER, o cursor fica na linha do erro, que é apagada aqui
        if erro_visivel:
            print("\r\033[2K", end="", flush=True) #O código ANSI "\033[2K" apaga a linha atual, e "\r" volta ao início da linha

        # Limpa a entrada: sem espaços nas pontas (strip), em minúsculas (lower) e sem acentos
        palavra = sem_acentos(entrada.strip().lower())

        # None é o sinal de que o jogador quer desistir
        if palavra == "sair":
            return None

        # isalpha() confirma que só há letras. Não se verifica se a palavra existe
        if len(palavra) == LETRAS and palavra.isalpha():
            return palavra

        # Se chegou aqui, a palavra é inválida: redesenha o tabuleiro e volta a escrever a pergunta
        mostrar_tabuleiro(tabuleiro)
        print()
        print(mensagem, end="", flush=True)

        # O código ANSI "\033[s" guarda a posição do cursor, e "\033[u" volta a essa posição
        print("\033[s\n", end="", flush=True)
        mostrar_erro(f"Escreve uma palavra com {LETRAS} letras.")
        print("\033[u", end="", flush=True)

        erro_visivel = True

# Quanto menos tentativas, mais pontos. O + 1 garante pontos a quem acerta na última
def calcular_pontuacao(tentativas_usadas):
    return (TENTATIVAS - tentativas_usadas + 1) * PONTOS_POR_TENTATIVA


def escolher_palavra():
    """Sorteia uma palavra válida do ficheiro, ou devolve None se não houver."""

    # Lista só com as palavras que podem ser usadas no jogo
    validas = []

    # Percorre o ficheiro e ignora palavras com outro tamanho ou com símbolos
    for palavra in ler_palavras("wordle_palavras.txt"):
        palavra = sem_acentos(palavra)
        if len(palavra) == LETRAS and palavra.isalpha():
            validas.append(palavra)

    # Sem palavras válidas não é possível jogar
    if len(validas) == 0:
        return None

    # Escolhe uma das palavras ao acaso
    return random.choice(validas)

def play():
    """Joga uma partida e devolve (pontuacao, resultado, detalhes).
        Devolve None se faltarem palavras ou se o jogador sair antes da primeira tentativa válida
    """

    # Sorteia a palavra secreta. Se não houver nenhuma, avisa e cancela a partida
    secreta = escolher_palavra()
    if secreta is None:
        mostrar_erro("O ficheiro data/wordle_palavras.txt não existe ou não tem palavras de 5 letras.")
        return None

    # Prepara o tabuleiro vazio e mostra-o
    tabuleiro = criar_tabuleiro()
    mostrar_tabuleiro(tabuleiro)

    # Cada volta do ciclo é uma tentativa. O i começa em 0, por isso mostra-se i + 1
    for i in range(TENTATIVAS):
        tentativa = ler_tentativa(i + 1, tabuleiro)

        # O jogador escreveu SAIR
        if tentativa is None:
            # Se ainda não jogou nenhuma palavra, a partida é cancelada e não fica no histórico
            if i == 0:
                return None

            # Se já tinha jogado, conta como desistência com 0 pontos
            print(colorir(f"Desististe. A palavra era: {secreta}", AMARELO))
            return 0, "Desistência", secreta

        # Avalia a palavra, escreve-a na linha desta tentativa e atualiza o ecrã
        preencher_linha(tabuleiro, i, tentativa, avaliar(tentativa, secreta))
        mostrar_tabuleiro(tabuleiro)

        # Acertou: calcula os pontos e termina a partida
        if tentativa == secreta:
            quantidade = i + 1
            unidade = "tentativa" 

            # Escolhe entre o singular e o plural
            if quantidade == 1:
                unidade = "tentativa"
            else:
                unidade = "tentativas"

            print(colorir(f"\nAcertaste em {quantidade} {unidade}!", VERDE))
            return calcular_pontuacao(quantidade), "Vitória", f"{secreta}, {quantidade} {unidade}"

    # Se o ciclo acabou sem acertar, o jogador perdeu
    print(colorir(f"\nEsgotaste as tentativas. A palavra era: {secreta}", VERMELHO))
    return 0, "Derrota", secreta
