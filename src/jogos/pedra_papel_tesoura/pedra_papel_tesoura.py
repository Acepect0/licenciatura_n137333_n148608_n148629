# Pedra, Papel ou Tesoura
# Regra de fim de partida: ganha quem chegar primeiro a 3 vitórias.

import random  # necessário para o computador escolher ao acaso
from func_util import VERDE, VERMELHO, colorir, titulo, mostrar_erro

VITORIAS_PARA_GANHAR = 3   # constante (nome em maiúsculas)

# Pontos ganhos em cada ronda
PONTOS_POR_VITORIA = 10
PONTOS_POR_EMPATE = 3

# Jogadas possíveis: servem para validar a do jogador e sortear a do computador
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

    # Guarda a pergunta, porque pode ter de ser escrita mais do que uma vez
    mensagem = "A sua escolha (pedra/papel/tesoura ou SAIR para desistir): "

    # Indica se há uma mensagem de erro no ecrã
    erro_visivel = False

    # Repete até receber uma jogada válida
    while True:
        # Se houver um erro no ecrã, a pergunta já lá está, por isso não se repete
        # strip() tira os espaços das pontas e lower() passa tudo a minúsculas
        escolha = input(mensagem if not erro_visivel else "").strip().lower()

        # Apaga a mensagem de erro anterior
        # \r volta ao início da linha e \033[J apaga daí até ao fim do ecrã
        if erro_visivel:
            print("\r\033[J", end="", flush=True)

        # Jogada válida ou pedido para sair: termina a função
        if escolha in ("s", "sair") or escolha in OPCOES:
            return escolha

        # \033[1A sobe uma linha, para apagar a resposta errada e voltar a escrever a pergunta
        print("\033[1A\r\033[J", end="", flush=True)
        print(mensagem, end="", flush=True)

        # \033[s guarda a posição do cursor, para o erro ser escrito na linha de baixo
        print("\033[s\n", end="", flush=True)
        mostrar_erro("Opção inválida. Escreva pedra, papel, tesoura ou SAIR.")

        # \033[u volta à posição guardada, isto é, à frente da pergunta
        print("\033[u", end="", flush=True)

        erro_visivel = True


def vencedor_ronda(jogador, computador):
    """Devolve 'empate', 'jogador' ou 'computador'."""

    # Escolhas iguais: ninguém ganha
    if jogador == computador:
        return "empate"

    # Os três casos em que o jogador ganha. A \ no fim continua a condição na linha seguinte
    if (jogador == "pedra" and computador == "tesoura") or \
       (jogador == "tesoura" and computador == "papel") or \
       (jogador == "papel" and computador == "pedra"):
        return "jogador"

    # Se não empatou nem ganhou o jogador, ganhou o computador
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

    # Contadores da partida, todos a começar em 0
    vitorias_jogador = 0
    vitorias_computador = 0
    empates = 0
    ronda = 0

    # Cada volta do ciclo é uma ronda. Termina quando alguém chegar às 3 vitórias
    while vitorias_jogador < VITORIAS_PARA_GANHAR and vitorias_computador < VITORIAS_PARA_GANHAR:
        ronda += 1
        print(f"\nRonda {ronda} ---")
        print(f"Vitórias do jogador: {vitorias_jogador} | "
              f"Vitórias do computador: {vitorias_computador} | Empates: {empates}")

        escolha_jogador = pedir_escolha()

        # O jogador quer desistir
        if escolha_jogador in ("s", "sair"):
            # Se ainda não jogou nenhuma ronda, a partida é cancelada e não fica no histórico
            if ronda == 1:
                return None

            # Se já tinha jogado, conta como desistência com 0 pontos
            print("Desistiu da partida.")
            detalhes = f"{vitorias_jogador}-{vitorias_computador}, desistiu na ronda {ronda}"
            return 0, "Desistência", detalhes

        # O computador escolhe ao acaso e mostram-se as duas jogadas
        escolha_computador = random.choice(OPCOES)
        print(f"Você: {escolha_jogador}  |  Computador: {escolha_computador}")

        # Descobre quem ganhou a ronda e soma 1 ao contador certo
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

    # Fim da partida: calcula os pontos e prepara o resumo para o histórico
    pontuacao = calcular_pontuacao(vitorias_jogador, empates)
    detalhes = f"{vitorias_jogador}-{vitorias_computador}, {empates} empates, {ronda} rondas"

    # Se o jogador chegou às 3 vitórias, ganhou; caso contrário, foi o computador
    if vitorias_jogador == VITORIAS_PARA_GANHAR:
        print("\n" + colorir("Parabéns, venceu a partida!", VERDE))
        return pontuacao, "Vitória", detalhes

    print("\n" + colorir("O computador venceu a partida.", VERMELHO))
    return pontuacao, "Derrota", detalhes