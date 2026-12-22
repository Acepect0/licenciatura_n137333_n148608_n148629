"""
Menu Principal do Projeto Final

@description: menu inicial do projeto final da unidade curricular de Fundamentos de programação
@version: 0.0.1v
@author: Alexandre Rogado, nº137333 - Martim Soares, nº148608 - Rúben Gaspar, nº148629
"""

import os

from catalogo import MODULOS, carregar_jogos
from estatisticas import ranking, resumo
from func_util import (VERMELHO,AMARELO, CORES_RESULTADO, PASTA_DADOS, VERDE, agora, colorir, esperar,
                       ler_inteiro, ler_sim_nao, limpar_consola, mostrar_erro, novo_ecra, titulo)
from historico import (Partida, carregar_partidas, filtrar_jogador, filtrar_jogo,
                       guardar_partida, mostrar_partidas, proximo_id)
from jogador import Jogador, carregar_jogadores, guardar_jogadores, validar_nome
from historico import (Partida, carregar_partidas, filtrar_jogador, filtrar_jogo,
                       guardar_partida, guardar_partidas, mostrar_partidas, proximo_id)


FICHEIRO_JOGADORES = os.path.join(PASTA_DADOS, "jogadores.csv")
FICHEIRO_PARTIDAS = os.path.join(PASTA_DADOS, "partidas.csv")
FICHEIRO_JOGOS = os.path.join(PASTA_DADOS, "jogos.json")


def mostrar_menu(nome, opcoes, texto_zero="Voltar"):
    """Mostra as opções numeradas a partir de 1 e devolve o número escolhido."""
    novo_ecra(nome)
    for i in range(len(opcoes)):
        print(f"{colorir(i + 1, AMARELO)} - {opcoes[i]}")
    print(f"{colorir(0, AMARELO)} - {texto_zero}")
    print() #Necessário para a função ler_inteiro não apagar a linha da introdução quando houver erro
    return ler_inteiro("Introduza a sua opção: ", 0, len(opcoes))


# ---- Jogadores ----
def criar_jogador(jogadores):
    """Pede um nome válido e devolve o jogador novo, ou None se cancelar"""
    novo_ecra("NOVO JOGADOR")
    erro_anterior = False

    while True:
        if erro_anterior:
            print("\033[2A\r\033[2K", end="", flush=True)

        nome = input("Nome de utilizador (3 a 20 caracteres, ENTER cancela): ").strip()

        if erro_anterior:
            print("\r\033[2K", end="", flush=True)

        if nome == "":
            return None

        erro = validar_nome(jogadores, nome)
        if erro == "":
            break

        mostrar_erro(erro)
        erro_anterior = True

    jogador = Jogador(nome, nome, agora(), agora())
    jogador.set_nome_apresentado(input("Nome a apresentar (ENTER = igual): "))
    jogadores.append(jogador)
    return jogador


def escolher_jogador(jogadores):
    """Menu de entrada. Devolve o jogador ativo, ou None para sair."""
    while True:
        opcao = mostrar_menu("UTILIZADORES", ["Escolher jogador existente", "Criar novo jogador"], "Sair")
        jogador = None
        if opcao == 0:
            return None
        elif opcao == 1:
            if len(jogadores) == 0:
                mostrar_erro("Ainda não existem jogadores.")
                esperar()
                continue
            escolha = mostrar_menu("ESCOLHER JOGADOR", jogadores)
            if escolha != 0:
                jogador = jogadores[escolha - 1]
        else:
            jogador = criar_jogador(jogadores)

        if jogador is not None:
            jogador.atualizar_utilizacao()
            guardar_jogadores(FICHEIRO_JOGADORES, jogadores)
            limpar_consola()
            print(colorir(f"\nBem-vindo, {jogador.get_nome_apresentado()}!", VERDE))
            esperar()
            return jogador


