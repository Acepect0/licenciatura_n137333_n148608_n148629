from colorama import Fore, Style, Back
from src.jogos.match_case import match_case
import shutil

largura = shutil.get_terminal_size().columns
largurametade = int((largura - 14) / 2)
tracos = "-" * largurametade

def jogos(jogador):
    print(Fore.YELLOW + tracos + " JOGOS " + tracos)
    print(Fore.LIGHTBLUE_EX + "1 - Adivinha o número    "  + Fore.YELLOW + " EM MANUTENÇÃO")
    print(Fore.GREEN + "2 - Pedra, Papel ou Tesoura     "  + Fore.YELLOW + " EM MANUTENÇÃO")
    print(Fore.MAGENTA + "3 - Jogo da Forca             ")
    print(Fore.RED + "0 - Sair")

    opcao = int(input(Fore.RESET + "Introduza a sua opção: "))

    match_case(opcao, jogador)
