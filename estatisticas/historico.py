
import os #Biblioteca que permite trabalhar com ficheiros e diretórios
import csv #Biblioteca que permite ler e escrever ficheiros CSV
from datetime import datetime #Biblioteca que permite obter a data e hora atuais
from colorama import Fore, Style, Back 
import shutil


#FUNÇÃO QUE MOSTRA UM TÍTULO ENCOSTADO À ESQUERDA, COM A DECORAÇÃO A PREENCHER O RESTO DA LINHA
def titulo_esquerdo(cor, titulo, decoracao): 
    largura = shutil.get_terminal_size().columns
    repeticoes = (largura - len(titulo) - len(decoracao) * 2) // len(decoracao) 
    lados = decoracao * repeticoes 

    print(cor + f"{decoracao * 2}{titulo}{lados}") 


#LOCALIZAÇÃO DO FICHEIRO DOS RESULTADOS
pasta = os.path.dirname(__file__)
caminho_csv = os.path.join(pasta, "resultados.csv")


#FUNÇÃO QUE GUARDA O RESULTADO DE UMA PARTIDA
def guardar_partida(jogador, jogo, pontuacao):

    #Obtém a data e hora atuais
    data = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    #Verifica se o ficheiro já existe
    ficheiro_existe = os.path.isfile(caminho_csv)

    #Abre o ficheiro em modo de escrita acrescentada (append)
    with open(caminho_csv, "a", encoding="utf-8", newline="") as ficheiro:

        escritor_csv = csv.writer(ficheiro)

        #Escreve os cabeçalhos caso o ficheiro seja novo ou esteja vazio
        if not ficheiro_existe or os.path.getsize(caminho_csv) == 0:
            escritor_csv.writerow(["jogador", "jogo", "data", "pontuacao"])

        #Guarda os dados da partida no ficheiro CSV
        escritor_csv.writerow([jogador, jogo, data, pontuacao])


#FUNÇÃO QUE CARREGA OS RESULTADOS DAS PARTIDAS
def carregar_partidas():

    partidas = []

    #Verifica se o ficheiro existe
    if not os.path.isfile(caminho_csv):
        return partidas

    #Abre o ficheiro em modo de leitura
    with open(caminho_csv, "r", encoding="utf-8-sig", newline="") as ficheiro:

        #Ignora eventuais linhas vazias antes dos cabeçalhos
        for linha in ficheiro:
            if linha.strip() != "":
                break
        else:
            return partidas

        #Obtém os cabeçalhos do ficheiro CSV
        cabecalhos = next(csv.reader([linha]))

        #Remove espaços desnecessários dos cabeçalhos
        for i in range(len(cabecalhos)):
            cabecalhos[i] = cabecalhos[i].strip().lower()

        #Verifica se os cabeçalhos estão corretos
        if cabecalhos != ["jogador", "jogo", "data", "pontuacao"]:
            print("Erro: os cabeçalhos do ficheiro resultados.csv estão incorretos.")
            print("Cabeçalhos encontrados:", cabecalhos)
            return partidas

        #Cria um objeto para ler o ficheiro CSV
        leitor_csv = csv.DictReader(ficheiro, fieldnames=cabecalhos)

        #Percorre todas as partidas guardadas
        for partida in leitor_csv:
            partidas.append(partida)

    return partidas


#FUNÇÃO QUE FILTRA AS PARTIDAS POR JOGADOR
def filtrar_jogador(partidas, jogador):

    partidas_filtradas = []

    #Percorre todas as partidas e verifica o nome do jogador
    for partida in partidas:

        if partida["jogador"].lower() == jogador.lower():
            partidas_filtradas.append(partida)

    return partidas_filtradas


#FUNÇÃO QUE FILTRA AS PARTIDAS POR JOGO
def filtrar_jogo(partidas, jogo):

    partidas_filtradas = []

    #Percorre todas as partidas e verifica o nome do jogo
    for partida in partidas:

        if partida["jogo"].lower() == jogo.lower():
            partidas_filtradas.append(partida)

    return partidas_filtradas


#FUNÇÃO QUE CONVERTE A DATA DA PARTIDA
def obter_data(partida):

    return datetime.strptime(partida["data"], "%d-%m-%Y %H:%M:%S")


#FUNÇÃO QUE ORDENA AS PARTIDAS DA MAIS RECENTE PARA A MAIS ANTIGA
def ordenar_partidas(partidas):

    partidas_ordenadas = sorted(partidas, key=obter_data, reverse=True)

    return partidas_ordenadas


#FUNÇÃO QUE APRESENTA AS PARTIDAS
def mostrar_partidas(partidas):

    #Verifica se existem partidas para apresentar
    if len(partidas) == 0:
        print("Não existem partidas para apresentar.")
        return

    #Ordena as partidas cronologicamente
    partidas_ordenadas = ordenar_partidas(partidas)

    #Percorre e apresenta todas as partidas
    for partida in partidas_ordenadas:

        print(f"Jogador: {partida['jogador']}")
        print(f"Jogo: {partida['jogo']}")
        print(f"Data: {partida['data']}")
        print(f"Pontuação: {partida['pontuacao']}")
        print("-" * 40)


#FUNÇÃO QUE OBTÉM OS JOGOS PRESENTES NO HISTÓRICO
def obter_jogos(partidas):

    jogos = []

    for partida in partidas:

        #Verifica se o jogo ainda não está na lista
        if partida["jogo"] not in jogos:
            jogos.append(partida["jogo"])

    return jogos


#FUNÇÃO QUE APRESENTA O MENU DO HISTÓRICO
def historico(jogador):

    #Carrega todas as partidas
    partidas = carregar_partidas()

    #Filtra as partidas do jogador ativo
    partidas = filtrar_jogador(partidas, jogador)

    while True:

        titulo_esquerdo(Fore.LIGHTCYAN_EX, "│ HISTÓRICO │", "——")
        print(f"Jogador: {jogador}")
        print("1 - Todas as partidas")
        print("2 - Filtrar por jogo")
        print("0 - Voltar")

        #Validação da opção introduzida
        try:
            opcao = int(input("Introduza a sua opção: "))

        except ValueError:
            print("Introduza um número inteiro.")
            continue

        #Apresenta todas as partidas do jogador
        if opcao == 1:

            mostrar_partidas(partidas)

        #Filtra as partidas por jogo
        elif opcao == 2:

            jogos = obter_jogos(partidas)

            #Verifica se existem partidas
            if len(jogos) == 0:
                print("Não existem partidas para apresentar.")
                continue

            print("\n----- FILTRAR POR JOGO -----")

            #Apresenta os jogos disponíveis
            for i in range(len(jogos)):
                print(f"{i + 1} - {jogos[i]}")

            print("0 - Voltar")

            #Validação do jogo escolhido
            try:
                escolha = int(input("Escolha o jogo: "))

            except ValueError:
                print("Introduza um número inteiro.")
                continue

            #Regressa ao menu do histórico
            if escolha == 0:
                continue

            #Verifica se a escolha corresponde a um jogo
            if 1 <= escolha <= len(jogos):

                jogo = jogos[escolha - 1]

                partidas_filtradas = filtrar_jogo(partidas, jogo)

                mostrar_partidas(partidas_filtradas)

            else:
                print("Opção inválida.")

        #Regressa ao menu principal
        elif opcao == 0:
            break

        else:
            print("Opção inválida.")


#TESTE TEMPORÁRIO
if __name__ == "__main__":
    historico("Martim")
