"""
wordle.py
Jogo escolhido pelo grupo: Wordle. As palavras vêm de data/wordle_palavras.txt.
O tabuleiro é uma matriz de 6 linhas (tentativas) por 5 colunas (letras).
"""

import random

from func_util import (AMARELO, CINZENTO, VERDE, VERMELHO, colorir, ler_palavras,
                       mostrar_erro, novo_ecra, sem_acentos)

LETRAS = 5
TENTATIVAS = 6
PONTOS_POR_TENTATIVA = 20


def get_name():
    return "Wordle"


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
    pistas = ["C"] * LETRAS
    sobram = []

    for i in range(LETRAS):
        if tentativa[i] == secreta[i]:
            pistas[i] = "V"
        else:
            sobram.append(secreta[i])

    for i in range(LETRAS):
        if pistas[i] != "V" and tentativa[i] in sobram:
            pistas[i] = "A"
            sobram.remove(tentativa[i])      # cada letra só dá uma pista
    return pistas


def criar_tabuleiro():
    """Matriz vazia. Cada linha é uma lista nova, para serem independentes."""
    tabuleiro = []
    for _ in range(TENTATIVAS):
        tabuleiro.append([" _ "] * LETRAS)
    return tabuleiro


def preencher_linha(tabuleiro, linha, tentativa, pistas):
    """Escreve a tentativa e os símbolos das pistas numa linha do tabuleiro."""
    for coluna in range(LETRAS):
        letra = tentativa[coluna]
        if pistas[coluna] == "V":
            tabuleiro[linha][coluna] = colorir(f"[{letra.upper()}]", VERDE)
        elif pistas[coluna] == "A":
            tabuleiro[linha][coluna] = colorir(f"({letra.upper()})", AMARELO)
        else:
            tabuleiro[linha][coluna] = colorir(f" {letra.upper()} ", CINZENTO)


def mostrar_tabuleiro(tabuleiro):
    """Limpa o ecrã e desenha o tabuleiro, para ficar sempre no mesmo sítio."""
    novo_ecra("WORDLE")
    print()
    for linha in tabuleiro:
        for celula in linha:
            print(celula, end=" ")
        print()


def ler_tentativa(numero, tabuleiro):
    """Pede uma palavra válida sem acumular perguntas ou erros"""
    mensagem = f"Tentativa {numero}/{TENTATIVAS} (SAIR para desistir): "
    erro_visivel = False

    print()

    while True:
        entrada = input(mensagem if not erro_visivel else "")

        if erro_visivel:
            print("\r\033[2K", end="", flush=True) #O código ANSI "\033[2K" apaga a linha atual, e "\r" volta ao início da linha

        palavra = sem_acentos(entrada.strip().lower())

        if palavra == "sair":
            return None

        if len(palavra) == LETRAS and palavra.isalpha():
            return palavra

        mostrar_tabuleiro(tabuleiro)
        print()
        print(mensagem, end="", flush=True)

        # O código ANSI "\033[s" guarda a posição do cursor, e "\033[u" volta a essa posição
        print("\033[s\n", end="", flush=True)
        mostrar_erro(f"Escreve uma palavra com {LETRAS} letras.")
        print("\033[u", end="", flush=True)

        erro_visivel = True


def calcular_pontuacao(tentativas_usadas):
    return (TENTATIVAS - tentativas_usadas + 1) * PONTOS_POR_TENTATIVA


def escolher_palavra():
    """Sorteia uma palavra válida do ficheiro, ou devolve None se não houver."""
    validas = []
    for palavra in ler_palavras("wordle_palavras.txt"):
        palavra = sem_acentos(palavra)
        if len(palavra) == LETRAS and palavra.isalpha():
            validas.append(palavra)
    if len(validas) == 0:
        return None
    return random.choice(validas)


def play():
    """Joga uma partida e devolve (pontuacao, resultado, detalhes).
        Devolve None se faltarem palavras ou se o jogador sair antes da primeira tentativa válida
    """
    secreta = escolher_palavra()
    if secreta is None:
        mostrar_erro("O ficheiro data/wordle_palavras.txt não existe ou não tem palavras de 5 letras.")
        return None

    tabuleiro = criar_tabuleiro()
    mostrar_tabuleiro(tabuleiro)
    for i in range(TENTATIVAS):
        tentativa = ler_tentativa(i + 1, tabuleiro)
        if tentativa is None:
            if i == 0:
                return None

            print(colorir(f"Desististe. A palavra era: {secreta}", AMARELO))
            return 0, "Desistência", secreta

        preencher_linha(tabuleiro, i, tentativa, avaliar(tentativa, secreta))
        mostrar_tabuleiro(tabuleiro)

        if tentativa == secreta:
            quantidade = i + 1
            unidade = "tentativa" 
            if quantidade == 1:
                unidade = "tentativa"
            else:
                unidade = "tentativas"

            print(colorir(f"\nAcertaste em {quantidade} {unidade}!", VERDE))
            return calcular_pontuacao(quantidade), "Vitória", f"{secreta}, {quantidade} {unidade}"

    print(colorir(f"\nEsgotaste as tentativas. A palavra era: {secreta}", VERMELHO))
    return 0, "Derrota", secreta
