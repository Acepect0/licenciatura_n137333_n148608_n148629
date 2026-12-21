"""
func_util.py
Funções usadas por vários módulos: leitura de dados, datas, texto e ecrã.
"""

import os
import subprocess
import unicodedata
from datetime import datetime

FORMATO_DATA = "%d-%m-%Y %H:%M:%S"

# Caminho da pasta "data": sobe de src/ para arcade/ e entra em data/
PASTA_SRC = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.path.join(os.path.dirname(PASTA_SRC), "data")


# ---- Leitura validada ----
def ler_inteiro(mensagem, minimo, maximo):
    """Pede um número até ser inteiro e estar entre minimo e maximo."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Tem de introduzir um número inteiro.")
            continue

        if valor < minimo or valor > maximo:
            print(f"O número tem de estar entre {minimo} e {maximo}.")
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
        print("Responda apenas com s ou n.")


def ler_palavras(nome_ficheiro):
    """Devolve as palavras de um ficheiro da pasta data (lista vazia se faltar)."""
    caminho = os.path.join(PASTA_DADOS, nome_ficheiro)
    palavras = []
    if not os.path.isfile(caminho):
        return palavras

    with open(caminho, "r", encoding="utf-8", errors="replace") as ficheiro:
        for linha in ficheiro:
            palavra = linha.strip().lower()
            if palavra != "":
                palavras.append(palavra)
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
    resultado = ""
    for caracter in unicodedata.normalize("NFD", texto):   # separa a letra do acento
        if unicodedata.category(caracter) != "Mn":         # "Mn" é um acento solto
            resultado = resultado + caracter
    return resultado


def titulo(texto):
    """Mostra um título centrado entre traços."""
    print("\n" + f"| {texto} |".center(60, "—"))


def limpar_consola():
    """Limpa o ecrã (o comando é diferente no Windows)."""
    if os.name == "nt":
        subprocess.run("cls", shell=True)
    else:
        subprocess.run(["clear"])