import os #Biblioteca "os": permite trabalhar com ficheiros e diretórios do sistema operativo
import unicodedata #Biblioteca "unicodedata": permite trabalhar com caracteres especiais, como acentos e cedilhas
import random #Biblioteca "random": permite gerar números aleatórios, ou escolher aleatoriamente elementos de uma lista
import shutil #Biblioteca "shutil": vamos usar somente para obter a largura da janela do terminal
import subprocess #Biblioteca "subprocess": 

###  FUNÇÕES  ###
#FUNÇÃO QUE SORTEIA UMA PALAVRA ALEATÓRIA DO FICHEIRO COM AS PALAVRAS
def sortear_palavra(): 
    pasta = os.path.dirname(__file__) #Obtém a localização da pasta onde está este ficheiro Python
    caminho_txt = os.path.join(pasta, 'jogodaforca_palavras.txt') #Junta o diretório gerado pela variável anterior com o nome do ficheiro das palavras
    #Desta forma, o programa vai procurar o ficheiro das palavras na mesma pasta onde o programa está a ser corrido, impedindo erros quando o ficheiro é corrido em computadores diferentes, que podem ter diretórios diferentes
    
    with open(caminho_txt, "r", encoding="utf-8") as batman: #Abre o ficheiro (localização, modo de leitura, forma de interpretação dos caracteres) E vai fechá-lo assim que a execução do código desta parte terminar
        palavras_com_n = batman.readlines() #Readlines vai ler o ficheiro todo e devolver uma lista em que cada elemento é uma linha do ficheiro, só que imprime com notações de \n no final de cada elemento
        
    palavras_limpas = [] #Cria uma lista vazia para depois guardar as palavras limpas, sem /n e espaços
    for linha in palavras_com_n:       #Percorre cada linha da lista gerada pelo readlines
        linha = linha.strip()          #Strip vai remover todos os espaços em branco, tabulações (\t) e quebras de linha (\n)
        if linha != "":                #Se, porventura, existir uma linha vazia, vai ignorá-la, não guardando na lista limpa: Se [palavra] for diferente de um elemento vazio, adiciona à lista limpa
            palavras_limpas.append(linha)     #Guarda na lista limpa

    return random.choice(palavras_limpas)     #Escolhe aleatoriamente uma palavra da lista limpa e devolve-a


#FUNÇÃO QUE REMOVE OS ACENTOS DE UMA LETRA, PARA COMPARAR ENTRE O QUE O JOGADOR ESCREVE E A PALAVRA SORTEADA
def sem_acentos(texto): 
 #Para o computador, por exemplo, "e" e "é" são caracteres diferentes, por isso "e" == "é" dá False. Esta função faz com que o jogador possa escrever "e" e acertar no "é" de "bidé", por exemplo
    resultado = "" 
    for caracter in unicodedata.normalize("NFD", texto): #NFD: Separa os acentos das letras, formando por exemplo "é" = "e´" 
        if unicodedata.category(caracter) != "Mn": #Se o caracter NÃO for um acento solto (Mn), é uma letra (ou hífen), por isso guarda-se. Os acentos soltos são ignorados
            resultado = resultado + caracter
    return resultado


#FUNÇÃO QUE MOSTRA A PALAVRA COM OS ESPAÇOS E LETRAS ACERTADAS
def mostrar_palavra(palavra_sorteada, letras_certas): 
    espacos = ""                                    
    for letra in palavra_sorteada:                  #Percorre cada letra da palavra
        if letra == "-":                            #Se um dos caracteres for um hífen, mostra-o
            espacos = espacos + "- "
        elif sem_acentos(letra) in letras_certas:   #Se uma das letras da palavra estiver na lista de letras_certas, mostra a letra
            espacos = espacos + letra + " "
        else:                                       #Se nenhum dos casos se verificarem, mantém o espaço
            espacos = espacos + "_ "
    return espacos                                  

#FUNÇÃO GERADORA DE TÍTULOS DECOATIVOS
def titulos(titulo_central, decoracao):
    largura = shutil.get_terminal_size().columns
    repeticoes = (largura - len(titulo_central)) // (2 * len(decoracao)) 
    lados = decoracao * repeticoes 
    
    return (f"{lados}{titulo_central}{lados}")

#FUNÇÃO LIMPADORA
def limpar_consola():
    if os.name == "nt": #Para Windows
        subprocess.run("cls", shell=True) #shell=True: pede ao Python para escrever o comando na consola, como se fosse à mão. É preciso porque o "cls" é um comando que só a própria consola do Windows conhece
    else: #Para Mac ou Linux
        subprocess.run(["clear"])

#FUNÇÃO QUE DEVOLVE O NOME DO JOGO
def nome_do_jogo():
    return "Jogo da Forca"

#FUNÇÃO QUE DEVOLVE AS INSTRUÇÕES DO JOGO
def instrucoes():
    return (
        "O objetivo do jogo é acertar a palavra secreta, sabendo apenas o número de letras que ela tem.\n"
        "Para isso, podes tentar adivinhar uma letra de cada vez, mas só podes errar até 10 vezes.\n"
        "Se quiseres arriscar a palavra inteira, escreve «@» seguido do teu palpite.\n\n"
        "PONTUAÇÕES:\n"
        "O jogo inicia com 100 pontos.\n"
        "Por cada letra errada, descontam-se -10 pontos.\n\n"
        "Ao arriscar corretamente quando faltam menos de 3 letras: NÃO recebes uma pontuação extra.\n"
        "Ao arriscar corretamente quando falta mais de metade das letras e pelo menos 3: +50 pontos adicionais.\n"
        "Ao arriscar corretamente quando faltam pelo menos 3 letras, mas não mais de metade: +25 pontos adicionais.\n"
        "Se arriscares incorretamente, perdes metade da tua pontuação até então obtida e a partida termina.\n"
        "Se atingires o limite de erros, terminas com 0 pontos.\n\n"
        "Boa sorte!\n"
    )

