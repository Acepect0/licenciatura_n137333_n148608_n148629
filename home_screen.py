"""
Menu Principal do Projeto Final

@description: menu inicial do projeto final da unidade curricular de Fundamentos de programação
@version: 0.0.1v
@author: Alexandre Rogado, nº137333 - Martim Soares, nº148608 - Rúben Gaspar, nº148629
"""

from colorama import Fore, Back, Style, init
from jogos import main
from menu.funcoes_visuais import ecra_cheio, esperar, Tela
from menu.manutencao import em_manutencao
from menu.barra_transicao_bem_sucedida import ecra_barra_suc
from menu.barra_transicao_mal_sucedida import ecra_barra_mal

init(autoreset=True)


def utilizador():
    # A mensagem correspondente á escolha do utilizador
    print("----- Utilizadores -----")
    print("1 - Escolha um utilizador existente          " + Fore.YELLOW + "EM MANUTENÇÃO")
    print("2 - Crie um novo utilizador.         " + Fore.RED + "Apenas TEMPORÁRIO")
    print("0 - Sair do Menu                     ")

    escolha = int(input("Introduza a sua opção: "))

    if escolha == 1:  # ligar a jogador/mudar_jogador.py quando estiver pronto
        ecra_barra_mal()
        em_manutencao()
    elif escolha == 0:
        sair = True
        print("Saindo do Menu!")
        return sair
    elif escolha == 2:  # ligar a jogador/criar_jogador.py quando estiver pronto
        ecra_barra_suc()
        nome = input("Insira o seu nome: ")
        return nome  


def menu():
    """Menu principal. Fica em ciclo até o utilizador escolher Sair."""

    statusUtilizador = False
    nome = ""
    sair = False
    while True:

        if statusUtilizador == False:
            nome = utilizador()
            if sair == True:
                break
            statusUtilizador = True

        print(" ----- ARCADE -----")
        print(f" Olá {nome}")
        print(" 1 - Historico           " + Fore.YELLOW + " EM MANUTENÇÃO")
        print(" 2 - Rankings            " + Fore.YELLOW + " EM MANUTENÇÃO")
        print(" 3 - Jogos               ")
        print(" 4 - Gerir Perfil        " + Fore.YELLOW + " EM MANUTENÇÃO")
        print(" 5 - Mudar de Jogador    " + Fore.YELLOW + " EM MANUTENÇÃO")
        print(" 6 - Sair ")

        opcao = int(input("Selecione a opção do Menu que pretende: "))

        if opcao == 1:
            ecra_barra_mal()
            em_manutencao()
        elif opcao == 2:
            ecra_barra_mal()
            em_manutencao()
        elif opcao == 3:
            ecra_barra_suc()
            main.jogos(nome)  # só entra nos jogos quando o utilizador escolhe 3
        elif opcao == 4:
            ecra_barra_mal()
            em_manutencao()
        elif opcao == 5:
            ecra_barra_mal()
            em_manutencao()
            # ecra_utilizadores()   # mudar de jogador volta ao ecrã de utilizadores Criar menu de utilizadores
        else:
            print(f"Até à próxima!")
            break  # sai do ciclo e termina o programa


if __name__ == "__main__":
    menu()
