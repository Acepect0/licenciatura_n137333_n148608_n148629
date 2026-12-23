"""
historico.py
Classe Partida e funções para guardar, ler e filtrar data/partidas.csv (RF6, RF7, RF8).
"""

# Biblioteca para ler e escrever ficheiros CSV
import csv

# Biblioteca para verificar, medir e substituir ficheiros
import os

# Funções e cores partilhadas
from func_util import CORES_RESULTADO, NORMAL, avisar, colorir, ler_data

# Nomes das colunas, escritos na primeira linha do CSV
CABECALHO = ["id", "jogo", "data", "jogador", "pontuacao", "resultado", "detalhes"]


class Partida:
    """Registo de uma partida. Não tem setters: uma partida jogada não se altera."""

    # Os dois underscores (__) tornam os atributos privados: só a própria classe os usa diretamente
    # O int() garante que o id e a pontuação são números, porque o CSV só guarda texto
    def __init__(self, id_partida, jogo, data, jogador, pontuacao, resultado, detalhes):
        self.__id = int(id_partida)
        self.__jogo = jogo
        self.__data = data
        self.__jogador = jogador
        self.__pontuacao = int(pontuacao)
        self.__resultado = resultado
        self.__detalhes = detalhes

    # ---- Getters ----
    def get_id(self):
        return self.__id

    def get_jogo(self):
        return self.__jogo

    def get_data(self):
        return self.__data

    def get_jogador(self):
        return self.__jogador

    def get_pontuacao(self):
        return self.__pontuacao

    def get_resultado(self):
        return self.__resultado

    def get_detalhes(self):
        return self.__detalhes

    # Texto mostrado quando se faz print de uma partida
    def __str__(self):
        return (f"{self.__data} | {self.__jogo} | {self.__jogador} | "
                f"{self.__pontuacao} pontos | {self.__resultado}")


# ---- Ficheiro CSV ----
def carregar_partidas(caminho):
    """Lê o CSV e devolve a lista de partidas. Cria o ficheiro se não existir."""

    # Lista das partidas lidas e contador das linhas com problemas
    partidas = []
    invalidas = 0

    # Se o ficheiro não existir ou estiver vazio, cria-o só com o cabeçalho
    if not os.path.isfile(caminho) or os.path.getsize(caminho) == 0:
        with open(caminho, "w", encoding="utf-8", newline="") as ficheiro:
            csv.writer(ficheiro).writerow(CABECALHO)
        return partidas

    # "utf-8-sig" ignora a marca invisível que o Excel põe no início do ficheiro
    with open(caminho, "r", encoding="utf-8-sig", errors="replace", newline="") as ficheiro:
        # O DictReader usa o cabeçalho, por isso cada linha é um dicionário (ex.: linha["jogo"])
        for linha in csv.DictReader(ficheiro):
            try:
                ler_data(linha["data"])                 # dá erro se a data for inválida
                partida = Partida(linha["id"], linha["jogo"], linha["data"], linha["jogador"],
                                  linha["pontuacao"], linha["resultado"], linha["detalhes"])

                # Uma pontuação negativa também é inválida, por isso provoca o erro de propósito
                if partida.get_pontuacao() < 0:
                    raise ValueError
                partidas.append(partida)

            # Se algo falhar, a linha é ignorada e o programa continua com a seguinte
            except (ValueError, KeyError, TypeError):
                invalidas = invalidas + 1

    # Avisa apenas uma vez, com o total de linhas ignoradas
    if invalidas > 0:
        avisar(f"{invalidas} linha(s) inválida(s) ignorada(s) em partidas.csv.")
    return partidas


def guardar_partida(caminho, partida):
    """Acrescenta uma partida ao fim do ficheiro ("a" não apaga as anteriores)."""
    try:
        with open(caminho, "a", encoding="utf-8", newline="") as ficheiro:
            csv.writer(ficheiro).writerow([partida.get_id(), partida.get_jogo(), partida.get_data(),
                                           partida.get_jogador(), partida.get_pontuacao(),
                                           partida.get_resultado(), partida.get_detalhes()])
        return True    

    # Acontece, por exemplo, se o ficheiro estiver aberto no Excel
    except OSError:
        avisar("Não foi possível guardar a partida em partidas.csv.")
        return False


def proximo_id(partidas):
    """Devolve o maior id existente mais um."""

    # Percorre as partidas à procura do maior id. Se não houver nenhuma, o próximo é 1
    maior = 0
    for partida in partidas:
        if partida.get_id() > maior:
            maior = partida.get_id()
    return maior + 1


# ---- Filtros e ordenação ----
# Devolve só as partidas de um jogador, sem distinguir maiúsculas de minúsculas
def filtrar_jogador(partidas, nome):
    filtradas = []
    for partida in partidas:
        if partida.get_jogador().lower() == nome.lower():
            filtradas.append(partida)
    return filtradas


# Devolve só as partidas de um jogo, sem distinguir maiúsculas de minúsculas
def filtrar_jogo(partidas, jogo):
    filtradas = []
    for partida in partidas:
        if partida.get_jogo().lower() == jogo.lower():
            filtradas.append(partida)
    return filtradas


def obter_data(partida):
    """Usada para ordenar. O id desempata partidas no mesmo segundo."""
    return ler_data(partida.get_data()), partida.get_id()


def ordenar_partidas(partidas):
    """Da mais recente para a mais antiga."""

    # A key diz por que valor se ordena, e o reverse=True põe as mais recentes primeiro
    return sorted(partidas, key=obter_data, reverse=True)


# Escreve no ecrã as partidas recebidas, cada uma com a cor do seu resultado
def mostrar_partidas(partidas):
    if len(partidas) == 0:
        print("Não existem partidas para apresentar.")
        return
    for partida in ordenar_partidas(partidas):
        # Vai buscar a cor do resultado. Se não a encontrar, usa a cor normal
        cor = CORES_RESULTADO.get(partida.get_resultado(), NORMAL)
        print(colorir(partida, cor))

def guardar_partidas(caminho, partidas):
    """Guarda todas as partidas, substituindo o histórico anterior"""

    # Escreve primeiro num ficheiro temporário. Se algo falhar a meio, o original fica intacto
    temporario = caminho + ".tmp"

    try:
        # "w" cria o ficheiro de novo, por isso é preciso voltar a escrever o cabeçalho
        with open(temporario, "w", encoding="utf-8", newline="") as ficheiro:
            escritor = csv.writer(ficheiro)
            escritor.writerow(CABECALHO)

            for partida in partidas:
                escritor.writerow([
                    partida.get_id(),
                    partida.get_jogo(),
                    partida.get_data(),
                    partida.get_jogador(),
                    partida.get_pontuacao(),
                    partida.get_resultado(),
                    partida.get_detalhes()
                ])

        # Só depois de tudo escrito é que o temporário substitui o original
        os.replace(temporario, caminho)
        return True

    except OSError:
        avisar("Não foi possível atualizar o histórico de partidas.")
        return False