"""
func_util.py
Funções usadas por vários módulos: leitura de dados, datas, texto e ecrã.
"""

import os                                          #Biblioteca "os": permite trabalhar com ficheiros e diretórios do sistema operativo
import subprocess                                  #Biblioteca "subprocess": permite executar comandos da consola, como o "cls"
import unicodedata                                 #Biblioteca "unicodedata": permite trabalhar com caracteres especiais, como acentos e cedilhas
import shutil                                      #Biblioteca "shutil": permite copiar, mover e apagar ficheiros e diretórios (permite obter a largura do terminal)

# Usado para obter e converter datas
from datetime import datetime

# Formato das datas em todo o projeto: horas:minutos:segundos dia-mês-ano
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

# Liga cada resultado possível à cor com que é mostrado
CORES_RESULTADO = {"Vitória": VERDE, "Derrota": VERMELHO, "Desistência": AMARELO}


# ---- Leitura validada ----
def ler_inteiro(mensagem, minimo, maximo, numeros_tentados=None, permitir_sair=False):
    """Pede um número válido sem acumular perguntas ou mensagens de erro"""

    # Indica se há uma mensagem de erro no ecrã
    erro_visivel = False

    # Repete até receber um número válido
    while True:
        # Se houver um erro no ecrã, a pergunta já lá está, por isso não se repete
        entrada = input(mensagem if not erro_visivel else "")

        # Apaga a mensagem de erro anterior
        # \r volta ao início da linha e \033[J apaga daí até ao fim do ecrã
        if erro_visivel:
            print("\r\033[J", end="", flush=True)

        # Só alguns jogos permitem sair. O 0 é o sinal de que o jogador quer desistir
        if permitir_sair and entrada.strip().lower() in ("s", "sair"):
            return 0

        # Tenta converter o texto num número inteiro. Se não der, é lançado um ValueError
        try:
            valor = int(entrada)
        except ValueError:
            erro = "Tem de introduzir um número inteiro."

        # Este else só corre se a conversão não deu erro
        # Verifica o intervalo e se o número já foi usado (quando o jogo envia essa lista)
        else:
            if valor < minimo or valor > maximo:
                erro = f"O número tem de estar entre {minimo} e {maximo}."
            elif numeros_tentados is not None and valor in numeros_tentados:
                erro = "Este número já foi tentado."
            else:
                erro = None

        # Sem erros, o número é válido
        if erro is None:
            return valor

        # \033[1A sobe uma linha, para apagar a resposta errada e voltar a escrever a pergunta
        print("\033[1A\r\033[J", end="", flush=True)
        print(mensagem, end="", flush=True)

        # \033[s guarda a posição do cursor, para o erro ser escrito na linha de baixo
        print("\033[s\n", end="", flush=True)
        mostrar_erro(erro)

        # \033[u volta à posição guardada, isto é, à frente da pergunta
        print("\033[u", end="", flush=True)

        erro_visivel = True


def ler_sim_nao(mensagem):
    """Pede S ou N sem acumular perguntas ou mensagens de erro"""

    # Tira as linhas em branco do início, para a pergunta ocupar só uma linha
    mensagem = mensagem.lstrip("\n") 
    erro_visivel = False

    # Repete até a resposta ser S ou N (funciona da mesma forma que o ler_inteiro)
    while True:
        resposta = input(mensagem if not erro_visivel else "").strip().lower()

        if erro_visivel:
            print("\r\033[J", end="", flush=True)

        # A comparação já dá True para "s" e False para "n"
        if resposta in ("s", "n"):
            return resposta == "s"

        # Apaga a resposta errada, repete a pergunta e mostra o erro por baixo
        print("\033[1A\r\033[J", end="", flush=True)
        print(mensagem, end="", flush=True)

        print("\033[s\n", end="", flush=True)
        mostrar_erro("Responda apenas com S ou N.")
        print("\033[u", end="", flush=True)

        erro_visivel = True

def ler_palavras(nome_ficheiro):
    """Devolve as palavras de um ficheiro da pasta data (lista vazia se faltar)."""

    # Junta a pasta data ao nome do ficheiro
    caminho = os.path.join(PASTA_DADOS, nome_ficheiro)
    palavras = []

    # Se o ficheiro não existir, devolve a lista vazia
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

    # strftime() transforma a data em texto, com o formato definido no topo
    return datetime.now().strftime(FORMATO_DATA)


def ler_data(texto):
    """Converte o texto numa data. Dá ValueError se não for uma data válida."""

    # strptime() faz o contrário do strftime(): transforma o texto numa data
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


# Escreve uma mensagem a vermelho
def mostrar_erro(texto):
    print(colorir(texto, VERMELHO))


def titulo(texto):
    """Mostra um título centrado entre traços."""

    # Vê quantas colunas tem o terminal, para centrar o título à medida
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
