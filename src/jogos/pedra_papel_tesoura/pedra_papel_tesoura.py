# Pedra, Papel ou Tesoura
# Regra de fim de partida: ganha quem chegar primeiro a 3 vitórias.

import random  # necessário para o computador escolher ao acaso
from func_util import VERDE, VERMELHO, colorir, titulo, mostrar_erro

VITORIAS_PARA_GANHAR = 3   # constante (nome em maiúsculas)
PONTOS_POR_VITORIA = 10
PONTOS_POR_EMPATE = 3
OPCOES = ["pedra", "papel", "tesoura"]


# ---- Funções exigidas pela plataforma ----
def get_name():
    """Devolve o nome do jogo (usado no menu e no histórico)."""
    return "Pedra, Papel ou Tesoura"


def get_instructions():
    """Devolve as instruções do Pedra, Papel ou Tesoura."""
    return f"""
    OBJETIVO:
    Ser o primeiro a alcançar {VITORIAS_PARA_GANHAR} vitórias contra o computador.

    REGRAS:
    Em cada ronda, o jogador e o computador escolhem uma das três opções:
    - Pedra (vence Tesoura);
    - Tesoura (vence Papel);
    - Papel (vence Pedra).

    Se ambos escolherem a mesma opção, a ronda termina empatada.

    FORMA DE INTERAÇÃO:
    Escreve pedra, papel ou tesoura para realizar a tua jogada.
    Escreve SAIR para desistir da partida.

    CONDIÇÃO DE VITÓRIA / DERROTA:
    Vences ao alcançar {VITORIAS_PARA_GANHAR} vitórias antes do computador.
    Perdes se o computador alcançar {VITORIAS_PARA_GANHAR} vitórias primeiro.
    Os empates não contam como vitórias.

    PONTUAÇÃO:
    Recebes {PONTOS_POR_VITORIA} pontos por cada ronda ganha e {PONTOS_POR_EMPATE} pontos por cada empate.
    A pontuação é acumulada durante a partida, mesmo em caso de derrota.
    Se desistires, terminas com 0 pontos.
    """


# ---- Funções auxiliares ----
def pedir_escolha():
    """Pede uma jogada válida sem acumular perguntas ou mensagens de erro"""
    mensagem = "A sua escolha (pedra/papel/tesoura ou SAIR para desistir): "
    erro_visivel = False

    while True:
        escolha = input(mensagem if not erro_visivel else "").strip().lower()

        if erro_visivel:
            print("\r\033[J", end="", flush=True)

        if escolha == "sair" or escolha == "SAIR" or escolha == "Sair" or escolha == "S" or escolha == "s" or escolha in OPCOES:
            return escolha

        print("\033[1A\r\033[J", end="", flush=True)
        print(mensagem, end="", flush=True)

        print("\033[s\n", end="", flush=True)
        mostrar_erro("Opção inválida. Escreva pedra, papel, tesoura ou SAIR.")
        print("\033[u", end="", flush=True)

        erro_visivel = True


def vencedor_ronda(jogador, computador):
    """Devolve 'empate', 'jogador' ou 'computador'."""
    if jogador == computador:
        return "empate"
    if (jogador == "pedra" and computador == "tesoura") or \
       (jogador == "tesoura" and computador == "papel") or \
       (jogador == "papel" and computador == "pedra"):
        return "jogador"
    return "computador"


def calcular_pontuacao(vitorias, empates):
    """Aplica a fórmula: vitórias x 10 + empates x 3."""
    return vitorias * PONTOS_POR_VITORIA + empates * PONTOS_POR_EMPATE


# ---- Ponto de entrada chamado pela plataforma ----
def play():
    """
    Joga UMA partida e devolve (pontuacao, resultado, detalhes).
    É o main.py que pergunta se o jogador quer jogar outra vez.
    """
    titulo("PEDRA, PAPEL OU TESOURA")

    vitorias_jogador = 0
    vitorias_computador = 0
    empates = 0
    ronda = 0

    while vitorias_jogador < VITORIAS_PARA_GANHAR and vitorias_computador < VITORIAS_PARA_GANHAR:
        ronda += 1
        print(f"\nRonda {ronda} ---")
        print(f"Vitórias do jogador: {vitorias_jogador} | "
              f"Vitórias do computador: {vitorias_computador} | Empates: {empates}")

        escolha_jogador = pedir_escolha()
        if escolha_jogador == "sair" or escolha_jogador == "SAIR" or escolha_jogador == "Sair" or escolha_jogador == "S" or escolha_jogador == "s":
            if ronda == 1:
                return None

            print("Desistiu da partida.")
            detalhes = f"{vitorias_jogador}-{vitorias_computador}, desistiu na ronda {ronda}"
            return 0, "Desistência", detalhes

        escolha_computador = random.choice(OPCOES)
        print(f"Você: {escolha_jogador}  |  Computador: {escolha_computador}")

        quem_ganhou = vencedor_ronda(escolha_jogador, escolha_computador)
        if quem_ganhou == "empate":
            print("Empate!")
            empates += 1
        elif quem_ganhou == "jogador":
            print(colorir("Ganhou a ronda!", VERDE))
            vitorias_jogador += 1
        else:
            print(colorir("Perdeu. O computador venceu a ronda!", VERMELHO))
            vitorias_computador += 1

    pontuacao = calcular_pontuacao(vitorias_jogador, empates)
    detalhes = f"{vitorias_jogador}-{vitorias_computador}, {empates} empates, {ronda} rondas"

    if vitorias_jogador == VITORIAS_PARA_GANHAR:
        print("\n" + colorir("Parabéns, venceu a partida!", VERDE))
        return pontuacao, "Vitória", detalhes

    print("\n" + colorir("O computador venceu a partida.", VERMELHO))
    return pontuacao, "Derrota", detalhes