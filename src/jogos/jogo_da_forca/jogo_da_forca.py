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
    """Devolve as instruções do Jogo da Forca."""
    return f"""
    OBJETIVO:
    Descobrir a palavra secreta, conhecendo apenas o número de letras.

    REGRAS:
    Podes tentar adivinhar uma letra de cada vez, com um limite de {MAXIMO_DE_ERROS} erros.
    As letras corretas são reveladas nas respetivas posições.
    Letras repetidas não contam como erro e os acentos são ignorados.

    FORMA DE INTERAÇÃO:
    Escreve uma letra para tentar descobri-la.
    Escreve @ seguido da palavra completa para arriscar.
    Escreve 0 para desistir da partida.

    CONDIÇÃO DE VITÓRIA / DERROTA:
    Vences ao descobrir todas as letras ou ao arriscar corretamente a palavra.
    Perdes ao atingir os {MAXIMO_DE_ERROS} erros ou ao arriscar incorretamente a palavra.

    PONTUAÇÃO:
    Começas com {PONTOS_INICIAIS} pontos. Cada letra errada desconta 10 pontos.

    Ao arriscar corretamente a palavra, recebes:
    - 50 pontos extra, se faltar mais de metade das letras (e pelo menos 3);
    - 25 pontos extra, se faltarem pelo menos 3 letras, mas não mais de metade;
    - 0 pontos extra, se faltarem menos de 3 letras.

    Se arriscares incorretamente, perdes metade dos pontos e a partida termina.
    Se atingires o limite de erros ou desistires, terminas com 0 pontos.
    """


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
        return None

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

        if entrada == "0":
            if len(letras_usadas) == 0:
                return None

            print(colorir(f"\nDesististe. A palavra era [{palavra}]", AMARELO))
            return 0, "Desistência", palavra
        
        elif entrada.startswith("@"):              #Se começar por @, o jogador está a arriscar a palavra inteira
            palpite = entrada.replace("@", "", 1).replace(" ", "") #Remove espaços caso o jogador escreva "@ palavra" ou "@pal avra"
            if not palpite.replace("-", "").isalpha():  #Se o palpite, após retirar os hífens, não contiver apenas letras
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

    unidade = "erro" 
    if erros == 1:
        unidade = "erro"
    else:
        unidade = "erros"
    return pontuacao, resultado, f"{palavra}, {erros} {unidade}"