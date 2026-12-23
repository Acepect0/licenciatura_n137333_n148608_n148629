"""
Menu Principal do Projeto Final

@description: menu inicial do projeto final da unidade curricular de Fundamentos de programação
@author: Alexandre Rogado, nº137333 - Martim Soares, nº148608 - Rúben Gaspar, nº148629
"""

# Usado para juntar caminhos e criar a pasta dos dados
import os

# Módulos do projeto: catálogo de jogos, estatísticas, funções úteis, jogadores e histórico
from catalogo import MODULOS, carregar_jogos
from estatisticas import ranking, resumo
from func_util import (VERMELHO,AMARELO, CORES_RESULTADO, PASTA_DADOS, VERDE, agora, colorir, esperar,
                       ler_inteiro, ler_sim_nao, limpar_consola, mostrar_erro, novo_ecra)
from jogador import Jogador, carregar_jogadores, guardar_jogadores, validar_nome
from historico import (Partida, carregar_partidas, filtrar_jogador, filtrar_jogo,
                       guardar_partida, guardar_partidas, mostrar_partidas, proximo_id)


# Caminhos dos ficheiros onde os dados são guardados
FICHEIRO_JOGADORES = os.path.join(PASTA_DADOS, "jogadores.csv")
FICHEIRO_PARTIDAS = os.path.join(PASTA_DADOS, "partidas.csv")
FICHEIRO_JOGOS = os.path.join(PASTA_DADOS, "jogos.json")


def mostrar_menu(nome, opcoes, texto_zero="Voltar"):
    """Mostra as opções numeradas a partir de 1 e devolve o número escolhido."""

    # Limpa a consola e mostra o nome do menu como título
    novo_ecra(nome)

    # O i começa em 0, por isso mostra-se i + 1 para as opções começarem em 1
    for i in range(len(opcoes)):
        print(f"{colorir(i + 1, AMARELO)} - {opcoes[i]}")

    # O 0 é sempre a opção de voltar ou sair
    print(f"{colorir(0, AMARELO)} - {texto_zero}")
    print() #Necessário para a função ler_inteiro não apagar a linha da introdução quando houver erro
    return ler_inteiro("Introduza a sua opção: ", 0, len(opcoes))


# ---- Jogadores ----
def criar_jogador(jogadores):
    """Pede um nome válido e devolve o jogador novo, ou None se cancelar"""
    novo_ecra("NOVO JOGADOR")

    # Guarda a pergunta, porque pode ter de ser escrita mais do que uma vez
    mensagem = "Nome de utilizador (3 a 20 caracteres, ENTER cancela): "

    # Indica se há uma mensagem de erro no ecrã
    erro_visivel = False

    # Repete até o nome ser válido ou o jogador cancelar
    while True:
        # Se houver um erro no ecrã, a pergunta já lá está, por isso não se repete
        nome = input(mensagem if not erro_visivel else "").strip()

        # Apaga a mensagem de erro anterior
        # \r volta ao início da linha e \033[J apaga daí até ao fim do ecrã
        if erro_visivel:
            print("\r\033[J", end="", flush=True)

        # ENTER sem escrever nada cancela a criação
        if nome == "":
            return None

        # validar_nome devolve texto vazio quando o nome está correto
        erro = validar_nome(jogadores, nome)

        if erro == "":
            break

        # \033[1A sobe uma linha, para apagar a resposta errada e voltar a escrever a pergunta
        print("\033[1A\r\033[J", end="", flush=True)
        print(mensagem, end="", flush=True)

        # \033[s guarda a posição do cursor, para o erro ser escrito na linha de baixo
        print("\033[s\n", end="", flush=True)
        mostrar_erro(erro)

        # \033[u volta à posição guardada, isto é, à frente da pergunta
        print("\033[u", end="", flush=True)

        erro_visivel = True

    # Cria o jogador. As duas datas são iguais, porque acabou de ser criado
    # Se carregar em ENTER, o nome apresentado fica igual ao nome de utilizador
    jogador = Jogador(nome, nome, agora(), agora())
    jogador.set_nome_apresentado(input("Nome a apresentar (ENTER = igual): "))
    jogadores.append(jogador)
    return jogador


