"""
func_util.py
Funções usadas por vários módulos: leitura de dados, datas, texto e ecrã.
"""

import os                                          #Biblioteca "os": permite trabalhar com ficheiros e diretórios do sistema operativo
import subprocess                                  #Biblioteca "subprocess": permite executar comandos da consola, como o "cls"
import unicodedata                                 #Biblioteca "unicodedata": permite trabalhar com caracteres especiais, como acentos e cedilhas
import shutil                                      #Biblioteca "shutil": permite copiar, mover e apagar ficheiros e diretórios (permite obter a largura do terminal)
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
def ler_inteiro(mensagem, minimo, maximo, numeros_tentados=None, permitir_sair=False):
    """Pede um número válido sem acumular perguntas ou mensagens de erro"""
    erro_visivel = False

    while True:
        entrada = input(mensagem if not erro_visivel else "")

        if erro_visivel:
            print("\r\033[J", end="", flush=True)

        if permitir_sair and entrada.strip().lower() in ("s", "sair"):
            return 0

        try:
            valor = int(entrada)
        except ValueError:
            erro = "Tem de introduzir um número inteiro."
        else:
            if valor < minimo or valor > maximo:
                erro = f"O número tem de estar entre {minimo} e {maximo}."
            elif numeros_tentados is not None and valor in numeros_tentados:
                erro = "Este número já foi tentado."
            else:
                erro = None

        if erro is None:
            return valor

        print("\033[1A\r\033[J", end="", flush=True)
        print(mensagem, end="", flush=True)

        print("\033[s\n", end="", flush=True)
        mostrar_erro(erro)
        print("\033[u", end="", flush=True)

        erro_visivel = True


def ler_sim_nao(mensagem):
    """Pede S ou N sem acumular perguntas ou mensagens de erro"""
    mensagem = mensagem.lstrip("\n") #
    erro_visivel = False

    while True:
        resposta = input(mensagem if not erro_visivel else "").strip().lower()

        if erro_visivel:
            print("\r\033[J", end="", flush=True)

        if resposta in ("s", "n"):
            return resposta == "s"

        print("\033[1A\r\033[J", end="", flush=True)
        print(mensagem, end="", flush=True)

        print("\033[s\n", end="", flush=True)
        mostrar_erro("Responda apenas com S ou N.")
        print("\033[u", end="", flush=True)

        erro_visivel = True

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
    largura = shutil.get_terminal_size().columns
    linha = f"| {texto} |".center(largura, "—")     # centrar antes de colorir
    print("\n" + colorir(linha, AZUL) + "\n")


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