def menu_perfil(jogador, jogadores, partidas):
    """Permite consultar, alterar ou eliminar o perfil do jogador ativo"""
    while True:
        opcao = mostrar_menu("PERFIL", ["Ver e alterar perfil", "Eliminar jogador"])

        if opcao == 0:
            return False

        elif opcao == 1:
            novo_ecra("PERFIL")
            print(f"\033[1mNome de utilizador:\033[0m {jogador.get_nome_utilizador()}")
            print(f"\033[1mNome apresentado:\033[0m   {jogador.get_nome_apresentado()}")
            print(f"\033[1mCriado em:\033[0m          {jogador.get_data_criacao()}")
            print(f"\033[1mÚltima utilização:\033[0m  {jogador.get_ultima_utilizacao()}")

            jogador.set_nome_apresentado(input("\nNovo nome a apresentar (ENTER mantém): "))
            guardar_jogadores(FICHEIRO_JOGADORES, jogadores)
            print(f"Nome apresentado: {jogador.get_nome_apresentado()}")
            esperar()

        elif opcao == 2:
            novo_ecra("ELIMINAR JOGADOR")
            print(colorir("\033[1mATENÇÃO:\033[0m Esta ação é irreversível.", VERMELHO))
            print(f"\nEstás prestes a eliminar o perfil de {jogador.get_nome_apresentado()}.")
            print("Para confirmar, escreve o teu nome de utilizador completo.\n")

            confirmacao = input("\033[1mNome de utilizador\033[0m (ENTER cancela): ").strip()

            if confirmacao != jogador.get_nome_utilizador():
                mostrar_erro("Eliminação cancelada. O nome de utilizador não corresponde.")
                esperar()
                continue

            # Identifica o jogador que será eliminado
            nome = jogador.get_nome_utilizador()

            # Mantém apenas as partidas dos outros jogadores
            partidas_restantes = []

            for partida in partidas:
                if partida.get_jogador().lower() != nome.lower():
                    partidas_restantes.append(partida)

            # Guarda o histórico sem as partidas do jogador eliminado
            if not guardar_partidas(FICHEIRO_PARTIDAS, partidas_restantes):
                mostrar_erro("Não foi possível eliminar o histórico. O perfil foi mantido.")
                esperar()
                continue

            # Atualiza o histórico que está na memória
            partidas[:] = partidas_restantes

            # Elimina o perfil
            jogadores.remove(jogador)
            guardar_jogadores(FICHEIRO_JOGADORES, jogadores)

            print(colorir("\nPerfil eliminado com sucesso.", VERDE))
            esperar()
            return True


# ---- Jogos  ----
def nomes_dos_jogos(jogos):
    nomes = []
    for jogo in jogos:
        nomes.append(MODULOS[jogo["modulo"]].get_name())
    return nomes


def jogar(modulo, jogador, partidas):
    """Joga e regista partidas até o jogador não querer mais."""
    while True:
        resposta = modulo.play()
        if resposta is None:                 # o jogo não conseguiu arrancar
            return
        pontuacao, resultado, detalhes = resposta

        partida = Partida(proximo_id(partidas), modulo.get_name(), agora(),
                          jogador.get_nome_utilizador(), pontuacao, resultado, detalhes)
        
        if guardar_partida(FICHEIRO_PARTIDAS, partida):
            partidas.append(partida)

        print("\n" + colorir("RESULTADO DA PARTIDA", AMARELO))
        print("─" * 40 + "\n")
        print(f"Jogo:      {partida.get_jogo()}")
        print(f"Resultado: {colorir(resultado, CORES_RESULTADO[resultado])}")
        print(f"Pontuação: {partida.get_pontuacao()}")
        print(f"Detalhes:  {partida.get_detalhes()}")
        print()
        if not ler_sim_nao("Jogar outra vez? (s/n): "):
            return
        limpar_consola()