def escolher_jogador(jogadores):
    """Menu de entrada. Devolve o jogador ativo, ou None para sair."""
    while True:
        opcao = mostrar_menu("UTILIZADORES", ["Escolher jogador existente", "Criar novo jogador"], "Sair")

        # Fica a None enquanto nenhum jogador for escolhido ou criado
        jogador = None
        if opcao == 0:
            return None
        elif opcao == 1:
            # Sem jogadores não há o que escolher: o continue volta ao início do ciclo
            if len(jogadores) == 0:
                mostrar_erro("Ainda não existem jogadores.")
                esperar()
                continue

            # O menu começa em 1 e a lista em 0, por isso subtrai-se 1 à escolha
            escolha = mostrar_menu("ESCOLHER JOGADOR", jogadores)
            if escolha != 0:
                jogador = jogadores[escolha - 1]
        else:
            jogador = criar_jogador(jogadores)

        # Se há um jogador, regista a utilização, grava e entra na plataforma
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

        # False indica que o perfil continua a existir
        if opcao == 0:
            return False

        elif opcao == 1:
            novo_ecra("PERFIL")

            # \033[1m ativa o negrito e \033[0m volta ao texto normal
            print(f"\033[1mNome de utilizador:\033[0m {jogador.get_nome_utilizador()}")
            print(f"\033[1mNome apresentado:\033[0m   {jogador.get_nome_apresentado()}")
            print(f"\033[1mCriado em:\033[0m          {jogador.get_data_criacao()}")
            print(f"\033[1mÚltima utilização:\033[0m  {jogador.get_ultima_utilizacao()}")

            # ENTER envia um texto vazio, que é ignorado, mantendo o nome atual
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

            # Só avança se o nome for escrito exatamente igual, para evitar enganos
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

            # True avisa o menu principal de que é preciso escolher outro jogador
            return True


# ---- Jogos  ----
# Devolve uma lista com o nome de cada jogo disponível
def nomes_dos_jogos(jogos):
    nomes = []
    for jogo in jogos:
        nomes.append(MODULOS[jogo["modulo"]].get_name())
    return nomes


def jogar(modulo, jogador, partidas):
    """Joga e regista partidas até o jogador não querer mais."""
    while True:
        # Todos os jogos têm a função play(), por isso esta linha serve para qualquer um
        resposta = modulo.play()
        if resposta is None:  #Jogo indisponível ou cancelado antes da primeira jogada
            return

        # Separa os três valores devolvidos pelo jogo
        pontuacao, resultado, detalhes = resposta

        # Cria o registo da partida com um id novo e a data atual
        partida = Partida(proximo_id(partidas), modulo.get_name(), agora(),
                          jogador.get_nome_utilizador(), pontuacao, resultado, detalhes)
        
        # Só fica na lista em memória se também tiver ficado gravada no ficheiro
        if guardar_partida(FICHEIRO_PARTIDAS, partida):
            partidas.append(partida)

        # Mostra o resumo da partida, com o resultado na cor correspondente
        print("\n" + colorir("RESULTADO DA PARTIDA", AMARELO))
        print("─" * 40 + "\n")
        print(f"Jogo:      {partida.get_jogo()}")
        print(f"Resultado: {colorir(resultado, CORES_RESULTADO[resultado])}")
        print(f"Pontuação: {partida.get_pontuacao()}")
        print(f"Detalhes:  {partida.get_detalhes()}")
        print()

        # Se responder N, volta ao menu do jogo. Se responder S, o ciclo repete
        if not ler_sim_nao("Jogar outra vez? (S/N): "):
            return
        limpar_consola()

