"""
func_util.py
Funções usadas por vários módulos: leitura de dados, datas, texto e ecrã.
"""

import os                                          #Biblioteca "os": permite trabalhar com ficheiros e diretórios do sistema operativo
import subprocess                                  #Biblioteca "subprocess": permite executar comandos da consola, como o "cls"
import unicodedata                                 #Biblioteca "unicodedata": permite trabalhar com caracteres especiais, como acentos e cedilhas
from datetime import datetime

FORMATO_DATA = "%H:%M:%S %d-%m-%Y"

# Caminho da pasta "data": sobe de src/ para arcade/ e entra em data/
PASTA_SRC = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(os.path.dirname(PASTA_SRC), "data")

# Códigos ANSI: texto especial que o terminal interpreta como mudança de cor
VERMELHO = "\033[91m"
VERDE = "\033[92m"
AMARELO = "\033[93m"
AZUL = "\033[96m"
CINZENTO = "\033[90m"
NORMAL = "\033[0m"          # volta à cor habitual do terminal

CORES_RESULTADO = {"Vitória": VERDE, "Derrota": VERMELHO, "Desistência": AMARELO}


# ---- Leitura validada ----
def ler_inteiro(mensagem, minimo, maximo):
    """Pede um número até ser inteiro e estar entre minimo e maximo."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            mostrar_erro("Tem de introduzir um número inteiro.")
            continue

        if valor < minimo or valor > maximo:
            mostrar_erro(f"O número tem de estar entre {minimo} e {maximo}.")
            continue

        return valor


def ler_sim_nao(mensagem):
    """Devolve True se a resposta for 's' e False se for 'n'."""
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta == "s":
            return True
        elif resposta == "n":
            return False
        mostrar_erro("Responda apenas com s ou n.")


def ler_palavras(nome_ficheiro):
    """Devolve as palavras de um ficheiro da pasta data (lista vazia se faltar)."""
    caminho = os.path.join(PASTA_DADOS, nome_ficheiro)
    palavras = []
    if not os.path.isfile(caminho):
        return palavras

    #Abre o ficheiro (localização, modo de leitura, forma de interpretação dos caracteres) e fecha-o assim que esta parte terminar
    with open(caminho, "r", encoding="utf-8", errors="replace") as ficheiro:
        for linha in ficheiro: #Percorre cada linha do ficheiro
            palavra = linha.strip().lower() #Strip vai remover todos os espaços em branco, tabulações (\t) e quebras de linha (\n) das pontas
            if palavra != "": #Se, porventura, existir uma linha vazia, vai ignorá-la, não guardando na lista
                palavras.append(palavra) #Guarda na lista
    return palavras


# ---- Datas ----
def agora():
    """Data e hora atuais, em texto."""
    return datetime.now().strftime(FORMATO_DATA)


def ler_data(texto):
    """Converte o texto numa data. Dá ValueError se não for uma data válida."""
    return datetime.strptime(texto, FORMATO_DATA)


# ---- Texto e ecrã ----
def sem_acentos(texto):
    """Remove os acentos, para "é" e "e" contarem como a mesma letra."""
    #Para o computador, por exemplo, "e" e "é" são caracteres diferentes, por isso "e" == "é" dá False. Esta função faz com que o jogador possa escrever "e" e acertar no "é" de "bidé", por exemplo
    resultado = ""
    for caracter in unicodedata.normalize("NFD", texto): #NFD: Separa os acentos das letras, formando por exemplo "é" = "e´"
        if unicodedata.category(caracter) != "Mn": #Se o caracter NÃO for um acento solto (Mn), é uma letra (ou hífen), por isso guarda-se. Os acentos soltos são ignorados
            resultado = resultado + caracter
    return resultado


def colorir(texto, cor):
    """Devolve o texto com a cor pedida, repondo a cor normal no fim."""
    return f"{cor}{texto}{NORMAL}"


def mostrar_erro(texto):
    print(colorir(texto, VERMELHO))


def titulo(texto):
    """Mostra um título centrado entre traços."""
    linha = f"| {texto} |".center(60, "—")     # centrar antes de colorir
    print("\n" + colorir(linha, AZUL))


def limpar_consola():
    """Limpa o ecrã (o comando é diferente no Windows)."""
    if os.name == "nt": #Para Windows
        subprocess.run("cls", shell=True) #shell=True: pede ao Python para escrever o comando na consola, como se fosse à mão. É preciso porque o "cls" é um comando que só a própria consola do Windows conhece
    else: #Para Mac ou Linux
        subprocess.run(["clear"])


def novo_ecra(texto):
    """Limpa o ecrã e mostra o título no topo."""
    limpar_consola()
    titulo(texto)


def esperar():
    """Pausa, para dar tempo de ler antes de o ecrã ser limpo."""
    input(colorir("\nPrima ENTER para continuar...", CINZENTO))


def avisar(texto):
    """Mostra um problema com um ficheiro e espera que seja lido."""
    mostrar_erro(f"Aviso: {texto}")
    esperar()