def menu_jogos(jogos, jogador, partidas):
    while True:
        opcoes = []
        for jogo in jogos:
            nome = MODULOS[jogo["modulo"]].get_name()
            opcoes.append(f"\033[1m{nome}:\033[0m {jogo['descricao']}")

        escolha = mostrar_menu("JOGOS", opcoes)
        if escolha == 0:
            return

        modulo = MODULOS[jogos[escolha - 1]["modulo"]]
        while True:
            opcao = mostrar_menu(modulo.get_name().upper(), ["Jogar", "Ver instruções"])
            if opcao == 0:
                break

            if opcao == 2:
                novo_ecra("INSTRUÇÕES")
                print(modulo.get_instructions())

                if not ler_sim_nao("Jogar agora? (s/n): "):
                    continue
            
            limpar_consola()
            jogar(modulo, jogador, partidas)


# ---- Histórico, estatísticas e rankings  ----
def ver_partidas(partidas):
    """Mostra as partidas num ecrã próprio e espera que o jogador as leia."""
    novo_ecra("PARTIDAS")
    mostrar_partidas(partidas)
    esperar()


def menu_historico(jogos, jogador, partidas):
    while True:
        opcao = mostrar_menu("HISTÓRICO", ["Todas as partidas", "As minhas partidas", "Filtrar por jogo"])
        if opcao == 0:
            return
        elif opcao == 1:
            ver_partidas(partidas)
        elif opcao == 2:
            ver_partidas(filtrar_jogador(partidas, jogador.get_nome_utilizador()))
        else:
            nomes = nomes_dos_jogos(jogos)
            while True:
                escolha = mostrar_menu("FILTRAR POR JOGO", nomes)
                if escolha == 0:
                    break
                ver_partidas(filtrar_jogo(partidas, nomes[escolha - 1]))


def menu_estatisticas(jogador, partidas):
    novo_ecra(f"ESTATÍSTICAS DE {jogador.get_nome_apresentado()}")
    dados = resumo(filtrar_jogador(partidas, jogador.get_nome_utilizador()))
    for nome in dados:
        print(f"{nome}: {colorir(dados[nome], AMARELO)}")
    esperar()


def menu_rankings(jogos, partidas):
    while True:
        nomes = nomes_dos_jogos(jogos)
        escolha = mostrar_menu("RANKINGS", ["Todos os jogos"] + nomes)
        if escolha == 0:
            return
        elif escolha == 1:
            linhas = ranking(partidas)
        else:
            linhas = ranking(filtrar_jogo(partidas, nomes[escolha - 2]))

        novo_ecra("RANKING")
        if len(linhas) == 0:
            print("Ainda não há pontuações.")
        for i in range(len(linhas)):
            print(f"{i + 1}.º {linhas[i][0]}: {colorir(linhas[i][1], AMARELO)} pontos")
        esperar()


# ---- Menu principal  ----
def main():
    limpar_consola()
    os.makedirs(PASTA_DADOS, exist_ok=True)
    jogadores = carregar_jogadores(FICHEIRO_JOGADORES)
    partidas = carregar_partidas(FICHEIRO_PARTIDAS)
    jogos = carregar_jogos(FICHEIRO_JOGOS)

    jogador = escolher_jogador(jogadores)
    while jogador is not None:
        opcao = mostrar_menu(f"ARCADE - {jogador.get_nome_apresentado()}",
                             ["Jogos", "Histórico", "Estatísticas", "Rankings", "Perfil", "Mudar de jogador"],
                             "Sair")
        if opcao == 0:
            break
        elif opcao == 1:
            menu_jogos(jogos, jogador, partidas)
        elif opcao == 2:
            menu_historico(jogos, jogador, partidas)
        elif opcao == 3:
            menu_estatisticas(jogador, partidas)
        elif opcao == 4:
            menu_rankings(jogos, partidas)
        elif opcao == 5:
            if menu_perfil(jogador, jogadores, partidas):
                jogador = escolher_jogador(jogadores)
        else:
            jogador = escolher_jogador(jogadores)

    print("Até à próxima!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):    # Ctrl+C: as partidas já estão guardadas
        print("\nAté à próxima!")