# Mostra os jogos disponíveis e, depois, as opções do jogo escolhido
def menu_jogos(jogos, jogador, partidas):
    while True:
        # Junta o nome de cada jogo (a negrito) à sua descrição
        opcoes = []
        for jogo in jogos:
            nome = MODULOS[jogo["modulo"]].get_name()
            opcoes.append(f"\033[1m{nome}:\033[0m {jogo['descricao']}")

        escolha = mostrar_menu("JOGOS", opcoes)
        if escolha == 0:
            return

        # Vai buscar o módulo do jogo escolhido
        modulo = MODULOS[jogos[escolha - 1]["modulo"]]

        # Menu do jogo: o break volta à lista de jogos
        while True:
            opcao = mostrar_menu(modulo.get_name().upper(), ["Jogar", "Ver instruções"])
            if opcao == 0:
                break

            if opcao == 2:
                novo_ecra("INSTRUÇÕES")
                print(modulo.get_instructions())

                # Se não quiser jogar já, volta ao menu do jogo
                if not ler_sim_nao("Jogar agora? (S/N): "):
                    continue
            
            limpar_consola()
            jogar(modulo, jogador, partidas)


# ---- Histórico, estatísticas e rankings  ----
def ver_partidas(partidas):
    """Mostra as partidas num ecrã próprio e espera que o jogador as leia."""
    novo_ecra("PARTIDAS")
    mostrar_partidas(partidas)
    esperar()


# Mostra o histórico: todas as partidas, só as do jogador ou só as de um jogo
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
            # Filtro por jogo: repete até o jogador escolher Voltar
            nomes = nomes_dos_jogos(jogos)
            while True:
                escolha = mostrar_menu("FILTRAR POR JOGO", nomes)
                if escolha == 0:
                    break
                ver_partidas(filtrar_jogo(partidas, nomes[escolha - 1]))


# Mostra o resumo das partidas do jogador ativo
def menu_estatisticas(jogador, partidas):
    novo_ecra(f"ESTATÍSTICAS DE {jogador.get_nome_apresentado()}")

    # Filtra as partidas do jogador e faz as contas. O resultado é um dicionário
    dados = resumo(filtrar_jogador(partidas, jogador.get_nome_utilizador()))
    for nome in dados:
        print(f"{nome}: {colorir(dados[nome], AMARELO)}")
    esperar()


# Mostra o ranking de todos os jogos juntos ou de um só jogo
def menu_rankings(jogos, partidas):
    while True:
        nomes = nomes_dos_jogos(jogos)

        # "Todos os jogos" é a opção 1, por isso os jogos começam na opção 2
        escolha = mostrar_menu("RANKINGS", ["Todos os jogos"] + nomes)
        if escolha == 0:
            return
        elif escolha == 1:
            linhas = ranking(partidas)
        else:
            # Subtrai-se 2 porque a lista de nomes começa em 0 e os jogos na opção 2
            linhas = ranking(filtrar_jogo(partidas, nomes[escolha - 2]))

        novo_ecra("RANKING")
        if len(linhas) == 0:
            print("Ainda não há pontuações.")

        # Cada linha tem o nome na posição 0 e os pontos na posição 1
        for i in range(len(linhas)):
            print(f"{i + 1}.º {linhas[i][0]}: {colorir(linhas[i][1], AMARELO)} pontos")
        esperar()


# ---- Menu principal  ----
# Prepara os dados e corre o menu principal até o jogador sair
def main():
    limpar_consola()

    # Cria a pasta data se ainda não existir
    os.makedirs(PASTA_DADOS, exist_ok=True)

    # Carrega os dados uma única vez. Depois são passados às funções por parâmetro
    jogadores = carregar_jogadores(FICHEIRO_JOGADORES)
    partidas = carregar_partidas(FICHEIRO_PARTIDAS)
    jogos = carregar_jogos(FICHEIRO_JOGOS)

    # Sem um jogador escolhido, o ciclo não começa e o programa termina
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
            # Se o perfil foi eliminado, é preciso escolher outro jogador
            if menu_perfil(jogador, jogadores, partidas):
                jogador = escolher_jogador(jogadores)
        else:
            jogador = escolher_jogador(jogadores)

    print("Até à próxima!")


# Só corre se este ficheiro for executado diretamente, e não quando é importado
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):    # Ctrl+C: as partidas já estão guardadas
        print("\nAté à próxima!")