#FUNÇÃO DO ECRÃ INICIAL DO JOGO
def ecra_inicial():
    limpar_consola()

    print(titulos("| JOGO DA FORCA │", "⫘⫘"))

    print("")
    print("Bem-vindo(a) ao Jogo da Forca!\n")
    print(instrucoes())

    #"Botão de COMEÇAR"
    input(titulos("Prima ENTER para começar..."," "))

#FUNÇÃO QUE PERGUNTA SE O JOGADOR PRETENDE JOGAR NOVAMENTE
def jogar_novamente():

    continuar = input("Para jogar novamente, prime ENTER ou escreve «Sair» para saíres do jogo: ").lower().strip()

    if continuar == "sair" or continuar == "s":
        return False

    else:
        return True

###  PROGRAMA PRINCIPAL  ###

def jogar():
    palavra_sorteada = sortear_palavra() #Sorteia a palavra secreta

    #VARIÁVEIS DO JOGO
    MAXIMO_DE_ERROS = 9            #Número máximo de erros 
    erros = -1                     #Quantos erros o jogador já cometeu
    letras_certas = []             #Letras que o jogador já acertou
    letras_usadas = []             #Todas as letras já tentadas (certas e erradas)
    mensagem = ""                  #Aviso a mostrar ao jogador 
    venceu = False                 #=True quando o jogador ganha
    pontuacao = 100                #Pontuação inicial do jogador


    #CICLO PRINCIPAL DO JOGO

    while erros < MAXIMO_DE_ERROS and not venceu:   #Repete enquanto o jogador não perdeu nem ganhou
        limpar_consola()

        #CABEÇALHO DO JOGO
        print(titulos("| JOGO DA FORCA │", "⫘⫘"))

        print("╭—————————————╮")
        print(f"| Erros: {erros + 1}/10 |")
        print("╰—————————————╯")
        print(f"Pontuação: {pontuacao} pontos")
        
        
        print(f"A palavra tem {len(palavra_sorteada.replace('-', ''))} letras.\n")
               
        print(mostrar_palavra(palavra_sorteada, letras_certas))
        print(f"Letras usadas: {letras_usadas}")
        print(mensagem)  #Aviso da jogada anterior 
        
        entrada = sem_acentos(input("Indica uma letra (ou @palavra para arriscar): ").lower())

        if entrada == "":
                mensagem = "➤ Tens de fornecer uma letra OU arriscar."

        elif entrada.startswith("@"):
            palpite = (entrada.replace("@","",1)).replace(" ","") #Remove espaços caso o jogador escreva "@ palavra" ou "@pal avra"

            if palpite == "":
                mensagem = "➤ Hmmm... Escreve o teu palpite OU tenta novamente uma letra. "

            elif palpite == sem_acentos(palavra_sorteada):
                #Calcular o número de letras da palavra e as que faltam descobrir
                total_letras = len(palavra_sorteada.replace("-","")) #Substitui o hífen por nada, para não contar como letra
                letras_por_descobrir = mostrar_palavra(palavra_sorteada, letras_certas).count("_") #Conta quantos "_" existem na palavra mostrada, ou seja, quantas letras ainda faltam descobrir

                if letras_por_descobrir < 3:
                    pontuacao = pontuacao

                elif letras_por_descobrir > total_letras / 2:
                    pontuacao = pontuacao + 50

                else:
                    pontuacao = pontuacao + 25

                venceu = True
            
            else:
                pontuacao = pontuacao // 2
                erros = MAXIMO_DE_ERROS
          
        # VERIFICAÇÃO DA LETRA
        elif len(entrada) != 1 or not entrada.isalpha(): #isalpha: vê se todos os caractéres são letras do alfabeto, incluindo letras com acento
            mensagem = "➤ Escreve apenas UMA letra. Não escrevas números, símbolos ou palavras."

        elif entrada in letras_usadas:
            mensagem = "➤ Já tentaste essa letra..."

        else:
            letras_usadas.append(entrada)

            if entrada in sem_acentos(palavra_sorteada):
                letras_certas.append(entrada)
                mensagem = "✔ CERTO!"

                if "_" not in mostrar_palavra(palavra_sorteada, letras_certas):
                    venceu = True

            else:
                erros = erros + 1
                pontuacao = pontuacao - 10
                mensagem = "✘ Errado..."


###  FIM DO JOGO ###

    limpar_consola()

    if venceu:
        print(titulos("| JOGO DA FORCA │", "⫘⫘"))
        print("")
        print(titulos("꧁⎝ 𓆩༺✧༻𓆪 ⎠꧂", " "))
        print(titulos("PARABÉNS", " "))
        print(titulos(f"A palavra era [{palavra_sorteada}]", " "))
        
        
        
    else:
        print(titulos("| JOGO DA FORCA │", "⫘⫘"))
        print("")
        print(titulos("(·•᷄_•᷅ )", " "))
        print(titulos("Perdeste...", " "))
        print(titulos(f"A palavra era [{palavra_sorteada}]", " "))
       
    print("")
    print(titulos(f"Pontuação final: {pontuacao} pontos", " "))

    return pontuacao

#EXECUÇÃO INDEPENDENTE DO JOGO
if __name__ == "__main__":

    ecra_inicial()

    while True:

        jogar()

        if not jogar_novamente():
            break