"""
jogo_da_forca.py
Mini-jogo "Jogo da Forca" . As palavras vêm de data/jogodaforca_palavras.txt.
"""

import random                                      #Biblioteca "random": permite gerar números aleatórios, ou escolher aleatoriamente elementos de uma lista

from func_util import (AMARELO, VERDE, VERMELHO, colorir, ler_palavras, mostrar_erro,
                       novo_ecra, sem_acentos)

FICHEIRO_PALAVRAS = "jogodaforca_palavras.txt"     #Ficheiro das palavras, dentro da pasta data
MAXIMO_DE_ERROS = 10                               #Número máximo de erros
PONTOS_INICIAIS = 100                              #Pontuação inicial do jogador


###  FUNÇÕES  ###
#FUNÇÃO QUE DEVOLVE O NOME DO JOGO
def get_name():
    return "Jogo da Forca"


#FUNÇÃO QUE DEVOLVE AS INSTRUÇÕES DO JOGO
def get_instructions():
    return (
        "O objetivo do jogo é acertar a palavra secreta, sabendo apenas o número de letras que ela tem.\n"
        f"Para isso, podes tentar adivinhar uma letra de cada vez, mas só podes errar até {MAXIMO_DE_ERROS} vezes.\n"
        "Letras repetidas não contam como erro e os acentos são ignorados.\n"
        "Se quiseres arriscar a palavra inteira, escreve «@» seguido do teu palpite.\n"
        "Para desistir, escreve 0.\n\n"
        "PONTUAÇÕES:\n"
        f"O jogo inicia com {PONTOS_INICIAIS} pontos.\n"
        "Por cada letra errada, descontam-se 10 pontos.\n\n"
        "Ao arriscar corretamente quando faltam menos de 3 letras: NÃO recebes uma pontuação extra.\n"
        "Ao arriscar corretamente quando falta mais de metade das letras e pelo menos 3: +50 pontos adicionais.\n"
        "Ao arriscar corretamente quando faltam pelo menos 3 letras, mas não mais de metade: +25 pontos adicionais.\n"
        "Se arriscares incorretamente, perdes metade da tua pontuação até então obtida e a partida termina.\n"
        "Se desistires, terminas com 0 pontos.\n\n"
        "Boa sorte!\n"
    )


#FUNÇÃO QUE MOSTRA A PALAVRA COM OS ESPAÇOS E LETRAS ACERTADAS
def mostrar_palavra(palavra, letras_certas):
    espacos = ""                                   #Texto vazio, onde se vai juntando cada letra ou espaço
    for letra in palavra:                          #Percorre cada letra da palavra
        if letra == "-":                           #Se um dos caracteres for um hífen, mostra-o
            espacos = espacos + "- "
        elif sem_acentos(letra) in letras_certas:  #Se a letra estiver na lista de letras_certas, mostra-a
            espacos = espacos + letra + " "        #Mostra a letra com o acento original
        else:                                      #Se nenhum dos casos se verificar, mantém o espaço
            espacos = espacos + "_ "
    return espacos                                 #Devolve a palavra pronta a mostrar


#FUNÇÃO QUE CALCULA OS PONTOS EXTRA POR ARRISCAR A PALAVRA CERTA
def calcular_bonus(palavra, letras_certas):
    total_letras = len(palavra.replace("-", ""))   #Substitui o hífen por nada, para não contar como letra
    por_descobrir = mostrar_palavra(palavra, letras_certas).count("_") #Conta quantas letras ainda faltam descobrir
    if por_descobrir < 3:                          #Se faltavam menos de 3 letras, era fácil arriscar
        return 0
    elif por_descobrir > total_letras / 2:         #Se faltava mais de metade da palavra
        return 50
    else:                                          #Se faltavam pelo menos 3 letras, mas não mais de metade
        return 25


###  PROGRAMA PRINCIPAL  ###

#Joga UMA partida e devolve (pontuação, resultado, detalhes), ou None se não houver palavras
def play():
    palavras = ler_palavras(FICHEIRO_PALAVRAS)     #Vai buscar a lista de palavras ao ficheiro da pasta data
    if len(palavras) == 0:                         #Se a lista estiver vazia, não é possível jogar
        mostrar_erro(f"O ficheiro data/{FICHEIRO_PALAVRAS} não existe ou está vazio.")
        return None                                #Diz ao main.py que não houve partida

    palavra = random.choice(palavras)              #Sorteia a palavra secreta

    #VARIÁVEIS DO JOGO
    erros = 0                                      #Quantos erros o jogador já cometeu
    letras_certas = []                             #Letras que o jogador já acertou
    letras_usadas = []                             #Todas as letras já tentadas (certas e erradas)
    mensagem = ""                                  #Aviso a mostrar ao jogador
    pontuacao = PONTOS_INICIAIS                    #Pontuação do jogador
    venceu = False                                 #=True quando o jogador ganha
    arriscou_mal = False                           #=True quando o jogador arrisca a palavra errada

    #CICLO PRINCIPAL DO JOGO
    while erros < MAXIMO_DE_ERROS and not venceu and not arriscou_mal: #Repete enquanto o jogador não perdeu nem ganhou
        #CABEÇALHO DO JOGO
        novo_ecra("JOGO DA FORCA")                 #Limpa a consola e mostra o título
        print("╭—————————————╮")
        print(f"| Erros: {erros}/{MAXIMO_DE_ERROS} |")
        print("╰—————————————╯")
        print(f"Pontuação: {pontuacao} pontos")
        print(f"A palavra tem {len(palavra.replace('-', ''))} letras.\n")
        print(mostrar_palavra(palavra, letras_certas))
        print(f"\nLetras usadas: {' '.join(letras_usadas)}")
        print(mensagem)                            #Aviso da jogada anterior

        #Lê a jogada: sem espaços nas pontas (strip), em minúsculas (lower) e sem acentos
        entrada = sem_acentos(input("Indica uma letra (@palavra para arriscar, 0 para desistir): ").strip().lower())

        if entrada == "0":                         #Se o jogador escrever 0, desiste
            print(colorir(f"\nDesististe. A palavra era [{palavra}]", AMARELO))
            return 0, "Desistência", palavra

        elif entrada.startswith("@"):              #Se começar por @, o jogador está a arriscar a palavra inteira
            palpite = entrada.replace("@", "", 1).replace(" ", "") #Remove espaços caso o jogador escreva "@ palavra" ou "@pal avra"
            if palpite == "":
                mensagem = colorir("➤ Hmmm... Escreve o teu palpite OU tenta novamente uma letra.", AMARELO)
            elif palpite == sem_acentos(palavra):  #Se o palpite for igual à palavra (sem acentos), acertou
                pontuacao = pontuacao + calcular_bonus(palavra, letras_certas)
                venceu = True
            else:                                  #Se o palpite estiver errado
                pontuacao = pontuacao // 2         #Fica com metade dos pontos (//: divisão inteira)
                arriscou_mal = True

        #VERIFICAÇÃO DA LETRA
        elif len(entrada) != 1 or not entrada.isalpha(): #isalpha: vê se todos os caracteres são letras
            mensagem = colorir("➤ Escreve apenas UMA letra. Não escrevas números, símbolos ou palavras.", AMARELO)

        elif entrada in letras_usadas:
            mensagem = colorir("➤ Já tentaste essa letra...", AMARELO)

        else:                                      #Se for uma letra nova
            letras_usadas.append(entrada)
            if entrada in sem_acentos(palavra):    #Se a letra existir na palavra
                letras_certas.append(entrada)
                mensagem = colorir("✔ CERTO!", VERDE)
                if "_" not in mostrar_palavra(palavra, letras_certas): #Se já não houver espaços, a palavra está completa
                    venceu = True
            else:                                  #Se a letra não existir na palavra
                erros = erros + 1
                pontuacao = pontuacao - 10
                mensagem = colorir("✘ Errado...", VERMELHO)

    ###  FIM DO JOGO  ###
    novo_ecra("JOGO DA FORCA")
    if venceu:
        print("꧁⎝ 𓆩༺✧༻𓆪 ⎠꧂")
        print(colorir(f"PARABÉNS! A palavra era [{palavra}]", VERDE))
        resultado = "Vitória"
    else:
        print("(·•᷄_•᷅ )")
        print(colorir(f"Perdeste... A palavra era [{palavra}]", VERMELHO))
        resultado = "Derrota"
    print(f"\nPontuação final: {pontuacao} pontos")

    return pontuacao, resultado, f"{palavra}, {erros} erros" #Devolve os dados ao main.py, que os guarda no histórico